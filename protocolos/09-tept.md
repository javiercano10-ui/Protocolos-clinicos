# Protocolo de trastorno de estrés postraumático

**Versión vigente: 1.1.** Estado de auditoría en [`auditorias/ESTADO.md`](../auditorias/ESTADO.md).

Dec 2, 2026 · @Javier

Copia del documento de Claude Docs: https://claude.ai/artifact/GivniP9BeEfPRJTro3wCBJ

## Cambios v1.1 tras la auditoría de Manus (issue #12)

Estos cambios mandan sobre el texto anterior cuando no coincidan. Auditoría del 02/12/2026: favorable con modificaciones, 7,5/10, sin críticos. Manus considera defendible EMDR como núcleo por defecto por dominio del clínico y decisión compartida, sin que demuestre superioridad.

**Importantes**

- **H01 · Cribado no es remisión.** «Remisión sintomática» pasa a llamarse **respuesta con puntuación bajo el corte de cribado**. Se fija un único corte: **33** (el más alto del intervalo 31-33), usado también en la regla de reentrada. Los 10 puntos se mantienen como criterio de respuesta (el National Center for PTSD los sugiere, con evidencia limitada), no como cambio fiable universal. La remisión diagnóstica sigue siendo por entrevista.
- **H04 · Consumo.** M-PRC pasa a llamarse **M-PRC · prevención de recaídas adaptada**. COPE es un programa de 12 sesiones de 90 minutos que integra PE; con EMDR como núcleo, añadir prevención de recaídas es una extrapolación. Contenido: desencadenantes, manejo del deseo de consumir, acciones alternativas y revisión. Se registran cantidad y consecuencias además de días, sin exigir abstinencia automática. Si se ofrece COPE, es el programa completo con PE.
- **H06 · Restricción del tiempo en cama.** Horario, práctica y ajuste se acuerdan y revisan en sesión. Diario basal, pauta individual y revisión semanal de somnolencia y función. Se adapta o evita ante conducción u ocupación peligrosa, predisposición a manía, epilepsia mal controlada o somnolencia excesiva. Salida por síntomas y funcionamiento. Lo que se hace en tramos breves es una adaptación, no TCC-I completa.
- **H09 · M-LAB y baja.** El plan de retorno no autoriza a trabajar parcialmente durante una incapacidad temporal (LGSS, art. 175.1.b). Antes de ejecutar escalones se confirman el alta o la habilitación y la figura laboral con el recurso competente; el psicólogo no autoriza baja, alta ni porcentaje.

**Moderados**

- **H02 · Versión y periodo del PCL-5.** Se registran archivo, proveedor, idioma y periodo (último mes o última semana). La línea base se pasa en la misma versión que la serie de seguimiento (existe formulario semanal oficial); las series mensual y semanal no se mezclan. La validación española citada usó la traducción de CENTER-TBI con marco mensual en lesión cerebral (el artículo da n = 233 o 253 y α 0,95 o 0,94 según la sección). La validación del ITQ citada es de población general paraguaya online. El consorcio del ITQ lo declara de dominio público; la equivalencia de traducciones no está verificada. ITQ en C0, C2 y C4 cuando hay sospecha de TEPT complejo.
- **H03 · Guías.** No hay fundamento para declarar un vencedor general entre terapias centradas en el trauma; puede haber diferencias en poblaciones concretas. NICE incluye síntomas clínicamente importantes subumbrales; la APA no revisó cuadros subumbrales. La versión breve local no está ensayada.
- **H05 · ACT.** La recomendación de MBSR no se traslada a ACT. ACT se mantiene para barreras y acciones valiosas, con evidencia específica pendiente. Si el paciente rechaza el núcleo, se revisan sus preferencias y se ofrece una ruta informada no centrada en el trauma (como la terapia centrada en el presente, sugerida por el VA/DoD) o intervenciones dirigidas, con objetivos y revisión, y se puede reconsiderar más adelante el trabajo con el trauma.
- **H07 · Pausas y derivación.** La decisión de procesar se toma por riesgo manejable, capacidad de participar y consentimiento, no solo por ausencia de intención o plan: también cuentan la señal de stop, la incapacidad de participar, problemas médicos y la desconexión persistente. M-REG termina con mejora suficiente de la barrera, no con ausencia total de síntomas. Durante una derivación se mantiene la atención y se verifica el recurso antes de prometerlo. La alarma de 3 semanas del PCL-5 nunca retrasa una valoración urgente. Las 48 horas se cuentan desde la evaluación psicosocial si persiste la preocupación.
- **H08 · Dosis y Kit.** Se cuenta la dosis real del núcleo (sesiones de procesamiento recibidas) y se declaran los solapamientos de fases. C1 se adelanta si hay deterioro. Registros mínimos, C4, tiempos y salidas coinciden en prosa y JSON.

## Cómo usar este protocolo

Versión 1, hecha con la investigación avanzada del 2 de diciembre de 2026 y con las reglas de TLP v3.1, depresión mayor v1 y burnout v1. Es un diseño operativo basado en guías (APA 2025, VA/DoD 2023, NICE NG116, ISTSS 2019) y ensayos, no un manual validado. Adultos, consulta privada, un terapeuta.

**Núcleo: una terapia centrada en el trauma, manualizada e individual.**

