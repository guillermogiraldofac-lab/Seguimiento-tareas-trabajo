# Especificación técnica y contrato de implementación

Este documento describe el sistema productivo objetivo. La entrega actual incluye documentación y un prototipo estático local; los controles de rol del navegador sirven para demostrar los flujos, no para proteger datos reales. No hay envío real, backend, archivos privados ni sesiones autenticadas implementados.

## Arquitectura propuesta

Navegador → API autenticada → base relacional. La API escribe cambios y eventos en una transacción. Worker → outbox → proveedor de correo o WhatsApp. Almacenamiento privado de evidencias accesible mediante autorizaciones de corta duración. Webhooks oficiales → API de recepción → registro de eventos y actualización idempotente. Repositorio GitHub contiene código y documentación; nunca almacena evidencia de trabajo, teléfonos reales ni credenciales.

La versión web incluida no necesita dependencias ni un proceso de compilación externo. El código fuente se separa en reglas de dominio, interfaz, estilos y contenido; `node scripts/build.mjs` los integra en un HTML autónomo. Esta elección permite abrir y replicar los entregables incluso sin acceso al registro de paquetes. Para producción, seleccionar backend y base con el equipo y fijar versiones tras validar soporte institucional. No usar localStorage como base compartida.

## Diccionario de datos

Los identificadores productivos son UUID o equivalentes estables. `creado_utc`, `actualizado_utc`, `actor_id` y `version` se agregan donde corresponda. `date` es fecha civil, `timestamptz` un evento UTC. Las listas de enum deben validarse también en base de datos.

