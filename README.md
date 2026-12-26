# Nexo · Tablero dinámico de control de tareas

Prompt maestro, backlog detallado, plantillas replicables y prototipo web para **Investigación y Desarrollo**, **Ingeniería Concurrente**, **Gestión Tecnológica** y **Sección Planeación**. Los otros dos cuadros son **Tareas generales** y **Jefe del Centro**.

Integra Eisenhower para priorizar, hasta tres MIT para compromisos diarios, Kanban para flujo y puntos de control para cierre con evidencia. Conserva fecha original y vigente, justificación y observación de cambios y validación del supervisor.

## Módulos personales

Con el servidor activo, entra en `/equipo/`: correo como usuario y celular colombiano sin +57 como contraseña inicial. Cada jefe ve su dependencia; los integrantes solo sus tareas asignadas. La consola del Jefe del Centro está en `/centro/`. Ver [accesos y módulos personales](docs/MODULOS-PERSONALES.md). El HTML autónomo mantiene el modo de demostración y no ofrece autenticación.

## Empezar a trabajar

Abre el tablero y pulsa **Registrar avance** para alimentar una tarea, o **Nueva actividad** para crearla. La pantalla inicial es Centro de control: gráficas por dependencia y estado, evolución de avances, tiempos reales, atrasos y cumplimiento. Ver [guía del tablero dinámico](docs/CONTROL-DINAMICO.md).

## Abrir la versión web

La versión autónoma `index.html` funciona sin instalación y conserva cambios en el navegador. Para base persistente, cola de avisos y trabajo con GABY:

```sh
python3 server/app.py --app index.html --data-dir runtime-private --port 8765
```

Abre `http://127.0.0.1:8765`. Consulta [Operación y GABY](docs/OPERACION-GABY.md) para inicializar datos, usuarios, conexiones y programaciones. Los ejemplos públicos no se importan automáticamente como tareas reales. GitHub muestra código: subirlo no despliega el servidor ni activa comunicaciones.

## Documentos y archivos

| Entregable | Contenido |
|---|---|
| [Prompt maestro](docs/PROMPT-MAESTRO.md) | Instrucción lista para copiar en una herramienta de desarrollo |
| [Backlog detallado](docs/BACKLOG.md) | 102 historias, 16 épicas, 306 criterios y 306 pruebas especificadas |
| [Backlog CSV](data/backlog.csv) | Historias con sus campos detallados para hoja de cálculo o importación adaptada |
| [Backlog JSON](data/backlog.json) | Estructura completa para automatizaciones e importaciones |
| [Guía para los cuatro jefes](docs/GUIA-JEFES.md) | Rutina compartida, plantilla de actividad y controles propios de cada área |
| [Especificación técnica](docs/ESPECIFICACION-TECNICA.md) | Diccionario, permisos, estados, arquitectura, contratos API y salida a producción |
| [Plantilla de actividades CSV](data/plantilla-actividades.csv) | Ejemplos por área para completar; no es el backlog de desarrollo |
| [Plantillas por área JSON](data/plantillas-areas.json) | Controles y criterios reutilizables |
| [Estado de la entrega](docs/ESTADO-ENTREGA.md) | Alcance implementado, límites y validación ejecutada |

La web permite leer, filtrar y descargar el backlog y el prompt. También permite probar actividades, MIT, cambios de fecha y revisión de controles con datos ficticios. Los enlaces `example.org` son referencias ilustrativas, no evidencias reales.

## Seis cuadros y datos del usuario

La vista «Seis cuadros de tareas» separa las cuatro áreas de Generales y Jefe del Centro. Planeación tiene una persona de demostración propia. Las tareas importadas sin marcas visuales quedan Por confirmar hasta validarse; ese estado no genera recordatorios ni se cuenta como compromiso abierto validado.

[SEIS-CUADROS.md](docs/SEIS-CUADROS.md) explica la ampliación, la depuración y la compilación local. El repositorio contiene solamente ejemplos ficticios; los cuadros reales, el Excel y los CSV personales se entregan fuera de esta carpeta y no se suben. El constructor bloquea salidas con datos locales dentro del proyecto público.

## Qué funciona hoy

