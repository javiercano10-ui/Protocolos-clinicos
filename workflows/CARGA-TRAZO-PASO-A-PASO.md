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

- Hay un archivo por protocolo: `00-comunes.sql`, `01-trastorno-de-panico.sql` … `15-insomnio.sql`.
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

## 2. Qué cargar ahora (fase 1)

Los workflows citan tests por su `test_id`. Si un test no existe en Trazo, el paciente ve «Test no disponible» en ese paso. Hoy Trazo tiene `phq-9`, `gad-7`, `phq-15`, `dass-21`, `who-5` y `alianza-breve`. Con eso, **se pueden cargar completos estos 6 archivos, en este orden:**

| Orden | Archivo | Workflows | Tests que usa |
| --- | --- | --- | --- |
| 1 | `00-comunes.sql` | 3 | phq-9 |
| 2 | `07-depresion-mayor.sql` | 13 | phq-9, gad-7 |
| 3 | `11-ansiedad-social.sql` | 13 | phq-9 |
| 4 | `13-fobia-especifica.sql` | 9 | phq-9 |
| 5 | `14-ansiedad-por-enfermedad.sql` | 12 | phq-9, phq-15 |
| 6 | `15-insomnio.sql` | 11 | phq-9 |

Procedimiento para cada archivo:

1. Crea la copia con el correo sustituido (sección 1).
2. **Pide a Javier que confirme** antes de ejecutar el primero. Después puedes seguir con los demás si el primero ha ido bien y él está de acuerdo.
3. Ejecuta: `psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f /tmp/carga-trazo/<archivo>`.
4. Si da error, para, no reintentes a ciegas y explícale el error.
5. Comprueba (sección 4).

## 3. Lo que queda para la fase 2 (no cargar todavía)

Estos protocolos usan tests que aún no están en Trazo:

| Archivo | Test que falta | Situación |
| --- | --- | --- |
| `01-trastorno-de-panico.sql` | apa-panico | Medida de la APA: pide permiso para apps comerciales; no se carga sin permiso escrito |
| `02-toc.sql` | docs | Tests privados de cuenta (requisito R5) y texto oficial que aporte Javier |
| `03-distimia.sql` | qids-sr16 | Ídem |
| `04-trastorno-limite-personalidad.sql` | pcl-5, des-b | Tests libres (biblioteca común); falta añadirlos con el texto oficial |
| `05-trastorno-narcisista.sql` | pcl-5, pid-5-bf | Ídem + test privado |
| `06-anorexia-nerviosa.sql` | ede-q, cia | Tests privados con texto oficial |
| `08-burnout.sql` | bat-12 | Test privado con texto oficial |
| `09-tept.sql` | pcl-5 | Test libre; falta añadirlo con el texto oficial |
| `10-tag.sql` | pswq | Test privado con texto oficial |
| `12-agorafobia.sql` | apa-agorafobia | Medida de la APA: no sin permiso escrito |

Si Javier quiere verlos ya aunque el paso del test muestre «Test no disponible», puede decidirlo él. En ese caso, cárgalos igual que en la fase 1 y díselo claramente. **Nunca** escribas tú el texto de los ítems de un test: se copia de la fuente oficial que aporte Javier, y los que tienen licencia pendiente no se cargan. Lo que hay que preparar en Trazo para los tests privados está en `workflows/CARGA-CLAUDE-CODE.md` (requisito R5).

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

Cifras esperadas tras la fase 1: 61 workflows (3 + 13 + 13 + 9 + 12 + 11), ninguno publicado y ningún paso vacío. Si Javier ya tenía workflows propios, el total será mayor; compara solo los de la carga.

## 5. Prueba en el portal con un paciente ficticio

1. Pide a Javier que cree (o crea tú con su permiso, si el repositorio tiene una forma segura de hacerlo) un **paciente de prueba ficticio** en su cuenta, con un correo de prueba. **Nunca un paciente real.**
2. Asígnale «IN · 0 · Inicio» y «IN · Diario de sueño (10 semanas)» (insomnio), o «AE · 0 · Inicio» y «AE · Mi semana con la salud (12 semanas)» (ansiedad por enfermedad).
3. Entra al portal como ese paciente y comprueba:
   - el documento se lee bien;
   - la app se abre, guarda una entrada y al recargar sigue ahí;
   - en el diario de sueño, marcar «Sí» en «¿Ayer me adormilé…?» muestra el aviso de seguridad;
   - en `respuestas.contenido.progreso` se guarda el estado con `pieza`, `entradas` y `metricas` (en el diario de sueño, `eficiencia_sueno` aparece solo con 4 noches completas o más).
4. Al terminar, pregunta a Javier si quiere borrar el paciente de prueba y sus respuestas.

## 6. Reglas que no se cambian

- `publicado = false` en todos estos workflows. No se publican, no se venden y no van a la biblioteca común.
- No modificar el texto clínico de las piezas ni los SQL. Si algo hay que cambiar, se cambia la fuente en el repositorio de protocolos (`workflows/piezas/`) y se vuelve a construir con `python3 workflows/_motor/construir.py`.
- Ningún test con licencia pendiente o comercial dentro de Trazo (ISI, Epworth, SHAI-18, medidas APA, PDSS-SR, SPIN, LSAS, WSAS y los demás marcados `pendiente` o `fuera` en `tests/catalogo-tests.json`).
- Alertas al clínico **desactivadas**: no las actives.
- No guardes credenciales, correos ni cadenas de conexión en el repositorio. Borra `/tmp/carga-trazo` al terminar.
- Solo datos ficticios en las pruebas.

## 7. Al terminar, cuéntale a Javier

- Qué archivos se cargaron y cuántos workflows tiene ahora.
- Si hubo algún nombre repetido o algún error.
- Qué falta para la fase 2 (tests y permisos de la sección 3).
- Que cada vez que cambie una pieza o el motor en el repositorio de protocolos, hay que volver a ejecutar el SQL de los protocolos afectados (no duplica; sustituye).
