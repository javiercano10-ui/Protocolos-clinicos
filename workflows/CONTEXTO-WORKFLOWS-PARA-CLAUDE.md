# Contexto para generar workflows de protocolos (para Claude web)

> Pega o adjunta este archivo al pedir un protocolo nuevo o al tocar los workflows de
> uno existente (repo `Protocolos-clinicos`, carpeta `workflows/`). Resume cómo funciona
> hoy un workflow en Trazo (diciembre de 2026) y qué tiene que respetar la fuente
> `workflows/NN-*.json` para que `construir.py` la convierta bien.

## 1. La idea clave: UN workflow por protocolo

Un workflow **no** es un archivo suelto ni un bloque por fase. Es **una secuencia temporal**
de piezas (documentos, apps y tests). Cada pieza se envía al paciente en orden, cuando se
cumple un disparo: el paciente termina la anterior, o pasa un tiempo.

- Cada protocolo se carga en Trazo como **un solo workflow**, llamado «Protocolo · <nombre del protocolo>». **El paciente no ve ese nombre**: la tabla de workflows solo la lee el clínico, las actividades del paciente no lo copian y su portal solo muestra los títulos y el contenido de los pasos. Por eso el nombre puede llevar el diagnóstico (decisión de Javier, 7 dic 2026). Los títulos y el contenido de los pasos sí los ve el paciente: ahí siguen valiendo las reglas de diagnósticos sensibles. Los tests de sesión se llaman «<nombre del protocolo> · <test> de la sesión».
- Se asigna **una vez** al paciente, al darle la primera cita.
- Dentro van todos los bloques del protocolo, cada uno en su **carril**.
- Error que ya se corrigió: la primera carga creó 188 workflows sueltos, uno por bloque.
  No hay que volver a eso.

En la fuente (`NN-*.json`) el protocolo **sigue escribiéndose por bloques**
(`workflows_trazo: [...]`). Es `construir.py` quien los une en el workflow único. Por eso
lo importante al escribir un protocolo nuevo es que **cada bloque tenga bien su papel**.

## 2. Los carriles (decisiones de Javier, 3 dic 2026)

| Carril | Qué contiene | Cómo avanza | ¿Bloquea? |
| --- | --- | --- | --- |
| **Secuencia principal** | Inicio → fases del núcleo en orden → seguimiento | **Al completar**: cada paso se abre `delay_dias` días después de que el paciente complete el anterior. Al acabar una fase empieza sola la siguiente. | Sí. Un paso sin hacer frena los siguientes. |
| **En paralelo** | Ramas que avanzan a la vez que la principal: registros semanales (diario de sueño, ataques, rituales, comidas, energía…), lecturas para la familia, una segunda secuencia… | Cada rama elige cómo avanza: **por calendario** (cada paso se abre `delay_dias` días después de que se **abriera** el anterior, lo haya hecho el paciente o no) o **al completar** (como la principal, pero sin bloquearla). Empiezan con la primera fase salvo que se diga otra. | No. Ni bloquea ni queda bloqueada. |
| **Módulos** | M-… opcionales, núcleos alternativos (ACT), ruta breve | Llegan **apagados**. El clínico los activa por paciente, al asignar o más tarde desde la ficha. Una vez activado, avanza al completar. | Solo dentro de su propio módulo. |
| **Tests «de la sesión»** | Test atado a cada cita (GAD-7, PCL-5, BAT-12…) | **Fuera** del workflow: se quedan como workflow suelto de un paso que se asigna sesión a sesión. | — |

> **Ramas en paralelo y cómo avanzan.** Una rama no es «paralela» por avanzar por calendario: lo es porque va a la vez que la principal sin bloquearla. En Trazo, cada rama en paralelo tiene la opción «Avanza: por calendario / al completar el paso anterior» (en el árbol, al editar la plantilla). Hoy `construir.py` genera todas las paralelas **por calendario**. Si un protocolo necesita una rama paralela que avance al completar, dilo en `notas` y a Javier: se ajusta en Trazo o se añade al generador un campo por bloque (por ejemplo `"avance": "completar"`).

Además, en Trazo el clínico puede:
- **pausar** un workflow asignado: el paciente no ve ni completa nada, y al reanudar todo lo programado se retrasa lo que duró la pausa;
- **editar la plantilla**, lo que no cambia a los pacientes que ya la tienen;
- **ajustar los pasos al asignar** a un paciente concreto.

## 3. Cómo se decide el papel de cada bloque