| Núcleo | Cuándo | Respaldo |
| --- | --- | --- |
| **EMDR (por defecto)** | Es la terapia de primera línea que Javier domina. Encaja especialmente si el paciente no quiere relatar el trauma en detalle o prefiere pocas tareas entre sesiones | Primera línea en VA/DoD 2023, ISTSS 2019 y NICE (trauma no relacionado con combate). Segunda línea («conditional») en APA 2025 |
| CPT (procesamiento cognitivo) | Predominio de culpa, vergüenza o autoculpa; preferencia del paciente; EMDR sin respuesta | Primera línea en las cuatro guías |
| PE (exposición prolongada) | Evitación conductual extensa y miedo marcado; preferencia del paciente | Primera línea en las cuatro guías |
| WET, NET, CT-PTSD | Formato breve (WET, 5 sesiones), traumas múltiples o refugiados (NET); requieren formación específica | Segunda línea o «sugerida» |

Las guías no coinciden en el rango de EMDR: tres de las cuatro revisadas la ponen en primera línea y la APA 2025 la deja en segunda, por una fuerza de evidencia «moderada» y no «moderada-alta». Ningún tratamiento activo centrado en el trauma ha demostrado superioridad sobre otro, pero eso no es equivalencia demostrada. Se le explica al paciente y la elección es compartida. Si EMDR no da respuesta, se cambia a CPT o PE (ver checkpoints).

**Asignación por encaje clínico**

| Estado | Asignación |
| --- | --- |
| TEPT completo (DSM-5-TR o CIE-11) | Este protocolo |
| TEPT complejo (CIE-11 6B41) | Este protocolo; módulo de regulación solo con indicación observable; ITQ en la línea base |
| TEPT subumbral con malestar y deterioro | Este protocolo, versión breve por objetivos |
| TEPT + TLP con autolesión o conducta suicida frecuente | Protocolo de TLP con M-TEPT, o DBT-PTSD si hay formación |
| Pendiente de aclarar | Fase 1; se decide en la sesión 2-3 |

Se registra el estado diagnóstico (completo, subumbral o pendiente de aclarar) y el motivo del encaje. El Kit nunca propone sacar al paciente por no cumplir criterios. El progreso se mide frente a su propia línea base, y la remisión diagnóstica solo cuenta si cumplía el diagnóstico al empezar.

- **Dosis:** 8-12 sesiones de núcleo en trauma único (NICE), más en traumas múltiples o TEPT complejo. Sesiones de 60-90 minutos en el trabajo con la memoria. Es un horizonte organizativo; se avanza por objetivos (en EMDR, SUD 0-1 y VOC 6-7 en las dianas del plan).
- **Formato semi-intensivo:** 2-3 sesiones por semana durante 3-4 semanas si hay alto riesgo de abandono por evitación o urgencia funcional. Los resultados de los programas intensivos de varios terapeutas no se trasladan a esta versión individual.
- **Lo que no es obligatorio:** una fase de estabilización previa. El TEPT complejo, la disociación, la ideación suicida y el consumo no impiden empezar el núcleo. Hay un módulo de regulación solo con indicación observable (ver módulos).
- **Qué cambia respecto a otros protocolos:** aquí EMDR es núcleo y no módulo; la medida principal es el PCL-5 en cada sesión; hay reglas propias de seguridad durante el procesamiento.
- **IFS:** solo lenguaje de formulación («una parte quiere evitar el recuerdo»). Ninguna parte tiene veto sobre el procesamiento.

Reglas de inserción: máximo dos módulos activos con tiempo propio, en tramos de 15-20 minutos. Los módulos no sustituyen al núcleo ni lo retrasan, salvo el de regulación cuando está indicado. El Kit propone y el clínico aprueba.

**Derecho a parar.** El paciente puede parar el procesamiento en cualquier momento (señal de stop pactada) y dejar la terapia cuando quiera, sin sesión de cierre obligatoria. Se le ofrece, sin condicionarla, una última sesión o un informe con el plan y cómo volver.

## Puerta transversal de seguridad

Va por delante de las fases y de los módulos, y se revisa en cada sesión, con más cuidado en las sesiones de procesamiento.

