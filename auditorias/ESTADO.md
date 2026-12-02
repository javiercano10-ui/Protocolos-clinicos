# Estado de las auditorías: qué versión auditar y cuándo

Este archivo manda sobre la fecha de los commits. **Antes de abrir o terminar una revisión, compruébalo aquí.** Sirve para no gastar revisiones en versiones a medio subir o ya superadas.

## Reglas

1. **Solo se audita un protocolo cuyo estado lo pida:** «Listo para auditoría inicial» o «Listo para reevaluación focal». Los estados «En construcción» y «Cerrado» no se auditan.
2. **Se audita el SHA indicado en la tabla**, no el último commit de `main`. Si llega un commit nuevo durante la revisión, no se cambia de SHA: se termina con el indicado.
3. **Un protocolo se sube en dos tandas:** primero el protocolo y el Kit, y después el workflow, las piezas y el manual. Mientras falte la segunda tanda, el estado es «En construcción». La auditoría inicial empieza solo cuando el ciclo está completo, para no gastar una ronda en una versión sin manual ni workflow.
4. **Máximo dos rondas por versión:** la auditoría inicial y una reevaluación focal que solo comprueba los hallazgos de la primera. Después, el protocolo queda «Cerrado».
5. **Un commit que no toca `protocolos/NN-*.md` ni `kit/*.json` no abre auditoría.** Eso incluye workflows, manuales, hoja de ruta, catálogo y formación, aunque sean del mismo protocolo.
6. **Solo se reabre un protocolo cerrado si Javier lo pide en esta tabla**, con una versión mayor (por ejemplo, v2) por un cambio sustancial de población, núcleo o alcance.

## Tabla de estado (actualizada el 02-12-2026)

| Protocolo | Versión vigente | SHA a auditar | Auditoría inicial | Reevaluación focal | Estado |
|---|---|---|---|---|---|
| Depresión mayor | 1.1 | `422dd15586690ea8b3a58a8abbaad3e2e319c83b` | #10 (SHA `53271b0`) | #14 (en curso) | Reevaluación focal en curso; al cerrarla, «Cerrado» |
| Burnout | 1.1 | `422dd15586690ea8b3a58a8abbaad3e2e319c83b` | #11 (SHA `6f7d536`) | #15 (en curso) | Reevaluación focal en curso; al cerrarla, «Cerrado» |
| TEPT | 1.1 | `422dd15586690ea8b3a58a8abbaad3e2e319c83b` | #12 | #16 (en curso) | Reevaluación focal en curso; al cerrarla, «Cerrado» |
| TAG | 1.1 | — | #13 (SHA `6d077c0`) | #17 (SHA `422dd15`, solo H7) | **Cerrado.** Las correcciones de H1–H6 están en `a0030dffb724d4b1cde07592fcc845ccb2b2354f`, sin verificación externa. No se pide tercera ronda |
| Ansiedad social | 1 | — | — | — | **En construcción** (protocolo y Kit subidos; faltan workflow y manual). No auditar hasta que este archivo diga «Listo para auditoría inicial» |
| Pánico, TOC, distimia, TLP, narcisista y anorexia | — | — | #1–#9 | — | Sin revisión pendiente. No auditar salvo que esta tabla lo pida |

Las reevaluaciones #14, #15 y #16 son válidas sobre `422dd15`, que ya contiene la versión 1.1 de esos tres protocolos. El commit posterior `a0030df` solo cambia TAG (y su dependencia M-LAB) y no las afecta.
