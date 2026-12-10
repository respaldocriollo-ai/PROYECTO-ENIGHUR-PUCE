# Respaldos cifrados del proyecto ENIGHUR

Los respaldos se cifran con [age](https://github.com/FiloSottile/age) antes de incorporarlos a Git. El archivo `destinatarios.txt` contiene únicamente claves públicas `age1…` de las personas autorizadas. Cada persona conserva su identidad privada en un dispositivo propio y en una copia segura fuera del repositorio. Cualquiera de los destinatarios configurados puede descifrar el respaldo.

## Configuración en Windows

En PowerShell, instala age y vuelve a abrir PowerShell después de la instalación.

```powershell
winget install --id FiloSottile.age -e
```

Genera tu identidad en tu carpeta de usuario. Comparte solamente la clave pública impresa por age-keygen, que comienza por `age1`.

```powershell
age-keygen -o "$env:USERPROFILE\enighur-identidad.agekey"
```

## Archivar y restaurar

El destinatario actual usa una clave `age1pq`. Usa una versión de age compatible con claves poscuánticas, como la 1.4.0. El primer respaldo contiene un registro de trabajo reconstruido en Markdown. Al restaurarlo, usa `recuperado.md` como nombre de salida.

1. Conserva la exportación completa de cada chat del proyecto fuera del árbol de Git o en `respaldos/local/`. Si una exportación contiene otros chats, extrae el chat pertinente y sus adjuntos antes de archivarlos. El tutor puede respaldar los intercambios a los que tiene acceso y las exportaciones recibidas. Anota si el contenido es una exportación completa o una reconstrucción parcial dentro del archivo que se cifrará.
2. En el entorno Linux del proyecto ejecuta `bash respaldos/cifrar.sh /ruta/al/archivo-local`. El script lee el archivo y crea un `.age` con nombre opaco. Incluye en Git solo ese resultado y comprueba su presencia en GitHub. Guarda una nueva versión por exportación. Un respaldo mayor de 95 MiB debe separarse en archivos más pequeños.
3. Para verificar la recuperación en Windows, guarda el archivo cifrado en tu computador y ejecuta lo siguiente en PowerShell. Elige el nombre y la extensión del archivo original.

```powershell
age -d -i "$env:USERPROFILE\enighur-identidad.agekey" -o ".\recuperado.zip" ".\respaldo.age"
```

Comprueba que la copia recuperada abre y contiene el chat y sus adjuntos. La clave privada no se envía por chat ni se sube a GitHub. La pérdida de todas las identidades autorizadas impide recuperar las copias cifradas.

El registro inicial de conversaciones se conserva localmente. Su versión anterior se publicó en claro en el commit `a6e3620`. Retirarla de la versión actual no elimina ese historial ni las copias ya descargadas. Si hay que eliminar o limitar el acceso a versiones anteriores, eso se gestiona por separado.


## Respaldo conversacional actualizado

`respaldo-20261209T223024Z-nj3lwIeI.age` es una copia cifrada del registro de proyecto disponible en `investigacion/CONVERSACIONES.md` a esa fecha. Ese registro es una reconstrucción: conserva los mensajes del investigador que están disponibles y resume varias respuestas anteriores; no equivale a una exportación literal de todos los chats. Para incorporar transcripciones exactas de otros chats, el investigador debe exportarlas y entregarlas para su archivo. La reconstrucción no incluye identificadores directos ni secretos. Los datos identificables del equipo tienen un respaldo separado cifrado en `respaldos/equipo-ceish-2026-12-09.md.age`; solo se publica el ciphertext. La copia de trabajo permanece en `respaldos/local/`, que está excluida de Git. Los artículos completos también permanecen fuera de Git por las licencias de redistribución heterogéneas.


La actualización final de la misma sesión se guardó en `respaldo-20261209T223235Z-Dz3h1q7l.age`; incluye la nota de verificación remota del respaldo anterior. Ambos archivos son copias cifradas versionadas y se pueden descargar desde el repositorio.


El usuario autorizó guardar también el respaldo cifrado del equipo en GitHub. La clave privada sigue bajo custodia del usuario; nunca se almacena en el repositorio.


La copia conversacional más reciente, con las instrucciones registradas el 2026-12-09, está en `respaldo-20261209T224501Z-yZBcKCmi.age`. El backup de datos del equipo y el registro de conversación son archivos cifrados independientes.


La copia final con la confirmación de roles, adopción de DEC-0004 y verificación de publicación se encuentra en `respaldo-20261209T224720Z-YJ1bdTFE.age`.


## Expediente editable v1.0

`Expediente_ENIGHUR_PUCE_v1.0_2026-12-09.zip.age` contiene los archivos editables de la versión v1.0. Los Docs. 1, 2 y 3 incluyen los campos de identificación y contacto disponibles. Sigue los pasos de descifrado anteriores y guarda el resultado con extensión `.zip`. El expediente público y sus notas se encuentran en [investigacion/expediente/v1.0](../investigacion/expediente/v1.0/LEEME.md).


## Expediente editable v1.1

`Expediente_ENIGHUR_PUCE_v1.1_2026-12-09.zip.age` contiene el expediente revisado, incluido el Doc. 3 corregido en los dos plazos. Sigue los pasos de descifrado de esta guía y guarda el resultado con extensión `.zip`. Consulta el [índice de v1.1](../investigacion/expediente/v1.1/LEEME.md).


## Expediente editable v1.2

`Expediente_ENIGHUR_PUCE_v1.2_2026-12-09.zip.age` contiene la matriz con la hoja Base para jamovi y los Docs. 1, 2 y 3 con sus campos de identificación y contacto. Guarda el resultado descifrado con extensión `.zip`. Consulta el [índice de v1.2](../investigacion/expediente/v1.2/LEEME.md).

La actualización del registro de conversación con CONV-0028 se cifró el 2026-12-10 en `respaldo-20261210T180419Z-fpKPbBnb.age`. El archivo es un respaldo cifrado del registro de trabajo disponible; conserva los mensajes incorporados y resúmenes, no representa una exportación literal de todos los chats.

## Expediente editable v1.3

`../investigacion/expediente/v1.3/Expediente_ENIGHUR_PUCE_v1.3_2026-12-10.zip` contiene el paquete editable actualizado sin campos personales completados. El ZIP se publica directamente para descarga porque no incluye las identificaciones ni teléfonos del equipo. Consulta [el índice v1.3](../investigacion/expediente/v1.3/LEEME.md). Los modelos aún no han sido ejecutados.

La actualización de CONV-0029, que registra la solicitud y la creación de la guía explicativa para presentación, quedó cifrada el 2026-12-10 en `respaldo-20261210T210252Z-tgJTFmxm.age`.

El registro cifrado de CONV-0030, relativo a la selección y reseña de artículos principales, se guardó el 2026-12-10 como `respaldo-20261210T211122Z-7fhdhh98.age`. La guía en claro no contiene datos identificables del equipo.

El registro de conversaciones actualizado hasta CONV-0031 se cifró el 2026-12-10 en `respaldo-20261210T211724Z-6xYhkNvd.age`. Es el registro de trabajo disponible, con mensajes del investigador y resúmenes de respuestas anteriores; no es una exportación literal de todas las conversaciones históricas.

El registro cifrado actualizado hasta CONV-0032 se generó el 2026-12-10 como `respaldo-20261210T211902Z-3ihDJwSK.age`. El archivo Markdown de trabajo permanece fuera de Git; la copia versionada en GitHub es el ciphertext.

La conversación sobre preguntas para la profesora quedó incorporada hasta CONV-0033 en el respaldo cifrado `respaldo-20261210T213817Z-OHLVdm26.age`.