- **Ideación suicida no contraindica empezar.** En un metaanálisis de 48 ECA, los 17 ensayos que no excluían la ideación no dieron efectos distintos de los 31 que sí la excluían (diferencia no significativa, que no prueba equivalencia; resumen). El National Center for PTSD indica que las terapias centradas en el trauma no empeoran la ideación ni la conducta suicida. Solo se pospone el procesamiento si hay intención o plan inminente que pida otro nivel asistencial.
- **Pregunta directa en cada sesión** por ideación e intención. El ítem 9 del PHQ-9 solo dispara la exploración: por encima de 0, valoración en la misma sesión.
- **Sin estratificar con escalas** (NICE NG225). Formulación del riesgo y plan de seguridad colaborativo (Stanley y Brown) al inicio si hay ideación o autolesión, revisado antes de cada sesión de procesamiento.
- **Tras una autolesión:** primero la atención física (urgencias o 112); después valoración psicosocial. Si persiste la preocupación, siguiente atención en 48 horas como máximo (NICE NG225).
- **Amenaza actual:** si el paciente sigue expuesto al agresor o al peligro (convivencia, acoso), la prioridad es la seguridad y la derivación (red CAVI, centro de crisis, oficina de víctimas). Procesar recuerdos pasados con una amenaza real presente es una contraindicación relativa: el miedo es adaptativo. (Consenso; sin guía verificada.)
- **Durante el procesamiento:** señal de stop pactada; anclaje al presente antes de cerrar (ojos abiertos, contacto sensorial, orientación); cierre de sesión incompleta con contención (en EMDR, lugar seguro o contenedor). Nadie sale de una sesión desbordado sin un plan para las próximas horas.
- **Empeoramiento:** se avisa del empeoramiento transitorio (más pesadillas o intrusiones las primeras semanas). Alarma si el PCL-5 sube 10 puntos o más y se mantiene 3 semanas (criterio usado en un ensayo del VA): revisión de seguridad y del plan, no abandono automático.
- **112 y 024:** 112 para emergencias; 024 como línea de apoyo ante la conducta suicida.
- **Alertas del Kit:** desactivadas, con el circuito común de TLP v3.1, hasta fijar cobertura, suplente y plazos y superar las simulaciones. Las apps muestran 112 y 024 al marcar un dato de riesgo; nadie las revisa entre sesiones.
- **No se excluye ni se deriva por una etiqueta** (TLP, disociación, consumo, procesos judiciales). NICE indica no retrasar el tratamiento por procesos judiciales o indemnizaciones.

**Consentimiento informado.** Incluye: el diagnóstico; las opciones de núcleo (EMDR, CPT, PE) con su respaldo y la discrepancia de las guías sobre EMDR; el empeoramiento transitorio posible; que el relato completo no es obligatorio en EMDR; la coordinación posible; qué hace el Kit; y el derecho a parar. Si hay un proceso judicial, se explica que el terapeuta no actúa como perito y que el procesamiento puede cambiar cómo se recuerda o se cuenta el suceso: se decide con el paciente y su abogado cuándo empezar, sin retrasar el tratamiento por sistema.

**Registro de efectos adversos.** Empeoramiento fiable sostenido, disociación que no remite en sesión, autolesión, urgencias, abandono con su motivo. Que no haya eventos no prueba seguridad.

## Ficha del trastorno (lo que el Kit propone al seleccionarlo)

Al seleccionar «TEPT», el Kit abre la puerta de seguridad, pide el estado diagnóstico, el tipo de trauma (único, múltiple, interpersonal temprano) y si hay amenaza actual o proceso judicial. Tres cosas separadas:

- **Diagnóstico:** entrevista clínica con los criterios del DSM-5-TR y de la CIE-11 (TEPT y TEPT complejo). La CAPS-5 es la referencia para informes, pero requiere solicitarla al National Center for PTSD y no está validada en España; como entrevista española, la EGS-R (Echeburúa y colaboradores, 2016).
- **Gravedad:** PCL-5 en cada sesión.
- **Funcionamiento:** objetivos funcionales propios y situación laboral; WSAS en papel.

**Instrumentos**

| Uso | Instrumento | Datos | Licencia | Ámbito |
| --- | --- | --- | --- | --- |
| Principal, cada sesión | PCL-5 | 20 ítems, 0-80. Corte de TEPT probable 31-33 (otros estudios, 28-37). α 0,94-0,96; test-retest 0,74-0,85. Versión española validada en 233 pacientes con lesión cerebral (α 0,95); sin validación en muestra clínica general de TEPT | Dominio público; puede ir en software comercial | Global |
| TEPT complejo, C0 y C4 | ITQ (International Trauma Questionnaire) | TEPT y alteraciones de la autoorganización (CIE-11). Versión española: n = 141, muestra online, α 0,95 | Libre, sin modificar | Global por confirmar; mientras, privado |
| Depresión y seguridad | PHQ-9 | Cada 2 sesiones y en C0 | Libre total | Global |
| Disociación, C0 | DES-II | 28 ítems | Permiso de los autores para uso clínico | Privado |
| Disociación breve | DES-B | — | Ya en el catálogo como global | Global |
| Pesadillas | Registro propio: noches con pesadilla por semana | — | Propio | Global |
| Diagnóstico e informes | CAPS-5 / EGS-R | Entrevistas | CAPS-5: por solicitud; EGS-R: verificar | Fuera de Trazo, en sesión |
| Cogniciones y culpa | PTCI, TRGI | — | Sin verificar (se usan con permiso de los autores) | Pendiente |
| Funcionamiento | WSAS | — | Sin verificar | Papel o historia propia |

Reglas de puntuación: el total solo con todos los ítems; lo que falta no cuenta como cero. Instrumentos distintos no se empalman. El PCL-5 tiene como marco el último mes; para el seguimiento sesión a sesión se usa la versión de la última semana, y se anota cuál se usa.

**Síntomas probables a evaluar**

