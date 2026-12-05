# Workflow del paciente · Duelo prolongado

Versión 1.1 · Protocolo: `protocolos/16-duelo-prolongado.md` · Archivo generado desde `16-duelo-prolongado.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Un solo workflow en Trazo. Secuencia principal: inicio, cuatro fases y seguimiento; el diario del duelo va en paralelo desde la primera fase (como en la CGT) e incluye el paso diario hacia los objetivos de vida, para no añadir otro registro. Menos es más: una tarea nueva por semana en la secuencia principal. Los acercamientos usan una pieza propia (A-DUE-ACER), no el registro de pánico. El plan final se escribe en A-DUE-PLAN; A-COM-05 solo revisa señales en el seguimiento. La escucha de la grabación en casa es un módulo apagado (M-ESC): solo se activa si se acuerda en sesión. Revisitar el relato y la conversación imaginaria se hacen en sesión y no tienen pieza. No se usa en la pérdida ambigua sin muerte confirmada ni antes de 6 meses. Limitaciones de Trazo que afectan: el seguimiento espera a que el paciente complete cada control, y no hay forma de programar el control «antes del aniversario» (se asigna a mano). M-MED es coordinación en sesión, sin pieza.

## Workflow único: «Plan de trabajo 16» (nombre visible para el paciente, sin el diagnóstico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo vamos a trabajar (D-COM-01); PHQ-9; Antes de empezar: tu historia en breve (A-COM-07) |
| Fase 1 · Entender el duelo y fijar objetivos | Secuencia principal (al completar el anterior) | Cuando el duelo no afloja (D-DUE-01); Lo que quiero para mi vida (A-DUE-OBJ); Mis fechas señaladas (A-DUE-FECHAS) +7 |
| Fase 2 · Contar lo que pasó y acercarse | Secuencia principal (al completar el anterior) | Contar lo que pasó y acercarte a lo que evitas (D-DUE-02); Acercarme a lo que evito · paso 1 (A-DUE-ACER); Acercarme a lo que evito · paso 2 (A-DUE-ACER) +7; Recuerdos de quien he perdido (A-DUE-REC) +7; Acercarme a lo que evito · paso 3 (A-DUE-ACER) +7; Acercarme a lo que evito · paso 4 (A-DUE-ACER) +7; Acercarme a lo que evito · paso 5 (A-DUE-ACER) +7 |
| Fase 3 · Culpa, vínculo y vida que sigue | Secuencia principal (al completar el anterior) | La culpa, lo pendiente y la vida que sigue (D-DUE-03); Registro de pensamientos: la culpa (A-MOD-PENS); Experimento: hacer algo que me gusta (A-MOD-EXP) +7; Mi paso de la semana (A-COM-08) +7; Mi paso de la semana (A-COM-08) +7 |
| Fase 4 · Cierre y plan | Secuencia principal (al completar el anterior) | Mi plan para seguir (A-DUE-PLAN) |
| Seguimiento 6 meses | Secuencia principal (al completar el anterior) | Después del alta (D-COM-04); PHQ-9 · 1 mes +30; Revisión de señales · 1 mes (A-COM-05); PHQ-9 · 3 meses +60; Revisión de señales · 3 meses (A-COM-05); PHQ-9 · 6 meses +90; Revisión de señales · 6 meses (A-COM-05) |
| Diario del duelo (16 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi diario del duelo · semana 1 (A-DUE-DIA); Mi diario del duelo · semana 2 (A-DUE-DIA) +7; Mi diario del duelo · semana 3 (A-DUE-DIA) +7; Mi diario del duelo · semana 4 (A-DUE-DIA) +7; Mi diario del duelo · semana 5 (A-DUE-DIA) +7; Mi diario del duelo · semana 6 (A-DUE-DIA) +7; Mi diario del duelo · semana 7 (A-DUE-DIA) +7; Mi diario del duelo · semana 8 (A-DUE-DIA) +7; Mi diario del duelo · semana 9 (A-DUE-DIA) +7; Mi diario del duelo · semana 10 (A-DUE-DIA) +7; Mi diario del duelo · semana 11 (A-DUE-DIA) +7; Mi diario del duelo · semana 12 (A-DUE-DIA) +7; Mi diario del duelo · semana 13 (A-DUE-DIA) +7; Mi diario del duelo · semana 14 (A-DUE-DIA) +7; Mi diario del duelo · semana 15 (A-DUE-DIA) +7; Mi diario del duelo · semana 16 (A-DUE-DIA) +7 |
| M-ESC · Escuchar la grabación | Módulo: llega apagado; se activa por paciente | Escuchar la grabación · semana 1 (A-DUE-ESC); Escuchar la grabación · semana 2 (A-DUE-ESC) +7; Escuchar la grabación · semana 3 (A-DUE-ESC) +7; Escuchar la grabación · semana 4 (A-DUE-ESC) +7 |
| M-FAM · Para quien acompaña | Módulo: llega apagado; se activa por paciente | Para quien acompaña a una persona en duelo (D-DUE-FAM) |
| M-EMDR · Entre sesiones | Módulo: llega apagado; se activa por paciente | Entre sesiones de EMDR (D-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR) +7 |
| M-AC · Activación | Módulo: llega apagado; se activa por paciente | Activación (D-MOD-ACT); Registro de actividad y ánimo (A-MOD-ACT); Plan y registro de la semana (A-MOD-PLAN) +7; Plan y registro de la semana (A-MOD-PLAN) +7 |
| M-ACT · Aceptación | Módulo: llega apagado; se activa por paciente | Aceptación y valores (D-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE) +7 |
| M-AUTOC · Autocompasión | Módulo: llega apagado; se activa por paciente | Autocrítica y autocompasión (D-MOD-AC); Responder como a un amigo (A-MOD-AC); Responder como a un amigo (A-MOD-AC) +7 |
| M-RUM · Rumiación | Módulo: llega apagado; se activa por paciente | Rumiación (D-MOD-RUM); Registro de rumiación (A-MOD-RUM); Registro de rumiación (A-MOD-RUM) +7 |
| M-SUEÑO · Insomnio | Módulo: llega apagado; se activa por paciente | Diario de sueño (A-MOD-INS); Dormir mejor (D-MOD-INS) +7; Diario de sueño (A-MOD-INS); Diario de sueño (A-MOD-INS) +7 |
| M-DBT · Regulación | Módulo: llega apagado; se activa por paciente | Habilidades para momentos de crisis (D-MOD-DBT); Registro de conductas y habilidades (A-MOD-DBT) |

## Asignaciones sueltas

- **phq9:** PHQ-9 cada 4 sesiones y si cambia el estado.
- **plan_seguridad:** Plan de seguridad si hay ideación o autolesión.
- **acercamiento:** Registro de acercamiento suelto, si hacen falta más pasos.
- **control_aniversario:** Revisión de señales antes del primer aniversario tras el alta (a mano).

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| TGI-SR+ (versión española) | Descarga gratuita en OSF; tipo de licencia y uso en software sin verificar | Papel en C0, cada 4 sesiones, alta y seguimientos, tras comprobar las condiciones de uso; cortes no diagnósticos |
| PG-13-R | Copyright; requiere permiso de Cornell; formulario en español de España no identificado | Solo con permiso y formulario identificado |
| PCL-5 | Texto oficial pendiente | Papel o Trazo cuando esté el texto oficial, si la muerte fue traumática |
| WSAS | Permiso pendiente | Papel solo con permiso |
| ICG/IDC | Licencia sin verificar | No se usa |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| D-DUE-01 | Cuando el duelo no afloja: qué pasa y cómo vamos a trabajar | Documento | — |
| A-DUE-OBJ | Lo que quiero para mi vida | App (ficha) | objetivo, senal, primer_paso, apoyo, otro |
| A-DUE-FECHAS | Mis fechas señaladas | App (entradas) | fecha, que_es, que_hare, con_quien, si_se_complica |
| D-DUE-02 | Contar lo que pasó y acercarte a lo que evitas | Documento | — |
| A-DUE-ACER | Acercarme a lo que evito | App (entradas) | fecha, paso, temia, antes, despues, pare, aprendi |
| A-DUE-REC | Recuerdos de quien he perdido | App (ficha) | como_era, echo_de_menos, momentos, dificil, pendiente, se_queda |
| D-DUE-03 | La culpa, lo que quedó pendiente y la vida que sigue | Documento | — |
| A-MOD-PENS | Registro de pensamientos | App (entradas) | situacion, emocion, intensidad, pensamiento, credibilidad, conducta, alternativa, credibilidad_tras, intensidad_tras |
| A-MOD-EXP | Experimento conductual | App (entradas) | prediccion, credibilidad, experimento, lo_hice, que_paso, que_aprendo, credibilidad_tras |
| A-COM-08 | Mi paso de la semana | App (entradas) | objetivo, paso, hecho, que_paso, dificultad |
| A-DUE-PLAN | Mi plan para seguir | App (ficha) | me_ha_servido, sigo_haciendo, fechas, senales, personas, siguiente |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| A-DUE-DIA | Mi diario del duelo | App (entradas) | fecha, intensidad, mas_duro, mas_llevadero, paso, pensamientos |
| A-DUE-ESC | Escuchar la grabación | App (entradas) | fecha, antes, maximo, despues, entera, note, despues_hice, como_quede |
| D-DUE-FAM | Para quien acompaña a una persona en duelo | Documento | — |
| D-MOD-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer | Documento | — |
| A-MOD-EMDR | Entre sesiones de EMDR | App (entradas) | fecha, intrusiones, malestar, suenos, que_noto, desbordado, pensar_hacerme_dano |
| D-MOD-ACT | El ciclo del ánimo bajo: por qué empezamos por lo que haces | Documento | — |
| A-MOD-ACT | Registro de actividad y ánimo | App (entradas) | fecha, franja, actividad, placer, dominio, animo, evitada, ejercicio_minutos |
| A-MOD-PLAN | Plan y registro de la semana | App (entradas) | actividad, area, dia, hora, hecha, placer, dominio, que_lo_impidio |
| D-MOD-EE | Hacer lo que importa aunque haya malestar | Documento | — |
| A-MOD-EE | Hacer lo que importa, con el malestar | App (entradas) | valor, accion, disposicion, malestar, la_hice, que_aprendi |
| D-MOD-AC | La voz crítica y la voz que cuida | Documento | — |
| A-MOD-AC | Responder como a un amigo | App (entradas) | situacion, lo_que_me_dije, como_me_senti, lo_que_diria_a_un_amigo, tarea_bloqueada, tarea_hecha, interferencia |
| D-MOD-RUM | Del «¿por qué?» al «¿qué hago ahora?» | Documento | — |
| A-MOD-RUM | Registro de rumiación o preocupación | App (entradas) | fecha, minutos, disparador, tema, tipo_pregunta, paso_concreto, lo_corte |
| A-MOD-INS | Diario de sueño | App (entradas) | fecha, hora_acostarse, minutos_dormirse, despertares, minutos_despierto, hora_levantarse, minutos_en_cama, minutos_dormido, calidad, siesta_minutos, somnolencia, adormilado_riesgo, farmaco_alcohol |
| D-MOD-INS | Pautas para la cama y el sueño | Documento | — |
| D-MOD-DBT | Habilidades para los momentos de crisis | Documento | — |
| A-MOD-DBT | Registro de conductas y habilidades | App (entradas) | fecha, emocion, intensidad, impulso, conductas, ideacion, habilidad, me_ayudo |