| Entidad | Campos y tipo | Restricción / significado |
|---|---|---|
| Área | id UUID; código enum ID/IC/GT/SP; nombre texto; activa boolean | Código único; catálogo inicial fijo |
| Usuario | id; correo texto; nombre texto; rol enum SUP/JEFE/RESP; área_id FK nullable; activo boolean; zona IANA | Área obligatoria para jefe; correo normalizado único |
| Jefatura | id; área_id; usuario_id; desde/hasta timestamptz | Un jefe titular vigente por área; historial |
| Suplencia | id; área_id; suplente_id; desde/hasta; autorizado_por | Intervalos válidos y autorización explícita |
| Contacto | id; nombre; correo; teléfono E.164 nullable; área_id; usuario_id nullable | No implica cuenta ni acceso |
| Proyecto | id; código; área_id; jefe_id; nombre; objetivo; entregable; inicio/fin date; estado | Fin ≥ inicio; área propietaria única |
| Plantilla | id; área_id; versión entero; nombre; activa | Versión inmutable una vez usada |
| PlantillaControl | id; plantilla_id; nombre; criterio; peso decimal; obligatorio boolean | Suma de pesos 100 por versión |
| Actividad | id; código; proyecto_id; área_id nullable; cuadro enum ID/IC/GT/SP/GEN/JC; responsable_id; título; descripción; entregable | Código único; responsable principal obligatorio |
| Actividad: fechas | inicio date; fecha_original date; fecha_vigente date; versión_fecha entero | Original inmutable; vigente ≥ inicio |
| Actividad: clasificación | importante boolean; motivo_importancia texto; obligación boolean; prioridad enum alta/media/baja | Importancia fundamentada; prioridad distinta a cuadrante |
| OverrideUrgencia | id; actividad_id; valor boolean; motivo; autor_id; expira timestamptz | Conserva sugerencia y anula override al expirar |
| Actividad: ejecución | estado enum; avance_reportado decimal 0..100; próxima_acción; última_actualización timestamptz | Avance verificado calculado, no editable |
| Actividad: cierre | fecha_real_cierre date nullable; aprobado_por nullable; ciclo entero | Se llena solo por aprobación; cierres previos en historial |
| Colaboración | actividad_id; usuario_id; permiso enum lectura/avance; vigencia | Acceso puntual; no abre todo el área |
| Dependencia | predecesora_id; sucesora_id; tipo | Sin autorreferencias ni ciclos |
| Avance | id; actividad_id; autor_id; porcentaje decimal; texto; próxima_acción; creado_utc | Anexado; correcciones conservan historial |
| Bloqueo | id; actividad_id; causa; responsable_id; próxima_revisión date; resuelto_utc | Causa y responsable obligatorios |
| Control | id; actividad_id; origen_plantilla/versión; nombre; criterio; responsable_id; vence date; peso decimal; obligatorio boolean; estado | Pendiente/en revisión/aprobado/devuelto; pesos 100 |
| RevisiónControl | id; control_id; evidencia_id; revisor_id; decisión; observación; fecha | Rechazo exige observación |
| Evidencia | id; actividad_id; control_id nullable; tipo enum archivo/enlace; storage_key nullable; url nullable; MIME; tamaño; versión; sustituye_id; autor_id | Un origen archivo o enlace; recursos privados; reemplazo crea versión |
| SolicitudFecha | id; actividad_id; fecha_anterior/propuesta date; versión_base; motivo; justificación; observación; impacto; acción_correctiva; soporte_id nullable | Una pendiente por actividad; propuesta ≠ vigente |
| DecisiónFecha | solicitud_id; estado; decidido_por; decidido_utc; comentario | Pendiente/aprobada/rechazada; comentario obligatorio |
| SolicitudCierre | id; actividad_id; resultado; evidencia_final_id; solicitante_id; estado; revisor_id; comentario | Sin cierre si falta control obligatorio aprobado |
| Cancelación | id; actividad_id; motivo; impacto; obligación_revisada; estado; aprobador_id | No borrar físicamente por Q4 |
| Reapertura | id; actividad_id; motivo; cierre_previo_id; actor_id; creado_utc | Solo supervisor; ciclo nuevo |
| Delegación | id; actividad_id; de/a contacto_id; motivo; plazo; estado; decisión_utc | Pendiente/aceptada/rechazada/expirada; dueño cambia al aceptar |
| MIT | id; usuario_id; fecha_local date; actividad_id; orden 1..3; resultado; criterio; estado; evidencia_id; validado_por; sustituye_id; motivo | Unicidad por usuario/día/actividad vigente; máximo tres vigentes |
| ConexiónRemitente | id; propietario_id; proveedor; tipo personal/oficina; dirección; secret_ref; scopes; estado | Secretos en gestor seguro; dirección autorizada |
| Consentimiento | id; contacto_id; canal; fuente; otorgado_utc; alcance; revocado_utc | Verificar antes de cada envío de WhatsApp |
| Preferencia | contacto_id; evento; canales; opt_out | Respeta consentimiento y configuración institucional |
| ReglaNotificación | id; eventos; offsets; frecuencia; zona IANA; horario; calendario; remitente_id; destinatarios/CC; plantilla_id | Configuración versionada; origen de cada trabajo identificable |
| Outbox | id; actividad_id; evento; versión_fecha; payload_ref; clave_única; estado; disponible_utc | Escritura transaccional con modificación de negocio |
| Trabajo | id; outbox_id; ventana; lock_owner; lock_expira; intentos; siguiente_intento | Evitar procesamiento concurrente; recuperar locks vencidos |
| Notificación | id; trabajo_id; canal; destinatario_ref; remitente_id; provider_id; estado; error_código; modo; timestamps | No registrar tokens; simulada distinta de enviada |
| EventoProveedor | id; proveedor; provider_event_id; notificación_id; estado; recibido_utc | Unicidad por proveedor/evento y orden monotónico de estados |
| Auditoría | id; actor_id; UTC; área_id; entidad_tipo/id; antes/después JSON; motivo; correlation_id | Solo anexado; acceso según ámbito |
| Exportación | id; solicitante; filtros JSON; corte; formato; estado; storage_key; expira | Permisos reevaluados antes de descargar |

## Matriz de permisos productivos

| Acción | Supervisor | Jefe | Responsable con cuenta | Contacto sin cuenta |
|---|---|---|---|---|
| Consultar | Cuatro áreas | Su área | Sus actividades autorizadas | No |
| Crear proyecto / actividad | Sí | Su área | No | No |
| Reportar avance / evidencia | Sí | Su área | Sus actividades | No; reporta jefe |
| Proponer reprogramación | Sí, requiere otro revisor autorizado si aplica separación | Su área | Propuesta vía jefe | No |
| Aprobar fecha / cierre / cancelación | Sí; no autoaprobar solicitudes propias en producción | No | No | No |
| Revisar control | Supervisor o revisor designado | Si fue designado y no es autor cuando exige separación | Solo si designado | No |
| Gestionar MIT | Plan propio y revisión autorizada | Plan propio | Plan propio | No |
| Configurar remitentes | Sí | No | No | No |
| Recibir notificaciones | Si configurado | Si configurado | Si configurado | Sí, canal autorizado |
| Exportar | Consolidado | Su área | Sus datos si se habilita | No |