- Dashboard local, tabla de actividades, filtros y búsqueda.
- Cuatro cuadrantes calculados a partir de importancia y vencimiento.
- Plan MIT por persona y día con máximo tres, evidencia de resultado, validación y sustitución motivada.
- Kanban con arrastre y formulario alternativo; límite de tres En proceso por responsable.
- Alta de actividades copiando los cuatro controles de su área.
- Registro de avances, bloqueos, evidencias por enlace y aprobación de controles.
- Solicitud y decisión de reprogramación con fecha original conservada e historial.
- Solicitud y decisión de cierre condicionadas a controles y evidencia final.
- Vista previa de mensajes y registro explícito de **simulaciones**, sin enviar.
- Documentación, backlog navegable, descargas CSV/JSON/Markdown e impresión mediante el navegador.

## Persistencia, contactos y comunicaciones

Versión 4 incorpora directorio de 24 cupos y Jefatura, asignación por contacto, prioridad, fecha de asignación, conversación, acuse de recepción, plan semanal, informes y asistente guiado GABY. Incluye servidor SQLite, revisiones, permisos por sesión y cola con deduplicación. Sin servidor conserva el modo local.

La cola prepara avisos desde cinco días antes, vencimientos, atrasos y planes semanales. El envío depende del modo elegido: GABY con conexiones de Codex y horario autorizado, SMTP/Microsoft Graph configurado o WhatsApp personal con envío confirmado; Business API es opcional. **Preparado no significa enviado.** El repositorio no incluye cuentas, secretos ni tareas reales. El alojamiento compartido remoto aún requiere despliegue.

Ver [Operación y GABY](docs/OPERACION-GABY.md), [contrato del agente](agents/GABY.md) y [estado de entrega](docs/ESTADO-ENTREGA.md).

## Replicar con los jefes

1. Revisar [GUIA-JEFES.md](docs/GUIA-JEFES.md) con el supervisor.
2. Copiar la plantilla de controles del área correspondiente al crear cada actividad.
3. Completar responsables, fechas, entregable y criterios; definir importancia y próximas acciones.
4. Escoger hasta tres resultados MIT por día y actualizar el tablero.
5. Justificar cambios de fecha y solicitar decisiones del supervisor.
6. Adjuntar evidencias y validar controles antes de solicitar cierre.

En producción los cuatro jefes deben compartir una sola aplicación/base, con permisos por área. Copiar el HTML entre equipos crea demostraciones independientes; no sincroniza información.

## Reconstruir y probar

Requiere Node.js moderno con soporte de módulos y `node:test` (Node 20 o superior como base de trabajo; verificar política de soporte al desplegar). No hay paquetes externos ni `npm install`.

```sh
node scripts/export-backlog.mjs
node scripts/sync-content.mjs
node scripts/build.mjs
node --test tests/*.test.mjs
```

Fuente: `src/domain.mjs` contiene reglas, `src/tracking.mjs` las métricas, `src/monitor.mjs` el tablero dinámico y `src/app.mjs` el resto de la interacción, `src/styles.css` estilos y `src/content.js` una copia de los documentos y datos para el HTML autónomo. Si se modifica documentación o backlog, ejecutar `node scripts/sync-content.mjs` antes del build. `index.html` es el resultado versionado.

## GitHub y hosting

Destino solicitado: [guillermogiraldofac-lab/Seguimiento-tareas-trabajo](https://github.com/guillermogiraldofac-lab/Seguimiento-tareas-trabajo).

El proyecto no incluye tokens ni valores reales de conexión. El prototipo es contenido estático y puede alojarse como tal. Habilitar Pages u otro hosting requiere revisar visibilidad y disponibilidad en el plan; no implica tener autenticación, datos compartidos ni procesos de envío. No se habilita publicación pública automáticamente con este repositorio.

## Referencias metodológicas y de integración

- [Matriz de Eisenhower · Asana](https://asana.com/es/resources/eisenhower-matrix): separación de importancia y urgencia.
- [Trello](https://trello.com/es) y [contexto Kanban](https://es.wikipedia.org/wiki/Kanban): inspiración de tableros; no se integra con esos servicios en esta entrega.
- [Todoist](https://www.todoist.com/es) y [Microsoft To Do](https://to-do.office.com/tasks/): referencias de listas de trabajo.
- [Microsoft Graph sendMail](https://learn.microsoft.com/en-us/graph/api/user-sendmail?view=graph-rest-1.0): permisos de envío y respuesta 202, que no acredita entrega.
- [WhatsApp Business Platform](https://developers.facebook.com/documentation/business-messaging/whatsapp/about-the-platform): API y estados por webhook.

Las MIT se incorporan conforme al método solicitado por el usuario. No se reutilizan interfaces, marcas gráficas ni código de los productos citados.
