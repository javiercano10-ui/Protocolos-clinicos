# Workflow del paciente · Trastorno de pesadillas

Versión 1.1 · Protocolo: `protocolos/28-pesadillas.md` · Archivo generado desde `28-pesadillas.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Un solo workflow en Trazo. Secuencia principal (fase 0, preparar y cambiar el sueño, ampliar, mantener y seguimiento a 3 y 6 meses) con la hoja semanal en paralelo 8 semanas. Ninguna pieza nombra el diagnóstico: se habla de «pesadillas». Regla única ante una señal de otro trastorno del sueño (auditoría #48, H01): con una señal de nivel 1 (movimientos o caídas dormido, episodios iguales, despertar confuso, somnolencia que compromete la conducción, sospecha de narcolepsia) no se activa «Cambiar el sueño» hasta la valoración; con una de nivel 2 (ronquido con pausas sin somnolencia de riesgo y pesadillas claras) se deriva y la técnica puede ir en paralelo. Las fases 1 y 2 van en un mismo bloque (H08). El modelo de consentimiento (D-PES-CONS) se lee en el portal y se firma en consulta (H12). Pregunta directa de riesgo en todas las sesiones; el PHQ-9 se rellena en sesión siempre que se pueda (H10). No se ofrece la exposición en imaginación como variante (H05). Frontera con el protocolo de TEPT: no se asigna este workflow mientras esté activo su bloque M-PES; nunca los dos a la vez (H06). M-INS solo si el insomnio persiste en la revisión, sin restricción estricta del tiempo en cama (H04). M-MED es seguridad y coordinación: no espera por el límite de dos módulos. M-PAN se hace en sesión, sin pieza. No se usa IFS ni lenguaje de partes. Mandan las revisiones del protocolo sobre el catálogo: sin cortes, cambio fiable, remisión ni escalada automática. No hay alertas asistenciales activas. Limitación de Trazo: las fases avanzan al completar, así que una tarea sin completar no debe frenar la decisión clínica de avanzar; el seguimiento cuenta desde el alta.

## Workflow único: «Plan de trabajo 28» (nombre visible para el paciente, sin el diagnóstico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo funcionan las tareas entre sesiones (D-COM-01); Cómo vamos a trabajar (D-PES-01); Cuándo pedir ayuda sin esperar (D-PES-SEG); Consentimiento informado para este tratamiento (D-PES-CONS); PHQ-9; GAD-7 |
| Fase 1-2 · Cambiar el sueño | Secuencia principal (al completar el anterior) | Cambiar el sueño: los cuatro pasos (D-PES-02); Mi sueño, con otro guion (A-PES-GUION) |
| Fase 3 · Otra pesadilla, por tu cuenta | Secuencia principal (al completar el anterior) | Mi sueño, con otro guion (A-PES-GUION) |
| Fase 4 · Mantener | Secuencia principal (al completar el anterior) | Mantener lo conseguido (D-PES-03); Mi plan para mantenerme (A-PES-PLAN); PHQ-9; GAD-7 |
| Seguimiento 6 meses | Secuencia principal (al completar el anterior) | Tu seguimiento: qué recibirás y cuándo (D-COM-04); Mi semana (A-PES-SEM) +90; Revisión de mis señales de aviso (A-COM-05); Mi semana (A-PES-SEM) +90; Revisión de mis señales de aviso (A-COM-05) |
| Mi semana (8 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi semana (A-PES-SEM); Mi semana (A-PES-SEM) +7; Mi semana (A-PES-SEM) +7; Mi semana (A-PES-SEM) +7; Mi semana (A-PES-SEM) +7; Mi semana (A-PES-SEM) +7; Mi semana (A-PES-SEM) +7; Mi semana (A-PES-SEM) +7 |
| M-MED · Coordinación médica | Módulo: llega apagado; se activa por paciente | Preparar mi cita médica (A-SOM-MED) |
| M-INS · Sueño | Módulo: llega apagado; se activa por paciente | Pautas para la cama y el sueño (D-MOD-INS); Diario de sueño (A-MOD-INS); Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1 |
| M-DEP · Ánimo bajo | Módulo: llega apagado; se activa por paciente | El ciclo del ánimo bajo: por qué empezamos por lo que haces (D-MOD-ACT); Plan y registro de la semana (A-MOD-PLAN); Plan y registro de la semana (A-MOD-PLAN) +7 |
| M-CONS · Alcohol y pastillas | Módulo: llega apagado; se activa por paciente | Alcohol, pastillas y sueños (D-PES-CONSU) |
| M-PAR · Quien duerme al lado | Módulo: llega apagado; se activa por paciente | Para quien duerme al lado (D-PES-PAR) |

## Asignaciones sueltas

- **plan_seguridad:** Plan de seguridad si hay ideación o autolesión (circuito común).
- **pcl5:** PCL-5 solo con sospecha de TEPT, según el protocolo de TEPT.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| Firma del consentimiento | Se comprueba la comprensión en persona | En consulta, con copia para el paciente |
| Carta al médico de familia y a la unidad del sueño | Coordinación con consentimiento | La escribe el terapeuta con las señales concretas |
| NDI, NDQ, NFQ, DDNSI, NSI, TRNS, PSQI-A, ISI, WSAS | Licencia sin verificar, permiso digital sin acreditar o sin validación española peninsular localizada | No se usan |
| M-PAN (pánico nocturno) | Componentes elegidos uno a uno | En sesión, sin pieza |
| Práctica de imágenes agradables | Se comprueba en directo si puede formar imágenes | En sesión |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| D-PES-01 | Cómo vamos a trabajar | Documento | — |
| D-PES-SEG | Cuándo pedir ayuda sin esperar | Documento | — |
| D-PES-CONS | Consentimiento informado para este tratamiento | Documento | — |
| D-PES-02 | Cambiar el sueño: los cuatro pasos | Documento | — |
| A-PES-GUION | Mi sueño, con otro guion | App (entradas) | fecha, original, cambio, nueva, cuando, tolerable |
| D-PES-03 | Mantener lo conseguido | Documento | — |
| A-PES-PLAN | Mi plan para mantenerme | App (ficha) | pasos, me_sirve, mantener, vuelven, medico, sesion |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-PES-SEM | Mi semana | App (entradas) | fecha, noches, numero, malestar, dia, sueno, practica, nuevo, volante, pensamientos |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| A-SOM-MED | Preparar mi cita médica | App (entradas) | fecha, con, contar, tomo, preguntas, dijeron, siguiente |
| D-MOD-INS | Pautas para la cama y el sueño | Documento | — |
| A-MOD-INS | Diario de sueño | App (entradas) | fecha, hora_acostarse, minutos_dormirse, despertares, minutos_despierto, hora_levantarse, minutos_en_cama, minutos_dormido, calidad, siesta_minutos, somnolencia, adormilado_riesgo, farmaco_alcohol |
| D-MOD-ACT | El ciclo del ánimo bajo: por qué empezamos por lo que haces | Documento | — |
| A-MOD-PLAN | Plan y registro de la semana | App (entradas) | actividad, area, dia, hora, hecha, placer, dominio, que_lo_impidio |
| D-PES-CONSU | Alcohol, pastillas y sueños | Documento | — |
| D-PES-PAR | Para quien duerme al lado | Documento | — |
