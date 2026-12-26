# Módulos personales por correo y dependencia

## Ingreso

Abrir `/equipo/` en la dirección del servidor. Cada persona ingresa con el **correo registrado** y, como contraseña inicial, su **celular colombiano de diez dígitos sin +57 ni espacios**. Las cuentas se habilitan al guardar un contacto completo desde la consola del supervisor. Los cupos sin nombre, correo válido o celular no generan cuentas. Los correos duplicados se señalan y deshabilitan hasta corregirlos.

El celular es una contraseña inicial predecible; cada usuario dispone de **Mi contraseña** para reemplazarla por una personal de al menos 12 caracteres. Las contraseñas se guardan con sal individual y PBKDF2, nunca en texto plano ni dentro del HTML o de GitHub. Hay límite de intentos fallidos, sesiones con vencimiento, cookies HttpOnly/SameSite y cierre de sesión.

## Ámbitos

| Usuario | Tareas visibles y actualizables |
|---|---|
| Jefe del Centro | Todos los cuadros; la consola general está en `/centro/` |
| Jefe de Ingeniería Concurrente | Ingeniería Concurrente y compromisos generales de jefaturas |
| Jefe de I+D | Investigación y Desarrollo y compromisos generales de jefaturas |
| Jefe de Gestión Tecnológica | Gestión Tecnológica y compromisos generales de jefaturas |
| Jefe de Planeación | Planeación y compromisos generales de jefaturas |
| Integrante | Solo tareas de su dependencia en las que su contacto figure como responsable o participante; Generales cuando esté asignado o dirigido a todo el personal |

Las tareas de Jefatura/JC no se devuelven a ninguna otra cuenta. Una asignación cruzada no otorga lectura de otra dependencia. Los controles se aplican en el servidor: cambiar un código o una URL no permite consultar ni actualizar otras tareas. El servidor no incrusta datos reales en la pantalla de ingreso.

## Alimentar actividades

El módulo tiene filtros, indicadores, vencimientos, antigüedad desde asignación, ejecución, conteo de cambios y curva de evolución. Permite:

1. Confirmar recibido y registrar porcentaje, estado, fecha, resultado y próxima acción.
2. Completar causa, responsable y revisión cuando se informa un bloqueo.
3. Incorporar enlaces de evidencia por punto de control; quedan pendientes de revisión del supervisor.
4. Registrar novedades o preguntas dentro de cada tarea.
5. Solicitar un cambio de plazo con motivo, justificación, observación, impacto y acción correctiva. El plazo vigente y el original se conservan hasta la decisión del supervisor.
6. Solicitar cierre con resultado y evidencia final, después de aprobarse los controles. Un 100 % reportado no cierra automáticamente.

Las actividades importadas Por confirmar exigen una confirmación explícita antes del primer avance. No se infieren fechas ni porcentajes faltantes. Se conserva la bitácora y el autor de cada actualización. Ante una edición concurrente se solicita revisar y guardar de nuevo; no se sobrescriben cambios ajenos.

## Administración de cuentas

El supervisor mantiene contactos en Equipo. Cada guardado válido sincroniza las cuentas; GET `/api/accounts` permite comprobarlas. Al cambiar el correo o el celular se invalida la sesión anterior y se actualiza la contraseña inicial. Los cambios normales de tareas no restablecen una contraseña personal ya cambiada. Desactivar un contacto desactiva su cuenta al sincronizar.

No se envían credenciales por correo ni WhatsApp al crearlas. Los recordatorios siguen el horario autorizado y los destinatarios de la cola.

## GABY y API

La supervisión ya no se concede por conectarse desde localhost. GABY usa el archivo privado `agent-token`, creado con permiso 0600 en la carpeta de datos. El marcador de activación señala su ruta y el contrato explica el encabezado Authorization. El token no debe copiarse a HTML, URLs, repositorios ni mensajes. El módulo personal requiere siempre una sesión humana.

## Despliegue

Una dirección `127.0.0.1` solo funciona en el equipo servidor. Para que cada jefe ingrese desde su computador hace falta desplegar la misma aplicación y base en un servidor accesible de la oficina con HTTPS. El código de control de acceso está implementado; esta entrega no publica información real ni habilita acceso público. El propietario del servidor conserva acceso al equipo y a su base, como cualquier administrador local.

## Validación

34 pruebas del servidor (17 de cuentas, módulos y ámbito), 25 pruebas de reglas JavaScript y 13 verificaciones de interfaz/API con datos ficticios: inicio de sesión, contraseña incorrecta, aislamiento entre áreas, integrante, exclusividad de Jefatura, permisos de administración, cierre de sesión, actualización central, Planeación, móvil y acceso de GABY. No se transmitieron datos a servicios externos durante estas pruebas.
