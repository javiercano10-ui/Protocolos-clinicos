# Pendiente para Claude Code · recarga de workflows (5 de diciembre de 2026)

Encargo de Javier. Léelo junto con `CARGA-TRAZO-PASO-A-PASO.md`, que manda sobre este resumen si difieren. Javier no es desarrollador: explícale cada paso en castellano sencillo, de uno en uno, y confirma que funciona antes de seguir. **Pide confirmación antes de escribir en la base de datos y usa solo datos ficticios en las pruebas.**

## Nuevo (19 de diciembre de 2026): complemento tDCS, workflow 35

Encargo de Javier. Mismas reglas de siempre: explícale cada paso, **confirma antes de escribir en la base de datos** y usa solo datos ficticios en las pruebas.

1. **Cargar** `carga/35-complemento-tdcs.sql` («Protocolo · Complemento tDCS», 29 pasos, `publicado = false`). Usa solo `phq-9`, que ya está en Trazo. Piezas nuevas: `A-NEU-SEG`, `A-NEU-SEM`, `A-NEU-REV`, `A-NEU-FIN`, `D-NEU-01`, `D-NEU-02`, `D-NEU-03`. No toca ningún otro protocolo.
2. **Asignación:** no es un protocolo de trastorno. Se asigna **además** del protocolo del paciente, el día que se decide añadir el casco (no al dar la primera cita), y solo con los criterios de `protocolos/35-complemento-tdcs.md` §3. Mientras dure, no asignar «Común · PHQ-9 de la sesión».
3. **Petición para el Kit (o para Trazo):** calcular la regla de la semana 6 de `protocolos/35-complemento-tdcs.md` §5 y mostrarla como **propuesta pendiente de aprobación clínica**, nunca como decisión automática:
   - B = media de los PHQ-9 de las 3 semanas previas a la asignación más el PHQ-9 «antes de empezar».
   - S6 = media de los PHQ-9 «semana 5» y «semana 6».
   - Mejora = (B − S6) / B × 100. Propuestas: ≥ 50 % seguir; 25-49 % seguir y revisar; < 25 % y cambio < 5 puntos, retirar (activar M-RET); empeoramiento ≥ 5 puntos, retirar y revisar con el médico.
   - Marcar aparte, en cualquier semana, si `A-NEU-SEM` trae «Herida, ampolla o quemadura» o alguna señal de aceleración (`riesgo_marcado` en sus métricas).
   - Si no hay al menos 3 PHQ-9 de línea base o faltan los de las semanas 5 y 6, mostrar «datos insuficientes», no una propuesta.
   Las alertas al clínico siguen desactivadas: esto es solo lo que el Kit enseña al abrir la sesión.

## Qué ha cambiado en el repositorio `Protocolos-clinicos`

