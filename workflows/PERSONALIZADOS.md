# Workflows personalizados por paciente

Además del workflow de cada protocolo («Protocolo · <nombre>»), se puede montar **un workflow a medida para un paciente** («Paciente · <código>»). Combina las fases, los módulos y las piezas de cualquier protocolo del repo. No hacen falta piezas nuevas.

> **Este repo es público.** El JSON, el SQL y la ficha de un paciente **nunca** se guardan aquí. `.gitignore` ignora `pacientes/` y `*.paciente.json` como red de seguridad, pero lo correcto es trabajar en una carpeta fuera del repo.

## Herramientas

| Script | Para qué |
| --- | --- |
| `_motor/catalogo.py` | Ver qué hay: todos los protocolos con sus bloques y su papel (`--protocolo 04,29` para ver sus pasos, `--buscar ira` para buscar por tema, `--piezas` para el índice de piezas) |
| `_motor/personalizar.py` | Construir el workflow del paciente a partir de su JSON: `--paciente RUTA.json --salida CARPETA_FUERA_DEL_REPO` |

`personalizar.py` reutiliza `construir.py`, así que las piezas, el HTML y los carriles son los mismos que en los protocolos. Además comprueba:

- que existen las piezas y que los tests están **cargados** en Trazo (estado `ya_en_trazo` o `cargado_privado` en el catálogo, o tests de serie de Trazo). Así no se repite el «Test no disponible» del TLP;
- que ninguna pieza nueva queda vacía: las apps necesitan intro, al menos 2 campos con etiqueta y métricas que se puedan calcular; los documentos, título y 650 caracteres o más con 3 bloques de contenido, sin relleno;
- que ningún bloque se queda sin pasos y que toda pieza nueva se usa en algún paso;
- que el tipo de cada paso (app o documento) cuadra con la pieza;
- que hay un único bloque de inicio;
- que **no se nombra un diagnóstico sensible** (TLP, narcisista, anorexia, bulimia) en lo que ve el paciente, salvo en un módulo `M-DX` o si el JSON lleva `"dx_aceptado": true`.

## Formato del JSON del paciente

El formato es el mismo que el de `NN-*.json` (ver `CONTEXTO-WORKFLOWS-PARA-CLAUDE.md`), más estos campos:

- `codigo`: sin nombre ni datos identificativos. Solo letras, números y guiones. El workflow se llamará `Paciente · <codigo>`.
- `protocolo_base`: el protocolo de partida, para la ficha.
- `dx_aceptado`: `true` si el paciente conoce y acepta su diagnóstico.
- `palabras_sensibles` (opcional): términos extra que no deben salir en lo que ve el paciente.
- `clasificacion` (opcional): las necesidades del paciente `[{necesidad, evidencia, prioridad, respuesta}]`, que pasan a la ficha.
- `piezas_nuevas` (opcional): `{"apps": {"A-XXX-YYY": spec}, "docs": {"D-XXX-YYY": "# Título…"}}`, para actividades escritas para ese paciente. Viven en su JSON, fuera del repo.

La skill «sombrero-seleccionador» automatiza todo el proceso: clasifica las necesidades a partir de las transcripciones, compone el workflow y lo construye con este script.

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

- `personalizar.py` genera `<código>.trazoflow.zip` (con `--formato zip|sql|ambos`; por defecto, los dos): `manifest.json`, con los pasos en orden sin html, y `piezas/<id>.html`, con cada pieza una sola vez. Se carga en Trazo con **«Importar workflow (.zip)»**, que hace sus propias comprobaciones, y el script las repite antes de entregar el paquete.
- Mientras esa importación no esté publicada, el respaldo es el `.sql`, que carga Claude Code igual que los protocolos (ver `CARGA-TRAZO-PASO-A-PASO.md`), con `publicado = false` y siempre con confirmación previa.
- Cada paso guarda su HTML completo (unos 15 KB de media). Un workflow personalizado ocupa entre 0,5 y 1 MB sin comprimir antes de que Postgres lo comprima.
- Ver `ENCARGO-CLAUDE-CODE-ESPACIO-WORKFLOWS.md` para medir el espacio real y decidir si se borran las plantillas tras asignarlas o si se guardan las piezas una sola vez.
