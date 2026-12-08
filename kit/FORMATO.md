# Formato común de los JSON del Kit (`kit-2`)

Todos los archivos `kit/*.json` siguen este formato desde el 8 de diciembre de 2026. Lo comprueba `node kit/herramientas/validar.mjs`.

El Kit de sesión lee estos archivos tal cual: si un protocolo cumple el formato, el Kit lo entiende sin traducciones.

## Reglas generales

1. **Las mismas claves en todos.** Las claves obligatorias (tabla de abajo) están en todos los archivos, en ese orden, aunque el protocolo no las defina.
2. **`null` quiere decir «pendiente de definir».** El protocolo todavía no dice nada sobre eso. El Kit enseña «no definido en el protocolo».
3. **Lista vacía `[]` quiere decir «ninguno»** (en `minimos_salida`, «sin condición de paso»: por ejemplo, el seguimiento, que se rige por la regla de reentrada). El protocolo decide que no hay (por ejemplo, ninguna alerta). En `lenguaje_formulacion` y `nucleo_protegido`, `false` quiere decir «este protocolo no lo usa».
4. **Lo propio de cada protocolo va después.** Cualquier clave que no esté en la tabla se conserva, detrás de las obligatorias. El Kit la enseña como información, pero no la usa para proponer nada.
5. **Valores en `minusculas_con_guion_bajo`**, como hasta ahora. Los textos libres para leer (por ejemplo, `progresion`) también pueden ir así.
6. **El nombre del archivo manda.** `trastorno` vale lo mismo que el nombre del archivo sin `.json` (`depresion-mayor`, no `depresion_mayor`).
7. **Formato del archivo:** dos espacios de sangría, UTF-8, salto de línea final; un objeto o una lista cortos (hasta 100 caracteres) van en una sola línea.

## Claves obligatorias

| Clave | Tipo | Qué es |
| --- | --- | --- |
| `esquema` | `"kit-2"` | Versión de este formato |
| `trastorno` | texto | Igual que el nombre del archivo |
| `version` | texto | Versión del protocolo, entre comillas (`"3.1"`, no `3.1`) |
| `nombre` | texto | Nombre del trastorno |
| `codigo` | lista de textos | Códigos diagnósticos (aunque sea uno) |
| `asignacion` | objeto | Reglas de asignación por encaje clínico |
| `decisiones` | objeto o `null` | Cómo se aprueban las propuestas |
| `seguridad` | objeto o `null` | Puerta de seguridad. Debe tener `evaluar`: la lista de puntos que se revisan (ver abajo) |
| `sintomas_probables` | lista o `null` | Síntomas a explorar en la evaluación, con su instrumento y módulo |
| `fases` | lista | Fases del protocolo (ver abajo) |
| `complementos` | lista | Módulos por indicación (ver abajo) |
| `max_modulos_activos` | objeto o `null` | Máximo de módulos activos a la vez (ver abajo) |
| `instrumentos` | objeto | Instrumentos de resultado, seguimiento y cribado |
| `checkpoints` | lista | Momentos de medida (ver abajo) |
| `criterios` | objeto o `null` | Respuesta, remisión y alta |
| `alertas` | lista o `null` | Alertas del protocolo (las de riesgo siguen desactivadas) |
| `reentrada` | objeto o `null` | Qué hacer si vuelve a empeorar tras el alta |
| `revision_sin_cambio` | objeto o `null` | Qué revisar si no hay cambio |
| `derivaciones` | lista o `null` | A quién y cuándo derivar |
| `fuera_del_protocolo` | lista o `null` | Lo que este protocolo no hace |
| `grafico_paciente` | lista o `null` | Series que ve el paciente en su gráfica |
| `lenguaje_formulacion` | objeto, `false` o `null` | Lenguaje de partes (IFS) si el protocolo lo permite; `false` si no lo usa |
| `nucleo_protegido` | objeto, `false` o `null` | Registro del núcleo en cada sesión; `false` si el protocolo no lo pide |

### `seguridad`

```json
"seguridad": {
  "evaluar": ["ideacion", "intencion", "planes", "..."],
  "...": "el resto del apartado, como esté"
}
```

`evaluar` es la lista que el Kit convierte en casillas de la puerta de seguridad. Sustituye a `preguntar_directo`. Si el protocolo tiene apartado de seguridad pero todavía no tiene la lista, `evaluar` vale `null`.

### `fases`

```json
{ "n": 1, "nombre": "evaluacion", "sesiones_estimadas": [1, 2], "minimos_salida": ["..."], "progresion": "..." }
```

- `n` es un número entero o, si el protocolo lo necesita, un texto (`"3b"`, `"seguimiento"`).
- `minimos_salida` es la lista de condiciones que el clínico marca a mano para pasar de fase. Vale `null` si el protocolo no las ha definido y `[]` en fases sin condiciones (por ejemplo, el seguimiento).
- `progresion` (opcional) es el criterio en una frase. Puede convivir con `minimos_salida`.
- `sesion` (opcional) es la estructura de una sesión de esa fase.

### `complementos`

```json
{ "id": "M-TEPT", "indicacion": "...", "medida": "...", "salida": ["..."], "cuenta_en_max": true }
```

`id`, `indicacion`, `medida`, `salida` y `cuenta_en_max` son obligatorias en cada módulo (`null` si no están definidas). El valor `"al_activar"` en `medida` o `salida` quiere decir que el protocolo las deja para el momento de activar el módulo, para ese paciente: el Kit las pide entonces, no las enseña como pendientes.

### `max_modulos_activos`

```json
{ "n": 2, "cuentan": null, "no_cuentan": ["M-RA", "M-VT", "lenguaje_partes"] }
```

- `cuentan`: `null` quiere decir «todos los módulos que no estén en `no_cuentan`».
- `no_cuentan_ni_esperan: true` si los de `no_cuentan` tampoco tienen que esperar turno (antes se escribía `no_cuentan_ni_esperan` como lista).

### `checkpoints`

Siempre una lista, y cada uno con `id`:

```json
{ "id": "C1", "evento": "revision_temprana", "mes": 3, "instrumentos": ["..."], "revisar": ["..."] }
```

Lo que vale para todos los checkpoints (dimensiones, «sin fórmulas automáticas», etc.) va en `checkpoints_comun`, fuera de la lista.

## Lo que cambió respecto a los JSON anteriores

| Antes | Ahora |
| --- | --- |
| `max_complementos_activos` | `max_modulos_activos` |
| `max_modulos_activos: 2` (número) o dentro de `reglas` | `max_modulos_activos: { "n": 2, ... }` |
| `no_cuentan_ni_esperan: [...]` | `no_cuentan: [...]` + `no_cuentan_ni_esperan: true` |
| `seguridad.preguntar_directo` | `seguridad.evaluar` |
| `instrumento_principal` | `instrumentos.principal` |
| `nucleo_protegido.registrar_cada_sesion` y `regla.sesiones_consecutivas_desplazadas` | `registrar`, `sesiones_seguidas_sin_nucleo_para_revisar` y `acciones` |
| `checkpoints` como objeto | lista con `id` + `checkpoints_comun` |
| `derivaciones` como objeto | lista con `id` (+ `derivaciones_reglas` para las indicaciones generales) |
| `reentrada` como texto | `{ "descripcion": "..." }` |
| `version` como número | texto |
| `codigo` como texto | lista |
| `trastorno` con guion bajo | igual que el archivo |