| Prioridad | Qué se evalúa | Cómo | Activa si | Módulo o acción |
| --- | --- | --- | --- | --- |
| 0 | Riesgo suicida y autolesión | Pregunta directa + ítem 9 del PHQ-9 | Ideación, autolesión o ítem 9 por encima de 0 | Puerta de seguridad; plan de seguridad |
| 1 | Amenaza actual (agresor, acoso) | Entrevista | Exposición real presente | Seguridad y derivación antes del procesamiento |
| 2 | Desregulación que impide la tarea | Entrevista; registro | Autolesión en las últimas semanas, disociación que interrumpe la sesión o crisis que impide asistir | M-REG (regulación breve) |
| 3 | TLP con conducta suicida o autolesión frecuente | Entrevista | Cumple criterios | Protocolo de TLP + M-TEPT |
| 4 | Disociación | DES-II, observación | Desconexión en sesión | Anclaje dentro de la sesión; no cambia el núcleo |
| 5 | Consumo de sustancias | Entrevista | Trastorno por consumo | M-PRC (prevención de recaídas integrada) |
| 6 | Depresión mayor | PHQ-9; entrevista | 10 o más, o criterios | Vigilar; M-ACT si bloquea la asistencia o las tareas |
| 7 | Pesadillas | Registro de noches | Más de 1 noche por semana a mitad del núcleo | M-PES (ensayo en imaginación) |
| 8 | Insomnio | Diario de sueño | Persiste tras el núcleo o impide el tratamiento | M-INS |
| 9 | Culpa y vergüenza | Entrevista | Dominan el cuadro | CPT como núcleo; residual: M-AC |
| 10 | Duelo traumático | Entrevista | Anhelo o búsqueda predominan sobre las intrusiones | Valorar tratamiento de duelo prolongado (pendiente de protocolo) |
| 11 | Baja laboral | Entrevista | De baja o trabajo afectado | M-LAB |

## Línea de sesiones

Total orientativo: 12-16 sesiones (trauma único: 8-12 de núcleo; traumas múltiples o TEPT complejo: más, por objetivos). Son horizontes organizativos, no dosis validadas.

| Fase | Sesiones estimadas | Objetivo | Módulos posibles | Criterio de progresión |
| --- | --- | --- | --- | --- |
| 1. Evaluación y preparación | 2-3 | Diagnóstico y su estado, seguridad, línea base, formulación, elección compartida del núcleo, psicoeducación, recursos de anclaje | M-REG si hay indicación | Formulación compartida, línea base completa, núcleo elegido, plan de seguridad si procede |
| 2. Plan de dianas (EMDR) o preparación del núcleo alternativo | 1-2 | Historia de traumas, mapa de dianas (pasado, disparadores presentes, plantilla de futuro), lugar seguro y contenedor | — | Plan de dianas acordado y recursos probados en sesión |
| 3. Procesamiento | 6-10 | Procesar las dianas del plan (EMDR fases 3-7), o CPT o PE según el núcleo elegido | M-PES, M-INS, M-PRC | Dianas con SUD 0-1 y VOC 6-7, o los objetivos del manual de CPT o PE |
| 4. Disparadores presentes y plantilla de futuro | 1-3 | Procesar disparadores actuales y ensayar el futuro; exposición en vivo a lo evitado | M-LAB, M-AC | Afronta las situaciones evitadas acordadas |
| 5. Cierre y prevención | 1-2 + seguimiento | Plan escrito: disparadores previsibles (aniversarios, juicios), señales tempranas, qué hacer | — | Plan acordado |
| Seguimiento | 1, 3, 6 y 12 meses | Mantener lo logrado | — | Regla de reentrada |

Frecuencia: semanal; 2-3 por semana en el formato semi-intensivo. El procesamiento no se espacia más de 2 semanas si se puede evitar. Ningún punto es una puerta: el paciente puede espaciar, pausar o terminar.

## Checkpoints de medición

| Checkpoint | Cuándo | Qué se mide | Qué se decide |
| --- | --- | --- | --- |
| C0 · Línea base | Fase 1 | Estado diagnóstico, PCL-5, ITQ, PHQ-9, DES-II, objetivos funcionales, situación laboral, noches con pesadilla | Encaje, núcleo, módulo previo si hay indicación |
| Cada sesión | Siempre | PCL-5 (última semana); pregunta directa por ideación; en EMDR, SUD y VOC de la diana | Seguridad; ritmo del procesamiento |
| Cada 2 sesiones | Siempre | PHQ-9 | Depresión |
| C1 · Mitad del núcleo | Hacia la sesión 6-8 | Las cuatro dimensiones; pesadillas e insomnio residuales | Si no hay cambio: revisión estructurada; módulos de pesadillas o sueño |
| C2 · Fin del núcleo | Al cerrar la fase 3-4 | PCL-5, ITQ, PHQ-9, objetivos | Cierre, cambio de núcleo o coordinación |
| C3 · Módulo | Al proponer, revisar o cerrar | Medida de la ficha | Activar, seguir o cerrar |
| C4 · Alta | Al cerrar la fase 5 | PCL-5, ITQ, PHQ-9, objetivos, estado diagnóstico | Alta o seguimiento |
| C5 a C8 · Seguimiento | +1, +3, +6 y +12 meses | PCL-5, PHQ-9, señales de aviso | Regla de reentrada |

**Cuatro dimensiones**

| Dimensión | Pregunta | Cómo se mide |
| --- | --- | --- |
| Aprendizaje | ¿Entiende el modelo, usa los recursos de anclaje, reconoce sus disparadores? | Lista local de habilidades (descriptiva) |
| Conducta | ¿Asiste, hace las prácticas, afronta lo que evitaba? | Asistencia; registro de evitación; prácticas |
| Síntomas | ¿Han bajado las intrusiones, la evitación y la hiperactivación? | PCL-5; ITQ; PHQ-9; noches con pesadilla |
| Funcionalidad | ¿Recupera trabajo, relaciones y actividades? | Objetivos funcionales; situación laboral; WSAS en papel |

