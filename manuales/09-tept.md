# Manual del protocolo de trastorno de estrés postraumático

Copia del documento de Claude Docs: https://claude.ai/artifact/5urMtCUrU521kQNzZMX8Hd

> **Versión 1.1 (auditoría de Manus, issue #12).** «Remisión sintomática» pasa a «respuesta con puntuación bajo el corte de cribado» (PCL-5 < 33 y baja de 10); M-COPE pasa a M-PRC (prevención de recaídas adaptada, extrapolación); la serie del PCL-5 mantiene versión y periodo; ACT no hereda la evidencia de MBSR; ante rechazo del núcleo se ofrece una ruta no centrada en el trauma; restricción de sueño con precauciones; M-LAB no autoriza trabajar durante la baja. Detalle en la sección «Cambios v1.1» del protocolo.

## 1. Para qué sirve y cómo leerlo

Este manual explica, técnica por técnica, el protocolo de TEPT: de dónde viene cada pieza, por qué se espera que funcione, cómo se hace en sesión y qué tarea del workflow de Trazo sale de ella. **No sustituye a la formación acreditada en EMDR, CPT o PE ni a la supervisión.** Lo que el protocolo marca como pendiente de verificar sigue pendiente aquí.

Van juntos:

- **El protocolo** (`protocolos/09-tept.md` y `kit/tept.json`): qué se hace, cuándo y con qué medidas. Manda sobre este manual.
- **El workflow** (`workflows/09-tept.json`): 14 workflows con 4 documentos y 3 apps nuevas más las piezas compartidas.
- **Este manual:** el porqué y el cómo.

Una decisión que recorre todo el manual: **EMDR es el núcleo por defecto** porque es una terapia de primera línea en tres de las cuatro guías revisadas y es la que Javier domina. La APA 2025 la pone en segunda línea; CPT y PE son primera línea en todas. Ninguna terapia activa ha demostrado superioridad sobre otra, pero eso no es equivalencia demostrada. Por eso CPT y PE se ofrecen como alternativas y como plan B si EMDR no da respuesta.

## 2. El TEPT en dos páginas

### Qué es

El TEPT aparece tras exponerse a muerte, lesión grave o violencia sexual, real o amenazada. Tiene cuatro grupos de síntomas en el DSM-5-TR: reexperimentación (intrusiones, pesadillas, reacciones ante recordatorios), evitación, alteraciones negativas de cognición y ánimo (culpa, vergüenza, creencias de peligro, desapego) e hiperactivación. La CIE-11 define un TEPT más estrecho (reexperimentación en presente, evitación, sensación de amenaza) y añade el **TEPT complejo** (6B41): TEPT más alteraciones de la autoorganización (desregulación afectiva, autoconcepto negativo, problemas de relación), habitualmente tras trauma prolongado o repetido del que era difícil escapar.

### Qué lo mantiene

Los modelos de los tratamientos núcleo coinciden en lo esencial:

1. **El recuerdo no se ha integrado como pasado.** Está fragmentado, cargado de sensaciones y se activa con disparadores como si el peligro siguiera presente. El modelo de EMDR (procesamiento adaptativo de la información, Shapiro) lo describe como un recuerdo almacenado de forma disfuncional que no se ha conectado con la información adaptativa que la persona ya tiene.
2. **Significados que mantienen la amenaza:** «es culpa mía», «el mundo es peligroso», «no puedo confiar en nadie». Es el foco de CPT y de la terapia cognitiva de Ehlers y Clark.
3. **La evitación** (de recuerdos, sitios, emociones) impide que el recuerdo se procese y que se aprenda que el peligro ha pasado. Es el foco de PE.

Las tres terapias núcleo atacan estos tres puntos desde ángulos distintos, y por eso dan resultados parecidos.

### Lo que dice la evidencia, en una frase cada cosa

- **Terapias centradas en el trauma** por delante de la medicación en todas las guías (APA 2025, VA/DoD 2023, NICE NG116, ISTSS 2019).
- **Estabilización previa:** no se ha demostrado necesaria (De Jongh y colaboradores, 2016). STAIR + exposición mejoró la remisión frente a apoyo + exposición (Cloitre 2010, n = 104), pero STAIR + PE no mejoró a la PE estándar (Oprel 2021).
- **Disociación:** no moderó el resultado en un metaanálisis de 21 ensayos y 1.714 pacientes (Hoeboer 2020; calidad subóptima).
- **Ideación suicida:** los ensayos que no la excluían no dieron efectos distintos (metaanálisis de 48 ECA; no significativo no es equivalencia).
- **Abandono:** alrededor del 16 % en ensayos (115 ECA, 7.724 participantes). Es el principal problema práctico.

## 3. Mapa del tratamiento

| Fase | Objetivo | Técnicas (ficha) | Piezas del workflow |
| --- | --- | --- | --- |
| 1. Evaluación y preparación (2-3 s.) | Diagnóstico, seguridad, línea base, formulación, elección del núcleo | 4.1 Formulación y elección; 4.2 Recursos de anclaje | TEPT · 0 Inicio; TEPT · 1 (D-TEPT-01, D-TEPT-02); PCL-5 de la sesión |
| 2. Plan de dianas (1-2 s.) | Línea de vida, plan en tres tiempos, lugar seguro y contenedor | 4.3 Plan de dianas | — |
| 3. Procesamiento (6-10 s.) | Procesar las dianas | 4.4 EMDR fases 3-8; 4.5 CPT y PE como alternativas | TEPT · 2 (D-MOD-EMDR, A-MOD-EMDR semanal) |
| 4. Disparadores presentes y futuro (1-3 s.) | Recuperar lo evitado | 4.6 Plantilla de futuro y exposición en vivo | TEPT · 4 (D-TEPT-03, A-TEPT-EVIT) |
| 5. Cierre (1-2 s. + seguimiento) | Plan escrito | 4.7 Prevención | TEPT · 5 (A-TEPT-PREV); seguimiento |

**Módulos:** M-REG (ficha 4.8), M-PES (4.9), M-PRC (4.10) y los compartidos (4.11). Regla de tareas: una nueva por semana más el registro; los recursos de anclaje, M-REG y el plan de seguridad son estabilización y quedan fuera del límite.

## 4. Fichas de técnicas

### 4.1 Formulación y elección compartida del núcleo

**De dónde viene.** Formulación de caso de la TCC y el modelo de procesamiento adaptativo de la información de EMDR (Shapiro). Elección compartida: las guías dan peso a la preferencia informada.

**Por qué funciona.** No hay moderadores robustos que asignen pacientes a una terapia. La preferencia y la alianza se asocian a menos abandono y mejor resultado (alianza con efecto medio en revisiones).

**Cómo se hace.** Tras la línea base, se explica el modelo con los síntomas del paciente y se presentan las opciones: EMDR (no requiere relato detallado, pocas tareas entre sesiones), CPT (útil si dominan la culpa o la vergüenza) y PE (útil si domina la evitación). Se recomienda EMDR y se respeta la elección.

> «Hay varias terapias que funcionan parecido. Yo trabajo sobre todo con EMDR, que no te obliga a contar todos los detalles. Si en algún momento no avanzamos, tenemos otras opciones.»

Lenguaje de partes si ayuda: «una parte de ti no quiere ni acercarse al recuerdo; tiene sus motivos, y la vamos a tener en cuenta sin que decida por ti».

**Pieza.** D-TEPT-01.

**Errores.** Presentar EMDR como superior; no preguntar por amenaza actual o proceso judicial; usar la formulación de partes para retrasar el procesamiento.

### 4.2 Recursos de anclaje

**De dónde viene.** Técnicas de orientación y anclaje sensorial usadas en los manuales de trauma y en la fase de preparación de EMDR (lugar seguro, contenedor).

**Por qué funciona.** Permiten salir de la reexperimentación o de la disociación y cerrar sesiones incompletas. No hay ensayos de su eficacia aislada; son herramientas de seguridad dentro del procedimiento.

**Cómo se hace.** Se practican en sesión antes de procesar: orientación 5-4-3-2-1 con fecha, lugar y edad; pies en el suelo; respiración con espiración larga; lugar seguro con estimulación bilateral lenta. Se comprueba que el paciente vuelve al presente en pocos minutos.

> «Eso fue entonces. Esto es ahora. Dime tres cosas que ves en esta habitación.»

**Pieza.** D-TEPT-02.

**Errores.** Convertir los recursos en una fase de semanas; pedir respiración lenta a quien le agobia centrarse en el cuerpo (usar la orientación).

### 4.3 Plan de dianas (EMDR fases 1-2)

**De dónde viene.** Protocolo estándar de EMDR en tres tiempos (pasado, presente, futuro).

**Cómo se hace.** Línea de vida con los sucesos perturbadores y su SUD actual. Elección de dianas: recuerdo ancla o el más perturbador tolerable; después, disparadores presentes y plantilla de futuro. Prueba de la estimulación bilateral y acuerdo de la señal de stop.

> «No necesito todos los detalles. Me basta con una imagen que represente lo peor.»

**Errores.** Plan solo con recuerdos del pasado; empezar por un recuerdo que el paciente no tolera sin haber probado los recursos.

### 4.4 Procesamiento con EMDR (fases 3-8)

**De dónde viene.** Shapiro (1989 en adelante); manual de la 3.ª edición (verificar).

**Por qué funciona.** Mecanismo propuesto: la estimulación bilateral con atención dual favorece la reconsolidación del recuerdo y su conexión con información adaptativa; también se ha propuesto que la carga de la memoria de trabajo reduce la viveza y la emoción del recuerdo. El mecanismo no está establecido. Eficacia: primera línea en VA/DoD, ISTSS y NICE; sin diferencias frente a TCC-T en comparaciones directas (no es equivalencia).

**Cómo se hace.**
1. Evaluación: imagen, creencia negativa, creencia positiva y VOC, emoción, SUD y sensación corporal.
2. Desensibilización: series de estimulación bilateral; «¿qué notas ahora?»; seguir el material; entretejidos si se bloquea.
3. Instalación de la creencia positiva con SUD 0-1 hasta VOC 6-7.
4. Escáner corporal.
5. Cierre: contenedor y lugar seguro si queda incompleta; anclaje; diario entre sesiones.
6. Reevaluación al inicio de la sesión siguiente.

> «Solo nota lo que aparezca. No tienes que hacer nada con ello.»

**Pieza.** D-MOD-EMDR y A-MOD-EMDR (registro semanal entre sesiones).

**Errores y alarmas.** Bucles sin cambio (entretejido, cambiar el tipo de estimulación, revisar si falta un recuerdo ancla); disociación que no remite (parar, anclar, valorar M-REG); cerrar con SUD alto sin contención.

### 4.5 CPT y PE como núcleos alternativos

**CPT** (Resick, Monson y Chard): declaración de impacto, identificación de puntos de bloqueo, hojas de preguntas y patrones, y los cinco temas (seguridad, confianza, poder y control, estima, intimidad). Unas 12 sesiones. Indicada si dominan la culpa o la vergüenza.

**PE** (Foa y colaboradores): psicoeducación, respiración, exposición imaginal grabada con procesamiento posterior, centrada después en los puntos calientes, y jerarquía de exposición en vivo. 8-15 sesiones de unos 90 minutos.

Las hojas de trabajo son material del manual oficial y van en papel. Ambas se aplican solo con formación específica; si no se tiene, se deriva.

### 4.6 Plantilla de futuro y exposición en vivo

**De dónde viene.** Fase de futuro del protocolo de EMDR y exposición en vivo de PE.

**Por qué funciona.** Comprueba en la vida real que lo procesado se mantiene y corrige la evitación que queda por costumbre. La repetición es la dosis.

**Cómo se hace.** Lista de situaciones evitadas con su malestar 0-10; empezar por 3-5; quedarse hasta que baja o se comprueba que lo temido no ocurre; repetir; subir. Solo situaciones seguras.

> «¿Qué crees que pasaría si fueras a esa calle esta semana? Comprobémoslo.»

**Pieza.** D-TEPT-03 y A-TEPT-EVIT.

**Errores.** Exposición a una amenaza real; conductas de seguridad que la neutralizan; una sola práctica.

### 4.7 Prevención

Plan escrito en sesión: lo logrado, lo que ayuda, disparadores previsibles (aniversarios, juicios, noticias), señales de aviso y qué hacer. Seguimiento con PCL-5 a 1, 3, 6 y 12 meses y sesión de refuerzo si sube 10 puntos (sin evidencia específica de refuerzos; extrapolación). **Pieza:** A-TEPT-PREV.

### 4.8 M-REG · Regulación breve

**De dónde viene.** Habilidades DBT (Linehan) y STAIR (Cloitre).

**Por qué funciona.** Resultados mixtos: STAIR + exposición mejoró la remisión en un ECA (n = 104) y no añadió beneficio en otro (Oprel 2021). DBT-PTSD completo superó a CPT en abuso infantil con rasgos límite (n = 193), pero eso no se traslada a unas habilidades sueltas.

**Cómo se hace.** Solo con indicación observable (autolesión reciente que impide la tarea, disociación que interrumpe la sesión, consumo que impide asistir sobrio, crisis). 2-6 sesiones de tolerancia al malestar y regulación, con salida por objetivos y vuelta al núcleo.

**Pieza.** D-MOD-DBT y A-MOD-DBT. Manual transversal de DBT **pendiente**.

**Errores.** Usarlo como fase obligatoria; prolongarlo sin criterio de salida.

### 4.9 M-PES · Pesadillas (ensayo en imaginación)

**De dónde viene.** Terapia de ensayo en imaginación (Krakow y colaboradores; verificar).

**Por qué funciona.** Se propone que ensayar despierto un guion nuevo cambia el guion del sueño. La APA 2025 y el VA/DoD 2023 consideran la evidencia insuficiente; se dice al paciente.

**Cómo se hace.** Si a mitad del núcleo las pesadillas siguen pesando, según el paciente y el clínico (orientativo: más de una noche por semana). Es el módulo común del protocolo de pesadillas (28): elegir una pesadilla que no sea la peor ni una réplica del trauma, escribirla en breve, cambiarla como quiera y ensayar solo la versión nueva unos minutos al día. Antes, preguntas por otros trastornos del sueño. Si persisten al terminar el núcleo, protocolo de pesadillas; nunca los dos a la vez.

**Pieza.** A-PES-SEM (hoja semanal), D-MOD-PES y A-PES-GUION. Sustituyen desde el 5 de diciembre de 2026 a D-TEPT-04 y A-TEPT-PES.

### 4.10 M-PRC · Prevención de recaídas adaptada (consumo)

Inspirado en COPE (Back y colaboradores): PE con prevención de recaídas integrada, 12 sesiones de 90 minutos, mismo terapeuta; un ECA (n = 81, veteranos) redujo TEPT y consumo. M-PRC no es COPE: con EMDR como núcleo, añadir prevención de recaídas es una extrapolación. Contenido: desencadenantes, manejo del deseo de consumir, acciones alternativas y revisión; se registran días, cantidad y consecuencias, sin exigir abstinencia automática. Si se quiere COPE, se da el programa completo con PE. Se hace en sesión; no tiene pieza en Trazo.

### 4.11 Módulos compartidos (fichas breves)

- **M-INS:** TCC-I con A-MOD-INS y D-MOD-INS. Manual transversal **pendiente**.
- **M-AC:** autocompasión para vergüenza residual, con D-MOD-AC y A-MOD-AC. Manual transversal **pendiente**.
- **M-EE:** ACT para evitación experiencial residual, con D-MOD-EE y A-MOD-EE. Complemento, nunca sustituto del núcleo. Manual transversal **pendiente**.
- **M-ACT:** activación conductual si la depresión bloquea la asistencia.
- **M-LAB:** retorno al trabajo; ver el manual de burnout. No autoriza trabajar a ratos durante una baja: antes de los escalones se confirma el alta o la habilitación.

## 5. Casos ilustrativos ficticios

### Inicio · Elena, 34 años, accidente de tráfico

Hace 8 meses, choque en autovía. No conduce, se sobresalta con frenazos y tiene pesadillas. PCL-5 de 52; PHQ-9 de 11, ítem 9 en 0; niega ideación. Hay un proceso con la aseguradora.

- **Estado:** TEPT completo, trauma único.
- **Decisión:** EMDR como núcleo; se explica que el proceso judicial no obliga a esperar y que el terapeuta no actuará como perito.
- **Plan:** recursos de anclaje en la sesión 2; plan de dianas con el impacto, el sonido del frenazo y conducir por la autovía como futuro.

### Atasco · Raúl, 41 años, agresión

Tras 8 sesiones de EMDR, el PCL-5 ha bajado de 58 a 54. La revisión estructurada muestra que sigue saliendo solo de noche acompañado y que bebe para dormir. Aparece además un recuerdo infantil de violencia en casa que no estaba en el plan.

- **Decisión:** se añade M-PRC, se reformula el plan con el recuerdo infantil como ancla y se pacta exposición en vivo. Si en 4 sesiones no hay cambio, se ofrece CPT.
- **Lección:** antes de cambiar de núcleo, revisar dianas, evitación oculta y consumo.

### Cierre · Sara, 27 años, agresión sexual

Tras 12 sesiones (EMDR con las dianas y plantilla de futuro), el PCL-5 pasa de 61 a 18 y ha vuelto a la universidad. Respuesta con puntuación bajo el corte de cribado (33); la remisión diagnóstica se confirma por entrevista.

- **Plan de prevención:** aniversario y juicio como fechas de riesgo; señales: volver a evitar el campus y dormir mal.
- **Seguimiento:** a los 3 meses el PCL-5 sube a 30 tras declarar en el juicio; se ofrece una sesión de refuerzo (regla de reentrada).

## 6. Seguridad y coordinación

- **La ideación no contraindica empezar;** se pospone el procesamiento solo con intención o plan inminente o amenaza actual. Pregunta directa en cada sesión; sin estratificar con escalas; plan de seguridad revisado antes de procesar; 48 horas tras autolesión con preocupación persistente.
- **Amenaza actual:** si sigue conviviendo con el agresor, primero seguridad y derivación (red CAVI, centro de crisis, oficina de víctimas; teléfonos por verificar).
- **Cierre de cada sesión de procesamiento:** anclaje, contenedor si queda incompleta y plan para las próximas horas.
- **Empeoramiento:** subida de 10 puntos o más en el PCL-5 durante 3 semanas: revisión.
- **Alertas del Kit desactivadas** hasta las simulaciones; las apps muestran 112 y 024.
- **Psiquiatría:** preferencia por medicación, depresión grave, sin respuesta, psicosis, pesadillas resistentes, benzodiacepinas.
- **Informes:** clínicos, no periciales. Ejemplo: «Diagnóstico de TEPT (DSM-5-TR), en tratamiento con EMDR desde…, PCL-5 de 52 a 18».

## 7. Glosario y lecturas

### Glosario

- **SUD:** malestar subjetivo de 0 a 10. **VOC:** validez de la creencia positiva de 1 a 7.
- **Diana:** recuerdo o disparador que se procesa en EMDR. **Recuerdo ancla:** el más antiguo que alimenta el problema.
- **Entretejido:** intervención breve del terapeuta cuando el procesamiento se bloquea.
- **Punto de bloqueo (CPT):** creencia que impide recuperarse. **Punto caliente (PE):** momento más perturbador del recuerdo.
- **TEPT complejo:** CIE-11 6B41. **ITQ:** cuestionario de TEPT y TEPT complejo.

### Lecturas

- Shapiro, *Eye Movement Desensitization and Reprocessing (EMDR) Therapy: Basic Principles, Protocols, and Procedures* (3.ª ed., verificar).
- Resick, Monson y Chard, *Cognitive Processing Therapy for PTSD: A Comprehensive Manual* (verificar).
- Foa, Hembree, Rothbaum y Rauch, *Prolonged Exposure Therapy for PTSD* (2.ª ed., verificar título).
- Sloan y Marx, *Written Exposure Therapy for PTSD*.
- Cloitre, Cohen y Koenen, *Treating Survivors of Childhood Abuse* (verificar edición).
- APA (2025), guía de práctica clínica del TEPT en adultos; De Jongh y colaboradores (2016); Bohus y colaboradores (2020).
