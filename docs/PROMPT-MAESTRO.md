# Prompt maestro — Gobernanza de cuatro áreas

Actúa como equipo de producto, arquitectura, desarrollo full stack, UX, calidad e implementación. Construye una aplicación web de gobernanza y seguimiento de actividades para un supervisor y sus cuatro jefes de área. Entrega código ejecutable, documentación y pruebas de las reglas críticas. Usa este documento y el backlog adjunto como contrato de alcance; identifica cada implementación con su ID de requisito.

## 1. Propósito y alcance

Necesito saber qué importa, qué debemos hacer hoy, cómo fluye el trabajo y con qué evidencia se puede cerrar. Centraliza el trabajo de Investigación y Desarrollo (I+D), Ingeniería Concurrente (IC), Gestión Tecnológica (GT) y Sección Planeación (SP). Además, hay dos cuadros de coordinación: Tareas generales y Jefe del Centro. En total son seis cuadros. Generales y Jefatura no son áreas adicionales. La especificación SEIS-CUADROS.md prevalece para importación, depuración y datos locales. Cada una tiene un jefe que suministra información y responde por su actualización. El supervisor tiene gobernanza sobre las cuatro.

No confundas el backlog de desarrollo de esta aplicación con las actividades operativas que mis jefes registrarán dentro de ella. Ambos deben tener plantillas independientes.

Organiza la aplicación en: Resumen ejecutivo; Actividades; Matriz Eisenhower; Mi día / MIT; Kanban; Proyectos y puntos de control; Aprobaciones; Notificaciones; Reportes; Configuración y auditoría.

## 2. Gobierno y permisos

- Supervisor: consulta todas las áreas, administra configuración, asigna jefes, aprueba o rechaza cambios de fecha, cierre y cancelación, revisa evidencias y exporta el consolidado.
- Jefe de área: crea y actualiza actividades y proyectos de su área, asigna responsables, registra avances, clasifica prioridades, gestiona puntos de control y solicita reprogramaciones, cierre y cancelación. No puede aprobar sus propias solicitudes.
- Responsable con acceso: actualiza únicamente las actividades asignadas, sus avances y evidencias; propone cierres y cambios a través del jefe. El responsable sin cuenta sigue siendo un contacto notificable y el jefe actualiza por él.
- No permitas autorregistro de supervisor ni escalamiento de privilegios. Aplica permisos en servidor, consultas, exportaciones y descargas, no solo en la interfaz. Los contactos y teléfonos no se publican.
- Hay un responsable principal por actividad; colaboradores opcionales. Una actividad tiene un cuadro propietario; el área es obligatoria para ID, IC, GT y SP y puede quedar vacía en Generales y Jefe del Centro. La participación de otra área se modela como dependencia o colaboración autorizada, sin abrir todo su tablero.

## 3. Método integrado de priorización

### Matriz de Eisenhower: decidir qué importa

Guarda importancia y urgencia por separado; no uses el estado ni una etiqueta genérica de prioridad como sustitutos.

- Q1, Hacer ya: importante y urgente. Priorizar ejecución o escalamiento de bloqueos.
- Q2, Planificar: importante y no urgente. Reservar fecha de inicio o próximo punto de control y capacidad.
- Q3, Delegar: urgente y no importante. Proponer un responsable y plazo de aceptación. La delegación se confirma cuando el receptor acepta; conserva rendición de cuentas del jefe y registra rechazos.
- Q4, Eliminar / reconsiderar: no importante ni urgente. Recomendar revisión; nunca borrar ni cancelar automáticamente. Una obligación regulatoria, contractual o de seguridad no se cancela por su cuadrante y debe justificarse como importante.

Importancia se justifica por aporte al objetivo, entregable, impacto, riesgo u obligación. Urgencia sugerida se deriva de la fecha vigente, puntos de control críticos y un umbral configurable de 3 días calendario. Vencidas y vencimiento de hoy son urgentes. Si hay override manual, exigir motivo, autor y caducidad; mostrar la sugerencia junto a la decisión. Clasificación final determinista: importante + urgente → Q1; importante + no urgente → Q2; no importante + urgente → Q3; resto → Q4. Reevaluar sugerencias al cambiar fecha, completar un control o cambiar el día local. Clasificar no cambia el estado de ejecución.

