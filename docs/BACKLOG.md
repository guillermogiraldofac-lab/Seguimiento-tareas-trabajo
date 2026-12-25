# Backlog de desarrollo — Cuatro áreas y seis cuadros

102 historias en 16 épicas; 306 criterios y 306 casos de prueba especificados. P0 = MVP; P1 = siguiente entrega. El prototipo local no acredita backend ni integraciones productivas.

## Uso y alcance

Separar este backlog de desarrollo de las tareas reales del centro. Respetar dependencias, incluso cuando una historia P1 sea habilitadora de una P0. Estimaciones y fechas por refinar con el equipo. Adjuntar evidencia de aceptación antes de dar una historia por terminada. La ampliación de importación y cuadros se define en SEIS-CUADROS.md.

## GOB — Gobierno, usuarios y permisos

### GOB-01 · Catálogo de las cuatro áreas

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito catálogo de las cuatro áreas para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Solo I+D, IC, GT y Planeación están activas al iniciar

**Datos:** area.id, area.nombre, area.activa.

**Dependencias:** Ninguna.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Al iniciar se ven las cuatro áreas con su nombre completo.
2. Dado un caso inválido o de borde: Un código de área inexistente se rechaza sin crear actividad.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para catálogo de las cuatro áreas.
- [ ] Implementar persistencia y autorización sobre area.id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar GOB-01-T1, GOB-01-T2 y GOB-01-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **GOB-01-T1:** Al iniciar se ven las cuatro áreas con su nombre completo. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **GOB-01-T2:** Un código de área inexistente se rechaza sin crear actividad. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **GOB-01-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### GOB-02 · Asignación de cuatro jefes

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito asignación de cuatro jefes para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Un jefe activo por área y una persona puede suplirse con vigencia

**Datos:** area.jefe_id, jefatura.desde, jefatura.hasta.

**Dependencias:** GOB-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Al cambiar jefe se conserva el historial de titularidad.
2. Dado un caso inválido o de borde: Un jefe inactivo no puede seguir editando al revocar su sesión.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para asignación de cuatro jefes.
- [ ] Implementar persistencia y autorización sobre area.jefe_id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar GOB-02-T1, GOB-02-T2 y GOB-02-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **GOB-02-T1:** Al cambiar jefe se conserva el historial de titularidad. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **GOB-02-T2:** Un jefe inactivo no puede seguir editando al revocar su sesión. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **GOB-02-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### GOB-03 · Acceso por área en servidor

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito acceso por área en servidor para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Cada jefe escribe y consulta solo su área; supervisor consolida

**Datos:** usuario.rol, usuario.area_id.

**Dependencias:** GOB-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Jefe I+D crea una actividad de I+D y la consulta.
2. Dado un caso inválido o de borde: Una petición directa al ID de IC responde acceso denegado sin datos.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para acceso por área en servidor.
- [ ] Implementar persistencia y autorización sobre usuario.rol.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar GOB-03-T1, GOB-03-T2 y GOB-03-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **GOB-03-T1:** Jefe I+D crea una actividad de I+D y la consulta. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **GOB-03-T2:** Una petición directa al ID de IC responde acceso denegado sin datos. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **GOB-03-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### GOB-04 · Responsables con y sin cuenta

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito responsables con y sin cuenta para mantener compromisos verificables de las cuatro áreas.

**Reglas:** El contacto puede existir sin credenciales; no hereda acceso

**Datos:** contacto.nombre, correo, telefono, usuario_id.

**Dependencias:** GOB-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un contacto sin cuenta recibe asignación registrada y el jefe reporta por él.
2. Dado un caso inválido o de borde: Invitar un correo no le otorga privilegios de jefe ni supervisor.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para responsables con y sin cuenta.
- [ ] Implementar persistencia y autorización sobre contacto.nombre.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar GOB-04-T1, GOB-04-T2 y GOB-04-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **GOB-04-T1:** Un contacto sin cuenta recibe asignación registrada y el jefe reporta por él. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **GOB-04-T2:** Invitar un correo no le otorga privilegios de jefe ni supervisor. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **GOB-04-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### GOB-05 · Sesiones e invitaciones

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como usuario con acceso, necesito sesiones e invitaciones para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Invitaciones limitadas, expirables y rol asignado por supervisor

**Datos:** invitacion.estado, expira, rol, sesion.id.

**Dependencias:** GOB-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un invitado activa su acceso dentro del período permitido.
2. Dado un caso inválido o de borde: Invitación expirada o ya usada no crea otra sesión.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para sesiones e invitaciones.
- [ ] Implementar persistencia y autorización sobre invitacion.estado.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar GOB-05-T1, GOB-05-T2 y GOB-05-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **GOB-05-T1:** Un invitado activa su acceso dentro del período permitido. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **GOB-05-T2:** Invitación expirada o ya usada no crea otra sesión. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **GOB-05-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### GOB-06 · Suplencia y desactivación

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito suplencia y desactivación para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Suplencias tienen intervalo y revocación auditada

**Datos:** suplencia.inicio, fin, area_id, actor_id.

**Dependencias:** GOB-05.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un suplente accede durante su vigencia y la bitácora identifica al actor real.
2. Dado un caso inválido o de borde: Al vencer la suplencia el acceso se bloquea aunque tenga la vista abierta.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para suplencia y desactivación.
- [ ] Implementar persistencia y autorización sobre suplencia.inicio.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar GOB-06-T1, GOB-06-T2 y GOB-06-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **GOB-06-T1:** Un suplente accede durante su vigencia y la bitácora identifica al actor real. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **GOB-06-T2:** Al vencer la suplencia el acceso se bloquea aunque tenga la vista abierta. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **GOB-06-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

## PRO — Proyectos y puntos de control

### PRO-01 · Crear proyecto por área

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito crear proyecto por área para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Proyecto exige objetivo, entregable, jefe, fechas y área propietaria

**Datos:** proyecto.id, nombre, objetivo, entregable, inicio, fin, area_id.

**Dependencias:** GOB-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un proyecto válido queda disponible al crear actividades de esa área.
2. Dado un caso inválido o de borde: Fecha fin anterior al inicio o área ajena se rechaza.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para crear proyecto por área.
- [ ] Implementar persistencia y autorización sobre proyecto.id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar PRO-01-T1, PRO-01-T2 y PRO-01-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **PRO-01-T1:** Un proyecto válido queda disponible al crear actividades de esa área. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **PRO-01-T2:** Fecha fin anterior al inicio o área ajena se rechaza. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **PRO-01-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### PRO-02 · Copiar plantilla del área

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito copiar plantilla del área para mantener compromisos verificables de las cuatro áreas.

**Reglas:** I+D, IC, GT y Planeación tienen plantillas versionadas distintas

**Datos:** plantilla.id, version, area_id, control_instancia.origen.

**Dependencias:** PRO-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Al crear se copian los controles con versión de origen.
2. Dado un caso inválido o de borde: Actualizar la plantilla no cambia instancias ya iniciadas.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para copiar plantilla del área.
- [ ] Implementar persistencia y autorización sobre plantilla.id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar PRO-02-T1, PRO-02-T2 y PRO-02-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **PRO-02-T1:** Al crear se copian los controles con versión de origen. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **PRO-02-T2:** Actualizar la plantilla no cambia instancias ya iniciadas. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **PRO-02-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### PRO-03 · Plan de puntos de control

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito plan de puntos de control para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Cada control exige criterio, responsable, fecha, peso y obligatoriedad

**Datos:** control.nombre, criterio, responsable_id, vence, peso, obligatorio.

**Dependencias:** PRO-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un plan con pesos que suman 100 puede activarse.
2. Dado un caso inválido o de borde: Pesos negativos o suma distinta de 100 impiden activar el plan.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para plan de puntos de control.
- [ ] Implementar persistencia y autorización sobre control.nombre.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar PRO-03-T1, PRO-03-T2 y PRO-03-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **PRO-03-T1:** Un plan con pesos que suman 100 puede activarse. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **PRO-03-T2:** Pesos negativos o suma distinta de 100 impiden activar el plan. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **PRO-03-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### PRO-04 · Dependencias entre actividades

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito dependencias entre actividades para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Las dependencias no forman ciclos y respetan accesos

**Datos:** dependencia.predecesora_id, sucesora_id, tipo.

**Dependencias:** ACT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Una actividad muestra qué predecesora impide iniciar.
2. Dado un caso inválido o de borde: A depende de B y B depende de A se rechaza sin exponer datos de otra área.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para dependencias entre actividades.
- [ ] Implementar persistencia y autorización sobre dependencia.predecesora_id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar PRO-04-T1, PRO-04-T2 y PRO-04-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **PRO-04-T1:** Una actividad muestra qué predecesora impide iniciar. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **PRO-04-T2:** A depende de B y B depende de A se rechaza sin exponer datos de otra área. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **PRO-04-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### PRO-05 · Colaboración entre áreas

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito colaboración entre áreas para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Área propietaria única; se concede acceso puntual a colaboradores

**Datos:** colaboracion.usuario_id, actividad_id, permiso.

**Dependencias:** GOB-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un colaborador ve la actividad compartida autorizada.
2. Dado un caso inválido o de borde: El permiso puntual no permite listar el resto del área.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para colaboración entre áreas.
- [ ] Implementar persistencia y autorización sobre colaboracion.usuario_id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar PRO-05-T1, PRO-05-T2 y PRO-05-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **PRO-05-T1:** Un colaborador ve la actividad compartida autorizada. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **PRO-05-T2:** El permiso puntual no permite listar el resto del área. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **PRO-05-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### PRO-06 · Avance verificado por pesos

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito avance verificado por pesos para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Solo pesan controles aprobados y 100 se reserva al cierre

**Datos:** control.estado, control.peso, actividad.avance_verificado.

**Dependencias:** PRO-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Controles aprobados de pesos 20 y 30 muestran 50 por ciento verificado.
2. Dado un caso inválido o de borde: Todos los controles aprobados sin cierre muestran 99 y no Completada.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para avance verificado por pesos.
- [ ] Implementar persistencia y autorización sobre control.estado.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar PRO-06-T1, PRO-06-T2 y PRO-06-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **PRO-06-T1:** Controles aprobados de pesos 20 y 30 muestran 50 por ciento verificado. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **PRO-06-T2:** Todos los controles aprobados sin cierre muestran 99 y no Completada. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **PRO-06-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### PRO-07 · Cambios de plan en ejecución

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito cambios de plan en ejecución para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Cambiar criterios o pesos activos requiere solicitud y motivo

**Datos:** plan.version, solicitud_plan.motivo, decision.

**Dependencias:** PRO-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Aprobar una nueva versión conserva la anterior y recalcula avance.
2. Dado un caso inválido o de borde: Un jefe no modifica directamente pesos de un plan activo.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para cambios de plan en ejecución.
- [ ] Implementar persistencia y autorización sobre plan.version.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar PRO-07-T1, PRO-07-T2 y PRO-07-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **PRO-07-T1:** Aprobar una nueva versión conserva la anterior y recalcula avance. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **PRO-07-T2:** Un jefe no modifica directamente pesos de un plan activo. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **PRO-07-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

## ACT — Registro y seguimiento de actividades

### ACT-01 · Alta de actividad completa

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito alta de actividad completa para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Exigir título, entregable, proyecto, área, responsable e inicio y vencimiento

**Datos:** actividad.id, titulo, descripcion, entregable, proyecto_id, area_id, responsable_id, inicio, fecha_original, fecha_vigente.

**Dependencias:** PRO-01, GOB-04.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Al guardar se genera ID y fecha original igual a vigente.
2. Dado un caso inválido o de borde: Campos obligatorios vacíos o proyecto de otra área no se guardan.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para alta de actividad completa.
- [ ] Implementar persistencia y autorización sobre actividad.id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar ACT-01-T1, ACT-01-T2 y ACT-01-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **ACT-01-T1:** Al guardar se genera ID y fecha original igual a vigente. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **ACT-01-T2:** Campos obligatorios vacíos o proyecto de otra área no se guardan. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **ACT-01-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### ACT-02 · Validaciones de fechas civiles

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito validaciones de fechas civiles para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Fechas YYYY-MM-DD y vencimiento mayor o igual al inicio

**Datos:** actividad.inicio, fecha_original, fecha_vigente, config.zona.

