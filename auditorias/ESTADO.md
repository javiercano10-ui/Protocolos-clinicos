# Estado de las auditorías: qué versión auditar y cuándo

Este archivo manda sobre la fecha de los commits. **Antes de abrir o terminar una revisión, compruébalo aquí.** Sirve para no gastar revisiones en versiones a medio subir o ya superadas.

## Reglas

1. **Solo se audita un protocolo cuyo estado lo pida:** «Listo para auditoría inicial» o «Listo para reevaluación focal». Los estados «En construcción» y «Cerrado» no se auditan.
2. **Se audita el SHA indicado en la tabla**, no el último commit de `main`. Si llega un commit nuevo durante la revisión, no se cambia de SHA: se termina con el indicado.
3. **Un protocolo se sube en dos tandas.** Desde duelo prolongado (decisión de Javier, 3 de diciembre de 2026): la primera tanda es el protocolo y el Kit, terminados, y es la que se audita («Listo para auditoría inicial»). El workflow, las piezas y el manual se escriben después, sobre el protocolo ya corregido, y no se auditan. Los protocolos anteriores siguen con la regla con la que se subieron.
4. **Una sola revisión para los protocolos nuevos** (desde duelo prolongado): tras aplicar la auditoría inicial, el protocolo queda «Cerrado tras una revisión», sin reevaluación focal. Para los anteriores, máximo dos rondas por versión: la auditoría inicial y una reevaluación focal que solo comprueba los hallazgos de la primera. Después, el protocolo queda «Cerrado».
5. **Un commit que no toca `protocolos/NN-*.md` ni `kit/*.json` no abre auditoría.** Eso incluye workflows, manuales, hoja de ruta, catálogo y formación, aunque sean del mismo protocolo.
6. **Solo se reabre un protocolo cerrado si Javier lo pide en esta tabla**, con una versión mayor (por ejemplo, v2) por un cambio sustancial de población, núcleo o alcance.

## Tabla de estado (actualizada el 03-12-2026)

