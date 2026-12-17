# Continuidad y conservación

## Registros persistentes
Rutas relativas a la raíz del repositorio:
- `investigacion/00_ESTADO_ACTUAL_DEL_PROYECTO.md`: etapa, maestro vigente, autoridades, decisiones, alertas y siguiente paso. Mantener breve.
- `investigacion/IDEAS.md`: ID IDEA-0001…, fecha, procedencia, idea fiel a lo expresado, desarrollo propuesto, estado y vínculos. No descartar ideas en silencio.
- `investigacion/DECISIONES.md`: ID DEC-0001…, propuesta/confirmada/sustituida, fecha, autor de la decisión, fundamento, alternativas, impacto y decisión que la sustituye.
- `investigacion/ALERTAS.md`: ID ALT-0001…, fecha, severidad, evidencia localizable, impacto, acción, responsable si se conoce y estado. Cerrar con evidencia de resolución, no solo con una promesa.
- `investigacion/BITACORA.md`: por sesión, petición, avance, archivos/versiones, verificaciones con resultados reales y pendientes.
- `investigacion/FUENTES.md`: fuentes y búsquedas verificadas o pendientes; nunca transformar una referencia sugerida en verificada automáticamente.

Añadir entradas sin borrar historia. Corregir errores mediante notas fechadas; enlazar entradas sustituidas. Reutilizar IDs existentes y asignar el siguiente libre. No duplicar una idea ya registrada: añadir evolución y vínculo. No guardar datos identificables o secretos en estos registros.

## Versiones y respaldo
Para textos Markdown, usar Git para diferencias y el registro de decisiones para cambios de fondo. Para entregas o documentos binarios, conservar versiones con nombre `<documento>_vM.m_AAAA-MM-DD.ext`, sin sobrescribir el anterior; incrementar M si cambia el planteamiento o método, m para correcciones acotadas. No llamar a un archivo vigente solo por su fecha: actualizar su ruta en el manifiesto.

Antes de un commit, inspeccionar diff y archivos nuevos para evitar datos restringidos, secretos y cambios ajenos. Crear commits locales de hitos cuando el usuario lo solicite o autorice; no asumir que editar archivos equivale a un commit. Registrar qué está guardado, qué tiene commit y qué tiene respaldo remoto. No hacer reset destructivo, rebase, borrados ni push forzado para ordenar el historial. No publicar ni hacer push sin autorización.

Git local y la memoria conversacional no son respaldo externo. Si no hay commit o push, comunicar el estado real y el riesgo de pérdida al eliminar el entorno. No garantizar «que nunca se perderá nada». Si se autoriza respaldo remoto, verificar el resultado del push y la referencia de destino; no inferir éxito del commit local.

## Alertas tempranas
- Crítica: datos inventados, filtración, análisis inválido que sostiene una conclusión. Avisar en la misma respuesta y detener la operación o conclusión afectada.
- Alta: pregunta y diseño incompatibles, ponderación ausente, fuente central no verificable, dependencia metodológica pendiente. Registrar y resolver antes de consolidar lo dependiente.
- Media: redacción ambigua, metadatos incompletos o formato inconsistente. Corregir o planificar sin paralizar tareas independientes.

Cada aviso debe decir qué se encontró, dónde, por qué importa y cómo resolverlo. No declarar un problema del proyecto sin evidencia: diferenciar riesgo preventivo de error observado.

## Cierre y reanudación
Guardar archivos, actualizar bitácora y manifiesto y verificar que las rutas existan. Indicar resultados y limitaciones sin afirmar validaciones no ejecutadas. Elegir una siguiente tarea concreta y señalar las preguntas que la bloqueen. En sesión nueva, recuperar primero este estado. Si el manifiesto está desactualizado, contrastarlo con archivos y Git y corregirlo con una nota, preservando historia.

## Archivo de conversaciones

Mantener `investigacion/CONVERSACIONES.md` como registro cronológico de los intercambios del proyecto disponibles en la sesión. Añadir cada intervención del investigador, incluidas dudas, matices, correcciones y preguntas abiertas, y la respuesta sustantiva del tutor. Guardar el texto literal antes de cerrar el turno y comprobar que la entrada se puede leer. Si la respuesta está en un archivo, enlazar su versión exacta. Identificar las reconstrucciones resumidas. Si se recibe una exportación del chat, conservarla como copia histórica con su procedencia, sin sobrescribir la reconstrucción.

Usar fecha e ID de conversación y enlazar las decisiones, alertas o documentos que se deriven. Conservar alternativas descartadas. Omitir secretos y datos identificables e indicar la omisión sin copiar su contenido. Registrar cualquier tramo inaccesible como pendiente. Revisar el estado real del respaldo al cerrar la sesión. El archivo cubre los intercambios a los que tiene acceso el tutor durante su trabajo.

Mantener el registro de conversaciones y las exportaciones sin cifrar fuera de Git. Seguir `respaldos/README.md` para archivar las copias que el usuario autorice. Incluir en Git solamente el respaldo cifrado. Si todavía no hay destinatario público o exportación, conservar el material disponible localmente y declarar qué falta. No publicar claves privadas ni reconstruir mensajes inaccesibles.

## Entregas descargables

El investigador requiere que pueda guardar los entregables en su computador. Al entregar los archivos solicitados, además de conservar el original en el proyecto, preparar una copia en la carpeta de descargas compartida del entorno y enlazarla en el chat. Comprobar que las copias abren y corresponden a la versión entregada. Cuando un encargo incluya varios archivos, ofrecer también un ZIP verificado. Usar un canal de entrega alternativo autorizado cuando el cliente no permita guardar archivos del entorno.

Para formularios administrativos, los Word/PDF descargables destinados directamente al investigador deben conservar todos los datos de investigadores y tutores que el usuario ya proporcionó y pidió incluir, como nombres, identificación, teléfonos y correos. No crear por defecto una copia descargable con esos campos en blanco o anonimizados. No completar datos ausentes por inferencia. Si se prepara además una copia pública o para GitHub, tratarla por separado: solo publicarla en claro por instrucción explícita; de otro modo, mantener los datos en una copia cifrada. Esta regla se refiere a datos del equipo académico en el formulario, no a datos identificables de participantes.

En formularios institucionales, partir del archivo oficial y escribir en sus campos o espacios de respuesta. Conservar rótulos, instrucciones, encabezados, pies, estilos y secciones. Comprobar contra la plantilla y la guía el recuento de palabras de cada sección, las páginas del cuerpo y la colocación de encabezados después de renderizar. Si el visor no ofrece descarga, probar un enlace web directo por un canal autorizado y verificar que entrega los bytes del archivo correcto.
