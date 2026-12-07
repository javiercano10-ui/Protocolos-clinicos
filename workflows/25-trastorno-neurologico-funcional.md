# Workflow del paciente · Trastorno neurológico funcional (conversión)

Versión 1.1 · Protocolo: `protocolos/25-trastorno-neurologico-funcional.md` · Archivo generado desde `25-trastorno-neurologico-funcional.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Un solo workflow en Trazo. Solo se asigna con el diagnóstico hecho por neurología. Secuencia principal común a todas las presentaciones (inicio, tres fases y seguimiento de 12 meses), con la hoja semanal en paralelo 14 semanas. La ruta de crisis (diario, avisos, precauciones) va en el módulo M-CRISIS, que se activa desde el inicio cuando la presentación son crisis; la de síntomas motores, del habla o mareo va en M-REHAB, donde el psicólogo es complemento de la rehabilitación. Diagnóstico sensible: ninguna pieza de la secuencia principal, de la hoja en paralelo ni del seguimiento nombra el diagnóstico; el documento que lo nombra va en el módulo M-DX, que se activa solo después de hablarlo en sesión y si el paciente lo quiere por escrito. El plan de crisis lo redacta neurología: A-TNF-NEURO solo sirve para copiarlo y practicarlo, y con epilepsia coexistente manda la pauta de rescate prescrita (auditoría #43, H02). Conducción: D-TNF-SEG recomienda no conducir si los episodios pueden comprometer el control del vehículo, hasta la valoración de neurología y del centro de reconocimiento; el psicólogo no retira ni autoriza (H01). Registros: un día sin apunte es «sin dato», no día sin crisis; se comparan ventanas equivalentes con la cobertura a la vista y, con dos tipos de crisis, el tipo es el que identificó neurología o «no lo sé» (H03). Mandan los checkpoints del protocolo sobre el catálogo: sin cortes, cambio fiable, remisión ni escalada automática. No hay alertas asistenciales activas. Módulos compartidos: los ajustes de seguridad y de energía mandan sobre todas las tareas; M-PANICO se hace en sesión, revisando cada ejercicio, sin trasladar la hiperventilación provocada ni provocar crisis; con malestar tras el esfuerzo, M-ENERG manda también sobre sueño y aceptación (H04). M-EMDR no exige estar sin crisis: pide TEPT diagnosticado y condiciones para participar (H05). M-NEURO y M-REHAB son seguridad y coordinación: no esperan por el límite de dos módulos. M-MOTIV y M-PANICO se hacen en sesión, sin pieza. Limitación de Trazo: las fases avanzan al completar, así que una tarea sin completar no debe frenar la decisión clínica de avanzar; el seguimiento cuenta desde el alta y espera a que se complete cada control.

## Workflow único: «Protocolo · Trastorno neurológico funcional (conversión)» (ese nombre solo lo ve el clínico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo funcionan las tareas entre sesiones (D-COM-01); PHQ-9; GAD-7; Antes de empezar: tu historia en breve (A-COM-07) |
| Fase 1 · Entender lo que pasa | Secuencia principal (al completar el anterior) | Cómo vamos a trabajar (D-TNF-01); Qué me pasa y qué hace que siga (A-TNF-MAPA); Lo que el problema me quitó (A-COM-VAL) +7 |
| Fase 2 · Recuperar lo que evito | Secuencia principal (al completar el anterior) | Volver a lo que evitas: miedo y precaución no son lo mismo (D-TNF-02); Volver a lo que evito (A-TNF-VUELTA); Volver a lo que evito (A-TNF-VUELTA) +7; Experimento conductual (A-MOD-EXP) +7; Volver a lo que evito (A-TNF-VUELTA) +7 |
| Fase 3 · Cierre | Secuencia principal (al completar el anterior) | Mantener lo conseguido (D-TNF-03); Mi plan para mantenerme (A-TNF-PLAN) |
| Seguimiento 12 meses | Secuencia principal (al completar el anterior) | Tu seguimiento: qué recibirás y cuándo (D-COM-04); Mi semana (A-TNF-SEM) +90; Revisión de mis señales de aviso (A-COM-05); Mi semana (A-TNF-SEM) +90; Revisión de mis señales de aviso (A-COM-05); Mi semana (A-TNF-SEM) +180; Revisión de mis señales de aviso (A-COM-05) |
| Mi semana (14 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi semana (A-TNF-SEM); Mi semana (A-TNF-SEM) +7; Mi semana (A-TNF-SEM) +7; Mi semana (A-TNF-SEM) +7; Mi semana (A-TNF-SEM) +7; Mi semana (A-TNF-SEM) +7; Mi semana (A-TNF-SEM) +7; Mi semana (A-TNF-SEM) +7; Mi semana (A-TNF-SEM) +7; Mi semana (A-TNF-SEM) +7; Mi semana (A-TNF-SEM) +7; Mi semana (A-TNF-SEM) +7; Mi semana (A-TNF-SEM) +7; Mi semana (A-TNF-SEM) +7 |
| M-DX · Psicoeducación del diagnóstico | Módulo: llega apagado; se activa por paciente | El trastorno neurológico funcional: qué significa el nombre (D-TNF-DX) |
| M-CRISIS · Ruta de crisis | Módulo: llega apagado; se activa por paciente | Conducir, agua, alturas y máquinas mientras hay crisis (D-TNF-SEG); Diario de crisis (A-TNF-CRI); Los avisos y cómo volver al presente (D-TNF-PRES) +7; Diario de crisis (A-TNF-CRI); Diario de crisis (A-TNF-CRI) +7; Diario de crisis (A-TNF-CRI) +7 |
| M-NEURO · Coordinación con neurología | Módulo: llega apagado; se activa por paciente | Mi plan de crisis, tal como me lo dio neurología (A-TNF-NEURO); Preparar mi cita médica (A-SOM-MED) |
| M-REHAB · Fisioterapia, logopedia y rehabilitación vestibular | Módulo: llega apagado; se activa por paciente | Tu rehabilitación y este espacio: cada uno su parte (D-TNF-REHAB); Objetivos comunes con mi rehabilitación (A-TNF-OBJ) |
| M-FAM · Familia o pareja | Módulo: llega apagado; se activa por paciente | Para quien convive: cómo ayudar (D-TNF-FAM); Nuestros acuerdos en casa (A-SOM-FAM) +7 |
| M-DISOC · Desconexión | Módulo: llega apagado; se activa por paciente | Los avisos y cómo volver al presente (D-TNF-PRES) |
| M-EMDR · Trauma | Módulo: llega apagado; se activa por paciente | Entre sesiones de EMDR: qué es normal y qué hacer (D-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR) +7 |
| M-ACTIV · Activación | Módulo: llega apagado; se activa por paciente | Plan y registro de la semana (A-MOD-PLAN); Plan y registro de la semana (A-MOD-PLAN) +7 |
| M-ENERG · Dolor y fatiga | Módulo: llega apagado; se activa por paciente | Cuando el esfuerzo se paga después: cuidar la energía (D-SOM-ENERG); Mi energía, día a día (A-SOM-ENERG); Mi energía, día a día (A-SOM-ENERG) +1; Mi energía, día a día (A-SOM-ENERG) +1; Mi energía, día a día (A-SOM-ENERG) +1; Mi energía, día a día (A-SOM-ENERG) +1; Mi energía, día a día (A-SOM-ENERG) +1; Mi energía, día a día (A-SOM-ENERG) +1 |
| M-SUENO · Insomnio | Módulo: llega apagado; se activa por paciente | Pautas para la cama y el sueño (D-MOD-INS); Diario de sueño (A-MOD-INS); Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1 |
| M-REG · Regulación emocional | Módulo: llega apagado; se activa por paciente | Habilidades para los momentos de crisis (D-MOD-DBT); Registro de conductas y habilidades (A-MOD-DBT); Registro de conductas y habilidades (A-MOD-DBT) +3; Registro de conductas y habilidades (A-MOD-DBT) +4 |
| M-ACEPT · Aceptación y valores | Módulo: llega apagado; se activa por paciente | Hacer lo que importa aunque haya malestar (D-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE) +7 |

## Asignaciones sueltas

- **plan_seguridad:** Plan de seguridad si hay ideación o autolesión.
- **phq9:** PHQ-9 a mitad y al alta. No mide este cuadro.
- **gad7:** GAD-7 a mitad y al alta. No mide este cuadro.
- **desb:** DES-B solo con M-DISOC. 8 ítems, siete días; no se calcula con tres o más respuestas en blanco. Sin adaptación española validada acreditada.
- **pcl5:** PCL-5 solo con M-EMDR, según el protocolo de TEPT. Anotar archivo, idioma y periodo.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| WSAS, CORE-10, EQ-5D, SF-36, DES-II, SDQ-20, B-IPQ, CGI-I, S-FMDRS, QOLIE-31 | Permiso sin acreditar, licencia no comercial, de pago o condiciones no publicadas | No se usan; el funcionamiento se sigue con objetivos de vida |
| M-MOTIV y M-PANICO | Entrevista motivacional y técnicas de pánico revisadas una a una | En sesión, sin pieza |
| Reentrenamiento motor, terapia del habla, rehabilitación vestibular | Corresponden a fisioterapia y logopedia | Derivación |
| Diario de crisis y hoja semanal en papel | Alternativa si el paciente no usa el portal | Mismos campos que A-TNF-CRI y A-TNF-SEM |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| D-TNF-01 | Cómo vamos a trabajar | Documento | — |
| A-TNF-MAPA | Qué me pasa y qué hace que siga | App (ficha) | que, medicos, dudas, temo, antes, hago, dejado, entorno, recuperar |
| A-COM-VAL | Lo que el problema me quitó | App (ficha) | relaciones, trabajo_estudios, ocio, autonomia, primer_paso |
| D-TNF-02 | Volver a lo que evitas: miedo y precaución no son lo mismo | Documento | — |
| A-TNF-VUELTA | Volver a lo que evito | App (entradas) | fecha, situacion, clase, prediccion, hecho, paso, aprendi |
| A-MOD-EXP | Experimento conductual | App (entradas) | prediccion, credibilidad, experimento, lo_hice, que_paso, que_aprendo, credibilidad_tras |
| D-TNF-03 | Mantener lo conseguido | Documento | — |
| A-TNF-PLAN | Mi plan para mantenerme | App (ficha) | me_sirve, mantener, senales, vuelven, medico, me_digo, sesion |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-TNF-SEM | Mi semana | App (entradas) | fecha, conocidos, crisis, intensidad, interferencia, retomado, objetivo, despues, nuevo, pensamientos |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| D-TNF-DX | El trastorno neurológico funcional: qué significa el nombre | Documento | — |
| D-TNF-SEG | Conducir, agua, alturas y máquinas mientras hay crisis | Documento | — |
| A-TNF-CRI | Diario de crisis | App (entradas) | fecha, tipo, cual, hora, duracion, antes, aviso, aviso_cual, hice, lesion, nota |
| D-TNF-PRES | Los avisos y cómo volver al presente | Documento | — |
| A-TNF-NEURO | Mi plan de crisis, tal como me lo dio neurología | App (ficha) | quien, habitual, hacer, no_hacer, emergencias, rescate, precauciones, preguntar |
| A-SOM-MED | Preparar mi cita médica | App (entradas) | fecha, con, contar, tomo, preguntas, dijeron, siguiente |
| D-TNF-REHAB | Tu rehabilitación y este espacio: cada uno su parte | Documento | — |
| A-TNF-OBJ | Objetivos comunes con mi rehabilitación | App (ficha) | con, objetivo, indicado, frena, ayuda, contar |
| D-TNF-FAM | Para quien convive: cómo ayudar | Documento | — |
| A-SOM-FAM | Nuestros acuerdos en casa | App (ficha) | ayuda, no_ayuda, tareas, tranquilizar, cuidador, revisar |
| D-MOD-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer | Documento | — |
| A-MOD-EMDR | Entre sesiones de EMDR | App (entradas) | fecha, intrusiones, malestar, suenos, que_noto, desbordado, pensar_hacerme_dano |
| A-MOD-PLAN | Plan y registro de la semana | App (entradas) | actividad, area, dia, hora, hecha, placer, dominio, que_lo_impidio |
| D-SOM-ENERG | Cuando el esfuerzo se paga después: cuidar la energía | Documento | — |
| A-SOM-ENERG | Mi energía, día a día | App (entradas) | fecha, energia, gasto, descansos, factura, que |
| D-MOD-INS | Pautas para la cama y el sueño | Documento | — |
| A-MOD-INS | Diario de sueño | App (entradas) | fecha, hora_acostarse, minutos_dormirse, despertares, minutos_despierto, hora_levantarse, minutos_en_cama, minutos_dormido, calidad, siesta_minutos, somnolencia, adormilado_riesgo, farmaco_alcohol |
| D-MOD-DBT | Habilidades para los momentos de crisis | Documento | — |
| A-MOD-DBT | Registro de conductas y habilidades | App (entradas) | fecha, emocion, intensidad, impulso, conductas, ideacion, habilidad, me_ayudo |
| D-MOD-EE | Hacer lo que importa aunque haya malestar | Documento | — |
| A-MOD-EE | Hacer lo que importa, con el malestar | App (entradas) | valor, accion, disposicion, malestar, la_hice, que_aprendi |
