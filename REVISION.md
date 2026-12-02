# Cómo revisar un protocolo

Guía para el revisor externo. Escribe en castellano, con frases cortas.

## Antes de empezar

Mira [`auditorias/ESTADO.md`](auditorias/ESTADO.md): dice qué protocolos se pueden auditar, qué SHA exacto y si toca auditoría inicial o reevaluación focal. Manda sobre la fecha de los commits. Si un protocolo está «En construcción» o «Cerrado», no abras una revisión.

## Qué revisar

1. **Cifras y citas.** Cada dato numérico (n, tasas, efectos, puntos de corte, fiabilidades) debe coincidir con la fuente original enlazada. Si no se puede comprobar, márcalo.
2. **Nivel de evidencia.** Que lo que se presenta como núcleo tenga el mejor respaldo disponible y que los módulos no se presenten como más sólidos de lo que son.
3. **Seguridad.** Riesgo suicida, autolesión, criterios de derivación y coordinación con psiquiatría.
4. **Coherencia interna.** Que la ficha del Kit, la línea de sesiones, los checkpoints y el JSON digan lo mismo.
5. **Licencias.** Que ningún instrumento con licencia restrictiva quede dentro del Kit o de Trazo sin permiso.
6. **Aplicabilidad.** El clínico trabaja solo, en consulta privada en España, sin equipo ni grupo propio.

## Cómo comunicar los hallazgos

- Un **issue por protocolo y revisión**, titulado `[Protocolo] Revisión AAAA-MM-DD`.
- Dentro, una lista de hallazgos con este formato:

| Campo | Contenido |
| --- | --- |
| Gravedad | Crítico / Importante / Moderado / Menor |
| Sección | Título de la sección del protocolo |
| Texto actual | Cita breve del protocolo |
| Problema | Qué está mal o falta |
| Propuesta | Cambio concreto |
| Fuente | Enlace a la fuente primaria que lo respalda |

- Para cambios de redacción concretos, abre un **pull request** sobre el archivo de `protocolos/` y, si afecta al Kit, también sobre `kit/`.
- Al final, un dictamen global (favorable, favorable con cambios, no favorable) y una nota de 0 a 10, como en la auditoría de TOC.

## Qué no hacer

- No inventar referencias ni cifras.
- No reescribir el protocolo entero: proponer cambios concretos.
- No incluir datos de pacientes.