**Criterios de cambio** (convenciones locales y descriptivas)

- **PCL-5:** 10 puntos como cambio clínicamente relevante. Es una cifra que viene del PCL para el DSM-IV; los índices del PCL-5 están aún por fijar según el National Center for PTSD. El cambio fiable propio queda pendiente de una DE clínica publicada (con r = 0,82 el umbral sería unas 1,2 DE).
- **Respuesta:** baja de 10 puntos o más en el PCL-5 **y** mejora en algún objetivo funcional. Si una mejora y la otra empeora, **resultado mixto**.
- **Respuesta con puntuación bajo el corte de cribado:** PCL-5 por debajo de 33 y baja de 10 puntos o más. **Remisión diagnóstica:** pérdida del diagnóstico en entrevista, solo si lo cumplía al empezar.
- **Empeoramiento:** subida de 10 puntos o más mantenida 3 semanas: revisión de seguridad.

Un dato ausente no es cero ni mejoría.

**Revisión estructurada sin cambio** (menos de 10 puntos tras unas 8 sesiones de núcleo). En este orden: seguridad y amenaza actual; adherencia y evitación oculta (dentro y fuera de sesión); diana equivocada o recuerdo ancla sin procesar; disociación que bloquea el procesamiento; consumo; proceso judicial que mantiene la activación; cambiar de núcleo (de EMDR a CPT o PE, o al revés); coordinar con psiquiatría.

**Regla de reentrada.** En el seguimiento, el Kit propone una revisión si el PCL-5 sube 10 puntos o más respecto al alta, si vuelve a 33 o más o si el paciente marca una señal de aviso. Se ofrece una sesión de refuerzo (sin evidencia específica de refuerzos en TEPT; extrapolación). La reentrada no es un fracaso.

## Fases del núcleo

**Núcleo protegido.** En cada sesión: revisión del PCL-5 y de la seguridad (5 min), trabajo del núcleo (40-70 min en las de procesamiento) y cierre con anclaje (5-10 min). Los módulos usan el tiempo restante o sesiones propias. Si tres sesiones seguidas pasan sin trabajo del núcleo, se revisa el plan. La atención urgente nunca se pospone.

### Fase 1 · Evaluación y preparación (2-3 sesiones)

1. Historia: tipo de trauma, edad, uno o varios sucesos, amenaza actual, procesos judiciales, tratamientos previos.
2. Puerta de seguridad con preguntas directas; plan de seguridad si procede.
3. Diagnóstico (DSM-5-TR y CIE-11, incluido TEPT complejo) y diferencial: depresión, duelo prolongado, disociación, consumo, psicosis.
4. Línea base C0.
5. Psicoeducación: el TEPT como un recuerdo que no se ha procesado y se vive como presente; la evitación lo mantiene; el empeoramiento transitorio es posible.
6. Elección compartida del núcleo: EMDR por defecto, con CPT y PE como alternativas explicadas.
7. Recursos de anclaje que se prueban en sesión: respiración lenta, anclaje sensorial (5-4-3-2-1), orientación al presente.
8. Lenguaje de partes si ayuda: «hay una parte que no quiere ni acercarse al recuerdo, y tiene motivos; la vamos a escuchar sin dejar que decida por todo el sistema».

Frase de cierre: «Lo que te pasa es la forma en que tu mente intenta protegerte de algo que ya pasó. Vamos a ayudarla a guardarlo como pasado».

Señales de alarma: alargar la preparación por miedo del terapeuta; no preguntar por la amenaza actual; prometer que el recuerdo desaparecerá.

### Fase 2 · Plan de dianas y recursos (1-2 sesiones; EMDR fases 1-2)

1. Línea de vida de sucesos traumáticos y perturbadores (SUD actual de cada uno).
2. Plan de dianas en tres tiempos: recuerdos del pasado (empezando por el recuerdo ancla o el más perturbador que el paciente pueda tolerar), disparadores presentes y plantilla de futuro.
3. Lugar seguro y contenedor, probados en sesión con estimulación bilateral lenta.
4. Prueba de la estimulación bilateral (movimientos oculares, tapping o sonido) para elegir la que tolere.
5. Acuerdo de la señal de stop.

Frase: «No hace falta que me cuentes todos los detalles. Basta con que tengas el recuerdo delante mientras trabajamos».

Señales de alarma: plan de dianas sin disparadores presentes ni futuro; no comprobar que el paciente sabe volver al presente.

### Fase 3 · Procesamiento (6-10 sesiones; EMDR fases 3-7)

1. **Evaluación de la diana:** imagen, creencia negativa, creencia positiva y su VOC (1-7), emoción, SUD (0-10) y localización en el cuerpo.
2. **Desensibilización:** series de estimulación bilateral; tras cada serie, «¿qué notas ahora?»; seguir el material; entretejidos cognitivos si el procesamiento se bloquea.
3. **Instalación** de la creencia positiva cuando el SUD llega a 0-1, hasta VOC 6-7.
4. **Escáner corporal** hasta que no quede perturbación.
5. **Cierre:** si la diana queda incompleta, contenedor y lugar seguro; anclaje al presente; registro de lo que aparezca entre sesiones (diario EMDR).
6. **Reevaluación** al empezar la siguiente sesión (fase 8): SUD de la diana anterior y qué ha cambiado.

