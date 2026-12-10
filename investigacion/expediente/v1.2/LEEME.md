# Expediente ENIGHUR–PUCE · v1.2

Versión revisada para el equipo y el tutor. Los documentos editables mantienen las plantillas oficiales del CEISH-PUCE. La versión de cada archivo figura en su nombre.

| Archivo | Uso |
|---|---|
| Protocolo Vancouver | Documento 4.1 para revisión institucional. |
| Protocolo APA 7 | Copia académica con la misma metodología y citación APA 7. |
| Doc. 1 | Carta de solicitud. Firma del investigador principal. |
| Doc. 2 | Datos generales del equipo y financiamiento. Costo económico estimado de USD 9.970, autofinanciado. |
| Doc. 3 | Compromiso del investigador principal. Plazo de 30 días para notificar el inicio y de 30 días para notificar la culminación. |
| Doc. 6 | Cronograma de febrero a mayo de 2027 si el CEISH aprueba en enero. 225 horas por investigador. |
| Anexo de presupuesto | Valorización del trabajo y detalle de recursos tecnológicos. |
| Anexo de plan de análisis | Reglas previas al ajuste de modelos, controles de cobertura y diseño muestral. |
| Matriz Excel | Instrumento de extracción y diccionario. La pestaña Base para jamovi reúne las 32 columnas de la plantilla por hogar. |

Los Docs. 1, 2 y 3 con cédulas, teléfonos y correos institucionales están en el [expediente cifrado](https://github.com/respaldocriollo-ai/PROYECTO-ENIGHUR-PUCE/raw/refs/heads/main/respaldos/Expediente_ENIGHUR_PUCE_v1.2_2026-12-09.zip.age). Se abren con la identidad privada de age. [Instrucciones para Windows](https://github.com/respaldocriollo-ai/PROYECTO-ENIGHUR-PUCE/blob/main/respaldos/README.md).

## Preparar la base en jamovi

1. En una copia de trabajo del Excel, abre la primera hoja, **Base para jamovi**, y pega los datos consolidados como valores desde la fila 2. Usa una fila por hogar. Los encabezados tienen comentarios con el tipo de variable recomendado.
2. Conserva `id_hogar`, `estrato` e `Identif_upm` como texto para preservar los códigos y los ceros iniciales. Mantén `Fexp` como decimal. Usa celdas vacías para faltantes y conserva el cero donde es válido.
3. Con esa hoja seleccionada, guarda una copia como CSV UTF-8 y ábrela en jamovi. Revisa los tipos de las columnas y que el identificador coincida con la clave original. Conserva el Excel para consultar el diccionario y las reglas.
4. Usa jamovi para explorar la base. Para las estimaciones ponderadas y los modelos, aplica en R el plan de encuesta con `Fexp`, `estrato` e `Identif_upm`, mediante el paquete `survey`.

La hoja de importación se entrega vacía y conserva la estructura de la base analítica aprobada. La base se completará con los indicadores ya derivados según el plan.

## Resultado de la revisión del expediente

- **Doc. 3.** Se corrigieron los dos plazos a «treinta (30) días», según confirmó el investigador. Corresponden a la notificación con el acta de inicio y a la notificación con el informe final.
- **Doc. 2.** Se indicó «NO APLICA» en el apartado de asistente técnico. La cobertura nacional corresponde a la encuesta. La plantilla pide el lugar de ejecución del proyecto, que queda por confirmar. El análisis es de datos secundarios y se realizará sin trabajo de campo.
- **Protocolos.** Se comprobaron el título, la pregunta, los cinco objetivos, las 18 referencias de cada versión y los límites de la PUCE. Se renderizaron ambos Word con siete páginas de cuerpo y dos de anexos. Las secciones de resumen, problema, justificación y marco teórico tienen 186, 183, 203 y 573 palabras en Vancouver. En APA 7 tienen 186, 195, 218 y 627. Los máximos son 300, 300, 300 y 1.500, respectivamente.
- **Presupuesto y cronograma.** Se comprobaron USD 4.725 de trabajo valorizado por persona y USD 9.970 de costo económico total. Las horas por entregable son 100, 165, 105 y 80. Cada investigador suma 225 horas.
- **Matriz y análisis.** Se comprobó la correspondencia de los cinco objetivos con el protocolo y el cronograma, los diez códigos CCIF y el recálculo del ejemplo ficticio en la revisión anterior. En v1.2 se comprobó que los encabezados de la nueva hoja están en la primera fila y coinciden con Plantilla hogares. El plan registra la integración F2/F3, los faltantes, la sensibilidad en unipersonales y el diseño muestral. Los resultados del estudio se estimarán durante la ejecución.

## Pendientes para la revisión institucional

- Completar el tutor o director cuando se designe, el programa, la formación registrada y los correos personales. Incorporar hojas de vida, ORCID y la carta facultativa de aprobación del tema de investigación.
- Confirmar la sede de ejecución para el Doc. 2, así como el lugar y la fecha de envío. Revisar las declaraciones y añadir las firmas donde corresponda.
- Confirmar la fecha de inicio según la aprobación del CEISH y reunir los respaldos de los costos tecnológicos estimados.
- Usar la versión Vancouver del Doc. 4.1 para el trámite. El protocolo explica por qué el consentimiento individual no aplica al uso de datos públicos sin contacto con hogares. La guía solicita PDF separados y firmados para el envío formal. Este paquete está preparado para revisión y edición.
