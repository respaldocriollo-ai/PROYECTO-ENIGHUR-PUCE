# Planteamiento y factibilidad documental · v0.1

## Propuesta aportada
- Tema: factores sociodemográficos asociados al gasto en comida fuera del hogar y comida rápida en hogares ecuatorianos, ENIGHUR 2024–2025.
- Pregunta original: ¿Qué características socioeconómicas y demográficas del hogar se asocian con el gasto en comida fuera del hogar y con la compra de comida rápida?
- Objetivo general original: identificar los factores del hogar asociados al gasto en alimentación fuera del hogar y en comida rápida en Ecuador.
- Objetivos específicos originales: estimar el gasto en comidas fuera del hogar y su peso en el gasto alimentario total, estimar la proporción de hogares que compran comida rápida y los tipos más frecuentes, comparar el gasto fuera del hogar según ingreso, área y región y analizar la asociación entre compra de comida rápida y las características del hogar.
- Aporte propuesto por el investigador: estimar el peso del gasto y caracterizar a los hogares compradores como insumo para políticas sobre oferta cerca de escuelas y lugares de trabajo y etiquetado de alimentos preparados. Posible crecimiento y escasez de estudios nacionales pendientes de sustento bibliográfico.

## Diseño recomendado
Estudio cuantitativo, observacional y transversal, con componentes descriptivo y analítico, mediante análisis secundario de la ENIGHUR 2024–2025. El operativo cubrió diciembre de 2024 a noviembre de 2025. La unidad de análisis propuesta es el hogar. El levantamiento distribuye entrevistas a lo largo del año y permite estimar patrones del periodo de la encuesta. Evaluar tendencias requeriría otra edición y armonización de definiciones. Las asociaciones estimadas serán transversales.

La guía describe cobertura nacional urbana y rural y un diseño probabilístico bietápico por conglomerados. Las 41.184 corresponden a viviendas de la muestra según la guía. El número de hogares analizables se establecerá tras revisar microdatos y elegibilidad. El diccionario documenta Identif_hog, Identif_upm, estrato, AREA y REGION en las bases de trabajo. La guía documenta FEXP_CAL. Verificar nombres, ponderador y dominios en los archivos efectivos. Estimar errores estándar e intervalos incorporando diseño y verificar precisión antes de reportar desagregaciones regionales.

## Formulación propuesta
- Título: Gasto en alimentación fuera del hogar y compra de comida rápida según características socioeconómicas y demográficas de los hogares ecuatorianos, ENIGHUR 2024–2025.
- Pregunta: ¿Qué características socioeconómicas y demográficas de los hogares ecuatorianos se asocian con el monto gastado en alimentación fuera del hogar y con la probabilidad de registrar al menos una compra de comida rápida durante el periodo de referencia de la encuesta?
- Objetivo general: estimar la asociación de las características socioeconómicas y demográficas del hogar con el monto del gasto en alimentación fuera del hogar y con el registro de compra de comida rápida en Ecuador, según la ENIGHUR 2024–2025.

| Objetivo específico propuesto | Indicador y estrategia inicial |
| --- | --- |
| 1. Estimar el gasto monetario en alimentación fuera del hogar y su participación en el gasto monetario alimentario total. | Media ponderada por hogar con ceros válidos incluidos y razón del total ponderado fuera del hogar sobre el total ponderado alimentario, en un periodo común. Esta razón estima la fracción del presupuesto alimentario agregado. |
| 2. Estimar la proporción de hogares con compra registrada de comida rápida e identificar los tipos más comprados. | Hogares elegibles con al menos una compra monetaria registrada sobre hogares elegibles con información válida. Clasificar tipos según proporción de hogares compradores que registraron cada tipo. Un hogar puede figurar en varios tipos. |
| 3. Comparar el gasto en alimentación fuera del hogar según ingreso, área y región, y estimar su asociación con las características del hogar. | Medias ponderadas y contrastes ajustados. Examinar la presencia de ceros y la asimetría antes de elegir modelo. Si procede, considerar dos partes y reportar diferencias ajustadas de gasto esperado incluyendo ceros. |
| 4. Estimar la asociación entre las características del hogar y la compra registrada de comida rápida. | Regresión para desenlace binario compatible con el diseño. Considerar probabilidades ajustadas y diferencias en puntos porcentuales. |

