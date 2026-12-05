# Workflow del paciente · Insomnio

Versión 1 · Protocolo: `protocolos/15-insomnio.md` · Archivo generado desde `15-insomnio.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Reutiliza el diario y las pautas del módulo M-INS (A-MOD-INS, D-MOD-INS), ampliados con somnolencia, aviso de seguridad y fármacos; y los módulos compartidos (experimentos, ACT, rumiación, depresión). Menos es más: una pieza nueva por semana más el diario. Las cifras del horario de sueño se pautan solo en sesión. M-PES (5 de diciembre de 2026): módulo común tomado del protocolo de pesadillas, para pesadillas que aparecen como síntoma durante el tratamiento del insomnio.

## Workflow único: «Plan de trabajo 15» (nombre visible para el paciente, sin el diagnóstico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo funcionan las tareas entre sesiones (D-COM-01); PHQ-9; Antes de empezar: tu historia en breve (A-COM-07) |
| Fase 1 · Entender el insomnio y tu horario de sueño | Secuencia principal (al completar el anterior) | Qué mantiene el insomnio y cómo vamos a trabajarlo (D-INS-01); Tu horario de sueño: cómo funciona y cómo cuidarte mientras dura (D-INS-02) +7; Pautas para la cama y el sueño (D-MOD-INS) |
| Fase 2 · Pensamientos y esfuerzo por dormir | Secuencia principal (al completar el anterior) | Pensamientos sobre el sueño y el esfuerzo por dormir (D-INS-03); Experimento conductual (A-MOD-EXP); Experimento conductual (A-MOD-EXP) +7 |
| Fase 3 · Prevención de recaídas | Secuencia principal (al completar el anterior) | Noches malas: qué hacer al día siguiente (D-INS-04); Mi plan para seguir durmiendo bien (A-INS-PREV) |
| Seguimiento 6 meses | Secuencia principal (al completar el anterior) | Tu seguimiento: qué recibirás y cuándo (D-COM-04); Diario de sueño · una semana al mes (A-MOD-INS) +30; Diario de sueño · una semana a los 3 meses (A-MOD-INS) +60; Diario de sueño · una semana a los 6 meses (A-MOD-INS) +90; Revisión de mis señales de aviso (A-COM-05) |
| Diario de sueño (10 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Diario de sueño · línea base (A-MOD-INS); Diario de sueño · línea base, semana 2 (A-MOD-INS) +7; Diario de sueño · semana 3 (A-MOD-INS) +7; Diario de sueño · semana 4 (A-MOD-INS) +7; Diario de sueño · semana 5 (A-MOD-INS) +7; Diario de sueño · semana 6 (A-MOD-INS) +7; Diario de sueño · semana 7 (A-MOD-INS) +7; Diario de sueño · semana 8 (A-MOD-INS) +7; Diario de sueño · semana 9 (A-MOD-INS) +7; Diario de sueño · semana 10 (A-MOD-INS) +7 |
| Ruta breve · Insomnio reciente | Módulo: llega apagado; se activa por paciente | Pautas para la cama y el sueño (D-MOD-INS); Diario de sueño (A-MOD-INS); Noches malas: qué hacer al día siguiente (D-INS-04) +7; Diario de sueño (A-MOD-INS) |
| ACT-I · Núcleo alternativo | Módulo: llega apagado; se activa por paciente | Hacer lo que importa aunque haya malestar (D-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE) +7; Hacer lo que importa, con el malestar (A-MOD-EE) +7; Hacer lo que importa, con el malestar (A-MOD-EE) +7 |
| M-HIP · Pastillas para dormir | Módulo: llega apagado; se activa por paciente | Dejar las pastillas para dormir con tu médico (D-INS-HIP) |
| M-PREOC · Preocupación nocturna | Módulo: llega apagado; se activa por paciente | Del «¿por qué?» al «¿qué hago ahora?» (D-MOD-RUM); Registro de rumiación o preocupación (A-MOD-RUM); Registro de rumiación o preocupación (A-MOD-RUM) +7 |
| M-DEP · Depresión | Módulo: llega apagado; se activa por paciente | El ciclo del ánimo bajo: por qué empezamos por lo que haces (D-MOD-ACT); Registro de actividad y ánimo (A-MOD-ACT); Registro de actividad y ánimo (A-MOD-ACT) +7 |
| M-PES · Pesadillas | Módulo: llega apagado; se activa por paciente | Mi semana (A-PES-SEM); Pesadillas: cambiar el guion (D-MOD-PES); Mi sueño, con otro guion (A-PES-GUION); Mi semana (A-PES-SEM) +7; Mi semana (A-PES-SEM) +7; Mi semana (A-PES-SEM) +7 |

## Asignaciones sueltas

- **phq9:** PHQ-9 en C1, alta o si hay comorbilidad.
- **plan_seguridad:** Plan de seguridad si hay ideación o autolesión.
- **diario:** Diario de sueño suelto (reentrada o mini-ventana).
- **noches_malas:** Tarjeta de noches malas suelta.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| ISI | © Charles M. Morin, distribuido por Mapi Research Trust; gratuidad, tarifa y versión española autorizada sin verificar; permiso para papel y para digital por confirmar | Papel en C0, C1, C2 y refuerzos solo con el permiso correspondiente; sin él, entrevista y diario |
| Epworth | Mapi, siempre con licencia | Papel solo con licencia; mientras tanto, ítems de somnolencia del diario |
| AIS, PSQI, DBAS-16, PSAS, GSES, FIRST | PSQI con licencia comercial de Pittsburgh; el resto sin titular verificado | Papel, opcional, solo con permiso |
| STOP-Bang | Licencia de University Health Network para software | Cribado con preguntas propias en sesión |
| WSAS | Permiso pendiente | Papel solo con permiso |
| Horario de sueño (ventana) | Se pauta solo en sesión con el diario | Kit, en sesión |
| M-REL, M-CIRC, M-BIP, M-TEPT | Trabajo en sesión o por el protocolo de TEPT | Sin piezas nuevas |
| Carta al médico (M-HIP) | Coordinación del clínico con permiso del paciente | Fase 1 |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| A-MOD-INS | Diario de sueño | App (entradas) | fecha, hora_acostarse, minutos_dormirse, despertares, minutos_despierto, hora_levantarse, minutos_en_cama, minutos_dormido, calidad, siesta_minutos, somnolencia, adormilado_riesgo, farmaco_alcohol |
| D-INS-01 | Qué mantiene el insomnio y cómo vamos a trabajarlo | Documento | — |
| D-INS-02 | Tu horario de sueño: cómo funciona y cómo cuidarte mientras dura | Documento | — |
| D-MOD-INS | Pautas para la cama y el sueño | Documento | — |
| D-INS-03 | Pensamientos sobre el sueño y el esfuerzo por dormir | Documento | — |
| A-MOD-EXP | Experimento conductual | App (entradas) | prediccion, credibilidad, experimento, lo_hice, que_paso, que_aprendo, credibilidad_tras |
| D-INS-04 | Noches malas: qué hacer al día siguiente | Documento | — |
| A-INS-PREV | Mi plan para seguir durmiendo bien | App (ficha) | aprendido, horario, senales, detonantes, noches_malas, racha, como_volver |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| D-MOD-EE | Hacer lo que importa aunque haya malestar | Documento | — |
| A-MOD-EE | Hacer lo que importa, con el malestar | App (entradas) | valor, accion, disposicion, malestar, la_hice, que_aprendi |
| D-INS-HIP | Dejar las pastillas para dormir con tu médico | Documento | — |
| D-MOD-RUM | Del «¿por qué?» al «¿qué hago ahora?» | Documento | — |
| A-MOD-RUM | Registro de rumiación o preocupación | App (entradas) | fecha, minutos, disparador, tema, tipo_pregunta, paso_concreto, lo_corte |
| D-MOD-ACT | El ciclo del ánimo bajo: por qué empezamos por lo que haces | Documento | — |
| A-MOD-ACT | Registro de actividad y ánimo | App (entradas) | fecha, franja, actividad, placer, dominio, animo, evitada, ejercicio_minutos |
| A-PES-SEM | Mi semana | App (entradas) | fecha, noches, numero, malestar, dia, sueno, practica, nuevo, volante, pensamientos |
| D-MOD-PES | Pesadillas: cambiar el guion | Documento | — |
| A-PES-GUION | Mi sueño, con otro guion | App (entradas) | fecha, original, cambio, nueva, cuando, tolerable |