Con CPT o PE como núcleo, esta fase sigue su manual (CPT: declaración de impacto, puntos de bloqueo y los cinco temas; PE: exposición imaginal de los puntos calientes y jerarquía en vivo), con las mismas reglas de seguridad y medición.

Frase: «Solo nota lo que aparezca, sin juzgarlo. Puedes parar cuando quieras».

Señales de alarma: disociación que no remite (parar, anclar, bajar la intensidad, valorar M-REG); cerrar una sesión con SUD alto sin contención; saltar disparadores presentes.

### Fase 4 · Disparadores presentes y plantilla de futuro (1-3 sesiones)

1. Procesar los disparadores actuales que siguen activando (lugares, olores, fechas, personas).
2. Plantilla de futuro: imaginar afrontar la situación temida con la creencia positiva.
3. Exposición en vivo a lo que se sigue evitando, en pasos (con PE como núcleo, ya está incluida).

Frase: «Ahora vamos a comprobar que lo que has procesado también vale en tu vida de hoy».

### Fase 5 · Cierre y prevención (1-2 sesiones + seguimiento)

Plan escrito: disparadores previsibles (aniversarios, juicios, noticias), señales tempranas, recursos que funcionan, qué hacer y cuándo volver. PCL-5 al mes y a los 3, 6 y 12 meses.

### Jerarquía ante un atasco

1. Seguridad y amenaza actual.
2. Adherencia y evitación oculta.
3. Dosis y fidelidad del núcleo: dianas bien elegidas, recuerdo ancla, sesiones suficientemente largas.
4. Disociación o desregulación que bloquea (M-REG).
5. Consumo y proceso judicial.
6. Cambio de núcleo (EMDR, CPT o PE).
7. Módulos indicados (máximo dos).
8. Al final, recursos con menos evidencia.

## Módulos por indicación

Máximo dos activos. El responsable es siempre el clínico: el Kit propone y el clínico aprueba. Los observables son convenciones operativas.

| Módulo | Indicación observable | Procedimiento | Tiempo | Medida | Primera revisión | Salida | Respaldo |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M-REG · Regulación breve | Autolesión reciente que impide la tarea; disociación que interrumpe la sesión y no remite con anclaje; consumo que impide asistir sobrio; crisis que impide asistir | Habilidades DBT de tolerancia y regulación, estilo STAIR breve; anclaje | 2-6 sesiones, por objetivos | Episodios por semana; sesiones interrumpidas | 3 sesiones | Desaparece el motivo y se empieza o retoma el núcleo | ECA mixtos: a favor (Cloitre 2010, n = 104); sin beneficio añadido (Oprel 2021). No es requisito universal |
| M-TEPT / DBT-PTSD | TLP o rasgos límite con conducta suicida o autolesión frecuente y TEPT por abuso infantil | Protocolo de TLP con M-TEPT; DBT-PTSD solo con formación | Programa propio | Según TLP | — | — | Un ECA (Bohus 2020, n = 193): DBT-PTSD superó a CPT. No se traslada a añadir habilidades sueltas |
| M-PRC · Prevención de recaídas adaptada (consumo) | Trastorno por consumo comórbido | Prevención de recaídas integrada en el núcleo, mismo terapeuta | 15-20 min por sesión | Días de consumo por semana | 4 sesiones | Consumo estable o derivación | ECA (Back 2019, n = 81): bajó TEPT y consumo; la exposición no empeoró el consumo |
| M-PES · Pesadillas (módulo común del protocolo 28) | Pesadillas que siguen pesando a mitad del núcleo, según el paciente y el clínico (orientativo: más de 1 noche por semana). Sin señales de otro trastorno del sueño de nivel 1 sin valorar | Ensayo en imaginación en cuatro pasos (elegir, escribir en breve, cambiar, ensayar solo la versión nueva). No se empieza por una pesadilla que reproduzca el trauma tal cual | 15-20 min, 3-6 sesiones | Hoja semanal: noches con pesadilla, número, malestar | 3 semanas | Pesan claramente menos (orientativo: menos de 1 noche por semana). Si persisten al terminar el núcleo: protocolo 28 | Evidencia insuficiente en TEPT (APA 2025, VA/DoD 2023); nula en veteranos, un ensayo favorable en TEPT civil. Se dice al paciente |
| M-INS · Insomnio | Insomnio que persiste tras el núcleo o impide el tratamiento | TCC-I (restricción solo en sesión) | 15-20 min, 4-6 sesiones | Diario de sueño | 4 semanas | Eficiencia recuperada | Extrapolación |
| M-AC · Autocrítica y vergüenza | Vergüenza o autocrítica que persisten al final del núcleo | Piezas de la terapia centrada en la compasión, voluntarias | 15-20 min, 4 sesiones | Interferencia 0-10 | 4 sesiones | Interferencia baja | Extrapolación |
| M-EE · Aceptación y valores | Evitación experiencial residual; rechazo informado del núcleo | ACT y prácticas breves de atención | 15-20 min, 4-6 sesiones | Acciones con valor | 4 sesiones | Acciones hechas | MBSR «weak for» en VA/DoD; insuficiente en APA. Complemento, nunca sustituto |
| M-ACT · Activación | Depresión que bloquea la asistencia o las tareas | Activación conductual | 15-20 min, 4 sesiones | Registro de actividad | 4 sesiones | Asiste y hace tareas | Extrapolación |
| M-LAB · Trabajo | Baja laboral o trabajo afectado | Fase 4 del protocolo de burnout | 15-20 min, 3-6 sesiones | Situación laboral, horas | 4 sesiones | Plan en marcha | Extrapolación |

