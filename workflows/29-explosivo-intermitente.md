# Workflow del paciente · Trastorno explosivo intermitente

Versión 1.1 · Protocolo: `protocolos/29-explosivo-intermitente.md` · Archivo generado desde `29-explosivo-intermitente.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Un solo workflow en Trazo. Requisito previo (auditoría #49, Gemini Neon): no se asigna a ningún paciente hasta tener el dictamen escrito del Colegio y de un jurista sanitario y el texto final del consentimiento. Secuencia principal: fase 0, bajar la activación, otra lectura, ensayar (en sesión), mantener y seguimiento a 3 y 6 meses. La hoja semanal va en paralelo 12 semanas. Ninguna pieza nombra el diagnóstico: se habla de «arrebatos» (prefijo ARR). El consentimiento (D-ARR-CONS) se lee en el portal y se firma en consulta; sus excepciones concretas se explican por escrito en consulta cuando haya dictamen. Las provocaciones imaginadas se hacen solo en sesión, con cierre seguro (activación de 2 o 3 sobre 10 como máximo antes de salir): no hay pieza. PHQ-9 y GAD-7 al inicio, al empezar la fase 2 (hacia la sesión 6) y al final. El AUDIT no está en Trazo (licencia pendiente): se pasa en papel. M-CONV: solo arrebatos verbales o contra objetos, nunca violencia física hacia la conviviente ni indicadores de control; la hoja D-ARR-CONV es para la persona que convive, con 112, 016 y CAVI. M-MOT: una o dos sesiones; si no reconoce ninguna responsabilidad, no se activa el núcleo. M-MED no espera por el límite de dos módulos. El plan de seguridad (A-COM-02) se asigna aparte, siempre que haya riesgo para otros o para sí.

## Workflow único: «Protocolo · Trastorno explosivo intermitente» (ese nombre solo lo ve el clínico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo funcionan las tareas entre sesiones (D-COM-01); Entender los arrebatos (D-ARR-01); Antes de empezar: lo que te propongo y lo que queda entre nosotros (D-ARR-CONS); Antes de empezar: tu historia en breve (A-COM-07); PHQ-9; GAD-7 |
| Fase 1 · Bajar la activación | Secuencia principal (al completar el anterior) | Bajar la activación y el tiempo fuera (D-ARR-02); Práctica para bajar la activación (A-ARR-PRAC); Práctica para bajar la activación · semana 2 (A-ARR-PRAC) +7 |
| Fase 2 · Otra lectura | Secuencia principal (al completar el anterior) | PHQ-9; GAD-7; Otra lectura y dejar de darle vueltas (D-ARR-03); Después de un momento de tensión (A-ARR-INC); Después de un momento de tensión · semana 2 (A-ARR-INC) +7 |
| Fase 3 · Ensayar | Secuencia principal (al completar el anterior) | Ensayar y decir las cosas sin atacar (D-ARR-04); Después de un momento de tensión (A-ARR-INC) +7 |
| Fase 4 · Mantener | Secuencia principal (al completar el anterior) | Mantener lo conseguido (D-ARR-05); Mi plan para mantenerme (A-ARR-PLAN); PHQ-9; GAD-7 |
| Seguimiento 6 meses | Secuencia principal (al completar el anterior) | Tu seguimiento: qué recibirás y cuándo (D-COM-04); Mi semana · 3 meses (A-ARR-SEM) +90; Revisión de mis señales de aviso (A-COM-05); Mi semana · 6 meses (A-ARR-SEM) +90; Revisión de mis señales de aviso (A-COM-05) |
| Mi semana (12 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi semana (A-ARR-SEM); Mi semana (A-ARR-SEM) +7; Mi semana (A-ARR-SEM) +7; Mi semana (A-ARR-SEM) +7; Mi semana (A-ARR-SEM) +7; Mi semana (A-ARR-SEM) +7; Mi semana (A-ARR-SEM) +7; Mi semana (A-ARR-SEM) +7; Mi semana (A-ARR-SEM) +7; Mi semana (A-ARR-SEM) +7; Mi semana (A-ARR-SEM) +7; Mi semana (A-ARR-SEM) +7 |
| M-MED · Coordinación médica | Módulo: llega apagado; se activa por paciente | Preparar mi cita médica (A-SOM-MED) |
| M-MOT · Qué quiero yo | Módulo: llega apagado; se activa por paciente | Qué quiero yo (A-ARR-MOT) |
| M-OH · Alcohol y otras sustancias | Módulo: llega apagado; se activa por paciente | Alcohol, otras sustancias y arrebatos (D-ARR-OH) |
| M-DEP · Ánimo bajo | Módulo: llega apagado; se activa por paciente | El ciclo del ánimo bajo: por qué empezamos por lo que haces (D-MOD-ACT); Plan y registro de la semana (A-MOD-PLAN); Plan y registro de la semana (A-MOD-PLAN) +7; PHQ-9 +7 |
| M-INS · Sueño | Módulo: llega apagado; se activa por paciente | Pautas para la cama y el sueño (D-MOD-INS); Diario de sueño (A-MOD-INS); Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1; Diario de sueño (A-MOD-INS) +1 |
| M-CONV · Quien convive | Módulo: llega apagado; se activa por paciente | Para quien convive: el tiempo fuera (D-ARR-CONV) |

## Asignaciones sueltas

- **plan_seguridad:** Plan de seguridad: siempre que haya riesgo para otras personas o para sí, desde la fase 0 (circuito del propio protocolo).

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| Firma del consentimiento | Se comprueba la comprensión en persona; las excepciones concretas dependen del dictamen del Colegio y de un jurista | En consulta, con copia para el paciente |
| AUDIT | Licencia para Trazo pendiente de confirmar | En papel, al inicio y en la revisión de M-OH |
| Ensayo con provocaciones imaginadas | Riesgo de activarse en sesión; necesita cierre seguro | Solo en sesión |
| Mapa de riesgo, indicadores de control y árbol ante amenazas | Entrevista clínica a solas | En sesión |
| Lo que cuenta la persona que convive | No va a la historia del paciente (Ley 41/2002) | Registro aparte, mínimo |
| STAXI-2, DAR-R, OAS-M, HCR-20 V3, SARA-v3 | Comerciales o con licencia sin verificar; los de riesgo requieren formación | No se usan en Trazo |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| D-ARR-01 | Entender los arrebatos | Documento | — |
| D-ARR-CONS | Antes de empezar: lo que te propongo y lo que queda entre nosotros | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| D-ARR-02 | Bajar la activación y el tiempo fuera | Documento | — |
| A-ARR-PRAC | Práctica para bajar la activación | App (entradas) | fecha, minutos, antes, despues, rapida, como_fue |
| D-ARR-03 | Otra lectura y dejar de darle vueltas | Documento | — |
| A-ARR-INC | Después de un momento de tensión | App (entradas) | fecha, que_paso, pense, otra, ira, hice, vueltas, proxima |
| D-ARR-04 | Ensayar y decir las cosas sin atacar | Documento | — |
| D-ARR-05 | Mantener lo conseguido | Documento | — |
| A-ARR-PLAN | Mi plan para mantenerme | App (ficha) | senales, funciona, riesgo, tropiezo, cita, medico |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-ARR-SEM | Mi semana | App (entradas) | fecha, verbales, fisicos, destrozos, lesion, intensidad, contenidos, consumo, estrategia, herido, danar, autolesion, pensamientos, nota |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| A-SOM-MED | Preparar mi cita médica | App (entradas) | fecha, con, contar, tomo, preguntas, dijeron, siguiente |
| A-ARR-MOT | Qué quiero yo | App (ficha) | por_que, cuesta, miedo, quiero, dispuesto |
| D-ARR-OH | Alcohol, otras sustancias y arrebatos | Documento | — |
| D-MOD-ACT | El ciclo del ánimo bajo: por qué empezamos por lo que haces | Documento | — |
| A-MOD-PLAN | Plan y registro de la semana | App (entradas) | actividad, area, dia, hora, hecha, placer, dominio, que_lo_impidio |
| D-MOD-INS | Pautas para la cama y el sueño | Documento | — |
| A-MOD-INS | Diario de sueño | App (entradas) | fecha, hora_acostarse, minutos_dormirse, despertares, minutos_despierto, hora_levantarse, minutos_en_cama, minutos_dormido, calidad, siesta_minutos, somnolencia, adormilado_riesgo, farmaco_alcohol |
| D-ARR-CONV | Para quien convive: el tiempo fuera | Documento | — |