### MIT: elegir hasta tres tareas clave del día

- Lista por usuario y fecha local; máximo tres actividades activas, distintas y accesibles. Deben ser importantes (Q1 o Q2); una excepción exige justificación registrada.
- Elegir al cierre del día anterior o al inicio del día; ordenar 1, 2 y 3. Si solo hay una o dos relevantes, no rellenar artificialmente.
- Definir para cada MIT un resultado verificable de hoy: puede ser completar un punto de control, no necesariamente cerrar toda la actividad.
- Cumplir la MIT exige evidencia del resultado diario y validación según su tipo. No cerrar automáticamente la actividad padre.
- Cambiar las MIT durante el día requiere motivo y conserva las selecciones anteriores. No trasladarlas silenciosamente al día siguiente.
- Mostrar seleccionadas, cumplidas, sustituidas y pendientes. El cumplimiento diario usa solo compromisos vigentes, con sustituciones visibles; comparar también el plan inicial para no ocultar incumplimientos.

### Kanban y listas: controlar el flujo

Un mismo registro alimenta tabla, matriz, lista diaria y tablero. No dupliques actividades al cambiar de vista. Estados: Pendiente, En proceso, Bloqueada, En revisión de cierre, Completada y Cancelada. El tablero agrupa los dos estados finales en columnas independientes o un archivo consultable.

Mover una tarjeta ejecuta la misma validación que un formulario. Entrar en Bloqueada exige causa, responsable de desbloqueo y próxima revisión. En revisión de cierre exige controles obligatorios aprobados y evidencia; Completada solo es alcanzable por aprobación del supervisor. Cancelada exige solicitud y aprobación motivada. Reabrir exige supervisor y motivo, invalida el cierre vigente conservando su historial.

Define un límite WIP inicial de tres actividades En proceso por responsable, configurable. En revisión cuenta en WIP del área, Bloqueada se contabiliza aparte y sigue visible en la carga total; no permitir esconder carga moviendo tarjetas. Una excepción al WIP requiere autorización y motivo. Arrastrar y soltar debe tener alternativa por teclado y menú.

### Proyectos y puntos de control: terminar con evidencia

Jerarquía: Área → Proyecto → Actividad → Punto de control. Cada proyecto incluye objetivo, patrocinador/jefe, fechas y entregable final. Cada control define nombre, responsable, vencimiento, peso, obligatoriedad, criterio de aceptación, evidencia y revisor. Los pesos suman 100 por actividad. Solo controles aprobados contribuyen al avance; la actividad abierta se muestra como máximo en 99 %, aunque todos estén aprobados. El 100 % se reserva al cierre aprobado. Muestra aparte el avance reportado y el avance verificado.

Plantillas iniciales, adaptables sin eliminar la trazabilidad:
- I+D: problema e hipótesis aprobados; protocolo/plan experimental; resultados y análisis; informe y decisión técnica.
- IC: requisitos y revisión interdisciplinaria; interfaces y riesgos; diseño/prototipo verificado; expediente técnico y transferencia.
- Planeación: requerimiento recibido; responsables y plan; seguimiento documentado; entrega y cierre.
- GT: necesidad y alcance; vigilancia y alternativas; evaluación/adopción o transferencia; registro de resultados y lecciones.

Usa plantillas al crear, copiando una versión al proyecto o actividad. Cambiar la plantilla no altera instancias existentes. Cambiar controles o pesos tras iniciar requiere motivo y aprobación si modifica el compromiso de aceptación.

## 4. Registro y actualización

Cada actividad incluye: código, título, descripción, objetivo/entregable, proyecto, área, jefe, responsable, colaboradores, contactos, inicio previsto, fecha original, fecha vigente, prioridad operativa, importancia y justificación, urgencia sugerida/final, cuadrante calculado, estado, avance reportado, avance verificado, último avance, próxima acción, observaciones, dependencia, bloqueo, riesgo, última actualización, cantidad de reprogramaciones, evidencias, fecha y aprobador de cierre.

Fecha original se fija al crear y es inmutable. Fecha vigente se modifica solo mediante reprogramación aprobada. Conserva cada avance con autor, fecha y texto. Exige un reporte semanal inicial, configurable, y marca actividades sin actualización reciente. Nunca mezcles días restantes con porcentaje de avance.

