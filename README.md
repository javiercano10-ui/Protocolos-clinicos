# Protocolos clínicos por trastorno
> Chequeo agéntico del kit de sesión para cada trastorno.

Protocolos de tratamiento psicológico para adultos en consulta ambulatoria privada, uno por trastorno, de Javier Cano García (Psicólogo General Sanitario, Murcia).

La versión de trabajo de cada protocolo vive en Claude Docs. Este repositorio es una copia exportada para que un revisor externo (Manus) pueda auditarlos con issues y pull requests. Los cambios aceptados se trasladan al documento original.

## Estructura

| Ruta | Contenido |
| --- | --- |
| `protocolos/` | Un archivo por protocolo, exportado del documento original |
| `kit/` | Esquema JSON de cada protocolo para el Kit de Trazo (el mismo bloque que aparece al final de cada protocolo) |
| `workflows/` | Workflow del paciente de cada protocolo (tests, tareas y materiales), para cargar en la cuenta privada de Trazo; el Kit solo lee el progreso |
| `hoja-de-ruta.md` | Estado de los 32 protocolos previstos y tareas transversales |
| `formacion.md` | Hoja de ruta de formación: manual propio de cada protocolo, lecturas y formación acreditada |
| `manuales/` | Manual propio de cada protocolo (técnicas, de dónde vienen, cómo se hacen en sesión y qué pieza del workflow sale de ellas) |
| `catalogo-instrumentos.md` | Instrumentos de evaluación, licencias y política de distribución en Trazo |
| `REVISION.md` | Cómo revisar un protocolo |

## Estado

| Protocolo | Versión | Base |
| --- | --- | --- |
| Trastorno de pánico | v2 | Revisado tras una crítica externa; sin investigación de fondo |
| TOC | v4 | Revisado tras auditoría clínica documental |
| Distimia | v1 | Investigación previa |
| Trastorno límite de la personalidad | v3.1 | Investigación avanzada + auditoría de Manus (issue #1) |
| Trastorno narcisista de la personalidad | v1.1 | Investigación avanzada + auditoría de Manus (issue #7) |
| Anorexia nerviosa | v1 | Investigación avanzada; requiere médico responsable |
| Trastorno depresivo mayor | v1 | Investigación avanzada; pendiente de auditoría |
| Síndrome de burnout (QD85, factor) | v1 | Investigación avanzada; pendiente de auditoría |
| Trastorno de estrés postraumático | v1 | Investigación avanzada; EMDR como núcleo por defecto; pendiente de auditoría |
| Trastorno de ansiedad generalizada | v1 | Investigación avanzada; TCC (intolerancia a la incertidumbre) como núcleo, ACT alternativa; pendiente de auditoría |

## Principios comunes

1. El núcleo es el tratamiento de primera línea con mejor evidencia para cada trastorno. Lo demás son módulos con una indicación observable.
2. La caja de herramientas del clínico (TCC, IFS, EMDR, ACT, TFP, somático/polivagal, autocompasión, habilidades DBT) no entra entera en cada protocolo: la evidencia decide qué entra, en qué orden y con qué intensidad.
3. IFS es lenguaje de formulación y, si procede, un módulo. Ninguna parte tiene veto sobre el núcleo.
4. EMDR solo como módulo selectivo, salvo donde sea primera línea (TEPT).
5. Dosis y progresión por objetivos; las sesiones son estimaciones.
6. Progreso en cuatro dimensiones: aprendizaje, conducta, síntomas y funcionalidad.
7. Puerta de seguridad por delante de todo. El Kit propone y el clínico decide.
8. Cada componente declara su nivel de evidencia; lo no verificado se marca como pendiente.
9. La asignación a un protocolo la decide el clínico por encaje, no por número de síntomas: un paciente sigue el protocolo aunque no cumpla todos los criterios. El progreso se mide respecto a su propia línea base.

Estos documentos son diseños operativos, no manuales validados. No sustituyen el juicio clínico ni la supervisión.