| Commit | Cambio | A qué afecta |
| --- | --- | --- |
| `c9f142f` | Protocolo nuevo: trastorno de excoriación (workflow 22) | `carga/22-excoriacion.sql` es nuevo |
| `49e5ebb` | Protocolo nuevo: trastorno por atracón (workflow 23) | `carga/23-atracones.sql` es nuevo |
| `d491569` | Protocolo nuevo: síntomas somáticos (workflow 24); avisos de compensación de atracones (A-ATR-SEM, A-ATR-REG) y `D-COM-04` corregidos por la reevaluación #40 | `carga/24-sintomas-somaticos.sql` es nuevo; `D-COM-04` es común a todos los protocolos con seguimiento, así que conviene recargarlos todos |
| `455103e` | Protocolo nuevo: trastorno neurológico funcional (workflow 25); `D-SOM-05`, `A-SOM-SEM` y `A-SOM-PLAN` corregidos por la reevaluación #42 | `carga/25-trastorno-neurologico-funcional.sql` es nuevo; recargar también `24-sintomas-somaticos.sql` |
| `fe5104f` | Protocolo nuevo: despersonalización / desrealización (workflow 26); etiquetas de los resúmenes de `A-TNF-CRI` y `A-TNF-SEM` corregidas por la reevaluación #44 | `carga/26-despersonalizacion-desrealizacion.sql` es nuevo; recargar también `25-trastorno-neurologico-funcional.sql` |
| `9278119` | Protocolo nuevo: amnesia disociativa (workflow 27, «Plan de trabajo 27») | `carga/27-amnesia-disociativa.sql` es nuevo |
| `8b2a3aa` | Protocolo nuevo: pesadillas (workflow 28, «Plan de trabajo 28») | `carga/28-pesadillas.sql` es nuevo |
| (5 dic) | Protocolo nuevo: trastorno explosivo intermitente (workflow 29, «Plan de trabajo 29») | `carga/29-explosivo-intermitente.sql` es nuevo. Cargarlo, pero **no asignarlo a ningún paciente** hasta que Javier tenga el dictamen del Colegio y de un jurista |
| (10 dic) | Protocolo nuevo: bulimia nerviosa (workflow 34, «Protocolo · Bulimia nerviosa»), con la app `A-ALI-SEM` y 8 documentos `D-ALI-*`. Reutiliza A-ATR-REG, A-ATR-REGLAS, A-ATR-CUERPO, A-ATR-PLAN, A-ATR-FAM, D-ATR-03, D-ATR-04 y piezas de módulos. Además se regeneraron `03`, `05`, `06`, `31` y `32` (carga y ficha) para que reflejen los cambios de tests del 9 de diciembre (ede-qs, sapas, phq-9) | `carga/34-bulimia.sql` es nuevo; recargar también `03`, `05`, `06`, `31` y `32` si se cargaron antes del 9 de diciembre por la tarde. Usa los tests privados `ede-qs`, `cia`, `pcl-5` y `asrs-6` |
| (7 dic) | Protocolo nuevo: trastorno de la personalidad evitativo (workflow 31, «Plan de trabajo 31»), con 5 apps `A-ACE-*` y 10 documentos `D-ACE-*`. Reutiliza A-MOD-EVIT, A-MOD-AC, A-AUT-LIM y A-SOM-MED. La fase 3 es opcional: si en la sesión 20 se cierra, el clínico quita sus pasos al paciente. Propuesta para el generador: un campo «opcional» por fase | `carga/31-evitativo.sql` es nuevo. Usa el test privado `pid-5-bf` |
| (6 dic) | Protocolo nuevo: trastorno obsesivo-compulsivo de la personalidad (workflow 33, «Plan de trabajo 33»), con 5 apps `A-FLX-*` y 8 documentos `D-FLX-*` | `carga/33-obsesivo-compulsivo-personalidad.sql` es nuevo |
| (6 dic) | Protocolo nuevo: trastorno de juego (workflow 30, «Plan de trabajo 30»), con 7 apps `A-JUE-*` y 11 documentos `D-JUE-*` | `carga/30-juego.sql` es nuevo |
| (5 dic) | Protocolo nuevo: trastorno de la personalidad dependiente (workflow 32, «Plan de trabajo 32»), con 6 apps `A-AUT-*` y 9 documentos `D-AUT-*` | `carga/32-dependiente.sql` es nuevo. Usa el test privado `pid-5-bf`: si aún no está cargado, ese paso mostrará «Test no disponible» |
| `b4d2f20` | **Módulo común M-PES** (del protocolo de pesadillas) en TEPT e insomnio: en TEPT sustituye al registro diario y al documento anteriores; en insomnio es un bloque nuevo | Recargar `09-tept.sql` y `15-insomnio.sql` |
| (5 dic) | **Nombres visibles sin diagnóstico:** cada workflow de protocolo pasa a llamarse «Plan de trabajo NN» y los tests de sesión «Plan de trabajo NN · <test> de la sesión» | **Todos** los `carga/NN-*.sql` se han regenerado; cada uno borra también el nombre antiguo («Protocolo · …»). Recargar todos los que estén cargados. Los pacientes que ya tienen asignado uno con el nombre antiguo lo siguen viendo así hasta reasignar: pregúntale a Javier |
| `2d17348` | Motor común de las apps (`_motor/registro.html`) | **Todos** los `carga/NN-*.sql` y `dist/*.html` se han regenerado |
| `2d17348` | Textos de piezas de insomnio, ansiedad por enfermedad y excoriación | `A-MOD-INS`, `D-INS-02`, `D-INS-04`, `D-MOD-INS`, `D-SAL-FAM`, `A-EXC-REG`, `A-EXC-SEM`, `A-EXC-NOCHE`, `D-EXC-01` |
| `3ee3f67` | `construir.py` acepta piezas externas (`piezas/externas/`) | Nada que cargar: hoy no hay ninguna |

