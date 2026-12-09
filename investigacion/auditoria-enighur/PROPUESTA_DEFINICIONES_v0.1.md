# Propuesta para cerrar los indicadores ENIGHUR

Fecha: 9 de diciembre de 2026. Definiciones adoptadas por el investigador el 2026-12-09. Su implementación en el protocolo y la matriz queda pendiente para la siguiente fase. Se mantiene el título y la pregunta institucionales.

## Gasto fuera del hogar

Usar como medida principal el gasto monetario mensual en servicios de comidas y bebidas de la clasificación oficial, con el ajuste por códigos detallado abajo. Incluir restaurantes, puestos, comedores, comidas preparadas, bebidas no alcohólicas preparadas y servicios de alimentación como catering. Incluir pedidos para llevar o a domicilio cuando formen parte de un servicio elegible. La medida identifica el servicio adquirido. No permite conocer el lugar donde se ingirió la comida. Conservar el monto completo de una comida o combo cuando el precio venga junto.

- Partir de g111. El alojamiento g112 queda fuera. No usar d11 como desenlace.
- Restar alcohol facturado por separado: c11111801, c11111802, c11112801 y c11112802.
- Restar propinas voluntarias identificadas por separado: c11111902 y c11112902.
- Excluir c11111800 y c11112800, sin etiqueta en el diccionario y sin gasto positivo en la base auditada.
- Mantener c11111901 y c11112901 (catering). Su exclusión puede evaluarse como sensibilidad.
- Conservar el g111 oficial completo como comparación. El denominador principal es d1 + gasto fuera ajustado, con la misma definición de gasto monetario. Calcular la participación como razón de totales ponderados. Mantener ceros válidos en el promedio.

Se comprobó con 35.398 hogares que el agregado g111 amplio da USD 59,66 por hogar al mes y 29,50 % del gasto alimentario según la razón de sumas. Con la definición principal propuesta da USD 59,25 y 29,36 %. Quitar además catering produce los mismos resultados redondeados a dos decimales. Son cifras de comprobación de definiciones. El criterio de selección fue la correspondencia con la pregunta, antes de realizar modelos de asociación.

## Compra registrada de comida rápida

Usar los diez códigos CCIF oficiales verificados y ambas fuentes de la base integrada (gastos diarios y personales). Contar un hogar una vez si hubo al menos una línea monetaria positiva elegible. Usar las cinco familias de códigos para describir tipos entre compradores. Un hogar puede contribuir a varios tipos. Mantener un registro de los gastos imputados, regalos y casos ambiguos, sin sumarlos al indicador de compra. Excluir pizzas congeladas y otros productos envasados que no estén codificados como servicios de comida rápida.

Denominar el desenlace «compra monetaria registrada en las ventanas observadas». Un valor cero significa ausencia de registro positivo en la base para el conjunto analizado. Los faltantes identificados no son ceros. La fila con forma monetaria y monto faltante no modifica el indicador binario de su hogar porque este registró otra compra válida. Mantener en el cálculo principal las compras de los hogares unipersonales detectadas en F2 y reproducir como sensibilidad el cálculo sin esos registros. El contraste preliminar cambia de 27,26 % a 27,14 %.

## Alcance del análisis

Estimar monto, peso en el gasto alimentario, proporción y tipos de compra. Comparar descriptivamente por ingreso, área y región y estimar asociaciones ajustadas con el diseño complejo. Reportar magnitudes e intervalos de confianza. Mantener el monto específico de comida rápida como dato descriptivo opcional, sin agregarlo como tercer desenlace principal. Dejar fuera el consumo individual, la calidad nutricional, las tendencias temporales y las conclusiones causales o regulatorias que esta encuesta transversal no permite estimar.