`construir.py` (función `rol_de`) lo deduce de `cuando_asignar` y del nombre del bloque.
Se puede forzar con `"rol"` en el bloque.

| Papel | Se deduce si… | Forzar con |
| --- | --- | --- |
| `inicio` | `cuando_asignar: "al_dar_la_primera_cita"`. **Debe haber exactamente uno.** | `"rol": "inicio"` |
| `fase` | El nombre, tras el prefijo, empieza por número: `"TAG · 3 · Incertidumbre…"` o `"TAG · 1-2 · Entender…"`. Se ordenan por ese número. | `"rol": "fase"` |
| `seguimiento` | `cuando_asignar` es `al_alta` o `inicio_mantenimiento`, o el nombre empieza por «Seguimiento» o «Mantenimiento». Va al final de la secuencia principal. | `"rol": "seguimiento"` |
| `modulo` | `cuando_asignar` empieza por `al_activar_`, `al_elegir_` o `si_`, por ejemplo `al_activar_M-RELAX`. | `"rol": "modulo"` |
| `sesion` | `cuando_asignar: "cada_sesion"` | `"rol": "sesion"` |
| `paralelo` | Cualquier otro caso, por ejemplo un registro con `cuando_asignar: "inicio_fase2"`. | `"rol": "paralelo"` |

Formato de nombre: `"<Prefijo> · <número> · <título>"`, con el separador ` · ` (espacio,
punto medio, espacio).

Ejemplo de bloque (de `10-tag.json`):

```json
{
  "nombre": "TAG · 3 · Incertidumbre y conductas de seguridad",
  "descripcion": "Fase 3: experimentos repetidos (la repetición es la dosis).",
  "cuando_asignar": "inicio_fase3",
  "pasos": [
    { "tipo": "documento", "titulo": "Convivir con la incertidumbre", "pieza": "D-TAG-02", "delay_dias": 0 },
    { "tipo": "app", "titulo": "Experimento con la incertidumbre · semana 1", "pieza": "A-MOD-EXP", "delay_dias": 0 }
  ]
}
```

## 4. Qué significa `delay_dias` en cada carril

- **Secuencia principal y módulos:** días que se esperan **después de que el paciente
  complete** el paso anterior. `0` = en cuanto lo complete.
- **Rama en paralelo por calendario** (lo que genera hoy `construir.py`): días **desde que
  se abrió** el paso anterior de la misma rama. Un diario semanal lleva `0` en la semana 1
  y `7` en las demás: llega cada 7 días aunque el paciente no haya rellenado la anterior.
- **Rama en paralelo que avanza al completar** (se elige en Trazo): días tras completar el
  paso anterior de la misma rama, como en la secuencia principal.
- **Seguimiento** (está en la secuencia principal): la demora cuenta desde que se completó
  el paso anterior. Para «1, 3, 6 y 12 meses» hay que calcular la diferencia entre
  controles (30, 60, 90 y 180), no el total.

## 5. Limitaciones actuales (tenerlas en cuenta al diseñar)

- **Las ramas en paralelo empiezan siempre con la primera fase**, aunque el bloque diga
  `inicio_fase2`. El motor de Trazo permite que un carril empiece con cualquier fase
  (`empieza_con_fase`), pero `construir.py` siempre pone la primera. Si un protocolo
  necesita que una rama empiece más tarde, **dilo expresamente**: hay que hacer un
  cambio pequeño en el generador, por ejemplo un campo `"empieza_con_fase"` en el bloque.
- **El seguimiento espera a que el paciente complete.** Como va en la secuencia principal,
  si no rellena los tests del mes 1, los del mes 3 no llegan. Si se prefiere que lleguen
  por calendario pase lo que pase, el bloque puede marcarse `"rol": "paralelo"`. Pero
  entonces empezaría con la primera fase y no al alta, así que también requiere el cambio
  de `empieza_con_fase`. Es una decisión clínica pendiente: plantéasela a Javier.
- **No hay ramas condicionales automáticas.** Tampoco hay disparos por puntuación del tipo
  «si el GAD-7 > 10, abre X». Lo condicional se expresa como **módulo apagado** que decide
  el clínico.
- **Un paralelo no puede depender de otro paralelo**, y un módulo no avanza sin que el
  clínico lo active.
- Dentro de un carril el orden es lineal. Si hace falta una segunda secuencia
  independiente, se crea otra rama en paralelo (otro bloque) o un módulo.

## 6. Piezas y tests

