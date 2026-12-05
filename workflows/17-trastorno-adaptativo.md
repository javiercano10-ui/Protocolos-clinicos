# Workflow del paciente · Trastorno adaptativo

Versión 1.1 · Protocolo: `protocolos/17-trastorno-adaptativo.md` · Archivo generado desde `17-trastorno-adaptativo.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Un solo workflow en Trazo. Tratamiento breve: secuencia principal con inicio, tres fases que se solapan, cierre y seguimiento; el registro semanal va en paralelo e incluye las dos preguntas propias (preocupación e interferencia), la actividad de rol y el paso de la semana. El primer paso se pide ya en la fase 1. Menos es más: una tarea nueva por semana. M-LAB prepara la vuelta en terapia; no autoriza trabajar durante la baja, que gestiona quien sea competente. No se usa como adaptación ante un peligro actual. Limitación de Trazo: las fases avanzan al completar, así que el solapamiento clínico lo lleva el terapeuta en sesión; el seguimiento espera a que el paciente complete cada control. M-MED es coordinación en sesión, sin pieza.

## Workflow único: «Plan de trabajo 17» (nombre visible para el paciente, sin el diagnóstico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo vamos a trabajar (D-COM-01); PHQ-9; GAD-7; Antes de empezar: tu historia en breve (A-COM-07) |
| Fase 1 · Entender y recuperar estructura | Secuencia principal (al completar el anterior) | Cuando algo te desborda (D-ADA-01); Mi primer paso (A-COM-08) |
| Fase 2 · Ordenar problemas y elegir | Secuencia principal (al completar el anterior) | Ordenar los problemas (D-ADA-02); Mi lista de problemas (A-ADA-PROB); Resolver un problema paso a paso (A-MOD-PROB) +7 |
| Fase 3 · Hacer y volver a lo mío | Secuencia principal (al completar el anterior) | Pasar a la acción (D-ADA-03); Mi paso de la semana (A-COM-08); Plan y registro de la semana (A-MOD-PLAN) +7; Mi paso de la semana (A-COM-08) +7; Mi paso de la semana (A-COM-08) +7 |
| Fase 4 · Cierre | Secuencia principal (al completar el anterior) | Mi plan para la próxima vez (A-ADA-PLAN) |
| Seguimiento 3 meses | Secuencia principal (al completar el anterior) | Después del alta (D-COM-04); PHQ-9 · 1 mes +30; GAD-7 · 1 mes; Revisión de señales · 1 mes (A-COM-05); PHQ-9 · 3 meses +60; GAD-7 · 3 meses; Revisión de señales · 3 meses (A-COM-05) |
| Mi semana (10 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi semana · 1 (A-ADA-SEM); Mi semana · 2 (A-ADA-SEM) +7; Mi semana · 3 (A-ADA-SEM) +7; Mi semana · 4 (A-ADA-SEM) +7; Mi semana · 5 (A-ADA-SEM) +7; Mi semana · 6 (A-ADA-SEM) +7; Mi semana · 7 (A-ADA-SEM) +7; Mi semana · 8 (A-ADA-SEM) +7; Mi semana · 9 (A-ADA-SEM) +7; Mi semana · 10 (A-ADA-SEM) +7 |
| M-LAB · Trabajo y baja | Módulo: llega apagado; se activa por paciente | El trabajo y la baja (D-ADA-LAB); Mi plan de vuelta al trabajo (A-BRN-RTW) +7 |
| M-ACT · Lo que no se puede cambiar | Módulo: llega apagado; se activa por paciente | Hacer lo que importa aunque haya malestar (D-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE) +7 |
| M-RUM · Rumiación y preocupación | Módulo: llega apagado; se activa por paciente | Rumiación (D-MOD-RUM); Registro de rumiación o preocupación (A-MOD-RUM); Registro de rumiación o preocupación (A-MOD-RUM) +7 |
| M-SUEÑO · Insomnio | Módulo: llega apagado; se activa por paciente | Diario de sueño (A-MOD-INS); Dormir mejor (D-MOD-INS) +7; Diario de sueño (A-MOD-INS); Diario de sueño (A-MOD-INS) +7 |
| M-AUTOC · Autocompasión | Módulo: llega apagado; se activa por paciente | Autocrítica y autocompasión (D-MOD-AC); Responder como a un amigo (A-MOD-AC); Responder como a un amigo (A-MOD-AC) +7 |
| M-EXP · Evitación | Módulo: llega apagado; se activa por paciente | Análisis de la evitación (A-MOD-EVIT); Experimento conductual (A-MOD-EXP) +7; Experimento conductual (A-MOD-EXP) +7 |
| M-DBT · Regulación | Módulo: llega apagado; se activa por paciente | Habilidades para los momentos de crisis (D-MOD-DBT); Registro de conductas y habilidades (A-MOD-DBT) |
| M-EMDR · Entre sesiones | Módulo: llega apagado; se activa por paciente | Entre sesiones de EMDR (D-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR) +7 |

## Asignaciones sueltas

- **phq9_gad7:** PHQ-9 (y GAD-7) cada 2 sesiones y si cambia el estado.
- **gad7:** GAD-7 cada 2 sesiones.
- **plan_seguridad:** Plan de seguridad si hay ideación o autolesión.
- **paso:** Paso de la semana suelto, si hacen falta más.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| ADNM-20 (versión española) | Sin licencia explícita; permiso de los autores pendiente; ventana del formulario español por aclarar | Papel en C0, revisión y alta, solo con permiso; cortes no diagnósticos |
| IADQ | Sus autores piden no usarlo en evaluación clínica sin validar con entrevista | No se usa |
| PSS, WSAS, DASS-21 | Condiciones de uso o permisos sin verificar | No se usan |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| D-ADA-01 | Cuando algo te desborda: qué pasa y cómo vamos a trabajar | Documento | — |
| A-COM-08 | Mi paso de la semana | App (entradas) | objetivo, paso, hecho, que_paso, dificultad |
| D-ADA-02 | Ordenar los problemas: lo que puedes cambiar y lo que no | Documento | — |
| A-ADA-PROB | Mi lista de problemas | App (entradas) | problema, depende, peso, quiero, primer_paso, ayuda |
| A-MOD-PROB | Resolver un problema paso a paso | App (entradas) | problema, objetivo, opciones, pros_contras, elegida, plan, lo_hice, resultado |
| D-ADA-03 | Pasar a la acción y volver a tus cosas | Documento | — |
| A-MOD-PLAN | Plan y registro de la semana | App (entradas) | actividad, area, dia, hora, hecha, placer, dominio, que_lo_impidio |
| A-ADA-PLAN | Mi plan para la próxima vez | App (ficha) | me_ha_servido, senales, estructura, primer_paso, personas, cuando_pedir_sesion |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| A-ADA-SEM | Mi semana | App (entradas) | fecha, preocupacion, interferencia, rol, paso, que_paso, sueno, pensamientos |
| D-ADA-LAB | El trabajo y la baja: qué puedo hacer yo y qué decide tu médico | Documento | — |
| A-BRN-RTW | Mi plan de vuelta al trabajo | App (ficha) | objetivo, por_que, escalon_1, escalon_2, escalon_3, subir, parar, barreras, adaptaciones, conversacion, apoyos, confianza |
| D-MOD-EE | Hacer lo que importa aunque haya malestar | Documento | — |
| A-MOD-EE | Hacer lo que importa, con el malestar | App (entradas) | valor, accion, disposicion, malestar, la_hice, que_aprendi |
| D-MOD-RUM | Del «¿por qué?» al «¿qué hago ahora?» | Documento | — |
| A-MOD-RUM | Registro de rumiación o preocupación | App (entradas) | fecha, minutos, disparador, tema, tipo_pregunta, paso_concreto, lo_corte |
| A-MOD-INS | Diario de sueño | App (entradas) | fecha, hora_acostarse, minutos_dormirse, despertares, minutos_despierto, hora_levantarse, minutos_en_cama, minutos_dormido, calidad, siesta_minutos, somnolencia, adormilado_riesgo, farmaco_alcohol |
| D-MOD-INS | Pautas para la cama y el sueño | Documento | — |
| D-MOD-AC | La voz crítica y la voz que cuida | Documento | — |
| A-MOD-AC | Responder como a un amigo | App (entradas) | situacion, lo_que_me_dije, como_me_senti, lo_que_diria_a_un_amigo, tarea_bloqueada, tarea_hecha, interferencia |
| A-MOD-EVIT | Análisis de la evitación | App (entradas) | situacion, que_hice, alivio, coste, alternativa, la_probe |
| A-MOD-EXP | Experimento conductual | App (entradas) | prediccion, credibilidad, experimento, lo_hice, que_paso, que_aprendo, credibilidad_tras |
| D-MOD-DBT | Habilidades para los momentos de crisis | Documento | — |
| A-MOD-DBT | Registro de conductas y habilidades | App (entradas) | fecha, emocion, intensidad, impulso, conductas, ideacion, habilidad, me_ayudo |
| D-MOD-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer | Documento | — |
| A-MOD-EMDR | Entre sesiones de EMDR | App (entradas) | fecha, intrusiones, malestar, suenos, que_noto, desbordado, pensar_hacerme_dano |