**Dependencias:** ACT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Una tarea que vence hoy muestra Vence hoy y cero atraso.
2. Dado un caso inválido o de borde: Cambiar zona del navegador no debe desplazar un día el compromiso.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para validaciones de fechas civiles.
- [ ] Implementar persistencia y autorización sobre actividad.inicio.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar ACT-02-T1, ACT-02-T2 y ACT-02-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **ACT-02-T1:** Una tarea que vence hoy muestra Vence hoy y cero atraso. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **ACT-02-T2:** Cambiar zona del navegador no debe desplazar un día el compromiso. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **ACT-02-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### ACT-03 · Registro sucesivo de avances

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como responsable, necesito registro sucesivo de avances para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Cada reporte conserva autor, fecha, porcentaje y texto

**Datos:** avance.id, actividad_id, porcentaje, texto, autor_id, creado_utc.

**Dependencias:** ACT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Nuevo avance aparece primero y los anteriores siguen consultables.
2. Dado un caso inválido o de borde: Un porcentaje fuera de 0 a 100 o texto vacío se rechaza.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para registro sucesivo de avances.
- [ ] Implementar persistencia y autorización sobre avance.id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar ACT-03-T1, ACT-03-T2 y ACT-03-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **ACT-03-T1:** Nuevo avance aparece primero y los anteriores siguen consultables. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **ACT-03-T2:** Un porcentaje fuera de 0 a 100 o texto vacío se rechaza. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **ACT-03-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### ACT-04 · Tabla de seguimiento y búsqueda

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito tabla de seguimiento y búsqueda para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Tabla paginada con responsable, área, fechas, estado, avance y reprogramaciones

**Datos:** filtros.area, estado, responsable, proyecto, fecha, texto.

**Dependencias:** ACT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Buscar y combinar filtros devuelve solo coincidencias autorizadas.
2. Dado un caso inválido o de borde: Exportar o cambiar página no reinicia silenciosamente los filtros.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para tabla de seguimiento y búsqueda.
- [ ] Implementar persistencia y autorización sobre filtros.area.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar ACT-04-T1, ACT-04-T2 y ACT-04-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **ACT-04-T1:** Buscar y combinar filtros devuelve solo coincidencias autorizadas. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **ACT-04-T2:** Exportar o cambiar página no reinicia silenciosamente los filtros. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **ACT-04-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### ACT-05 · Actividad sin actualización

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito actividad sin actualización para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Umbral inicial 7 días calendario, configurable

**Datos:** actividad.ultima_actualizacion, config.umbral_reporte.

**Dependencias:** ACT-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Actividad abierta sin reporte en el umbral aparece señalada.
2. Dado un caso inválido o de borde: Una actividad completada no se cuenta como desactualizada.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para actividad sin actualización.
- [ ] Implementar persistencia y autorización sobre actividad.ultima_actualizacion.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar ACT-05-T1, ACT-05-T2 y ACT-05-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **ACT-05-T1:** Actividad abierta sin reporte en el umbral aparece señalada. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **ACT-05-T2:** Una actividad completada no se cuenta como desactualizada. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **ACT-05-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### ACT-06 · Bloqueos y próxima acción

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito bloqueos y próxima acción para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Bloquear exige causa, dueño de desbloqueo y próxima revisión

**Datos:** bloqueo.causa, responsable_id, revision, actividad.proxima_accion.

**Dependencias:** ACT-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Al bloquear se conserva el avance y se muestra acción de recuperación.
2. Dado un caso inválido o de borde: No se permite estado Bloqueada sin responsable de desbloqueo.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para bloqueos y próxima acción.
- [ ] Implementar persistencia y autorización sobre bloqueo.causa.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar ACT-06-T1, ACT-06-T2 y ACT-06-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **ACT-06-T1:** Al bloquear se conserva el avance y se muestra acción de recuperación. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **ACT-06-T2:** No se permite estado Bloqueada sin responsable de desbloqueo. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **ACT-06-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### ACT-07 · Edición concurrente

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito edición concurrente para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Toda edición usa versión del registro

**Datos:** actividad.version, request.expected_version.

**Dependencias:** ACT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Dos ediciones simultáneas hacen que la segunda reciba conflicto y pueda recargar.
2. Dado un caso inválido o de borde: No se sobrescribe el reporte de otro usuario silenciosamente.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para edición concurrente.
- [ ] Implementar persistencia y autorización sobre actividad.version.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar ACT-07-T1, ACT-07-T2 y ACT-07-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **ACT-07-T1:** Dos ediciones simultáneas hacen que la segunda reciba conflicto y pueda recargar. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **ACT-07-T2:** No se sobrescribe el reporte de otro usuario silenciosamente. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **ACT-07-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

## EIS — Matriz de Eisenhower

### EIS-01 · Importancia fundamentada

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito importancia fundamentada para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Importancia es independiente de urgencia y requiere fundamento

**Datos:** actividad.importante, motivo_importancia, obligacion.

**Dependencias:** ACT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Marcar importante y registrar impacto deja la decisión auditada.
2. Dado un caso inválido o de borde: Una obligación declarada no puede quedar no importante sin revisión del supervisor.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para importancia fundamentada.
- [ ] Implementar persistencia y autorización sobre actividad.importante.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar EIS-01-T1, EIS-01-T2 y EIS-01-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **EIS-01-T1:** Marcar importante y registrar impacto deja la decisión auditada. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **EIS-01-T2:** Una obligación declarada no puede quedar no importante sin revisión del supervisor. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **EIS-01-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### EIS-02 · Urgencia sugerida por vencimiento

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como sistema, necesito urgencia sugerida por vencimiento para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Vencidas y fechas dentro de 3 días inclusive son urgentes por defecto

**Datos:** fecha_vigente, config.umbral_urgencia, control.vence.

**Dependencias:** ACT-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Con fecha hoy más 3 se sugiere urgente y hoy más 4 no urgente.
2. Dado un caso inválido o de borde: Una fecha pasada nunca se sugiere no urgente por ser negativa la diferencia.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para urgencia sugerida por vencimiento.
- [ ] Implementar persistencia y autorización sobre fecha_vigente.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar EIS-02-T1, EIS-02-T2 y EIS-02-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **EIS-02-T1:** Con fecha hoy más 3 se sugiere urgente y hoy más 4 no urgente. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **EIS-02-T2:** Una fecha pasada nunca se sugiere no urgente por ser negativa la diferencia. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **EIS-02-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### EIS-03 · Cálculo de cuatro cuadrantes

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como sistema, necesito cálculo de cuatro cuadrantes para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Q1 I+U, Q2 I+no U, Q3 no I+U, Q4 no I+no U

**Datos:** importante, urgente_final, cuadrante.

**Dependencias:** EIS-01, EIS-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Las cuatro combinaciones generan exactamente un cuadrante cada una.
2. Dado un caso inválido o de borde: Cambiar el cuadrante no cambia el estado de ejecución.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para cálculo de cuatro cuadrantes.
- [ ] Implementar persistencia y autorización sobre importante.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar EIS-03-T1, EIS-03-T2 y EIS-03-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **EIS-03-T1:** Las cuatro combinaciones generan exactamente un cuadrante cada una. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **EIS-03-T2:** Cambiar el cuadrante no cambia el estado de ejecución. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **EIS-03-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### EIS-04 · Override de urgencia

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito override de urgencia para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Se conserva sugerencia y decisión manual con motivo y caducidad

**Datos:** override.valor, motivo, autor_id, expira.

**Dependencias:** EIS-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un override vigente se usa y al vencer reaparece la sugerencia.
2. Dado un caso inválido o de borde: Override sin justificación o fecha de expiración no se aplica.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para override de urgencia.
- [ ] Implementar persistencia y autorización sobre override.valor.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar EIS-04-T1, EIS-04-T2 y EIS-04-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **EIS-04-T1:** Un override vigente se usa y al vencer reaparece la sugerencia. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **EIS-04-T2:** Override sin justificación o fecha de expiración no se aplica. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **EIS-04-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### EIS-05 · Acciones por cuadrante

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito acciones por cuadrante para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Q2 solicita programación y Q3 propone delegación

**Datos:** actividad.cuadrante, plan.inicio, delegacion.estado.

**Dependencias:** EIS-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Una Q2 muestra próximo control y una Q3 permite proponer responsable.
2. Dado un caso inválido o de borde: Q3 no asigna a otra persona sin aceptación del receptor.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para acciones por cuadrante.
- [ ] Implementar persistencia y autorización sobre actividad.cuadrante.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar EIS-05-T1, EIS-05-T2 y EIS-05-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **EIS-05-T1:** Una Q2 muestra próximo control y una Q3 permite proponer responsable. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **EIS-05-T2:** Q3 no asigna a otra persona sin aceptación del receptor. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **EIS-05-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### EIS-06 · Reconsiderar Q4 sin borrar

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito reconsiderar Q4 sin borrar para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Eliminar es recomendación de cancelación revisable

**Datos:** solicitud_cancelacion.motivo, actividad.obligacion.

**Dependencias:** EIS-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Una Q4 puede enviarse a revisión con análisis de valor.
2. Dado un caso inválido o de borde: Entrar en Q4 no cancela ni borra automáticamente una actividad.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para reconsiderar q4 sin borrar.
- [ ] Implementar persistencia y autorización sobre solicitud_cancelacion.motivo.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar EIS-06-T1, EIS-06-T2 y EIS-06-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **EIS-06-T1:** Una Q4 puede enviarse a revisión con análisis de valor. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **EIS-06-T2:** Entrar en Q4 no cancela ni borra automáticamente una actividad. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **EIS-06-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### EIS-07 · Aceptación de delegación

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como responsable receptor, necesito aceptación de delegación para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Se conserva responsable anterior hasta aceptar y no cambia área

**Datos:** delegacion.origen, destino, plazo, estado, motivo.

**Dependencias:** EIS-05, GOB-04.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Aceptar transfiere responsable y registra notificación al jefe.
2. Dado un caso inválido o de borde: Rechazar o vencer la propuesta deja responsable anterior y registra causa.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para aceptación de delegación.
- [ ] Implementar persistencia y autorización sobre delegacion.origen.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar EIS-07-T1, EIS-07-T2 y EIS-07-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **EIS-07-T1:** Aceptar transfiere responsable y registra notificación al jefe. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **EIS-07-T2:** Rechazar o vencer la propuesta deja responsable anterior y registra causa. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **EIS-07-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

## MIT — Tres prioridades del día

### MIT-01 · Seleccionar hasta tres MIT

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como usuario con acceso, necesito seleccionar hasta tres MIT para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Un máximo de tres actividades distintas por usuario y día local

**Datos:** mit.usuario_id, fecha_local, actividad_id, orden.

**Dependencias:** ACT-01, EIS-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Con tres seleccionadas se pueden ordenar 1 a 3.
2. Dado un caso inválido o de borde: Una cuarta activa o duplicada se rechaza incluso por API.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para seleccionar hasta tres mit.
- [ ] Implementar persistencia y autorización sobre mit.usuario_id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar MIT-01-T1, MIT-01-T2 y MIT-01-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **MIT-01-T1:** Con tres seleccionadas se pueden ordenar 1 a 3. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **MIT-01-T2:** Una cuarta activa o duplicada se rechaza incluso por API. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **MIT-01-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### MIT-02 · Importancia y excepciones MIT

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito importancia y excepciones MIT para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Las MIT son Q1 o Q2 salvo excepción motivada

**Datos:** mit.motivo_excepcion, actividad.cuadrante.

**Dependencias:** MIT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Una actividad importante accesible puede seleccionarse.
2. Dado un caso inválido o de borde: Q3 o Q4 sin motivo o tarea de área no autorizada se rechaza.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para importancia y excepciones mit.
- [ ] Implementar persistencia y autorización sobre mit.motivo_excepcion.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar MIT-02-T1, MIT-02-T2 y MIT-02-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **MIT-02-T1:** Una actividad importante accesible puede seleccionarse. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **MIT-02-T2:** Q3 o Q4 sin motivo o tarea de área no autorizada se rechaza. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **MIT-02-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### MIT-03 · Resultado diario verificable

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como usuario con acceso, necesito resultado diario verificable para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Cada MIT define un resultado de hoy y criterio de cumplimiento

**Datos:** mit.resultado_esperado, criterio, control_id.

**Dependencias:** MIT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Seleccionar un control como resultado deja vínculo con la actividad.
2. Dado un caso inválido o de borde: Seleccionar una actividad sin resultado diario no se confirma.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para resultado diario verificable.
- [ ] Implementar persistencia y autorización sobre mit.resultado_esperado.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar MIT-03-T1, MIT-03-T2 y MIT-03-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **MIT-03-T1:** Seleccionar un control como resultado deja vínculo con la actividad. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **MIT-03-T2:** Seleccionar una actividad sin resultado diario no se confirma. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **MIT-03-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### MIT-04 · Validar cumplimiento MIT

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito validar cumplimiento MIT para mantener compromisos verificables de las cuatro áreas.

