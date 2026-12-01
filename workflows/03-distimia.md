# Workflow del paciente · Distimia (trastorno depresivo persistente)

Versión 1 · Protocolo: `protocolos/03-distimia.md` · Archivo generado desde `03-distimia.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Este workflow sigue las reglas de seguridad actuales (sin alerta inmediata por el ítem 9), aunque el protocolo de distimia v1 está pendiente de alinearse con ellas. La QIDS-SR16 es un test privado que hay que cargar antes.

## Qué se asigna y cuándo

| Workflow de Trazo | Cuándo se asigna | Pasos (demora en días desde el paso anterior) |
| --- | --- | --- |
| Distimia · 0 · Inicio | al_dar_la_primera_cita | Cómo funcionan las tareas entre sesiones (D-COM-01); PHQ-9 (depresión); QIDS-SR16 (depresión); Antes de empezar: tu historia en breve (A-COM-07) |
| Distimia · 1 · Formulación | inicio_fase2 | Cómo vamos a trabajar: tu historia y las situaciones de cada semana (D-DIS-TRAB); Personas importantes en mi vida (A-DIS-SOH); Análisis de una situación (A-DIS-AS) +3 |
| Distimia · 2 · Fase aguda (12 semanas) | inicio_fase3 | Análisis de una situación · semana 1 (A-DIS-AS); Análisis de una situación · semana 2 (A-DIS-AS) +7; Análisis de una situación · semana 3 (A-DIS-AS) +7; Análisis de una situación · semana 4 (A-DIS-AS) +7; QIDS-SR16 · semana 4; Análisis de una situación · semana 5 (A-DIS-AS) +7; Análisis de una situación · semana 6 (A-DIS-AS) +7; Análisis de una situación · semana 7 (A-DIS-AS) +7; Análisis de una situación · semana 8 (A-DIS-AS) +7; QIDS-SR16 · semana 8; Análisis de una situación · semana 9 (A-DIS-AS) +7; Análisis de una situación · semana 10 (A-DIS-AS) +7; Análisis de una situación · semana 11 (A-DIS-AS) +7; Análisis de una situación · semana 12 (A-DIS-AS) +7; QIDS-SR16 · semana 12 |
| Distimia · Activación conductual | si_anhedonia_o_inactividad | El ciclo del ánimo bajo: por qué empezamos por lo que haces (D-MOD-ACT); Registro de actividad y ánimo (A-MOD-ACT); Plan y registro de la semana · semana 1 (A-MOD-PLAN) +1; Plan y registro de la semana · semana 2 (A-MOD-PLAN) +7; Plan y registro de la semana · semana 3 (A-MOD-PLAN) +7 |
| Distimia · 3 · Extensión | inicio_fase4 | Análisis de una situación · extensión 1 (A-DIS-AS); Análisis de una situación · extensión 2 (A-DIS-AS) +21; Análisis de una situación · extensión 3 (A-DIS-AS) +21; Mi plan para mantener lo logrado (A-DIS-PREV) +7 |
| Distimia · Mantenimiento 12 meses | inicio_mantenimiento | Tu seguimiento: qué recibirás y cuándo (D-COM-04); PHQ-9 · mes 1 +30; PHQ-9 · mes 2 +30; PHQ-9 · mes 3 +30; QIDS-SR16 · mes 3; Revisión de mis señales de aviso · mes 3 (A-COM-05); PHQ-9 · mes 4 +30; PHQ-9 · mes 5 +30; PHQ-9 · mes 6 +30; QIDS-SR16 · mes 6; Revisión de mis señales de aviso · mes 6 (A-COM-05); PHQ-9 · mes 7 +30; PHQ-9 · mes 8 +30; PHQ-9 · mes 9 +30; QIDS-SR16 · mes 9; Revisión de mis señales de aviso · mes 9 (A-COM-05); PHQ-9 · mes 10 +30; PHQ-9 · mes 11 +30; PHQ-9 · mes 12 +30; QIDS-SR16 · mes 12; Revisión de mis señales de aviso · mes 12 (A-COM-05) |
| Distimia · M-AC · Autocrítica | al_activar_M-AC | La voz crítica y la voz que cuida (D-MOD-AC); Responder como a un amigo (A-MOD-AC); Responder como a un amigo · semana 2 (A-MOD-AC) +7 |
| Distimia · M-PR · Rumiación o preocupación | al_activar_M-PR | Del «¿por qué?» al «¿qué hago ahora?» (D-MOD-RUM); Registro de rumiación o preocupación (A-MOD-RUM); Registro de rumiación o preocupación · semana 2 (A-MOD-RUM) +7; Registro de rumiación o preocupación · semana 3 (A-MOD-RUM) +7 |
| Distimia · M-EE · Aceptación y valores | al_activar_M-EE | Hacer lo que importa aunque haya malestar (D-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE); Hacer lo que importa, con el malestar · semana 2 (A-MOD-EE) +7 |
| Distimia · M-SOC · Sobrecontrol | al_activar_M-SOC | Mostrar lo que sientes (D-DIS-SOC); Mostrar lo que siento · semana 1 (A-DIS-SOC); Mostrar lo que siento · semana 2 (A-DIS-SOC) +7; Mostrar lo que siento · semana 3 (A-DIS-SOC) +7 |
| Distimia · M-DE · Regulación emocional | al_activar_M-DE | Habilidades para los momentos de crisis (D-MOD-DBT); Registro de conductas y habilidades · semana 1 (A-MOD-DBT); Registro de conductas y habilidades · semana 2 (A-MOD-DBT) +7; Registro de conductas y habilidades · semana 3 (A-MOD-DBT) +7; Registro de conductas y habilidades · semana 4 (A-MOD-DBT) +7 |
| Distimia · M-EMDR · Entre sesiones | al_activar_M-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer (D-MOD-EMDR); Entre sesiones de EMDR · semana 1 (A-MOD-EMDR); Entre sesiones de EMDR · semana 2 (A-MOD-EMDR) +7; Entre sesiones de EMDR · semana 3 (A-MOD-EMDR) +7 |

## Asignaciones sueltas

- **phq9_sesion:** PHQ-9 el día de cada sesión o la víspera, revisado al empezar (hasta R1).
- **plan_seguridad:** Mi plan de seguridad (A-COM-02): se rellena en sesión si hay ideación o autolesión y se deja asignado para que el paciente lo tenga a mano.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| BDI-II | Licencia de Pearson | Alternativa en sesión con licencia |
| WSAS | Licencia sin verificar | Papel cada 4 sesiones |
| RRS, FSCRS, AAQ-II, CTQ | Licencia sin verificar | Criterio clínico |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| D-DIS-TRAB | Cómo vamos a trabajar: tu historia y las situaciones de cada semana | Documento | — |
| A-DIS-SOH | Personas importantes en mi vida | App (ficha) | persona_1, persona_2, persona_3, persona_4, persona_5, persona_6 |
| A-DIS-AS | Análisis de una situación | App (entradas) | descripcion, interpretaciones, conducta, resultado_real, resultado_deseado, lo_consegui, que_cambiaria, me_llevo |
| D-MOD-ACT | El ciclo del ánimo bajo: por qué empezamos por lo que haces | Documento | — |
| A-MOD-ACT | Registro de actividad y ánimo | App (entradas) | fecha, franja, actividad, placer, dominio, animo, evitada, ejercicio_minutos |
| A-MOD-PLAN | Plan y registro de la semana | App (entradas) | actividad, area, dia, hora, hecha, placer, dominio, que_lo_impidio |
| A-DIS-PREV | Mi plan para mantener lo logrado | App (ficha) | lo_aprendido, senales, que_hago, cuando_pedir_cita |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| D-MOD-AC | La voz crítica y la voz que cuida | Documento | — |
| A-MOD-AC | Responder como a un amigo | App (entradas) | situacion, lo_que_me_dije, como_me_senti, lo_que_diria_a_un_amigo, tarea_bloqueada, tarea_hecha, interferencia |
| D-MOD-RUM | Del «¿por qué?» al «¿qué hago ahora?» | Documento | — |
| A-MOD-RUM | Registro de rumiación o preocupación | App (entradas) | fecha, minutos, disparador, tema, tipo_pregunta, paso_concreto, lo_corte |
| D-MOD-EE | Hacer lo que importa aunque haya malestar | Documento | — |
| A-MOD-EE | Hacer lo que importa, con el malestar | App (entradas) | valor, accion, disposicion, malestar, la_hice, que_aprendi |
| D-DIS-SOC | Mostrar lo que sientes | Documento | — |
| A-DIS-SOC | Mostrar lo que siento | App (entradas) | situacion, lo_que_senti, lo_que_mostre, como_respondieron, apertura |
| D-MOD-DBT | Habilidades para los momentos de crisis | Documento | — |
| A-MOD-DBT | Registro de conductas y habilidades | App (entradas) | fecha, emocion, intensidad, impulso, conductas, ideacion, habilidad, me_ayudo |
| D-MOD-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer | Documento | — |
| A-MOD-EMDR | Entre sesiones de EMDR | App (entradas) | fecha, intrusiones, malestar, suenos, que_noto, desbordado, pensar_hacerme_dano |
