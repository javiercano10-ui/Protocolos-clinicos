# Workflow del paciente · Trastorno de la personalidad evitativo

Versión 1.1 · Protocolo: `protocolos/31-evitativo.md` · Archivo generado desde `31-evitativo.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Un solo workflow en Trazo. Diagnóstico sensible: ninguna pieza fuera de M-DX nombra la etiqueta (prefijo neutro ACE, de acercarse); D-ACE-DX solo tras hablarlo en sesión y si lo acepta. Antes de asignar: riesgo explorado y persona de contacto en el consentimiento. Secuencia principal: inicio, fase 0 (objetivos), fases 1, 2 (termina con la revisión de la sesión 20), 3 (SOLO si se amplía) y 4, y seguimiento a 3, 6 y 12 meses. LIMITACIÓN: el generador no tiene fases opcionales; si en la sesión 20 se decide cerrar, el clínico salta la fase 3 en el árbol del paciente («Saltar esta fase») para que llegue la fase 4. El registro semanal (A-ACE-SEM) va en paralelo desde la fase 0 durante 20 semanas; si se amplía, se reasigna otro bloque. PHQ-9 y GAD-7 al inicio, al empezar la fase 2, en la revisión de la sesión 20, en la de la ampliación y al final; PID-5-BF al inicio y al final (privado, solo descripción). AUDIT y SCID-5-PD en papel. La LPFS-BF 2.0 entra cuando haya permiso. M-MED no cuenta para el límite de dos módulos. El plan de seguridad (A-COM-02) se asigna aparte ante ideas de suicidio.

## Workflow único: «Protocolo · Trastorno de la personalidad evitativo» (ese nombre solo lo ve el clínico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo funcionan las tareas entre sesiones (D-COM-01); Cómo vamos a trabajar (D-ACE-01); Antes de empezar: tu historia en breve (A-COM-07); PHQ-9; GAD-7; SAPAS (personalidad) |
| Fase 0 · Objetivos de vida | Secuencia principal (al completar el anterior) | Mis objetivos de vida (A-ACE-OBJ) |
| Fase 1 · Entender cómo evito | Secuencia principal (al completar el anterior) | Cómo funciona la evitación (D-ACE-02); Lo que alivia hoy y lo que cuesta mañana (A-MOD-EVIT); Mi experimento (A-ACE-EXP) +7 |
| Fase 2 · Acercarse y revisar la imagen de uno mismo | Secuencia principal (al completar el anterior) | PHQ-9; GAD-7; Experimentos: acercarse para comprobar (D-ACE-03); Mi experimento (A-ACE-EXP); Mi experimento · semana 2 (A-ACE-EXP) +7; La vergüenza y la voz crítica (D-ACE-VOZ) +7; Responder como a un amigo (A-MOD-AC); Mi experimento · semana 3 (A-ACE-EXP) +7; Mi experimento · semana 4 (A-ACE-EXP) +7; Mi experimento · semana 5 (A-ACE-EXP) +7; Mi experimento · semana 6 (A-ACE-EXP) +7; Responder como a un amigo · otra vez (A-MOD-AC); Mi experimento · semana 7 (A-ACE-EXP) +7; Mi experimento · semana 8 (A-ACE-EXP) +7; Mi experimento · semana 9 (A-ACE-EXP) +7; Mi experimento · semana 10 (A-ACE-EXP) +7; PHQ-9 · revisión de la sesión 20 +7; GAD-7 · revisión de la sesión 20; Mis objetivos de vida · revisión (A-ACE-OBJ) |
| Fase 3 · Intimidad, agencia y vida | Secuencia principal (al completar el anterior) | Abrirse y decir lo que piensas (D-ACE-04); Decir lo que pienso (A-AUT-LIM); Decir lo que pienso · semana 2 (A-AUT-LIM) +7; Mi experimento · hacia mis objetivos (A-ACE-EXP) +7; Decir lo que pienso · semana 4 (A-AUT-LIM) +7; Mi experimento · hacia mis objetivos (A-ACE-EXP) +7; Decir lo que pienso · semana 6 (A-AUT-LIM) +7; Mi experimento · hacia mis objetivos (A-ACE-EXP) +7; PHQ-9 · revisión de la ampliación +14; GAD-7 · revisión de la ampliación; Mis objetivos de vida · revisión (A-ACE-OBJ) |
| Fase 4 · Cerrar | Secuencia principal (al completar el anterior) | Cerrar y seguir (D-ACE-05); Mi plan para seguir (A-ACE-PLAN); Mis objetivos de vida · cierre (A-ACE-OBJ); PHQ-9; GAD-7; SAPAS (personalidad) |
| Seguimiento 12 meses | Secuencia principal (al completar el anterior) | Tu seguimiento: qué recibirás y cuándo (D-COM-04); Mi semana · 3 meses (A-ACE-SEM) +90; Revisión de mis señales de aviso (A-COM-05); PHQ-9; Mi semana · 6 meses (A-ACE-SEM) +90; Revisión de mis señales de aviso (A-COM-05); PHQ-9; Mi semana · 12 meses (A-ACE-SEM) +180; Revisión de mis señales de aviso (A-COM-05); PHQ-9 |
| Mi semana (20 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi semana (A-ACE-SEM); Mi semana · semana 2 (A-ACE-SEM) +7; Mi semana · semana 3 (A-ACE-SEM) +7; Mi semana · semana 4 (A-ACE-SEM) +7; Mi semana · semana 5 (A-ACE-SEM) +7; Mi semana · semana 6 (A-ACE-SEM) +7; Mi semana · semana 7 (A-ACE-SEM) +7; Mi semana · semana 8 (A-ACE-SEM) +7; Mi semana · semana 9 (A-ACE-SEM) +7; Mi semana · semana 10 (A-ACE-SEM) +7; Mi semana · semana 11 (A-ACE-SEM) +7; Mi semana · semana 12 (A-ACE-SEM) +7; Mi semana · semana 13 (A-ACE-SEM) +7; Mi semana · semana 14 (A-ACE-SEM) +7; Mi semana · semana 15 (A-ACE-SEM) +7; Mi semana · semana 16 (A-ACE-SEM) +7; Mi semana · semana 17 (A-ACE-SEM) +7; Mi semana · semana 18 (A-ACE-SEM) +7; Mi semana · semana 19 (A-ACE-SEM) +7; Mi semana · semana 20 (A-ACE-SEM) +7 |
| M-DX · Psicoeducación del diagnóstico | Módulo: llega apagado; se activa por paciente | Lo que hemos hablado sobre el miedo al rechazo (D-ACE-DX) |
| M-MED · Coordinación médica | Módulo: llega apagado; se activa por paciente | Preparar mi cita médica (A-SOM-MED) |
| M-DEP · Ánimo bajo | Módulo: llega apagado; se activa por paciente | El ciclo del ánimo bajo: por qué empezamos por lo que haces (D-MOD-ACT); Plan y registro de la semana (A-MOD-PLAN); Plan y registro de la semana (A-MOD-PLAN) +7; PHQ-9 +7 |
| M-OH · Alcohol y tranquilizantes | Módulo: llega apagado; se activa por paciente | Beber o tomar algo para poder afrontar (D-ACE-OH) |
| M-FAM · Familia | Módulo: llega apagado; se activa por paciente | Para la familia: cómo ayudar sin sustituir (D-ACE-FAM) |
| M-IMR · Reescritura en imaginación | Módulo: llega apagado; se activa por paciente | El trabajo con imaginación (D-ACE-IMR); Después de la sesión de imaginación (A-ACE-TRAS); Después de la sesión de imaginación · 2 (A-ACE-TRAS) +7; Después de la sesión de imaginación · 3 (A-ACE-TRAS) +7 |

## Asignaciones sueltas

- **plan_seguridad:** Plan de seguridad de seis puntos ante ideas de suicidio sin plan ni intención; se revisa en cada sesión.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| Pregunta sobre la relación | Se hace en persona al final de cada sesión | «¿Hay algo de hoy que te haya sentado mal o que no hayas dicho?» |
| Cribado de disociación y de alimentación | Se valoran en entrevista | Fase 0, y antes de activar M-IMR |
| Consentimiento con persona de contacto | Se comprueba la comprensión en persona | En consulta, por escrito |
| AUDIT | Licencia para Trazo pendiente de confirmar | En papel, al inicio y al activar M-OH |
| SCID-5-PD (sección de este trastorno) | Con licencia de editorial | En papel, fase 0, si se dispone |
| LPFS-BF 2.0 | Uso electrónico solo con permiso de De Viersprong | Pendiente de permiso |
| SPIN y LSAS | Derechos de autor | No se usan en Trazo |
| YSQ, SMI, IIP y escalas de vergüenza | Licencia o versión española sin verificar | No se usan |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| D-ACE-01 | Cómo vamos a trabajar | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| A-ACE-OBJ | Mis objetivos de vida | App (ficha) | obj1, ver1, logro1, obj2, ver2, logro2, obj3, ver3, logro3 |
| D-ACE-02 | Cómo funciona la evitación | Documento | — |
| A-MOD-EVIT | Análisis de la evitación | App (entradas) | situacion, que_hice, alivio, coste, alternativa, la_probe |
| A-ACE-EXP | Mi experimento | App (entradas) | fecha, paso, prediccion, creo, protecciones, lo_hice, consumo, que_paso, creo_tras, verguenza, aprendo, animo |
| D-ACE-03 | Experimentos: acercarse para comprobar | Documento | — |
| D-ACE-VOZ | La vergüenza y la voz crítica | Documento | — |
| A-MOD-AC | Responder como a un amigo | App (entradas) | situacion, lo_que_me_dije, como_me_senti, lo_que_diria_a_un_amigo, tarea_bloqueada, tarea_hecha, interferencia |
| D-ACE-04 | Abrirse y decir lo que piensas | Documento | — |
| A-AUT-LIM | Decir lo que pienso | App (entradas) | fecha, quien, dije, senti, malestar, cedi, reaccion, aprendi |
| D-ACE-05 | Cerrar y seguir | Documento | — |
| A-ACE-PLAN | Mi plan para seguir | App (ficha) | evitaba, comprobado, verguenza, pendiente, cuento, senales, volver |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-ACE-SEM | Mi semana | App (entradas) | fecha, afrontadas, evitadas, verguenza, paso, consumo, callado, pensamientos |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| D-ACE-DX | Lo que hemos hablado sobre el miedo al rechazo | Documento | — |
| A-SOM-MED | Preparar mi cita médica | App (entradas) | fecha, con, contar, tomo, preguntas, dijeron, siguiente |
| D-MOD-ACT | El ciclo del ánimo bajo: por qué empezamos por lo que haces | Documento | — |
| A-MOD-PLAN | Plan y registro de la semana | App (entradas) | actividad, area, dia, hora, hecha, placer, dominio, que_lo_impidio |
| D-ACE-OH | Beber o tomar algo para poder afrontar | Documento | — |
| D-ACE-FAM | Para la familia: cómo ayudar sin sustituir | Documento | — |
| D-ACE-IMR | El trabajo con imaginación | Documento | — |
| A-ACE-TRAS | Después de la sesión de imaginación | App (entradas) | fecha, malestar, desconexion, recuerdo, ayudo, nota, pensamientos |
