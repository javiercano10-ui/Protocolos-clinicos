# Workflow del paciente · Trastorno depresivo mayor

Versión 1.1 · Protocolo: `protocolos/07-depresion-mayor.md` · Archivo generado desde `07-depresion-mayor.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

El PHQ-9 de cada sesión va como asignación suelta hasta que Trazo permita tests anclados a las citas (requisito R1). M-EJ no tiene workflow propio: el ejercicio se apunta en el plan semanal y en el registro de actividad.

## Workflow único: «Protocolo · Trastorno depresivo mayor» (ese nombre solo lo ve el clínico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo funcionan las tareas entre sesiones (D-COM-01); PHQ-9 (depresión); GAD-7 (ansiedad); Antes de empezar: tu historia en breve (A-COM-07) |
| Fase 1 · Activación conductual | Secuencia principal (al completar el anterior) | El ciclo del ánimo bajo: por qué empezamos por lo que haces (D-MOD-ACT); Registro de actividad y ánimo (A-MOD-ACT); Lo que te importa: valores y actividades (A-DEP-VAL) +1; Plan y registro de la semana · semana 1 (A-MOD-PLAN) +1; Análisis de la evitación (A-MOD-EVIT) +3; Plan y registro de la semana · semana 2 (A-MOD-PLAN) +3; Plan y registro de la semana · semana 3 (A-MOD-PLAN) +7 |
| Fase 2 · Trabajo cognitivo | Secuencia principal (al completar el anterior) | Pensamientos, ánimo y experimentos (D-MOD-PENS); Registro de pensamientos (A-MOD-PENS); Plan y registro de la semana (A-MOD-PLAN) +1; Experimento conductual (A-MOD-EXP) +4; Registro de pensamientos · semana 2 (A-MOD-PENS) +2; Experimento conductual · semana 2 (A-MOD-EXP) +5 |
| Fase 3 · Prevención de recaídas | Secuencia principal (al completar el anterior) | Mi plan de prevención de recaídas (A-DEP-PREV) |
| Seguimiento 12 meses | Secuencia principal (al completar el anterior) | Tu seguimiento: qué recibirás y cuándo (D-COM-04); PHQ-9 (depresión) · 1 mes +30; Revisión de mis señales de aviso · 1 mes (A-COM-05); PHQ-9 (depresión) · 3 meses +60; Revisión de mis señales de aviso · 3 meses (A-COM-05); PHQ-9 (depresión) · 6 meses +90; Revisión de mis señales de aviso · 6 meses (A-COM-05); PHQ-9 (depresión) · 12 meses +180; Revisión de mis señales de aviso · 12 meses (A-COM-05) |
| M-RUM · Rumiación | Módulo: llega apagado; se activa por paciente | Del «¿por qué?» al «¿qué hago ahora?» (D-MOD-RUM); Registro de rumiación o preocupación (A-MOD-RUM); Registro de rumiación o preocupación · semana 2 (A-MOD-RUM) +7; Registro de rumiación o preocupación · semana 3 (A-MOD-RUM) +7 |
| M-ANH · Anhedonia | Módulo: llega apagado; se activa por paciente | Saborear: entrenar la atención a lo bueno (D-MOD-ANH); Saborear y notar lo bueno (A-MOD-ANH); Saborear y notar lo bueno · semana 2 (A-MOD-ANH) +7; Saborear y notar lo bueno · semana 3 (A-MOD-ANH) +7 |
| M-INS · Insomnio | Módulo: llega apagado; se activa por paciente | Diario de sueño · línea base (A-MOD-INS); Pautas para la cama y el sueño (D-MOD-INS) +7; Diario de sueño · semana 2 (A-MOD-INS); Diario de sueño · semana 3 (A-MOD-INS) +7; Diario de sueño · semana 4 (A-MOD-INS) +7 |
| M-AC · Autocrítica | Módulo: llega apagado; se activa por paciente | La voz crítica y la voz que cuida (D-MOD-AC); Responder como a un amigo (A-MOD-AC); Responder como a un amigo · semana 2 (A-MOD-AC) +7 |
| M-INT · Interpersonal | Módulo: llega apagado; se activa por paciente | Mi objetivo con los demás (A-COM-08); Resolver un problema paso a paso (A-MOD-PROB) +3; Mi objetivo con los demás · seguimiento (A-COM-08) +7 |
| M-DBT · Regulación emocional | Módulo: llega apagado; se activa por paciente | Habilidades para los momentos de crisis (D-MOD-DBT); Registro de conductas y habilidades · semana 1 (A-MOD-DBT); Registro de conductas y habilidades · semana 2 (A-MOD-DBT) +7; Registro de conductas y habilidades · semana 3 (A-MOD-DBT) +7; Registro de conductas y habilidades · semana 4 (A-MOD-DBT) +7 |
| M-EMDR · Entre sesiones | Módulo: llega apagado; se activa por paciente | Entre sesiones de EMDR: qué es normal y qué hacer (D-MOD-EMDR); Entre sesiones de EMDR · semana 1 (A-MOD-EMDR); Entre sesiones de EMDR · semana 2 (A-MOD-EMDR) +7; Entre sesiones de EMDR · semana 3 (A-MOD-EMDR) +7 |
| M-LAB · Trabajo | Módulo: llega apagado; se activa por paciente | Volver al trabajo (o cambiarlo) paso a paso (D-BRN-04); Mi plan de vuelta al trabajo (A-BRN-RTW); Resolver un problema paso a paso (A-MOD-PROB) +7 |

## Asignaciones sueltas

- **phq9_sesion:** PHQ-9 el día de cada sesión o la víspera; la marca de alerta del ítem 9 se revisa al empezar (hasta R1).
- **plan_seguridad:** Mi plan de seguridad (A-COM-02): se rellena en sesión si hay ideación o autolesión y se deja asignado para que el paciente lo tenga a mano.
- **gad7_C4:** GAD-7 al final de la fase aguda si había ansiedad en la línea base.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| WSAS | Licencia sin verificar | Papel o historia propia en C0, C4 y seguimiento |
| QIDS-SR16 | Pendiente de cargar como test privado | Alternativa de gravedad |
| BDI-II | Licencia de Pearson | — |
| RRS, SHAPS, BADS-SF | Licencia sin verificar | Mientras, los registros propios de cada módulo |
| MDQ | Licencia de Jones & Bartlett | Preguntas propias en entrevista |
| Objetivos funcionales | Se acuerdan y puntúan en sesión | Kit |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| D-MOD-ACT | El ciclo del ánimo bajo: por qué empezamos por lo que haces | Documento | — |
| A-MOD-ACT | Registro de actividad y ánimo | App (entradas) | fecha, franja, actividad, placer, dominio, animo, evitada, ejercicio_minutos |
| A-DEP-VAL | Lo que te importa: valores y actividades | App (ficha) | relaciones, trabajo_estudios, ocio, cuerpo_salud, casa, comunidad |
| A-MOD-PLAN | Plan y registro de la semana | App (entradas) | actividad, area, dia, hora, hecha, placer, dominio, que_lo_impidio |
| A-MOD-EVIT | Análisis de la evitación | App (entradas) | situacion, que_hice, alivio, coste, alternativa, la_probe |
| D-MOD-PENS | Pensamientos, ánimo y experimentos | Documento | — |
| A-MOD-PENS | Registro de pensamientos | App (entradas) | situacion, emocion, intensidad, pensamiento, credibilidad, conducta, alternativa, credibilidad_tras, intensidad_tras |
| A-MOD-EXP | Experimento conductual | App (entradas) | prediccion, credibilidad, experimento, lo_hice, que_paso, que_aprendo, credibilidad_tras |
| A-DEP-PREV | Mi plan de prevención de recaídas | App (ficha) | lo_aprendido, que_mantengo, senales, plan_por_senal, fechas_dificiles, como_volver |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| D-MOD-RUM | Del «¿por qué?» al «¿qué hago ahora?» | Documento | — |
| A-MOD-RUM | Registro de rumiación o preocupación | App (entradas) | fecha, minutos, disparador, tema, tipo_pregunta, paso_concreto, lo_corte |
| D-MOD-ANH | Saborear: entrenar la atención a lo bueno | Documento | — |
| A-MOD-ANH | Saborear y notar lo bueno | App (entradas) | fecha, momento, como_lo_saboree, placer, gratitud, gesto |
| A-MOD-INS | Diario de sueño | App (entradas) | fecha, hora_acostarse, minutos_dormirse, despertares, minutos_despierto, hora_levantarse, minutos_en_cama, minutos_dormido, calidad, siesta_minutos, somnolencia, adormilado_riesgo, farmaco_alcohol |
| D-MOD-INS | Pautas para la cama y el sueño | Documento | — |
| D-MOD-AC | La voz crítica y la voz que cuida | Documento | — |
| A-MOD-AC | Responder como a un amigo | App (entradas) | situacion, lo_que_me_dije, como_me_senti, lo_que_diria_a_un_amigo, tarea_bloqueada, tarea_hecha, interferencia |
| A-COM-08 | Mi paso de la semana | App (entradas) | objetivo, paso, hecho, que_paso, dificultad |
| A-MOD-PROB | Resolver un problema paso a paso | App (entradas) | problema, objetivo, opciones, pros_contras, elegida, plan, lo_hice, resultado |
| D-MOD-DBT | Habilidades para los momentos de crisis | Documento | — |
| A-MOD-DBT | Registro de conductas y habilidades | App (entradas) | fecha, emocion, intensidad, impulso, conductas, ideacion, habilidad, me_ayudo |
| D-MOD-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer | Documento | — |
| A-MOD-EMDR | Entre sesiones de EMDR | App (entradas) | fecha, intrusiones, malestar, suenos, que_noto, desbordado, pensar_hacerme_dano |
| D-BRN-04 | Volver al trabajo (o cambiarlo) paso a paso | Documento | — |
| A-BRN-RTW | Mi plan de vuelta al trabajo | App (ficha) | objetivo, por_que, escalon_1, escalon_2, escalon_3, subir, parar, barreras, adaptaciones, conversacion, apoyos, confianza |
