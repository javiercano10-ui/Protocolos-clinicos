# Workflow del paciente · TDAH adulto

Versión 1.1 · Protocolo: `protocolos/19-tdah-adulto.md` · Archivo generado desde `19-tdah-adulto.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Un solo workflow en Trazo. Secuencia principal con inicio, cinco bloques de habilidades, cierre y seguimiento de 6 meses; el registro semanal va en paralelo y es la medida principal. Una habilidad cada vez y poca carga: cada bloque entrega una hoja y un registro que se repite. El uso de la agenda no es puerta de acceso: si no se sostiene, se simplifica y se adelanta el bloque que ayude con la barrera (distracción o pensamientos). Limitación de Trazo: las fases avanzan al completar, así que adelantar un bloque exige asignar sus piezas sueltas o completar el anterior; el seguimiento cuenta desde el alta y espera a que el paciente complete cada control. El ASRS se pasa al inicio y a los 6 meses, como contexto: no mide el cambio a corto plazo. La DIVA-5 y la WFIRS-S quedan fuera de Trazo. M-MED es coordinación en sesión, sin pieza.

## Workflow único: «Plan de trabajo 19» (nombre visible para el paciente, sin el diagnóstico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo vamos a trabajar (D-COM-01); ASRS de 6 preguntas; PHQ-9; GAD-7; Antes de empezar: tu historia en breve (A-COM-07) |
| Fase 1 · Entender y primeros ajustes | Secuencia principal (al completar el anterior) | TDAH en adultos: qué es y cómo vamos a trabajar (D-TDA-01) |
| Fase 2 · Organizarte | Secuencia principal (al completar el anterior) | Organizarte: una agenda, una lista y tareas en pasos (D-TDA-02); Partir una tarea en pasos (A-TDA-PASOS) +7; Partir una tarea en pasos (A-TDA-PASOS) +7; Partir una tarea en pasos (A-TDA-PASOS) +7 |
| Fase 3 · Distraerte menos | Secuencia principal (al completar el anterior) | Distraerte menos y volver antes (D-TDA-03); Tramos de trabajo (A-TDA-FOCO); Tramos de trabajo (A-TDA-FOCO) +3; Tramos de trabajo (A-TDA-FOCO) +4; Tramos de trabajo (A-TDA-FOCO) +7 |
| Fase 4 · Pensamientos que frenan | Secuencia principal (al completar el anterior) | Los pensamientos que te frenan (D-TDA-04); Pensamientos que frenan (A-TDA-PENS); Pensamientos que frenan (A-TDA-PENS) +4; Pensamientos que frenan (A-TDA-PENS) +7 |
| Fase 5 · Dejar de aplazar y cierre | Secuencia principal (al completar el anterior) | Partir una tarea en pasos (A-TDA-PASOS); Mi sistema y cómo mantenerlo (A-TDA-PLAN) +7 |
| Seguimiento 6 meses | Secuencia principal (al completar el anterior) | Tu seguimiento (D-COM-04); Mi semana (A-TDA-SEM) +30; Revisión de mis señales de aviso (A-COM-05); Mi semana (A-TDA-SEM) +60; Revisión de mis señales de aviso (A-COM-05); Mi semana (A-TDA-SEM) +90; ASRS de 6 preguntas; Revisión de mis señales de aviso (A-COM-05) |
| Mi semana (14 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi semana (A-TDA-SEM); Mi semana (A-TDA-SEM) +7; Mi semana (A-TDA-SEM) +7; Mi semana (A-TDA-SEM) +7; Mi semana (A-TDA-SEM) +7; Mi semana (A-TDA-SEM) +7; Mi semana (A-TDA-SEM) +7; Mi semana (A-TDA-SEM) +7; Mi semana (A-TDA-SEM) +7; Mi semana (A-TDA-SEM) +7; Mi semana (A-TDA-SEM) +7; Mi semana (A-TDA-SEM) +7; Mi semana (A-TDA-SEM) +7; Mi semana (A-TDA-SEM) +7 |
| M-ALL · Con quien convive | Módulo: llega apagado; se activa por paciente | Para quien convive con una persona con TDAH (D-TDA-ALL); Nuestros acuerdos en casa (A-TDA-ALL) +7 |
| M-REG · Regulación emocional | Módulo: llega apagado; se activa por paciente | Habilidades para los momentos de crisis (D-MOD-DBT); Registro de conductas y habilidades (A-MOD-DBT); Registro de conductas y habilidades (A-MOD-DBT) +7 |
| M-MIND · Atención plena | Módulo: llega apagado; se activa por paciente | Práctica de atención (A-TDA-MIND); Práctica de atención (A-TDA-MIND) +2; Práctica de atención (A-TDA-MIND) +2; Práctica de atención (A-TDA-MIND) +3 |
| M-SUEÑO · Sueño | Módulo: llega apagado; se activa por paciente | Diario de sueño (A-MOD-INS); Pautas para la cama y el sueño (D-MOD-INS) +7; Diario de sueño (A-MOD-INS) |
| M-AUTOC · Autocrítica y vergüenza | Módulo: llega apagado; se activa por paciente | La voz crítica y la voz que cuida (D-MOD-AC); Responder como a un amigo (A-MOD-AC); Responder como a un amigo (A-MOD-AC) +7 |
| M-LAB · Trabajo y estudios | Módulo: llega apagado; se activa por paciente | Trabajo o estudios: qué falla y qué pedir (A-TDA-LAB) |

## Asignaciones sueltas

- **plan_seguridad:** Plan de seguridad si hay ideación o autolesión.
- **phq9:** PHQ-9 en la revisión de la sesión 6 y al alta.
- **gad7:** GAD-7 en la revisión de la sesión 6 y al alta.
- **foco:** Tramos de trabajo, suelta, para adelantar el manejo de la distracción.
- **pens:** Pensamientos que frenan, suelta, para adelantar el trabajo con la autocrítica.
- **paso:** Paso de la semana suelto, si hace falta.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| DIVA-5 | De pago; no se incorpora sin contrato con la DIVA Foundation | PDF o papel oficial adquirido, en sesión |
| WFIRS-S | Validación española no verificada; software comercial requiere permiso | Papel, descriptivo, si se identifica la edición autorizada |
| WURS, CAARS, escalas de Barkley, Brown, BRIEF-A, ASRS de 18 ítems, ASRS-5 | De pago, sin baremo español o sin permiso | No se usan |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| D-TDA-01 | TDAH en adultos: qué es y cómo vamos a trabajar | Documento | — |
| D-TDA-02 | Organizarte: una agenda, una lista y tareas en pasos | Documento | — |
| A-TDA-PASOS | Partir una tarea en pasos | App (entradas) | fecha, tarea, para_que, pasos, primer_paso, cuando, estorbo, hecho |
| D-TDA-03 | Distraerte menos y volver antes | Documento | — |
| A-TDA-FOCO | Tramos de trabajo | App (entradas) | fecha, tarea, minutos, tramos, apunte, entorno, saco |
| D-TDA-04 | Los pensamientos que te frenan | Documento | — |
| A-TDA-PENS | Pensamientos que frenan | App (entradas) | fecha, tarea, pensamiento, tipo, respuesta, hice |
| A-TDA-PLAN | Mi sistema y cómo mantenerlo | App (ficha) | sistema, me_sirve, se_cae, senales, reponer, personas, cuando_pedir_sesion |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-TDA-SEM | Mi semana | App (entradas) | fecha, tarea, tarea_hecha, dias_agenda, retrasos, aplazada, ajustes, que_ayudo, animo, pensamientos |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| D-TDA-ALL | Para quien convive con una persona con TDAH | Documento | — |
| A-TDA-ALL | Nuestros acuerdos en casa | App (ficha) | roces, acuerdos, avisos, no, repaso |
| D-MOD-DBT | Habilidades para los momentos de crisis | Documento | — |
| A-MOD-DBT | Registro de conductas y habilidades | App (entradas) | fecha, emocion, intensidad, impulso, conductas, ideacion, habilidad, me_ayudo |
| A-TDA-MIND | Práctica de atención | App (entradas) | fecha, practica, minutos, note |
| A-MOD-INS | Diario de sueño | App (entradas) | fecha, hora_acostarse, minutos_dormirse, despertares, minutos_despierto, hora_levantarse, minutos_en_cama, minutos_dormido, calidad, siesta_minutos, somnolencia, adormilado_riesgo, farmaco_alcohol |
| D-MOD-INS | Pautas para la cama y el sueño | Documento | — |
| D-MOD-AC | La voz crítica y la voz que cuida | Documento | — |
| A-MOD-AC | Responder como a un amigo | App (entradas) | situacion, lo_que_me_dije, como_me_senti, lo_que_diria_a_un_amigo, tarea_bloqueada, tarea_hecha, interferencia |
| A-TDA-LAB | Trabajo o estudios: qué falla y qué pedir | App (ficha) | situacion, falla, ya_hago, ajustes, a_quien, contar, fechas |
