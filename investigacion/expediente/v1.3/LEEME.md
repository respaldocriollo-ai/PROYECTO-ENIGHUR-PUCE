# Expediente ENIGHUR–PUCE · v1.3

Paquete editable para revisión del equipo y tutor. Los documentos institucionales conservan sus formatos de base. El protocolo Vancouver es la copia prevista para revisión del Doc. 4.1; APA 7 se entrega como copia académica. Esta versión simplifica la explicación metodológica principal y asigna funciones complementarias a Jamovi y R.

## Archivos

- `Protocolo_ENIGHUR_Vancouver_v1.1_2026-12-10.docx`: Doc. 4.1 de trabajo para revisión institucional.
- `Protocolo_ENIGHUR_APA7_v1.1_2026-12-10.docx`: copia con citación APA 7.
- `Doc_1_Carta_de_solicitud_v1.0_2026-12-09.docx`
- `Doc_2_Datos_generales_v1.2_2026-12-10.docx`: recursos indican Jamovi para revisión inicial y R para análisis de encuesta compleja.
- `Doc_3_Responsabilidad_y_compromiso_v1.1_2026-12-09.docx`
- `Doc_6_Cronograma_v1.0_2026-12-09.docx`
- `Anexo_Presupuesto_v1.0_2026-12-09.docx`
- `Anexo_Plan_de_analisis_v1.1_2026-12-10.docx`: reglas detalladas, código, diseño y modelos reproducibles.
- `Matriz_ENIGHUR_v1.2_2026-12-10.xlsx`: hojas de instrucciones, diccionario, reglas, ejemplo ficticio y base vacía para revisar en Jamovi y exportar a R. Esta copia no incluye la pestaña Auditoría; la matriz interna v1.1 con esa pestaña se conserva aparte.
- `Guia_explicativa_ENIGHUR_para_presentacion_v1.1_2026-12-10.pdf` y `.docx`: guía didáctica revisada de la pregunta, los objetivos, F2/F3, integración de datos, diseño muestral, herramientas y límites; incluye una síntesis para 6 diapositivas, un prompt reutilizable y reseñas breves de los artículos más relevantes. Distingue el antecedente empírico ecuatoriano (Meneses) del apoyo metodológico para integración hogar/persona (Fiedler y Yadav), y aclara que ninguno valida por sí solo el estudio.

## División de herramientas

Jamovi se usará para revisar la estructura de la base, los tipos de variables, detectar inconsistencias y preparar tablas y gráficos exploratorios. R, con el paquete `survey`, se usará para las estimaciones nacionales, las comparaciones y los modelos finales que deban respetar el diseño ENIGHUR mediante `Fexp`, `estrato` e `Identif_upm`. No se presentarán los análisis exploratorios de Jamovi como estimaciones finales ponderadas.

Para el flujo de trabajo: copiar una fila por hogar en `Base para jamovi`, conservar identificadores/estrato/UPM como texto y `Fexp` como decimal, mantener faltantes vacíos y ceros válidos como cero, exportar esa hoja como CSV UTF-8 y abrirla en Jamovi. Para el análisis inferencial, aplicar el plan de R del anexo y guardar los scripts y versiones de software. La base se entrega vacía para completar tras la autorización ética correspondiente.

## Revisión realizada

- Se conservaron el título, la pregunta y los objetivos vigentes.
- Se simplificaron las secciones de integración, desenlaces, faltantes y análisis del protocolo; las reglas exactas de códigos y verificaciones se mantienen en el anexo.
- Se verificó concordancia entre los dos protocolos, el plan de análisis, el Doc. 2 y las instrucciones de la matriz.
- Se conservan peso, estrato, UPM, F2/F3, sensibilidad en hogares unipersonales, ceros/faltantes, modelos y enfoque transversal.
- El presupuesto de USD 9.970, el cronograma febrero–mayo de 2027 si la aprobación llega en enero, y las 225 horas por investigador no se modificaron.
- No se ejecutaron modelos con datos reales.

## Pendientes antes de enviar o firmar

Completar tutor/director al ser asignado, programa y formación, correos personales, ORCID y hojas de vida; confirmar sede y fecha; incluir la carta facultativa de aprobación del tema; revisar declaraciones y firmas; verificar los respaldos de costos. El paquete es editable para revisión y no acredita aprobación del CEISH ni está firmado para envío.
