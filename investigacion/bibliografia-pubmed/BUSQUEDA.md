# Estrategia y registro de búsqueda PubMed

**Ejecución** · 9 de diciembre de 2026, America/Guayaquil. PubMed (NCBI E-utilities ESearch y EFetch). Orden por relevancia, sin restricción de idioma y con Free full text y fecha de publicación 2000-01-01 a 2026-12-09. Se eligió este intervalo para combinar antecedentes regionales y encuestas más recientes.

**Pregunta institucional** · ¿Qué características socioeconómicas y demográficas del hogar se asocian con el gasto en comida fuera del hogar y con la compra de comida rápida?

**Conceptos** · Hogares, ingreso, educación, área, región y composición. Dos desenlaces, gasto monetario en alimentación fuera del hogar y compra de comida rápida. Las búsquedas combinan términos libres y MeSH. Se amplió el alcance con una búsqueda ecuatoriana de contexto para identificar trabajos sobre la misma fuente aunque su desenlace fuera diferente.

| ID | Propósito | Resultados |
| --- | --- | ---: |
| B1_Ecuador | Ecuador, gasto y entorno | 16 |
| B2_Region | América Latina, comer fuera y comida rápida | 255 |
| B3_Gasto | Gasto fuera del hogar y características | 284 |
| B4_Compra | Compra de comida rápida y características | 346 |
| B5_ContextoEcuador | Contexto socioeconómico en Ecuador | 51 |

Hubo 952 coincidencias entre las cinco consultas y 869 PMID únicos tras deduplicar por identificador (83 solapamientos). Se recuperaron los metadatos de 868 artículos. El PMID 33211448 corresponde a un registro de libro y quedó fuera del conjunto de artículos. Se priorizaron títulos y resúmenes por cercanía del desenlace, unidad de análisis, encuesta y región, y se revisó el texto completo de la selección. Se incluyeron 15 fuentes. La selección es dirigida, con un revisor y una sola base bibliográfica. Los 854 registros fuera de la selección incluyen registros no priorizados. No se documentó una exclusión individual exhaustiva ni se pretende una revisión sistemática.

**Criterios.** Prioridad para estudios que cuantifican compra o gasto, con hogares o comparadores nacionales/regionales. Complementos metodológicos sobre medición y fuentes ecuatorianas sobre adquisiciones o decisiones alimentarias. Acceso verificado por descarga gratuita del texto completo. Los registros sobre calidad nutricional, resultados clínicos o ambiente general sin aportes directos se consideraron de menor prioridad. Se mantuvo un número acotado de estudios de contexto para el protocolo.

**Nota sobre PubMed.** En B1–B3, ESearch avisó que la frase exacta `"food consumed away from home"[tiab]` no estaba en su índice de frases. Se registraron tal cual la consulta enviada, la traducción efectuada por PubMed y la advertencia en los JSON originales. Los otros sinónimos del bloque permanecieron disponibles. Los conteos corresponden a esta ejecución y pueden cambiar.

**Trazabilidad.** [Ecuaciones en JSON](bitacora-busqueda/ecuaciones.json) · [PMID únicos y consultas de procedencia](bitacora-busqueda/pmid_deduplicados.json) · [Selección final](bitacora-busqueda/seleccion.json) · [Inventario](inventario.csv) · [Cribado](bitacora-busqueda/cribado.csv).

## Ecuaciones enviadas

### B1_Ecuador

[Abrir en PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%28%22Ecuador%22%5BMeSH+Terms%5D+OR+Ecuador%5Btiab%5D+OR+Ecuadorian%2A%5Btiab%5D%29+AND+%28%28%22food+away+from+home%22%5Btiab%5D+OR+%22food-away-from-home%22%5Btiab%5D+OR+%22eating+out%22%5Btiab%5D+OR+%22eating+away+from+home%22%5Btiab%5D+OR+%22meals+away+from+home%22%5Btiab%5D+OR+%22out-of-home+eating%22%5Btiab%5D+OR+%22food+consumed+away+from+home%22%5Btiab%5D+OR+%22food+prepared+away+from+home%22%5Btiab%5D+OR+%22out-of-home+food%22%5Btiab%5D+OR+%22away-from-home+food%22%5Btiab%5D%29+OR+%28%22Fast+Foods%22%5BMeSH+Terms%5D+OR+%22fast+food%22%5Btiab%5D+OR+%22fast+foods%22%5Btiab%5D+OR+takeaway%5Btiab%5D+OR+takeout%5Btiab%5D%29+OR+%22food+expenditure%22%5Btiab%5D+OR+%22food+expenditures%22%5Btiab%5D+OR+%22food+purchases%22%5Btiab%5D+OR+%22food+environment%22%5Btiab%5D%29+AND+%28free+full+text%5Bsb%5D+AND+%28%222000%2F01%2F01%22%5BDate+-+Publication%5D+%3A+%222026%2F12%2F09%22%5BDate+-+Publication%5D%29%29) · [Respuesta original de ESearch](bitacora-busqueda/B1_Ecuador.json)

