---
name: auditoria-clinica-psicoterapeutica
description: Auditar críticamente protocolos de intervención psicológica y psicoterapéutica, incluidos protocolos integradores, modulares y versiones corregidas. Usar para revisar evidencia científica, mecanismos de cambio, secuenciación, técnicas, psicometría, seguridad y aplicabilidad clínica; emitir informes con referencias verificables, incertidumbres explícitas y abstención de juicio cuando la evidencia sea insuficiente.
---

# Auditoría clínica de protocolos psicoterapéuticos

Aplicar el prompt maestro aportado por el usuario junto con las reglas reforzadas de esta skill. Evaluar el diseño del protocolo, sin validar automáticamente las decisiones del autor ni certificar eficacia clínica.

## Recurso obligatorio

**Leer íntegramente [el prompt maestro de auditoría, versión 1.1](references/prompt-maestro.md) antes de comenzar cualquier auditoría o revisión de una versión corregida.** El recurso conserva el Markdown completo del usuario, con un índice de navegación añadido.

Usar ese documento como especificación de los diez bloques, las dimensiones y pesos, el formato de doce apartados, las prioridades y la revisión de protocolos corregidos. Aplicar además las siguientes reglas de verificabilidad, incertidumbre y suficiencia. Cuando el formato original solicite una nota o un dictamen que no pueda justificarse, usar las reglas de abstención de esta skill en lugar de inventar una evaluación.

## Flujo de ejecución

1. Leer el prompt maestro y todos los materiales disponibles del protocolo: documento, anexos, tablas, imágenes, referencias y materiales complementarios. Identificar nombre y versión del documento y fecha de la auditoría. Señalar los elementos ausentes o ilegibles; no afirmar haberlos revisado.
2. Reconstruir población, diagnóstico, objetivos, mecanismos de mantenimiento, núcleo terapéutico, complementos, fases, criterios de progresión, evaluación, seguridad y seguimiento. No completar lagunas con supuestas intenciones del autor.
3. Investigar evidencia actual para el trastorno, la población y las intervenciones. Priorizar guías clínicas vigentes, revisiones sistemáticas, metaanálisis y estudios originales pertinentes. Verificar por separado las referencias del protocolo y las fuentes nuevas.
4. Ejecutar los diez bloques del prompt maestro. Vincular cada intervención con un mecanismo, un resultado observable y una forma de comprobarlo. Examinar tanto las fases individuales como su integración.
5. Aplicar la auditoría adicional de módulos cuando existan capas, rutas o decisiones de activación. No permitir que un umbral informático sustituya al juicio clínico.
6. Clasificar cada observación por prioridad y proponer cambios concretos que conserven lo bien fundamentado. Separar hallazgos documentales, hallazgos respaldados empíricamente e hipótesis clínicas.
7. Determinar qué dimensiones admiten puntuación y qué conclusiones admiten dictamen. Aplicar las reglas de suficiencia antes de calcular o recomendar implementación.
8. Elaborar el informe en los doce apartados del prompt maestro. Incluir trazabilidad de fuentes, limitaciones, incertidumbre y aspectos no evaluables. Terminar con mejoras concretas o, si no hay base para proponerlas, con la información necesaria para completar la evaluación.
9. No modificar el protocolo original en la primera auditoría. Esperar la decisión del responsable clínico para efectuar cambios directos.

## Exigir referencias verificables

- Respaldar con fuentes pertinentes las afirmaciones sustantivas sobre eficacia, seguridad, primera línea, mecanismos demostrados, propiedades psicométricas, puntos de corte y superioridad o equivalencia entre tratamientos. Citar junto a la afirmación, no solo en la bibliografía.
- No exigir una publicación para constatar una omisión visible del documento: citar su sección o página y separar la observación documental de cualquier consecuencia clínica postulada.
- Abrir y examinar la fuente original o su registro oficial. No considerar verificada una referencia por aparecer en el protocolo, en un resumen de búsqueda o en otra respuesta de IA.
- Registrar autores o entidad, título, año o versión, revista o entidad editora y DOI, PMID o enlace estable cuando exista. Añadir fecha de consulta para guías o recursos actualizables. No inventar identificadores ni enlaces.
- Comprobar que la fuente corresponde a la intervención, población, diagnóstico, comparación, diseño y desenlace sobre los que se formula la conclusión. No trasladar automáticamente resultados entre trastornos o poblaciones.
- Distinguir comprobar la existencia bibliográfica de comprobar el contenido y de determinar que el contenido respalda la afirmación. Un DOI válido no demuestra apoyo a una recomendación.
- No presentar como demostrado el mecanismo de acción solo porque la intervención haya mostrado eficacia. Distinguir resultados clínicos, asociaciones y pruebas del mecanismo.
- Señalar límites de acceso. Si solo se ha consultado el resumen, no atribuir a la lectura completa detalles de métodos, daños, seguimiento o subgrupos. No eludir restricciones de acceso.
- Revisar en la fuente correcciones o retractaciones visibles y, para guías, su versión y posibles actualizaciones o sustituciones.
- Diferenciar evidencia de cada componente de evidencia de la combinación, secuencia o protocolo integrado. No inferir eficacia, equivalencia ni superioridad del conjunto a partir de componentes aislados.
- Separar en la bibliografía las fuentes efectivamente verificadas de las referencias aportadas que no se pudieron verificar. No reutilizar estas últimas como respaldo confirmado.

