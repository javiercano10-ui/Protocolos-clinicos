# Workflow del paciente · Complemento tDCS

Versión 1.0 · Protocolo: `protocolos/35-complemento-tdcs.md` · Archivo generado desde `35-complemento-tdcs.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

No es un protocolo de trastorno: es un complemento transversal que se asigna ADEMÁS del protocolo del paciente, solo cuando se cumplen los criterios de entrada de protocolos/35-complemento-tdcs.md (decisión con HAM-D-17 en papel, en sesión). El bloque de inicio se asigna el día que se decide añadir tDCS, no al dar la primera cita: lleva «al_dar_la_primera_cita» solo porque construir.py exige exactamente un inicio. Mientras dure este workflow, no asignar además «Común · PHQ-9 de la sesión», porque el PHQ-9 semanal ya va en paralelo. Trazo no tiene disparos por puntuación (CONTEXTO §5): la regla de retirada de la semana 6 la aplica el clínico con la tabla del protocolo; queda pedido calcularla en el Kit (PENDIENTE-CLAUDE-CODE). Ninguna pieza nombra un diagnóstico, para poder usarlo también con pacientes del protocolo 04.

## Workflow único: «Protocolo · Complemento tDCS» (ese nombre solo lo ve el clínico)

Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:

| Bloque | Dónde va | Pasos (demora en días) |
| --- | --- | --- |
| Inicio | Secuencia principal (al completar el anterior) | La estimulación con corriente suave: qué es y qué puedes esperar (D-NEU-01); Antes de empezar con el casco: comprobación de seguridad (A-NEU-SEG); PHQ-9 (ánimo) · antes de empezar |
| Fase 1 · Empezar con el casco | Secuencia principal (al completar el anterior) | Usar el casco con seguridad (D-NEU-02) |
| Fase 2 · Revisión de la semana 6 | Secuencia principal (al completar el anterior) | Revisión: ¿cómo te está yendo con el casco? (A-NEU-REV) +40 |
| Al terminar con el casco | Secuencia principal (al completar el anterior) | Al terminar con el casco (A-NEU-FIN) +28; PHQ-9 (ánimo) · al terminar; PHQ-9 (ánimo) · un mes después +30 |
| Mi semana con el casco | En paralelo, por tiempo (empieza con la primera fase) | Mi semana con el casco · semana 1 (A-NEU-SEM) +7; Mi semana con el casco · semana 2 (A-NEU-SEM) +7; Mi semana con el casco · semana 3 (A-NEU-SEM) +7; Mi semana con el casco · semana 4 (A-NEU-SEM) +7; Mi semana con el casco · semana 5 (A-NEU-SEM) +7; Mi semana con el casco · semana 6 (A-NEU-SEM) +7; Mi semana con el casco · semana 7 (A-NEU-SEM) +7; Mi semana con el casco · semana 8 (A-NEU-SEM) +7; Mi semana con el casco · semana 9 (A-NEU-SEM) +7; Mi semana con el casco · semana 10 (A-NEU-SEM) +7 |
| PHQ-9 semanal | En paralelo, por tiempo (empieza con la primera fase) | PHQ-9 (ánimo) · semana 1 +7; PHQ-9 (ánimo) · semana 2 +7; PHQ-9 (ánimo) · semana 3 +7; PHQ-9 (ánimo) · semana 4 +7; PHQ-9 (ánimo) · semana 5 +7; PHQ-9 (ánimo) · semana 6 +7; PHQ-9 (ánimo) · semana 7 +7; PHQ-9 (ánimo) · semana 8 +7; PHQ-9 (ánimo) · semana 9 +7; PHQ-9 (ánimo) · semana 10 +7 |
| Dejar el casco | Módulo: llega apagado; se activa por paciente | Dejar el casco (D-NEU-03) |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| D-NEU-01 | La estimulación con corriente suave: qué es y qué puedes esperar | Documento | — |
| A-NEU-SEG | Antes de empezar con el casco: comprobación de seguridad | App (ficha) | convulsiones, metal_cabeza, implante_electronico, piel_frente, embarazo, energia_alta, lesion_cabeza, medicacion, dudas |
| D-NEU-02 | Usar el casco con seguridad | Documento | — |
| A-NEU-REV | Revisión: ¿cómo te está yendo con el casco? | App (ficha) | cambio, que_notas, facilidad, seguir, comentario |
| A-NEU-FIN | Al terminar con el casco | App (ficha) | balance, que_ayudo, molestias, mantener |
| A-NEU-SEM | Mi semana con el casco | App (entradas) | fecha, sesiones, piel, dolor_cabeza, animo, aceleracion, otras_molestias, comentario |
| D-NEU-03 | Dejar el casco | Documento | — |
