# Metodología y estadística

## Formulación y ruta
Delimitar problema y vacío sustentado, relevancia, población, contexto y factibilidad. Emplear PECO, PICO u otra estructura solo cuando se ajuste a la pregunta. No imponer una revisión sistemática ni un diseño causal a una investigación descriptiva.

Construir una matriz de coherencia con pregunta, objetivo general, objetivos específicos, hipótesis si aplica, diseño, unidad, variables, estimando y análisis. Distinguir descripción, asociación, predicción y causalidad. Explicar alternativas y sus límites antes de recomendar.

Confirmar normativa y rúbrica del posgrado. Registrar tutor institucional, entregables y fechas cuando el usuario los aporte; no inferirlos del nombre del repositorio.

## ENIGHUR y datos secundarios
Antes de analizar, identificar edición/año, institución productora, documentación oficial, licencia, cobertura, archivos y versión. El nombre del proyecto no acredita disponibilidad de datos.

Verificar:
- Unidades de vivienda, hogar y persona; claves y cardinalidad de cruces, duplicados y denominadores.
- Marco y diseño muestral, ponderadores, estratos, unidades primarias, dominio y correcciones pertinentes. Usar métodos de encuesta compleja para inferencia cuando corresponda. No calcular errores estándar como muestra aleatoria simple por defecto.
- Universos de cada pregunta, saltos, códigos de no respuesta y faltantes; ceros reales frente a ausencia de dato.
- Periodos de referencia y unidades monetarias, periodicidad, deflactores, composición del hogar y escalas de equivalencia si aplican.
- No tratar registros de gastos como hogares independientes. Para subpoblaciones, usar estimación de dominios que conserve el diseño cuando el método lo requiera.
- No generalizar fuera de la población y periodo cubiertos ni presentar ponderaciones incompatibles como intercambiables.

## Plan previo a resultados
Especificar estimando, desenlaces, exposiciones, covariables y fundamento de selección, elegibilidad, transformaciones, faltantes, atípicos y análisis de sensibilidad. Documentar cambios posteriores y análisis exploratorios. Para selección/tamaño de muestra, considerar precisión, efecto de diseño y no respuesta; no aplicar fórmulas genéricas a una base existente sin justificar el objetivo.

Elegir métodos según escala, distribución, dependencia, diseño y objetivo. Revisar supuestos relevantes, confusión, colinealidad, interacciones justificadas, multiplicidad y suficiencia de información. No ajustar por mediadores o colisionadores sin razonamiento causal si se busca un efecto causal.

Reportar n observado y estimaciones ponderadas de forma diferenciada, denominadores, magnitudes, intervalos de confianza y limitaciones. En cualitativos o mixtos, adaptar a muestreo, reflexividad, codificación e integración; no forzar pruebas cuantitativas.

## Reproducibilidad
Conservar datos originales inmutables fuera de Git cuando sean sensibles o restringidos. Registrar origen, fecha, versión y checksum cuando sea viable. Separar originales, derivados, scripts y resultados. Registrar software, versiones, semillas si aplican y comando de ejecución; no elegir Python, R o Stata sin atender a recursos y requisitos. Comprobar uniones, rangos y conteos y contrastar un resultado con cálculo independiente o ejemplo verificable. No decir que un análisis se ejecutó si solo se redactó código.
