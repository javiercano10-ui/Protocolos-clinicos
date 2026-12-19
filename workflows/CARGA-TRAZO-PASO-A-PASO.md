# Encargo para Claude Code: cargar los workflows de los protocolos en la cuenta de Javier en Trazo

Javier Cano (psicólogo, no desarrollador) quiere ver en **su propia cuenta de Trazo** los workflows de sus protocolos clínicos. Hasta hoy no se ha cargado ninguno. Este documento dice qué cargar, en qué orden, cómo comprobarlo y qué no tocar. Explícale cada paso en castellano sencillo, pide confirmación antes de cualquier escritura en la base de datos y confirma que cada paso funciona antes de pasar al siguiente.

## 0. Antes de empezar

1. **Repositorios.**
   - Trazo: `javiercano10-ui/trazo-ai`. Lee primero su `CLAUDE.md` (y `APLICAR-AUDITORIA.md` si existe) para conocer el esquema, las migraciones y la RLS.
   - Protocolos: `javiercano10-ui/Protocolos-clinicos`. Haz `git pull` para tener la última versión. Todo lo que hay que cargar está en `workflows/carga/*.sql`, ya generado. **No lo regeneres ni lo edites a mano.**
2. **Datos que debes pedir a Javier (no los adivines):**
   - El **correo de su cuenta de Trazo** (el del usuario clínico en `auth.users`).
   - Cómo conectar con la base de datos de producción de Supabase: proyecto enlazado con `supabase link` o la cadena de conexión de Postgres. Si te la da, **no la escribas en ningún archivo del repositorio ni la muestres en la respuesta**; úsala como variable de entorno (`export DATABASE_URL=...`).
3. **Comprueba el esquema real** antes de nada (solo lectura):
   ```sql
   select column_name, data_type from information_schema.columns
   where table_schema = 'public' and table_name = 'workflows' order by ordinal_position;
   ```
   Los SQL esperan, como mínimo, las columnas `clinico_id` (uuid, referencia a `auth.users.id`), `nombre` (text), `descripcion` (text), `pasos` (jsonb) y `publicado` (boolean). Si falta alguna o se llama distinto, **para y explícaselo a Javier**; no adaptes los SQL sin su visto bueno.
4. **Comprueba que el correo existe** (solo lectura):
   ```sql
   select id, email from auth.users where email = '<correo de Javier>';
   ```
   Debe devolver exactamente una fila. Si no, para.
5. **Mira qué tiene ya** (solo lectura), para no pisar nada suyo:
   ```sql
   select nombre, publicado, jsonb_array_length(pasos) as pasos
   from public.workflows
   where clinico_id = (select id from auth.users where email = '<correo de Javier>')
   order by nombre;
   ```
   Los SQL **borran y vuelven a crear** los workflows de su cuenta **con el mismo nombre exacto** (por ejemplo, «TDM · 0 · Inicio»). Si Javier ya tiene algún workflow propio con un nombre igual a uno de la carga, avísale antes de seguir.

## 1. Cómo funcionan los archivos de carga

- Hay un archivo por protocolo: `00-comunes.sql`, `01-trastorno-de-panico.sql` … `34-bulimia.sql` y `35-complemento-tdcs.sql`.
- Cada uno es **una transacción** (`begin; … commit;`): o entra entero o no entra nada.
- Contienen el marcador `__EMAIL_CLINICO__`. Hay que sustituirlo por el correo de Javier **en una copia temporal fuera del repositorio**, nunca en el archivo original:
  ```bash
  mkdir -p /tmp/carga-trazo
  sed 's/__EMAIL_CLINICO__/<correo de Javier>/g' workflows/carga/00-comunes.sql > /tmp/carga-trazo/00-comunes.sql
  ```
- Todos los workflows quedan con `publicado = false`: **son privados de Javier**. No aparecen en la biblioteca común ni en el marketplace.
- Se pueden ejecutar más de una vez sin duplicar (borran antes los del mismo nombre).
- Pesan entre 0,6 y 1 MB porque llevan dentro el HTML de cada app y documento. Ejecútalos con `psql` (`psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f archivo.sql`), no pegándolos en el editor web de Supabase.
- Se insertan con la conexión directa a la base de datos, que no pasa por la RLS. Por eso es tan importante el correo correcto: decide de quién son los workflows.

