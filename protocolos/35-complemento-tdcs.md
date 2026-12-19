# Complemento tDCS (estimulación transcraneal con corriente directa)

**Versión 1.0 · 19 de diciembre de 2026 · @Javier.** Sin auditar: pendiente de una revisión externa (Manus, Gemini o subagente auditor) antes del primer uso.

No es un protocolo de trastorno. Es un **complemento transversal** que se añade al protocolo que ya sigue el paciente (07 depresión mayor, 03 distimia, 04 TLP u otro) cuando se cumplen los criterios de entrada. El workflow del paciente es `workflows/35-complemento-tdcs.json`.

## 1. Principios

- **La terapia es el tratamiento principal.** La tDCS es un complemento opcional con evidencia modesta en depresión y escasa en ansiedad y trauma.
- **Sin conflicto de interés.** El paciente compra o alquila el casco directamente al fabricante (Flow, con marcado CE como producto sanitario para la depresión). El clínico no cobra por el aparato ni por las sesiones de casco.
- **Un complemento cada vez.** No se combina con taVNS ni con otro aparato durante el mismo periodo, para poder atribuir el efecto.
- **Se mide y se retira** si no aporta (regla de la semana 6).
- **Coordinación médica obligatoria:** psiquiatra o médico de cabecera informados antes de empezar.
- **Pendiente antes del primer uso:** confirmar con el COP de la Región de Murcia que supervisar tDCS domiciliaria entra en las competencias del psicólogo general sanitario, y con el seguro de responsabilidad civil que la cubre.

## 2. Instrumentos

| Instrumento | Quién | Cuándo | Dónde |
| --- | --- | --- | --- |
| HAM-D-17 | Clínico (heteroaplicada) | Semana 0, semana 6 y semana 10 | Papel, en sesión. Versión española de Ramos-Brieva y Cordero (1986). Comprobar licencia y fuente oficial antes de cargarla en Trazo. |
| PHQ-9 | Paciente | Línea base y cada semana durante 10 semanas; al terminar y al mes | Trazo (workflow 35). El ítem 9 sigue la puerta de seguridad del protocolo del paciente. |
| Cribado de hipomanía | Clínico | Semana 0 | **Entrevista** con criterios DSM-5-TR. El MDQ está fuera (licencia) y el HCL-32 pendiente. |
| Comprobación de seguridad | Paciente | Semana 0 | App `A-NEU-SEG`, revisada en sesión antes de usar el casco |
| Mi semana con el casco | Paciente | Semanal, 10 semanas | App `A-NEU-SEM`: adherencia, piel, dolor de cabeza, ánimo, señales de aceleración |

## 3. Criterios de entrada (todos)

1. **Episodio depresivo mayor** como problema que se trata con el casco (puede ir sobre otro diagnóstico de base, ver §6). No se indica para ansiedad, trauma ni rasgos de personalidad como objetivo principal.
2. **Gravedad moderada o mayor:** HAM-D-17 ≥ 16, o PHQ-9 ≥ 15 si aún no se ha pasado la HAM-D.
3. **Respuesta insuficiente a la terapia** (menos de un 25-30 % de mejora del PHQ-9 tras unas 8 sesiones del núcleo), o el paciente rechaza la medicación o no la tolera.
4. **Sin contraindicaciones** en la comprobación de seguridad (§4), revisada en sesión.
5. **Sin hipomanía actual** ni bipolaridad sin control psiquiátrico.
6. **Psiquiatra o médico de cabecera informado** y **consentimiento informado** firmado (§7).
7. **Línea base fiable:** al menos 2 PHQ-9 previos en las últimas 3 semanas, además del de inicio del workflow.

## 4. Contraindicaciones y precauciones

| Hallazgo | Qué se hace |
| --- | --- |
| Epilepsia o convulsiones | No se empieza sin el visto bueno de neurología |
| Metal intracraneal, implante electrónico (marcapasos, coclear, neuroestimulador) | No se empieza sin el visto bueno de su médico |
| Lesiones, eccema o psoriasis en la frente | Se espera a que la piel esté sana |
| Embarazo o posible embarazo | Se consulta con su médico antes de empezar |
| Antecedentes de fases de euforia o energía alta | Psiquiatría antes de empezar |
| Traumatismo craneal grave, cirugía cerebral, ictus | Visto bueno médico |
| Ideación suicida activa o riesgo alto | Primero la puerta de seguridad del protocolo; el casco no es una intervención de crisis |

## 5. Seguimiento y regla de la semana 6

Se usa la convención local del protocolo 07: **cambio descriptivo de al menos 5 puntos** en el PHQ-9.

- **Línea base (B):** media de los PHQ-9 de las 3 semanas previas más el de inicio.
- **Semana 6 (S6):** media de los PHQ-9 de las semanas 5 y 6.
- **Mejora:** (B − S6) / B × 100.

| Resultado en la semana 6 | Decisión |
| --- | --- |
| Mejora ≥ 50 % (respuesta) | Seguir hasta la semana 10 |
| Mejora entre 25 % y 49 % | Seguir hasta la semana 10 y revisar de nuevo |
| Mejora < 25 % y cambio < 5 puntos | **Retirar** (activar M-RET) |
| Empeoramiento de 5 puntos o más | **Retirar** y revisar el plan con el médico |
| Herida o quemadura en la piel | Pausa; se retoma solo con la piel sana |
| Señales de aceleración varios días seguidos | **Retirar** y derivar a psiquiatría esta semana |
| El paciente quiere dejarlo | Retirar, sin más condiciones |