- Cada paso apunta a una **pieza** existente (`piezas/apps/*.json` o `piezas/docs/*.md`)
  por su id, o a un **test** por `test_id`.
- `construir.py` falla si la pieza no existe o si el `tipo` no cuadra (app frente a documento).
- **Piezas externas:** un HTML hecho fuera (por ejemplo, una app de «Procesar» de Trazo) se guarda en `piezas/externas/<ID>.html` y se incrusta tal cual, sin pasar por el motor. Ver `piezas/externas/LEEME.md`. El repositorio es público: solo piezas genéricas o con datos ficticios.
- Conviene **reutilizar piezas** entre protocolos cuando el contenido es el mismo
  (autocompasión, rumiación, insomnio, EMDR, vuelta al trabajo…).
- Solo se pueden usar tests del catálogo (`tests/catalogo-tests.json`) con ámbito `global`
  o `privado`, o los que ya trae Trazo.
- **El texto de los ítems se copia de la fuente oficial.** No se redacta, no se traduce y
  no se reconstruye de memoria.
- Los tests que no son libres para uso comercial van **solo a la cuenta de Javier**, en
  «Mis tests». Nunca van a la biblioteca común, al marketplace ni a otras cuentas.

## 7. Reglas de seguridad que no cambian

- Los workflows se cargan con `publicado = false`. Son de uso clínico propio y no se venden
  como parte de Trazo.
- El portal **no es un canal de crisis**, y el paciente lo sabe desde el primer documento.
- **No digas que nadie lee lo que el paciente escribe** («no lo revisa nadie entre sesiones», «nadie lo verá»…): es falso, porque lo que envía le llega al clínico. La frase correcta, igual que el aviso del portal de Trazo, es: «Tu psicólogo verá lo que envíes, pero no en tiempo real». Si hace falta, añade «este espacio no es un canal de crisis» y el 112 / 024.
  Las apps con datos de riesgo muestran el 112 y el 024 en el momento.
- Las alertas al clínico siguen **desactivadas**. No hay que activarlas.
- Nada de pautas de riesgo por workflow: restricción del tiempo en cama, exposición con el
  cuerpo o el peso se pautan en sesión.
- El paciente puede dejar las tareas o la terapia cuando quiera.
- **Etiquetas diagnósticas sensibles (TLP, trastorno narcisista, anorexia):** el nombre del
  diagnóstico no aparece en ningún título ni en ninguna pieza de la secuencia principal, de
  los paralelos ni del seguimiento, porque el paciente puede no haberlo aceptado aún. El
  documento que lo nombra va en un módulo propio, `M-DX · Psicoeducación del diagnóstico`
  (`cuando_asignar: "al_activar_M-DX"`), que llega apagado y se activa solo cuando se ha
  hablado en sesión y el paciente lo acepta. El nombre del workflow y de los bloques no lo
  ve el paciente: en el portal solo salen los títulos de los pasos y su contenido.
- En pruebas, **solo datos ficticios**.

## 8. Checklist para un protocolo nuevo

1. Exactamente **un** bloque de inicio (`al_dar_la_primera_cita`).
2. Las fases numeradas en el nombre (`· 1 ·`, `· 2 ·`, `· 3-4 ·`…), en el orden clínico real.
3. Un bloque de seguimiento (`al_alta`) con las demoras **entre** controles.
4. Los registros semanales y demás ramas en paralelo como bloques paralelos: semana 1 con `0` y el resto con `7`.
   Si alguno no debe empezar con la primera fase, avisar (ver §5).
5. Los módulos con `cuando_asignar: "al_activar_M-XXX"` y una descripción que diga cuándo
   activarlos.
6. El test de cada sesión, si lo hay, como bloque `cada_sesion` aparte.
6b. Si el diagnóstico es de etiqueta sensible (ver §7), comprobar que su nombre no sale en
   títulos ni piezas fuera del módulo `M-DX`.
7. Ejecutar `python3 workflows/_motor/construir.py`. Debe salir
   «NN-…: N workflow(s), M pasos» sin errores. Luego revisar la ficha `.md` generada, que
   muestra el resumen por carriles.
8. Actualizar la tabla de `workflows/README.md` y `CARGA-TRAZO-PASO-A-PASO.md` (número
   total de workflows).
9. La carga en Trazo la hace Claude Code siguiendo `CARGA-TRAZO-PASO-A-PASO.md`, siempre
   con confirmación antes de escribir en la base de datos.