## 2. Decisión de Javier sobre los tests (3 de diciembre de 2026)

Javier ha decidido cargar **todos los tests del catálogo como tests privados de su cuenta**, para su uso clínico propio, sin uso comercial ni distribución. Consecuencias:

- Los tests con `ambito: global` en `tests/catalogo-tests.json` (libres del todo) van a la biblioteca común, como hasta ahora: `pcl-5`, `des-b` y `asrs-6` son los que faltan.
- **Todos los demás** (`privado`, `pendiente`, `fuera`, `revisar`) van **solo a su cuenta**, nunca a la biblioteca común ni al marketplace. Ningún otro clínico debe poder verlos ni copiarlos, tampoco al duplicar un workflow.
- La situación de licencia de cada uno sigue registrada en el catálogo. La decisión y la responsabilidad sobre esas licencias son de Javier. Si algún día Trazo los ofrece a otros usuarios, hay que volver a revisar las licencias.

### 2.1 Infraestructura de tests privados (requisito R5)

Si Trazo aún no la tiene, hay que crearla primero (detalle en `workflows/CARGA-CLAUDE-CODE.md`, sección 2):

- Tabla `tests_privados (id uuid, clinico_id uuid, test_id text, definicion jsonb, creado timestamptz)`, única por `(clinico_id, test_id)`.
- RLS: el clínico gestiona los suyos; el paciente solo lee los de su clínico.
- El portal busca el `test_id` primero en los tests comunes y después en los privados del clínico del paciente; `puntuar()` acepta la definición (suma o media, inversos, subescalas, bandas, `alertaItems`).
- El editor de workflows muestra los privados solo a su dueño.
- Sigue el estilo de migraciones del repositorio, revisa la RLS y pruébalo con datos ficticios **antes** de cargar ningún test real.

### 2.2 Cómo se carga cada test

- **El texto de los ítems, las opciones de respuesta y las instrucciones se copian de la fuente oficial que aporte Javier** (PDF del manual, artículo de validación española o formulario del titular), en la versión española que él elija, sin modificarlo y con la atribución del titular en la definición. **No lo redactes, no lo traduzcas y no lo reconstruyas de memoria.** Si falta la fuente, el test se queda sin cargar y se apunta en la lista de pendientes.
- **Las condiciones específicas del catálogo se conservan.** Que un test vaya a la cuenta privada no sustituye su habilitación: si su ficha exige identificar una versión española autorizada (por ejemplo `apa-fobia-especifica` y las demás medidas de gravedad de la APA), no se carga ni se administra hasta identificarla y anotar por qué el uso queda cubierto. Una fuente oficial no es lo mismo que una autorización de traducción. Si falta, el protocolo usa su alternativa (en fobia específica: prueba de aproximación, objetivos y entrevista).
- Puntuación, inversos, subescalas y bandas: solo los de esa fuente. Lo que el catálogo marca como `verificar_con_manual` se comprueba contra el manual antes de activarlo.
- **Ítems de riesgo** (ideación suicida o autolesión, por ejemplo en PHQ-9, BSL-23 y C-SSRS) llevan `alertaItems`. Al enviarlos, el paciente debe ver en ese momento: 112 si está en peligro ahora, 024 si necesita hablar con alguien, y que el portal no es un canal de crisis (requisito R2). Las alertas al clínico siguen desactivadas.
- **No se cargan como test para el paciente** las entrevistas o escalas que aplica el clínico: CAPS-5, EGS-R, C-SSRS en versión de entrevista, Y-BOCS (la versión de entrevista) y STOP-Bang (lleva medidas físicas). Se usan en sesión.
- Los paquetes del catálogo (`fobia-cuestionarios-por-tipo`, `acq-bsq`) se cargan como tests separados, uno por cuestionario.
- Registra en `tests/catalogo-tests.json`, en una rama o un commit aparte, qué tests quedaron cargados (`cargado_en_trazo: "privado_cuenta_javier"`) y cuáles siguen sin fuente.

