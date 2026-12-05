# Workflow del paciente · Fobia específica

Versión 1 · Protocolo: `protocolos/13-fobia-especifica.md` · Archivo generado desde `13-fobia-especifica.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

La autoexposición usa piezas propias (D-FOB-EXP y A-FOB-EXP), que distinguen los apoyos que se mantienen (tensión aplicada indicada, protección física, medicación prescrita) de las neutralizaciones que se retiran por acuerdo. La sesión única prolongada se hace en consulta y no tiene pieza propia; lo importante va después (D-FOB-03). Menos es más: una tarea nueva por semana más el registro; la tensión aplicada es de seguridad y no cuenta en el límite. M-MED es coordinación en sesión, sin pieza.

## Workflow único: «Plan de trabajo 13» (nombre visible para el paciente, sin el diagnóstico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo funcionan las tareas entre sesiones (D-COM-01); PHQ-9; Antes de empezar: tu historia en breve (A-COM-07) |
| Fase 1 · Entender la fobia | Secuencia principal (al completar el anterior) | Qué es una fobia y cómo se trata (D-FOB-01) |
| Fase 2 · Exposición por sesiones | Secuencia principal (al completar el anterior) | Practicar por tu cuenta: acercarte a lo que temes (D-FOB-EXP); Registro de exposición (A-FOB-EXP); Registro de exposición (A-FOB-EXP) +7; Registro de exposición (A-FOB-EXP) +7; Registro de exposición (A-FOB-EXP) +7; Registro de exposición (A-FOB-EXP) +7 |
| Fase 3 · Después de la sesión larga | Secuencia principal (al completar el anterior) | Después de la sesión de exposición: cómo no perder lo ganado (D-FOB-03); Registro de exposición (A-FOB-EXP); Registro de exposición (A-FOB-EXP) +7; Registro de exposición (A-FOB-EXP) +7; Registro de exposición (A-FOB-EXP) +7; Mi plan para no perder lo ganado (A-FOB-PREV) +7 |
| Seguimiento 6 meses | Secuencia principal (al completar el anterior) | Tu seguimiento: qué recibirás y cuándo (D-COM-04); Mi semana con el miedo (A-FOB-SEM) +30; Revisión de mis señales de aviso (A-COM-05); Mi semana con el miedo (A-FOB-SEM) +150; Revisión de mis señales de aviso (A-COM-05) |
| Mi semana con el miedo (12 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi semana con el miedo (A-FOB-SEM); Mi semana con el miedo (A-FOB-SEM) +7; Mi semana con el miedo (A-FOB-SEM) +7; Mi semana con el miedo (A-FOB-SEM) +7; Mi semana con el miedo (A-FOB-SEM) +7; Mi semana con el miedo (A-FOB-SEM) +7; Mi semana con el miedo (A-FOB-SEM) +7; Mi semana con el miedo (A-FOB-SEM) +7; Mi semana con el miedo (A-FOB-SEM) +7; Mi semana con el miedo (A-FOB-SEM) +7; Mi semana con el miedo (A-FOB-SEM) +7; Mi semana con el miedo (A-FOB-SEM) +7 |
| M-TA · Tensión aplicada | Módulo: llega apagado; se activa por paciente | Tensión aplicada: para no desmayarte con la sangre o las agujas (D-FOB-02); Práctica de tensión aplicada (A-FOB-TA); Práctica de tensión aplicada (A-FOB-TA) +7; Práctica de tensión aplicada (A-FOB-TA) +7 |
| M-EMDR · Recuerdo de origen | Módulo: llega apagado; se activa por paciente | Entre sesiones de EMDR: qué es normal y qué hacer (D-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR); Entre sesiones de EMDR (A-MOD-EMDR) +7 |
| M-DEP · Depresión | Módulo: llega apagado; se activa por paciente | El ciclo del ánimo bajo: por qué empezamos por lo que haces (D-MOD-ACT); Registro de actividad y ánimo (A-MOD-ACT); Registro de actividad y ánimo (A-MOD-ACT) +7 |

## Asignaciones sueltas

- **phq9:** PHQ-9 si hay comorbilidad.
- **plan_seguridad:** Plan de seguridad si hay ideación o autolesión.
- **experimento:** Registro de exposición suelto para la autoexposición.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| Medida APA de gravedad de la fobia específica | La APA pide autorización para traducirla, modificarla o integrarla en una aplicación comercial; encaje de uso en Trazo sin documentar | Papel en C0, C1, C2 y seguimientos, solo con versión española autorizada identificada; si no, BAT, objetivos y entrevista |
| BAT idiográfico | Prueba conductual en sesión | C0, durante la exposición, C2 y seguimiento |
| Cuestionarios por tipo | Licencias y versiones españolas sin verificar | Papel, opcional, con permiso |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| A-FOB-SEM | Mi semana con el miedo | App (entradas) | fecha, me_acerque, evite, lo_mas_cerca, miedo, seguridad, desmayo |
| D-FOB-01 | Qué es una fobia y cómo se trata | Documento | — |
| D-FOB-EXP | Practicar por tu cuenta: acercarte a lo que temes | Documento | — |
| A-FOB-EXP | Registro de exposición | App (entradas) | fecha, paso, prediccion, probabilidad, duracion_min, apoyos, apoyo_funcion, que_paso, probabilidad_despues, aprendizaje |
| D-FOB-03 | Después de la sesión de exposición: cómo no perder lo ganado | Documento | — |
| A-FOB-PREV | Mi plan para no perder lo ganado | App (ficha) | lo_conseguido, lo_aprendido, practica, proximo, si_vuelve, como_volver |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| D-FOB-02 | Tensión aplicada: para no desmayarte con la sangre o las agujas | Documento | — |
| A-FOB-TA | Práctica de tensión aplicada | App (entradas) | fecha, repeticiones, donde, mareo, nota |
| D-MOD-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer | Documento | — |
| A-MOD-EMDR | Entre sesiones de EMDR | App (entradas) | fecha, intrusiones, malestar, suenos, que_noto, desbordado, pensar_hacerme_dano |
| D-MOD-ACT | El ciclo del ánimo bajo: por qué empezamos por lo que haces | Documento | — |
| A-MOD-ACT | Registro de actividad y ánimo | App (entradas) | fecha, franja, actividad, placer, dominio, animo, evitada, ejercicio_minutos |
