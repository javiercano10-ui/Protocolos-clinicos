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

| Archivo | Protocolo | Bloques en la fuente | Pasos |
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
| `09-tept` | TEPT (EMDR como núcleo por defecto; M-PES es el módulo común del protocolo de pesadillas) | 14 | 61 |
| `10-tag` | Ansiedad generalizada (TCC como núcleo) | 15 | 68 |
| `11-ansiedad-social` | Ansiedad social (CT-SAD como núcleo) | 13 | 62 |
| `12-agorafobia` | Agorafobia (TCC con exposición guiada; reutiliza piezas de pánico) | 13 | 86 |
| `13-fobia-especifica` | Fobia específica (exposición in vivo; sesión única o varias) | 9 | 43 |
| `14-ansiedad-por-enfermedad` | Ansiedad por enfermedad (TCC con exposición y prevención de respuesta; ACT alternativa) | 12 | 60 |
| `15-insomnio` | Insomnio (TCC-I multicomponente; ACT-I alternativa; ruta breve; M-PES para pesadillas como síntoma) | 12 | 48 |
| `16-duelo-prolongado` | Duelo prolongado (TCC centrada en el duelo con exposición; diario en paralelo) | 16 | 69 |
| `17-trastorno-adaptativo` | Trastorno adaptativo (TCC breve centrada en el estresor, tres fases solapadas) | 15 | 55 |
| `18-estres-agudo` | Estrés agudo (vigilancia activa o TCC breve centrada en el trauma; relato en casa solo como módulo pactado) | 17 | 49 |
| `19-tdah-adulto` | TDAH adulto (TCC específica individual; registro semanal en paralelo; ASRS solo como contexto) | 14 | 59 |
| `20-trastorno-dismorfico-corporal` | Trastorno dismórfico corporal (TCC específica con exposición y prevención de rituales; registro semanal en paralelo; BDD-YBOCS y DCQ fuera de Trazo) | 14 | 65 |
| `21-tricotilomania` | Tricotilomanía (inversión del hábito, control de estímulos y aceptación; registro semanal en paralelo; MGH-HPS fuera de Trazo) | 15 | 62 |
| `22-excoriacion` | Trastorno de excoriación (inversión del hábito, control de estímulos, aceptación y cuidado de la piel; registro semanal en paralelo; SPS-R y SPIS fuera de Trazo) | 15 | 62 |
| `23-atracones` | Trastorno por atracón (TCC centrada en la alimentación; registro semanal en paralelo; diagnóstico solo en el módulo M-DX; EDE-Q y CIA como asignación suelta con licencia acreditada) | 15 | 70 |
| `24-sintomas-somaticos` | Trastorno de síntomas somáticos (TCC orientada al funcionamiento, coordinada con el médico; hoja semanal en paralelo; diagnóstico solo en el módulo M-DX; PHQ-15 descriptivo) | 16 | 82 |
| `25-trastorno-neurologico-funcional` | Trastorno neurológico funcional o de conversión (solo con diagnóstico de neurología; secuencia común, ruta de crisis en el módulo M-CRISIS y rehabilitación en M-REHAB; hoja semanal en paralelo; diagnóstico solo en el módulo M-DX) | 18 | 77 |
| `26-despersonalizacion-desrealizacion` | Despersonalización / desrealización (TCC específica; hoja semanal en paralelo 16 semanas; precaución de conducción separada de la evitación; diagnóstico solo en el módulo M-DX; DES-B solo como asignación suelta con formulario adecuado) | 15 | 77 |
| `27-amnesia-disociativa` | Amnesia disociativa (abordaje no sugestivo por fases; consentimiento específico y plan para un recuerdo súbito en la fase 0; hoja semanal en paralelo 12 semanas; las piezas no recogen el contenido de lo recordado; diagnóstico solo en la pieza opcional M-EXP) | 17 | 63 |
| `28-pesadillas` | Pesadillas (ensayo en imaginación en cuatro pasos; consentimiento para leer en la fase 0; hoja semanal en paralelo 8 semanas; regla de dos niveles ante señales de otro trastorno del sueño; ninguna pieza nombra el diagnóstico) | 11 | 40 |
| `29-explosivo-intermitente` | Arrebatos (bajar la activación y tiempo fuera con cuatro reglas, otra lectura, ensayo solo en sesión con cierre seguro, plan de mantenimiento; hoja semanal en paralelo 12 semanas; módulo para quien convive con salvaguardas; ninguna pieza nombra el diagnóstico). **No se asigna hasta el dictamen del Colegio y de un jurista** | 13 | 53 |
| `30-juego` | Juego de apuestas (barreras y plan de dinero el primer día; línea base y deudas en la fase 0; señales y alternativas; ideas sobre el azar; aguantar las ganas sin dinero ni acceso; prevención de recaídas; registro semanal en paralelo 14 semanas con avisos de riesgo; seguimiento a 1, 3, 6 y 12 meses) | 14 | 64 |
| `31-evitativo` | Acercarse (encuadre contra el abandono con contacto ante faltas; formas finas de evitar; experimentos con cuatro reglas, también hacia trabajo y relaciones; vergüenza y voz crítica; revisión en la sesión 20; fase 3 de intimidad y agencia solo si se amplía; registro de cinco datos en paralelo 20 semanas; M-IMR condicionado; diagnóstico solo en M-DX) | 14 | 88 |
| `32-dependiente` | Autonomía y dependencia sana (encuadre con fecha de final y contacto entre sesiones; decisiones pequeñas, pasos de autonomía y ratos a solas, decir lo que pienso, despedida; registro semanal en paralelo 16 semanas; diagnóstico solo en el módulo M-DX; no se asigna si alguien controla el móvil del paciente) | 14 | 69 |
| `34-bulimia` | Alimentación (analítica y ECG pedidos y hoja de cuidado físico y dental desde el inicio; línea base; Etapa 1 con registro dos veces por semana; revisión de la semana 5; reglas, cuerpo y disparadores; cierre con plan; registro semanal desagregado de cada conducta para compensar en paralelo 20 semanas; seguimiento a 5 y 20 semanas y 12 meses; laxantes, alcohol y médico como módulos de seguridad; diagnóstico solo en M-DX) | 15 | 82 |
| `33-obsesivo-compulsivo-personalidad` | Flexibilidad (encuadre contra la «terapia perfecta»; costes y valores; eje temprano de trabajo e ira; experimentos «suficientemente bien» en cinco pasos; descanso como exposición a la culpa; plan de una página; registro corto de 3 o 4 datos en paralelo 16 semanas; diagnóstico solo en M-DX) | 12 | 61 |
| `35-complemento-tdcs` | Complemento tDCS, transversal (se añade al protocolo del paciente solo con criterios de entrada; información honesta, comprobación de seguridad, PHQ-9 y «Mi semana con el casco» semanales en paralelo 10 semanas, revisión de la semana 6, M-RET para retirar; ninguna pieza nombra el diagnóstico) | 7 | 29 |

