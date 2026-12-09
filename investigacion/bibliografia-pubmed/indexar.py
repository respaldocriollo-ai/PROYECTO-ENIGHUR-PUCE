"""Crea índices locales por sección JATS y página PDF de la colección."""
import argparse
import csv
import re
import sqlite3
import subprocess
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from lxml import etree

ROOT = Path(__file__).resolve().parent
INDEX = ROOT / "indice"
PARSER = etree.XMLParser(resolve_entities=False, no_network=True)
BLOCKS = {
    "p": "párrafo", "ref": "referencia", "caption": "leyenda",
    "tr": "fila", "list-item": "elemento", "disp-quote": "cita",
    "def-item": "definición", "fn": "nota", "disp-formula": "ecuación",
    "permissions": "permisos", "aff": "afiliación", "kwd-group": "descriptores",
}
HEADINGS = {"sec", "abstract", "ref-list", "app", "sub-article", "fig", "table-wrap",
            "supplementary-material", "ack", "funding-group", "author-notes"}


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def contents(node):
    return norm("".join(node.itertext()))


def xml_blocks(path):
    tree = etree.parse(str(path), PARSER)
    root = tree.getroot()

    def visit(node, prefix):
        tag = node.tag
        if not isinstance(tag, str):
            return
        if tag in HEADINGS:
            label = norm(node.xpath("string(title)")) or norm(node.xpath("string(label)"))
            if tag == "sub-article":
                label = f"Anexo o versión {node.get('id') or node.get('{http://www.w3.org/XML/1998/namespace}lang') or ''}".strip()
            prefix = prefix + (label or tag,)
        if tag in {"graphic", "media", "inline-graphic"}:
            href = node.get("{http://www.w3.org/1999/xlink}href")
            if href:
                yield " › ".join(prefix), "archivo asociado", tree.getpath(node), href
        if tag == "tr":
            body = " | ".join(contents(cell) for cell in node)
        elif tag in BLOCKS:
            body = contents(node)
        else:
            body = ""
        if body:
            yield " › ".join(prefix), BLOCKS[tag], tree.getpath(node), body
        # Si una tabla, figura o nota aparece dentro de un párrafo, conserva
        # también el localizador propio de esa tabla, figura o nota.
        if tag in {"tr", "ref", "permissions", "aff", "kwd-group", "disp-formula"}:
            return
        for child in node:
            yield from visit(child, prefix)

    sources = [
        (root.find("front"), "Datos editoriales y resúmenes"),
        (root.find("body"), "Texto"),
        (root.find("back"), "Notas y referencias"),
        (root.find("floats-group"), "Tablas y figuras vinculadas"),
        *((node, "Material adicional") for node in root.findall("sub-article")),
    ]
    for element, section in sources:
        if element is not None:
            yield from visit(element, (section,))


def pdf_blocks(path):
    text = subprocess.check_output(
        ["pdftotext", "-layout", str(path), "-"], text=True, encoding="utf-8"
    )
    for number, page in enumerate(text.split("\f"), start=1):
        if page.strip():
            label = f"página PDF {number}"
            yield "Páginas del PDF", "página", label, page.strip()


def docx_blocks(path):
    with ZipFile(path) as archive:
        part = etree.fromstring(archive.read("word/document.xml"), PARSER)
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    for n, node in enumerate(part.xpath(".//w:p", namespaces=ns), start=1):
        text = norm("".join(node.xpath(".//w:t/text()", namespaces=ns)))
        if text:
            yield "Suplemento Word", "párrafo", f"párrafo Word {n}", text


def build():
    INDEX.mkdir(exist_ok=True)
    db_path = ROOT / "biblioteca.sqlite"
    temp = db_path.with_suffix(".tmp")
    temp.unlink(missing_ok=True)
    with sqlite3.connect(temp) as db:
        db.execute("""CREATE VIRTUAL TABLE bloques USING fts5(
                     pmid UNINDEXED, archivo UNINDEXED, bloque UNINDEXED,
                     seccion, tipo UNINDEXED, localizador UNINDEXED, texto,
                     tokenize='unicode61 remove_diacritics 2')""")
        for folder in sorted((ROOT / "articulos").iterdir()):
            pmid = folder.name.removeprefix("PMID-")
            jats = folder / "articulo.xml"
            rows = [(jats.name, *block) for block in xml_blocks(jats)]
            for pdf in sorted(folder.glob("*.pdf")):
                rows.extend((pdf.name, *block) for block in pdf_blocks(pdf))
            for docx in sorted((*folder.glob("*.docx"), *folder.glob("*.DOCX"))):
                rows.extend((docx.name, *block) for block in docx_blocks(docx))
            with (INDEX / f"PMID-{pmid}.md").open("w", encoding="utf-8") as out:
                out.write(f"# Índice de texto completo · PMID {pmid}\n")
                for n, (file, section, typ, loc, text) in enumerate(rows, 1):
                    bid = f"B{n:04d}"
                    out.write(f"\n## {bid} · {section}\n\n{file} · {typ} · `{loc}`\n\n{text}\n")
                    db.execute("INSERT INTO bloques VALUES (?,?,?,?,?,?,?)",
                               (pmid, file, bid, section, typ, loc, text))
            summary = Counter(typ for _, _, typ, _, _ in rows)
            print(pmid, len(rows), f"({summary['página']} páginas PDF y {summary['fila']} filas de tabla)")
    temp.replace(db_path)


def search(query):
    with sqlite3.connect(ROOT / "biblioteca.sqlite") as db:
        rows = db.execute("""SELECT pmid, bloque, seccion, archivo, localizador,
                                    snippet(bloques, 6, '[', ']', ' … ', 26)
                             FROM bloques WHERE bloques MATCH ?
                             ORDER BY rank LIMIT 20""", (query,))
        for pmid, block, section, file, loc, excerpt in rows:
            print(f"PMID {pmid} · {block} · {section}\n{file} · {loc}\n{excerpt}\n")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("query", nargs="?", help="Consulta de texto FTS5. Vacío reconstruye el índice.")
    arg = cli.parse_args()
    search(arg.query) if arg.query else build()
