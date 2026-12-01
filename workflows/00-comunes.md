# Workflow del paciente · Comunes a todos los protocolos

Versión 1 · Protocolo: `workflows/README.md` · Archivo generado desde `00-comunes.json` por `_motor/construir.py`. No editar a mano.

Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.

Workflows de un paso para asignar sueltos desde cualquier protocolo.

## Qué se asigna y cuándo

| Workflow de Trazo | Cuándo se asigna | Pasos (demora en días desde el paso anterior) |
| --- | --- | --- |
| Común · Mi plan de seguridad | en_sesion_si_hay_riesgo | Mi plan de seguridad (A-COM-02) |
| Común · PHQ-9 de la sesión | dia_de_sesion_o_vispera | PHQ-9 (depresión) |
| Común · Mi paso de la semana | cuando_proceda | Mi paso de la semana (A-COM-08) |

## Piezas que usa

| Id | Pieza | Tipo | Lo que guarda para el Kit |
| --- | --- | --- | --- |
| A-COM-02 | Mi plan de seguridad | App (ficha) | senales_aviso, estrategias_propias, personas_lugares, personas_ayuda, profesionales, entorno_seguro, lo_que_me_importa |
| A-COM-08 | Mi paso de la semana | App (entradas) | objetivo, paso, hecho, que_paso, dificultad |