Covariables candidatas: ingreso del hogar por persona, composición y tamaño del hogar, presencia de menores, educación y edad de la persona de referencia, área urbana/rural y región. Precisar definición, disponibilidad, periodo y justificación antes del ajuste.

## Factibilidad documental y auditoría pendiente
- El F2, sección III, capta comidas preparadas consumidas, adquiridas o recibidas conjuntamente. Deriva los gastos de hogares unipersonales al F3. El F3, sección I, capta gastos personales fuera del hogar de personas de 12 años o más. Integrar mediante Identif_hog aplicando reglas de cobertura, periodos y exclusión de duplicados. Verificar metodología de mensualización. Usar preferentemente el agregado monetario oficial si reproduce el indicador de interés. La proporción de compradores describe el registro en la ventana observada, incluso cuando los montos se conviertan a moneda por mes.
- El diccionario Gastos_hmon distingue diez variables candidatas de comida rápida, c11111201–04 y c11111299, c11112201–04 y c11112299, con y sin servicio de mesero. Las categorías incluyen hamburguesas/hot dogs, pizzas, pollo, salchipapas y afines, y otros. Confirmar su correspondencia con F2/F3, tipos combinados, cobertura y registros efectivos. Excluir pizzas congeladas y otros productos envasados ajenos a la definición de servicio. Conservar solo compras monetarias al estimar compra y excluir regalos o imputaciones.
- Delimitar los servicios alimentarios incluidos en el numerador y excluir alojamiento. Explicitar tratamiento de bebidas, propinas, catering y entregas. El denominador monetario debe incluir alimentación dentro y fuera del hogar sin doble conteo. Verificar clasificación oficial y contrastar con tabulados comparables.
- Auditar unión por hogar, hogares unipersonales, no respuesta frente a cero válido, consistencia entre códigos y montos, tiempo de referencia, disponibilidad de variables y precisión en dominios. Revisar sintaxis del INEC y contrastar un agregado con un tabulado publicado antes de modelar. Ninguna estimación fue ejecutada en esta revisión.

## Aporte defendible
La investigación aportaría estimaciones nacionales del peso presupuestario de la alimentación fuera del hogar y del perfil de los hogares que registran compras de comida rápida. Las estimaciones pueden orientar prioridades de investigación y discusión sobre entornos alimentarios. Regular oferta cerca de escuelas o lugares de trabajo exigiría evidencia geográfica de establecimientos y exposición. Evaluar etiquetado exigiría evidencia nutricional y de intervención. Sustentar con literatura la novedad y el presunto crecimiento. Interpretar gasto y compras como comportamiento económico del hogar. Medir consumo individual o calidad de dieta requeriría otras variables.

## Fuentes primarias consultadas
- [Página ENIGHUR del INEC](https://www.ecuadorencifras.gob.ec/encuesta-nacional-de-ingresos-y-gastos-de-los-hogares-urbanos-y-rurales/)
- [Guía de bases, ficha técnica y tablas 31 y 50](https://www.ecuadorencifras.gob.ec/documentos/web-inec/Estadisticas_Sociales/enighur/2024-2025/Guia_uso_base_de_datos.pdf)
- [Formularios oficiales F2 y F3](https://www.ecuadorencifras.gob.ec/documentos/web-inec/Estadisticas_Sociales/enighur/2024-2025/formularios.zip)
- [Diccionarios v1, hoja Gastos_hmon y hojas de bases primarias](https://www.ecuadorencifras.gob.ec/documentos/web-inec/Estadisticas_Sociales/enighur/2024-2025/diccionario_de_variables_v1.zip)
