# Encargo para Claude Code · Espacio de los workflows en Supabase y carga de workflows personalizados

Repo de trabajo: **Trazo** (con acceso a Supabase). Este archivo vive en el repo `Protocolos-clinicos` solo como referencia.

**Regla general:** antes de escribir, borrar o migrar nada en la base de datos, enséñame lo que vas a hacer y espera mi confirmación. Las partes 1 y 2 son solo de lectura.

## Contexto

- Cada protocolo se carga como **una fila** de `public.workflows`. Su columna `pasos` (JSONB) guarda **el HTML completo de cada paso**: unos 15 KB de media y unos 20 KB por app.
- Las 16 semanas de una tarjeta diaria son 16 copias del mismo HTML.
- Los 34 protocolos suman 33 MB sin comprimir y unos 5 MB comprimidos con zlib.
- Ahora voy a crear también **workflows personalizados por paciente** («Paciente · <código>»), generados con `workflows/_motor/personalizar.py` del repo `Protocolos-clinicos`. Cada uno ocupa entre 0,5 y 1 MB sin comprimir. Me preocupa llegar a 100.

## 1. Averiguar qué copia Trazo al asignar (solo lectura del código)

Busca en el código de Trazo cómo se asigna un workflow a un paciente y responde:

1. ¿Qué tablas se escriben al asignar (actividades, asignaciones, pasos programados…)?
2. ¿Se copia el `html` de cada paso en esas tablas, o se guarda una referencia a la plantilla?
3. Si borro la fila de `public.workflows` después de asignarla, ¿el paciente sigue recibiendo y viendo todos sus pasos, incluidos los programados para el futuro y los módulos que active más tarde desde la ficha? ¿Hay alguna clave foránea con `on delete cascade` que borre las asignaciones?
4. Al activar un módulo apagado más tarde, ¿Trazo lee los pasos de la plantilla en ese momento o ya los copió al asignar?

## 2. Medir el espacio real (solo lectura en Supabase)

Lanza estas consultas y enséñame los resultados:

```sql
select pg_size_pretty(pg_database_size(current_database())) as base_total;

select relname as tabla,
       pg_size_pretty(pg_total_relation_size(relid)) as total,
       pg_size_pretty(pg_relation_size(relid)) as datos_sin_toast
from pg_catalog.pg_statio_user_tables
order by pg_total_relation_size(relid) desc
limit 15;

select count(*) as n_workflows,
       pg_size_pretty(sum(pg_column_size(pasos))::bigint) as pasos_en_disco,
       pg_size_pretty(sum(octet_length(pasos::text))::bigint) as pasos_sin_comprimir
from public.workflows;
```

Repite la última consulta con las tablas de asignaciones o actividades que encuentres en la parte 1. Dime también **qué plan de Supabase tiene el proyecto** y su límite de base de datos.

## 3. Recomendación

Con lo anterior, dime cuál de estas opciones conviene y por qué:

- **A. No hacer nada:** si el espacio previsto para 100 workflows personalizados más las asignaciones queda muy por debajo del límite.
- **B. Borrar la plantilla «Paciente · <código>» después de asignarla:** solo si la parte 1 confirma que la asignación es autónoma, módulos incluidos. En ese caso, propón cómo: a mano, o con un botón o una opción en Trazo.
- **C. Guardar cada pieza una sola vez:**
  - una tabla `piezas` (id de pieza, hash del HTML, HTML), con RLS por clínico igual que `workflows`;
  - los pasos guardan solo `pieza` y `html_hash`, y el portal resuelve el HTML al mostrarlo;
  - incluye la migración de lo que ya está cargado y el cambio en el generador (`construir.py` y `personalizar.py` en `Protocolos-clinicos`).

  **No lo implementes sin mi visto bueno:** dame primero el diseño y una estimación del ahorro.

## 4. Cargar el primer workflow personalizado

Te paso aparte el archivo `Workflow P-1204 carga.sql`. No está en ningún repo porque es de un paciente.

1. Sustituye `__EMAIL_CLINICO__` por el correo de mi cuenta de Trazo.
2. Enséñame qué va a borrar e insertar (un workflow: «Paciente · P-1204») y espera mi confirmación.
3. Ejecútalo y comprueba que la fila existe, con `publicado = false`, 63 pasos y 5 módulos apagados (M-ACT, M-RUM, M-ATR, M-EE, M-EMDR).
4. **No lo asignes a ningún paciente.** Lo asigno yo desde Trazo.
5. Comprueba que existe el workflow suelto «Común · Mi plan de seguridad». Si no existe, avísame: lo necesito para este paciente.