**Reglas:** MIT necesita evidencia y validación del resultado diario

**Datos:** mit.evidencia_id, estado, validado_por, validado_utc.

**Dependencias:** MIT-03, EVI-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Validar un hito diario marca MIT cumplida sin cerrar actividad padre.
2. Dado un caso inválido o de borde: Pulsar cumplir sin evidencia no actualiza el indicador.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para validar cumplimiento mit.
- [ ] Implementar persistencia y autorización sobre mit.evidencia_id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar MIT-04-T1, MIT-04-T2 y MIT-04-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **MIT-04-T1:** Validar un hito diario marca MIT cumplida sin cerrar actividad padre. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **MIT-04-T2:** Pulsar cumplir sin evidencia no actualiza el indicador. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **MIT-04-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### MIT-05 · Sustituir MIT con historial

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como usuario con acceso, necesito sustituir MIT con historial para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Sustitución requiere motivo y conserva plan inicial

**Datos:** mit.sustituye_id, motivo_cambio, version.

**Dependencias:** MIT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: La nueva MIT ocupa una de tres plazas y la anterior figura sustituida.
2. Dado un caso inválido o de borde: Borrar la MIT inicial para mejorar indicador no está permitido.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para sustituir mit con historial.
- [ ] Implementar persistencia y autorización sobre mit.sustituye_id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar MIT-05-T1, MIT-05-T2 y MIT-05-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **MIT-05-T1:** La nueva MIT ocupa una de tres plazas y la anterior figura sustituida. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **MIT-05-T2:** Borrar la MIT inicial para mejorar indicador no está permitido. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **MIT-05-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### MIT-06 · Plan de mañana sin arrastre

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como usuario con acceso, necesito plan de mañana sin arrastre para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Planificar mañana no modifica hoy y no traslada pendientes solo

**Datos:** mit.fecha_local, usuario.zona_horaria.

**Dependencias:** MIT-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Abrir mañana muestra su propio plan y permite copiar mediante acción explícita.
2. Dado un caso inválido o de borde: Cambiar día local no marca cumplidas ni arrastra selecciones automáticamente.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para plan de mañana sin arrastre.
- [ ] Implementar persistencia y autorización sobre mit.fecha_local.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar MIT-06-T1, MIT-06-T2 y MIT-06-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **MIT-06-T1:** Abrir mañana muestra su propio plan y permite copiar mediante acción explícita. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **MIT-06-T2:** Cambiar día local no marca cumplidas ni arrastra selecciones automáticamente. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **MIT-06-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### MIT-07 · Métrica MIT transparente

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito métrica MIT transparente para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Cumplidas sobre vigentes; mostrar sustituciones y plan inicial aparte

**Datos:** mit.estado, fecha_local, version.

**Dependencias:** MIT-04, MIT-05.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Dos cumplidas de tres muestran 2/3 y porcentaje correspondiente.
2. Dado un caso inválido o de borde: Sin MIT no muestra 100 por ciento sino Sin planificación.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para métrica mit transparente.
- [ ] Implementar persistencia y autorización sobre mit.estado.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar MIT-07-T1, MIT-07-T2 y MIT-07-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **MIT-07-T1:** Dos cumplidas de tres muestran 2/3 y porcentaje correspondiente. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **MIT-07-T2:** Sin MIT no muestra 100 por ciento sino Sin planificación. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **MIT-07-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

## KAN — Kanban, listas y capacidad

### KAN-01 · Tablero con fuente única

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito tablero con fuente única para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Tabla, matriz, lista y Kanban usan actividad.id compartido

**Datos:** actividad.id, estado, filtros.

**Dependencias:** ACT-04.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Cambiar estado en tarjeta actualiza tabla sin duplicar actividad.
2. Dado un caso inválido o de borde: Filtrar una vista no genera copias persistentes del registro.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para tablero con fuente única.
- [ ] Implementar persistencia y autorización sobre actividad.id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar KAN-01-T1, KAN-01-T2 y KAN-01-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **KAN-01-T1:** Cambiar estado en tarjeta actualiza tabla sin duplicar actividad. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **KAN-01-T2:** Filtrar una vista no genera copias persistentes del registro. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **KAN-01-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### KAN-02 · Transiciones válidas

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como responsable, necesito transiciones válidas para mantener compromisos verificables de las cuatro áreas.

**Reglas:** No existe transición directa a Completada por arrastre

**Datos:** actividad.estado, transicion.accion.

**Dependencias:** KAN-01, EVI-04.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Pendiente puede pasar a En proceso si satisface las reglas.
2. Dado un caso inválido o de borde: De Pendiente a Completada se rechaza y explica el flujo de cierre.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para transiciones válidas.
- [ ] Implementar persistencia y autorización sobre actividad.estado.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar KAN-02-T1, KAN-02-T2 y KAN-02-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **KAN-02-T1:** Pendiente puede pasar a En proceso si satisface las reglas. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **KAN-02-T2:** De Pendiente a Completada se rechaza y explica el flujo de cierre. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **KAN-02-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### KAN-03 · Límite WIP por responsable

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito límite WIP por responsable para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Máximo inicial 3 En proceso por responsable

**Datos:** config.wip, actividad.responsable_id, estado.

**Dependencias:** KAN-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Iniciar la tercera tarea se permite y la cuarta se bloquea.
2. Dado un caso inválido o de borde: Una transferencia de responsable también valida su nueva carga.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para límite wip por responsable.
- [ ] Implementar persistencia y autorización sobre config.wip.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar KAN-03-T1, KAN-03-T2 y KAN-03-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **KAN-03-T1:** Iniciar la tercera tarea se permite y la cuarta se bloquea. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **KAN-03-T2:** Una transferencia de responsable también valida su nueva carga. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **KAN-03-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### KAN-04 · Excepción WIP autorizada

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito excepción WIP autorizada para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Exceder WIP exige motivo y autorización específica

**Datos:** excepcion_wip.aprobador_id, motivo, actividad_id.

**Dependencias:** KAN-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: La tarjeta iniciada por excepción muestra quién autorizó y por qué.
2. Dado un caso inválido o de borde: Un jefe no puede autorizar su propia excepción.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para excepción wip autorizada.
- [ ] Implementar persistencia y autorización sobre excepcion_wip.aprobador_id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar KAN-04-T1, KAN-04-T2 y KAN-04-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **KAN-04-T1:** La tarjeta iniciada por excepción muestra quién autorizó y por qué. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **KAN-04-T2:** Un jefe no puede autorizar su propia excepción. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **KAN-04-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### KAN-05 · Carga bloqueada y revisión

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito carga bloqueada y revisión para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Bloqueadas se cuentan aparte y En revisión cuenta en carga del área

**Datos:** actividad.estado, indicador.carga_total.

**Dependencias:** ACT-06, KAN-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: El resumen muestra en proceso, bloqueadas y revisión por separado.
2. Dado un caso inválido o de borde: Mover a Bloqueada no hace desaparecer la actividad de la carga total.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para carga bloqueada y revisión.
- [ ] Implementar persistencia y autorización sobre actividad.estado.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar KAN-05-T1, KAN-05-T2 y KAN-05-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **KAN-05-T1:** El resumen muestra en proceso, bloqueadas y revisión por separado. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **KAN-05-T2:** Mover a Bloqueada no hace desaparecer la actividad de la carga total. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **KAN-05-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### KAN-06 · Operación accesible de tarjetas

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como usuario con acceso, necesito operación accesible de tarjetas para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Cada arrastre tiene menú de cambio y uso por teclado

**Datos:** ui.foco, ui.etiqueta, actividad.estado.

**Dependencias:** KAN-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Mover con teclado aplica las mismas validaciones que el menú.
2. Dado un caso inválido o de borde: El color por sí solo no identifica bloqueo ni vencimiento.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para operación accesible de tarjetas.
- [ ] Implementar persistencia y autorización sobre ui.foco.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar KAN-06-T1, KAN-06-T2 y KAN-06-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **KAN-06-T1:** Mover con teclado aplica las mismas validaciones que el menú. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **KAN-06-T2:** El color por sí solo no identifica bloqueo ni vencimiento. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **KAN-06-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

## FEC — Fechas y reprogramaciones

### FEC-01 · Fecha original inmutable

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como sistema, necesito fecha original inmutable para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Se fija al alta y solo lectura en todas las APIs de edición

**Datos:** actividad.fecha_original, fecha_vigente, version_fecha.

**Dependencias:** ACT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Editar título o aprobar una fecha conserva el primer compromiso.
2. Dado un caso inválido o de borde: Enviar fecha_original alterada por PATCH se rechaza.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para fecha original inmutable.
- [ ] Implementar persistencia y autorización sobre actividad.fecha_original.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar FEC-01-T1, FEC-01-T2 y FEC-01-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **FEC-01-T1:** Editar título o aprobar una fecha conserva el primer compromiso. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **FEC-01-T2:** Enviar fecha_original alterada por PATCH se rechaza. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **FEC-01-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### FEC-02 · Solicitar reprogramación completa

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito solicitar reprogramación completa para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Exigir propuesta, motivo, justificación, observación, impacto y acción correctiva

**Datos:** cambio_fecha.anterior, propuesta, motivo, justificacion, observacion, impacto, accion.

**Dependencias:** FEC-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Solicitud válida queda Pendiente y registra fecha vigente anterior.
2. Dado un caso inválido o de borde: Propuesta igual a vigente, anterior al inicio o justificación vacía no se admite.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para solicitar reprogramación completa.
- [ ] Implementar persistencia y autorización sobre cambio_fecha.anterior.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar FEC-02-T1, FEC-02-T2 y FEC-02-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **FEC-02-T1:** Solicitud válida queda Pendiente y registra fecha vigente anterior. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **FEC-02-T2:** Propuesta igual a vigente, anterior al inicio o justificación vacía no se admite. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **FEC-02-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### FEC-03 · Una solicitud pendiente

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como sistema, necesito una solicitud pendiente para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Máximo una solicitud de fecha pendiente por actividad

**Datos:** cambio_fecha.estado, actividad_id, expected_version.

**Dependencias:** FEC-02, ACT-07.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Una solicitud resuelta permite una nueva solicitud.
2. Dado un caso inválido o de borde: Dos peticiones simultáneas no generan dos solicitudes pendientes.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para una solicitud pendiente.
- [ ] Implementar persistencia y autorización sobre cambio_fecha.estado.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar FEC-03-T1, FEC-03-T2 y FEC-03-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **FEC-03-T1:** Una solicitud resuelta permite una nueva solicitud. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **FEC-03-T2:** Dos peticiones simultáneas no generan dos solicitudes pendientes. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **FEC-03-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### FEC-04 · Aprobar fecha de forma atómica

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito aprobar fecha de forma atómica para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Aprobar cambia fecha, versión, contador y outbox juntos

**Datos:** cambio_fecha.decision, aprobador_id, actividad.version_fecha, contador.

**Dependencias:** FEC-03, NOT-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Tras aprobar se ve nueva fecha y exactamente una reprogramación adicional.
2. Dado un caso inválido o de borde: Si la versión base no coincide no se aplica parcialmente la decisión.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para aprobar fecha de forma atómica.
- [ ] Implementar persistencia y autorización sobre cambio_fecha.decision.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar FEC-04-T1, FEC-04-T2 y FEC-04-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **FEC-04-T1:** Tras aprobar se ve nueva fecha y exactamente una reprogramación adicional. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **FEC-04-T2:** Si la versión base no coincide no se aplica parcialmente la decisión. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **FEC-04-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### FEC-05 · Rechazar y conservar vigencia

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito rechazar y conservar vigencia para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Rechazo exige observación y no modifica fechas ni contador

**Datos:** cambio_fecha.estado, comentario_decision, decidido_utc.

**Dependencias:** FEC-02, GOB-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Tras rechazo aparece motivo y sigue vigente el compromiso anterior.
2. Dado un caso inválido o de borde: No se permite que el solicitante decida su propia solicitud.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para rechazar y conservar vigencia.
- [ ] Implementar persistencia y autorización sobre cambio_fecha.estado.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar FEC-05-T1, FEC-05-T2 y FEC-05-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **FEC-05-T1:** Tras rechazo aparece motivo y sigue vigente el compromiso anterior. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **FEC-05-T2:** No se permite que el solicitante decida su propia solicitud. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **FEC-05-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### FEC-06 · Historial completo de cambios

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito historial completo de cambios para mantener compromisos verificables de las cuatro áreas.

