# NovaHealth: expediente ficticio de auditoría de privacidad

**Todas las organizaciones, registros y personas descritos son ficticios.** No ingreses datos personales reales en las plantillas. Este escenario es educativo, no representa a ninguna empresa real ni constituye una determinación jurídica.

## Antecedentes

NovaHealth es una plataforma ficticia de salud digital, establecida en Francia, que permite reservar citas y registrar síntomas. Planea ofrecer servicios dirigidos a consumidores de California y China. Aún no se sabe si sus futuras actividades en California cumplen los umbrales de aplicabilidad de la CCPA; están pendientes su condición regulatoria sanitaria, entidades cubiertas, obligaciones y leyes sanitarias locales. Supón que todo ello requiere análisis específico por jurisdicción.

Las operaciones incluyen registro, citas, historial de síntomas, atención al cliente, analítica y boletín opcional. Planea incorporar una función de IA que sugiera categorías de citas. Actualmente el personal toma las decisiones de citas, pero la dirección estudia decisiones automatizadas sobre elegibilidad. Algunos clientes son menores; no están documentados los rangos de edad, la verificación de edad, la ubicación geográfica ni los procedimientos de autorización del tutor.

## Evidencia A: borrador de inventario de datos

| Proceso | Campos de ejemplo | Finalidad declarada | Almacenamiento / intercambio |
|---|---|---|---|
| Registro | ID de cuenta, nombre, correo, país, rango de edad | Iniciar sesión | Base de la aplicación, encargado de alojamiento |
| Cita | ID de cita, clínica elegida, horario | Programación | Clínica, proveedor de alojamiento |
| Registro de síntomas | ID de cuenta, notas de síntomas, fechas | Diario de salud | Base de acceso restringido |
| Soporte | ID de solicitud, correo, texto del mensaje | Resolver problemas | Personal de soporte |
| Boletín | Correo, categorías opcionales de interés | Novedades | Proveedor de correo |
| Analítica | Categoría de página, bloque horario, ID de dispositivo | Mejora del producto | Equipo de analítica |
| Piloto IA | Entradas candidatas: síntomas e historial de citas | Ordenar posibles tipos de citas | Piloto interno; acceso aún no definido |

El equipo no tiene calendario completo de conservación. Se desconoce la ubicación del alojamiento en nube y el proveedor menciona posible acceso desde otro país. Existe contrato de proveedor, pero el equipo no ha revisado ubicación de subencargados ni disposiciones de asistencia en incidentes.

## Evidencia B: extracto del diseño ficticio de registro

- Nombre completo y correo son obligatorios.
- Se solicitan ubicación precisa y fecha de nacimiento por defecto, incluso para navegación ordinaria.
- Boletín y preferencia opcional de publicidad de terceros se agrupan en un único interruptor activado de antemano.
- El aviso preliminar declara que la información puede usarse para «mejorar el servicio y futuras necesidades comerciales», sin explicar fines específicos, bases, destinatarios ni conservación.
- La página de privacidad no se ha probado con teclado. El enlace de baja es difícil de encontrar.

## Evidencia C: informe de incidente

Un empleado de marketing reporta que una actualización masiva para clientes expuso una lista ficticia de direcciones de contacto mediante el encabezado CC. Se cree que no incluía información médica, pero falta verificarlo. El empleado reporta el error de inmediato. Aún se desconocen la hora de conocimiento del responsable, la cantidad distribuida, destinatarios, posibles reenvíos, contención y divulgaciones posteriores. El equipo de privacidad debe conservar un registro exacto, evaluar riesgo para derechos y libertades, determinar umbrales y plazos de notificación y mejorar el flujo. No supongas que una violación exige siempre o nunca avisar a autoridad o personas.

## Evidencia D: cola de solicitudes de derechos

| Ticket | Solicitud ficticia | Preguntas para privacidad |
|---|---|---|
| R-001 | «Muéstrame mis datos personales y cómo se utilizan». | Alcance, verificación, búsqueda, plazos, derechos de terceros |
| R-002 | «Mi correo está mal. Corríjanlo». | Verificación y comunicación a destinatarios |
| R-003 | «Dejen de usar mi información para marketing directo». | Oposición o exclusión aplicable |
| R-004 | «Eliminen todo ahora». | Condiciones, excepciones, conservación y aviso |
| R-005 | «Envíen los datos de mi cuenta que correspondan a otro servicio». | Condiciones de portabilidad y entrega segura |

## Evidencia E: piloto de IA

El piloto propone sugerencias de categorías de citas. El equipo no ha documentado si se necesitan síntomas, rangos de edad o historial; de dónde provienen los datos de entrenamiento; si aplica una condición del artículo 9; ni cómo se evaluarán calidad y efectos potencialmente distintos entre grupos. Si el piloto más adelante decide elegibilidad automáticamente, podría producir efectos significativos para las personas. El equipo debe analizar si hay revisión humana significativa, si aplica el artículo 22 y si se requiere legislación adicional, EIPD, revisión de equidad o consulta previa.

## Tarea

Completa las once plantillas CSV descargables como portafolio de privacidad. Añade narrativas para aviso, EIPD, informe de incidente y lógica de decisiones cuando corresponda. Para cada conclusión, separa hechos documentados de supuestos, cita ley u orientación vigente, identifica brechas y justifica controles. No afirmes cumplimiento cuando haya hechos pendientes.

Flujo sugerido: inventario → clasificación → bases jurídicas → derechos y aviso → RAT → EIPD y revisión de IA → respuesta a violación → comparación internacional → hoja de ruta. Usa la rúbrica para autoevaluar exactitud, completitud, razonamiento y viabilidad.
