# Estado de entrega y validación

## Entregables preparados

- Prompt maestro con Eisenhower, MIT, Kanban, proyectos y controles, gobierno y notificaciones.
- Backlog: **88 historias**, **14 épicas**, **264 criterios de aceptación**, **352 subtareas** y **264 casos de prueba especificados**.
- Versiones Markdown, CSV y JSON del backlog.
- Guía de réplica para I+D, Ingeniería Concurrente y Gestión Tecnológica; plantillas operativas por área.
- Diccionario de datos, matriz de permisos, estados y contrato de API propuesto.
- Web autónoma, código fuente, instrucciones y pruebas.

Los 264 casos son parte de la especificación del sistema productivo. No se declara que todos se hayan ejecutado ni que las 88 historias estén implementadas.

## Matriz de alcance real

| Función | Estado en esta entrega | Alcance productivo pendiente |
|---|---|---|
| Dashboard y filtros | Implementado localmente | Agregación autorizada en servidor, escala y cohortes |
| Consulta del prompt y backlog | Implementada en web y archivos | Refinamiento con el equipo |
| Cuatro áreas y selección de rol | Simulación local | Cuentas reales, sesiones y permisos de servidor |
| Alta y seguimiento de actividad | Implementado localmente | Base compartida y concurrencia multiusuario |
| Eisenhower | Cálculo de cuadrante por importancia y fecha | Override motivado y delegación con aceptación |
| MIT | Máximo tres, resultados, evidencia, validación y sustitución | Excepciones de importancia, ordenación avanzada y revisión delegada |
| Kanban | Arrastre y formulario; WIP inicial | Dependencias, límites configurables y excepciones autorizadas |
| Proyectos | Plantillas por área y proyecto de ejemplo | CRUD de proyectos, dependencias y versionado de planes |
| Controles | Copia por área, pesos y aprobación local | Fechas/responsables por control y revisores delegados |
| Evidencias | Enlaces y versiones locales | Archivos privados, límites MIME y revisión de contenido |
| Reprogramación | Solicitud completa, decisión, contador e historial | Transacción de base/outbox y control de concurrencia entre usuarios |
| Cierre | Puerta por controles, evidencia y decisión | Separación real de funciones, cancelación y reapertura |
| Auditoría | Historial local de demostración | Registro de solo anexado protegido en servidor |
| Notificaciones | Vista previa y registro Simulada | Cuentas autorizadas, worker, envío real, webhooks y seguimiento |
| CSV / JSON / Markdown | Descargas implementadas | Importadores específicos y XLSX productivo |
| PDF | Impresión de vista desde navegador | Reporte ejecutivo generado en servidor |
| Persistencia | localStorage del navegador | Base central, respaldo y recuperación institucional |
| GitHub | Publicados en guillermogiraldofac-lab/Seguimiento-tareas-trabajo, rama main | El hosting público es una configuración independiente |

## Validaciones ejecutadas

**Ocho pruebas automatizadas de dominio, todas aprobadas**, con Node.js y sin dependencias de ejecución:

1. Cuatro combinaciones de Eisenhower.
2. Fechas civiles, cambio de año, diferencia de días y fecha inexistente.
3. Solicitud, rechazo y aprobación de fecha sin alterar original.
4. Conflicto de versión sin cambios parciales en aprobación.
5. Cierre bloqueado sin controles, evidencia válida y autorización del supervisor.
6. Máximo tres MIT, duplicados, importancia, resultado y ámbito.
7. Transiciones, bloqueo completo y WIP.
8. Ámbito de acceso, enlaces y neutralización de fórmulas CSV.

**Nueve comprobaciones de interfaz aprobadas en Chrome headless**, sin errores JavaScript:

1. Diez vistas navegables.
2. Backlog filtrado por Eisenhower: siete historias y detalle de criterios.
3. Jefatura I+D consulta su ámbito y crea una actividad.
4. Solicitar fecha no cambia vigente; aprobar conserva original y aumenta contador.
5. Cierre se bloquea sin controles; aprobar cuatro controles permite solicitar y aprobar cierre.
6. Cuarta MIT del día rechazada.
7. Notificación registrada exclusivamente como Simulada.
8. Persistencia de la reprogramación y cierre al recargar.
9. Navegación y resumen visibles a 390 px.

Se inspeccionaron capturas de escritorio y móvil. Esto no sustituye una auditoría de accesibilidad ni pruebas productivas de seguridad, rendimiento, proveedores externos o sincronización multiusuario. No se enviaron mensajes reales.

## Reproducibilidad

```sh
node scripts/sync-content.mjs
node scripts/build.mjs
node --test tests/*.test.mjs
```

La prueba opcional de interfaz está en `tests/ui-smoke.mjs`. Requiere Playwright disponible en el entorno y Chrome instalado; no es dependencia del sitio. Ejecutar `node tests/ui-smoke.mjs`; genera resultados y capturas en `work/ui-results/`, ignorado por Git. Si Playwright está en otra ubicación, usar `PLAYWRIGHT_MODULE` con su ruta importable. La prueba usa un perfil temporal aislado, nunca las sesiones personales del navegador.

