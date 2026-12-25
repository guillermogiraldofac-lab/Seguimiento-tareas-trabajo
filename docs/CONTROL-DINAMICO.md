# Usar el tablero dinámico

La aplicación abre directamente en **Centro de control**. Puedes alimentarla con tareas nuevas o registrar seguimiento sobre las existentes. Las gráficas y los indicadores se recalculan al guardar; no necesitas rehacer un Excel ni volver a generar un documento.

## Registrar trabajo

1. Pulsa **Nueva actividad** para ingresar tarea, dependencia y responsable. Fechas, avance inicial y entregable se completan cuando se conocen, sin inventarlos.
2. Pulsa **Registrar avance** o **+ Avance** en una fila. Indica estado, porcentaje, qué avanzó, próxima acción y fecha del reporte.
3. Si ya comenzó, registra su fecha real de inicio. La fecha prevista no se usa como prueba de que inició.
4. Guarda: cambian la fila, el gráfico de estados, las barras por dependencia, el historial y las alertas.

Una tarea importada Por confirmar se puede validar en el mismo formulario de avance, confirmando que sigue pendiente. Si estaba cumplida antes de importar, se excluye desde su ficha. No se crean reportes ni fechas de ejecución a partir de la fuente original.

## Qué puedes ver

- **Centro de control:** abiertas, en ejecución, vencidas, bloqueadas, sin evolución reciente y cumplimiento de compromisos vencidos; datos agrupados por las seis dependencias y distribución por proceso.
- **Cuadro editable:** filtros por dependencia, responsable, estado y situación; avance reportado/verificado, diferencia frente al reporte anterior, duración, plazo, último avance y botones de actualización.
- **Ficha de tarea:** curva de los últimos doce reportes, inicio real, días de ejecución, tiempo en estado, evidencia, puntos de control y bitácora.
- **Cronograma de ejecución:** plan previsto punteado, ejecución real sólida y marca del vencimiento; ventanas de treinta, sesenta o noventa días.
- **Actividad de seguimiento:** cantidad de reportes de los últimos catorce días. Pulsar una barra permite consultar sus tareas.

Las tarjetas y segmentos son filtros interactivos. Por ejemplo, pulsa Vencidas o un segmento En proceso de una dependencia para revisar únicamente esos casos. Limpiar filtros recupera el conjunto disponible.

## Definiciones de los indicadores

| Indicador | Cálculo y límites |
|---|---|
| Tiempo en ejecución | Días calendario entre inicio real registrado y hoy; si está completada, hasta cierre real. Incluye pausas y bloqueos; no representa horas de trabajo efectivo. Sin inicio real se muestra sin registrar. |
| Tiempo en estado | Días desde la última transición de estado conocida. No se supone una fecha para registros antiguos sin historial. |
| Evolución | Diferencia en puntos porcentuales entre el avance actual y el anterior. El primer reporte sin base previa se identifica como tal; una corrección a la baja queda visible. |
| Avance reportado | Porcentaje ingresado por el responsable. No se confunde con evidencia aprobada. |
| Avance verificado | Pesos de controles aprobados; llega a 100 % al aprobar cierre. |
| Vencidas | Actividades abiertas y validadas cuyo plazo vigente es anterior a hoy. Las que vencen hoy no tienen un día de atraso. |
| Sin evolución reciente | Actividades En proceso, Bloqueadas o En revisión con al menos siete días sin seguimiento o sin mejora registrada cuando hay historial suficiente. Una edición del título no reinicia ese plazo. |
| Cumplimiento de plazos | Compromisos no cancelados con plazo anterior a hoy que fueron cerrados a tiempo, dividido por todos los compromisos de ese conjunto. Incluye abiertos atrasados y cierres tardíos en el denominador. Muestra numerador/denominador. |
| Promedio por dependencia | Promedio simple de porcentajes reportados conocidos. Muestra cuántas actividades aportan el dato; las no reportadas no se convierten en cero. No es un avance físico ponderado del área. |

Por confirmar no cuenta como trabajo abierto validado ni genera recordatorios. Completadas y canceladas no cuentan como abiertas. Las fechas faltantes no se reemplazan por hoy. Reportar 100 % conserva el flujo de revisión de evidencias y aprobación de cierre.

El registro directo de seguimiento permite reflejar la carga real aunque un responsable supere tres tareas En proceso, y la señala en su ficha. El Kanban mantiene su control de entrada WIP. La distinción permite registrar hechos sin esconder trabajo en curso.

## Guardar y trasladar información

Cada cambio se conserva en el navegador y origen actuales. Pulsa **Guardar copia** para descargar JSON y **Importar copia JSON** para trasladar o recuperar la información. El archivo HTML local y la vista servida en localhost son orígenes distintos: traslada una copia JSON si necesitas pasar cambios entre ellos. Los datos no se sincronizan automáticamente entre equipos ni entre los jefes.

La copia real se mantiene local y no realiza llamadas de mensajería. El repositorio público solo contiene ejemplos. Acceso compartido autenticado, base central y notificaciones reales requieren el backend descrito en la especificación; no se presentan como activos en esta versión.
