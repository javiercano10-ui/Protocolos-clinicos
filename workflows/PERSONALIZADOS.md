# Workflows personalizados por paciente

Además del workflow de cada protocolo («Protocolo · <nombre>»), se puede montar **un workflow a medida para un paciente** («Paciente · <código>»). Combina las fases, los módulos y las piezas de cualquier protocolo del repo. No hacen falta piezas nuevas.

> **Este repo es público.** El JSON, el SQL y la ficha de un paciente **nunca** se guardan aquí. `.gitignore` ignora `pacientes/` y `*.paciente.json` como red de seguridad, pero lo correcto es trabajar en una carpeta fuera del repo.

## Herramientas

| Script | Para qué |
| --- | --- |
| `_motor/catalogo.py` | Ver qué hay: todos los protocolos con sus bloques y su papel (`--protocolo 04,29` para ver sus pasos, `--buscar ira` para buscar por tema, `--piezas` para el índice de piezas) |
| `_motor/personalizar.py` | Construir el workflow del paciente a partir de su JSON: `--paciente RUTA.json --salida CARPETA_FUERA_DEL_REPO` |

`personalizar.py` reutiliza `construir.py`, así que las piezas, el HTML y los carriles son los mismos que en los protocolos. Además comprueba:

- que existen las piezas y los tests;
- que el tipo de cada paso (app o documento) cuadra con la pieza;
- que hay un único bloque de inicio;
- que **no se nombra un diagnóstico sensible** (TLP, narcisista, anorexia, bulimia) en lo que ve el paciente, salvo en un módulo `M-DX` o si el JSON lleva `"dx_aceptado": true`.

## Formato del JSON del paciente

El formato es el mismo que el de `NN-*.json` (ver `CONTEXTO-WORKFLOWS-PARA-CLAUDE.md`), más estos campos:

- `codigo`: sin nombre ni datos identificativos. Solo letras, números y guiones. El workflow se llamará `Paciente · <codigo>`.
- `protocolo_base`: el protocolo de partida, para la ficha.
- `dx_aceptado`: `true` si el paciente conoce y acepta su diagnóstico.
- `palabras_sensibles` (opcional): términos extra que no deben salir en lo que ve el paciente.

Bloques:

- un único inicio (`al_dar_la_primera_cita`);
- fases numeradas (`P · 1 · …`);
- seguimiento (`al_alta`);
- paralelos con `"rol": "paralelo"`;
- módulos con `al_activar_M-XXX`, que llegan apagados.

## Criterios clínicos (resumen)

- Un protocolo base. El resto, con piezas de otros protocolos y módulos.
- Una pieza nueva por semana en la secuencia principal, más el registro. Si el paciente tiene otros recursos intensivos, todavía menos.
- No se duplica lo que lleva otro servicio: va como módulo apagado y se coordina.
- Si hay ideación suicida o autolesión, el plan de seguridad (`A-COM-02`) va como asignación suelta para la próxima sesión.

## Carga y espacio

- La carga en Trazo la hace Claude Code con el SQL generado, igual que los protocolos (ver `CARGA-TRAZO-PASO-A-PASO.md`), con `publicado = false` y siempre con confirmación previa.
- Cada paso guarda su HTML completo (unos 15 KB de media). Un workflow personalizado ocupa entre 0,5 y 1 MB sin comprimir antes de que Postgres lo comprima.
- Ver `ENCARGO-CLAUDE-CODE-ESPACIO-WORKFLOWS.md` para medir el espacio real y decidir si se borran las plantillas tras asignarlas o si se guardan las piezas una sola vez.