**Reglas:** No se eliminan eventos de reprogramación

**Datos:** cambio_fecha.*, actividad.total_reprogramaciones.

**Dependencias:** FEC-04, FEC-05.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Detalle muestra original, vigente, todas las solicitudes y sus soportes.
2. Dado un caso inválido o de borde: Una solicitud rechazada no incrementa el contador de aprobadas.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para historial completo de cambios.
- [ ] Implementar persistencia y autorización sobre cambio_fecha.*.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar FEC-06-T1, FEC-06-T2 y FEC-06-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **FEC-06-T1:** Detalle muestra original, vigente, todas las solicitudes y sus soportes. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **FEC-06-T2:** Una solicitud rechazada no incrementa el contador de aprobadas. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **FEC-06-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

## EVI — Evidencias, validación y cierre

### EVI-01 · Evidencia por archivo o enlace

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como responsable, necesito evidencia por archivo o enlace para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Archivos privados y enlaces con formato http/https; revisión humana de pertinencia

**Datos:** evidencia.id, tipo, storage_key, url, mime, tamano, autor_id.

**Dependencias:** ACT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un archivo permitido o enlace válido queda asociado al control y autor.
2. Dado un caso inválido o de borde: Se rechazan ejecutables, tamaño excedido y esquemas javascript o file.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para evidencia por archivo o enlace.
- [ ] Implementar persistencia y autorización sobre evidencia.id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar EVI-01-T1, EVI-01-T2 y EVI-01-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **EVI-01-T1:** Un archivo permitido o enlace válido queda asociado al control y autor. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **EVI-01-T2:** Se rechazan ejecutables, tamaño excedido y esquemas javascript o file. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **EVI-01-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### EVI-02 · Revisar punto de control

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como revisor autorizado, necesito revisar punto de control para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Aprobar exige evidencia y criterio de aceptación cumplido

**Datos:** control.estado, criterio, evidencia_id, revisor_id, decision.

**Dependencias:** PRO-03, EVI-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Revisor aprueba y el peso contribuye al avance verificado.
2. Dado un caso inválido o de borde: Rechazar exige comentario y no aporta peso al avance.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para revisar punto de control.
- [ ] Implementar persistencia y autorización sobre control.estado.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar EVI-02-T1, EVI-02-T2 y EVI-02-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **EVI-02-T1:** Revisor aprueba y el peso contribuye al avance verificado. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **EVI-02-T2:** Rechazar exige comentario y no aporta peso al avance. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **EVI-02-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### EVI-03 · Versiones de evidencia

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como responsable, necesito versiones de evidencia para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Reemplazar conserva la versión anterior y motivo

**Datos:** evidencia.version, sustituye_id, motivo, storage_key.

**Dependencias:** EVI-01, GOB-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Subir corrección crea una versión enlazada y conserva la previa.
2. Dado un caso inválido o de borde: Un usuario de otra área no descarga la evidencia conociendo la URL.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para versiones de evidencia.
- [ ] Implementar persistencia y autorización sobre evidencia.version.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar EVI-03-T1, EVI-03-T2 y EVI-03-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **EVI-03-T1:** Subir corrección crea una versión enlazada y conserva la previa. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **EVI-03-T2:** Un usuario de otra área no descarga la evidencia conociendo la URL. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **EVI-03-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### EVI-04 · Solicitar cierre con puerta de control

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito solicitar cierre con puerta de control para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Controles obligatorios aprobados, evidencia final y resultado son obligatorios

**Datos:** solicitud_cierre.resultado, evidencia_final_id, estado.

**Dependencias:** EVI-02, PRO-06.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Cumplir requisitos permite pasar a En revisión de cierre.
2. Dado un caso inválido o de borde: Un control obligatorio pendiente impide solicitud aunque avance reportado sea 100.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para solicitar cierre con puerta de control.
- [ ] Implementar persistencia y autorización sobre solicitud_cierre.resultado.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar EVI-04-T1, EVI-04-T2 y EVI-04-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **EVI-04-T1:** Cumplir requisitos permite pasar a En revisión de cierre. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **EVI-04-T2:** Un control obligatorio pendiente impide solicitud aunque avance reportado sea 100. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **EVI-04-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### EVI-05 · Aprobar o devolver cierre

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito aprobar o devolver cierre para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Solo aprobación registra completada, 100 y fecha real

**Datos:** cierre.decision, aprobador_id, fecha_real, comentario.

**Dependencias:** EVI-04, NOT-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Aprobar cierra una vez y detiene trabajos pendientes de vencimiento.
2. Dado un caso inválido o de borde: Devolver exige comentario y retorna En proceso conservando evidencias.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para aprobar o devolver cierre.
- [ ] Implementar persistencia y autorización sobre cierre.decision.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar EVI-05-T1, EVI-05-T2 y EVI-05-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **EVI-05-T1:** Aprobar cierra una vez y detiene trabajos pendientes de vencimiento. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **EVI-05-T2:** Devolver exige comentario y retorna En proceso conservando evidencias. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **EVI-05-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### EVI-06 · Cancelar con aprobación

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito cancelar con aprobación para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Cancelar exige solicitud motivada y revisión de obligaciones

**Datos:** cancelacion.motivo, impacto, decision, aprobador_id.

**Dependencias:** EIS-06.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Aprobar cancela y conserva registro y trabajos anulados.
2. Dado un caso inválido o de borde: Estar en Q4 no exime la revisión ni elimina automáticamente la tarea.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para cancelar con aprobación.
- [ ] Implementar persistencia y autorización sobre cancelacion.motivo.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar EVI-06-T1, EVI-06-T2 y EVI-06-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **EVI-06-T1:** Aprobar cancela y conserva registro y trabajos anulados. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **EVI-06-T2:** Estar en Q4 no exime la revisión ni elimina automáticamente la tarea. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **EVI-06-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### EVI-07 · Reabrir actividad con historial

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito reabrir actividad con historial para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Reabrir conserva cierre previo y exige motivo y nueva planificación

**Datos:** reapertura.motivo, ciclo, actividad.estado.

**Dependencias:** EVI-05, FEC-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Reabrir deja En proceso, avance menor a 100 y nuevo ciclo de seguimiento.
2. Dado un caso inválido o de borde: Un jefe no reabre ni sobrescribe la fecha real del cierre histórico.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para reabrir actividad con historial.
- [ ] Implementar persistencia y autorización sobre reapertura.motivo.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar EVI-07-T1, EVI-07-T2 y EVI-07-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **EVI-07-T1:** Reabrir deja En proceso, avance menor a 100 y nuevo ciclo de seguimiento. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **EVI-07-T2:** Un jefe no reabre ni sobrescribe la fecha real del cierre histórico. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **EVI-07-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

## COR — Correo personal y de oficina

### COR-01 · Conectar remitente personal y oficina

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito conectar remitente personal y oficina para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Cada cuenta autorizada es una conexión independiente

**Datos:** conexion.id, proveedor, direccion, tipo, estado.

**Dependencias:** GOB-05.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Se ven dos conexiones con proveedor, dirección y estado.
2. Dado un caso inválido o de borde: Configurar una dirección de texto no equivale a autorizar su envío.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para conectar remitente personal y oficina.
- [ ] Implementar persistencia y autorización sobre conexion.id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar COR-01-T1, COR-01-T2 y COR-01-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **COR-01-T1:** Se ven dos conexiones con proveedor, dirección y estado. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **COR-01-T2:** Configurar una dirección de texto no equivale a autorizar su envío. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **COR-01-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### COR-02 · Envío Microsoft Graph autorizado

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito envío Microsoft Graph autorizado para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Usar OAuth y permiso Mail.Send apropiado al tipo de cuenta

**Datos:** conexion.token_ref, notificacion.provider_id, estado.

**Dependencias:** COR-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un envío de prueba autorizado figura aceptado por proveedor.
2. Dado un caso inválido o de borde: Una respuesta 202 no se etiqueta Entregado ni se expone token en frontend.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para envío microsoft graph autorizado.
- [ ] Implementar persistencia y autorización sobre conexion.token_ref.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar COR-02-T1, COR-02-T2 y COR-02-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **COR-02-T1:** Un envío de prueba autorizado figura aceptado por proveedor. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **COR-02-T2:** Una respuesta 202 no se etiqueta Entregado ni se expone token en frontend. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **COR-02-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### COR-03 · Correo personal de otro proveedor

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito correo personal de otro proveedor para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Integración autorizada del proveedor sin asumir que es Microsoft

**Datos:** conexion.proveedor, adapter, scopes.

**Dependencias:** COR-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Una cuenta personal compatible envía usando su identidad autorizada.
2. Dado un caso inválido o de borde: Si el proveedor no está soportado se informa sin simular conexión real.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para correo personal de otro proveedor.
- [ ] Implementar persistencia y autorización sobre conexion.proveedor.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar COR-03-T1, COR-03-T2 y COR-03-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **COR-03-T1:** Una cuenta personal compatible envía usando su identidad autorizada. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **COR-03-T2:** Si el proveedor no está soportado se informa sin simular conexión real. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **COR-03-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### COR-04 · Elegir remitente y destinatarios

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito elegir remitente y destinatarios para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Regla define cuenta autorizada, To y CC antes de enviar

**Datos:** regla.conexion_id, destinatarios, cc.

**Dependencias:** COR-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Vista previa muestra remitente elegido y destinatarios concretos.
2. Dado un caso inválido o de borde: Una conexión caída no deriva automáticamente al correo personal.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para elegir remitente y destinatarios.
- [ ] Implementar persistencia y autorización sobre regla.conexion_id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar COR-04-T1, COR-04-T2 y COR-04-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **COR-04-T1:** Vista previa muestra remitente elegido y destinatarios concretos. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **COR-04-T2:** Una conexión caída no deriva automáticamente al correo personal. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **COR-04-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### COR-05 · Revocar y reconectar cuenta

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito revocar y reconectar cuenta para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Revocar detiene envíos y conserva bitácora sin tokens

**Datos:** conexion.estado, revocado_utc, trabajo.estado.

**Dependencias:** COR-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Al desconectar los trabajos quedan en espera de conexión o cancelados según regla.
2. Dado un caso inválido o de borde: Un worker no usa tokens revocados ni cambia cuenta por su cuenta.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para revocar y reconectar cuenta.
- [ ] Implementar persistencia y autorización sobre conexion.estado.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar COR-05-T1, COR-05-T2 y COR-05-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **COR-05-T1:** Al desconectar los trabajos quedan en espera de conexión o cancelados según regla. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **COR-05-T2:** Un worker no usa tokens revocados ni cambia cuenta por su cuenta. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **COR-05-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### COR-06 · Plantilla de correo contextual

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito plantilla de correo contextual para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Incluye código, área, fecha vigente, avance, acción y enlace autenticado

**Datos:** plantilla.version, asunto, cuerpo, variables.

**Dependencias:** COR-04, ACT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Vista previa sustituye variables y muestra asunto legible.
2. Dado un caso inválido o de borde: Valores HTML del título se escapan y no se envían evidencias privadas adjuntas por defecto.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para plantilla de correo contextual.
- [ ] Implementar persistencia y autorización sobre plantilla.version.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar COR-06-T1, COR-06-T2 y COR-06-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **COR-06-T1:** Vista previa sustituye variables y muestra asunto legible. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **COR-06-T2:** Valores HTML del título se escapan y no se envían evidencias privadas adjuntas por defecto. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **COR-06-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

## WHA — WhatsApp y preferencias

### WHA-01 · Conectar proveedor oficial WhatsApp

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito conectar proveedor oficial WhatsApp para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Enviar desde backend con credenciales fuera del repositorio

**Datos:** conexion_wha.proveedor, phone_number_id, secret_ref.

**Dependencias:** GOB-05.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: La conexión configurada permite prueba al número autorizado.
2. Dado un caso inválido o de borde: Sin credenciales solo existe simulación claramente identificada.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para conectar proveedor oficial whatsapp.
- [ ] Implementar persistencia y autorización sobre conexion_wha.proveedor.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar WHA-01-T1, WHA-01-T2 y WHA-01-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **WHA-01-T1:** La conexión configurada permite prueba al número autorizado. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **WHA-01-T2:** Sin credenciales solo existe simulación claramente identificada. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **WHA-01-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### WHA-02 · Consentimiento por destinatario

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito consentimiento por destinatario para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Guardar fuente, fecha, alcance y revocación de consentimiento