## 5. Reprogramación, cierre y auditoría

Una solicitud de cambio de fecha tiene fecha anterior vigente, propuesta, motivo, justificación, observaciones, impacto, plan correctivo y soporte opcional. Permite una pendiente por actividad. Supervisor aprueba/rechaza con comentario y fecha. Hasta aprobar, gobierna la fecha vigente anterior. Rechazar no cambia fecha ni contador; aprobar incrementa la versión y contador y recalcula recordatorios en una transacción. Detecta si otro usuario cambió la versión y exige recargar. No alteres la fecha original ni elimines el historial.

Para solicitar cierre exige todos los controles obligatorios aprobados, evidencia final y resultado. La presentación no detiene avisos de vencimiento: la actividad sigue abierta. El supervisor acepta o devuelve con observación obligatoria. Solo la aprobación asigna 100 %, fecha real y aprobador y detiene recordatorios. Reemplazar una evidencia conserva versiones. Los enlaces se validan en formato y el revisor verifica acceso y pertinencia; un enlace bien formado no demuestra cumplimiento.

Bitácora de solo anexado para cambios de estado, fechas, asignación, clasificación, MIT, controles, evidencias, configuración y notificaciones: actor, fecha UTC, área, entidad, valores anterior/nuevo, motivo y correlación de solicitud. No registrar secretos.

## 6. Correo personal, de oficina y WhatsApp

Conectar por separado mis cuentas autorizadas personal y de oficina. Elegir remitente por regla o envío, con vista previa de cuenta y destinatarios. Correo Outlook significa enviar correo desde Outlook/Microsoft 365, sin crear reuniones. Para Microsoft usar OAuth y Microsoft Graph con Mail.Send según el tipo de cuenta. Si el personal usa otro proveedor, usar su integración autorizada. No asumir permiso para suplantar direcciones ni redirigir automáticamente mensajes de la oficina al correo personal cuando una conexión falle. Mostrar reconexión y autorización del administrador cuando aplique.

WhatsApp usa un proveedor oficial y sus requisitos de consentimiento y plantillas. Configurar destinatarios, canal correo/WhatsApp/ambos, remitente, copias, zona horaria, días y horario permitido. Recordatorios iniciales: 7, 3 y 1 días antes, día de vencimiento y cada día hábil de atraso, con frecuencia editable. No enviar alertas anteriores a la creación de una actividad. Usar calendario de envío configurable y evitar perder una alerta por fin de semana: trasladarla a la ventana permitida y volver a verificar vigencia.

Enviar avisos de asignación, próximos vencimientos, atraso, solicitudes pendientes y resolución de aprobaciones; resumen semanal del supervisor y recordatorio diario de MIT opcional. Permitir envío manual con vista previa y autorización. No enviar mensajes reales durante demostraciones o pruebas.

Implementar worker del servidor + base persistente + outbox transaccional, bloqueo de trabajos y clave de deduplicación (actividad, versión de fecha, evento, destinatario, canal y ventana). Al aprobar otra fecha, invalidar trabajos anteriores aún pendientes; volver a comprobar estado y versión inmediatamente antes de enviar. Si el proveedor ya recibió el mensaje no se puede retirarlo: conservar registro. Reintentar fallos transitorios con backoff, límite y atención manual; tratar timeout ambiguo sin reenvíos ciegos. No prometer exactamente una entrega si el proveedor no ofrece idempotencia.

Estados reales de notificación: programada, procesando, aceptada por proveedor, entregada si existe confirmación, fallida, cancelada o resultado incierto. Un 202 de Microsoft Graph no confirma entrega. Verificar webhooks con mecanismos oficiales; procesarlos de forma idempotente y tolerante a eventos fuera de orden.

Mensaje: «Hola, {responsable}. La actividad {codigo}: {titulo}, del área {area}, vence el {fecha_vigente}. Estado: {estado}. Avance verificado: {avance} %. {dias_restantes_o_atraso}. Próxima acción: {accion}. Consulta y actualiza aquí: {enlace_autenticado}». No adjuntar evidencias sensibles en recordatorios; el enlace exige acceso.

## 7. Indicadores y reportes

