# Ampliación a cuatro áreas y seis cuadros

Esta especificación actualiza el alcance inicial de tres áreas. El producto ahora tiene **cuatro áreas operativas** y **seis cuadros de tareas**:

1. Investigación y Desarrollo — ID.
2. Ingeniería Concurrente — IC.
3. Gestión Tecnológica — GT.
4. Sección Planeación — SP.
5. Tareas generales — GEN.
6. Jefe del Centro — JC.

Generales y Jefe del Centro son cuadros de coordinación, no dos áreas adicionales. Cada actividad tiene un código único, un cuadro propietario y un área propietaria cuando corresponde. Las actividades relacionadas de seguimiento y ejecución usan vínculos entre códigos; una mención repetida del mismo compromiso se consolida con sus referencias de fuente.

## Visibilidad

Jefe del Centro / supervisor consulta los seis cuadros. Cada jefe consulta su área y el cuadro general. El cuadro del Jefe del Centro es exclusivo del supervisor; en producción debe permitir restricciones adicionales por tratarse de compromisos personales o información sensible. El selector de persona del prototipo solo simula permisos: no autentica ni protege datos reales.

## Importación y exclusión

- Conservar descripción, fecha literal, evidencia indicada, responsable, observaciones y referencia original.
- Una marca de realizado o resaltado amarillo en la fuente original significa que el registro se excluye de los cuadros activos.
- El texto plano no conserva colores ni siempre conserva casillas. No inventar esas marcas ni declarar que una tarea está pendiente solo por aparecer sin ellas en un TXT.
- Cuando faltan las marcas, importar como **Por confirmar**. Mostrar en el cuadro para revisión, sin contarlo como compromiso abierto validado ni generar recordatorios. El usuario puede confirmar pendiente o excluir por chulo, amarillo o cumplimiento explícito.
- La exclusión de una actividad ya realizada antes de importar es depuración de fuente, no una nueva aprobación de cierre del sistema. Conservar motivo y referencia en el registro de exclusiones.
- Si una visita está realizada pero hay una acción residual explícita, excluir la visita y conservar únicamente esa acción pendiente. No inventar contenido de correos o documentos que no se han proporcionado.
- No interpretar una gestión parcial como actividad completamente terminada. Recibir insumos, firmar una adición o tener una reunión no equivale necesariamente a entregar el resultado final.

## Fechas e importancia desconocidas

Conservar fechas incompletas, imposibles, rangos y periodicidades como texto literal. No cambiar un año por inferencia. Una fecha inexistente o una secuencia contradictoria no se convierte en vencimiento operativo. Fechas históricas múltiples no acreditan reprogramaciones aprobadas ni justifican incrementar el contador de cambios aprobados.

Las tareas sin fecha se muestran «Por definir / confirmar» y no reciben recordatorios de vencimiento. Las tareas sin importancia fundamentada o fecha no se envían automáticamente a Q4: aparecen **Por clasificar**. No inventar prioridades, avances, responsables delegados ni evidencia de cumplimiento.

## Separación de código público y datos del usuario

El repositorio público contiene código, documentación, requisitos y datos ficticios. Las tablas reales se mantienen en una copia local externa al repositorio. Esa copia puede contener datos personales, de salud o del trabajo; no se incorpora al código público, capturas públicas ni historial Git.

El constructor impide incrustar datos locales dentro de la carpeta del proyecto público:

```sh
node scripts/build.mjs --local-data /ruta/autorizada/tareas-locales.json --output /ruta/externa/seguimiento-local/index.html
```

El archivo local debe cumplir el esquema de copia JSON v2. El resultado no requiere internet y no envía datos a proveedores. Un HTML local, un CSV y un Excel no incorporan autenticación ni cifrado propio; su almacenamiento y distribución deben seguir las reglas del propietario de la información.

## Uso de los seis cuadros

Abrir «Seis cuadros de tareas», seleccionar un cuadro o mostrar todos y revisar la columna de observaciones y validación. Cada cuadro tiene exportación CSV. Abrir una actividad permite ver el detalle literal, referencias, fechas de fuente, relaciones y controles.

Para los registros Por confirmar: comprobar el original y elegir «Confirmar que sigue pendiente» o «Excluir: ya cumplida». Para los pendientes validados: definir importancia, acordar fecha mediante el flujo de aprobación, registrar avances y adjuntar evidencia. Las reglas de MIT, WIP y cierre siguen aplicando.

Las copias JSON se pueden exportar y volver a importar desde el pie de la aplicación. La importación reemplaza el estado de esa versión local previa revisión y ofrece exportar una copia antes. No existe sincronización entre navegadores ni acceso simultáneo productivo.