En el prototipo, el selector de persona permite demostrar al supervisor y los cuatro jefes; no implementa usuarios responsables ni autenticación. El supervisor puede simular la creación de una solicitud y su decisión para recorrer la demostración. En producción debe aplicarse separación de solicitante y aprobador con suplente/revisor autorizado cuando el supervisor origine una solicitud.

## Estados y transiciones

| Origen | Acción | Destino | Condición |
|---|---|---|---|
| Pendiente | Iniciar | En proceso | WIP y dependencias válidos |
| Pendiente / En proceso | Bloquear | Bloqueada | Causa, dueño de desbloqueo y revisión |
| Bloqueada | Desbloquear / devolver a planificación | En proceso / Pendiente | Acción registrada; WIP al iniciar |
| En proceso / Pendiente / Bloqueada | Solicitar cierre | En revisión de cierre | Controles obligatorios y evidencia final |
| En revisión de cierre | Aprobar cierre | Completada | Supervisor/revisor autorizado; vuelve a validar requisitos |
| En revisión de cierre | Devolver cierre | En proceso | Observación obligatoria |
| Cualquier abierta | Aprobar cancelación | Cancelada | Motivo y obligación revisada |
| Completada / Cancelada | Reabrir | En proceso | Solo supervisor, motivo y nuevo ciclo; control WIP |

Una solicitud de fecha tiene un estado independiente del de la actividad. No agregar «reprogramada» al flujo Kanban: se perdería el estado de ejecución. MIT cumplida tampoco equivale a actividad completada.

## Contrato de API propuesto

Base `/api/v1`, JSON, sesión autenticada. Rutas como contrato para el backend pendiente; no son endpoints activos en esta entrega. Todas validan ámbito y devuelven errores legibles. Usar `Idempotency-Key` en comandos que puedan repetirse y `expected_version` para concurrencia.

| Método / ruta | Entrada clave | Resultado y validación |
|---|---|---|
| GET /me | Sesión | Rol, área y permisos efectivos |
| GET /areas | Filtros permitidos | Cuatro áreas visibles según permiso |
| GET /boards | Sesión y ámbito | Seis cuadros; GEN y JC no son áreas adicionales |
| POST /projects | Área, objetivo, entregable, fechas | 201 + ID y versión |
| GET /activities | Área, proyecto, estado, fecha, texto, cursor | Página, siguiente cursor y corte |
| POST /activities | Campos obligatorios | 201, original=vigente, auditoría |
| PATCH /activities/{id} | Campos editables, expected_version | 200 o 409; fecha original no editable |
| POST /activities/{id}/updates | Texto, avance, próxima acción | 201 reporte anexado |
| POST /activities/{id}/transition | Acción, bloqueo, expected_version | Valida grafo de estados y WIP |
| POST /activities/{id}/date-requests | Anterior, propuesta, versión, seis campos de justificación | 201 solicitud o 409 pendiente existente |
| POST /date-requests/{id}/decision | Aprobar/rechazar, comentario, versión | Transacción fecha + evento outbox; 403 si no autorizado |
| POST /activities/{id}/controls | Plan/versión, criterios, pesos | Valida suma 100 |
| POST /evidence/upload-intents | Tipo, MIME, tamaño, entidad | Autorización temporal; verificar contenido al confirmar |
| POST /evidence | Archivo confirmado o enlace | 201 evidencia versionada |
| POST /controls/{id}/review | Decisión, evidencia, observación | Actualiza avance calculado |
| POST /activities/{id}/close-requests | Resultado, evidencia final | 201 + En revisión si cumple puerta |
| POST /close-requests/{id}/decision | Decisión, comentario, versión | Cierre/retorno + auditoría + anulación de trabajos |
| POST /activities/{id}/cancel-requests | Motivo, impacto | Revisión independiente |
| POST /activities/{id}/reopen | Motivo, planificación | Nuevo ciclo; supervisor |
| GET /mit?date=AAAA-MM-DD | Usuario autorizado | Plan inicial y vigente |
| POST /mit | Fecha, actividad, resultado, criterio | Máximo tres; unicidad transaccional |
| POST /mit/{id}/replace | Nueva actividad, resultado, motivo | Sustitución conservando historial |
| POST /mit/{id}/validate | Evidencia, decisión, comentario | Validación diaria sin cerrar padre |
| POST /connections/{provider}/start | Tipo personal/oficina | Flujo OAuth autorizado |
| DELETE /connections/{id} | Sesión supervisor | Revocación y suspensión de envíos |
| POST /notifications/preview | Regla/actividad, canales | Render y destinatarios; no envía |
| POST /notifications/send | Preview vigente, idempotencia | Programa envío; no presume entrega |
| POST /webhooks/{provider} | Evento firmado oficial | Validación y deduplicación |
| GET /reports/summary | Filtros y período | Datos con denominadores y corte |
| POST /exports | Formato, filtros | Trabajo asíncrono para volumen alto |

