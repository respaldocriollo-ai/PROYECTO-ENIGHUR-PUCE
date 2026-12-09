# Cómo repetir la auditoría ENIGHUR 2024–2025

Esta guía acompaña la matriz Excel y las dos diapositivas del flujo. Los pasos usan el paquete CSV v1 del INEC. Las cifras corresponden a una auditoría descriptiva inicial del proyecto y no incluyen intervalos de confianza ni modelos ajustados.

## 1. Descargar y reconocer los archivos

- [Página original de la encuesta](https://www.ecuadorencifras.gob.ec/encuesta-nacional-de-ingresos-y-gastos-de-los-hogares-urbanos-y-rurales/)
- [Microdatos CSV v1](https://www.ecuadorencifras.gob.ec/documentos/web-inec/Estadisticas_Sociales/enighur/2024-2025/DATOS_ABIERTOS_ENIGHUR_v1.zip) · [Tabulados v1](https://www.ecuadorencifras.gob.ec/documentos/web-inec/Estadisticas_Sociales/enighur/2024-2025/Tabulados_v1.zip) · [Diccionario](https://www.ecuadorencifras.gob.ec/documentos/web-inec/Estadisticas_Sociales/enighur/2024-2025/diccionario_de_variables_v1.zip)
- [Guía de uso](https://www.ecuadorencifras.gob.ec/documentos/web-inec/Estadisticas_Sociales/enighur/2024-2025/Guia_uso_base_de_datos.pdf) · [Formularios F1, F2 y F3](https://www.ecuadorencifras.gob.ec/documentos/web-inec/Estadisticas_Sociales/enighur/2024-2025/formularios.zip) · [Sintaxis oficial](https://www.ecuadorencifras.gob.ec/documentos/web-inec/Estadisticas_Sociales/enighur/2024-2025/Sintaxis_v1.zip)

Guarda los ZIP originales y trabaja en una copia. Dentro de «Bases de trabajo_csv», ubica estos tres archivos.

| Archivo | Unidad y utilidad |
| --- | --- |
| ENIGHUR25_HOGARES_AGREGADOS.csv | Una fila por hogar. Padrón, variables del diseño, características del hogar y agregados de gasto. |
| ENIGHUR2025_GASTOS_HMO.csv | Una fila por hogar. Gastos monetarios detallados por producto, distribuidos en columnas. |
| ENIGHUR2025_GASTOS_V.csv | Varias filas por hogar. Registros integrados por tipo de gasto, con código CCIF y monto monetario. |

Para reproducir la comprobación por módulo, en «Bases primarias_csv» abre ENIGHUR_F2_GDIARIOS_SECCION3.csv y ENIGHUR_F3_GPERSONALES.csv. Sus códigos de productos en los CSV se exportaron en notación científica. Para esta comprobación usa sus **etiquetas** y su valor monetario. Para filtrar los códigos exactos usa la base integrada.

## 2. Importar en Power Query

En Excel, ve a **Datos → Obtener datos → Desde texto/CSV → Transformar datos**. Revisa el separador de cada archivo. Declara `Identif_hog`, `Identif_upm`, `estrato` y `codccif` como texto antes de cambiar tipos. Si Power Query añadió un paso automático «Tipo cambiado», quítalo antes de ajustar esos campos. En el padrón, los montos y pesos usan coma decimal. En el detalle, los montos usan punto. Elige la configuración regional correspondiente al convertir montos.

No cargues todas las filas de GASTOS_V en una hoja de Excel: contiene **3.949.767** filas. Filtra dentro de Power Query y carga solo el subconjunto o el resultado agrupado. Para repetir la auditoría en Python, el script lee directamente los ZIP.

## 3. Verificar un hogar por fila y reproducir el tabulado

1. En el padrón y en GASTOS_HMO, agrupa por `Identif_hog` y cuenta filas. La clave aparece una vez por archivo y los conjuntos de claves coinciden. Esta revisión encontró **35.398 hogares**, sin claves vacías, repetidas ni ponderadores no positivos. El padrón permaneció intacto.
2. En el padrón, crea `Fexp × d1` y `Fexp × d11`. Suma ambas columnas y compara con la columna Nacional del **Cuadro 2.1.3** del XLSX oficial.
3. Para una comprobación independiente, sumamos las columnas por producto de GASTOS_HMO, separando los prefijos de alimentos (`c1` con siete dígitos de código), comidas y bebidas (`c111` con ocho dígitos de código) y alojamiento (`c112` con ocho dígitos). Ninguna diferencia por hogar superó USD 0,01. La igualdad de control es `d11 = g111 + g112`.

| Control | Publicado por INEC | Cálculo reproducido |
| --- | ---: | ---: |
| d1, alimentos y bebidas no alcohólicas | USD 778.733.636,70 | USD 778.733.636,70 |
| d11, restaurantes y alojamiento | USD 328.713.241,02 | USD 328.713.241,02 |

## 4. Identificar la compra registrada de comida rápida

1. En GASTOS_V, filtra los diez códigos de la hoja **Códigos rápidos**. Verifica las **14.514 filas** candidatas.
2. Conserva para el indicador las filas con `forma` entre 1 y 7, `pago > 0` y `valor_monetario > 0`. Se separaron **439** transacciones no monetarias y **1** fila con forma de pago y valor monetario faltante. Esa fila queda marcada para revisión, aunque indique pago. El monto imputado en regalos u otras adquisiciones se conserva en el original.
3. Se obtuvieron **14.074 filas monetarias**. Al agrupar por hogar, quedaron **9.670 hogares** con registro positivo. Para el indicador general, crea una fila por hogar comprador y cruza con el padrón. Para los tipos, agrupa por hogar y tipo. Un hogar puede aparecer en varios tipos.
4. Comprobamos que los hogares con registro positivo coincidían exactamente con el indicador derivado de las diez columnas de GASTOS_HMO. También contrastamos filas y conjuntos de hogares con las etiquetas `GD1301E` y `GP01D` de F2 y F3 y sus montos `GD1312` y `GP13`. Coincidieron los conjuntos en los dos módulos. En el padrón, **25.728 hogares** carecen de registro positivo. Esa categoría se refiere a la base y las ventanas observadas. No prueba ausencia de compra habitual.

| Procedencia de compras válidas | Registros | Hogares por módulo |
| --- | ---: | ---: |
| F2 · gastos diarios del hogar | 2.425 | 2.047 |
| F3 · gastos personales | 11.649 | 8.341 |

Los **718 hogares** observados en ambos módulos se cuentan una vez. El formulario de F2 remite a los hogares unipersonales a F3. Aun así, **62 hogares** marcados como unipersonales tienen compras válidas en F2 en los archivos publicados. Se mantuvieron mientras se verifica su procedencia. Al omitir F2 en unipersonales como sensibilidad, el conteo cambia a **9.620** y la proporción ponderada a **27,14 %**. El resultado principal conserva ambos módulos.

## 5. Calcular los indicadores con la matriz de Excel

Practica primero en la hoja **Ejemplo ficticio**. Usa el factor de expansión `Fexp` para multiplicar el monto o indicador de cada hogar y suma esos productos.

| Indicador provisional | Cálculo | Valor de comprobación |
| --- | --- | ---: |
| Gasto mensual promedio en servicios de comidas y bebidas | SUMA(Fexp × g111) / SUMA(Fexp) | USD 59,66 |
| Participación de servicios en gasto monetario alimentario | SUMA(Fexp × g111) / SUMA(Fexp × (d1 + g111)) | 29,50 % |
| Hogares con registro monetario positivo de comida rápida | SUMA(Fexp × indicador de registro) / SUMA(Fexp) | 27,26 % |

El numerador provisional es `g111`, servicios de comidas y bebidas, sin alojamiento. Mantiene la clasificación oficial amplia. Falta decidir cómo tratar bebidas, propinas, reparto y otros servicios para la versión definitiva de la pregunta. Los ceros de gasto válidos permanecen en la media. Los hogares con gasto alimentario total cero no se usan para definir una razón individual. La razón de sumas de este cuadro tiene otro denominador y conserva sus aportes nulos.

Para derivar presencia de menores, se puede cruzar `P04` de F1 Personas por hogar y agrupar edades de 0 a 17 años. El contraste de cantidad de personas y `NUMPERS` se registra en la auditoría. La codificación final de composición familiar y los contrastes por ingreso, área y región se preespecificarán antes del ajuste.

## Reproducción en Python

Con Python, pandas, NumPy y openpyxl instalados, guarda los dos ZIP descargados en una carpeta local y ejecuta:

```text
python auditar.py "DATOS_ABIERTOS_ENIGHUR_v1.zip" "Tabulados_v1.zip" "mi_auditoria.json"
```

El [registro de auditoría](auditoria_v0.1.json) conserva los conteos, diferencias, huellas SHA-256 de las fuentes y controles de sensibilidad. La salida es agregada y no contiene identificadores de hogar. La inferencia del estudio requerirá incorporar estratos y unidades primarias de muestreo además de los pesos.