Filtros comunes por área, proyecto, responsable, estado, cuadrante, fecha, MIT y reprogramación. Mostrar denominadores y fecha de corte:
- Abiertas: todas salvo Completada y Cancelada. En revisión sigue abierta.
- Vencidas: abiertas con fecha vigente anterior a hoy local; hoy vence hoy, no lleva un día de atraso.
- Próximas: abiertas que vencen entre hoy y hoy + 7 días calendario, inclusivos, sin vencidas.
- Avance verificado: suma de pesos de controles aprobados, tope 99 hasta cierre. Sin controles, mostrar «sin plan validado».
- Cumplimiento de compromisos del período: actividades no canceladas cuya fecha comprometida cae en el período y cerradas a tiempo / total de compromisos del período. Mostrar cálculo tanto por fecha original como por fecha vigente para visibilizar reprogramaciones. Incluir cierres atrasados en el denominador, no solo tareas abiertas.
- Reprogramadas: actividades con al menos un cambio aprobado; mostrar también total de eventos y causas.
- MIT: resultados diarios validados / MIT vigentes seleccionadas; si no hay MIT, «sin planificación».
- Carga/WIP, bloqueos, sin actualización, controles vencidos, cierres y cambios pendientes.

Exportar datos filtrados a Excel y reporte ejecutivo PDF con corte, filtros, definiciones y evidencias enlazadas. No usar promedio simple de porcentajes como avance global sin informar la ponderación. Comparar áreas con sus denominadores.

## 8. Arquitectura y calidad

Separar frontend, API, base relacional, almacenamiento privado de evidencias y worker. Proponer un stack mantenible y fijar versiones al implementar. Incluir migraciones, datos ficticios, .env.example sin secretos, validación de entradas, sesiones, permisos por área, recuperación y respaldo. Fecha civil YYYY-MM-DD para compromisos, eventos UTC y zona IANA configurable; no deducirla del idioma. La aplicación debe funcionar en móvil, con teclado, etiquetas visibles y contraste suficiente.

Pruebas obligatorias: acceso entre áreas, máximo tres MIT, cálculo Q1–Q4, WIP y excepciones, cierre con controles incompletos, reprogramación concurrente, fecha original inmutable, entrega/aceptación diferenciadas, cancelación de trabajos obsoletos, reintentos y no duplicados, zona horaria y cambio de día. Medir rendimiento contra conjunto representativo de 10.000 actividades; objetivo inicial p95 < 2 s en listados paginados y reporte asíncrono para exportaciones grandes. Documentar entorno y medición, no declararlo cumplido sin medir.

## 9. Implementación por fases y definición de terminado

1. Base: áreas, permisos, proyectos, actividades, controles y auditoría.
2. Ejecución: Eisenhower, MIT, listas, Kanban, WIP y aprobaciones.
3. Integraciones: cuentas remitentes, correo, WhatsApp, outbox y worker.
4. Gobierno: reportes, exportaciones, recuperación y piloto con las cuatro áreas.

Una historia está terminada cuando satisface sus criterios, tiene pruebas críticas, permisos verificados, migración/documentación aplicables y evidencia de validación. «Interfaz lista» no equivale a integración operativa. Mantén una matriz implementado / demostrado / pendiente. Una web estática o GitHub Pages sirve para documentación y demostración; autenticación real, datos compartidos, evidencias privadas y recordatorios requieren backend y despliegue propios.

Entrega README, guía por jefe, backlog Markdown/CSV/JSON, diccionario de datos, matriz de permisos, estados y API, plan de pruebas y despliegue. Cada jefe debe poder replicar la estructura con la plantilla de su área, sin desarrollar una aplicación distinta. Explica supuestos; consulta solo bloqueos reales. No publiques ni envíes mensajes con datos reales durante las pruebas.

## Referencias

Los métodos se usan como inspiración; no se exige integrar ni clonar estos productos.
- Eisenhower: https://asana.com/es/resources/eisenhower-matrix
- Tableros: https://trello.com/es
- Contexto Kanban: https://es.wikipedia.org/wiki/Kanban (su origen industrial no define por sí solo el flujo de software aquí especificado).
- Listas diarias: https://www.todoist.com/es y https://to-do.office.com/tasks/
- Correo Microsoft: https://learn.microsoft.com/en-us/graph/api/user-sendmail?view=graph-rest-1.0
- WhatsApp: https://developers.facebook.com/documentation/business-messaging/whatsapp/about-the-platform
