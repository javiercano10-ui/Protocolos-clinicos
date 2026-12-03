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
| Depresión mayor | 1.1 | — | #10 (SHA `53271b0`) | #14 (SHA `422dd15`, 7,6/10) | **Cerrado** tras dos rondas |
| Burnout | 1.1 | — | #11 (SHA `6f7d536`) | #15 (SHA `422dd15`, 7,7/10) | **Cerrado** tras dos rondas |
| TEPT | 1.1 | — | #12 | #16 (SHA `422dd15`, 7,5/10) | **Cerrado** tras dos rondas. El residuo C4 del Kit se ha corregido después, sin pedir otra ronda |
| TAG | 1.1 | — | #13 (SHA `6d077c0`) | #17 (SHA `422dd15`, solo H7) | **Cerrado.** Las correcciones de H1–H6 están en `a0030dffb724d4b1cde07592fcc845ccb2b2354f`, sin verificación externa. No se pide tercera ronda |
| Ansiedad social | 1.1 | — | #18 (SHA `9bfdcc1`, 7,3/10) | #19 (SHA `4e52cca`, 8,0/10) | **Cerrado** tras dos rondas. El residuo H03 (descripción del workflow de ACT) se corrigió después, sin pedir otra ronda |
| Agorafobia | 1.1 | `b6e42020fef1aaa0990d11823eba543d515291aa` | #20 (SHA `1f59337`, 7,6/10) | Pendiente | **Listo para reevaluación focal** de H01–H06 de #20, sobre el SHA indicado |
| Fobia específica | 1 | `2d7ee1551222e9635dfbb48ffc8a24fad59f4304` | — | — | **Listo para auditoría inicial.** Ciclo completo subido de una vez: protocolo, Kit, workflow con piezas y manual |
| Ansiedad por enfermedad | 1 | `7c394050ee194b2ec667cff8d028ad59cbc41b7d` | — | — | **Listo para auditoría inicial.** Ciclo completo subido de una vez: protocolo, Kit, workflow con piezas y manual |
| Insomnio | 1 | `08f553aff89ab90ad1ac85454008845d83b62b7f` | — | — | **Listo para auditoría inicial.** Ciclo completo subido de una vez. Incluye la ampliación del módulo compartido M-INS (diario con somnolencia y aviso de seguridad), que cambia también las piezas de los workflows 07-10 |
| Pánico, TOC, distimia, TLP, narcisista y anorexia | — | — | #1–#9 | — | Sin revisión pendiente. No auditar salvo que esta tabla lo pida |

Nota: la auditoría inicial de ansiedad social (#18) se hizo sobre `9bfdcc1`, cuando este archivo lo marcaba «En construcción». Sus hallazgos se han aplicado igualmente. **Recordatorio: comprobar este archivo antes de abrir cualquier revisión.** La auditoría inicial de agorafobia (#20) también se hizo sobre un corte «En construcción» (`1f59337`).
