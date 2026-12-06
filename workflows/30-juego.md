# Workflow del paciente · Trastorno de juego

Versión 1.1 · Protocolo: `protocolos/30-juego.md` · Archivo generado desde `30-juego.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Un solo workflow en Trazo. Prefijo JUE. Secuencia principal: inicio (con barreras el primer día), fase 0 (línea base y deudas), fases 1 a 4 y seguimiento al mes y a los 3, 6 y 12 meses. El registro semanal va en paralelo desde la fase 0 durante 14 semanas. PHQ-9 y GAD-7 al inicio, al empezar la fase 2 (hacia la sesión 5-6) y al final; ante una recaída, se asignan sueltos. AUDIT en papel. Con un fármaco sospechoso (Parkinson, piernas inquietas, aripiprazol), el clínico pausa el workflow antes de la fase 2 hasta la valoración médica. M-MED no cuenta para el límite de dos módulos. El plan de seguridad (A-COM-02) se asigna aparte ante ideas de suicidio. La atención al familiar sin el jugador no usa este workflow. La G-SAS española entrará cuando se confirme el permiso de la escala original.

## Workflow único: «Plan de trabajo 30» (nombre visible para el paciente, sin el diagnóstico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo funcionan las tareas entre sesiones (D-COM-01); Cómo vamos a trabajar con el juego (D-JUE-01); Cómo poner barreras al juego (D-JUE-BAR); Mis barreras (A-JUE-BAR); Antes de empezar: tu historia en breve (A-COM-07); PHQ-9; GAD-7 |
| Fase 0 · Punto de partida | Secuencia principal (al completar el anterior) | Mi último mes (A-JUE-BASE); Deudas: lo que conviene saber (D-JUE-DEU); Mis deudas (A-JUE-DEU) |
| Fase 1 · Entender el juego y cortar las señales | Secuencia principal (al completar el anterior) | Para qué te sirve el juego y cómo cortar las señales (D-JUE-02); Cuando llegan las ganas (A-JUE-GANAS); Cuando llegan las ganas · semana 2 (A-JUE-GANAS) +7 |
| Fase 2 · Ideas sobre el azar | Secuencia principal (al completar el anterior) | PHQ-9; GAD-7; Mis barreras · revisión (A-JUE-BAR); Cómo funcionan de verdad los juegos (D-JUE-03); Cuando llegan las ganas (A-JUE-GANAS); Cuando llegan las ganas · semana 2 (A-JUE-GANAS) +7 |
| Fase 3 · Aguantar las ganas | Secuencia principal (al completar el anterior) | Aguantar las ganas sin jugar (D-JUE-04); Practicar aguantar las ganas (A-JUE-EXP); Practicar aguantar las ganas · semana 2 (A-JUE-EXP) +7; Practicar aguantar las ganas · semana 3 (A-JUE-EXP) +7; Mis deudas · revisión (A-JUE-DEU) +7 |
| Fase 4 · Prevenir recaídas | Secuencia principal (al completar el anterior) | Prevenir recaídas: qué hacer si tropiezas (D-JUE-05); Mi plan para no volver a jugar (A-JUE-PLAN); PHQ-9; GAD-7 |
| Seguimiento 12 meses | Secuencia principal (al completar el anterior) | Tu seguimiento: qué recibirás y cuándo (D-COM-04); Mi semana con el juego · mes 1 (A-JUE-SEM) +30; Revisión de mis señales de aviso (A-COM-05); Mi semana con el juego · mes 3 (A-JUE-SEM) +60; Mis barreras · mes 3 (A-JUE-BAR); PHQ-9; Mi semana con el juego · mes 6 (A-JUE-SEM) +90; Revisión de mis señales de aviso (A-COM-05); Mi semana con el juego · mes 12 (A-JUE-SEM) +180; Mis barreras · mes 12 (A-JUE-BAR); PHQ-9 |
| Mi semana (14 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi semana con el juego (A-JUE-SEM); Mi semana con el juego · semana 2 (A-JUE-SEM) +7; Mi semana con el juego · semana 3 (A-JUE-SEM) +7; Mi semana con el juego · semana 4 (A-JUE-SEM) +7; Mi semana con el juego · semana 5 (A-JUE-SEM) +7; Mi semana con el juego · semana 6 (A-JUE-SEM) +7; Mi semana con el juego · semana 7 (A-JUE-SEM) +7; Mi semana con el juego · semana 8 (A-JUE-SEM) +7; Mi semana con el juego · semana 9 (A-JUE-SEM) +7; Mi semana con el juego · semana 10 (A-JUE-SEM) +7; Mi semana con el juego · semana 11 (A-JUE-SEM) +7; Mi semana con el juego · semana 12 (A-JUE-SEM) +7; Mi semana con el juego · semana 13 (A-JUE-SEM) +7; Mi semana con el juego · semana 14 (A-JUE-SEM) +7 |
| M-MED · Coordinación médica | Módulo: llega apagado; se activa por paciente | Preparar mi cita médica (A-SOM-MED) |
| M-REG · Malestar que el juego tapa | Módulo: llega apagado; se activa por paciente | Cuando el juego tapa un malestar (D-JUE-REG); Plan y registro de la semana (A-MOD-PLAN); Plan y registro de la semana (A-MOD-PLAN) +7 |
| M-OH · Alcohol y otras sustancias | Módulo: llega apagado; se activa por paciente | Alcohol, otras sustancias y juego (D-JUE-OH) |
| M-DEP · Ánimo bajo | Módulo: llega apagado; se activa por paciente | El ciclo del ánimo bajo: por qué empezamos por lo que haces (D-MOD-ACT); Plan y registro de la semana (A-MOD-PLAN); Plan y registro de la semana (A-MOD-PLAN) +7; PHQ-9 +7 |
| M-FAM · Familiar que acompaña | Módulo: llega apagado; se activa por paciente | Para el familiar que acompaña (D-JUE-FAM) |
| M-APO · Apoyo entre iguales | Módulo: llega apagado; se activa por paciente | Apoyo de otras personas que han pasado por lo mismo (D-JUE-APO) |

## Asignaciones sueltas

- **plan_seguridad:** Plan de seguridad de seis puntos ante ideas de suicidio sin plan ni intención; se revisa en cada sesión.
- **recaida:** PHQ-9 (y GAD-7) ante una recaída o empeoramiento.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| Exploración de violencia, menores y delitos | Entrevista a solas | En sesión, al inicio y en cada revisión |
| Firma del consentimiento | Se comprueba la comprensión en persona | En consulta, por escrito |
| Trámites de autoprohibición | Los hace el paciente en la sede oficial | En sesión si quiere |
| Comunicaciones por riesgo de menores (LOPIVI) | Deber legal del profesional | Servicios sociales y, si el menor peligra, fuerzas de seguridad o Fiscalía |
| AUDIT | Licencia para Trazo pendiente de confirmar | En papel, al inicio |
| PGSI | Licencia no comercial | No se usa en Trazo |
| G-SAS española | Permiso de la escala original sin confirmar | Pendiente de permiso |
| Atención al familiar sin el jugador | Población distinta, con encuadre propio | Anexo del protocolo; no usa este workflow |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| D-JUE-01 | Cómo vamos a trabajar con el juego | Documento | — |
| D-JUE-BAR | Cómo poner barreras al juego | Documento | — |
| A-JUE-BAR | Mis barreras | App (ficha) | rgiaj, region, operadores, dispositivos, banco, huecos, plan_dinero, inversion, notas |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| A-JUE-BASE | Mi último mes | App (ficha) | dias, apostado, perdida, juego, cuando, ultima, intentos |
| D-JUE-DEU | Deudas: lo que conviene saber | Documento | — |
| A-JUE-DEU | Mis deudas | App (ficha) | lista, total, urgentes, rapidos, amenazas, abogado, sabe |
| D-JUE-02 | Para qué te sirve el juego y cómo cortar las señales | Documento | — |
| A-JUE-GANAS | Cuando llegan las ganas | App (entradas) | fecha, hora, situacion, estado, ganas, idea, hice, dinero, pensamientos |
| D-JUE-03 | Cómo funcionan de verdad los juegos | Documento | — |
| D-JUE-04 | Aguantar las ganas sin jugar | Documento | — |
| A-JUE-EXP | Practicar aguantar las ganas | App (entradas) | fecha, situacion, bloqueos, inicio, pico, final, minutos, jugue, aprendi |
| D-JUE-05 | Prevenir recaídas: qué hacer si tropiezas | Documento | — |
| A-JUE-PLAN | Mi plan para no volver a jugar | App (ficha) | senales, riesgo, tropiezo, barreras, dinero, apoyos, alternativas |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-JUE-SEM | Mi semana con el juego | App (entradas) | fecha, dias, tipo, apostado, perdida, horas, ganas, aguante, creencia, deudas, oculte, barreras, sustancias, amenazas, pensamientos, nota |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| A-SOM-MED | Preparar mi cita médica | App (entradas) | fecha, con, contar, tomo, preguntas, dijeron, siguiente |
| D-JUE-REG | Cuando el juego tapa un malestar | Documento | — |
| A-MOD-PLAN | Plan y registro de la semana | App (entradas) | actividad, area, dia, hora, hecha, placer, dominio, que_lo_impidio |
| D-JUE-OH | Alcohol, otras sustancias y juego | Documento | — |
| D-MOD-ACT | El ciclo del ánimo bajo: por qué empezamos por lo que haces | Documento | — |
| D-JUE-FAM | Para el familiar que acompaña | Documento | — |
| D-JUE-APO | Apoyo de otras personas que han pasado por lo mismo | Documento | — |