Qué hace el motor nuevo: volver a pulsar una respuesta la quita; no guarda entradas vacías; en las apps que lo piden, un segundo apunte con la misma fecha sustituye al primero; algunos resúmenes dan «X de Y»; la eficiencia del sueño usa solo las noches de los 7 días que terminan en la última noche apuntada y muestra sus fechas.

**No hace falta tocar el código de Trazo.** El motor va dentro del HTML de cada paso y usa el mismo puente de siempre (`trazo_request` / `trazo_progress`).

## Qué hay que hacer

1. **Mirar qué hay cargado.** En la cuenta de Javier, lista los workflows de la carga (solo lectura):
   ```sql
   select w.nombre, jsonb_array_length(w.pasos) as pasos, w.publicado
   from public.workflows w join auth.users u on u.id = w.clinico_id
   where u.email = '<correo de Javier>'
   order by w.nombre;
   ```
   Enséñale la lista a Javier.
2. **Si no hay ninguno cargado:** no hay nada que recargar. Sigue la carga normal de `CARGA-TRAZO-PASO-A-PASO.md`, que ya incluye del 22 al 28 (29 archivos, 34 workflows).
3. **Si ya hay workflows cargados:** vuelve a ejecutar el SQL de cada protocolo que esté cargado, más `00-comunes.sql`, `22-excoriacion.sql`, `23-atracones.sql`, `24-sintomas-somaticos.sql`, `25-trastorno-neurologico-funcional.sql`, `26-despersonalizacion-desrealizacion.sql`, `27-amnesia-disociativa.sql`, `28-pesadillas.sql` `29-explosivo-intermitente.sql`, `30-juego.sql`, `31-evitativo.sql`, `32-dependiente.sql` y `33-obsesivo-compulsivo-personalidad.sql`. Cada SQL es una transacción que borra los workflows con el mismo nombre y los crea de nuevo, así que se puede repetir sin duplicar. Usa una copia temporal fuera del repositorio con el correo sustituido, como dice el paso a paso.
4. **Comprobar** con la consulta del punto 1: ningún workflow publicado (`publicado = false`), ningún paso vacío y, si se cargan todos, 34 workflows de la carga (28 «Plan de trabajo NN», 3 comunes y 3 tests de sesión).
5. **Probar en el portal con un paciente ficticio:** abre «Registro de episodios» del protocolo de excoriación, guarda dos apuntes con la misma fecha y comprueba que queda uno; abre el diario de sueño y comprueba que bajo la eficiencia salen las fechas de las noches usadas.

## Avisos para Javier

- **Pacientes que ya tienen un workflow asignado:** recargar la plantilla no cambia lo que ya tienen asignado; siguen con las piezas antiguas. Si Javier quiere que un paciente use las nuevas, hay que reasignarle el workflow o la pieza suelta. Pregúntale antes; no lo hagas por tu cuenta.
- **Tests:** esta recarga no cambia ningún test. Los workflows 22 y 23 solo citan `phq-9` y `gad-7`, que ya están en Trazo; el 24 cita además `phq-15`, también ya en Trazo; el 25, el 26 y el 27 solo citan `phq-9` y `gad-7` (`des-b` y `pcl-5` van como asignación suelta; en el 26, `des-b` solo cuando haya un formulario adecuado en castellano). En el 23, `ede-q` y `cia` no van en el workflow: son asignaciones sueltas y solo cuando la licencia de ese uso esté acreditada.
- Si el borrado por nombre fuera a tocar un workflow que Javier haya editado a mano en Trazo, avísale antes: la recarga lo sustituye por el del repositorio.
