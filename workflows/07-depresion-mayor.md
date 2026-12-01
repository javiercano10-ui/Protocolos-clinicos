# Workflow del paciente · Trastorno depresivo mayor

Versión 1 · 2026-12-01 · Protocolo: `protocolos/07-depresion-mayor.md` · Carga en Trazo: `07-depresion-mayor.json`

Para uso clínico propio en la cuenta de Javier en Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

## Qué se asigna y cuándo

| Workflow de Trazo | Cuándo se asigna | Pasos |
| --- | --- | --- |
| TDM · 0 · Inicio | Al dar la primera cita | Cómo funcionan las tareas, PHQ-9, GAD-7, historia breve |
| TDM · 1 · Activación conductual | Tras C0, al empezar la fase 1 | El ciclo de la depresión, registro de 7 días, valores, plan semanal (×3), análisis de la evitación |
| TDM · 2 · Trabajo cognitivo | Al empezar la fase 2 | Pensamientos y experimentos, registro de pensamientos (×2), plan semanal, experimento conductual (×2) |
| TDM · 3 · Prevención de recaídas | Al empezar la fase 3 | Mi plan de prevención de recaídas (se termina en sesión) |
| TDM · Seguimiento 12 meses | Al alta | PHQ-9 y revisión de señales de aviso al mes y a los 3, 6 y 12 meses |
| TDM · M-RUM, M-ANH, M-INS, M-AC, M-INT, M-DBT, M-EMDR | Al activar cada módulo | Material del módulo y su registro semanal |

Asignaciones sueltas:

- **PHQ-9 de cada sesión:** el día de la sesión o la víspera. Se revisa al empezar, incluida la marca de alerta del ítem 9. Hasta que Trazo permita tests anclados a las citas (requisito R1), se asigna a mano.
- **Plan de seguridad:** se hace en sesión y se comparte como documento si hay ideación o autolesión.
- **GAD-7 al final**, si había ansiedad en la línea base.

M-EJ no tiene workflow propio: el ejercicio se registra en el plan semanal y en el registro de actividad.

## Qué queda fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| WSAS | Licencia sin verificar | Papel o historia propia en C0, C4 y seguimiento |
| QIDS-SR16 | Uso comercial con tasas | Papel, si hace falta |
| BDI-II | Licencia de Pearson | Fuera |
| RRS, SHAPS, BADS-SF | Licencia sin verificar | Mientras, los registros propios de cada módulo |
| MDQ | Licencia de Jones & Bartlett | Preguntas propias en entrevista |
| Objetivos funcionales | Se acuerdan y puntúan en sesión | Kit |

## Piezas por crear

Todas son propias y no tienen problema de licencia. Las «D» son documentos de lectura y las «A» son apps con campos fijos, que son los que lee el Kit.

| Id | Pieza | Tipo | Dónde se usa | Lo que lee el Kit |
| --- | --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones (común a todos los protocolos) | Documento | Inicio | — |
| D-COM-02 | Tu plan de seguridad (común) | Documento | Suelta | — |
| A-TDM-02 | Historia breve | App | Inicio | — |
| D-TDM-03 | El ciclo de la depresión | Documento | Fase 1 | — |
| A-TDM-04 | Registro de actividad y ánimo (7 días) | App | Fase 1 | Placer, dominio y ánimo medios; días registrados; minutos de ejercicio |
| A-TDM-05 | Valores y actividades | App | Fase 1 | — |
| A-TDM-06 | Plan y registro de la semana | App | Fases 1 y 2 | % de actividades hechas, placer medio |
| A-TDM-07 | Análisis de la evitación | App | Fase 1 | — |
| D-TDM-08 | Pensamientos, ánimo y experimentos | Documento | Fase 2 | — |
| A-TDM-09 | Registro de pensamientos | App | Fase 2 | — |
| A-TDM-10 | Experimento conductual | App | Fase 2 | — |
| A-TDM-11 | Mi plan de prevención de recaídas (NICE 1.8.7) | App | Fase 3 | — |
| A-TDM-12 | Revisión de mis señales de aviso | App | Seguimiento | Señal presente, quiere cita |
| D-TDM-13 | Tu seguimiento: qué recibirás y cuándo | Documento | Seguimiento | — |
| A-RUM-01, D-RUM-02 | Registro de rumiación; del «¿por qué?» al «¿qué hago?» | App, documento | M-RUM | Minutos al día |
| A-ANH-01 | Saborear y notar lo bueno | App | M-ANH | Placer medio |
| A-INS-01, D-INS-02 | Diario de sueño; pautas para la cama | App, documento | M-INS | Eficiencia, latencia, noches registradas |
| D-AC-01, A-AC-02 | La voz crítica y la que cuida; responder como a un amigo | Documento, app | M-AC | Tarea hecha, interferencia |
| A-INT-01, A-INT-02 | Resolver un problema en 7 pasos; mi objetivo con los demás | Apps | M-INT | Pasos hechos |
| A-DBT-01 | Registro semanal de conductas y habilidades | App | M-DBT | Conductas y habilidades por semana |
| A-EMDR-01 | Registro entre sesiones de EMDR | App | M-EMDR | Intrusiones por semana |

Los campos de cada app están en el JSON. La restricción del tiempo en cama del módulo de insomnio se pauta solo en sesión, nunca por workflow.

## Cosas a tener en cuenta con Trazo hoy

- Las demoras cuentan desde que el paciente completa el paso anterior, y un paso sin hacer bloquea los siguientes. En el seguimiento, las fechas serán aproximadas.
- El portal obliga a responder todos los ítems y marca `alerta` con el ítem 9 del PHQ-9 por encima de 0. Pero no le muestra al paciente el 112 y el 024 en ese momento (requisito R2), y las alertas al clínico siguen desactivadas: la marca se revisa al empezar la sesión.
- Falta comprobar si el paciente puede pausar o dejar un workflow desde el portal (requisito R3).
- Para que el Kit muestre el progreso, las apps deben guardar los campos fijos de cada pieza (requisito R4).
