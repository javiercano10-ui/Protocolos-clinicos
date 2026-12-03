# Workflows del paciente

Cada protocolo tiene aquí, en archivo aparte, su workflow: los tests, tareas y materiales que recibe el paciente entre sesiones. Para cargarlos en Trazo, ver `CARGA-CLAUDE-CODE.md`.

## Dónde viven

| Pieza | Dónde | Quién la ve |
| --- | --- | --- |
| Workflows, documentos y apps | Trazo, cuenta de Javier (`workflows`, `publicado: false`) | Javier y cada paciente asignado, en su portal |
| Progreso (tests y registros) | Trazo (`respuestas`) | El Kit de sesión lo lee para mostrar el progreso; no envía nada |
| Tests libres del todo | Biblioteca común de Trazo | Todos los usuarios |
| Tests de uso clínico propio | Solo la cuenta de Javier | Javier y sus pacientes |
| Protocolo y JSON del Kit | `protocolos/` y `kit/` | Uso clínico |

Los workflows son para uso clínico propio. No van a la biblioteca común de Trazo ni al marketplace, y no se venden como parte de Trazo.

## Estado

| Archivo | Protocolo | Workflows | Pasos |
| --- | --- | --- | --- |
| `00-comunes` | Plan de seguridad, PHQ-9 de la sesión, paso de la semana | 3 | 3 |
| `01-trastorno-de-panico` | Pánico | 12 | 51 |
| `02-toc` | TOC | 12 | 63 |
| `03-distimia` | Distimia | 12 | 75 |
| `04-trastorno-limite-personalidad` | TLP | 11 | 54 |
| `05-trastorno-narcisista` | TNP | 12 | 60 |
| `06-anorexia-nerviosa` | Anorexia | 11 | 65 |
| `07-depresion-mayor` | Depresión mayor (incluye M-LAB) | 13 | 58 |
| `08-burnout` | Síndrome de burnout | 15 | 69 |
| `09-tept` | TEPT (EMDR como núcleo por defecto) | 14 | 60 |
| `10-tag` | Ansiedad generalizada (TCC como núcleo) | 15 | 68 |
| `11-ansiedad-social` | Ansiedad social (CT-SAD como núcleo) | 13 | 62 |
| `12-agorafobia` | Agorafobia (TCC con exposición guiada; reutiliza piezas de pánico) | 13 | 86 |
| `13-fobia-especifica` | Fobia específica (exposición in vivo; sesión única o varias) | 9 | 43 |
| `14-ansiedad-por-enfermedad` | Ansiedad por enfermedad (TCC con exposición y prevención de respuesta; ACT alternativa) | 12 | 60 |
| `15-insomnio` | Insomnio (TCC-I multicomponente; ACT-I alternativa; ruta breve) | 11 | 42 |

Piezas: 76 apps y 65 documentos, compartidos entre protocolos cuando el contenido es el mismo (por ejemplo, los módulos de autocompasión, rumiación o habilidades DBT). Todas las apps se han probado en un navegador dentro de un marco aislado como el del portal: guardan, envían el progreso y muestran el aviso de riesgo.

## Cómo está organizado cada protocolo

- **Inicio:** se asigna al dar la primera cita (consentimiento de tareas, tests de línea base, historia breve).
- **Un workflow por fase del núcleo**, que se asigna al empezar cada fase.
- **Registros semanales en paralelo** (ataques, rituales, tarjeta diaria, comidas, conductas objetivo, energía y recuperación, semana con la salud), porque en Trazo los pasos de un workflow van uno detrás de otro y estos registros conviven con las tareas de la fase.
- **Seguimiento** tras el alta.
- **Un workflow por módulo**, que se asigna al activarlo y se retira al cerrarlo.

## Cómo funciona un workflow en Trazo hoy

- Al asignarlo se crea una actividad por paso. El primero se abre en el acto; cada uno de los siguientes se abre `delay_dias` días después de completar el anterior. Las fechas cuentan desde que el paciente completa, no desde la cita, y un paso sin hacer bloquea los siguientes.
- Las apps corren en un marco aislado. Guardan lo escrito en el dispositivo y, al pulsar «Enviar a mi psicólogo», mandan su estado (`pieza`, `entradas` o `ficha`, `metricas`) y un resumen de texto.
- Los documentos son HTML estático: se leen y se marcan como leídos.

## Reglas comunes

- **Licencias:** solo tests con licencia comprobada para el ámbito donde se cargan; el texto de los ítems se copia de la fuente oficial. Lo pendiente o con licencia comercial, en papel o fuera.
- **Seguridad:** el portal no es un canal de crisis, y el paciente lo sabe desde el primer documento. Las apps con datos de riesgo muestran el 112 y el 024 en el momento. Las alertas al clínico siguen desactivadas hasta tener el circuito y las simulaciones (TLP v3.1); la marca de riesgo se revisa al empezar la sesión.
- **Sin pautas de riesgo por workflow:** la restricción del tiempo en cama, la exposición con el cuerpo o el peso se pautan en sesión.
- **Derecho a parar:** el paciente puede dejar las tareas o la terapia cuando quiera.

## Para cambiar algo

Se edita la fuente (`NN-*.json`, `piezas/apps/*.json` o `piezas/docs/*.md`) y se ejecuta `python3 workflows/_motor/construir.py`. El script comprueba que cada paso apunta a una pieza o a un test existente y vuelve a generar `dist/`, `carga/` y las fichas `.md`.
