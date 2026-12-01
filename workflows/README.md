# Workflows del paciente

Cada protocolo tiene aquí, en archivo aparte, su workflow: los tests, tareas y materiales que recibe el paciente entre sesiones.

## Dónde viven

| Pieza | Dónde | Quién la ve |
| --- | --- | --- |
| Workflow (tests, tareas, materiales) | Trazo, en la cuenta de Javier (`workflows`, `publicado: false`) | Javier y cada paciente asignado, en su portal |
| Progreso (puntuaciones y registros) | Se guarda en Trazo (`respuestas`) | El Kit de sesión lo lee para mostrar el progreso; no envía nada |
| Protocolo y JSON del Kit | `protocolos/` y `kit/` | Uso clínico |

- Son para uso clínico propio. No van a la biblioteca común de Trazo ni al marketplace, y no se venden como parte de Trazo.
- El Kit de sesión no asigna ni envía tareas. Solo lee lo que el paciente registra en Trazo.

## Formato de cada archivo

`NN-trastorno.md` (lectura) y `NN-trastorno.json` (carga en Trazo). El JSON tiene cuatro bloques:

1. **`destino`:** plataforma, cuenta, `publicado: false`.
2. **`piezas`:** documentos y apps propios que hay que redactar o construir, con su id, tipo, contenido mínimo y los `campos` fijos que guarda cada app. Esos campos son los que lee el Kit para mostrar el progreso.
3. **`workflows_trazo`:** una entrada por cada workflow de Trazo, con el mismo formato que la tabla `workflows` (`nombre`, `descripcion`, `pasos`). Cada paso lleva `tipo` (`documento`, `app` o `test`), `titulo`, `test_id` (solo en tests de la biblioteca de Trazo), `html` (vacío hasta que la pieza exista), `delay_dias` y `pieza` (referencia a la pieza; Trazo ignora este campo). Además, `cuando_asignar` dice en qué punto del protocolo se asigna.
4. **`asignaciones_sueltas`:** lo que no encaja en una secuencia (por ejemplo, el PHQ-9 de cada sesión).

## Cómo funciona un workflow en Trazo hoy

- Al asignarlo se crea una actividad por paso. El primer paso queda disponible en el acto, aunque tenga demora. Cada paso siguiente se abre `delay_dias` días después de completar el anterior.
- Por eso las demoras se cuentan desde que el paciente completa el paso, no desde la cita, y un paso sin hacer bloquea los siguientes.
- Los tests disponibles son `phq-9`, `gad-7`, `phq-15`, `who-5`, `dass-21` y `alianza-breve`. El portal obliga a responder todos los ítems, así que nunca hay totales con ítems en blanco, y marca `alerta` si el ítem 9 del PHQ-9 es mayor que 0.
- Un paso `documento` sin `html` se muestra como vacío para sustituirlo, así que el workflow se puede cargar antes de redactar las piezas.

## Reglas comunes

- **Licencias:** solo tests con licencia libre total o de uso clínico propio comprobada. Lo pendiente de licencia no se carga; va en papel. Lo que tiene licencia comercial nunca.
- **Seguridad:** el portal no es un canal de crisis, y el paciente lo sabe desde el consentimiento. Las alertas al clínico siguen desactivadas hasta tener el circuito y las simulaciones (TLP v3.1). La marca `alerta` se revisa al empezar la sesión.
- **Derecho a parar:** el paciente puede dejar las tareas o la terapia cuando quiera, sin dar explicaciones.
- **Revisión:** las puntuaciones se comentan en sesión antes de enseñarle al paciente gráficos o interpretaciones.
- **Piezas comunes:** el consentimiento de tareas y la copia del plan de seguridad sirven para todos los protocolos.

## Requisitos de Trazo detectados (para uso propio)

| Id | Qué falta | Por qué |
| --- | --- | --- |
| R1 | Test que se repite anclado a las citas (por ejemplo, la víspera de cada sesión) | El PHQ-9 de cada sesión no cabe en una secuencia lineal; hoy hay que asignarlo suelto cada vez |
| R2 | Al enviar un test con `alerta`, mostrar al paciente en ese momento qué hacer: 112 si está en peligro ahora y 024 si necesita apoyo, y recordarle que el portal no es un canal de crisis | Regla de seguridad de los protocolos; hoy solo hay un aviso genérico al 112 en el pie del portal |
| R3 | Que el paciente pueda pausar o dejar un workflow desde el portal | Derecho a parar (por comprobar si ya existe) |
| R4 | Que las apps guarden sus respuestas con los `campos` fijos de cada pieza | Para que el Kit lea el progreso (minutos de rumiación, placer medio, sueño…) |
| R5 | Campo de ámbito por instrumento (`global` o `privado`) si se añaden tests de uso clínico propio | Política de instrumentos del catálogo |
| R6 | Revisar la licencia del WHO-5 que ya está en la biblioteca común (CC BY-NC-SA; el uso comercial requiere permiso de la OMS) | Trazo es un producto comercial |

## Carga en Trazo

Pendiente. Desde este entorno no hay acceso a la cuenta de Javier. Hay dos opciones: una función «Importar workflow desde JSON» en el panel de Workflows, o una inserción directa en la tabla `workflows` con el id de su cuenta. En los dos casos, `publicado: false`.
