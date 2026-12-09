"""Auditoría de microdatos públicos ENIGHUR 2024–2025. Publica solo conteos y agregados."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import file_digest
import io
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd
from openpyxl import load_workbook

HOUSE = "ENIGHUR25_HOGARES_AGREGADOS"
MONEY = "ENIGHUR2025_GASTOS_HMO"
DETAIL = "ENIGHUR2025_GASTOS_V"
F2 = "ENIGHUR_F2_GDIARIOS_SECCION3"
F3 = "ENIGHUR_F3_GPERSONALES"
FAST = {
    "Hamburguesas y hot dogs": ("11111201", "11112201"),
    "Pizzas": ("11111202", "11112202"),
    "Pollo broster o asado": ("11111203", "11112203"),
    "Salchipapas y afines": ("11111204", "11112204"),
    "Otras comidas rápidas": ("11111299", "11112299"),
}
CODES = {code: name for name, codes in FAST.items() for code in codes}
ID = "Identif_hog"
COSTS = ["g111", "g112", "d11", "d1"]
HOUSE_FIELDS = [ID, "Fexp", "Identif_upm", "estrato", "AREA", "REGION", "NUMPERS",
                "ing_cor_per", "dec_nac_per", "sexo_j", "gedad_j", "nivins_j"] + COSTS


def read_csv(archive, name, columns=None, chunksize=None):
    [path] = [member for member in archive.namelist() if member.endswith("/" + name + ".csv")]
    with archive.open(path) as probe:
        header = probe.readline()
    separator = ";" if b";" in header else ","
    codec = "utf-8-sig" if header.startswith(b"\xef\xbb\xbf") or name == "ENIGHUR_F1_PERSONAS" else "cp1252"
    return pd.read_csv(archive.open(path), sep=separator, encoding=codec, usecols=columns,
                       chunksize=chunksize, dtype="string", keep_default_na=False)


def numbers(series, *, blanks=True):
    clean = series.str.strip().str.replace(",", ".", regex=False)
    result = pd.to_numeric(clean, errors="coerce")
    empty = clean.isin(["", ".", "NA"])
    if (result.isna() & ~empty).any() or (not blanks and result.isna().any()):
        raise ValueError(f"Valor no numérico inesperado en {series.name}")
    return result.astype(float)


def key(series):
    return series.str.strip()


def ratio(values, weights, domain):
    return float((values[domain] * weights[domain]).sum() / weights[domain].sum())


def digest(path):
    with path.open("rb") as f:
        return file_digest(f, "sha256").hexdigest()


def official_totals(path):
    with ZipFile(path) as tab:
        [member] = [p for p in tab.namelist() if p.endswith("Tabulados ENIGHUR 2024-2025.xlsx")]
        book = load_workbook(io.BytesIO(tab.read(member)), read_only=True, data_only=True)
        sheet = book["CUADRO 2.1.3"]
        out = {}
        for row in sheet.iter_rows(min_col=2, max_col=3, values_only=True):
            label, total = row
            if not isinstance(label, str) or not isinstance(total, (float, int)):
                continue
            normalized = label.strip().casefold()
            if normalized.startswith("servicios de restaurantes y alojamiento"):
                out["d11"] = float(total)
            if normalized == "alimentos y bebidas no alcohólicas":
                out["d1"] = float(total)
        book.close()
    if out.keys() != {"d1", "d11"}:
        raise ValueError("Buscar los dos agregados comparables en el cuadro 2.1.3")
    return out


def audit(source, tab_path):
    with ZipFile(source) as z:
        h = read_csv(z, HOUSE, HOUSE_FIELDS)
        h[ID] = key(h[ID])
        duplicate_house = int(h[ID].duplicated().sum())
        blank_house = int(h[ID].eq("").sum())
        if duplicate_house or blank_house:
            raise ValueError("La clave del padrón de hogares no es única o está vacía")
        h = h.set_index(ID)
        for c in COSTS + ["Fexp", "NUMPERS"]:
            h[c] = numbers(h[c], blanks=False)
        if (h[COSTS] < 0).any().any() or h.Fexp.le(0).any():
            raise ValueError("Montos negativos o ponderadores no positivos en el padrón")
        for c in ["Identif_upm", "estrato"]:
            if h[c].str.strip().eq("").any():
                raise ValueError(f"Variable del diseño incompleta: {c}")

        # En el ancho monetario, los códigos de la división 01 se guardan sin
        # el cero inicial. Los de la división 11 conservan sus ocho dígitos.
        [wide_path] = [p for p in z.namelist() if p.endswith("/" + MONEY + ".csv")]
        with z.open(wide_path) as f:
            header = f.readline().decode("utf-8-sig").strip().split(",")
        food_cols = [c for c in header if len(c) == 8 and c.startswith("c1") and c[1:].isdigit()]
        service_cols = [c for c in header if len(c) == 9 and c.startswith("c111") and c[1:].isdigit()]
        acc_cols = [c for c in header if len(c) == 9 and c.startswith("c112") and c[1:].isdigit()]
        assert food_cols and service_cols and acc_cols and set("c"+code for code in CODES) <= set(service_cols)

        wide_cols = food_cols + service_cols + acc_cols
        wide = read_csv(z, MONEY, [ID, *wide_cols])
        wide[ID] = key(wide[ID])
        wide = wide.set_index(ID, verify_integrity=True)
        if set(wide.index) != set(h.index):
            raise ValueError("Padrón y tabla monetaria no tienen exactamente los mismos hogares")
        wide = wide.reindex(h.index)
        for c in wide_cols:
            wide[c] = numbers(wide[c])
        if wide.lt(0).any().any():
            raise ValueError("Existen montos negativos que deben revisarse antes de sumar")
        wide_fast = wide[["c"+code for code in CODES]].gt(0).any(axis=1)
        rebuilt = {
            "d1": wide[food_cols].sum(axis=1),
            "g111": wide[service_cols].sum(axis=1),
            "g112": wide[acc_cols].sum(axis=1),
        }
        rebuilt["d11"] = rebuilt["g111"] + rebuilt["g112"]

        # El archivo integrado conserva el código y el módulo de cada registro.
        parts = []
        modules = Counter()
        code_format = Counter()
        for chunk in read_csv(z, DETAIL,
                [ID,"modulo","codccif","forma","pago","valor_monetario","valor_imputado","porcentaje"], chunksize=200_000):
            chunk["modulo"] = chunk.modulo.str.strip()
            modules.update(chunk.modulo.value_counts().to_dict())
            codes = chunk.codccif.str.strip()
            code_format.update({"total":len(chunk),"ocho_digitos":int(codes.str.fullmatch(r"\d{8}").sum())})
            selected = chunk.loc[codes.isin(CODES)].copy()
            selected["codccif"] = codes.loc[selected.index]
            parts.append(selected)
        lines = pd.concat(parts, ignore_index=True)
        lines[ID] = key(lines[ID])
        for c in ("forma", "pago", "valor_monetario", "valor_imputado", "porcentaje"):
            lines[c] = numbers(lines[c])
        lines["tipo"] = lines.codccif.map(CODES)
        pay_form = lines.forma.isin(range(1,8))
        positive = lines.valor_monetario.gt(0)
        eligible = pay_form & positive & lines.pago.gt(0)
        ambiguous_payment = int((eligible != positive).sum() + (pay_form & ~positive).sum())
        # No se suman gastos imputados ni se usa «pago» como si fuera monetario:
        # en regalos ese campo puede contener cuánto costaría el producto.
        official_homes = set(h.index)
        orphan_lines = int((~lines[ID].isin(official_homes)).sum())
        if orphan_lines or (positive & ~eligible).any():
            raise ValueError("Detalle sin hogar o valor monetario positivo sin forma y pago compatibles")
        # Se apartan filas con forma monetaria pero sin monto mensual positivo y
        # se conservan sus conteos. No se suprime ningún hogar por esa razón.
        exceptions = lines.loc[pay_form & ~positive,
            ["modulo","codccif","forma","pago","valor_monetario","porcentaje"]]
        exception_rows = exceptions.astype(object).where(exceptions.notna(), None).to_dict("records")
        purchases = lines.loc[eligible].copy()
        fast_yn = h.index.to_series().isin(purchases[ID])
        diff_fast = int((fast_yn != wide_fast).sum())
        singleton = h.index[h.NUMPERS.eq(1)]
        without_single_f2 = purchases.loc[~(purchases.modulo.eq("Gastos Diarios") & purchases[ID].isin(singleton))]
        no_single_f2_yn = h.index.to_series().isin(without_single_f2[ID])
        exception_ids = lines.loc[pay_form & ~positive, ID]
        unknown_purchase = h.index.to_series().isin(exception_ids) & ~fast_yn

        persons = read_csv(z, "ENIGHUR_F1_PERSONAS", [ID,"Identif_per","P04","P05"])
        persons[ID] = key(persons[ID])
        ages = numbers(persons.P04)
        counts_people = persons.groupby(ID).size().reindex(h.index, fill_value=0)
        people = {
            "filas":len(persons), "claves_persona_duplicadas":int(key(persons.Identif_per).duplicated().sum()),
            "filas_sin_hogar":int((~persons[ID].isin(official_homes)).sum()),
            "hogares_diferencia_vs_NUMPERS":int(counts_people.ne(h.NUMPERS).sum()),
            "edades_faltantes_o_fuera_de_0_a_120":int((~ages.between(0,120)).sum()),
            "hogares_con_edades_menores_de_18":int(persons.loc[ages.between(0,17),ID].nunique()),
        }

        source_checks = {}
        for member, code, label, amount, module in [
            (F2,"GD1301","GD1301E","GD1312","Gastos Diarios"),
            (F3,"GP01","GP01D","GP13","Gastos Personales"),
        ]:
            df = read_csv(z, member, [ID, code, label, amount])
            df[ID] = key(df[ID])
            # Corroboración por etiqueta y valor, independiente del CCIF deformado.
            per_fast = df[label].str.contains(r"servicio (?:de (?:otras )?)?comidas? rápidas?",case=False,regex=True)
            monetary = numbers(df[amount]).gt(0)
            raw_ids = set(df.loc[per_fast & monetary, ID])
            integrated = purchases.loc[purchases.modulo.eq(module)]
            ints = set(integrated[ID])
            rec_ids = set(df[ID])
            source_checks[module] = {
                "archivo": member, "filas_primarias":len(df), "hogares_con_filas":len(rec_ids),
                "filas_primarias_sin_enlace":int((~df[ID].isin(official_homes)).sum()),
                "codigos_notacion_cientifica":int(df[code].str.contains(r"E[+-]\d+",case=False,regex=True).sum()),
                "filas_rapidas_mon_por_etiqueta":int((per_fast & monetary).sum()),
                "hogares_rapida_por_etiqueta":len(raw_ids),
                "filas_integradas_pago":len(integrated), "hogares_integrados_pago":len(ints),
                "hogares_solo_por_etiqueta":len(raw_ids-ints), "hogares_solo_en_integrada":len(ints-raw_ids),
                "hogares_unipersonales_con_compra":int(h.loc[h.index.isin(ints),"NUMPERS"].eq(1).sum()),
            }

    bench = official_totals(tab_path)
    comparisons = {}
    for c, expected in bench.items():
        got = float((h[c]*h.Fexp).sum())
        comparisons[c] = {"tabulado_2_1_3":expected,"replicado":got,"diferencia":got-expected}
        if abs(got-expected) >= 0.01:
            raise ValueError(f"No coincide con el tabulado: {c}")
    denominator = h.d1 + h.g111
    with_positive_denom = denominator.gt(0)
    all_domain = pd.Series(True,index=h.index)
    gmean = ratio(h.g111,h.Fexp,all_domain)
    shares = {group:{"filas_pago":int(purchases.tipo.eq(group).sum()),
                      "hogares":int(h.index.isin(purchases.loc[purchases.tipo.eq(group),ID]).sum()),
                      "porcentaje_ponderado_entre_compradores":round(100*ratio(
                          h.index.to_series().isin(purchases.loc[purchases.tipo.eq(group),ID]).astype(float),h.Fexp,fast_yn),4)}
              for group in FAST}
    p2 = set(purchases.loc[purchases.modulo.eq("Gastos Diarios"),ID])
    p3 = set(purchases.loc[purchases.modulo.eq("Gastos Personales"),ID])

    return {
        "fuentes":{"microdatos_sha256":digest(source),"tabulados_sha256":digest(tab_path)},
        "hogares":len(h),"claves_duplicadas":duplicate_house,"claves_vacias":blank_house,
        "exclusiones_hogares":0,"ponderadores_no_positivos":int(h.Fexp.le(0).sum()),
        "estratos":int(h.estrato.nunique()),"upm":int(h.Identif_upm.nunique()),
        "hogares_unipersonales":int(h.NUMPERS.eq(1).sum()),
        "bases_anchas":{"codigos_d1":len(food_cols),"codigos_g111":len(service_cols),"codigos_g112":len(acc_cols),
            "diferencias_maximas_usd":{c:float((h[c]-amount).abs().max()) for c,amount in rebuilt.items()},
            "hogares_diferencia_superior_0_01":{c:int((h[c]-amount).abs().gt(0.010001).sum()) for c,amount in rebuilt.items()},
            "diferencias_maximas_exactas_G111_mas_G112":float((h.d11-h.g111-h.g112).abs().max())},
        "tabulados":comparisons,"filas_base_integrada":code_format["total"],
        "codigos_8_digitos_en_integrada":code_format["ocho_digitos"],"filas_por_modulo":dict(modules),
        "lectura_composicion":people,"fuentes_de_compra":source_checks,"registros_candidatos":len(lines),
        "registros_monetarios_positivos":len(purchases),"registros_no_monetarios":int((~pay_form).sum()),
        "registros_pago_ambiguo":ambiguous_payment,"detalle_pago_ambiguo":exception_rows,"registros_sin_hogar":orphan_lines,
        "hogares_registro_positivo":int(fast_yn.sum()),"hogares_sin_registro_positivo":int((~fast_yn).sum()),
        "hogares_brecha_ancho_vs_integrado":diff_fast,
        "hogares_solo_diarios":len(p2-p3),"hogares_solo_personales":len(p3-p2),"hogares_ambos_modulos":len(p2&p3),
        "sensibilidad":{
            "hogares_sin_clasificar_si_falta_monto_en_su_unico_registro":int(unknown_purchase.sum()),
            "hogares_registro_positivo_sin_f2_en_unipersonales":int(no_single_f2_yn.sum()),
            "porcentaje_sin_f2_en_unipersonales":100*ratio(
                 no_single_f2_yn.astype(float), h.Fexp, all_domain),
        },
        "tipos":shares,
        "chequeos_puntuales":{
            "media_mensual_ponderada_g111_usd":gmean,
            "total_ponderado_g111_usd":float((h.g111*h.Fexp).sum()),
            "total_ponderado_denominador_d1_g111_usd":float((denominator*h.Fexp).sum()),
            "peso_presupuestario_pct":float(100*(h.g111*h.Fexp).sum()/(denominator*h.Fexp).sum()),
            "hogares_g111_cero":int(h.g111.eq(0).sum()),
            "hogares_denominador_cero":int((~with_positive_denom).sum()),
            "proporcion_registro_positivo_pct":100*ratio(fast_yn.astype(float),h.Fexp,all_domain),
        },
    }


if __name__ == "__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("microdatos",type=Path)
    cli.add_argument("tabulados",type=Path)
    cli.add_argument("salida",type=Path)
    args=cli.parse_args()
    result=audit(args.microdatos,args.tabulados)
    payload=json.dumps(result,indent=2,ensure_ascii=False)+"\n"
    args.salida.write_text(payload,encoding="utf-8")
    print(payload,end="")
