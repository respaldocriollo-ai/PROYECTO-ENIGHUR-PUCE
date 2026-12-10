# Registro de alertas

Sin errores científicos evaluados todavía. La ausencia de entradas no acredita validez de un protocolo o análisis.

Formato: ID | fecha | severidad | evidencia/ruta | impacto | acción | responsable | estado | evidencia de cierre.

## ALT-0001 — Cobertura del indicador de compras

2026-12-09. Alta, abierta. F2 sección III remite gastos unipersonales al F3. Usar F2 solo subestima cobertura del indicador de hogar. Auditar base agregada o combinar módulos según diseño, periodo, elegibilidad y controles de duplicación.

### Seguimiento de ALT-0001 — 2026-12-09

Cruce y conteos F2/F3 comprobados para registros positivos. Los conjuntos de hogares coinciden por módulo con la base integrada. Se detectaron 62 hogares unipersonales con compras válidas en F2, que se conservaron y se evaluaron en una sensibilidad. Una fila con forma monetaria y monto faltante quedó fuera del indicador positivo. El hogar ya tenía otro registro positivo. Sigue pendiente delimitar la interpretación de ausencia de registro en la ventana observada. [Auditoría](auditoria-enighur/auditoria_v0.1.json).


## ALT-0002 — Alineación del objetivo sobre gasto

2026-12-09. Alta, abierta. La pregunta institucional pide identificar características asociadas tanto al gasto fuera del hogar como a la compra de comida rápida; los objetivos actuales describen/comparan el gasto, pero no especifican su análisis de asociación. Esto dejaría parte de la pregunta sin respuesta analítica. El usuario autorizó añadir un objetivo específico para el gasto. Acción: proponer texto y método con diseño muestral, y armonizar matriz y protocolo tras revisión.


### Seguimiento de ALT-0002 — 2026-12-09

El investigador confirmó que se añadirá el objetivo de asociación con el gasto fuera del hogar. La alerta permanece abierta hasta que el objetivo y el método se incorporen en la versión revisada del protocolo y se armonicen con la matriz.


### Cierre de ALT-0001 y ALT-0002 para el protocolo v1.0 — 2026-12-09

El [expediente](expediente/v1.0/LEEME.md) incorpora el objetivo de asociación con gasto y las reglas de cobertura F2/F3. El plan diferencia el indicador de registro de la trazabilidad de módulos y define la sensibilidad. La auditoría y la validación de los dominios siguen siendo pasos previos a los modelos.

## ALT-0003 — Plazo escrito en la plantilla oficial del Doc. 3

2026-12-09. El formulario oficial dice «veinte (30) días» para notificar inicio y cierre. Se conservó la redacción institucional y se señaló la discrepancia en el índice del expediente para aclararla antes de firmar.


### Cierre de ALT-0003 — 2026-12-09

El investigador confirmó el plazo de treinta días. Se corrigieron ambos avisos en el Doc. 3 de v1.1 y se verificaron el Word y su renderización. Se conserva la plantilla oficial descargada como fuente.

## ALT-0004 — Sede de ejecución en el Doc. 2

2026-12-09. La guía del CEISH define ese campo por lugar de ejecución, mientras que la versión v1.0 trasladó la cobertura nacional de la encuesta. En v1.1 se corrigió esa interpretación y se dejó la sede por confirmar. El estudio consiste en análisis secundario sin movilización de campo. Cerrar al registrar la sede confirmada por el equipo.