M-RA y M-VT son maniobras transversales breves y no cuentan. El lenguaje de partes no tiene módulo propio.

**Nota de dependencia (5 de diciembre de 2026, desde el protocolo 27 de amnesia disociativa; no reabre este protocolo).** Cuando el recuerdo que se va a procesar ha vuelto hace poco tras una laguna y no está corroborado: (1) se revisa antes el diagnóstico (si la laguna se limitaba al trauma, es un TEPT y se trata aquí); (2) se anota cómo volvió (sin clave, tras una clave o tras información de otra persona) y se deja un relato literal y fechado antes de la primera sesión de procesamiento; (3) no se usan técnicas que aporten contenido ni que busquen recuerdos anteriores, y en EMDR se trabaja solo con dianas que el paciente recuerda; (4) no se confirma ni se desmiente el hecho; y (5) el consentimiento incluye la maleabilidad de la memoria y las posibles repercusiones legales.

**Nota de dependencia (5 de diciembre de 2026, desde el protocolo 28 de pesadillas; no reabre este protocolo).** Frontera entre M-PES y el protocolo de pesadillas: mientras dura el núcleo de TEPT se usa M-PES; si las pesadillas persisten al terminar, o son el problema principal con el TEPT estable, se pasa al protocolo 28; nunca los dos a la vez. Los umbrales de M-PES (más de una noche por semana para activar, menos de una para salir) se leen como orientativos: la indicación es que las pesadillas sigan pesando a mitad del núcleo, según el paciente y el clínico. Dato útil para decidir el paso: tras tratar el TEPT en militares, en torno a la mitad seguía con pesadillas, y el 13 % entre quienes ya no tenían TEPT (Pruiksma 2016, leído en resumen).

**M-PES como módulo común (5 de diciembre de 2026, decisión de Javier).** M-PES usa desde hoy las piezas del protocolo 28: la hoja semanal (`A-PES-SEM`), el documento «Pesadillas: cambiar el guion» (`D-MOD-PES`) y «Mi sueño, con otro guion» (`A-PES-GUION`). Sustituyen al registro diario y al documento anteriores. El mismo módulo se puede activar en el protocolo de insomnio.

## Fuera del protocolo de TEPT

- **Técnicas de IFS como tratamiento:** solo un piloto sin grupo control (n = 17). Queda el lenguaje de formulación.
- **Somatic Experiencing, sensoriomotor y marco polivagal como tratamiento:** un ECA de SE frente a lista de espera (n = 63) y ninguno frente a tratamiento activo; el polivagal es un marco explicativo sin ensayos. Se usan solo técnicas de anclaje corporal dentro de la sesión.
- **TFP y psicodinámica:** sin evidencia en TEPT (APA 2025: insuficiente). Se mantiene en el protocolo de TLP.
- **Estabilización obligatoria y prolongada** antes del procesamiento: no demostrada y puede retrasar un tratamiento eficaz (De Jongh y colaboradores, 2016).
- **TCC-T en grupo** como núcleo: no coste-efectiva según NICE.
- **MDMA asistida:** no autorizada en la UE ni en España; experimental.
- **Benzodiacepinas y cannabis:** VA/DoD 2023 recomienda en contra (decisión médica; se informa y se coordina).
- **Actuar como perito** del propio paciente: se separan los roles.

## Coordinación con otros profesionales

| Disparador | Con quién | Qué se hace |
| --- | --- | --- |
| Preferencia por medicación, depresión grave, sin respuesta (menos de 10 puntos tras un curso completo) | Psiquiatría o médico de familia | ISRS o venlafaxina son segunda línea (APA 2025); la psicoterapia va por delante |
| Pesadillas resistentes | Psiquiatría | Prazosina: VA/DoD débil a favor para pesadillas; el ensayo PACT (n = 304) no mostró beneficio |
| Uso de benzodiacepinas | Médico prescriptor | Valorar retirada programada |
| Psicosis, consumo con riesgo de abstinencia, riesgo suicida con preocupación persistente | Psiquiatría, urgencias, adicciones | Derivación con informe, sin cerrar el tratamiento |
| Violencia de género | Red CAVI (Región de Murcia) | Atención psicológica, social y jurídica gratuita sin denuncia previa (teléfono por verificar) |
| Violencia sexual | Centro de crisis 24 horas de la Región de Murcia | Sin denuncia previa (nombre y dirección por verificar) |
| Víctima de cualquier delito | Oficina de Asistencia a las Víctimas (Murcia, Cartagena) | Información y apoyo en el proceso (teléfonos por verificar) |
| Informe pericial o baremo de tráfico | Perito independiente | El terapeuta puede emitir un informe clínico, no pericial |

**Informes.** Documentan diagnóstico, tratamiento y evolución. En accidentes de tráfico, el baremo de la Ley 35/2015 valora el TEPT con 1-15 puntos (tramos por verificar en el BOE). Para informes medicolegales la referencia es la CAPS-5; en España se complementa con la EGS-R.