```text
("Ecuador"[MeSH Terms] OR Ecuador[tiab] OR Ecuadorian*[tiab]) AND (("food away from home"[tiab] OR "food-away-from-home"[tiab] OR "eating out"[tiab] OR "eating away from home"[tiab] OR "meals away from home"[tiab] OR "out-of-home eating"[tiab] OR "food consumed away from home"[tiab] OR "food prepared away from home"[tiab] OR "out-of-home food"[tiab] OR "away-from-home food"[tiab]) OR ("Fast Foods"[MeSH Terms] OR "fast food"[tiab] OR "fast foods"[tiab] OR takeaway[tiab] OR takeout[tiab]) OR "food expenditure"[tiab] OR "food expenditures"[tiab] OR "food purchases"[tiab] OR "food environment"[tiab]) AND (free full text[sb] AND ("2000/01/01"[Date - Publication] : "2026/12/09"[Date - Publication]))
```

### B2_Region

[Abrir en PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%28%22Latin+America%22%5BMeSH+Terms%5D+OR+%22South+America%22%5BMeSH+Terms%5D+OR+%22Latin+America%22%5Btiab%5D+OR+Brazil%5Btiab%5D+OR+Brasil%5Btiab%5D+OR+Mexico%5Btiab%5D+OR+Chile%5Btiab%5D+OR+Colombia%5Btiab%5D+OR+Peru%5Btiab%5D+OR+Argentina%5Btiab%5D+OR+Ecuador%5Btiab%5D%29+AND+%28%28%22food+away+from+home%22%5Btiab%5D+OR+%22food-away-from-home%22%5Btiab%5D+OR+%22eating+out%22%5Btiab%5D+OR+%22eating+away+from+home%22%5Btiab%5D+OR+%22meals+away+from+home%22%5Btiab%5D+OR+%22out-of-home+eating%22%5Btiab%5D+OR+%22food+consumed+away+from+home%22%5Btiab%5D+OR+%22food+prepared+away+from+home%22%5Btiab%5D+OR+%22out-of-home+food%22%5Btiab%5D+OR+%22away-from-home+food%22%5Btiab%5D%29+OR+%28%22Fast+Foods%22%5BMeSH+Terms%5D+OR+%22fast+food%22%5Btiab%5D+OR+%22fast+foods%22%5Btiab%5D+OR+takeaway%5Btiab%5D+OR+takeout%5Btiab%5D%29%29+AND+%28sociodemographic%2A%5Btiab%5D+OR+socioeconomic%2A%5Btiab%5D+OR+household%2A%5Btiab%5D+OR+income%5Btiab%5D+OR+education%5Btiab%5D+OR+expenditure%2A%5Btiab%5D+OR+purchas%2A%5Btiab%5D+OR+spending%5Btiab%5D%29+AND+%28free+full+text%5Bsb%5D+AND+%28%222000%2F01%2F01%22%5BDate+-+Publication%5D+%3A+%222026%2F12%2F09%22%5BDate+-+Publication%5D%29%29) · [Respuesta original de ESearch](bitacora-busqueda/B2_Region.json)

```text
("Latin America"[MeSH Terms] OR "South America"[MeSH Terms] OR "Latin America"[tiab] OR Brazil[tiab] OR Brasil[tiab] OR Mexico[tiab] OR Chile[tiab] OR Colombia[tiab] OR Peru[tiab] OR Argentina[tiab] OR Ecuador[tiab]) AND (("food away from home"[tiab] OR "food-away-from-home"[tiab] OR "eating out"[tiab] OR "eating away from home"[tiab] OR "meals away from home"[tiab] OR "out-of-home eating"[tiab] OR "food consumed away from home"[tiab] OR "food prepared away from home"[tiab] OR "out-of-home food"[tiab] OR "away-from-home food"[tiab]) OR ("Fast Foods"[MeSH Terms] OR "fast food"[tiab] OR "fast foods"[tiab] OR takeaway[tiab] OR takeout[tiab])) AND (sociodemographic*[tiab] OR socioeconomic*[tiab] OR household*[tiab] OR income[tiab] OR education[tiab] OR expenditure*[tiab] OR purchas*[tiab] OR spending[tiab]) AND (free full text[sb] AND ("2000/01/01"[Date - Publication] : "2026/12/09"[Date - Publication]))
```

### B3_Gasto

