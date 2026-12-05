# Workflow del paciente · Estrés agudo

Versión 1.1 · Protocolo: `protocolos/18-estres-agudo.md` · Archivo generado desde `18-estres-agudo.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Un solo workflow en Trazo. Tratamiento muy breve: inicio, acogida, trabajo del recuerdo, vuelta a lo evitado, revisión del mes y seguimiento; el registro semanal va en paralelo y es la medida principal. Con síntomas leves (vigilancia activa) el paciente se queda en el bloque 1 con el registro semanal; no se avanza al bloque 2 sin reevaluar. El bloque 2 solo entrega la explicación: el registro de casa (M-REL) es un módulo que se activa únicamente con el acuerdo de grabación y escucha anotado. La ruta de terapia cognitiva usa M-COG y la de EMDR, M-EMDR; ninguna exige M-REL. El inicio no pide el relato por escrito. Limitación de Trazo: las fases avanzan al completar, así que el solapamiento de las fases 2 y 3 lo lleva el terapeuta; la revisión del mes va por la fecha del suceso y hay que abrirla a mano si el paciente va por otra fase; el seguimiento cuenta desde el alta y espera a que el paciente complete cada control. M-MED es coordinación en sesión, sin pieza.

## Workflow único: «Plan de trabajo 18» (nombre visible para el paciente, sin el diagnóstico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo vamos a trabajar (D-COM-01); PHQ-9; GAD-7 |
| Fase 1 · Acogida: qué es esperable y plan | Secuencia principal (al completar el anterior) | Después de un suceso grave (D-EST-01) |
| Fase 2 · Trabajar lo que pasó | Secuencia principal (al completar el anterior) | Cómo vamos a trabajar lo que pasó (D-EST-02) |
| Fase 3 · Volver a lo evitado | Secuencia principal (al completar el anterior) | Volver a lo que evitas (D-EST-03); Volver a lo que evito (A-EST-EVI); Volver a lo que evito (A-EST-EVI) +3; Volver a lo que evito (A-EST-EVI) +4; Volver a lo que evito (A-EST-EVI) +3 |
| Fase 4 · Revisión del mes y cierre | Secuencia principal (al completar el anterior) | PCL-5; PHQ-9; GAD-7; Mi plan después del suceso (A-EST-PLAN) |
| Seguimiento a los 3 y 6 meses | Secuencia principal (al completar el anterior) | Tu seguimiento (D-COM-04); PCL-5 +60; Revisión de mis señales de aviso (A-COM-05); PCL-5 +90; Revisión de mis señales de aviso (A-COM-05) |
| Mi semana tras el suceso (6 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi semana tras el suceso (A-EST-SEM); Mi semana tras el suceso (A-EST-SEM) +7; Mi semana tras el suceso (A-EST-SEM) +7; Mi semana tras el suceso (A-EST-SEM) +7; Mi semana tras el suceso (A-EST-SEM) +7; Mi semana tras el suceso (A-EST-SEM) +7 |
| M-REL · Relato en casa | Módulo: llega apagado; se activa por paciente | Trabajar el relato en casa (A-EST-REL); Trabajar el relato en casa (A-EST-REL) +2; Trabajar el relato en casa (A-EST-REL) +2; Trabajar el relato en casa (A-EST-REL) +3 |
| M-COG · Lo que me digo sobre lo que pasó | Módulo: llega apagado; se activa por paciente | Lo que me digo sobre lo que pasó (D-EST-COG); Lo que me digo sobre lo que pasó (A-EST-COG); Lo que me digo sobre lo que pasó (A-EST-COG) +7 |
| M-ANC · Volver al presente | Módulo: llega apagado; se activa por paciente | Volver al presente: recursos de anclaje (D-TEPT-02) |
| M-SUEÑO · Sueño | Módulo: llega apagado; se activa por paciente | Diario de sueño (A-MOD-INS); Pautas para la cama y el sueño (D-MOD-INS) +7; Diario de sueño (A-MOD-INS) |
| M-PROB · Problemas prácticos | Módulo: llega apagado; se activa por paciente | Resolver un problema paso a paso (A-MOD-PROB); Mi paso de la semana (A-COM-08) +7 |
| M-AC · Vuelta a la actividad | Módulo: llega apagado; se activa por paciente | Plan y registro de la semana (A-MOD-PLAN); Plan y registro de la semana (A-MOD-PLAN) +7 |
| M-LAB · Trabajo y baja | Módulo: llega apagado; se activa por paciente | El trabajo después del suceso (A-EST-LAB) |
| M-AUTOC · Culpa y vergüenza | Módulo: llega apagado; se activa por paciente | La voz crítica y la voz que cuida (D-MOD-AC); Responder como a un amigo (A-MOD-AC); Responder como a un amigo (A-MOD-AC) +7 |
| M-DBT · Regulación | Módulo: llega apagado; se activa por paciente | Habilidades para los momentos de crisis (D-MOD-DBT); Registro de conductas y habilidades (A-MOD-DBT) |
| M-EMDR · Entre sesiones | Módulo: llega apagado; se activa por paciente | Entre sesiones de EMDR (D-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR) +7 |

## Asignaciones sueltas

- **plan_seguridad:** Plan de seguridad si hay ideación o autolesión.
- **pcl5_suelto:** PCL-5 (último mes) si la revisión del mes no coincide con el bloque 4.
- **semana:** Mi semana tras el suceso, suelta, si hacen falta más semanas.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| PCL-5 de la última semana | Solo hay formulario oficial en inglés; cambiar la ventana en español sería una versión modificada | No se usa |
| Medida de la APA de síntomas de estrés agudo | Sin traducción española autorizada | No se usa |
| ASDS, TSQ, IES-R | Versión española o licencia sin verificar | No se usan |
| Grabación del relato | Se queda en el dispositivo del paciente; Trazo no la almacena | Solo con acuerdo anotado |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| D-EST-01 | Después de un suceso grave: qué es esperable y qué ayuda | Documento | — |
| D-EST-02 | Cómo vamos a trabajar lo que pasó | Documento | — |
| D-EST-03 | Volver a lo que evitas desde el suceso | Documento | — |
| A-EST-EVI | Volver a lo que evito | App (entradas) | fecha, paso, temia, antes, despues, pare, aprendi |
| A-EST-PLAN | Mi plan después del suceso | App (ficha) | me_ha_servido, senales, momentos, hare, seguire, personas, cuando_pedir_sesion |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| A-EST-SEM | Mi semana tras el suceso | App (entradas) | fecha, intrusiones, evitacion, sueno, actividad, consumo, semana, pensamientos |
| A-EST-REL | Trabajar el relato en casa | App (entradas) | fecha, antes, maximo, despues, entero, note, despues_hice, como_quede |
| D-EST-COG | Lo que me digo sobre lo que pasó | Documento | — |
| A-EST-COG | Lo que me digo sobre lo que pasó | App (entradas) | fecha, cuando, conclusion, creo_antes, hice, sabia, mas_justo, creo_despues |
| D-TEPT-02 | Volver al presente: recursos de anclaje | Documento | — |
| A-MOD-INS | Diario de sueño | App (entradas) | fecha, hora_acostarse, minutos_dormirse, despertares, minutos_despierto, hora_levantarse, minutos_en_cama, minutos_dormido, calidad, siesta_minutos, somnolencia, adormilado_riesgo, farmaco_alcohol |
| D-MOD-INS | Pautas para la cama y el sueño | Documento | — |
| A-MOD-PROB | Resolver un problema paso a paso | App (entradas) | problema, objetivo, opciones, pros_contras, elegida, plan, lo_hice, resultado |
| A-COM-08 | Mi paso de la semana | App (entradas) | objetivo, paso, hecho, que_paso, dificultad |
| A-MOD-PLAN | Plan y registro de la semana | App (entradas) | actividad, area, dia, hora, hecha, placer, dominio, que_lo_impidio |
| A-EST-LAB | El trabajo después del suceso | App (ficha) | situacion, quien, relacion, preocupa, pasos, pedir, fechas |
| D-MOD-AC | La voz crítica y la voz que cuida | Documento | — |
| A-MOD-AC | Responder como a un amigo | App (entradas) | situacion, lo_que_me_dije, como_me_senti, lo_que_diria_a_un_amigo, tarea_bloqueada, tarea_hecha, interferencia |
| D-MOD-DBT | Habilidades para los momentos de crisis | Documento | — |
| A-MOD-DBT | Registro de conductas y habilidades | App (entradas) | fecha, emocion, intensidad, impulso, conductas, ideacion, habilidad, me_ayudo |
| D-MOD-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer | Documento | — |
| A-MOD-EMDR | Entre sesiones de EMDR | App (entradas) | fecha, intrusiones, malestar, suenos, que_noto, desbordado, pensar_hacerme_dano |