Orden recomendado (primero los que piden los workflows):

| Prioridad | Tests | Para qué |
| --- | --- | --- |
| 1 | `pcl-5`, `des-b` (comunes, libres); `apa-panico`, `apa-agorafobia`, `docs`, `qids-sr16`, `pid-5-bf`, `ede-q`, `cia`, `bat-12`, `pswq` (privados) | Los citan los workflows de pánico, TOC, distimia, TLP, narcisista, anorexia, burnout, TEPT, TAG y agorafobia |
| 2 | `shai-18`, `isi`, `spin`, `lsas`, `pdss-sr`, `wsas`, `apa-nivel1`, `itq`, `des-ii`, `asrs-6`, `who-5`, `epworth` | Instrumentos principales o secundarios de los protocolos, hoy en papel |
| 3 | El resto del catálogo | Secundarios y opcionales |

## 3. Workflows: se cargan los 36 archivos

Con los tests ya cargados, ejecuta **todos** los archivos de `workflows/carga/`, en este orden: `00-comunes.sql` primero y después de `01` a `34`. Si a algún test de la prioridad 1 aún le falta la fuente, el workflow se puede cargar igualmente: ese paso mostrará «Test no disponible» hasta que se añada. Díselo a Javier.

Procedimiento para cada archivo:

1. Crea la copia con el correo sustituido (sección 1).
2. **Pide a Javier que confirme** antes de ejecutar el primero. Después puedes seguir con los demás si el primero ha ido bien y él está de acuerdo.
3. Ejecuta: `psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f /tmp/carga-trazo/<archivo>`.
4. Si da error, para, no reintentes a ciegas y explícale el error.
5. Comprueba (sección 4).

| Archivo | Workflows (desde el 3 dic 2026: uno por protocolo) | Tests que usa |
| --- | --- | --- |
| `00-comunes.sql` | 3 | phq-9 |
| `01-trastorno-de-panico.sql` | 12 | phq-9, gad-7, apa-panico |
| `02-toc.sql` | 12 | phq-9, gad-7, docs |
| `03-distimia.sql` | 12 | phq-9, qids-sr16 |
| `04-trastorno-limite-personalidad.sql` | 11 | phq-9, gad-7, pcl-5, des-b |
| `05-trastorno-narcisista.sql` | 12 | phq-9, pcl-5, pid-5-bf |
| `06-anorexia-nerviosa.sql` | 11 | phq-9, gad-7, ede-q, cia |
| `07-depresion-mayor.sql` | 13 | phq-9, gad-7 |
| `08-burnout.sql` | 15 | phq-9, gad-7, bat-12 |
| `09-tept.sql` | 14 | phq-9, pcl-5 |
| `10-tag.sql` | 15 | phq-9, gad-7, pswq |
| `11-ansiedad-social.sql` | 13 | phq-9 |
| `12-agorafobia.sql` | 13 | phq-9, apa-agorafobia |
| `13-fobia-especifica.sql` | 9 | phq-9 |
| `14-ansiedad-por-enfermedad.sql` | 12 | phq-9, phq-15 |
| `15-insomnio.sql` | 12 | phq-9 |
| `16-duelo-prolongado.sql` | 16 | phq-9 |
| `17-trastorno-adaptativo.sql` | 15 | phq-9, gad-7 |
| `18-estres-agudo.sql` | 17 | phq-9, gad-7, pcl-5 |
| `19-tdah-adulto.sql` | 14 | phq-9, gad-7, asrs-6 |
| `20-trastorno-dismorfico-corporal.sql` | 14 | phq-9, gad-7 |
| `21-tricotilomania.sql` | 15 | phq-9, gad-7 |
| `22-excoriacion.sql` | 15 | phq-9, gad-7 |
| `23-atracones.sql` | 15 | phq-9, gad-7 (ede-q y cia solo como asignación suelta, con la licencia de ese uso acreditada) |
| `24-sintomas-somaticos.sql` | 16 | phq-15, phq-9, gad-7 |
| `25-trastorno-neurologico-funcional.sql` | 18 | phq-9, gad-7 (des-b y pcl-5 solo como asignación suelta, con sus módulos) |
| `26-despersonalizacion-desrealizacion.sql` | 15 | phq-9, gad-7 (des-b y pcl-5 solo como asignación suelta) |
| `27-amnesia-disociativa.sql` | 17 | phq-9, gad-7 (pcl-5 solo como asignación suelta) |
| `28-pesadillas.sql` | 11 | phq-9, gad-7 (pcl-5 solo como asignación suelta) |
| `29-explosivo-intermitente.sql` | 13 | phq-9, gad-7 (el AUDIT, en papel) |
| `30-juego.sql` | 14 | phq-9, gad-7 (el AUDIT, en papel) |
| `31-evitativo.sql` | 14 | phq-9, gad-7, pid-5-bf (el AUDIT, en papel) |
| `32-dependiente.sql` | 14 | phq-9, gad-7, pid-5-bf (el AUDIT, en papel) |
| `33-obsesivo-compulsivo-personalidad.sql` | 12 | phq-9, gad-7 (el AUDIT, en papel) |
| `34-bulimia.sql` | 15 | phq-9, gad-7, ede-qs, cia, pcl-5; asrs-6 suelto (el AUDIT y la C-SSRS, en papel) |
| `35-complemento-tdcs.sql` | 7 | phq-9 (HAM-D-17 y cribado de hipomanía, en papel o entrevista) |