## JSON para el Kit

El JSON completo está en el repositorio: `kit/tept.json` (mismo formato que `kit/depresion-mayor.json`). Lo esencial:

- `nucleo.por_defecto: EMDR`, con CPT, PE y WET/NET/CT-PTSD como alternativas, el rango de EMDR en cada guía y `superioridad_entre_activas: no_demostrada_no_equivalencia`; `estabilizacion_obligatoria: false`.
- `seguridad.ideacion_contraindica_nucleo: false`; posponer el procesamiento solo con intención o plan inminente o amenaza actual; alarma si el PCL-5 sube 10 puntos durante 3 semanas.
- `gravedad`: PCL-5 cada sesión (global), ITQ en C0, C2 y C4 (privado hasta confirmar), PHQ-9 cada 2 sesiones; `diagnostico_por_escala: false`.
- Módulos: M-REG, M-PRC, M-PES, M-INS, M-AC, M-EE, M-ACT, M-LAB y M-TEPT; máximo dos activos.
- `criterios`: 10 puntos del PCL-5 como cambio relevante (extrapolado del PCL para DSM-IV); cambio fiable pendiente; respuesta = PCL-5 **y** funcionalidad; resultado mixto.
- `alertas`: `desactivada_hasta_simulaciones` (circuito común TLP v3.1).

## Evidencia y fuentes

| Afirmación | Fuente | Qué se leyó | Nota |
| --- | --- | --- | --- |
| CPT, PE y TCC-T primera línea; CT, EMDR y NET segunda | APA 2025 | Texto completo (pp. 1-11) | EMDR rebajada por fuerza de evidencia «moderada» |
| CPT, EMDR y PE primera línea; CT, PCT y WET sugeridas | VA/DoD 2023 | Resumen | Psicoterapia antes que fármacos |
| TCC-T individual 8-12 sesiones; EMDR en trauma no relacionado con combate | NICE NG116 (2018) | Resumen y fuente secundaria | No retrasar por procesos judiciales |
| CPT, CT, EMDR, TCC-T y PE recomendación fuerte | ISTSS 2019 | Resumen | Enfoque personalizado en TEPT complejo |
| Sin superioridad demostrada entre terapias activas | APA 2025 | Texto completo | No es equivalencia |
| Abandono del 16 % (115 ECA, 7.724 participantes) | Lewis y colaboradores (2020) | Resumen | Problema práctico principal |
| Estabilización previa no demostrada como necesaria | De Jongh y colaboradores (2016) | Resumen | |
| STAIR + exposición: más remisión sostenida | Cloitre y colaboradores (2010), n = 104 | Resumen | Abandono por brazo sin denominador verificado |
| STAIR + PE no mejoró a la PE estándar | Oprel y colaboradores (2021) | Resumen | |
| DBT-PTSD superó a CPT en abuso infantil con rasgos límite | Bohus y colaboradores (2020), n = 193 (98/95) | Resumen | Programa de unas 45 sesiones |
| La disociación no modera el resultado | Hoeboer y colaboradores (2020), 21 ensayos, 1.714 pacientes | Resumen | Calidad subóptima de los estudios |
| La ideación suicida no cambia el efecto | Metaanálisis de 48 ECA (2021) | Resumen | No significativo no es equivalencia |
| COPE redujo TEPT y consumo | Back y colaboradores (2019), n = 81 | Resumen | Veteranos, 90 % hombres |
| Pesadillas: IRT y prazosina con evidencia insuficiente o negativa | APA 2025; VA/DoD 2023; Raskind (2018), n = 304 | Texto y resumen | |
| PCL-5: corte 31-33; dominio público | Bovin (2016); National Center for PTSD | Resumen | Índices de cambio del PCL-5 por fijar |
| PCL-5 española, α 0,95 | Haghish y colaboradores (2024), n = 233 | Resumen | Muestra de lesión cerebral |
| ITQ español, α 0,95 | Validación española, n = 141 | Resumen | Muestra online |
| SE: d 0,94-1,26 frente a lista de espera | Brom y colaboradores (2017), n = 63 | Resumen | Sin control activo |
| IFS: piloto sin control | Hodgdon y colaboradores (2022), n = 17 | Resumen | |

**Pendiente de verificar:** Phoenix Australia, ESTD, ACT y CFT en TEPT, duelo prolongado, ira, DE clínica del PCL-5, licencias de PTCI, TRGI y EGS-R, uso de la CAPS-5 en software, sesiones de refuerzo, requisitos de certificación, recursos y teléfonos de Murcia, tramos del baremo de tráfico, y que la versión de la última semana del PCL-5 sea aceptable para el seguimiento.

**Lecturas.** Shapiro, *EMDR Therapy: Basic Principles, Protocols, and Procedures* (3.ª ed., verificar); Resick, Monson y Chard, *Cognitive Processing Therapy for PTSD* (verificar); Foa, Hembree, Rothbaum y Rauch, *Prolonged Exposure Therapy for PTSD* (2.ª ed., verificar título); Sloan y Marx, *Written Exposure Therapy for PTSD*; Cloitre, Cohen y Koenen, *Treating Survivors of Childhood Abuse* (verificar edición); Back y colaboradores, COPE (verificar título); APA 2025; De Jongh y colaboradores (2016).
