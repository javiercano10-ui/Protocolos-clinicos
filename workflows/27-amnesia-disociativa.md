# Workflow del paciente · Amnesia disociativa

Versión 1.1 · Protocolo: `protocolos/27-amnesia-disociativa.md` · Archivo generado desde `27-amnesia-disociativa.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Un solo workflow en Trazo. Secuencia principal (fase 0, cuatro fases y seguimiento de 6 meses) con la hoja semanal en paralelo 12 semanas. Diagnóstico sensible: ninguna pieza de la secuencia principal, de la hoja en paralelo ni del seguimiento nombra el diagnóstico; lo nombra solo D-AMN-DX (bloque M-EXP), que se activa después de hablarlo en sesión. No se asigna con una fuga en curso. Regla única de la valoración médica (auditoría #47, H01): con una señal abierta, solo apoyo y seguridad; con la valoración en marcha y sin señales, fases 0, 1 y 2; solo con la valoración hecha, fase 3, M-REAP y M-TRAUMA. El plan para un recuerdo que vuelve de golpe se entrega en la fase 0 (H02). Las piezas no piden al paciente que escriba lo que recuerda: el registro inicial fechado y el mapa de lagunas los lleva el terapeuta en sus notas, y A-AMN-CLAVE solo recoge qué clave, quién la eligió, con quién, qué pasó y la fuente (H04, H09). El consentimiento específico (D-AMN-CONS) se lee en el portal y se firma en consulta; se renueva antes de la fase 3, de M-TRAUMA, de M-REAP y si aparece un proceso (H06). No se usa IFS ni lenguaje de partes (H08). La hoja semanal no pregunta por recuerdos nuevos; el campo de ratos perdidos solo se rellena si se ha acordado (H09). La DES-B no se administra (H10). Con un proceso judicial posible: M-LEGAL desde el inicio y asesoría jurídica antes de M-REAP o M-FAM (H04, H11). Ruta breve tras una fuga resuelta: fase 0, fase 1, M-VUELTA y fase 4 (H12). M-MED y M-LEGAL son seguridad y coordinación: no esperan por el límite de dos módulos. M-PAN se hace en sesión, sin pieza. Mandan las revisiones del protocolo sobre el catálogo: sin cortes, cambio fiable, remisión ni escalada automática. No hay alertas asistenciales activas. Limitación de Trazo: las fases avanzan al completar, así que una tarea sin completar no debe frenar la decisión clínica de avanzar; el seguimiento cuenta desde el alta y espera a que se complete cada control.

## Workflow único: «Plan de trabajo 27» (nombre visible para el paciente, sin el diagnóstico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo funcionan las tareas entre sesiones (D-COM-01); Cómo vamos a trabajar (D-AMN-01); Cuándo pedir ayuda sin esperar (D-AMN-SEG); Consentimiento informado para este tratamiento (D-AMN-CONS); Mi plan si vuelve un recuerdo de golpe (A-AMN-AVISO); PHQ-9; GAD-7 |
| Fase 1 · Mi vida ahora | Secuencia principal (al completar el anterior) | Mi vida ahora (A-AMN-VIDA) |
| Fase 2 · Poner suelo | Secuencia principal (al completar el anterior) | Poner suelo: rutina, emociones y lo que te aprieta (D-AMN-02); Resolver un problema paso a paso (A-MOD-PROB); Mi paso de la semana (A-COM-08) +7; Resolver un problema paso a paso (A-MOD-PROB) +7; Mi paso de la semana (A-COM-08) +7 |
| Fase 3 · La memoria, sin forzar | Secuencia principal (al completar el anterior) | La memoria, sin forzar (D-AMN-03); Registro de claves (A-AMN-CLAVE); Registro de claves (A-AMN-CLAVE) +7; Registro de claves (A-AMN-CLAVE) +7 |
| Fase 4 · Mantener | Secuencia principal (al completar el anterior) | Mantener lo conseguido (D-AMN-04); Mi plan para mantenerme (A-AMN-PLAN) |
| Seguimiento 6 meses | Secuencia principal (al completar el anterior) | Tu seguimiento: qué recibirás y cuándo (D-COM-04); Mi semana (A-AMN-SEM) +30; Revisión de mis señales de aviso (A-COM-05); Mi semana (A-AMN-SEM) +60; Revisión de mis señales de aviso (A-COM-05); Mi semana (A-AMN-SEM) +90; Revisión de mis señales de aviso (A-COM-05) |
| Mi semana (12 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi semana (A-AMN-SEM); Mi semana (A-AMN-SEM) +7; Mi semana (A-AMN-SEM) +7; Mi semana (A-AMN-SEM) +7; Mi semana (A-AMN-SEM) +7; Mi semana (A-AMN-SEM) +7; Mi semana (A-AMN-SEM) +7; Mi semana (A-AMN-SEM) +7; Mi semana (A-AMN-SEM) +7; Mi semana (A-AMN-SEM) +7; Mi semana (A-AMN-SEM) +7; Mi semana (A-AMN-SEM) +7 |
| M-EXP · El nombre y la explicación, por escrito | Módulo: llega apagado; se activa por paciente | El nombre de lo que te pasa (D-AMN-DX) |
| M-VUELTA · La vuelta tras una ausencia | Módulo: llega apagado; se activa por paciente | La vuelta (A-AMN-VUELTA) |
| M-MED · Coordinación médica | Módulo: llega apagado; se activa por paciente | Preparar mi cita médica (A-SOM-MED) |
| M-LEGAL · Si hay un proceso judicial | Módulo: llega apagado; se activa por paciente | Si hay o puede haber un proceso judicial (D-AMN-LEGAL) |
| M-TRAUMA · Trabajo con un recuerdo doloroso | Módulo: llega apagado; se activa por paciente | Entre sesiones de EMDR: qué es normal y qué hacer (D-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR) +7 |
| M-REAP · Volver a aprender mi historia | Módulo: llega apagado; se activa por paciente | Volver a aprender tu historia (D-AMN-REAP); Mi historia, por fuentes (A-AMN-BIO); Mi historia, por fuentes (A-AMN-BIO) +7; Mi historia, por fuentes (A-AMN-BIO) +7 |
| M-DEP · Ánimo bajo | Módulo: llega apagado; se activa por paciente | El ciclo del ánimo bajo: por qué empezamos por lo que haces (D-MOD-ACT); Plan y registro de la semana (A-MOD-PLAN); Plan y registro de la semana (A-MOD-PLAN) +7 |
| M-SUE · Sueño | Módulo: llega apagado; se activa por paciente | Pautas para la cama y el sueño (D-MOD-INS); Diario de sueño (A-MOD-INS); Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1 |
| M-CONS · Alcohol y pastillas | Módulo: llega apagado; se activa por paciente | Alcohol, pastillas y memoria (D-AMN-CONSU) |
| M-FAM · Familia o pareja | Módulo: llega apagado; se activa por paciente | Para quien acompaña: cómo ayudar (D-AMN-FAM); Nuestros acuerdos en casa (A-SOM-FAM) +7 |

## Asignaciones sueltas

- **plan_seguridad:** Plan de seguridad si hay ideación o autolesión (circuito común).
- **phq9:** PHQ-9 cada cuatro sesiones y al alta. No mide este cuadro.
- **gad7:** GAD-7 cada cuatro sesiones y al alta. No mide este cuadro.
- **pcl5:** PCL-5 solo con M-TRAUMA, según el protocolo de TEPT. Anotar archivo, idioma y periodo.
- **problema:** Resolución de un problema adicional del estresor.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| Registro inicial de lo que recuerda y mapa de lagunas | Contenido sensible y posible relevancia judicial | Notas clínicas del terapeuta, con fecha y fórmulas neutrales |
| Firma del consentimiento | Se comprueba comprensión y capacidad en persona | En consulta, con copia para el paciente |
| DES-B, DES-II, SDQ-20, MID, DIS-Q, MDI, SCID-D, DDIS, WSAS | Sin función en este protocolo, licencia sin verificar, comerciales o sin validación española independiente | No se usan |
| M-PAN y seguimiento de M-CONS | Componentes elegidos uno a uno | En sesión, sin pieza |
| Hoja semanal en papel | Alternativa si el paciente no usa el portal | Mismos campos que A-AMN-SEM |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| D-AMN-01 | Cómo vamos a trabajar | Documento | — |
| D-AMN-SEG | Cuándo pedir ayuda sin esperar | Documento | — |
| D-AMN-CONS | Consentimiento informado para este tratamiento | Documento | — |
| A-AMN-AVISO | Mi plan si vuelve un recuerdo de golpe | App (ficha) | primero, persona, otra, calma, no_hare, hoy, encima, despues |
| A-AMN-VIDA | Mi vida ahora | App (ficha) | rutina, aprieta, apoyo, objetivo1, objetivo2, objetivo3, paso, practico |
| D-AMN-02 | Poner suelo: rutina, emociones y lo que te aprieta | Documento | — |
| A-MOD-PROB | Resolver un problema paso a paso | App (entradas) | problema, objetivo, opciones, pros_contras, elegida, plan, lo_hice, resultado |
| A-COM-08 | Mi paso de la semana | App (entradas) | objetivo, paso, hecho, que_paso, dificultad |
| D-AMN-03 | La memoria, sin forzar | Documento | — |
| A-AMN-CLAVE | Registro de claves | App (entradas) | fecha, clave, tipo, eligio, con, paso, fuente, malestar |
| D-AMN-04 | Mantener lo conseguido | Documento | — |
| A-AMN-PLAN | Mi plan para mantenerme | App (ficha) | me_sirve, mantener, convivo, senales, hare, recuerdo, medico, sesion |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-AMN-SEM | Mi semana | App (entradas) | fecha, interferencia, malestar, objetivo, hecho, episodios, nuevo, control, pensamientos |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| D-AMN-DX | El nombre de lo que te pasa | Documento | — |
| A-AMN-VUELTA | La vuelta | App (ficha) | quien, dire, no_dire, pendiente, ayuda, verguenza, paso |
| A-SOM-MED | Preparar mi cita médica | App (entradas) | fecha, con, contar, tomo, preguntas, dijeron, siguiente |
| D-AMN-LEGAL | Si hay o puede haber un proceso judicial | Documento | — |
| D-MOD-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer | Documento | — |
| A-MOD-EMDR | Entre sesiones de EMDR | App (entradas) | fecha, intrusiones, malestar, suenos, que_noto, desbordado, pensar_hacerme_dano |
| D-AMN-REAP | Volver a aprender tu historia | Documento | — |
| A-AMN-BIO | Mi historia, por fuentes | App (entradas) | fecha, epoca, dato, fuente, quien, util |
| D-MOD-ACT | El ciclo del ánimo bajo: por qué empezamos por lo que haces | Documento | — |
| A-MOD-PLAN | Plan y registro de la semana | App (entradas) | actividad, area, dia, hora, hecha, placer, dominio, que_lo_impidio |
| D-MOD-INS | Pautas para la cama y el sueño | Documento | — |
| A-MOD-INS | Diario de sueño | App (entradas) | fecha, hora_acostarse, minutos_dormirse, despertares, minutos_despierto, hora_levantarse, minutos_en_cama, minutos_dormido, calidad, siesta_minutos, somnolencia, adormilado_riesgo, farmaco_alcohol |
| D-AMN-CONSU | Alcohol, pastillas y memoria | Documento | — |
| D-AMN-FAM | Para quien acompaña: cómo ayudar | Documento | — |
| A-SOM-FAM | Nuestros acuerdos en casa | App (ficha) | ayuda, no_ayuda, tareas, tranquilizar, cuidador, revisar |
