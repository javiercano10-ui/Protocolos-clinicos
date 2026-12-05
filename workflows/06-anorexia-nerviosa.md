# Workflow del paciente · Anorexia nerviosa

Versión 1 · Protocolo: `protocolos/06-anorexia-nerviosa.md` · Archivo generado desde `06-anorexia-nerviosa.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

El peso no va por workflow: se toma en sesión (pesaje colaborativo) y el paciente no se pesa en casa. Ningún workflow sustituye la valoración del médico responsable. El registro de comidas muestra qué hacer el mismo día si el paciente marca mareo, desmayo o vómito. EDE-Q y CIA son tests privados que hay que cargar antes.

## Workflow único: «Plan de trabajo 06» (nombre visible para el paciente, sin el diagnóstico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo funcionan las tareas entre sesiones (D-COM-01); Cómo vamos a trabajar: peso en sesión, médico y dietista (D-AN-TRAB); PHQ-9 (depresión); GAD-7 (ansiedad); EDE-Q 6.0; CIA 3.0 (impacto en tu vida); Antes de empezar: tu historia en breve (A-COM-07) |
| Fase 1 · Inicio intensivo | Secuencia principal (al completar el anterior) | Comer con regularidad (D-AN-COM); Lo que el bajo peso le hace al cuerpo y a la mente (D-AN-BAJO) +3; Seguir igual o cambiar (A-AN-PROS) +4 |
| Fase 2 · Núcleo | Secuencia principal (al completar el anterior) | Lo que me importa más allá de la figura y el peso (A-AN-AREAS); Chequeo y evitación del cuerpo (A-AN-CHEQ) +7; Alimentos que evito · 1 (A-AN-ALIM) +7; Alimentos que evito · 2 (A-AN-ALIM) +7; Alimentos que evito · 3 (A-AN-ALIM) +7 |
| Fase 3 · Final | Secuencia principal (al completar el anterior) | Mi plan de prevención de recaídas (A-AN-PREV) |
| Seguimiento 12 meses | Secuencia principal (al completar el anterior) | Tu seguimiento: qué recibirás y cuándo (D-COM-04); EDE-Q 6.0 · 3 meses +90; CIA 3.0 (impacto en tu vida) · 3 meses; Revisión de mis señales de aviso · 3 meses (A-COM-05); EDE-Q 6.0 · 6 meses +90; CIA 3.0 (impacto en tu vida) · 6 meses; Revisión de mis señales de aviso · 6 meses (A-COM-05); EDE-Q 6.0 · 9 meses +90; CIA 3.0 (impacto en tu vida) · 9 meses; Revisión de mis señales de aviso · 9 meses (A-COM-05); EDE-Q 6.0 · 12 meses +90; CIA 3.0 (impacto en tu vida) · 12 meses; Revisión de mis señales de aviso · 12 meses (A-COM-05) |
| Registro de comidas (12 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Registro de comidas en el momento · semana 1 (A-AN-REG); Registro de comidas en el momento · semana 2 (A-AN-REG) +7; Registro de comidas en el momento · semana 3 (A-AN-REG) +7; Registro de comidas en el momento · semana 4 (A-AN-REG) +7; EDE-Q · semana 4; CIA · semana 4; Registro de comidas en el momento · semana 5 (A-AN-REG) +7; Registro de comidas en el momento · semana 6 (A-AN-REG) +7; Registro de comidas en el momento · semana 7 (A-AN-REG) +7; Registro de comidas en el momento · semana 8 (A-AN-REG) +7; EDE-Q · semana 8; CIA · semana 8; Registro de comidas en el momento · semana 9 (A-AN-REG) +7; Registro de comidas en el momento · semana 10 (A-AN-REG) +7; Registro de comidas en el momento · semana 11 (A-AN-REG) +7; Registro de comidas en el momento · semana 12 (A-AN-REG) +7; EDE-Q · semana 12; CIA · semana 12 |
| M-AC · Autocrítica | Módulo: llega apagado; se activa por paciente | La voz crítica y la voz que cuida (D-MOD-AC); Responder como a un amigo (A-MOD-AC); Responder como a un amigo · semana 2 (A-MOD-AC) +7 |
| M-DBT · Regulación emocional | Módulo: llega apagado; se activa por paciente | Habilidades para los momentos de crisis (D-MOD-DBT); Registro de conductas y habilidades · semana 1 (A-MOD-DBT); Registro de conductas y habilidades · semana 2 (A-MOD-DBT) +7; Registro de conductas y habilidades · semana 3 (A-MOD-DBT) +7; Registro de conductas y habilidades · semana 4 (A-MOD-DBT) +7 |
| M-EE · Aceptación y valores | Módulo: llega apagado; se activa por paciente | Hacer lo que importa aunque haya malestar (D-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE); Hacer lo que importa, con el malestar · semana 2 (A-MOD-EE) +7 |
| M-EMDR · Entre sesiones | Módulo: llega apagado; se activa por paciente | Entre sesiones de EMDR: qué es normal y qué hacer (D-MOD-EMDR); Entre sesiones de EMDR · semana 1 (A-MOD-EMDR); Entre sesiones de EMDR · semana 2 (A-MOD-EMDR) +7; Entre sesiones de EMDR · semana 3 (A-MOD-EMDR) +7 |
| M-FLEX · Flexibilidad | Módulo: llega apagado; se activa por paciente | Pequeños cambios de rutina · semana 1 (A-AN-FLEX); Pequeños cambios de rutina · semana 2 (A-AN-FLEX) +7; Pequeños cambios de rutina · semana 3 (A-AN-FLEX) +7 |

## Asignaciones sueltas

- **plan_seguridad:** Mi plan de seguridad (A-COM-02): se rellena en sesión si hay ideación o autolesión y se deja asignado para que el paciente lo tenga a mano.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| Peso e IMC | Se toman en sesión | Kit |
| Semáforo médico | Lo interpreta el médico | Kit |
| SCOFF, EAT-26 | Licencia sin verificar | — |
| C-SSRS | Pendiente de aclarar con Columbia y Clario | Papel o historia propia |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| D-AN-TRAB | Cómo vamos a trabajar: peso en sesión, médico y dietista | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| A-AN-REG | Registro de comidas en el momento | App (entradas) | fecha, hora, toma, que_comi, donde, segun_plan, pensamientos, conductas, ejercicio_min, mareo_desmayo |
| D-AN-COM | Comer con regularidad | Documento | — |
| D-AN-BAJO | Lo que el bajo peso le hace al cuerpo y a la mente | Documento | — |
| A-AN-PROS | Seguir igual o cambiar | App (ficha) | pros_seguir, contras_seguir, pros_cambiar, contras_cambiar, dentro_de_un_ano |
| A-AN-AREAS | Lo que me importa más allá de la figura y el peso | App (ficha) | figura_peso_comida, relaciones, trabajo_estudios, aficiones, otras, area_a_crecer |
| A-AN-CHEQ | Chequeo y evitación del cuerpo | App (entradas) | fecha, tipo, situacion, antes_despues |
| A-AN-ALIM | Alimentos que evito | App (entradas) | alimento, temo, ansiedad_prevista, lo_comi, compense, que_paso, ansiedad_real |
| A-AN-PREV | Mi plan de prevención de recaídas | App (ficha) | lo_aprendido, senales, que_hago, peso, como_volver |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| D-MOD-AC | La voz crítica y la voz que cuida | Documento | — |
| A-MOD-AC | Responder como a un amigo | App (entradas) | situacion, lo_que_me_dije, como_me_senti, lo_que_diria_a_un_amigo, tarea_bloqueada, tarea_hecha, interferencia |
| D-MOD-DBT | Habilidades para los momentos de crisis | Documento | — |
| A-MOD-DBT | Registro de conductas y habilidades | App (entradas) | fecha, emocion, intensidad, impulso, conductas, ideacion, habilidad, me_ayudo |
| D-MOD-EE | Hacer lo que importa aunque haya malestar | Documento | — |
| A-MOD-EE | Hacer lo que importa, con el malestar | App (entradas) | valor, accion, disposicion, malestar, la_hice, que_aprendi |
| D-MOD-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer | Documento | — |
| A-MOD-EMDR | Entre sesiones de EMDR | App (entradas) | fecha, intrusiones, malestar, suenos, que_noto, desbordado, pensar_hacerme_dano |
| A-AN-FLEX | Pequeños cambios de rutina | App (entradas) | cambio, incomodidad, que_note |