Los workflows de cada protocolo citan solo los tests de esta tabla. Los demás tests privados (prioridades 2 y 3) quedan disponibles para que Javier los asigne a mano o los añada a sus workflows.

## 4. Comprobaciones después de cargar

Solo lectura:

```sql
-- 1. Todo es de Javier y privado
select count(*) as total,
       count(*) filter (where publicado) as publicados,
       count(distinct nombre) as nombres_distintos
from public.workflows
where clinico_id = (select id from auth.users where email = '<correo de Javier>');
-- publicados debe ser 0 y total = nombres_distintos (sin duplicados)

-- 2. Ningún paso de app o documento sin contenido
select w.nombre, p->>'titulo' as paso
from public.workflows w, jsonb_array_elements(w.pasos) p
where w.clinico_id = (select id from auth.users where email = '<correo de Javier>')
  and p->>'tipo' <> 'test' and coalesce(p->>'html', '') = '';
-- debe devolver 0 filas

-- 3. Resumen por protocolo (prefijo del nombre)
select split_part(nombre, ' · ', 1) as protocolo, count(*) as workflows, sum(jsonb_array_length(pasos)) as pasos
from public.workflows
where clinico_id = (select id from auth.users where email = '<correo de Javier>')
group by 1 order by 1;
```

Cifras esperadas tras cargar los 36 archivos: 41 workflows (35 «Protocolo · …», 3 comunes y los tests «de la sesión» de burnout, TEPT y TAG), ninguno publicado y ningún paso vacío. Cada SQL borra también los nombres de la versión antigua por bloques («IN · 0 · Inicio», …), así que no quedan duplicados. Si Javier ya tenía workflows propios, el total será mayor; compara solo los de la carga.

## 5. Prueba en el portal con un paciente ficticio

1. Pide a Javier que cree (o crea tú con su permiso, si el repositorio tiene una forma segura de hacerlo) un **paciente de prueba ficticio** en su cuenta, con un correo de prueba. **Nunca un paciente real.**
2. Asígnale «Protocolo · Insomnio» (insomnio) o «Protocolo · Ansiedad por enfermedad» (ansiedad por enfermedad). Completa el Inicio y comprueba que se abren la Fase 1 y el diario en paralelo, y que los módulos no se ven hasta activarlos.
3. Entra al portal como ese paciente y comprueba:
   - el documento se lee bien;
   - la app se abre, guarda una entrada y al recargar sigue ahí;
   - en el diario de sueño, marcar «Sí» en «¿Ayer me adormilé…?» muestra el aviso de seguridad;
   - en `respuestas.contenido.progreso` se guarda el estado con `pieza`, `entradas` y `metricas` (en el diario de sueño, `eficiencia_sueno` aparece solo con 4 noches completas o más).
