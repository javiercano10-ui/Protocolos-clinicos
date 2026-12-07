# Workflow del paciente · Trastorno de síntomas somáticos

Versión 1.1 · Protocolo: `protocolos/24-sintomas-somaticos.md` · Archivo generado desde `24-sintomas-somaticos.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Un solo workflow en Trazo. Secuencia principal con inicio, tres fases y seguimiento de 12 meses; la hoja semanal va en paralelo 16 semanas y es la medida principal. Diagnóstico sensible: con el paciente se habla de «síntomas físicos persistentes»; ninguna pieza de la secuencia principal, de la hoja en paralelo ni del seguimiento nombra el diagnóstico, y el documento que lo nombra va en el módulo M-DX, que se activa solo después de hablarlo en sesión y si el paciente lo acepta. Mandan los checkpoints del protocolo sobre el catálogo: el PHQ-15 y la hoja propia son descriptivos, sin cortes, índice de cambio, remisión ni escalada automática (auditoría #41, H02). No hay alertas asistenciales activas: los avisos de las apps son información para el paciente, no vigilancia. Malestar tras el esfuerzo: si se sospecha, se activa M-ENERG, que sustituye a la actividad pautada de la fase 2 y manda sobre las tareas de M-ACTIV, M-ACEPT y M-SUENO; en ese caso el clínico quita o adapta a mano los pasos de «Mi actividad, día a día» y no activa M-SUENO con horarios rígidos (H03). Ninguna pieza limita pedir atención médica: los síntomas nuevos, los cambios de patrón y los empeoramientos graves van al médico o a urgencias (H01). M-MED, M-ANALG y M-ENERG son seguridad y coordinación: no esperan por el límite de dos módulos. M-ANALG y M-EMDR se hacen en sesión y por coordinación, sin pieza. Limitación de Trazo: las fases avanzan al completar, así que una tarea sin completar no debe frenar la decisión clínica de avanzar (se asigna el bloque siguiente a mano); el seguimiento cuenta desde el alta y espera a que se complete cada control.

## Workflow único: «Protocolo · Trastorno de síntomas somáticos» (ese nombre solo lo ve el clínico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo funcionan las tareas entre sesiones (D-COM-01); PHQ-15; PHQ-9; GAD-7; Antes de empezar: tu historia en breve (A-COM-07) |
| Fase 1 · Entender lo que pasa | Secuencia principal (al completar el anterior) | Síntomas físicos que no se van: cómo vamos a trabajar (D-SOM-01); Qué mantiene mis síntomas (A-SOM-MAPA); Lo que el problema me quitó (A-COM-VAL) +7 |
| Fase 2 · Cambiar lo que mantiene los síntomas | Secuencia principal (al completar el anterior) | Actividad a tu medida: ni parar del todo ni todo en un día (D-SOM-02); Mi actividad, día a día (A-SOM-ACT); Mi actividad, día a día (A-SOM-ACT) +7; Revisarse, buscar y preguntar: por qué alivian solo un rato (D-SOM-03) +7; Antes de revisarme, buscar o preguntar (A-SOM-COMP); Mi actividad, día a día (A-SOM-ACT) +7; La atención y los pensamientos de alarma (D-SOM-04) +7; Experimento conductual (A-MOD-EXP); Experimento conductual (A-MOD-EXP) +7; Mi actividad, día a día (A-SOM-ACT) +7 |
| Fase 3 · Cierre | Secuencia principal (al completar el anterior) | Mantener lo conseguido: brotes y síntomas nuevos (D-SOM-05); Mi plan para los brotes (A-SOM-PLAN) |
| Seguimiento 12 meses | Secuencia principal (al completar el anterior) | Tu seguimiento: qué recibirás y cuándo (D-COM-04); Mi semana con los síntomas (A-SOM-SEM) +90; PHQ-15; Revisión de mis señales de aviso (A-COM-05); Mi semana con los síntomas (A-SOM-SEM) +90; PHQ-15; Revisión de mis señales de aviso (A-COM-05); Mi semana con los síntomas (A-SOM-SEM) +180; PHQ-15; Revisión de mis señales de aviso (A-COM-05) |
| Mi semana con los síntomas (16 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi semana con los síntomas (A-SOM-SEM); Mi semana con los síntomas (A-SOM-SEM) +7; Mi semana con los síntomas (A-SOM-SEM) +7; Mi semana con los síntomas (A-SOM-SEM) +7; Mi semana con los síntomas (A-SOM-SEM) +7; Mi semana con los síntomas (A-SOM-SEM) +7; Mi semana con los síntomas (A-SOM-SEM) +7; Mi semana con los síntomas (A-SOM-SEM) +7; Mi semana con los síntomas (A-SOM-SEM) +7; Mi semana con los síntomas (A-SOM-SEM) +7; Mi semana con los síntomas (A-SOM-SEM) +7; Mi semana con los síntomas (A-SOM-SEM) +7; Mi semana con los síntomas (A-SOM-SEM) +7; Mi semana con los síntomas (A-SOM-SEM) +7; Mi semana con los síntomas (A-SOM-SEM) +7; Mi semana con los síntomas (A-SOM-SEM) +7 |
| M-DX · Psicoeducación del diagnóstico | Módulo: llega apagado; se activa por paciente | El trastorno de síntomas somáticos: qué significa el nombre (D-SOM-DX) |
| M-MED · Coordinación médica | Módulo: llega apagado; se activa por paciente | Preparar mi cita médica (A-SOM-MED) |
| M-ENERG · Manejo de la energía | Módulo: llega apagado; se activa por paciente | Cuando el esfuerzo se paga después: cuidar la energía (D-SOM-ENERG); Mi energía, día a día (A-SOM-ENERG); Mi energía, día a día (A-SOM-ENERG) +1; Mi energía, día a día (A-SOM-ENERG) +1; Mi energía, día a día (A-SOM-ENERG) +1; Mi energía, día a día (A-SOM-ENERG) +1; Mi energía, día a día (A-SOM-ENERG) +1; Mi energía, día a día (A-SOM-ENERG) +1 |
| M-SALUD · Miedo a la enfermedad | Módulo: llega apagado; se activa por paciente | Revisarse, preguntar y buscar: por qué alivian y luego atrapan (D-SAL-02); Antes de revisarme, buscar o preguntar (A-SOM-COMP); Vivir con la incertidumbre sobre la salud (D-SAL-03) +7; Antes de revisarme, buscar o preguntar (A-SOM-COMP) |
| M-DOLOR · Dolor persistente | Módulo: llega apagado; se activa por paciente | Dolor que dura: qué sabemos y cómo volver a moverte (D-SOM-DOLOR); Experimento conductual (A-MOD-EXP); Experimento conductual (A-MOD-EXP) +7 |
| M-SUENO · Insomnio | Módulo: llega apagado; se activa por paciente | Pautas para la cama y el sueño (D-MOD-INS); Diario de sueño (A-MOD-INS); Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1 |
| M-ACTIV · Activación | Módulo: llega apagado; se activa por paciente | Plan y registro de la semana (A-MOD-PLAN); Plan y registro de la semana (A-MOD-PLAN) +7 |
| M-ACEPT · Aceptación y valores | Módulo: llega apagado; se activa por paciente | Hacer lo que importa aunque haya malestar (D-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE) +7 |
| M-REG · Regulación emocional | Módulo: llega apagado; se activa por paciente | Habilidades para los momentos de crisis (D-MOD-DBT); Registro de conductas y habilidades (A-MOD-DBT); Registro de conductas y habilidades (A-MOD-DBT) +3; Registro de conductas y habilidades (A-MOD-DBT) +4 |
| M-FAM · Familia o pareja | Módulo: llega apagado; se activa por paciente | Para quien convive: cómo ayudar (D-SOM-FAM); Nuestros acuerdos en casa (A-SOM-FAM) +7 |

## Asignaciones sueltas

- **plan_seguridad:** Plan de seguridad si hay ideación o autolesión.
- **phq15:** PHQ-15 a mitad (C2) y al alta (C3). Descriptivo: sin cortes ni cambio fiable.
- **phq9:** PHQ-9 a mitad y al alta.
- **gad7:** GAD-7 a mitad y al alta.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| SSD-12, SSS-8, Whiteley | Sin validación española localizada y sin condiciones de uso publicadas | No se usan; la carga psicológica se valora en entrevista |
| WSAS, WHODAS 2.0, PCS, SF-36, SF-12, EQ-5D | Permiso pendiente o de pago para uso comercial | No se usan; el funcionamiento se sigue con objetivos de vida |
| M-ANALG y M-EMDR | Coordinación con quien prescribe y protocolo de TEPT | En sesión, sin pieza |
| Hoja semanal en papel | Alternativa si el paciente no usa el portal | Mismos campos que A-SOM-SEM |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| D-SOM-01 | Síntomas físicos que no se van: cómo vamos a trabajar | Documento | — |
| A-SOM-MAPA | Qué mantiene mis síntomas | App (ficha) | sintomas, medicos, temo, empeora, hago, dejado, entorno, alivia, recuperar |
| A-COM-VAL | Lo que el problema me quitó | App (ficha) | relaciones, trabajo_estudios, ocio, autonomia, primer_paso |
| D-SOM-02 | Actividad a tu medida: ni parar del todo ni todo en un día | Documento | — |
| A-SOM-ACT | Mi actividad, día a día | App (entradas) | fecha, actividad, hecho, dia, rato, ayer, nota |
| D-SOM-03 | Revisarse, buscar y preguntar: por qué alivian solo un rato | Documento | — |
| A-SOM-COMP | Antes de revisarme, buscar o preguntar | App (entradas) | fecha, impulso, antes, espere, despues, aprendi |
| D-SOM-04 | La atención y los pensamientos de alarma | Documento | — |
| A-MOD-EXP | Experimento conductual | App (entradas) | prediccion, credibilidad, experimento, lo_hice, que_paso, que_aprendo, credibilidad_tras |
| D-SOM-05 | Mantener lo conseguido: brotes y síntomas nuevos | Documento | — |
| A-SOM-PLAN | Mi plan para los brotes | App (ficha) | me_sirve, mantener, senales, brote, medico, me_digo, sesion |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-SOM-SEM | Mi semana con los síntomas | App (entradas) | fecha, sintoma, intensidad, interferencia, actividad, despues, comprobar, consultas, objetivo, vida, nuevo, pensamientos |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| D-SOM-DX | El trastorno de síntomas somáticos: qué significa el nombre | Documento | — |
| A-SOM-MED | Preparar mi cita médica | App (entradas) | fecha, con, contar, tomo, preguntas, dijeron, siguiente |
| D-SOM-ENERG | Cuando el esfuerzo se paga después: cuidar la energía | Documento | — |
| A-SOM-ENERG | Mi energía, día a día | App (entradas) | fecha, energia, gasto, descansos, factura, que |
| D-SAL-02 | Revisarse, preguntar y buscar: por qué alivian y luego atrapan | Documento | — |
| D-SAL-03 | Vivir con la incertidumbre sobre la salud | Documento | — |
| D-SOM-DOLOR | Dolor que dura: qué sabemos y cómo volver a moverte | Documento | — |
| D-MOD-INS | Pautas para la cama y el sueño | Documento | — |
| A-MOD-INS | Diario de sueño | App (entradas) | fecha, hora_acostarse, minutos_dormirse, despertares, minutos_despierto, hora_levantarse, minutos_en_cama, minutos_dormido, calidad, siesta_minutos, somnolencia, adormilado_riesgo, farmaco_alcohol |
| A-MOD-PLAN | Plan y registro de la semana | App (entradas) | actividad, area, dia, hora, hecha, placer, dominio, que_lo_impidio |
| D-MOD-EE | Hacer lo que importa aunque haya malestar | Documento | — |
| A-MOD-EE | Hacer lo que importa, con el malestar | App (entradas) | valor, accion, disposicion, malestar, la_hice, que_aprendi |
| D-MOD-DBT | Habilidades para los momentos de crisis | Documento | — |
| A-MOD-DBT | Registro de conductas y habilidades | App (entradas) | fecha, emocion, intensidad, impulso, conductas, ideacion, habilidad, me_ayudo |
| D-SOM-FAM | Para quien convive: cómo ayudar | Documento | — |
| A-SOM-FAM | Nuestros acuerdos en casa | App (ficha) | ayuda, no_ayuda, tareas, tranquilizar, cuidador, revisar |