## Siguiente paso para operación real

Validar el backlog con el supervisor y los cuatro jefes, acordar stack y alojamiento institucional, implementar P0 junto a sus habilitadores, conectar cuentas autorizadas y ejecutar el piloto de la guía. Las credenciales y políticas de oficina se configuran en el servidor; no se solicitan por documentos, código ni archivos públicos.


## Versión 2 — cuatro áreas y seis cuadros

El backlog vigente tiene **102 historias en 16 épicas**, **306 criterios** y **306 pruebas especificadas**. Las cifras de la primera parte documentan la entrega inicial. El registro real del usuario se conserva en una copia local externa al repositorio público.

La ampliación incorpora el cuadro de Planeación, Generales y Jefe del Centro como categorías distintas, procedencia de importación, fechas sin inferencias, estado Por confirmar y exclusión trazable por marcas de cumplimiento. Las prioridades desconocidas permanecen sin clasificar.

Validación ejecutada: **14 pruebas automatizadas de dominio y límites de compilación**, todas aprobadas; **nueve comprobaciones de interfaz de la demostración pública** y **nueve de la copia local**, todas aprobadas. La copia local no efectuó solicitudes HTTP externas durante su prueba. El libro de seis hojas se reabrió para comprobar estructura y ausencia de errores de celda; no contiene fórmulas.

Estos resultados corresponden al prototipo. No acreditan permisos de servidor, integraciones de mensajería, cifrado propio de archivos ni uso multiusuario.


## Versión 3 — control dinámico

La pantalla inicial ahora es Centro de control. Permite alta sencilla y edición de tareas, registro fechado de avances, curva por actividad, días desde inicio real y transición de estado, cronograma de ejecución, filtros gráficos por dependencia y alertas de seguimiento. Los datos desconocidos se mantienen sin registrar. Ver CONTROL-DINAMICO.md para fórmulas y alcance.

Validación de la versión dinámica: 22 pruebas automatizadas aprobadas; 10 comprobaciones de interfaz con ejemplos y 11 con la copia local, incluyendo edición, reportes sucesivos, evolución, inicio real, fechas, filtros, cronograma, persistencia y móvil. Los datos introducidos durante las pruebas estuvieron en perfiles temporales; no se incorporaron como avances reales en la carga inicial del usuario.

## Versión 4 — oficina y GABY (estado vigente)

Esta sección reemplaza los límites de persistencia y comunicaciones descritos para versiones anteriores. Se incluyen base SQLite, historial de revisiones, servidor de sesiones con ámbito por usuario, cola de avisos, 24 cupos más Jefatura, contactos editables, asignación, prioridad, antigüedad desde asignación, conversación, plan semanal, informes y asistente guiado. El modo autónomo sigue siendo local y su selector de rol sigue siendo demostrativo.

El servidor prepara asignaciones, preavisos mínimos de cinco días, vencimientos, atrasos y planes semanales. Hay adaptadores SMTP/Microsoft Graph y WhatsApp Business configurables, y colas para GABY/Gmail conectado y WhatsApp personal. Generales agrupa los cuatro jefes en un correo; Jefatura se dirige solo a su titular. La programación de GABY requiere autorización y disponibilidad del equipo; no se activa por descargar el código.

Validación ejecutada: **25 pruebas JavaScript**, **15 pruebas del servidor**, **10 comprobaciones de interfaz genérica**, **11 de seguimiento local** y **8 controles de integración** (migración, contactos, informes, creación guiada, persistencia, conflicto de revisión, ámbito de mensajes y archivos privados). Todos aprobados con datos de prueba en instancias separadas. No se enviaron comunicaciones reales durante estas pruebas; no se acredita entrega por proveedor, ni una auditoría de seguridad para despliegue institucional.

Pendiente de despliegue: alojamiento compartido HTTPS, cuentas del personal, almacenamiento de adjuntos y webhooks/respuestas de proveedores. Ver OPERACION-GABY.md para requisitos y límites. No contiene contactos ni tareas reales del usuario.

## Módulos personales y acceso autenticado

Se implementaron ingreso con correo y celular colombiano sin +57 como contraseña inicial, provisión desde contactos, cambio voluntario a contraseña personal, cierre de sesión y módulos por dependencia/integrante. Los jefes consultan su área y Generales; los integrantes solo sus actividades asignadas en su área. JC se mantiene exclusivamente para SUP. La API de actualización personal valida acciones y ámbito sin aceptar reemplazos arbitrarios del estado global.

La API administrativa ahora requiere sesión supervisora o un token privado local para GABY; estar en localhost ya no concede supervisión. La pantalla de acceso no incluye datos reales. El acceso desde otros equipos exige despliegue HTTPS en la red o servidor autorizado. Ver MODULOS-PERSONALES.md. Validación vigente: 34 pruebas Python, 25 JavaScript y 13 verificaciones de interfaz/API del portal, todas aprobadas con datos ficticios.