[Abrir en PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%28%22food+away+from+home%22%5Btiab%5D+OR+%22food-away-from-home%22%5Btiab%5D+OR+%22eating+out%22%5Btiab%5D+OR+%22eating+away+from+home%22%5Btiab%5D+OR+%22meals+away+from+home%22%5Btiab%5D+OR+%22out-of-home+eating%22%5Btiab%5D+OR+%22food+consumed+away+from+home%22%5Btiab%5D+OR+%22food+prepared+away+from+home%22%5Btiab%5D+OR+%22out-of-home+food%22%5Btiab%5D+OR+%22away-from-home+food%22%5Btiab%5D%29+AND+%28expenditure%2A%5Btiab%5D+OR+spending%5Btiab%5D+OR+purchas%2A%5Btiab%5D+OR+income%5Btiab%5D+OR+socioeconomic%2A%5Btiab%5D+OR+sociodemographic%2A%5Btiab%5D%29+AND+%28free+full+text%5Bsb%5D+AND+%28%222000%2F01%2F01%22%5BDate+-+Publication%5D+%3A+%222026%2F12%2F09%22%5BDate+-+Publication%5D%29%29) · [Respuesta original de ESearch](bitacora-busqueda/B3_Gasto.json)

```text
("food away from home"[tiab] OR "food-away-from-home"[tiab] OR "eating out"[tiab] OR "eating away from home"[tiab] OR "meals away from home"[tiab] OR "out-of-home eating"[tiab] OR "food consumed away from home"[tiab] OR "food prepared away from home"[tiab] OR "out-of-home food"[tiab] OR "away-from-home food"[tiab]) AND (expenditure*[tiab] OR spending[tiab] OR purchas*[tiab] OR income[tiab] OR socioeconomic*[tiab] OR sociodemographic*[tiab]) AND (free full text[sb] AND ("2000/01/01"[Date - Publication] : "2026/12/09"[Date - Publication]))
```

### B4_Compra

[Abrir en PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%28%22Fast+Foods%22%5BMeSH+Terms%5D+OR+%22fast+food%22%5Btiab%5D+OR+%22fast+foods%22%5Btiab%5D+OR+takeaway%5Btiab%5D+OR+takeout%5Btiab%5D%29+AND+%28purchas%2A%5Btiab%5D+OR+expenditure%2A%5Btiab%5D+OR+spending%5Btiab%5D+OR+%22fast+food+consumption%22%5Btiab%5D%29+AND+%28%22households%22%5Btiab%5D+OR+sociodemographic%2A%5Btiab%5D+OR+socioeconomic%2A%5Btiab%5D+OR+%22income%22%5Btiab%5D+OR+%22food+budget%22%5Btiab%5D%29+AND+%28free+full+text%5Bsb%5D+AND+%28%222000%2F01%2F01%22%5BDate+-+Publication%5D+%3A+%222026%2F12%2F09%22%5BDate+-+Publication%5D%29%29) · [Respuesta original de ESearch](bitacora-busqueda/B4_Compra.json)

```text
("Fast Foods"[MeSH Terms] OR "fast food"[tiab] OR "fast foods"[tiab] OR takeaway[tiab] OR takeout[tiab]) AND (purchas*[tiab] OR expenditure*[tiab] OR spending[tiab] OR "fast food consumption"[tiab]) AND ("households"[tiab] OR sociodemographic*[tiab] OR socioeconomic*[tiab] OR "income"[tiab] OR "food budget"[tiab]) AND (free full text[sb] AND ("2000/01/01"[Date - Publication] : "2026/12/09"[Date - Publication]))
```

### B5_ContextoEcuador

[Abrir en PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%28%22Ecuador%22%5BMeSH+Terms%5D+OR+Ecuador%5Btiab%5D+OR+Ecuadorian%2A%5Btiab%5D%29+AND+%28%22food+access%22%5Btiab%5D+OR+%22dietary+patterns%22%5Btiab%5D+OR+%22household+food%22%5Btiab%5D+OR+%22food+consumption%22%5Btiab%5D+OR+%22food+consumption+expenditure%22%5Btiab%5D+OR+%22dietary+intake%22%5Btiab%5D%29+AND+%28household%2A%5Btiab%5D+OR+socioeconomic%2A%5Btiab%5D+OR+income%5Btiab%5D+OR+%22national+survey%22%5Btiab%5D%29+AND+%28free+full+text%5Bsb%5D+AND+%28%222000%2F01%2F01%22%5BDate+-+Publication%5D+%3A+%222026%2F12%2F09%22%5BDate+-+Publication%5D%29%29) · [Respuesta original de ESearch](bitacora-busqueda/B5_ContextoEcuador.json)

```text
("Ecuador"[MeSH Terms] OR Ecuador[tiab] OR Ecuadorian*[tiab]) AND ("food access"[tiab] OR "dietary patterns"[tiab] OR "household food"[tiab] OR "food consumption"[tiab] OR "food consumption expenditure"[tiab] OR "dietary intake"[tiab]) AND (household*[tiab] OR socioeconomic*[tiab] OR income[tiab] OR "national survey"[tiab]) AND (free full text[sb] AND ("2000/01/01"[Date - Publication] : "2026/12/09"[Date - Publication]))
```