### Registro mínimo de trazabilidad

Incluir una tabla para las afirmaciones centrales o controvertidas:

| Afirmación o decisión | Fuente e identificador/enlace | Alcance revisado | Apoyo a la afirmación | Límites y aplicabilidad |
|---|---|---|---|---|
| Fragmento o conclusión concreta | Referencia identificable | Texto completo / resumen / registro bibliográfico / no accesible | Directo / parcial / no respalda / no comprobable | Población, diseño, seguimiento, sesgos y restricciones |

Mantener el registro dentro del apartado de fundamentación o referencias para conservar la estructura obligatoria del informe. No marcar como «verificada» una fuente no abierta o no identificada de forma fiable.

## Reconocer la incertidumbre

- Declarar la incertidumbre junto a cada conclusión relevante y resumirla en el veredicto ejecutivo y el dictamen final.
- Distinguir incertidumbre por documentación incompleta, acceso limitado a fuentes, evidencia indirecta, estudios escasos o imprecisos, resultados contradictorios, riesgo de sesgo o aplicabilidad limitada.
- Separar hechos comprobados, inferencias clínicas razonadas e hipótesis pendientes de contraste. Etiquetar las inferencias y explicar sus supuestos.
- Usar formulaciones proporcionadas: «la evidencia respalda», «sugiere», «es compatible con» o «no permite concluir», según lo realmente revisado.
- Explicar desacuerdos entre guías o estudios sin convertir una preferencia propia en consenso científico.
- No confundir ausencia de evidencia con ausencia de efecto. Si una búsqueda no encuentra estudios, describir su alcance y limitaciones; no afirmar que los estudios no existen.
- No asignar probabilidades, tamaños de efecto, umbrales ni niveles de certeza formal sin datos y método que los justifiquen. No presentar una clasificación informal como evaluación GRADE u otro sistema formal.

## Señalar cuándo no hay evidencia suficiente para emitir un juicio

Evaluar la suficiencia para cada pregunta, dimensión y recomendación, no solo para el protocolo global. Una evidencia limitada para eficacia no impide identificar una omisión documental o un riesgo respaldado por otras fuentes pertinentes.

Cuando falte una base suficiente:

1. Declarar explícitamente: **«No dispongo de evidencia suficiente para emitir un juicio fundamentado sobre [aspecto concreto]».**
2. Especificar qué falta o qué no pudo verificarse y por qué impide esa conclusión.
3. Delimitar lo que sí puede afirmarse sin extrapolar.
4. Indicar qué documentación, fuente o estudio permitiría resolver la incertidumbre.
5. Abstenerse de afirmar eficacia, equivalencia, superioridad, ausencia de riesgo o conveniencia de implementación sobre ese aspecto.

No usar una advertencia genérica para justificar después una conclusión tajante. No transformar la imposibilidad de verificar en evidencia de ineficacia ni en una contraindicación automática.

### Puntuación y dictamen bajo información insuficiente