**Datos:** consentimiento.contacto_id, canal, fuente, fecha, revocado.

**Dependencias:** WHA-01, GOB-04.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un contacto con consentimiento vigente puede ser destinatario.
2. Dado un caso inválido o de borde: Un contacto sin consentimiento o que revocó no recibe WhatsApp.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para consentimiento por destinatario.
- [ ] Implementar persistencia y autorización sobre consentimiento.contacto_id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar WHA-02-T1, WHA-02-T2 y WHA-02-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **WHA-02-T1:** Un contacto con consentimiento vigente puede ser destinatario. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **WHA-02-T2:** Un contacto sin consentimiento o que revocó no recibe WhatsApp. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **WHA-02-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### WHA-03 · Plantillas y número internacional

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito plantillas y número internacional para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Validar número y usar plantilla aprobada cuando corresponda

**Datos:** contacto.telefono_e164, plantilla.provider_id, idioma, estado.

**Dependencias:** WHA-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Una plantilla disponible con variables completas se programa.
2. Dado un caso inválido o de borde: Número inválido o plantilla no habilitada bloquea el envío con causa.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para plantillas y número internacional.
- [ ] Implementar persistencia y autorización sobre contacto.telefono_e164.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar WHA-03-T1, WHA-03-T2 y WHA-03-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **WHA-03-T1:** Una plantilla disponible con variables completas se programa. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **WHA-03-T2:** Número inválido o plantilla no habilitada bloquea el envío con causa. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **WHA-03-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### WHA-04 · Estado por webhook

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como sistema, necesito estado por webhook para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Validar autenticidad oficial y deduplicar eventos

**Datos:** webhook.provider_event_id, provider_message_id, estado, received_utc.

**Dependencias:** WHA-03, NOT-04.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un webhook de entrega actualiza solo el envío correspondiente.
2. Dado un caso inválido o de borde: Un evento repetido o anterior no degrada Entregado a Aceptado.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para estado por webhook.
- [ ] Implementar persistencia y autorización sobre webhook.provider_event_id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar WHA-04-T1, WHA-04-T2 y WHA-04-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **WHA-04-T1:** Un webhook de entrega actualiza solo el envío correspondiente. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **WHA-04-T2:** Un evento repetido o anterior no degrada Entregado a Aceptado. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **WHA-04-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### WHA-05 · Preferencias multicanal

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito preferencias multicanal para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Permitir correo, WhatsApp o ambos por contacto y evento

**Datos:** preferencia.contacto_id, eventos, canales.

**Dependencias:** COR-04, WHA-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Elegir ambos genera dos registros de canal vinculados al mismo evento.
2. Dado un caso inválido o de borde: Fallo en un canal no marca el otro como fallido ni habilita otro sin permiso.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para preferencias multicanal.
- [ ] Implementar persistencia y autorización sobre preferencia.contacto_id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar WHA-05-T1, WHA-05-T2 y WHA-05-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **WHA-05-T1:** Elegir ambos genera dos registros de canal vinculados al mismo evento. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **WHA-05-T2:** Fallo en un canal no marca el otro como fallido ni habilita otro sin permiso. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **WHA-05-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

## NOT — Motor de notificaciones

### NOT-01 · Reglas de próximos vencimientos

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito reglas de próximos vencimientos para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Ventanas iniciales 7,3,1,0 días y atraso diario hábil configurables

**Datos:** regla.offsets, frecuencia, actividad.fecha_vigente.

**Dependencias:** ACT-02, COR-04.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Una actividad que vence en 3 días tiene recordatorio de la ventana 3.
2. Dado un caso inválido o de borde: No se generan avisos retrospectivos de ventanas previas al alta.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para reglas de próximos vencimientos.
- [ ] Implementar persistencia y autorización sobre regla.offsets.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar NOT-01-T1, NOT-01-T2 y NOT-01-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **NOT-01-T1:** Una actividad que vence en 3 días tiene recordatorio de la ventana 3. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **NOT-01-T2:** No se generan avisos retrospectivos de ventanas previas al alta. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **NOT-01-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### NOT-02 · Outbox y anulación por versión

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como sistema, necesito outbox y anulación por versión para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Fecha aprobada y eventos se guardan en la misma transacción

**Datos:** outbox.evento, fecha_version, estado, idempotency_key.

**Dependencias:** NOT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Reprogramar anula trabajos pendientes de la versión anterior y crea nuevos.
2. Dado un caso inválido o de borde: Un fallo de persistencia revierte juntos fecha y outbox.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para outbox y anulación por versión.
- [ ] Implementar persistencia y autorización sobre outbox.evento.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar NOT-02-T1, NOT-02-T2 y NOT-02-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **NOT-02-T1:** Reprogramar anula trabajos pendientes de la versión anterior y crea nuevos. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **NOT-02-T2:** Un fallo de persistencia revierte juntos fecha y outbox. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **NOT-02-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### NOT-03 · Worker con comprobación final

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como sistema, necesito worker con comprobación final para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Antes de enviar releer estado, fecha, versión y preferencias

**Datos:** trabajo.lock, actividad.estado, version_fecha.

**Dependencias:** NOT-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Una actividad completada después de programar no se envía.
2. Dado un caso inválido o de borde: En revisión de cierre sigue abierta y no suspende recordatorios.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para worker con comprobación final.
- [ ] Implementar persistencia y autorización sobre trabajo.lock.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar NOT-03-T1, NOT-03-T2 y NOT-03-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **NOT-03-T1:** Una actividad completada después de programar no se envía. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **NOT-03-T2:** En revisión de cierre sigue abierta y no suspende recordatorios. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **NOT-03-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### NOT-04 · Evitar duplicados y reintentar

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como sistema, necesito evitar duplicados y reintentar para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Clave única por actividad, fecha-versión, evento, receptor, canal y ventana

**Datos:** notificacion.key, intentos, next_attempt, provider_id.

**Dependencias:** NOT-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Dos workers concurrentes producen un solo intento activo por clave.
2. Dado un caso inválido o de borde: Timeout incierto no causa reenvío ciego sin reconciliar proveedor.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para evitar duplicados y reintentar.
- [ ] Implementar persistencia y autorización sobre notificacion.key.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar NOT-04-T1, NOT-04-T2 y NOT-04-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **NOT-04-T1:** Dos workers concurrentes producen un solo intento activo por clave. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **NOT-04-T2:** Timeout incierto no causa reenvío ciego sin reconciliar proveedor. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **NOT-04-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### NOT-05 · Zona y horario de envío

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito zona y horario de envío para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Zona IANA explícita y ventana permitida con calendario editable

**Datos:** config.zona, horario, calendario, trabajo.scheduled_utc.

**Dependencias:** NOT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un aviso de domingo se traslada a la siguiente ventana y revalida vigencia.
2. Dado un caso inválido o de borde: Cambio de horario estacional no duplica ventanas ni usa zona del servidor por accidente.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para zona y horario de envío.
- [ ] Implementar persistencia y autorización sobre config.zona.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar NOT-05-T1, NOT-05-T2 y NOT-05-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **NOT-05-T1:** Un aviso de domingo se traslada a la siguiente ventana y revalida vigencia. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **NOT-05-T2:** Cambio de horario estacional no duplica ventanas ni usa zona del servidor por accidente. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **NOT-05-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### NOT-06 · Resumen ejecutivo y MIT

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito resumen ejecutivo y MIT para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Resumen semanal consolidado y recordatorio MIT opcional

**Datos:** resumen.periodo, usuario_id, config.eventos.

**Dependencias:** MIT-07, REP-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: El resumen solo contiene actividades autorizadas y fecha de corte.
2. Dado un caso inválido o de borde: Un usuario sin MIT no recibe un mensaje que afirme que cumplió el día.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para resumen ejecutivo y mit.
- [ ] Implementar persistencia y autorización sobre resumen.periodo.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar NOT-06-T1, NOT-06-T2 y NOT-06-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **NOT-06-T1:** El resumen solo contiene actividades autorizadas y fecha de corte. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **NOT-06-T2:** Un usuario sin MIT no recibe un mensaje que afirme que cumplió el día. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **NOT-06-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### NOT-07 · Registro y prueba de notificaciones

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito registro y prueba de notificaciones para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Prueba nunca llama proveedores y registra Simulada

**Datos:** notificacion.modo, canal, remitente, receptor, estado, error.

**Dependencias:** COR-06, WHA-05.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un envío manual muestra vista previa y después resultado real o simulado.
2. Dado un caso inválido o de borde: Simulada no se etiqueta Enviada ni Entregada ni cuenta como entrega real.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para registro y prueba de notificaciones.
- [ ] Implementar persistencia y autorización sobre notificacion.modo.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar NOT-07-T1, NOT-07-T2 y NOT-07-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **NOT-07-T1:** Un envío manual muestra vista previa y después resultado real o simulado. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **NOT-07-T2:** Simulada no se etiqueta Enviada ni Entregada ni cuenta como entrega real. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **NOT-07-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

## REP — Indicadores y reportes

### REP-01 · Dashboard consolidado y por área

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito dashboard consolidado y por área para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Filtros comunes y corte visible en todos los indicadores

**Datos:** filtro.area, proyecto, responsable, periodo, fecha_corte.

**Dependencias:** ACT-04, GOB-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Cambiar área recalcula tarjetas y listas sobre el mismo conjunto.
2. Dado un caso inválido o de borde: Un jefe no obtiene agregados que revelen áreas no autorizadas.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para dashboard consolidado y por área.
- [ ] Implementar persistencia y autorización sobre filtro.area.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar REP-01-T1, REP-01-T2 y REP-01-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **REP-01-T1:** Cambiar área recalcula tarjetas y listas sobre el mismo conjunto. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **REP-01-T2:** Un jefe no obtiene agregados que revelen áreas no autorizadas. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **REP-01-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### REP-02 · Vencidas y próximas sin ambigüedad

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito vencidas y próximas sin ambigüedad para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Vencida es abierta con fecha menor que hoy; próximas hoy a más 7

**Datos:** actividad.estado, fecha_vigente, hoy_local.

**Dependencias:** REP-01, ACT-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Tarea de hoy figura Vence hoy y próxima; una de ayer figura vencida.
2. Dado un caso inválido o de borde: Completadas y canceladas no aparecen como próximas ni vencidas.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para vencidas y próximas sin ambigüedad.
- [ ] Implementar persistencia y autorización sobre actividad.estado.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar REP-02-T1, REP-02-T2 y REP-02-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **REP-02-T1:** Tarea de hoy figura Vence hoy y próxima; una de ayer figura vencida. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **REP-02-T2:** Completadas y canceladas no aparecen como próximas ni vencidas. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **REP-02-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### REP-03 · Cumplimiento original y vigente

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito cumplimiento original y vigente para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Dos tasas separadas con mismo criterio de cohorte y denominador visible

**Datos:** periodo, fecha_original, fecha_vigente, fecha_real, cancelada.

**Dependencias:** FEC-06, EVI-05.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Cierre posterior a original pero anterior a vigente afecta distinto las tasas.
2. Dado un caso inválido o de borde: No se excluyen cierres tardíos ni se cambia la cohorte sin informar.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para cumplimiento original y vigente.
- [ ] Implementar persistencia y autorización sobre periodo.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar REP-03-T1, REP-03-T2 y REP-03-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **REP-03-T1:** Cierre posterior a original pero anterior a vigente afecta distinto las tasas. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **REP-03-T2:** No se excluyen cierres tardíos ni se cambia la cohorte sin informar. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **REP-03-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### REP-04 · Avance y carga por área

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito avance y carga por área para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Informar método y no promediar porcentajes sin ponderación

**Datos:** control.peso, estado, actividad.plan_validado.

**Dependencias:** PRO-06, KAN-05.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Resumen muestra avance verificado, controles, WIP y bloqueos.
2. Dado un caso inválido o de borde: Actividades sin plan validado se identifican y no se asumen en 0 o 100 sin aviso.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para avance y carga por área.
- [ ] Implementar persistencia y autorización sobre control.peso.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar REP-04-T1, REP-04-T2 y REP-04-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **REP-04-T1:** Resumen muestra avance verificado, controles, WIP y bloqueos. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **REP-04-T2:** Actividades sin plan validado se identifican y no se asumen en 0 o 100 sin aviso. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **REP-04-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### REP-05 · Exportación Excel y PDF

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito exportación Excel y PDF para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Aplicar filtros y permisos; incluir corte, reglas y denominadores

