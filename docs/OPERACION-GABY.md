# Operación de oficina y GABY

## Trabajo diario

1. En **Equipo**, completar 4 personas de Ingeniería Concurrente, 15 de I+D, 4 de Gestión Tecnológica, 1 de Planeación y el contacto del Jefe del Centro. Marcar los cuatro jefes. Los cupos vacíos no representan personas registradas.
2. Crear actividades con dependencia, responsable, prioridad, fecha de asignación, vencimiento y resultado esperado. Asignar participantes para mantener comunicación por tarea.
3. Usar **Registrar avance** para estado, porcentaje, resultado obtenido, próxima acción y bloqueo. El inicio real se registra expresamente; no se deduce del inicio previsto ni de la fecha de asignación.
4. Revisar **Plan semanal**, elegir hasta tres MIT por día y atender preguntas de cada actividad. La confirmación de recepción y la conversación quedan en el detalle.
5. Consultar **Informes** para incumplimientos, antigüedad, bloqueos, falta de evolución y cambios de plazo. Imprimir o guardar como PDF desde el navegador.
6. Solicitar cambios de plazo con causa y observación. El supervisor decide; se conserva la fecha original. Cerrar exige controles y evidencia revisados.

## Arrancar el servidor persistente

Python 3.11 o posterior, biblioteca estándar. Desde la raíz del repositorio:

```sh
python3 server/app.py --app index.html --data-dir runtime-private --port 8765
```

Abrir `http://127.0.0.1:8765`. La base SQLite y copias de revisión se guardan en `runtime-private`, fuera de lo servido por HTTP y excluidas de Git. Guardar copias de seguridad de esa carpeta con el servidor detenido. El servidor sirve solo la aplicación y API, sin listados ni descarga de archivos privados.

El modo personal es para el dueño del equipo y usa exclusivamente loopback. El selector de rol de la versión autónoma es una simulación. Con servidor compartido, las sesiones y los permisos se aplican también en el servidor. No compartir una copia del HTML con datos incrustados.

Para trabajo simultáneo: servir **la compilación genérica sin datos incrustados**, crear usuarios con `--add-user`, `--role supervisor|head|member`, `--board IC|ID|GT|SP`, `--person-id CODIGO`, y desplegar con `--shared` tras HTTPS y `OFFICE_PUBLIC_URL`. El CLI pide contraseña de forma privada; `python3 server/app.py --help` muestra los argumentos. El supervisor inicializa la base desde una copia autorizada. El despliegue remoto y sus cuentas no quedan activados por subir este repositorio.

## Avisos y registro de resultados

El worker revisa cada 30 segundos mientras el servidor está abierto. Prepara asignaciones nuevas, cambios y comentarios; genera resumen diario con tareas vencidas, de hoy y hasta el preaviso configurado, mínimo cinco días. Genera plan semanal por actor. Las importaciones sin verificar no se notifican ni se presentan como cumplidas.

**Correo por GABY:** seleccionar ese modo y usar el agente Codex con Gmail conectado, remitente verificado y horario expresamente autorizado. El worker deja los avisos en «Lista para GABY». Crear el agente o preparar una cola no activa una ejecución programada.

**Correo por servidor:** seleccionar SMTP o Microsoft Graph y configurar el archivo privado indicado por `--env-file`; hay una plantilla sin secretos en `server/config.env.example`. Gmail también permite verificar una contraseña de aplicación en el formulario local. No se solicitan contraseñas en el chat. Solo después de configurar el proveedor y habilitar reglas se envían los avisos.

**WhatsApp personal:** abre la conversación con texto preparado, y el usuario confirma después de enviarlo; también puede enviarlo GABY operando la app en una ejecución autorizada. Requiere el equipo disponible y sesión abierta. Un enlace abierto no equivale a un mensaje enviado. No hay envío silencioso mediante un enlace.

**WhatsApp Business:** alternativa opcional con API oficial y plantilla aprobada; exige configuración y consentimiento del destinatario. No se sustituye la app personal por API sin elección del usuario.

Generales se envía en **un solo correo** a los cuatro jefes y copia al supervisor si se incluye. WhatsApp conserva conversaciones individuales. Jefatura se dirige exclusivamente al titular. Los planes de otros actores no incluyen sus tareas privadas.

La cola conserva estados pendientes, reservas de GABY, aceptación del proveedor, envío confirmado en app, errores y resultados inciertos. No se promete entrega o lectura sin confirmación. Los resultados inciertos se revisan antes de reenviar. Las reservas evitan que dos ejecuciones procesen el mismo aviso.

## Agente GABY

Contrato replicable en [agents/GABY.md](../agents/GABY.md). El agente real es un chat de Codex; el widget del tablero ofrece comandos guiados y abre fichas para revisar antes de crear. No es un modelo de lenguaje embebido. Una propiedad privada `officeSettings.gabyThreadId` permite abrir su chat desde el tablero.

La programación se configura en Codex con autorización del horario. El agente lee el marcador de activación privado, reclama avisos, verifica vigencia justo antes de enviar y registra el resultado. Necesita acceso a la base y a las conexiones autorizadas. Con el equipo apagado o las sesiones cerradas no hay ejecución garantizada.

## Límites actuales

No hay alojamiento multiusuario remoto activo, archivos adjuntos privados gestionados, recepción automática de respuestas por Gmail/WhatsApp, webhooks de entrega ni aplicación móvil instalada. La retroalimentación se registra en cada actividad; si llega por otros canales, debe incorporarse al tablero. La evidencia por enlace y las copias de seguridad requieren una ubicación institucional autorizada. Los permisos compartidos se incluyen para despliegue, pero requieren revisión institucional antes de exponer información real.

## Actualización de acceso

El ingreso humano se realiza en `/equipo/` con correo y contraseña, incluso en localhost. La consola supervisora requiere iniciar sesión y abrir `/centro/`. GABY autentica la API con el archivo privado `agent-token` de la carpeta de datos, indicado en el marcador. El modo de demostración del HTML autónomo no protege datos. Las cuentas se habilitan desde los contactos completos; ver MODULOS-PERSONALES.md.
