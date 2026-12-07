# Workflow del paciente · Despersonalización / desrealización

Versión 1.1 · Protocolo: `protocolos/26-despersonalizacion-desrealizacion.md` · Archivo generado desde `26-despersonalizacion-desrealizacion.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Un solo workflow en Trazo. Secuencia principal (inicio, tres fases y seguimiento de 12 meses) con la hoja semanal en paralelo 16 semanas. Diagnóstico sensible: ninguna pieza de la secuencia principal, de la hoja en paralelo ni del seguimiento nombra el diagnóstico; el documento que lo nombra va en M-DX, que se activa después de hablarlo en sesión. Antes de asignar se anotan el estado diagnóstico, el juicio de realidad, el consumo, el riesgo y la valoración médica; con una señal de seguridad abierta solo se da apoyo y psicoeducación, sin ejercicios que interfieran (auditoría #45, H07). Conducción: D-DPR-SEG separa la sensación con el control conservado del episodio que quita atención o control; en el segundo caso no se conduce hasta la valoración médica y conducir no se usa como exposición (H02). Revisión: objetivos y tolerabilidad cada sesión, decisión estructurada cada cuatro o antes; la sesión 8 no es una espera (H03). Registros: A-DPR-SEM usa siempre siete días, intensidad media y minutos al día; una semana sin apunte es «sin dato» y la cobertura queda a la vista; si los apuntes aumentan la vigilancia, se espacian o se dejan (H05). DES-B: solo con un formulario identificado y adecuado en castellano; va como asignación suelta, no en la secuencia (H04). Módulos: al activar se anotan diana, componente, tiempo, revisión y salida; de pánico no se trasladan la provocación de sensaciones ni la mirada fija; M-RUM y M-EMO se retiran si solo repiten el núcleo (H06). M-MED y M-CONS son seguridad y coordinación: no esperan por el límite de dos módulos. M-PAN se hace en sesión, sin pieza. Mandan los checkpoints del protocolo sobre el catálogo: sin cortes, cambio fiable, remisión ni escalada automática. No hay alertas asistenciales activas. Limitación de Trazo: las fases avanzan al completar, así que una tarea sin completar no debe frenar la decisión clínica de avanzar; el seguimiento cuenta desde el alta y espera a que se complete cada control.

## Workflow único: «Protocolo · Despersonalización / desrealización» (ese nombre solo lo ve el clínico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo funcionan las tareas entre sesiones (D-COM-01); PHQ-9; GAD-7; Antes de empezar: tu historia en breve (A-COM-07) |
| Fase 1 · Entender lo que pasa | Secuencia principal (al completar el anterior) | Cómo vamos a trabajar (D-DPR-01); Cuándo consultar al médico, y conducir (D-DPR-SEG); Diario breve (A-DPR-DIA); Diario breve (A-DPR-DIA) +1; Diario breve (A-DPR-DIA) +1; Diario breve (A-DPR-DIA) +1; Diario breve (A-DPR-DIA) +1; Diario breve (A-DPR-DIA) +1; Diario breve (A-DPR-DIA) +1; Qué me pasa y qué hace que siga (A-DPR-MAPA) +1; Lo que el problema me quitó (A-COM-VAL) |
| Fase 2 · Cambiar lo que lo mantiene | Secuencia principal (al completar el anterior) | Lo que hace que siga, y cómo cambiarlo (D-DPR-02); Experimento conductual (A-MOD-EXP); Comprobar y buscar menos (A-DPR-COMP) +7; Volver a lo que estaba haciendo (D-DPR-PRES) +7; Volver a lo que evito (A-DPR-VUELTA); Volver a lo que evito (A-DPR-VUELTA) +7; Experimento conductual (A-MOD-EXP) +7; Volver a lo que evito (A-DPR-VUELTA) +7 |
| Fase 3 · Mantener | Secuencia principal (al completar el anterior) | Mantener lo conseguido (D-DPR-03); Mi plan para mantenerme (A-DPR-PLAN) |
| Seguimiento 12 meses | Secuencia principal (al completar el anterior) | Tu seguimiento: qué recibirás y cuándo (D-COM-04); Mi semana (A-DPR-SEM) +90; Revisión de mis señales de aviso (A-COM-05); Mi semana (A-DPR-SEM) +90; Revisión de mis señales de aviso (A-COM-05); Mi semana (A-DPR-SEM) +180; Revisión de mis señales de aviso (A-COM-05) |
| Mi semana (16 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi semana (A-DPR-SEM); Mi semana (A-DPR-SEM) +7; Mi semana (A-DPR-SEM) +7; Mi semana (A-DPR-SEM) +7; Mi semana (A-DPR-SEM) +7; Mi semana (A-DPR-SEM) +7; Mi semana (A-DPR-SEM) +7; Mi semana (A-DPR-SEM) +7; Mi semana (A-DPR-SEM) +7; Mi semana (A-DPR-SEM) +7; Mi semana (A-DPR-SEM) +7; Mi semana (A-DPR-SEM) +7; Mi semana (A-DPR-SEM) +7; Mi semana (A-DPR-SEM) +7; Mi semana (A-DPR-SEM) +7; Mi semana (A-DPR-SEM) +7 |
| M-DX · El nombre de lo que te pasa | Módulo: llega apagado; se activa por paciente | El nombre de lo que te pasa (D-DPR-DX) |
| M-MED · Coordinación médica y psiquiátrica | Módulo: llega apagado; se activa por paciente | Preparar mi cita médica (A-SOM-MED) |
| M-CONS · Sustancias | Módulo: llega apagado; se activa por paciente | Cannabis, alcohol y otras sustancias (D-DPR-CONS); Sustancias y cómo me encuentro (A-DPR-CONS); Sustancias y cómo me encuentro (A-DPR-CONS) +7; Sustancias y cómo me encuentro (A-DPR-CONS) +7; Sustancias y cómo me encuentro (A-DPR-CONS) +7 |
| M-DEP · Ánimo bajo | Módulo: llega apagado; se activa por paciente | El ciclo del ánimo bajo: por qué empezamos por lo que haces (D-MOD-ACT); Plan y registro de la semana (A-MOD-PLAN); Plan y registro de la semana (A-MOD-PLAN) +7 |
| M-RUM · Rumiación y dudas | Módulo: llega apagado; se activa por paciente | Del «¿por qué?» al «¿qué hago ahora?» (D-MOD-RUM); Registro de rumiación o preocupación (A-MOD-RUM); Registro de rumiación o preocupación (A-MOD-RUM) +7 |
| M-SUE · Sueño | Módulo: llega apagado; se activa por paciente | Pautas para la cama y el sueño (D-MOD-INS); Diario de sueño (A-MOD-INS); Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1 |
| M-EMO · Apagamiento emocional | Módulo: llega apagado; se activa por paciente | La voz crítica y la voz que cuida (D-MOD-AC); Responder como a un amigo (A-MOD-AC); Saborear y notar lo bueno (A-MOD-ANH) +7 |
| M-EMDR · Trauma | Módulo: llega apagado; se activa por paciente | Entre sesiones de EMDR: qué es normal y qué hacer (D-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR) +7 |
| M-FAM · Familia o pareja | Módulo: llega apagado; se activa por paciente | Para quien convive: cómo ayudar (D-DPR-FAM); Nuestros acuerdos en casa (A-SOM-FAM) +7 |

## Asignaciones sueltas

- **plan_seguridad:** Plan de seguridad si hay ideación o autolesión.
- **phq9:** PHQ-9 cada cuatro sesiones y al alta. No mide este cuadro.
- **gad7:** GAD-7 cada cuatro sesiones y al alta. No mide este cuadro.
- **desb:** DES-B—Modified solo si hay un formulario identificado y adecuado en castellano. 8 ítems, siete días; total 0 a 32 y media; prorrateo oficial con uno o dos en blanco; no se calcula con tres o más. Complemento descriptivo.
- **experimento:** Experimento conductual adicional (predicción, tarea, resultado, aprendizaje).
- **pensamientos:** Registro de pensamientos, si ayuda al bloque de interpretaciones.
- **pcl5:** PCL-5 solo con M-EMDR, según el protocolo de TEPT. Anotar archivo, idioma y periodo.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| CDS (escala de Cambridge) | Sin licencia publicada; versión española previa solicitud a los autores; validada sin casos del trastorno primario | Opcional, solo con permiso; privada si se obtiene |
| WSAS, CDS-2, DES-II | Permiso sin acreditar, sin validación española o licencia no verificada | No se usan; el funcionamiento se sigue con objetivos de vida |
| M-PAN | Componentes de pánico elegidos uno a uno, sin batería de provocación ni mirada fija | En sesión, sin pieza |
| Hoja semanal y diario en papel | Alternativa si el paciente no usa el portal | Mismos campos que A-DPR-SEM y A-DPR-DIA |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| D-DPR-01 | Cómo vamos a trabajar | Documento | — |
| D-DPR-SEG | Cuándo consultar al médico, y conducir | Documento | — |
| A-DPR-DIA | Diario breve | App (entradas) | fecha, mas, pense, hice, menos, media, pendiente |
| A-DPR-MAPA | Qué me pasa y qué hace que siga | App (ficha) | que, empezo, temo, sube, baja, compruebo, busco, dejado, animo, recuperar |
| A-COM-VAL | Lo que el problema me quitó | App (ficha) | relaciones, trabajo_estudios, ocio, autonomia, primer_paso |
| D-DPR-02 | Lo que hace que siga, y cómo cambiarlo | Documento | — |
| A-MOD-EXP | Experimento conductual | App (entradas) | prediccion, credibilidad, experimento, lo_hice, que_paso, que_aprendo, credibilidad_tras |
| A-DPR-COMP | Comprobar y buscar menos | App (ficha) | lista, primera, cuanto, lugar, creo, paso, entorno |
| D-DPR-PRES | Volver a lo que estaba haciendo | Documento | — |
| A-DPR-VUELTA | Volver a lo que evito | App (entradas) | fecha, paso, prediccion, creo, hecho, resultado, aprendo, siguiente |
| D-DPR-03 | Mantener lo conseguido | Documento | — |
| A-DPR-PLAN | Mi plan para mantenerme | App (ficha) | me_sirve, mantener, senales, repunte, me_digo, medico, sesion |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-DPR-SEM | Mi semana | App (entradas) | fecha, conocidos, intensidad, interferencia, comprobar, buscar, evitado, retomado, objetivo, registro, nuevo, control, pensamientos |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| D-DPR-DX | El nombre de lo que te pasa | Documento | — |
| A-SOM-MED | Preparar mi cita médica | App (entradas) | fecha, con, contar, tomo, preguntas, dijeron, siguiente |
| D-DPR-CONS | Cannabis, alcohol y otras sustancias | Documento | — |
| A-DPR-CONS | Sustancias y cómo me encuentro | App (entradas) | fecha, dias, alcohol, que, despues, acuerdo, dificil |
| D-MOD-ACT | El ciclo del ánimo bajo: por qué empezamos por lo que haces | Documento | — |
| A-MOD-PLAN | Plan y registro de la semana | App (entradas) | actividad, area, dia, hora, hecha, placer, dominio, que_lo_impidio |
| D-MOD-RUM | Del «¿por qué?» al «¿qué hago ahora?» | Documento | — |
| A-MOD-RUM | Registro de rumiación o preocupación | App (entradas) | fecha, minutos, disparador, tema, tipo_pregunta, paso_concreto, lo_corte |
| D-MOD-INS | Pautas para la cama y el sueño | Documento | — |
| A-MOD-INS | Diario de sueño | App (entradas) | fecha, hora_acostarse, minutos_dormirse, despertares, minutos_despierto, hora_levantarse, minutos_en_cama, minutos_dormido, calidad, siesta_minutos, somnolencia, adormilado_riesgo, farmaco_alcohol |
| D-MOD-AC | La voz crítica y la voz que cuida | Documento | — |
| A-MOD-AC | Responder como a un amigo | App (entradas) | situacion, lo_que_me_dije, como_me_senti, lo_que_diria_a_un_amigo, tarea_bloqueada, tarea_hecha, interferencia |
| A-MOD-ANH | Saborear y notar lo bueno | App (entradas) | fecha, momento, como_lo_saboree, placer, gratitud, gesto |
| D-MOD-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer | Documento | — |
| A-MOD-EMDR | Entre sesiones de EMDR | App (entradas) | fecha, intrusiones, malestar, suenos, que_noto, desbordado, pensar_hacerme_dano |
| D-DPR-FAM | Para quien convive: cómo ayudar | Documento | — |
| A-SOM-FAM | Nuestros acuerdos en casa | App (ficha) | ayuda, no_ayuda, tareas, tranquilizar, cuidador, revisar |