**Datos:** exportacion.formato, filtros, solicitado_por, archivo_ref.

**Dependencias:** REP-01, REP-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Exportar reproduce el conjunto filtrado y las fechas originales y vigentes.
2. Dado un caso inválido o de borde: Celdas que inician con fórmula se neutralizan y archivos no exponen contactos ajenos.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para exportación excel y pdf.
- [ ] Implementar persistencia y autorización sobre exportacion.formato.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar REP-05-T1, REP-05-T2 y REP-05-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **REP-05-T1:** Exportar reproduce el conjunto filtrado y las fechas originales y vigentes. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **REP-05-T2:** Celdas que inician con fórmula se neutralizan y archivos no exponen contactos ajenos. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **REP-05-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### REP-06 · Análisis de reprogramaciones

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito análisis de reprogramaciones para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Separar actividades reprogramadas y número de eventos aprobados

**Datos:** actividad.id, cambio_fecha.estado, motivo.

**Dependencias:** FEC-06.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Una tarea con tres cambios suma una actividad y tres eventos.
2. Dado un caso inválido o de borde: Solicitudes rechazadas no cuentan como reprogramaciones aprobadas.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para análisis de reprogramaciones.
- [ ] Implementar persistencia y autorización sobre actividad.id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar REP-06-T1, REP-06-T2 y REP-06-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **REP-06-T1:** Una tarea con tres cambios suma una actividad y tres eventos. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **REP-06-T2:** Solicitudes rechazadas no cuentan como reprogramaciones aprobadas. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **REP-06-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

## SEG — Seguridad, auditoría y continuidad

### SEG-01 · Auditoría de solo anexado

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito auditoría de solo anexado para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Cambios críticos incluyen actor, UTC, antes, después, razón y correlación

**Datos:** audit.actor_id, utc, entidad, antes, despues, motivo, correlation_id.

**Dependencias:** GOB-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Una aprobación permite reconstruir estado y fecha previos.
2. Dado un caso inválido o de borde: Usuarios operativos no editan eventos ni se registran secretos.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para auditoría de solo anexado.
- [ ] Implementar persistencia y autorización sobre audit.actor_id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar SEG-01-T1, SEG-01-T2 y SEG-01-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **SEG-01-T1:** Una aprobación permite reconstruir estado y fecha previos. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **SEG-01-T2:** Usuarios operativos no editan eventos ni se registran secretos. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **SEG-01-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### SEG-02 · Almacenamiento privado y límites

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como administrador técnico, necesito almacenamiento privado y límites para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Validar MIME real, extensión, tamaño y permisos de descarga

**Datos:** storage.key, mime, tamano, scan_status, expires.

**Dependencias:** EVI-01, GOB-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un archivo permitido se descarga con autorización vigente.
2. Dado un caso inválido o de borde: Un enlace temporal vencido o usuario ajeno no recupera el archivo.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para almacenamiento privado y límites.
- [ ] Implementar persistencia y autorización sobre storage.key.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar SEG-02-T1, SEG-02-T2 y SEG-02-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **SEG-02-T1:** Un archivo permitido se descarga con autorización vigente. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **SEG-02-T2:** Un enlace temporal vencido o usuario ajeno no recupera el archivo. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **SEG-02-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### SEG-03 · Protección de entradas y secretos

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como administrador técnico, necesito protección de entradas y secretos para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Validar servidor, escapar salidas y no guardar secretos en cliente o Git

**Datos:** env.secret_refs, request.schema, log.redaction.

**Dependencias:** GOB-05.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Un título con HTML se muestra como texto y no ejecuta código.
2. Dado un caso inválido o de borde: Un bundle o log no contiene tokens reales ni variables secretas.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para protección de entradas y secretos.
- [ ] Implementar persistencia y autorización sobre env.secret_refs.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar SEG-03-T1, SEG-03-T2 y SEG-03-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **SEG-03-T1:** Un título con HTML se muestra como texto y no ejecuta código. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **SEG-03-T2:** Un bundle o log no contiene tokens reales ni variables secretas. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **SEG-03-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### SEG-04 · Retención y respaldo restaurable

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito retención y respaldo restaurable para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Política de retención y recuperación configurable sin borrado automático de compromisos

**Datos:** backup.id, creado_utc, restaurado_utc, resultado.

**Dependencias:** SEG-02, SEG-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Restaurar copia en entorno aislado recupera actividades y referencias de evidencia.
2. Dado un caso inválido o de borde: Una copia sin archivos de evidencia no se declara recuperación completa.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para retención y respaldo restaurable.
- [ ] Implementar persistencia y autorización sobre backup.id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar SEG-04-T1, SEG-04-T2 y SEG-04-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **SEG-04-T1:** Restaurar copia en entorno aislado recupera actividades y referencias de evidencia. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **SEG-04-T2:** Una copia sin archivos de evidencia no se declara recuperación completa. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **SEG-04-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### SEG-05 · Accesibilidad y adaptación móvil

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como usuario con acceso, necesito accesibilidad y adaptación móvil para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Etiquetas, foco, contraste y operación a 360 px

**Datos:** ui.breakpoints, labels, focus.

**Dependencias:** KAN-06.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Crear y revisar actividad funciona con teclado y pantalla estrecha.
2. Dado un caso inválido o de borde: Cuadrante o estado no se comunica solo por color.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para accesibilidad y adaptación móvil.
- [ ] Implementar persistencia y autorización sobre ui.breakpoints.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar SEG-05-T1, SEG-05-T2 y SEG-05-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **SEG-05-T1:** Crear y revisar actividad funciona con teclado y pantalla estrecha. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **SEG-05-T2:** Cuadrante o estado no se comunica solo por color. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **SEG-05-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### SEG-06 · Mantener datos reales fuera del repositorio público

**Prioridad:** P0 · **Entrega:** MVP ampliado · **Estado:** Prototipo local; backend y controles productivos pendientes

**Historia:** Como usuario autorizado, necesito mantener datos reales fuera del repositorio público para conservar seguimiento fiable en seis cuadros.

**Reglas:** Solo código, documentos y ejemplos ficticios se publican

**Datos:** build.local_data, build.output, publication_allowlist.

**Dependencias:** SEG-03, DES-05.

**Criterios de aceptación:**

1. La compilación local produce HTML fuera de la carpeta pública.
2. El constructor rechaza incrustar datos locales en el index público o su subcarpeta.
3. La decisión persiste al recargar y se respeta el ámbito de consulta y exportación.

**Subtareas:**

- [ ] Definir contrato, esquema y validación de build.local_data.
- [ ] Implementar interacción y mensajes según la regla de negocio.
- [ ] Aplicar permisos y trazabilidad en persistencia productiva.
- [ ] Ejecutar casos positivos, negativos y de consistencia; anexar evidencia.

**Pruebas especificadas:**

- **SEG-06-T1:** La compilación local produce HTML fuera de la carpeta pública. Resultado esperado: Se conserva y muestra el resultado esperado.
- **SEG-06-T2:** El constructor rechaza incrustar datos locales en el index público o su subcarpeta. Resultado esperado: Se aplica la restricción sin cambios parciales.
- **SEG-06-T3:** Recargar, exportar e intentar acceso desde otra área.. Resultado esperado: Datos consistentes, ámbito respetado y sin duplicados.

**Valida:** Jefe del Centro y jefe piloto del cuadro.

**Terminado:** Criterios y pruebas aprobados, permisos de servidor verificados, documentación y evidencia de aceptación.

**Estimación:** Por refinar con el equipo.

## DES — Entrega, pruebas y adopción

### DES-01 · Entornos y migraciones reproducibles

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como administrador técnico, necesito entornos y migraciones reproducibles para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Separar demo, pruebas y producción; .env.example sin valores reales

**Datos:** env.mode, db.migrations, seed.profile.

**Dependencias:** SEG-03.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Instalación limpia aplica migraciones y carga solo datos ficticios al pedir demo.
2. Dado un caso inválido o de borde: Arrancar en demo no conecta proveedores ni usa datos productivos.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para entornos y migraciones reproducibles.
- [ ] Implementar persistencia y autorización sobre env.mode.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar DES-01-T1, DES-01-T2 y DES-01-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **DES-01-T1:** Instalación limpia aplica migraciones y carga solo datos ficticios al pedir demo. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **DES-01-T2:** Arrancar en demo no conecta proveedores ni usa datos productivos. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **DES-01-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### DES-02 · Pruebas de reglas y permisos

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como equipo de calidad, necesito pruebas de reglas y permisos para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Cubrir permisos, fechas, MIT, cierre y concurrencia con casos positivos y negativos

**Datos:** tests.id, requirement_id, result, evidence.

**Dependencias:** GOB-03, FEC-04, EVI-05, MIT-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Pipeline reporta pruebas de reglas críticas y fixtures reproducibles.
2. Dado un caso inválido o de borde: Un fallo de permiso o cierre bloquea la entrega aunque la interfaz cargue.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para pruebas de reglas y permisos.
- [ ] Implementar persistencia y autorización sobre tests.id.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar DES-02-T1, DES-02-T2 y DES-02-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **DES-02-T1:** Pipeline reporta pruebas de reglas críticas y fixtures reproducibles. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **DES-02-T2:** Un fallo de permiso o cierre bloquea la entrega aunque la interfaz cargue. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **DES-02-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### DES-03 · Rendimiento con muestra representativa

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como administrador técnico, necesito rendimiento con muestra representativa para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Objetivo p95 menor que 2 segundos en listados paginados con 10000 actividades

**Datos:** benchmark.dataset, concurrency, p95, environment.

**Dependencias:** REP-01.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Reporte documenta equipo, conjunto, concurrencia y percentiles medidos.
2. Dado un caso inválido o de borde: No se afirma cumplir rendimiento con solo datos de demostración.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para rendimiento con muestra representativa.
- [ ] Implementar persistencia y autorización sobre benchmark.dataset.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar DES-03-T1, DES-03-T2 y DES-03-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **DES-03-T1:** Reporte documenta equipo, conjunto, concurrencia y percentiles medidos. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **DES-03-T2:** No se afirma cumplir rendimiento con solo datos de demostración. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **DES-03-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### DES-04 · Guías replicables por jefe

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como jefe de área, necesito guías replicables por jefe para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Misma aplicación y catálogo; plantillas independientes por área

**Datos:** plantilla_area, guia.version, checklist_arranque.

**Dependencias:** PRO-02.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Cada jefe replica proyecto, controles, actividades y rutina con su guía.
2. Dado un caso inválido o de borde: Replicar no crea otro backend ni rompe el consolidado del supervisor.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para guías replicables por jefe.
- [ ] Implementar persistencia y autorización sobre plantilla_area.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar DES-04-T1, DES-04-T2 y DES-04-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **DES-04-T1:** Cada jefe replica proyecto, controles, actividades y rutina con su guía. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **DES-04-T2:** Replicar no crea otro backend ni rompe el consolidado del supervisor. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **DES-04-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### DES-05 · Publicar entregables en GitHub

**Prioridad:** P0 · **Entrega:** MVP · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito publicar entregables en GitHub para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Código, prompt, backlog y guías versionados sin secretos

**Datos:** git.commit, remote.url, release.checklist.

**Dependencias:** DES-01, DES-04.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: El repositorio indicado contiene los entregables y una revisión verificable.
2. Dado un caso inválido o de borde: No declarar publicación si solo existe commit local o falló push.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para publicar entregables en github.
- [ ] Implementar persistencia y autorización sobre git.commit.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar DES-05-T1, DES-05-T2 y DES-05-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **DES-05-T1:** El repositorio indicado contiene los entregables y una revisión verificable. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **DES-05-T2:** No declarar publicación si solo existe commit local o falló push. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **DES-05-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

### DES-06 · Despliegue productivo y piloto

**Prioridad:** P1 · **Entrega:** R1 · **Estado:** Pendiente de implementación productiva

**Historia:** Como supervisor, necesito despliegue productivo y piloto para mantener compromisos verificables de las cuatro áreas.

**Reglas:** Web estática es demostración; backend y worker tienen despliegue separado

**Datos:** deployment.api, worker, db, storage, observability.

**Dependencias:** DES-01, DES-02, NOT-07.

**Criterios de aceptación:**

1. Dado un usuario autorizado y datos válidos, cuando ejecuta el flujo: Piloto con un jefe por área verifica aprobaciones y envíos a contactos de prueba.
2. Dado un caso inválido o de borde: GitHub Pages por sí solo no se declara sistema multiusuario con recordatorios.
3. Al recargar y consultar desde otra vista autorizada se conserva el mismo resultado; las acciones rechazadas no producen cambios parciales.