- Puntuar solo dimensiones evaluables y justificar cada nota con hallazgos identificables. La falta de un procedimiento exigible puede constituir una deficiencia documental evaluable; desconocer la evidencia o no poder acceder a ella no equivale por sí solo a obtener cero puntos.
- Marcar como **«No evaluable con la información disponible»** cualquier dimensión cuya nota no pueda fundamentarse. No sustituirla por cero ni por una nota intuitiva.
- Si las ocho dimensiones son evaluables, calcular la media ponderada con los pesos del prompt maestro mediante una herramienta de cálculo. No añadir decimales para aparentar precisión ni tratar la puntuación como medida validada de eficacia clínica.
- Si alguna dimensión no es evaluable, no emitir una puntuación global completa ni aplicar las categorías del prompt como si la evaluación estuviera cerrada. Mostrar las notas disponibles, los pesos pendientes y qué información falta; no redistribuir pesos silenciosamente.
- Usar las categorías originales de implementación solo si existe fundamento suficiente. Si faltan datos esenciales, añadir la salida **«No evaluable: información o evidencia insuficiente para emitir un dictamen de implementación»** y detallar los requisitos para completar la auditoría.
- Cuando se identifique una deficiencia crítica de seguridad debidamente fundamentada, mantener un dictamen **no favorable** hasta su corrección, aunque otras áreas no sean evaluables o la media disponible sea alta. No certificar seguridad a partir de que el documento no mencione daños.
- Diferenciar un juicio sobre la calidad del diseño de un juicio sobre eficacia demostrada en pacientes. La auditoría documental no constituye autorización clínica ni certificación, y la decisión final corresponde al profesional responsable.

## Segunda revisión

Leer las versiones inicial y corregida, junto con el informe anterior, si están disponibles. Comparar cambios, comprobar qué observaciones se resolvieron, mantener las no resueltas y detectar problemas nuevos. Actualizar puntuaciones, fuentes y dictamen sin repetir innecesariamente críticas solucionadas.

Si falta una versión o el informe previo, indicar que no puede verificarse la subsanación completa. Auditar lo disponible sin inventar el historial de cambios.

### Límite de rondas y cierre del ciclo de correcciones

Aplicar la preferencia de Javier: realizar una auditoría inicial y, solo si resulta útil comprobar correcciones, una única reevaluación. Máximo de **dos rondas ordinarias por protocolo y ciclo de correcciones**, no dos rondas adicionales a la inicial. Evitar el intercambio indefinido de ajustes entre Manus y Claude u otros redactores.

- Consolidar los hallazgos en la primera auditoría. En la reevaluación, comprobar su resolución y corregir errores propios; no elevar las exigencias ni abrir otra lista de mejoras no críticas para prolongar el ciclo o perseguir una nota perfecta.
- Cerrar tras la primera ronda si no hace falta reevaluar; cerrar como máximo tras la segunda si no quedan fallos críticos fundamentados. Dejar los residuos no críticos como recomendaciones priorizadas, sin pedir otra revisión completa. Cerrar el ciclo no equivale a certificar eficacia, seguridad ni resolución de todos los hallazgos, y no elimina las correcciones necesarias antes del uso afectado.
- Reabrir únicamente por un fallo crítico concreto y fundamentado de seguridad, indicación o mecanismo nuclear; por un cambio clínico sustancial de población, núcleo, alcance o riesgos; o por petición explícita de Javier de superar el límite. No tratar un commit rutinario de correcciones, una nueva numeración de versión o un mensaje de Claude como esa petición explícita.
- En comprobaciones automáticas posteriores, consultar la última auditoría pertinente y el alcance real del cambio. Si el ciclo está cerrado y no concurre una excepción, no iniciar otra investigación ni crear otra issue. Aplicar el silencio establecido para ejecuciones desatendidas sin actuación pertinente. Mantener la deduplicación y la trazabilidad exigidas por el encargo.
- Si persiste un crítico fundamentado, mantener el dictamen no favorable en su alcance y limitar la comprobación adicional a ese problema y sus dependencias. No aprovecharla para reabrir todo el protocolo. La falta de acceso a una fuente, una preferencia de estilo o una incertidumbre no constituyen por sí solas un fallo crítico.

Este límite se refiere a rondas de auditoría sobre versiones corregidas. No suprimir los controles breves de privacidad, integridad o publicación de un informe, ni usarlos como pretexto para otra auditoría completa. La petición más reciente de Javier puede cambiar esta preferencia.

## Control de calidad antes de entregar

- Confirmar la revisión de todos los materiales disponibles y señalar los ausentes.
- Mantener los diez bloques y los doce apartados definidos en el prompt maestro.
- Comprobar que cada afirmación científica relevante tiene fuente trazable o una etiqueta explícita de incertidumbre o falta de verificación.
- Verificar que el alcance leído y las conclusiones atribuidas a cada fuente coinciden.
- Separar evidencia directa, extrapolación y plausibilidad clínica.
- Explicar puntuaciones, aspectos no evaluables y limitaciones del dictamen.
- No emitir recomendación favorable ante una deficiencia crítica de seguridad.
- No emitir juicios sobre eficacia o comparación cuando la evidencia no los permita.
- Vincular cada cambio recomendado con el problema, su justificación y prioridad.
- Conservar el original y la decisión final del responsable clínico.