Cada protocolo se carga en Trazo como **un solo workflow** con todos sus bloques dentro. Se llama «Protocolo · <nombre del protocolo>». Ese nombre solo lo ve el clínico; el paciente ve solo los títulos y el contenido de los pasos (decisión de Javier, 7 de diciembre de 2026, que sustituye a la de usar «Plan de trabajo NN»). Los tests «de la sesión» se llaman «<nombre del protocolo> · <test> de la sesión». Cada SQL borra también los nombres «Plan de trabajo NN» de la versión anterior. Burnout, TEPT y TAG añaden además su test «de la sesión» como workflow suelto de un paso. En total: 35 workflows de protocolo, 3 comunes y 3 tests de sesión.

Piezas: 198 apps y 204 documentos, compartidos entre protocolos cuando el contenido es el mismo (por ejemplo, los módulos de autocompasión, rumiación o habilidades DBT). Todas las apps se han probado en un navegador dentro de un marco aislado como el del portal: guardan, envían el progreso y muestran el aviso de riesgo.

## Cómo está organizado cada protocolo

En la fuente (`NN-*.json`) cada protocolo sigue escrito por bloques. `construir.py` los une en **un único workflow por protocolo**, que se asigna una vez, al dar la primera cita. Cada bloque va en su carril (decisión de Javier, 3 dic 2026):

- **Secuencia principal:** Inicio → fases del núcleo en orden → seguimiento. Cada paso se abre `delay_dias` días después de que el paciente **complete** el anterior; al terminar una fase empieza sola la siguiente.
- **Registros en paralelo** (diario de sueño, ataques, rituales, tarjeta diaria, comidas, conductas objetivo, energía, semana con la salud…): empiezan con la primera fase y llegan **por tiempo** (cada paso, `delay_dias` después de abrirse el anterior, lo haya hecho o no). No bloquean ni quedan bloqueados.
- **Módulos y núcleos alternativos** (M-…, ACT, ruta breve): van dentro del workflow pero **llegan apagados**. El clínico los marca al asignar o los activa después en la ficha del paciente; hasta entonces el paciente no los ve.
- **Tests «de la sesión»** (BAT-12, PCL-5, GAD-7): se quedan como workflows sueltos de un paso, porque van atados a cada cita.

El papel de cada bloque se deduce de `cuando_asignar` y del nombre (`rol_de()` en `construir.py`); se puede fijar a mano con `"rol": "inicio" | "fase" | "seguimiento" | "paralelo" | "modulo" | "sesion"` en el bloque.

## Cómo funciona un workflow en Trazo hoy

- Al asignarlo se crea una actividad por paso, con su carril (`carril`, `disparo`, `fase`, `empieza_con_fase`, `modulo`; migración 0066 de Trazo). Se abren el primer paso de la secuencia principal y los registros que empiezan al asignar; el resto, según su disparo. En la secuencia principal, un paso sin hacer bloquea los siguientes.
- Las apps corren en un marco aislado. Guardan lo escrito en el dispositivo y, al pulsar «Enviar a mi psicólogo», mandan su estado (`pieza`, `entradas` o `ficha`, `metricas`) y un resumen de texto.
- Los documentos son HTML estático: se leen y se marcan como leídos.

## Reglas comunes

- **Licencias:** solo tests con licencia comprobada para el ámbito donde se cargan; el texto de los ítems se copia de la fuente oficial. Lo pendiente o con licencia comercial, en papel o fuera.
- **Seguridad:** el portal no es un canal de crisis, y el paciente lo sabe desde el primer documento. Las apps con datos de riesgo muestran el 112 y el 024 en el momento. Las alertas al clínico siguen desactivadas hasta tener el circuito y las simulaciones (TLP v3.1); la marca de riesgo se revisa al empezar la sesión.
- **Sin pautas de riesgo por workflow:** la restricción del tiempo en cama, la exposición con el cuerpo o el peso se pautan en sesión.
- **Derecho a parar:** el paciente puede dejar las tareas o la terapia cuando quiera.

## Para cambiar algo

Se edita la fuente (`NN-*.json`, `piezas/apps/*.json` o `piezas/docs/*.md`) y se ejecuta `python3 workflows/_motor/construir.py`. El script comprueba que cada paso apunta a una pieza o a un test existente y vuelve a generar `dist/`, `carga/` y las fichas `.md`.
