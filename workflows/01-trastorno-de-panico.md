# Workflow del paciente · Trastorno de pánico

Versión 1 · Protocolo: `protocolos/01-trastorno-de-panico.md` · Archivo generado desde `01-trastorno-de-panico.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

El registro de ataques va en un workflow paralelo al de exposición. La PDSS de entrevista se pasa en sesión; la medida de gravedad del pánico de la APA es un test privado que hay que cargar antes que estos workflows.

## Qué se asigna y cuándo

| Workflow de Trazo | Cuándo se asigna | Pasos (demora en días desde el paso anterior) |
| --- | --- | --- |
| Pánico · 0 · Inicio | al_dar_la_primera_cita | Cómo funcionan las tareas entre sesiones (D-COM-01); Gravedad del pánico (APA); GAD-7 (ansiedad); PHQ-9 (depresión); Antes de empezar: tu historia en breve (A-COM-07) |
| Pánico · Registro de ataques (8 semanas) | tras_S1 | Registro de ataques de pánico · semana 1 (A-PAN-ATQ); Registro de ataques de pánico · semana 2 (A-PAN-ATQ) +7; Registro de ataques de pánico · semana 3 (A-PAN-ATQ) +7; Registro de ataques de pánico · semana 4 (A-PAN-ATQ) +7; Gravedad del pánico (APA) · semana 4; Registro de ataques de pánico · semana 5 (A-PAN-ATQ) +7; Registro de ataques de pánico · semana 6 (A-PAN-ATQ) +7; Registro de ataques de pánico · semana 7 (A-PAN-ATQ) +7; Registro de ataques de pánico · semana 8 (A-PAN-ATQ) +7; Gravedad del pánico (APA) · semana 8 |
| Pánico · 1 · Mi círculo del pánico | tras_S2 | El círculo del pánico (D-PAN-CIRC); Mi círculo del pánico (A-PAN-CIRC) |
| Pánico · 2 · Exposición | inicio_fase3 | Exposición: aprender que lo temido no pasa (D-PAN-EXP); Mi lista de situaciones (A-PAN-JER); Registro de exposición · semana 1 (A-PAN-EXP); Registro de exposición · semana 2 (A-PAN-EXP) +7; Registro de exposición · semana 3 (A-PAN-EXP) +7; Registro de exposición · semana 4 (A-PAN-EXP) +7; Registro de exposición · semana 5 (A-PAN-EXP) +7 |
| Pánico · 3 · Consolidación | inicio_fase4 | Lo que el pánico me quitó (A-COM-VAL); Mi plan ante el pánico (A-PAN-PREV) +3 |
| Pánico · Seguimiento | al_alta | Tu seguimiento: qué recibirás y cuándo (D-COM-04); Gravedad del pánico (APA) · 1 mes +30; Revisión de mis señales de aviso · 1 mes (A-COM-05); Gravedad del pánico (APA) · 3 meses +60; Revisión de mis señales de aviso · 3 meses (A-COM-05) |
| Pánico · M-SA · Sensibilidad a la ansiedad | al_activar_M-SA | Las sensaciones del cuerpo no son peligrosas (D-PAN-SA) |
| Pánico · M-EE · Aceptación y valores | al_activar_M-EE | Hacer lo que importa aunque haya malestar (D-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE); Hacer lo que importa, con el malestar · semana 2 (A-MOD-EE) +7 |
| Pánico · M-PR · Rumiación o preocupación | al_activar_M-PR | Del «¿por qué?» al «¿qué hago ahora?» (D-MOD-RUM); Registro de rumiación o preocupación (A-MOD-RUM); Registro de rumiación o preocupación · semana 2 (A-MOD-RUM) +7; Registro de rumiación o preocupación · semana 3 (A-MOD-RUM) +7 |
| Pánico · M-AC · Autocrítica | al_activar_M-AC | La voz crítica y la voz que cuida (D-MOD-AC); Responder como a un amigo (A-MOD-AC); Responder como a un amigo · semana 2 (A-MOD-AC) +7 |
| Pánico · M-DE · Regulación emocional | al_activar_M-DE | Habilidades para los momentos de crisis (D-MOD-DBT); Registro de conductas y habilidades · semana 1 (A-MOD-DBT); Registro de conductas y habilidades · semana 2 (A-MOD-DBT) +7; Registro de conductas y habilidades · semana 3 (A-MOD-DBT) +7; Registro de conductas y habilidades · semana 4 (A-MOD-DBT) +7 |
| Pánico · M-EMDR · Entre sesiones | al_activar_M-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer (D-MOD-EMDR); Entre sesiones de EMDR · semana 1 (A-MOD-EMDR); Entre sesiones de EMDR · semana 2 (A-MOD-EMDR) +7; Entre sesiones de EMDR · semana 3 (A-MOD-EMDR) +7 |

## Asignaciones sueltas

- **plan_seguridad:** Mi plan de seguridad (A-COM-02): se rellena en sesión si hay ideación o autolesión y se deja asignado para que el paciente lo tenga a mano.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| PDSS (entrevista) | Heteroaplicada | En sesión; la versión autoaplicada (pdss-sr) puede cargarse como test privado |
| ASI-3, AAQ-II | Licencia sin verificar | Mientras, criterio clínico |
| DES-II | Pendiente de cargar como test privado | Orienta M-VT |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| A-PAN-ATQ | Registro de ataques de pánico | App (entradas) | fecha, situacion, sensaciones, temor, pico, conducta_seguridad, evite, que_paso |
| D-PAN-CIRC | El círculo del pánico | Documento | — |
| A-PAN-CIRC | Mi círculo del pánico | App (ficha) | disparador, sensacion, interpretacion, miedo, conducta, que_impidio_comprobar |
| D-PAN-EXP | Exposición: aprender que lo temido no pasa | Documento | — |
| A-PAN-JER | Mi lista de situaciones | App (ficha) | situaciones, conductas_seguridad |
| A-PAN-EXP | Registro de exposición | App (entradas) | fecha, ejercicio, tipo, disposicion, prediccion, probabilidad, duracion_min, seguridad_usada, cual, que_paso, probabilidad_despues, aprendizaje |
| A-COM-VAL | Lo que el problema me quitó | App (ficha) | relaciones, trabajo_estudios, ocio, autonomia, primer_paso |
| A-PAN-PREV | Mi plan ante el pánico | App (ficha) | lo_aprendido, senales, que_hago, mantenimiento, cuando_pedir_cita |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| D-PAN-SA | Las sensaciones del cuerpo no son peligrosas | Documento | — |
| D-MOD-EE | Hacer lo que importa aunque haya malestar | Documento | — |
| A-MOD-EE | Hacer lo que importa, con el malestar | App (entradas) | valor, accion, disposicion, malestar, la_hice, que_aprendi |
| D-MOD-RUM | Del «¿por qué?» al «¿qué hago ahora?» | Documento | — |
| A-MOD-RUM | Registro de rumiación o preocupación | App (entradas) | fecha, minutos, disparador, tema, tipo_pregunta, paso_concreto, lo_corte |
| D-MOD-AC | La voz crítica y la voz que cuida | Documento | — |
| A-MOD-AC | Responder como a un amigo | App (entradas) | situacion, lo_que_me_dije, como_me_senti, lo_que_diria_a_un_amigo, tarea_bloqueada, tarea_hecha, interferencia |
| D-MOD-DBT | Habilidades para los momentos de crisis | Documento | — |
| A-MOD-DBT | Registro de conductas y habilidades | App (entradas) | fecha, emocion, intensidad, impulso, conductas, ideacion, habilidad, me_ayudo |
| D-MOD-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer | Documento | — |
| A-MOD-EMDR | Entre sesiones de EMDR | App (entradas) | fecha, intrusiones, malestar, suenos, que_noto, desbordado, pensar_hacerme_dano |