**Subtareas:**

- [ ] Definir contrato y validaciones para despliegue productivo y piloto.
- [ ] Implementar persistencia y autorización sobre deployment.api.
- [ ] Construir interacción, estados vacíos, carga y error con mensajes en español.
- [ ] Verificar DES-06-T1, DES-06-T2 y DES-06-T3 y anexar evidencia de validación.

**Pruebas especificadas:**

- **DES-06-T1:** Piloto con un jefe por área verifica aprobaciones y envíos a contactos de prueba. Resultado esperado: Se cumple el criterio positivo y persiste el resultado.
- **DES-06-T2:** GitHub Pages por sí solo no se declara sistema multiusuario con recordatorios. Resultado esperado: Se aplica la restricción sin efectos parciales.
- **DES-06-T3:** Repetir solicitud, recargar y probar con usuario de área no autorizada cuando corresponda.. Resultado esperado: Resultado consistente, sin duplicados ni fuga de datos.

**Valida:** Supervisor + jefe piloto del área; equipo técnico ejecuta pruebas.

**Terminado:** Criterios y pruebas aprobados, permisos verificados, auditoría aplicable, revisión de código y documentación actualizada.

**Estimación:** Por refinar con el equipo; no comprometida.

## TAB — Cuadros, áreas y coordinación

### TAB-01 · Seis cuadros y cuatro áreas

**Prioridad:** P0 · **Entrega:** MVP ampliado · **Estado:** Prototipo local; backend y controles productivos pendientes

**Historia:** Como usuario autorizado, necesito seis cuadros y cuatro áreas para conservar seguimiento fiable en seis cuadros.

**Reglas:** Cada actividad tiene un cuadro propietario y área nullable cuando no corresponde

**Datos:** actividad.board, actividad.area_id.

**Dependencias:** GOB-01.

**Criterios de aceptación:**

1. Se muestran ID, IC, GT, SP, GEN y JC exactamente una vez.
2. GEN y JC no crean dos áreas adicionales.
3. La decisión persiste al recargar y se respeta el ámbito de consulta y exportación.

**Subtareas:**

- [ ] Definir contrato, esquema y validación de actividad.board.
- [ ] Implementar interacción y mensajes según la regla de negocio.
- [ ] Aplicar permisos y trazabilidad en persistencia productiva.
- [ ] Ejecutar casos positivos, negativos y de consistencia; anexar evidencia.

**Pruebas especificadas:**

- **TAB-01-T1:** Se muestran ID, IC, GT, SP, GEN y JC exactamente una vez. Resultado esperado: Se conserva y muestra el resultado esperado.
- **TAB-01-T2:** GEN y JC no crean dos áreas adicionales. Resultado esperado: Se aplica la restricción sin cambios parciales.
- **TAB-01-T3:** Recargar, exportar e intentar acceso desde otra área.. Resultado esperado: Datos consistentes, ámbito respetado y sin duplicados.

**Valida:** Jefe del Centro y jefe piloto del cuadro.

**Terminado:** Criterios y pruebas aprobados, permisos de servidor verificados, documentación y evidencia de aceptación.

**Estimación:** Por refinar con el equipo.

### TAB-02 · Jefatura de Planeación

**Prioridad:** P0 · **Entrega:** MVP ampliado · **Estado:** Prototipo local; backend y controles productivos pendientes

**Historia:** Como usuario autorizado, necesito jefatura de Planeación para conservar seguimiento fiable en seis cuadros.

**Reglas:** Planeación tiene su cuadro, jefe y plantilla

**Datos:** usuario.area_id, actividad.board.

**Dependencias:** TAB-01, GOB-03.

**Criterios de aceptación:**

1. Su jefe consulta Planeación y tareas generales.
2. No ve el cuadro privado del Jefe del Centro.
3. La decisión persiste al recargar y se respeta el ámbito de consulta y exportación.

**Subtareas:**

- [ ] Definir contrato, esquema y validación de usuario.area_id.
- [ ] Implementar interacción y mensajes según la regla de negocio.
- [ ] Aplicar permisos y trazabilidad en persistencia productiva.
- [ ] Ejecutar casos positivos, negativos y de consistencia; anexar evidencia.

**Pruebas especificadas:**

- **TAB-02-T1:** Su jefe consulta Planeación y tareas generales. Resultado esperado: Se conserva y muestra el resultado esperado.
- **TAB-02-T2:** No ve el cuadro privado del Jefe del Centro. Resultado esperado: Se aplica la restricción sin cambios parciales.
- **TAB-02-T3:** Recargar, exportar e intentar acceso desde otra área.. Resultado esperado: Datos consistentes, ámbito respetado y sin duplicados.

**Valida:** Jefe del Centro y jefe piloto del cuadro.

**Terminado:** Criterios y pruebas aprobados, permisos de servidor verificados, documentación y evidencia de aceptación.

**Estimación:** Por refinar con el equipo.

### TAB-03 · Cuadro Jefe del Centro

**Prioridad:** P0 · **Entrega:** MVP ampliado · **Estado:** Prototipo local; backend y controles productivos pendientes

**Historia:** Como usuario autorizado, necesito cuadro Jefe del Centro para conservar seguimiento fiable en seis cuadros.

**Reglas:** Los compromisos de jefatura se mantienen en JC con acceso exclusivo

**Datos:** actividad.board, acl, usuario.rol.

**Dependencias:** TAB-01, GOB-03.

**Criterios de aceptación:**

1. El supervisor registra compromisos sin asignarles un área inexistente.
2. Un jefe de área no consulta ni exporta JC mediante API.
3. La decisión persiste al recargar y se respeta el ámbito de consulta y exportación.

**Subtareas:**

- [ ] Definir contrato, esquema y validación de actividad.board.
- [ ] Implementar interacción y mensajes según la regla de negocio.
- [ ] Aplicar permisos y trazabilidad en persistencia productiva.
- [ ] Ejecutar casos positivos, negativos y de consistencia; anexar evidencia.

**Pruebas especificadas:**

- **TAB-03-T1:** El supervisor registra compromisos sin asignarles un área inexistente. Resultado esperado: Se conserva y muestra el resultado esperado.
- **TAB-03-T2:** Un jefe de área no consulta ni exporta JC mediante API. Resultado esperado: Se aplica la restricción sin cambios parciales.
- **TAB-03-T3:** Recargar, exportar e intentar acceso desde otra área.. Resultado esperado: Datos consistentes, ámbito respetado y sin duplicados.

**Valida:** Jefe del Centro y jefe piloto del cuadro.

**Terminado:** Criterios y pruebas aprobados, permisos de servidor verificados, documentación y evidencia de aceptación.

**Estimación:** Por refinar con el equipo.

### TAB-04 · Cuadro de tareas generales

**Prioridad:** P0 · **Entrega:** MVP ampliado · **Estado:** Prototipo local; backend y controles productivos pendientes

**Historia:** Como usuario autorizado, necesito cuadro de tareas generales para conservar seguimiento fiable en seis cuadros.

**Reglas:** GEN permite compromisos compartidos con responsable principal por instancia

**Datos:** actividad.responsable_id, colaboradores, board.

**Dependencias:** TAB-01.

**Criterios de aceptación:**

1. Una actividad general puede vincular participantes de las cuatro áreas.
2. Asignar TODOS no se convierte automáticamente en cuatro actividades duplicadas.
3. La decisión persiste al recargar y se respeta el ámbito de consulta y exportación.

**Subtareas:**

- [ ] Definir contrato, esquema y validación de actividad.responsable_id.
- [ ] Implementar interacción y mensajes según la regla de negocio.
- [ ] Aplicar permisos y trazabilidad en persistencia productiva.
- [ ] Ejecutar casos positivos, negativos y de consistencia; anexar evidencia.

**Pruebas especificadas:**

- **TAB-04-T1:** Una actividad general puede vincular participantes de las cuatro áreas. Resultado esperado: Se conserva y muestra el resultado esperado.
- **TAB-04-T2:** Asignar TODOS no se convierte automáticamente en cuatro actividades duplicadas. Resultado esperado: Se aplica la restricción sin cambios parciales.
- **TAB-04-T3:** Recargar, exportar e intentar acceso desde otra área.. Resultado esperado: Datos consistentes, ámbito respetado y sin duplicados.

**Valida:** Jefe del Centro y jefe piloto del cuadro.

**Terminado:** Criterios y pruebas aprobados, permisos de servidor verificados, documentación y evidencia de aceptación.

**Estimación:** Por refinar con el equipo.

### TAB-05 · Relaciones de seguimiento sin duplicados

**Prioridad:** P0 · **Entrega:** MVP ampliado · **Estado:** Prototipo local; backend y controles productivos pendientes

**Historia:** Como usuario autorizado, necesito relaciones de seguimiento sin duplicados para conservar seguimiento fiable en seis cuadros.

**Reglas:** Una tarea de ejecución puede relacionarse con seguimiento de jefatura

**Datos:** actividad.id, related_tasks, source_refs.

**Dependencias:** TAB-03, TAB-04.

**Criterios de aceptación:**

1. Los cuadros muestran vínculos entre códigos y el consolidado cuenta IDs únicos.
2. Una mención repetida del mismo compromiso no duplica carga ni notificaciones.
3. La decisión persiste al recargar y se respeta el ámbito de consulta y exportación.

**Subtareas:**

- [ ] Definir contrato, esquema y validación de actividad.id.
- [ ] Implementar interacción y mensajes según la regla de negocio.
- [ ] Aplicar permisos y trazabilidad en persistencia productiva.
- [ ] Ejecutar casos positivos, negativos y de consistencia; anexar evidencia.

**Pruebas especificadas:**

- **TAB-05-T1:** Los cuadros muestran vínculos entre códigos y el consolidado cuenta IDs únicos. Resultado esperado: Se conserva y muestra el resultado esperado.
- **TAB-05-T2:** Una mención repetida del mismo compromiso no duplica carga ni notificaciones. Resultado esperado: Se aplica la restricción sin cambios parciales.
- **TAB-05-T3:** Recargar, exportar e intentar acceso desde otra área.. Resultado esperado: Datos consistentes, ámbito respetado y sin duplicados.

**Valida:** Jefe del Centro y jefe piloto del cuadro.

**Terminado:** Criterios y pruebas aprobados, permisos de servidor verificados, documentación y evidencia de aceptación.

**Estimación:** Por refinar con el equipo.

### TAB-06 · Prioridad desconocida sin falsa clasificación

**Prioridad:** P0 · **Entrega:** MVP ampliado · **Estado:** Prototipo local; backend y controles productivos pendientes

**Historia:** Como usuario autorizado, necesito prioridad desconocida sin falsa clasificación para conservar seguimiento fiable en seis cuadros.

**Reglas:** Falta de importancia o fecha produce Por clasificar

**Datos:** importante, importance_reason, due, quadrant.

**Dependencias:** EIS-03, IMP-04.

**Criterios de aceptación:**

1. Un pendiente sin fecha e importancia no aparece automáticamente en Q4.
2. El tablero no transforma ausencia de datos en decisión de eliminar.
3. La decisión persiste al recargar y se respeta el ámbito de consulta y exportación.

**Subtareas:**

- [ ] Definir contrato, esquema y validación de importante.
- [ ] Implementar interacción y mensajes según la regla de negocio.
- [ ] Aplicar permisos y trazabilidad en persistencia productiva.
- [ ] Ejecutar casos positivos, negativos y de consistencia; anexar evidencia.

**Pruebas especificadas:**

- **TAB-06-T1:** Un pendiente sin fecha e importancia no aparece automáticamente en Q4. Resultado esperado: Se conserva y muestra el resultado esperado.
- **TAB-06-T2:** El tablero no transforma ausencia de datos en decisión de eliminar. Resultado esperado: Se aplica la restricción sin cambios parciales.
- **TAB-06-T3:** Recargar, exportar e intentar acceso desde otra área.. Resultado esperado: Datos consistentes, ámbito respetado y sin duplicados.

**Valida:** Jefe del Centro y jefe piloto del cuadro.

**Terminado:** Criterios y pruebas aprobados, permisos de servidor verificados, documentación y evidencia de aceptación.

**Estimación:** Por refinar con el equipo.

## IMP — Importación, depuración y procedencia

### IMP-01 · Importar campos con procedencia

**Prioridad:** P0 · **Entrega:** MVP ampliado · **Estado:** Prototipo local; backend y controles productivos pendientes

**Historia:** Como usuario autorizado, necesito importar campos con procedencia para conservar seguimiento fiable en seis cuadros.

