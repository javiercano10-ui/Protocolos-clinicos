# Carga en Trazo (instrucciones para Claude Code)

> **Actualización del 3 de diciembre de 2026:** Javier ha decidido cargar todos los tests como tests privados de su cuenta, solo para su uso clínico propio. Donde este documento dice que un test no se carga por su licencia, manda el procedimiento de `CARGA-TRAZO-PASO-A-PASO.md`, que conserva las condiciones específicas de cada ficha (por ejemplo, versión española autorizada identificada para las medidas de la APA).

Encargo de Javier: cargar en **su cuenta** de Trazo los workflows de los protocolos y los tests que puede usar como clínico. Los tests libres del todo van a la biblioteca común de todos los usuarios. Los workflows son para su uso clínico propio: **no se publican ni se venden** como parte de Trazo.

Repositorio de Trazo: `javiercano10-ui/trazo-ai`. Lee antes su `CLAUDE.md` y `APLICAR-AUDITORIA.md`. Javier no es desarrollador: explícale cada paso en castellano sencillo y confirma que funciona antes de seguir. **Usa solo datos ficticios en las pruebas.**

## Qué hay en esta carpeta

| Ruta | Qué es |
| --- | --- |
| `NN-*.json` | Definición de los workflows de cada protocolo (fuente). `00-comunes.json` son workflows de un paso para cualquier protocolo |
| `NN-*.md` | Ficha legible de cada protocolo (generada) |
| `piezas/apps/*.json` | Especificación de cada app (campos fijos, avisos de riesgo, métricas) |
| `piezas/docs/*.md` | Texto de cada documento de lectura |
| `_motor/registro.html` | Motor común de las apps: corre en el marco aislado del portal y usa el puente `trazo_request` / `trazo_progress` |
| `_motor/construir.py` | Genera `dist/` y `carga/` a partir de lo anterior (`pip install markdown`; `python3 workflows/_motor/construir.py`) |
| `dist/<ID>.html` | Cada pieza ya construida, para revisarla en el navegador |
| `carga/NN-*.sql` | SQL que inserta los workflows en la tabla `public.workflows` de la cuenta del clínico, con el HTML de cada paso dentro de `pasos` |
| `../tests/catalogo-tests.json` | Tests por ámbito de licencia: `global`, `privado`, `pendiente`, `fuera` |

## Orden de carga

Los workflows citan tests por `test_id`. Un test que no existe se muestra en el portal como «Test no disponible». Por eso van **primero los tests y después los workflows**.

### 1. Tests de la biblioteca común (`ambito: global`)

Ya están en `src/tests.js`: `phq-9`, `gad-7`, `phq-15`, `dass-21`, `who-5`, `alianza-breve`. Hay que añadir, con el mismo formato:

- `pcl-5`, `des-b` y `asrs-6`. Los usa el workflow de TLP; `pcl-5` también los módulos de TEPT.
- **El texto de los ítems se copia de la fuente oficial** indicada en `fuente_texto`, en la versión española que elija Javier, sin modificarlo y con la atribución que pide cada titular. No lo redactes ni lo traduzcas tú. Si no tienes el texto oficial, pídeselo a Javier y deja el test sin cargar.
- `alertaItems`, `max` y `bandas` solo si la fuente los define. Los datos del catálogo llevan `verificar_con_manual`.
- **WHO-5 (R6):** su licencia (CC BY-NC-SA) no permite el uso comercial sin permiso de la OMS. Avisa a Javier para que decida si pide permiso o lo pasa a ámbito privado.

### 2. Tests privados de la cuenta de Javier (`ambito: privado`)

Hoy los tests de Trazo están en el código y son iguales para todos. Hace falta una forma de tener tests **solo de una cuenta**. Propuesta (requisito R5):

- Tabla `tests_privados (id uuid, clinico_id uuid, test_id text, definicion jsonb, creado timestamptz)`, única por `(clinico_id, test_id)`.
- RLS: el clínico gestiona los suyos. El paciente puede leer los de su clínico (`exists` en `pacientes` con `paciente_user_id = auth.uid()` y el mismo `clinico_id`).
- El portal (`TestRunner` en `src/PortalPaciente.jsx`) busca primero en `TESTS` y, si no está, en `tests_privados`. `puntuar()` debe aceptar la definición (suma o media, bandas, `alertaItems`).
- El selector de tests del editor de workflows muestra los privados solo a su dueño, y duplicar un workflow nunca los copia a otra cuenta.
- Aplica el estilo de migraciones del repositorio y revisa la RLS como en la auditoría.

