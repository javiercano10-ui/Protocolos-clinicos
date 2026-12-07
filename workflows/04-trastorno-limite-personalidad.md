# Workflow del paciente · Trastorno límite de la personalidad

Versión 1 · Protocolo: `protocolos/04-trastorno-limite-personalidad.md` · Archivo generado desde `04-trastorno-limite-personalidad.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

La tarjeta diaria va en un workflow paralelo de 12 semanas que se vuelve a asignar mientras dure el tratamiento. La medida principal (lista propia de criterios y CGI) la puntúa el clínico en el Kit, no va por workflow. Al marcar un dato de riesgo, la tarjeta muestra al paciente el 112 y el 024; las alertas al clínico siguen desactivadas.

## Workflow único: «Protocolo · Trastorno límite de la personalidad» (ese nombre solo lo ve el clínico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | Cómo funcionan las tareas entre sesiones (D-COM-01); PHQ-9 (depresión); GAD-7 (ansiedad); PCL-5 (estrés postraumático); DES-B (experiencias disociativas); Antes de empezar: tu historia en breve (A-COM-07) |
| Fase 1 · Psicoeducación y contrato | Secuencia principal (al completar el anterior) | Cómo usar la tarjeta diaria (D-TLP-TARJ); El análisis en cadena (D-TLP-CAD) +3; Análisis en cadena (A-TLP-CAD) |
| Fase 2 · Habilidades | Secuencia principal (al completar el anterior) | Atención plena: observar sin juzgar (D-TLP-MP); Tolerancia al malestar: habilidades para las crisis (D-MOD-DBT) +7; Análisis en cadena · práctica (A-TLP-CAD) +14; Regulación emocional (D-TLP-REG) +21; Efectividad interpersonal (D-TLP-INT) +42 |
| Fase 3 · Vida y relaciones | Secuencia principal (al completar el anterior) | Mi paso de la semana · 1 (A-COM-08); Mi paso de la semana · 2 (A-COM-08) +7; Mi paso de la semana · 3 (A-COM-08) +7; Mi paso de la semana · 4 (A-COM-08) +7; Mi paso de la semana · 5 (A-COM-08) +7; Mi paso de la semana · 6 (A-COM-08) +7 |
| Fase 4 · Cierre | Secuencia principal (al completar el anterior) | Mi plan de recaídas (A-TLP-PREV) |
| Seguimiento 12 meses | Secuencia principal (al completar el anterior) | Tu seguimiento: qué recibirás y cuándo (D-COM-04); PHQ-9 (depresión) · 3 meses +90; Revisión de mis señales de aviso · 3 meses (A-COM-05); PHQ-9 (depresión) · 6 meses +90; Revisión de mis señales de aviso · 6 meses (A-COM-05); PHQ-9 (depresión) · 12 meses +180; Revisión de mis señales de aviso · 12 meses (A-COM-05) |
| Tarjeta diaria (12 semanas) | En paralelo, por tiempo (empieza con la primera fase) | Tarjeta diaria · semana 1 (A-TLP-TARJ); Tarjeta diaria · semana 2 (A-TLP-TARJ) +7; Tarjeta diaria · semana 3 (A-TLP-TARJ) +7; Tarjeta diaria · semana 4 (A-TLP-TARJ) +7; Tarjeta diaria · semana 5 (A-TLP-TARJ) +7; Tarjeta diaria · semana 6 (A-TLP-TARJ) +7; Tarjeta diaria · semana 7 (A-TLP-TARJ) +7; Tarjeta diaria · semana 8 (A-TLP-TARJ) +7; Tarjeta diaria · semana 9 (A-TLP-TARJ) +7; Tarjeta diaria · semana 10 (A-TLP-TARJ) +7; Tarjeta diaria · semana 11 (A-TLP-TARJ) +7; Tarjeta diaria · semana 12 (A-TLP-TARJ) +7 |
| M-DX · Psicoeducación del diagnóstico | Módulo: llega apagado; se activa por paciente | El trastorno límite: qué es y qué sabemos de su tratamiento (D-TLP-PSI) |
| M-AC · Autocrítica | Módulo: llega apagado; se activa por paciente | La voz crítica y la voz que cuida (D-MOD-AC); Responder como a un amigo (A-MOD-AC); Responder como a un amigo · semana 2 (A-MOD-AC) +7 |
| M-EE · Aceptación y valores | Módulo: llega apagado; se activa por paciente | Hacer lo que importa aunque haya malestar (D-MOD-EE); Hacer lo que importa, con el malestar (A-MOD-EE); Hacer lo que importa, con el malestar · semana 2 (A-MOD-EE) +7 |
| M-EMDR · Entre sesiones | Módulo: llega apagado; se activa por paciente | Entre sesiones de EMDR: qué es normal y qué hacer (D-MOD-EMDR); Entre sesiones de EMDR · semana 1 (A-MOD-EMDR); Entre sesiones de EMDR · semana 2 (A-MOD-EMDR) +7; Entre sesiones de EMDR · semana 3 (A-MOD-EMDR) +7 |
| M-TEPT · PCL-5 | Módulo: llega apagado; se activa por paciente | PCL-5 · inicio del módulo; PCL-5 · 1 mes +30; PCL-5 · 2 meses +30 |

## Asignaciones sueltas

- **plan_seguridad:** Mi plan de seguridad (A-COM-02): se rellena en sesión si hay ideación o autolesión y se deja asignado para que el paciente lo tenga a mano.

## Fuera de Trazo

| Medida | Motivo | Uso |
| --- | --- | --- |
| BSL-23 | Solo uso no comercial (ZI de Mannheim) | Pendiente de permiso |
| C-SSRS | Pendiente de aclarar con Columbia y Clario | Papel o historia propia |
| Lista propia de criterios, CGI | Las puntúa el clínico | Kit |
| AUDIT, MSI-BPD | Licencia sin verificar | Entrevista |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-COM-01 | Cómo funcionan las tareas entre sesiones | Documento | — |
| A-COM-07 | Antes de empezar: tu historia en breve | App (ficha) | motivo, desde_cuando, que_cambio, como_afecta, tratamientos_previos, medicacion, salud_fisica, consumo, convivencia, apoyos, que_espero |
| A-TLP-TARJ | Tarjeta diaria | App (entradas) | fecha, ideacion, impulso_autolesion, autolesion, intento, urgencias, otras_conductas, emocion, intensidad, habilidades, ayudaron, paso_objetivo |
| D-TLP-TARJ | Cómo usar la tarjeta diaria | Documento | — |
| D-TLP-CAD | El análisis en cadena | Documento | — |
| A-TLP-CAD | Análisis en cadena | App (entradas) | conducta, vulnerabilidad, desencadenante, eslabones, consecuencias, donde_cortar, reparar |
| D-TLP-MP | Atención plena: observar sin juzgar | Documento | — |
| D-MOD-DBT | Habilidades para los momentos de crisis | Documento | — |
| D-TLP-REG | Regulación emocional | Documento | — |
| D-TLP-INT | Efectividad interpersonal | Documento | — |
| A-COM-08 | Mi paso de la semana | App (entradas) | objetivo, paso, hecho, que_paso, dificultad |
| A-TLP-PREV | Mi plan de recaídas | App (ficha) | senales, habilidades, relaciones_trabajo, plan_seguridad, como_volver |
| D-COM-04 | Tu seguimiento: qué recibirás y cuándo | Documento | — |
| A-COM-05 | Revisión de mis señales de aviso | App (ficha) | como_estoy, senales_presentes, cuales, plan_usado, pensar_hacerme_dano, quiero_cita |
| D-TLP-PSI | El trastorno límite: qué es y qué sabemos de su tratamiento | Documento | — |
| D-MOD-AC | La voz crítica y la voz que cuida | Documento | — |
| A-MOD-AC | Responder como a un amigo | App (entradas) | situacion, lo_que_me_dije, como_me_senti, lo_que_diria_a_un_amigo, tarea_bloqueada, tarea_hecha, interferencia |
| D-MOD-EE | Hacer lo que importa aunque haya malestar | Documento | — |
| A-MOD-EE | Hacer lo que importa, con el malestar | App (entradas) | valor, accion, disposicion, malestar, la_hice, que_aprendi |
| D-MOD-EMDR | Entre sesiones de EMDR: qué es normal y qué hacer | Documento | — |
| A-MOD-EMDR | Entre sesiones de EMDR | App (entradas) | fecha, intrusiones, malestar, suenos, que_noto, desbordado, pensar_hacerme_dano |