**Reglas:** Conservar datos aportados y señalar ausencias sin completarlas por inferencia

**Datos:** source_ref, source_description, source_evidence, observations.

**Dependencias:** TAB-01.

**Criterios de aceptación:**

1. Se conservan descripción, responsable, observación y referencia de fila.
2. Ausencia de evidencia o responsable no genera un valor inventado ni porcentaje de avance.
3. La decisión persiste al recargar y se respeta el ámbito de consulta y exportación.

**Subtareas:**

- [ ] Definir contrato, esquema y validación de source_ref.
- [ ] Implementar interacción y mensajes según la regla de negocio.
- [ ] Aplicar permisos y trazabilidad en persistencia productiva.
- [ ] Ejecutar casos positivos, negativos y de consistencia; anexar evidencia.

**Pruebas especificadas:**

- **IMP-01-T1:** Se conservan descripción, responsable, observación y referencia de fila. Resultado esperado: Se conserva y muestra el resultado esperado.
- **IMP-01-T2:** Ausencia de evidencia o responsable no genera un valor inventado ni porcentaje de avance. Resultado esperado: Se aplica la restricción sin cambios parciales.
- **IMP-01-T3:** Recargar, exportar e intentar acceso desde otra área.. Resultado esperado: Datos consistentes, ámbito respetado y sin duplicados.

**Valida:** Jefe del Centro y jefe piloto del cuadro.

**Terminado:** Criterios y pruebas aprobados, permisos de servidor verificados, documentación y evidencia de aceptación.

**Estimación:** Por refinar con el equipo.

### IMP-02 · Excluir chulos y amarillo de la fuente

**Prioridad:** P0 · **Entrega:** MVP ampliado · **Estado:** Prototipo local; backend y controles productivos pendientes

**Historia:** Como usuario autorizado, necesito excluir chulos y amarillo de la fuente para conservar seguimiento fiable en seis cuadros.

**Reglas:** Una marca identificable de cumplida excluye el registro del cuadro activo

**Datos:** excluded, exclusion.reason, source_ref.

**Dependencias:** IMP-01.

**Criterios de aceptación:**

1. Al recibir el original con marca se excluye y registra motivo y referencia.
2. Una gestión parcial no se trata como cumplimiento total.
3. La decisión persiste al recargar y se respeta el ámbito de consulta y exportación.

**Subtareas:**

- [ ] Definir contrato, esquema y validación de excluded.
- [ ] Implementar interacción y mensajes según la regla de negocio.
- [ ] Aplicar permisos y trazabilidad en persistencia productiva.
- [ ] Ejecutar casos positivos, negativos y de consistencia; anexar evidencia.

**Pruebas especificadas:**

- **IMP-02-T1:** Al recibir el original con marca se excluye y registra motivo y referencia. Resultado esperado: Se conserva y muestra el resultado esperado.
- **IMP-02-T2:** Una gestión parcial no se trata como cumplimiento total. Resultado esperado: Se aplica la restricción sin cambios parciales.
- **IMP-02-T3:** Recargar, exportar e intentar acceso desde otra área.. Resultado esperado: Datos consistentes, ámbito respetado y sin duplicados.

**Valida:** Jefe del Centro y jefe piloto del cuadro.

**Terminado:** Criterios y pruebas aprobados, permisos de servidor verificados, documentación y evidencia de aceptación.

**Estimación:** Por refinar con el equipo.

### IMP-03 · Tratar pérdida de formato sin asumir estado

**Prioridad:** P0 · **Entrega:** MVP ampliado · **Estado:** Prototipo local; backend y controles productivos pendientes

**Historia:** Como usuario autorizado, necesito tratar pérdida de formato sin asumir estado para conservar seguimiento fiable en seis cuadros.

**Reglas:** Un TXT sin marcas se importa Por confirmar y requiere decisión del usuario

**Datos:** source_verified, status, source_review.

**Dependencias:** IMP-01, IMP-02.

**Criterios de aceptación:**

1. El registro aparece para revisión y no genera recordatorios ni atraso operativo.
2. No se afirma haber detectado amarillo cuando el archivo no contiene color.
3. La decisión persiste al recargar y se respeta el ámbito de consulta y exportación.

**Subtareas:**

- [ ] Definir contrato, esquema y validación de source_verified.
- [ ] Implementar interacción y mensajes según la regla de negocio.
- [ ] Aplicar permisos y trazabilidad en persistencia productiva.
- [ ] Ejecutar casos positivos, negativos y de consistencia; anexar evidencia.

**Pruebas especificadas:**

- **IMP-03-T1:** El registro aparece para revisión y no genera recordatorios ni atraso operativo. Resultado esperado: Se conserva y muestra el resultado esperado.
- **IMP-03-T2:** No se afirma haber detectado amarillo cuando el archivo no contiene color. Resultado esperado: Se aplica la restricción sin cambios parciales.
- **IMP-03-T3:** Recargar, exportar e intentar acceso desde otra área.. Resultado esperado: Datos consistentes, ámbito respetado y sin duplicados.

**Valida:** Jefe del Centro y jefe piloto del cuadro.

**Terminado:** Criterios y pruebas aprobados, permisos de servidor verificados, documentación y evidencia de aceptación.

**Estimación:** Por refinar con el equipo.

### IMP-04 · Fechas incompletas e imposibles

**Prioridad:** P0 · **Entrega:** MVP ampliado · **Estado:** Prototipo local; backend y controles productivos pendientes

**Historia:** Como usuario autorizado, necesito fechas incompletas e imposibles para conservar seguimiento fiable en seis cuadros.

**Reglas:** Conservar fecha literal y dejar vencimiento sin confirmar cuando no es válido

**Datos:** source_dates_raw, original, due, date_needs_review.

**Dependencias:** IMP-01, ACT-02.

**Criterios de aceptación:**

1. Una fecha imposible o ambigua queda señalada y sin notificación de vencimiento.
2. No se cambia año ni se asigna una fecha al final de mes por suposición.
3. La decisión persiste al recargar y se respeta el ámbito de consulta y exportación.

**Subtareas:**

- [ ] Definir contrato, esquema y validación de source_dates_raw.
- [ ] Implementar interacción y mensajes según la regla de negocio.
- [ ] Aplicar permisos y trazabilidad en persistencia productiva.
- [ ] Ejecutar casos positivos, negativos y de consistencia; anexar evidencia.

**Pruebas especificadas:**

- **IMP-04-T1:** Una fecha imposible o ambigua queda señalada y sin notificación de vencimiento. Resultado esperado: Se conserva y muestra el resultado esperado.
- **IMP-04-T2:** No se cambia año ni se asigna una fecha al final de mes por suposición. Resultado esperado: Se aplica la restricción sin cambios parciales.
- **IMP-04-T3:** Recargar, exportar e intentar acceso desde otra área.. Resultado esperado: Datos consistentes, ámbito respetado y sin duplicados.

**Valida:** Jefe del Centro y jefe piloto del cuadro.

**Terminado:** Criterios y pruebas aprobados, permisos de servidor verificados, documentación y evidencia de aceptación.

**Estimación:** Por refinar con el equipo.

### IMP-05 · Fechas históricas sin aprobación acreditada

**Prioridad:** P0 · **Entrega:** MVP ampliado · **Estado:** Prototipo local; backend y controles productivos pendientes

**Historia:** Como usuario autorizado, necesito fechas históricas sin aprobación acreditada para conservar seguimiento fiable en seis cuadros.

**Reglas:** Diferenciar fechas de fuente de reprogramaciones aprobadas en el sistema

**Datos:** source_dates, date_origin, reprogrammed.

**Dependencias:** IMP-04, FEC-01.

**Criterios de aceptación:**

1. Importar dos fechas conserva ambas y no incrementa cambios aprobados.
2. No se inventan justificación ni aprobador del cambio histórico.
3. La decisión persiste al recargar y se respeta el ámbito de consulta y exportación.

**Subtareas:**

- [ ] Definir contrato, esquema y validación de source_dates.
- [ ] Implementar interacción y mensajes según la regla de negocio.
- [ ] Aplicar permisos y trazabilidad en persistencia productiva.
- [ ] Ejecutar casos positivos, negativos y de consistencia; anexar evidencia.

**Pruebas especificadas:**

- **IMP-05-T1:** Importar dos fechas conserva ambas y no incrementa cambios aprobados. Resultado esperado: Se conserva y muestra el resultado esperado.
- **IMP-05-T2:** No se inventan justificación ni aprobador del cambio histórico. Resultado esperado: Se aplica la restricción sin cambios parciales.
- **IMP-05-T3:** Recargar, exportar e intentar acceso desde otra área.. Resultado esperado: Datos consistentes, ámbito respetado y sin duplicados.

**Valida:** Jefe del Centro y jefe piloto del cuadro.

**Terminado:** Criterios y pruebas aprobados, permisos de servidor verificados, documentación y evidencia de aceptación.

**Estimación:** Por refinar con el equipo.

### IMP-06 · Confirmar o excluir registros importados

**Prioridad:** P0 · **Entrega:** MVP ampliado · **Estado:** Prototipo local; backend y controles productivos pendientes

**Historia:** Como usuario autorizado, necesito confirmar o excluir registros importados para conservar seguimiento fiable en seis cuadros.

**Reglas:** Solo los registros sin verificar usan el flujo de depuración

**Datos:** status, source_verified, exclusions, history.

**Dependencias:** IMP-03, EVI-05.

**Criterios de aceptación:**

1. Confirmar pendiente activa seguimiento y excluir conserva registro de decisión.
2. Excluir una actividad previa no se presenta como cierre nuevo aprobado.
3. La decisión persiste al recargar y se respeta el ámbito de consulta y exportación.

**Subtareas:**

- [ ] Definir contrato, esquema y validación de status.
- [ ] Implementar interacción y mensajes según la regla de negocio.
- [ ] Aplicar permisos y trazabilidad en persistencia productiva.
- [ ] Ejecutar casos positivos, negativos y de consistencia; anexar evidencia.

**Pruebas especificadas:**

- **IMP-06-T1:** Confirmar pendiente activa seguimiento y excluir conserva registro de decisión. Resultado esperado: Se conserva y muestra el resultado esperado.
- **IMP-06-T2:** Excluir una actividad previa no se presenta como cierre nuevo aprobado. Resultado esperado: Se aplica la restricción sin cambios parciales.
- **IMP-06-T3:** Recargar, exportar e intentar acceso desde otra área.. Resultado esperado: Datos consistentes, ámbito respetado y sin duplicados.

**Valida:** Jefe del Centro y jefe piloto del cuadro.

**Terminado:** Criterios y pruebas aprobados, permisos de servidor verificados, documentación y evidencia de aceptación.

**Estimación:** Por refinar con el equipo.

### IMP-07 · Persistencia local y copia JSON

**Prioridad:** P0 · **Entrega:** MVP ampliado · **Estado:** Prototipo local; backend y controles productivos pendientes

**Historia:** Como usuario autorizado, necesito persistencia local y copia JSON para conservar seguimiento fiable en seis cuadros.

**Reglas:** Exportar e importar copia validada con confirmación de reemplazo

**Datos:** schema, tasks, mits, notifications, exclusions.

**Dependencias:** IMP-01, TAB-01.

**Criterios de aceptación:**

1. La copia conserva seis cuadros, referencias, controles y exclusiones.
2. IDs duplicados, formatos desconocidos o copias mayores al límite no reemplazan el estado.
3. La decisión persiste al recargar y se respeta el ámbito de consulta y exportación.

**Subtareas:**

- [ ] Definir contrato, esquema y validación de schema.
- [ ] Implementar interacción y mensajes según la regla de negocio.
- [ ] Aplicar permisos y trazabilidad en persistencia productiva.
- [ ] Ejecutar casos positivos, negativos y de consistencia; anexar evidencia.

**Pruebas especificadas:**

- **IMP-07-T1:** La copia conserva seis cuadros, referencias, controles y exclusiones. Resultado esperado: Se conserva y muestra el resultado esperado.
- **IMP-07-T2:** IDs duplicados, formatos desconocidos o copias mayores al límite no reemplazan el estado. Resultado esperado: Se aplica la restricción sin cambios parciales.
- **IMP-07-T3:** Recargar, exportar e intentar acceso desde otra área.. Resultado esperado: Datos consistentes, ámbito respetado y sin duplicados.

**Valida:** Jefe del Centro y jefe piloto del cuadro.

**Terminado:** Criterios y pruebas aprobados, permisos de servidor verificados, documentación y evidencia de aceptación.

**Estimación:** Por refinar con el equipo.