Se confirma con la HAM-D-17 de la semana 6: si la HAM-D y el PHQ-9 discrepan, manda la valoración clínica.

**Cierre en la semana 10.** Respuesta: mejora ≥ 50 %. Remisión: HAM-D-17 ≤ 7 o PHQ-9 < 5. Seguimiento con PHQ-9 al mes.

> Trazo todavía no tiene disparos por puntuación, así que esta regla la aplica el clínico. Queda pedido en `workflows/PENDIENTE-CLAUDE-CODE.md` que el Kit la calcule y la muestre como propuesta pendiente de aprobación clínica.

## 6. Depresión con trastorno de la personalidad (TLP y otros)

Lo que dice la evidencia (diciembre de 2026):

- **rTMS:** en depresión resistente, un ensayo pequeño con análisis post hoc (n = 41) encontró menos reducción de síntomas depresivos en pacientes con trastorno de la personalidad. Otro estudio con iTBS no encontró motivos para excluirlos. La comorbilidad modera la respuesta, pero no la anula.
- **tDCS en TLP:** un metaanálisis en red de 2025 reunió 5 estudios con 103 pacientes. La tDCS a 2 mA redujo la impulsividad frente al control. Un ensayo doble ciego (n = 50) encontró mejoría de la impulsividad y de los síntomas de ánimo. La evidencia es preliminar y los protocolos son heterogéneos.
- **El montaje importa.** Varios estudios en TLP ponen el ánodo en la DLPFC derecha (F4) para la impulsividad. El casco de Flow pone el ánodo en la izquierda (F3), que es el montaje de la depresión. Con Flow se trata el ánimo, no la impulsividad.

Ajustes cuando el paciente sigue el protocolo 04 (u otro de personalidad):

1. **El núcleo del protocolo 04 manda.** El casco no sustituye a DBT ni a las habilidades de regulación.
2. **Solo si hay un episodio depresivo mayor claro.** No se usa para el vacío crónico, la disforia reactiva a conflictos ni la inestabilidad afectiva. Se distingue en entrevista.
3. **Línea base más larga.** El PHQ-9 fluctúa con los acontecimientos interpersonales: al menos 3 PHQ-9 previos en 4 semanas y se apuntan los acontecimientos de la semana.
4. **La regla de la semana 6 se aplica sobre medias**, nunca sobre un único PHQ-9, para no retirar ni mantener por una semana atípica.
5. **Expectativas bajas de partida.** Respuesta probablemente menor que en la depresión sin comorbilidad; se explica en el consentimiento.
6. **Seguridad:** la autolesión y el ítem 9 siguen el circuito del protocolo 04. Se vigila que el casco no se use como conducta de regulación fuera de lo pautado (más sesiones en crisis).
7. **El workflow 35 no nombra ningún diagnóstico**, así que vale con pacientes que todavía no aceptan la etiqueta.

## 7. Consentimiento informado (puntos mínimos)

- Qué es la tDCS y que es un complemento de la terapia.
- Evidencia modesta e inconsistente; resultado no garantizado; menor probabilidad de respuesta si hay trastorno de la personalidad.
- Efectos adversos: hormigueo, picor, rojez, dolor de cabeza; raramente quemadura; riesgo de viraje a hipomanía.
- El aparato lo compra o alquila el paciente al fabricante; el clínico no cobra ni recibe nada.
- Regla de la semana 6 y derecho a dejarlo en cualquier momento sin perder la terapia.
- Coordinación con su médico o psiquiatra.
- El portal no es un canal de crisis (112 y 024).

## 8. Workflow del paciente

`workflows/35-complemento-tdcs.json`, un solo workflow «Protocolo · Complemento tDCS»:

- **Inicio:** documento informativo `D-NEU-01`, comprobación de seguridad `A-NEU-SEG` y PHQ-9 de línea base.
- **Fase 1:** normas de uso seguro `D-NEU-02`.
- **Fase 2:** revisión del paciente en la semana 6, `A-NEU-REV`.
- **Seguimiento:** balance al terminar `A-NEU-FIN`, PHQ-9 de cierre y PHQ-9 al mes.
- **En paralelo, 10 semanas:** `A-NEU-SEM` y el PHQ-9 semanal.
- **Módulo M-RET:** `D-NEU-03` «Dejar el casco», que se activa al retirar.

Se asigna el día que se decide añadir el casco. Mientras dure, no se asigna además «Común · PHQ-9 de la sesión».

## 9. Fuentes

- Woodham et al. (2025). Home-based tDCS for major depressive disorder: a fully remote phase 2 randomized sham-controlled trial. *Nature Medicine*, 31, 87-95.
- FDA, aprobación premarket del Flow FL-100 (8 de diciembre de 2025); editorial en *Brain Stimulation* 2026;19(1):103021.
- Mansour et al. (2025). Non-invasive brain stimulation for borderline personality disorder: a systematic review and network meta-analysis. *Annals of General Psychiatry*. doi:10.1186/s12991-025-00561-1.
- Ensayo doble ciego de tDCS prefrontal bipolar balanceada en TLP (n = 50), PubMed 41453664.
- Maciaszek et al. (2024). Ensayo de EMT en depresión resistente: análisis post hoc de los trastornos de la personalidad. *Frontiers in Psychiatry*, 15. doi:10.3389/fpsyt.2024.1363984.
- NICE HTG382: tDCS para la depresión (evidencia limitada).