4. Al terminar, pregunta a Javier si quiere borrar el paciente de prueba y sus respuestas.

## 5 bis. Limitación conocida: fases que solo se usan a veces

**Qué pasa.** En Trazo no se puede marcar una fase como opcional: en la secuencia principal, un paso sin hacer frena todos los siguientes. En «Protocolo · Trastorno de la personalidad evitativo» (`31-evitativo.sql`), la **fase 3** («Intimidad, agencia y vida», 11 pasos) solo se usa si en la sesión 20 Javier decide ampliar el tratamiento. Si decide cerrar y nadie quita esos pasos, al paciente **nunca le llegan la fase 4 ni el seguimiento**.

**Cómo se resuelve.** Por paciente, con el botón **«Saltar esta fase»** de Trazo (migración `0068_saltar_fase`, 7 dic 2026): en la ficha del paciente, «Workflows asignados» → «Árbol» del plan (o «Ver árbol» en Casos), y en la fase 3 «Saltar esta fase». Quita los pasos de la fase que el paciente no ha hecho (lo completado se queda; un paso con algo enviado se da por completado), pasa a la fase siguiente las ramas en paralelo que empezaban con ella y, si el paciente ya iba por esa fase o había terminado la anterior, le abre ya la fase 4. Se puede hacer por adelantado o cuando ya le haya llegado la fase 3. No se puede deshacer. «Editar en el árbol» es solo para plantillas: no cambia lo ya asignado. Está explicado en la descripción del bloque, en las notas de `31-evitativo.json`, en el protocolo y en el manual.

**Qué haces tú:**

1. **No cambies el SQL ni la fuente** para esquivarlo (por ejemplo, convirtiendo la fase 3 en módulo): se descolocaría la fase 4.
2. **Compruébalo con el paciente de prueba ficticio** del punto 5: asígnale «Protocolo · Trastorno de la personalidad evitativo», marca como hechos los pasos hasta el final de la fase 2, pulsa «Saltar esta fase» en la fase 3 de su árbol y confirma que se abre la fase 4 («Cerrar y seguir»). Si el botón no aparece, la migración `0068_saltar_fase` no está aplicada o la web de Trazo no está actualizada: díselo a Javier.
3. **Propuesta para Trazo, solo si Javier la aprueba** (no la hagas por tu cuenta): un campo `"opcional": true` por bloque de fase en el JSON del protocolo, que `construir.py` lleve al SQL y que Trazo muestre como «Fase opcional: ¿activar?» al llegar a ella, igual que los módulos pero en su sitio dentro de la secuencia. Si se hace, la fase 3 del 31 se marcaría así y desaparecería el paso manual.

## 6. Reglas que no se cambian

- `publicado = false` en todos estos workflows. No se publican, no se venden y no van a la biblioteca común.
- No modificar el texto clínico de las piezas ni los SQL. Si algo hay que cambiar, se cambia la fuente en el repositorio de protocolos (`workflows/piezas/`) y se vuelve a construir con `python3 workflows/_motor/construir.py`.
- Los tests que no son libres del todo van **solo** a la cuenta de Javier como tests privados, para su uso clínico propio. Nunca a la biblioteca común, al marketplace ni a otras cuentas. El texto de los ítems sale siempre de la fuente oficial que aporte Javier.
- Alertas al clínico **desactivadas**: no las actives.
- No guardes credenciales, correos ni cadenas de conexión en el repositorio. Borra `/tmp/carga-trazo` al terminar.
- Solo datos ficticios en las pruebas.

## 7. Al terminar, cuéntale a Javier

- Qué archivos se cargaron y cuántos workflows tiene ahora.
- Si hubo algún nombre repetido o algún error.
- Qué tests quedaron cargados y cuáles siguen sin fuente oficial, y qué workflows muestran aún «Test no disponible».
- Si la prueba del punto 5 bis funcionó: si al quitar la fase 3 del «Protocolo · Trastorno de la personalidad evitativo» se abre la fase 4.
- Que cada vez que cambie una pieza o el motor en el repositorio de protocolos, hay que volver a ejecutar el SQL de los protocolos afectados (no duplica; sustituye).
