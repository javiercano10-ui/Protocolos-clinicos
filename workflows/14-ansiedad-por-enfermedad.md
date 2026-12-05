# Workflow del paciente · Ansiedad por enfermedad

Versión 1 · Protocolo: `protocolos/14-ansiedad-por-enfermedad.md` · Archivo generado desde `14-ansiedad-por-enfermedad.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Reutiliza A-PAN-EXP, D-PAN-SA, A-TAG-EXPI (guion de preocupación) y los módulos compartidos (A-MOD-EXP, ACT, EMDR, autocompasión, depresión). Menos es más: una tarea nueva por semana más el registro; los registros de exposición se repiten porque son la dosis. M-AP (coordinación con atención primaria) es trabajo del clínico, sin pieza. La regla de síntomas nuevos se escribe en sesión; A-SAL-SEM muestra el aviso médico en el momento.

## Workflow único: «Plan de trabajo 14» (nombre visible para el paciente, sin el diagnóstico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo funcionan las tareas entre sesiones (D-COM-01); PHQ-9; PHQ-15 (síntomas físicos); Antes de empezar: tu historia en breve (A-COM-07) |
| Fase 1 · Entender el círculo | Secuencia principal (al completar el anterior) | Qué es la ansiedad por la salud y cómo vamos a trabajarla (D-SAL-01); Mi círculo de la preocupación por la salud (A-SAL-CIRC); Ir al médico sin que la ansiedad decida (D-SAL-04) +7; Experimento conductual (A-MOD-EXP) |
| Fase 2 · Soltar comprobaciones y exponerse | Secuencia principal (al completar el anterior) | Revisarse, preguntar y buscar: por qué alivian y luego atrapan (D-SAL-02); Registro de exposición (A-PAN-EXP); Registro de exposición (A-PAN-EXP) +7; Vivir con la incertidumbre sobre la salud (D-SAL-03) +7; Exposición al «¿y si…?» (A-TAG-EXPI); Registro de exposición (A-PAN-EXP) +7; Exposición al «¿y si…?» (A-TAG-EXPI); Registro de exposición (A-PAN-EXP) +7; Exposición al «¿y si…?» (A-TAG-EXPI); Registro de exposición (A-PAN-EXP) +7 |
| Fase 3 · Prevención de recaídas | Secuencia principal (al completar el anterior) | Mi plan para cuidar mi salud sin que mande la ansiedad (A-SAL-PREV); PHQ-15 (síntomas físicos) +7 |
| Seguimiento 12 meses | Secuencia principal (al completar el anterior) | Tu seguimiento: qué recibirás y cuándo (D-COM-04); Mi semana con la salud (A-SAL-SEM) +30; Mi semana con la salud (A-SAL-SEM) +60; Mi semana con la salud (A-SAL-SEM) +90; Revisión de mis señales de aviso (A-COM-05); Mi semana con la salud (A-SAL-SEM) +180; Revisión de mis señales de aviso (A-COM-05) |
| Mi semana con la salud (12 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi semana con la salud (A-SAL-SEM); Mi semana con la salud (A-SAL-SEM) +7; Mi semana con la salud (A-SAL-SEM) +7; Mi semana con la salud (A-SAL-SEM) +7; Mi semana con la salud (A-SAL-SEM) +7; Mi semana con la salud (A-SAL-SEM) +7; Mi semana con la salud (A-SAL-SEM) +7; Mi semana con la salud (A-SAL-SEM) +7; Mi semana con la salud (A-SAL-SEM) +7; Mi semana con la salud (A-SAL-SEM) +7; Mi semana con la salud (A-SAL-SEM) +7; Mi semana con la salud (A-SAL-SEM) +7 |
| ACT · Núcleo alternativo | Módulo: llega apagado; se activa por paciente | Hacer lo que importa aunque haya malestar (D-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE) +7; Hacer lo que importa, con el malestar (A-MOD-EE) +7; Hacer lo que importa, con el malestar (A-MOD-EE) +7; Hacer lo que importa, con el malestar (A-MOD-EE) +7; Hacer lo que importa, con el malestar (A-MOD-EE) +7 |
| M-FAM · Familia | Módulo: llega apagado; se activa por paciente | Para quien convive: acompañar sin tranquilizar (D-SAL-FAM) |
| M-INT · Sensaciones del cuerpo | Módulo: llega apagado; se activa por paciente | Las sensaciones del cuerpo no son peligrosas (D-PAN-SA); Registro de exposición (A-PAN-EXP); Registro de exposición (A-PAN-EXP) +7; Registro de exposición (A-PAN-EXP) +7 |
| M-EMDR · Recuerdo médico | Módulo: llega apagado; se activa por paciente | Entre sesiones de EMDR: qué es normal y qué hacer (D-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR) +7 |
| M-AC · Autocompasión | Módulo: llega apagado; se activa por paciente | La voz crítica y la voz que cuida (D-MOD-AC); Responder como a un amigo (A-MOD-AC); Responder como a un amigo (A-MOD-AC) +7 |
| M-DEP · Depresión | Módulo: llega apagado; se activa por paciente | El ciclo del ánimo bajo: por qué empezamos por lo que haces (D-MOD-ACT); Registro de actividad y ánimo (A-MOD-ACT); Registro de actividad y ánimo (A-MOD-ACT) +7 |

## Asignaciones sueltas

- **phq9:** PHQ-9 en C1, alta o si hay comorbilidad.
- **phq15:** PHQ-15 en C1 si hay carga somática alta.
- **plan_seguridad:** Plan de seguridad si hay ideación o autolesión.
- **experimento:** Experimento conductual suelto (reafirmación, atención, chequeo frente a no chequeo).
- **exposicion:** Registro de exposición suelto.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| SHAI-18 | El suplemento original permite usarlo sin modificaciones; la cobertura de la traducción española y de su uso en software no está documentada | Fuera de Trazo hasta tener esa cobertura documentada; papel en C0, C1, C2 y refuerzos solo con ella |
| Whiteley-7/8, CSS-12, SSD-12, SSS-8, HAPYS | Licencias sin verificar; «descarga libre» no es permiso para software comercial | Papel, opcional, solo con permiso |
| WSAS | Copyright de Isaac Marks; permiso pendiente | Papel solo con permiso |
| Lista propia de criterios | Diagnóstico en entrevista | Kit, en sesión |
| Carta al médico de referencia (M-AP) | Coordinación del clínico con permiso del paciente | Fase 1 |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| A-SAL-SEM | Mi semana con la salud | App (entradas) | fecha, chequeos, reafirmacion, busqueda_min, consultas, evite, preocupacion, conviccion, senal_medico, nota |
| D-SAL-01 | Qué es la ansiedad por la salud y cómo vamos a trabajarla | Documento | — |
| A-SAL-CIRC | Mi círculo de la preocupación por la salud | App (ficha) | desencadenante, interpretacion, conviccion, sensaciones, conductas, corto_plazo, largo_plazo, coste |
| D-SAL-04 | Ir al médico sin que la ansiedad decida | Documento | — |
| A-MOD-EXP | Experimento conductual | App (entradas) | prediccion, credibilidad, experimento, lo_hice, que_paso, que_aprendo, credibilidad_tras |
| D-SAL-02 | Revisarse, preguntar y buscar: por qué alivian y luego atrapan | Documento | — |
| A-PAN-EXP | Registro de exposición | App (entradas) | fecha, ejercicio, tipo, disposicion, prediccion, probabilidad, duracion_min, seguridad_usada, cual, que_paso, probabilidad_despues, aprendizaje |
| D-SAL-03 | Vivir con la incertidumbre sobre la salud | Documento | — |
| A-TAG-EXPI | Exposición al «¿y si…?» | App (entradas) | fecha, minutos, ansiedad_inicio, ansiedad_pico, ansiedad_final, me_tranquilice, nota |
| A-SAL-PREV | Mi plan para cuidar mi salud sin que mande la ansiedad | App (ficha) | aprendido, senales, detonantes, regla, si_vuelve, revisiones, como_volver |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| D-MOD-EE | Hacer lo que importa aunque haya malestar | Documento | — |
| A-MOD-EE | Hacer lo que importa, con el malestar | App (entradas) | valor, accion, disposicion, malestar, la_hice, que_aprendi |
| D-SAL-FAM | Para quien convive: acompañar sin tranquilizar | Documento | — |
| D-PAN-SA | Las sensaciones del cuerpo no son peligrosas | Documento | — |
| D-MOD-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer | Documento | — |
| A-MOD-EMDR | Entre sesiones de EMDR | App (entradas) | fecha, intrusiones, malestar, suenos, que_noto, desbordado, pensar_hacerme_dano |
| D-MOD-AC | La voz crítica y la voz que cuida | Documento | — |
| A-MOD-AC | Responder como a un amigo | App (entradas) | situacion, lo_que_me_dije, como_me_senti, lo_que_diria_a_un_amigo, tarea_bloqueada, tarea_hecha, interferencia |
| D-MOD-ACT | El ciclo del ánimo bajo: por qué empezamos por lo que haces | Documento | — |
| A-MOD-ACT | Registro de actividad y ánimo | App (entradas) | fecha, franja, actividad, placer, dominio, animo, evitada, ejercicio_minutos |