| Protocolo | Versión vigente | SHA a auditar | Auditoría inicial | Reevaluación focal | Estado |
|---|---|---|---|---|---|
| Depresión mayor | 1.1 | — | #10 (SHA `53271b0`) | #14 (SHA `422dd15`, 7,6/10) | **Cerrado** tras dos rondas |
| Burnout | 1.1 | — | #11 (SHA `6f7d536`) | #15 (SHA `422dd15`, 7,7/10) | **Cerrado** tras dos rondas |
| TEPT | 1.1 | — | #12 | #16 (SHA `422dd15`, 7,5/10) | **Cerrado** tras dos rondas. El residuo C4 del Kit se ha corregido después, sin pedir otra ronda |
| TAG | 1.1 | — | #13 (SHA `6d077c0`) | #17 (SHA `422dd15`, solo H7) | **Cerrado.** Las correcciones de H1–H6 están en `a0030dffb724d4b1cde07592fcc845ccb2b2354f`, sin verificación externa. No se pide tercera ronda |
| Ansiedad social | 1.1 | — | #18 (SHA `9bfdcc1`, 7,3/10) | #19 (SHA `4e52cca`, 8,0/10) | **Cerrado** tras dos rondas. El residuo H03 (descripción del workflow de ACT) se corrigió después, sin pedir otra ronda |
| Agorafobia | 1.1 | — | #20 (SHA `1f59337`, 7,6/10) | #21 (SHA `b6e4202`, 8,0/10) | **Cerrado** tras dos rondas. Los residuos de H01, H02, H03 y H05 se corrigieron después en `c115dea`, sin pedir otra ronda |
| Fobia específica | 1.1 | — | #22 (SHA `2d7ee15`, 7,7/10) | #27 (SHA `c115dea`, 8,5/10) | **Cerrado** tras dos rondas. Los residuos de H01, H02 y H04 se corrigieron después en `8b0fe1f`, sin pedir otra ronda |
| Ansiedad por enfermedad | 1.1 | — | #23 (SHA `7c39405`, 7,9/10) | #26 (SHA `86d5ef4`, 8,3/10) | **Cerrado** tras dos rondas. Los residuos de H01, H02, H05 y H06 se corrigieron después en `050a5d0`, sin pedir otra ronda |
| Insomnio | 1.1 | — | #24 (SHA `08f553a`, 7,9/10) | #25 (SHA `b83cde8`, 8,4/10) | **Cerrado** tras dos rondas. Los residuos de H01, H02 y H06 y los secundarios se corrigieron después en `050a5d0`, sin pedir otra ronda |
| Duelo prolongado | 1.1 | — | #28 (SHA `5d7f232`, 7,7/10) | No se pide (una sola revisión) | **Cerrado tras una revisión.** H1–H7 aplicados en `86cd894`, junto con el workflow y el manual |
| Trastorno adaptativo | 1.1 | — | #29 (SHA `664c1d2`, 7,9/10) | No se pide (una sola revisión) | **Cerrado tras una revisión.** H01–H06 aplicados en `4325fab`, junto con el workflow y el manual |
| Estrés agudo | 1.1 | — | #30 (SHA `1b54d2e`, 8,0/10) | No se pide (una sola revisión) | **Cerrado tras una revisión.** H01–H06 aplicados en `c34d7e6`, junto con el workflow y el manual |
| TDAH adulto | 1.1 | — | #31 (SHA `4b45dea`, 7,9/10) | No se pide (una sola revisión) | **Cerrado tras una revisión.** H01–H06 aplicados en `0e68b9f`, junto con el workflow y el manual |
| Trastorno dismórfico corporal | 1.2 (Kit) | `063e8b4f58385ec7c929aa2bba7d6eb505d2fac8` | [#33](https://github.com/javiercano10-ui/Protocolos-clinicos/issues/33) (7,8/10) y reevaluación [#34](https://github.com/javiercano10-ui/Protocolos-clinicos/issues/34) (8,5/10; H02 resuelto) | No se pide | **Cerrado tras dos rondas.** Residuos de #34 (H01, H04, H05 y H06, todos en el Kit) sincronizados en el SHA indicado. No se solicita otra auditoría |
| Tricotilomanía | 1.1 (Kit y workflow 1.2) | `e7df7a5c3c19d7eda9b677aa6d721611fec56b3a` | [#35](https://github.com/javiercano10-ui/Protocolos-clinicos/issues/35) (8,1/10) y reevaluación [#36](https://github.com/javiercano10-ui/Protocolos-clinicos/issues/36) (8,6/10) | No se pide | **Cerrado tras dos rondas.** Residuos de #36 (H02, H05 y R03) sincronizados en protocolo, Kit, piezas, workflow, manual y catálogo. No se solicita otra auditoría |
| Trastorno de excoriación | 1.1 (workflow 1.2) | — | [#37](https://github.com/javiercano10-ui/Protocolos-clinicos/issues/37) (SHA `e7df7a5`, 8,5/10) | [#38](https://github.com/javiercano10-ui/Protocolos-clinicos/issues/38) (SHA `c9f142f`, 8,9/10) | **Cerrado** tras dos rondas. Los residuos R01 y R02 de #38 se corrigieron después en `050a5d0`. No se solicita otra auditoría |
| Trastorno por atracón | 1.1 | `49e5ebb97864647af22c774f1656c552da8d2518` | [#39](https://github.com/javiercano10-ui/Protocolos-clinicos/issues/39) (SHA `3dc259f`, 8,2/10) | No se pide (una sola revisión) | **Cerrado tras una revisión.** H01–H07 aplicados en el SHA indicado, junto con el workflow y el manual. No se solicita otra auditoría. La reevaluación [#40](https://github.com/javiercano10-ui/Protocolos-clinicos/issues/40) (8,7/10) llegó sin pedirse; sus residuos R01–R03 se corrigieron en `d491569`, sin reabrir |
| Trastorno de síntomas somáticos | 1.1 | `d491569ad1d8927796d735365ca5eee46f62b6cb` | [#41](https://github.com/javiercano10-ui/Protocolos-clinicos/issues/41) (SHA `207ea0a`, 8,3/10) | No se pide (una sola revisión) | **Cerrado tras una revisión.** H01–H06 aplicados en el SHA indicado, junto con el workflow y el manual. No se solicita otra auditoría. La reevaluación [#42](https://github.com/javiercano10-ui/Protocolos-clinicos/issues/42) (8,8/10) llegó sin pedirse; sus residuos R01–R03 se corrigieron en `455103e`, sin reabrir |
| Trastorno neurológico funcional (conversión) | 1.1 | `455103eea07c6ccbbc60b5e1047138cc7a396217` | [#43](https://github.com/javiercano10-ui/Protocolos-clinicos/issues/43) (SHA `9b38d52`, 8,1/10) | No se pide (una sola revisión) | **Cerrado tras una revisión.** H01–H06 aplicados en el SHA indicado, junto con el workflow y el manual. No se solicita otra auditoría. La reevaluación [#44](https://github.com/javiercano10-ui/Protocolos-clinicos/issues/44) (8,7/10) llegó sin pedirse; sus residuos R01–R03 se corrigieron en `fe5104f`, sin reabrir |
| Trastorno de despersonalización / desrealización | 1.1 | `fe5104f7c6590adcd3a9dc94355df6cd294631fc` | [#45](https://github.com/javiercano10-ui/Protocolos-clinicos/issues/45) (SHA `f003135`, 8,1/10) | No se pide (una sola revisión) | **Cerrado tras una revisión.** H01–H07 aplicados en el SHA indicado, junto con el workflow y el manual. No se solicita otra auditoría |
| Amnesia disociativa | 1 | `ffa481efb3f84e026ab760db7d41ad7e26a50469` | Pendiente | No habrá (una sola revisión) | **Listo para auditoría inicial** del protocolo (`protocolos/27-amnesia-disociativa.md`) y el Kit (`kit/amnesia-disociativa.json`), sobre el SHA indicado. Workflow y manual se escribirán después de aplicar la revisión |
| Pánico, TOC, distimia, TLP, narcisista y anorexia | — | — | #1–#9 | — | Sin revisión pendiente. No auditar salvo que esta tabla lo pida |

Nota: la auditoría inicial de ansiedad social (#18) se hizo sobre `9bfdcc1`, cuando este archivo lo marcaba «En construcción». Sus hallazgos se han aplicado igualmente. **Recordatorio: comprobar este archivo antes de abrir cualquier revisión.** La auditoría inicial de agorafobia (#20) también se hizo sobre un corte «En construcción» (`1f59337`).

Nota (4 de diciembre de 2026): el commit `050a5d0` cambia el motor común de las apps (`workflows/_motor/registro.html`) y, con él, `workflows/dist/` y `workflows/carga/` de todos los protocolos. Es un cambio técnico para cerrar residuos de #25 y #38; **no abre revisión de ningún protocolo**.

Nota (4 de diciembre de 2026, segunda): `construir.py` acepta piezas externas (`workflows/piezas/externas/`, HTML incrustado tal cual). Cambio técnico del generador; ningún protocolo cambia y **no abre revisión**.