Códigos: 400 formato inválido; 401 no autenticado; 403 sin permiso; 404 no encontrado sin revelar entidad ajena; 409 versión/conflicto; 422 regla de negocio; 429 límite; 503 dependencia no disponible. Evitar cuerpos con datos privados en errores.

## Reglas de notificación y concurrencia

1. Crear/modificar compromiso y outbox en la misma transacción.
2. Clave de deduplicación: `actividad_id|version_fecha|evento|receptor_id|canal|ventana` con restricción única.
3. Worker adquiere lock con vencimiento; verifica estado, versión vigente, consentimiento, remitente y horario.
4. Si se aprobó otra fecha, anula trabajos no enviados de la anterior. Si ya se inició una llamada externa puede haber un mensaje en vuelo: registrarlo, no prometer retirarlo.
5. Un timeout tras llamar al proveedor deja resultado incierto; consultar/reconciliar cuando la API lo permita antes de reintentar. Límite de intentos y atención manual; no afirmar exactamente una entrega externa.
6. Guardar ID del proveedor; Microsoft Graph 202 significa aceptado. WhatsApp entrega estados por webhook autenticado según documentación oficial vigente.
7. Evento repetido no duplica notificaciones; entregado no retrocede por un evento aceptado retrasado.

## Plan de pruebas y salida a producción

Cada historia tiene T1 positivo, T2 negativo y T3 consistencia/ámbito en `BACKLOG.md`; son pruebas especificadas, no todas ejecutadas. La suite incluida prueba reglas del prototipo, no el sistema objetivo.

Piloto productivo: un supervisor, un jefe por área, al menos dos actividades por área, controles y evidencias de prueba, una reprogramación rechazada y otra aprobada, bloqueo, delegación aceptada y rechazada, tres MIT y una cuarta rechazada, cierre devuelto y aprobado. Probar dos workers concurrentes, webhook duplicado/fuera de orden, timeout ambiguo, conexión revocada y límites de horario. Comprobar accesos directos a IDs y archivos de otra área. Verificar respaldo con restauración de base y archivos.

Documentar evidencia, fecha, entorno, resultado, requisito, responsable y defectos abiertos. El supervisor y los cuatro jefes firman aceptación de su ámbito. No declarar pendientes como terminados por tener una maqueta visible.

## Publicación y operación

Esta entrega se versiona en el repositorio solicitado. `index.html` puede abrirse localmente o publicarse como sitio estático. GitHub Pages debe habilitarse expresamente por el propietario con la visibilidad apropiada: no asumir que la privacidad del repositorio implica privacidad del sitio ni que un plan permite cualquier combinación. El sitio solo lleva datos ficticios; la aplicación de producción debe usar hosting autenticado, API, base, almacenamiento y worker separados. El README diferencia estado actual y objetivo.

Fuentes verificadas para el contrato de mensajería: [Microsoft Graph sendMail](https://learn.microsoft.com/en-us/graph/api/user-sendmail?view=graph-rest-1.0) y [WhatsApp Business Platform](https://developers.facebook.com/documentation/business-messaging/whatsapp/about-the-platform). Los permisos y las plantillas se verifican de nuevo al implementar la integración concreta.


La ampliación vigente se define en SEIS-CUADROS.md: cuadro propietario distinto de área, estado Por confirmar, conservación de fechas de fuente, exclusiones trazables y separación de código público y datos locales.