Después se cargan las definiciones de `apa-panico`, `apa-agorafobia`, `apa-nivel1`, `pdss-sr`, `docs`, `des-ii`, `qids-sr16`, `ede-q`, `cia`, `pid-5-bf`, `bat-12`, `itq` y `pswq`, **con el texto oficial que aporte Javier**. Sin texto oficial no se cargan. **Medidas APA (`apa-panico`, `apa-agorafobia`, `apa-nivel1`) y PDSS-SR:** la APA permite su uso clínico en papel o en el sistema propio del clínico, pero pide permiso para una aplicación comercial; no se cargan en Trazo hasta tener ese permiso por escrito (auditoría de Manus #20, H02). Lo mismo para la PDSS-SR mientras su permiso no esté acreditado. Los workflows de pánico, TOC, distimia, TNP, anorexia, burnout, TEPT y TAG los necesitan (ver la tabla de abajo).

Los tests `pendiente` y `fuera` **no se cargan**.

### 3. Workflows

Cada archivo de `carga/` es una transacción: borra los workflows de la cuenta con el mismo nombre y los inserta de nuevo con `publicado = false`. Se pueden volver a ejecutar sin duplicar.

1. Sustituye `__EMAIL_CLINICO__` por el correo de la cuenta de Javier (pídeselo; no lo adivines).
2. Ejecuta en orden: `00-comunes.sql`, `07-depresion-mayor.sql` y el resto. Cada archivo pesa entre 0,6 y 0,8 MB: mejor con la CLI (`psql` o `supabase db`) que pegándolo en el editor web.
3. Comprueba que todos los workflows tienen `publicado = false` y el `clinico_id` de Javier:
   `select nombre, publicado, jsonb_array_length(pasos) from public.workflows where clinico_id = (select id from auth.users where email = '…') order by nombre;`
4. Prueba con un **paciente ficticio**: asigna «TDM · 0 · Inicio» y «TDM · 1 · Activación conductual», abre el portal y rellena una app. Comprueba que el envío guarda en `respuestas.contenido.progreso` el estado con `pieza`, `entradas` o `ficha` y `metricas`.

| Protocolo | Tests que necesita | Ámbito |
| --- | --- | --- |
| Comunes, depresión mayor | phq-9, gad-7 | Ya en Trazo |
| Pánico | apa-panico, gad-7, phq-9 | apa-panico privado |
| TOC | docs, phq-9, gad-7 | docs privado |
| Distimia | phq-9, qids-sr16 | qids-sr16 privado |
| TLP | phq-9, gad-7, pcl-5, des-b | pcl-5 y des-b globales por cargar |
| TNP | phq-9, pid-5-bf, pcl-5 | pid-5-bf privado; pcl-5 global |
| Anorexia | phq-9, gad-7, ede-q, cia | ede-q y cia privados |
| Burnout | bat-12, phq-9, gad-7 | bat-12 privado (texto de la versión española de *Current Psychology*, 2025; sin modificar). Pasa a global solo si los autores confirman el uso en software comercial |
| TEPT | pcl-5, phq-9, itq, des-b | pcl-5 y des-b globales por cargar; itq privado (pasa a global si se confirma su uso en software) |
| TAG | gad-7, phq-9, pswq | pswq privado (PSWQ-11 español; confirmar derechos de la traducción) |
| Fobia específica | phq-9 | Ninguno nuevo en Trazo: la medida APA, en papel hasta tener permiso; BAT en sesión |
| Agorafobia | apa-agorafobia, phq-9, pdss-sr (si hay pánico) | apa-agorafobia y pdss-sr privados, ya en la lista; Mobility Inventory en papel |
| Ansiedad social | phq-9 | Ninguno nuevo en Trazo: SPIN y LSAS-SR tienen copyright y van en papel solo con permiso |
| Ansiedad por enfermedad | phq-9, phq-15 | Ninguno nuevo en Trazo (ambos ya están). El SHAI-18 no tiene licencia pública: papel solo con permiso de los autores y fuera de Trazo hasta tener permiso escrito para software |
| Insomnio | phq-9 | Ninguno nuevo en Trazo: el ISI y la Epworth requieren licencia de Mapi para software comercial; van en papel. El diario de sueño (A-MOD-INS) es propio y se amplió con somnolencia, aviso de seguridad y fármacos (cambia también en los workflows 07-10) |

Si algún test aún no se puede cargar, carga solo los protocolos cuyos tests ya existen y avisa a Javier.

## Requisitos de Trazo (para uso propio)

Por orden de prioridad:

| Id | Qué | Por qué |
| --- | --- | --- |
| R2 | Al enviar un test con `alerta` (ítem 9 del PHQ-9 > 0), mostrar al paciente en ese momento: 112 si está en peligro ahora, 024 si necesita hablar con alguien, y que el portal no es un canal de crisis | Regla de seguridad de los protocolos. Las apps de registro ya lo hacen dentro del marco; el test nativo no |
| R5 | Tests privados por cuenta | Para los tests de uso clínico propio (punto 2) |
| R1 | Test que se repite anclado a las citas (la víspera de cada sesión) | Hoy el PHQ-9 de cada sesión se asigna a mano («Común · PHQ-9 de la sesión») |
| R3 | Que el paciente pueda pausar o dejar un workflow desde el portal | Derecho a parar. Comprobar primero si ya existe |
| R4 | Que el Kit lea `respuestas.contenido.progreso.metricas` para mostrar el progreso | Las apps ya guardan campos fijos y métricas |

**Alertas al clínico:** siguen **desactivadas** hasta que Javier fije el circuito (horario, suplente, plazos) y haga las simulaciones, como en el protocolo de TLP v3.1. No las actives.

## Reglas que no se cambian

- `publicado = false` en todos estos workflows. No aparecen en la biblioteca común ni en el marketplace.
- No modificar el texto clínico de las piezas sin que Javier lo apruebe. Si hay que cambiar algo, se edita la fuente (`piezas/`) en el repositorio de protocolos y se vuelve a construir.
- Ningún test con licencia pendiente o comercial dentro de Trazo.
- El peso en anorexia no va por workflow: se toma en sesión.
