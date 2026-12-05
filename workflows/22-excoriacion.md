# Workflow del paciente · Trastorno de excoriación

Versión 1.2 · Protocolo: `protocolos/22-excoriacion.md` · Archivo generado desde `22-excoriacion.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Un solo workflow en Trazo. Secuencia principal con inicio, tres fases, cierre y seguimiento de 6 meses; el registro semanal va en paralelo y es la medida principal, con ventana fija de siete días, días con dato y unidades fijas (protocolo, «Hoja semanal mínima»). El registro de episodios es un apunte al día sobre el primer episodio, con «Sin episodio» y «No lo recuerdo» separados, un apunte por fecha y un resumen que da numerador y denominador (días con impulso o rascado que responden); ante la duda, se revisan los apuntes o el papel. Ninguna pieza pide contar heridas, enseñar zonas ni hacer fotos. La respuesta incompatible y el ejercicio con el impulso se ensayan en sesión antes de asignarse; el ejercicio con irregularidades no pide explorar ni manipular costras o heridas, y las curas siguen la pauta sanitaria, no cada impulso. M-MED (coordinación) se hace en sesión, sin pieza. M-DERM y M-MED son seguridad y coordinación: no esperan por el límite de dos módulos. Cada módulo conserva su indicación, medida, revisión y salida de la tabla del protocolo. Limitación de Trazo: las fases avanzan al completar, así que una tarea sin completar no debe frenar la decisión clínica de avanzar (se asigna el bloque siguiente a mano); para adelantar la aceptación se asigna A-EXC-IMP suelta; el seguimiento cuenta desde el alta y espera a que se complete cada control. La SPS-R y la SPIS quedan fuera de Trazo.

## Workflow único: «Plan de trabajo 22» (nombre visible para el paciente, sin el diagnóstico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo vamos a trabajar (D-COM-01); PHQ-9; GAD-7; Antes de empezar: tu historia en breve (A-COM-07) |
| Fase 1 · Darse cuenta | Secuencia principal (al completar el anterior) | Rascarse la piel: qué pasa y cómo vamos a trabajar (D-EXC-01); Registro de episodios (A-EXC-REG); Registro de episodios (A-EXC-REG) +2; Registro de episodios (A-EXC-REG) +2 |
| Fase 2 · Otra respuesta, entorno y piel | Secuencia principal (al completar el anterior) | Otra respuesta, cambios en el entorno y cuidado de la piel (D-EXC-02); Mi plan de hábito (A-EXC-HAB); Registro de episodios (A-EXC-REG) +2; Registro de episodios (A-EXC-REG) +3; Registro de episodios (A-EXC-REG) +3; Registro de episodios (A-EXC-REG) +4 |
| Fase 3 · Impulsos y emociones | Secuencia principal (al completar el anterior) | Tener el impulso sin obedecerlo (D-EXC-03); Practicar con el impulso (A-EXC-IMP); Practicar con el impulso (A-EXC-IMP) +3; Practicar con el impulso (A-EXC-IMP) +4; Practicar con el impulso (A-EXC-IMP) +7; Practicar con el impulso (A-EXC-IMP) +7 |
| Fase 4 · Cierre | Secuencia principal (al completar el anterior) | Mi plan para los días difíciles (A-EXC-PLAN) |
| Seguimiento 6 meses | Secuencia principal (al completar el anterior) | Tu seguimiento (D-COM-04); Mi semana con el rascado (A-EXC-SEM) +30; Revisión de mis señales de aviso (A-COM-05); Mi semana con el rascado (A-EXC-SEM) +60; Revisión de mis señales de aviso (A-COM-05); Mi semana con el rascado (A-EXC-SEM) +90; Revisión de mis señales de aviso (A-COM-05) |
| Mi semana con el rascado (12 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Mi semana con el rascado (A-EXC-SEM); Mi semana con el rascado (A-EXC-SEM) +7; Mi semana con el rascado (A-EXC-SEM) +7; Mi semana con el rascado (A-EXC-SEM) +7; Mi semana con el rascado (A-EXC-SEM) +7; Mi semana con el rascado (A-EXC-SEM) +7; Mi semana con el rascado (A-EXC-SEM) +7; Mi semana con el rascado (A-EXC-SEM) +7; Mi semana con el rascado (A-EXC-SEM) +7; Mi semana con el rascado (A-EXC-SEM) +7; Mi semana con el rascado (A-EXC-SEM) +7; Mi semana con el rascado (A-EXC-SEM) +7 |
| M-DERM · Enfermedad de la piel de base | Módulo: llega apagado; se activa por paciente | Mi piel y su tratamiento (A-EXC-DERM) |
| M-OTRA · Arrancado de pelo u otra conducta | Módulo: llega apagado; se activa por paciente | Registro de la otra conducta (A-EXC-OTRA); Registro de la otra conducta (A-EXC-OTRA) +3; Registro de la otra conducta (A-EXC-OTRA) +4; Registro de la otra conducta (A-EXC-OTRA) +7 |
| M-FAM · Familia o pareja | Módulo: llega apagado; se activa por paciente | Para la familia o la pareja (D-EXC-FAM); Nuestros acuerdos (A-EXC-FAM) +7 |
| M-NOCHE · Rascado en la cama o dormido | Módulo: llega apagado; se activa por paciente | Registro de la noche (A-EXC-NOCHE); Registro de la noche (A-EXC-NOCHE) +1; Registro de la noche (A-EXC-NOCHE) +1; Registro de la noche (A-EXC-NOCHE) +2; Registro de la noche (A-EXC-NOCHE) +3 |
| M-REG · Regulación emocional | Módulo: llega apagado; se activa por paciente | Cuando te rascas para calmar una emoción (D-EXC-REG); Emoción y rascado (A-EXC-EMO); Emoción y rascado (A-EXC-EMO) +3; Emoción y rascado (A-EXC-EMO) +4 |
| M-COG · Pensamientos de permiso | Módulo: llega apagado; se activa por paciente | Los pensamientos que dan permiso (A-EXC-COG) |
| M-ACTIV · Activación | Módulo: llega apagado; se activa por paciente | Plan y registro de la semana (A-MOD-PLAN); Plan y registro de la semana (A-MOD-PLAN) +7 |
| M-AUTOC · Vergüenza | Módulo: llega apagado; se activa por paciente | La voz crítica y la voz que cuida (D-MOD-AC); Responder como a un amigo (A-MOD-AC); Responder como a un amigo (A-MOD-AC) +7 |

## Asignaciones sueltas

- **plan_seguridad:** Plan de seguridad si hay ideación o autolesión.
- **phq9:** PHQ-9 en la revisión de la sesión 5 y al alta.
- **gad7:** GAD-7 en la revisión de la sesión 5 y al alta.
- **impulso:** Practicar con el impulso, suelta, para adelantar la fase 3.
- **registro:** Registro de episodios suelto.
- **semana:** Mi semana con el rascado suelta: línea base, alta o semanas adicionales.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| SPS-R | Autorización de Keuthen solo para el estudio de Barrios 2020; derechos del original y de la traducción por delimitar | No se carga por ahora; delimitar derechos antes de reproducirla |
| SPIS y SPIS-S | Artículo español con licencia CC BY 4.0; derechos del original por delimitar | No se carga por ahora |
| MIDAS, NE-YBOCS, SP-SAS, Skin Picking Reward Scale, SPD-D, CGI | Sin versión española localizada, condiciones sin verificar o medida de ensayos | No se usan |
| Fotos de las zonas | Datos de salud; no se toman ni se guardan sin acuerdo expreso | No se usan en Trazo |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| D-EXC-01 | Rascarse la piel: qué pasa y cómo vamos a trabajar | Documento | — |
| A-EXC-REG | Registro de episodios | App (entradas) | fecha, resultado, donde, senal, estilo, impulso, cuenta, respuesta, note |
| D-EXC-02 | Otra respuesta, cambios en el entorno y cuidado de la piel | Documento | — |
| A-EXC-HAB | Mi plan de hábito | App (ficha) | situaciones, senales, respuesta, quitar, cambios, barreras, curas, si_rasco, apoyo |
| D-EXC-03 | Tener el impulso sin obedecerlo | Documento | — |
| A-EXC-IMP | Practicar con el impulso | App (entradas) | fecha, donde, antes, note, permiso, hice, despues, paso |
| A-EXC-PLAN | Mi plan para los días difíciles | App (ficha) | me_sirve, mantener, riesgo, senales, desliz, me_digo, vida, cuando_pedir_sesion |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-EXC-SEM | Mi semana con el rascado | App (entradas) | fecha, conocidos, dias, tiempo, impulso, respuesta, instrumentos, heridas, infeccion, objetivo, vida, pensamientos |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| A-EXC-DERM | Mi piel y su tratamiento | App (ficha) | problema, quien, pauta, picor, brote, dudas |
| A-EXC-OTRA | Registro de la otra conducta | App (entradas) | fecha, conducta, veces, donde, cuenta, otra, herida |
| D-EXC-FAM | Para la familia o la pareja | Documento | — |
| A-EXC-FAM | Nuestros acuerdos | App (ficha) | pido, senal, dejar, juntos, dificil, revisar |
| A-EXC-NOCHE | Registro de la noche | App (entradas) | fecha, dormirme, manana, picor, recuerdo, barrera, molestia |
| D-EXC-REG | Cuando te rascas para calmar una emoción | Documento | — |
| A-EXC-EMO | Emoción y rascado | App (entradas) | fecha, emocion, intensidad, que, probe, despues, rasque, volvi, problema |
| A-EXC-COG | Los pensamientos que dan permiso | App (ficha) | permisos, cuando, respuesta, dejar, prediccion, resultado |
| A-MOD-PLAN | Plan y registro de la semana | App (entradas) | actividad, area, dia, hora, hecha, placer, dominio, que_lo_impidio |
| D-MOD-AC | La voz crítica y la voz que cuida | Documento | — |
| A-MOD-AC | Responder como a un amigo | App (entradas) | situacion, lo_que_me_dije, como_me_senti, lo_que_diria_a_un_amigo, tarea_bloqueada, tarea_hecha, interferencia |
