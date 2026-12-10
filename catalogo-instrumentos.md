# Catálogo de instrumentos de evaluación por protocolo

2026-11-30 · @Javier

## Veredicto

Para tu consulta sí hay instrumentos suficientes: 16 de los 31 protocolos con ★ tienen un instrumento gratuito con la licencia comprobada, 7 tienen un candidato probable que falta verificar, y quedan 8 sin instrumento libre específico. Para meterlos en Trazo, que es un producto comercial, solo media docena están libres sin restricciones.

Hay tres niveles de «libre», y para los workflows importa la diferencia:

| Nivel | Qué permite | Ejemplos |
| --- | --- | --- |
| **Libre total** | Reproducir, traducir y distribuir sin permiso, también dentro de software comercial | PHQ-9, GAD-7, PHQ-15, PCL-5, DES-B (APA), ASRS v1.1 (6 preguntas: autorización gratuita condicionada a fidelidad, cita y copyright; no es dominio público ni permite traducir o modificar) |
| **Libre clínico** | Gratis para usarlo con tus pacientes, también en formato electrónico propio. Para incluirlo en una aplicación o historia clínica comercial hace falta permiso | Medidas de gravedad APA del DSM-5-TR, PDSS, DOCS, EDE-Q, DES-II, PG-13-R, DIVA-5 |
| **Con licencia** | Requiere licencia o pago para uso digital, aunque a veces el uso clínico individual sea gratis | Y-BOCS, ISI, Nightmare Disorder Index; LSAS (sin licencia clara para uso comercial) |

Qué implica para Trazo:

- **Para tus propios pacientes:** la APA permite expresamente que el clínico suba sus medidas a su propio sistema electrónico si es solo para uso con sus pacientes. Con ese criterio, los instrumentos de libre uso clínico se pueden enviar por workflow en tu consulta, siempre que las condiciones de su titular lo cubran: el permiso de la APA no se extiende a instrumentos de otros titulares. **Excepción expresa: EDE-Q y CIA.** Sus condiciones (CBT-E/CREDO) no cubren servicios o productos comerciales o de pago; que el test sea privado no lo autoriza. No se asignan hasta documentar que la licencia cubre el uso real en Trazo y hasta identificar el formulario español 6.0; el papel tampoco es una exención automática. Mientras tanto, hoja propia y entrevista.
- **Para Trazo como producto vendido a centros:** los de libre uso clínico requieren permiso de cada titular. Hay dos vías: pedir licencias (la APA tiene un formulario para EHR y aplicaciones comerciales) o que Trazo incluya solo la estructura y la puntuación, y que cada centro cargue el texto del instrumento que tenga licenciado. Así funciona, por ejemplo, CamCOPS.
- **Traducciones:** la traducción de las medidas APA también requiere permiso. Hay que comprobar los derechos de cada validación española, que no siempre coinciden con los del original.

No soy abogado: esto resume lo que dice cada titular. Antes de lanzar la función en Trazo conviene revisarlo con asesoría legal.

## Política de distribución en Trazo

Decidido: los instrumentos libres del todo van a la biblioteca común de Trazo; los de libre uso clínico, solo a tu cuenta y a tus pacientes.

| Ámbito | Instrumentos | Condición |
| --- | --- | --- |
| Biblioteca común (todos los clínicos) | PHQ-9, GAD-7, PHQ-15, PCL-5, DES-B, ASRS v1.1 (6 preguntas) | Texto sin modificar, con la autoría y el aviso de copyright que pide cada titular |
| Solo tu cuenta | Medidas APA (nivel 1; gravedad de pánico, agorafobia, ansiedad social, fobia específica y estrés agudo), PDSS, DOCS, DES-II, PG-13-R (tras solicitarlo). EDE-Q y CIA solo cuando su cobertura esté acreditada | Invisibles para otros clínicos y centros; sin modificar el texto |
| Pendientes de confirmar con el autor | ASI-3, AAQ-II, FSCRS, DERS-16, BSL-23, PNI, MGH-HPS, SPS-R, ADNM, Whiteley/SHAI, PGSI, AUDIT | No se cargan hasta tener respuesta; después, al ámbito que corresponda |
| Fuera de Trazo | Y-BOCS, ISI, Nightmare Disorder Index, LSAS | En papel con licencia, o se sustituyen por la alternativa libre |

Requisito técnico: cada instrumento necesita en Trazo un campo de ámbito (`global` o `privado`), para que los privados nunca aparezcan en la biblioteca de otro clínico ni se copien al duplicar un workflow.

## Instrumentos por protocolo

Cada protocolo tiene un instrumento principal para la línea base y el seguimiento. «Comprobado» indica que la licencia se ha leído en la fuente del titular o de un repositorio que la cita; «verificar», que es lo habitual en la literatura pero falta confirmarlo con el autor.

| Protocolo | Instrumento principal | Nivel | Licencia | Workflow en tu consulta | Workflow en Trazo (producto) |
| --- | --- | --- | --- | --- | --- |
| Depresivo mayor | PHQ-9 | Libre total | Comprobado | Sí | Sí |
| Distimia | PHQ-9 (seguimiento mensual) | Libre total | Comprobado | Sí | Sí |
| TAG | GAD-7 | Libre total | Comprobado | Sí | Sí |
| TEPT | PCL-5 | Libre total | Comprobado | Sí | Sí |
| Fobia específica | BAT idiográfico + medida APA (papel, solo con versión española autorizada identificada) | Propio / APA con permiso para Trazo | — | Papel y sesión | No |
| Agorafobia | Mobility Inventory (solo) | Libre para investigación; no para venta | Comprobado en la página de la autora | Papel | No (uso en software por confirmar) |
| Ansiedad social | SPIN o LSAS-SR | Con licencia (permiso del autor) | Comprobado el aviso de copyright | Papel, solo con permiso | No |
| Síntomas somáticos | Hoja semanal propia (A-SOM-SEM) y PHQ-15 descriptivo | PHQ-15: libre (PHQ Screeners); sin bloqueo identificado por el carácter comercial | Versión española estudiada en pacientes de psiquiatría con depresión o ansiedad, no en este trastorno | Sí | Sí |
| TDAH adulto | ASRS v1.1 (cribado de 6 preguntas) + DIVA-5 (entrevista) | Libre total / libre clínico | Comprobado | Sí (ASRS); DIVA-5 en sesión | ASRS sí; DIVA-5 no |
| Despersonalización / desrealización | Registro semanal propio + DES-B (medida APA de síntomas disociativos); CDS opcional solo con permiso de los autores. La DES-II no se usa | Propio; APA (reproducción con atribución); CDS sin licencia publicada | Protocolo 26: DES-B sin traducción española cotejada ni validación localizada; CDS española validada sin casos del trastorno primario | Sí | Hoja semanal (A-DPR-SEM) sí; DES-B solo con un formulario adecuado en castellano; CDS solo como test privado si hay permiso |
| Amnesia disociativa | Hoja semanal propia (A-AMN-SEM) y mapa de lagunas en las notas clínicas; PHQ-9 y GAD-7 de apoyo. La DES-B y la DES-II no se usan | Propios; PHQ libres | Protocolo 27: sin medida validada de cambio en este cuadro | Sí | Hoja semanal sí |
| Pánico | PDSS o medida APA de gravedad del pánico | Libre clínico | Comprobado | Sí | Con permiso |
| Agorafobia | Medida APA de gravedad de la agorafobia | Libre clínico | Comprobado | Sí | Con permiso de la APA |
| Ansiedad social | Medida APA de gravedad de la ansiedad social | Libre clínico | Comprobado | Sí | Con permiso de la APA |
| Fobia específica | Medida APA de gravedad de la fobia específica | Libre clínico | Comprobado | Sí | Con permiso de la APA |
| Estrés agudo | Medida APA de gravedad del estrés agudo | Libre clínico | Comprobado | Sí | Con permiso de la APA |
| TOC | DOCS (Y-BOCS solo con licencia) | Libre clínico | Comprobado | Sí | Licencia de pago (DOCS en producto de pago) |
| Duelo prolongado | Medidas propias (registro diario, evitaciones, objetivos); TGI-SR+ en español o PG-13-R solo en papel con condiciones de uso documentadas | TGI-SR+: descarga gratuita en OSF, licencia sin verificar. PG-13-R: gratis para uso clínico con permiso de Cornell; sin versión validada en español de España | Parcial | No, hasta documentar el permiso | Con permiso |
| Atracones | Registro propio (A-ATR-SEM y A-ATR-REG); EDE-Q 6.0 y CIA 3.0 | EDE-Q y CIA: uso no comercial permitido (CBT-E/CREDO); no cubre servicios o productos comerciales o de pago | Antecedentes españoles indirectos del EDE-Q, en estudiantes | Solo como asignación suelta y con la cobertura acreditada | Cobertura del uso concreto en Trazo pendiente de acreditar |
| TLP | BSL-23 (seguimiento) + lista propia de criterios (resultado); PID-5 como apoyo | BSL-23: solo uso no comercial; lista propia: libre | BSL-23 comprobado en el ZI de Mannheim: excluye uso comercial | Lista propia sí; BSL-23 tras permiso del ZI | Lista propia sí; BSL-23 no |
| Narcisista | PNI o PNI-B | Libre para investigación probable | Verificar con Pincus | Verificar | Verificar |
| Tricotilomanía | Registro propio (A-TRI-SEM y A-TRI-REG); MGH-HPS solo opcional | MGH-HPS: derechos de Karger (1995), otros usos requieren consultar a la editorial | Sin validación española localizada | No (MGH-HPS) | No |
| Excoriación | Registro propio (A-EXC-SEM y A-EXC-REG); SPS-R y SPIS solo opcionales | SPS-R: autorización de Keuthen solo para el estudio español; SPIS: artículo español CC BY 4.0; derechos de los originales por delimitar | Versiones en español validadas en Paraguay; sin muestra clínica española | No | No |
| Adaptativo | Medidas propias, PHQ-9 y GAD-7; ADNM-20 en español solo en papel con permiso de sus autores | ADNM-20: el documento original no indica licencia; formulario español en el material adicional de Quero 2024 | Parcial (muestra no clínica) | No, hasta tener permiso | Con permiso |
| Ansiedad por enfermedad | Índice de Whiteley o SHAI | Libre probable | Verificar | Verificar | Verificar |
| Juego | Registro semanal propio (días con juego, dinero apostado y pérdida neta, tiempo, ganas y ganas aguantadas, creencia en «esta vez sí», deudas nuevas, barreras, amenazas e ideas de hacerse daño) y objetivos con escala de logro; PHQ-9 y GAD-7 al inicio, sesión 5–6, final y recaída; AUDIT en papel (cortes 8/6, 20). G-SAS española cuando haya permiso de la original | Propia; PHQ libres | Protocolo 30 v1.1: PGSI validado en España (López-González 2018), licencia no comercial, fuera de Trazo; G-SAS española (Díaz-Sanahuja 2023), permiso de la original sin confirmar | Sí | Registro semanal sí |
| Insomnio | ISI (o diario de sueño propio) | © Charles M. Morin, distribuido por Mapi Research Trust; gratuidad, tarifa y versión española autorizada sin verificar; confirmar permiso para papel y para digital por separado | Comprobado | Tras pedir acceso a Mapi | Licencia de Mapi |
| Dismórfico corporal | Sin instrumento libre comprobado | Hueco | — | — | — |
| Conversión (trastorno neurológico funcional) | Diario de crisis y hoja semanal propios (A-TNF-CRI y A-TNF-SEM); PHQ-9 y GAD-7 de apoyo | Propios; PHQ libres | Sin medida específica validada (Pick 2020) | Sí | Sí |
| Pesadillas | Hoja semanal propia (noches con pesadilla, número, malestar, día siguiente, calidad del sueño, práctica); PHQ-9 y GAD-7 de apoyo. El Nightmare Disorder Index no se usa hasta verificar su licencia | Propia; PHQ libres | Protocolo 28 v1.1: versión en español del NDI validada en Perú, no en España; sin criterios consensuados de respuesta | Sí | Hoja semanal sí |
| Explosivo intermitente | Registro semanal propio de episodios (verbales, físicos sin daño, con destrozos, con lesión; impulsos contenidos); PHQ-9, GAD-7 y AUDIT de apoyo. STAXI-2 solo en papel, comprado, fuera de Trazo | Propia; PHQ libres | Protocolo 29: DAR-R validado en España con licencia sin verificar; OAS-M sin validación española localizada | Sí | Registro semanal sí |
| Evitativo | Registro semanal propio (afrontado y evitado, contactos iniciados, experimentos, vergüenza, autocrítica, pasos hacia objetivos de vida) y objetivos de vida acordados; PHQ-9, GAD-7 y PID-5-BF de apoyo. LPFS-BF 2.0 solo con permiso | Propia; PHQ libres; PID-5-BF de la APA | Protocolo 31: sin escala específica utilizable; SPIN y LSAS fuera de Trazo | Sí | Registro semanal sí |
| Dependiente | Registro semanal propio (decisiones sin consultar, ayuda necesaria frente a confirmación o delegación, desacuerdos o noes, ratos a solas, pasos previstos y hechos, nervios) y objetivos acordados con escala de logro; PHQ-9, GAD-7 y PID-5-BF de apoyo (bandas orientativas). LPFS-BF 2.0 prioritaria cuando haya permiso; AUDIT en papel | Propia; PHQ libres; PID-5-BF de la APA | Protocolo 32 v1.1: escalas de dependencia sin licencia verificada, fuera de Trazo | Sí | Registro semanal sí |
| Obsesivo-compulsivo de la personalidad | Registro semanal corto: 3 o 4 datos elegidos con el paciente (horas de trabajo, descanso, tareas «suficientemente bien», delegadas, tiempo repasando, roces, cambios de plan), malestar y pregunta de riesgo; objetivos con escala de logro; PHQ-9 y GAD-7 con bandas orientativas; AUDIT en papel; gravedad CIE-11 en entrevista. Sin PID-5-BF (no mide la anancastia). LPFS-BF 2.0 cuando haya permiso | Propia; PHQ libres | Protocolo 33 v1.1: POPS, CPQ, FMPS (validada solo en mujeres universitarias) y DUWAS, fuera de Trazo |

Cribado general previo al diagnóstico: la medida transversal de nivel 1 del DSM-5-TR (APA) es de libre uso clínico y ayuda a decidir qué protocolo abrir.

## Instrumentos de los módulos de capa 2

Los módulos comparten instrumentos entre todos los protocolos, así que estas licencias se resuelven una sola vez.

| Módulo | Instrumento | Nivel | Licencia | Alternativa libre |
| --- | --- | --- | --- | --- |
| M-VT Ventana de tolerancia / disociación | DES-II | Libre clínico | Comprobado | DES-B (APA, dominio público) |
| M-PR Preocupación / rumiación | GAD-7 | Libre total | Comprobado | — |
| M-SA Sensibilidad a la ansiedad | ASI-3 (validación española en *Psicothema*) | Sin licencia publicada; el repositorio remite al autor | Verificar con Taylor | — |
| M-EE Evitación experiencial | AAQ-II | Libre de uso habitual | Verificar para uso comercial | — |
| M-AC Autocrítica / vergüenza | FSCRS | Libre de uso habitual | Verificar | Escala de autocompasión de Neff (verificar) |
| M-DE Desregulación emocional | DERS-16 | Libre de uso habitual | Verificar | — |
| Sustancias | AUDIT (OMS) | Libre de uso habitual | Verificar | — |
| M-RA Rupturas de alianza | Sin cuestionario: registro clínico propio | Propio | — | — |

El protocolo de pánico depende de ASI-3 y AAQ-II para activar sus dos módulos principales. Son las dos licencias que conviene confirmar primero.

**Módulo nuevo desde el protocolo de TOC:** M-IU, intolerancia a la incertidumbre. Instrumento IUS-12, con licencia pendiente de verificar. Mientras tanto se activa por criterio clínico. También sirve para TAG, ansiedad por enfermedad y dismórfico corporal.

### Fichas de los módulos comunes de modelo: M-IFS, M-EMDR y M-IU

Estas fichas recogen lo que es común a todos los protocolos. La indicación concreta, la dosis y la evidencia en cada trastorno están en su protocolo, que manda si hay diferencia. Ninguno de los tres sustituye al núcleo.

**M-IFS · Protectores y conflicto interno**

- **Qué es:** trabajo breve con partes protectoras cuando un conflicto interno o una ambivalencia intensa bloquea la participación en el núcleo.
- **Dos usos distintos:** como *lenguaje de formulación* opcional (casi todos los protocolos) y como *módulo* por indicación (pánico, TOC y distimia). En depresión mayor, TLP, evitativo, dependiente y obsesivo-compulsivo de la personalidad es solo lenguaje. En amnesia disociativa, pesadillas, explosivo intermitente y juego no se usa.
- **Indicación como módulo:** conflicto interno o parte que se opone al tratamiento, con las explicaciones anteriores de la jerarquía de atasco descartadas (dosis, fidelidad, diagnóstico) y con consentimiento sobre su base de evidencia.
- **Qué no incluye:** mapa obligatorio, permiso interno para exponerse, búsqueda de recuerdos ocultos ni diálogo sobre si el contenido de un miedo u obsesión es verdad.
- **Dosis:** 15-20 minutos dentro de la sesión; de 1 a 4 sesiones. El núcleo continúa en paralelo.
- **Medida:** sin cuestionario. Se comprueba por la participación en el núcleo.
- **Salida:** el paciente participa en el núcleo. Si no hay cambio en el plazo marcado, se cierra y se revisa la formulación.
- **Evidencia:** sin ensayos en ninguno de los trastornos con protocolo; un piloto de 37 personas en depresión, sin diferencias. Se declara así al paciente.

**M-EMDR · Reprocesamiento de recuerdos concretos**

- **Qué es:** EMDR sobre un recuerdo o una imagen identificable que mantiene el problema y no cede con el núcleo bien hecho.
- **Regla común:** con TEPT diagnosticado no es un módulo, sino el protocolo de TEPT. El respaldo del EMDR en el TEPT no valida su uso para otro trastorno.
- **Indicación como módulo:** recuerdo concreto con intrusiones o carga emocional que bloquea el núcleo, tras revisar dosis y fidelidad, con estabilidad suficiente y con competencia del clínico. En fobia específica, estrés agudo y duelo prolongado admite además la elección informada del paciente.
- **Qué se hace:** protocolo estándar sobre esa diana (o el de eventos recientes, o el de fobias, según el protocolo). Después se vuelve al núcleo; en los trastornos de ansiedad, seguido de exposición.
- **Dosis:** sesiones propias; entre 1 y 8 según el protocolo.
- **Medida:** malestar de la diana (SUD) y, cuando el protocolo lo indica, intrusiones por semana. El PCL-5 solo orienta, con su licencia y su formulario pendientes.
- **Salida:** la diana deja de bloquear o el módulo no resulta útil en su revisión.
- **Evidencia:** de preliminar a ausente fuera del TEPT; cada protocolo da sus cifras. No se usa donde un ensayo no mostró beneficio sobre el síntoma principal (por ejemplo, síntomas alimentarios en anorexia).

**M-IU · Intolerancia a la incertidumbre**

- **Qué es:** experimentos para decidir y actuar sin comprobar ni buscar seguridad total.
- **Dónde se usa:** TOC (integrado en la exposición con prevención de respuesta), TAG, ansiedad por enfermedad y dismórfico corporal.
- **Indicación:** la duda («tengo que estar seguro») sostiene los rituales, la preocupación o las comprobaciones. Se activa por criterio clínico.
- **Técnicas:** decidir sin comprobar, dejar algo sin revisar, aplazar la búsqueda de información; defusión de «tengo que estar seguro» si al paciente le sirve.
- **Medida:** sin cuestionario en Trazo. La IUS-12 tiene la licencia sin verificar y no se usa hasta confirmarla.
- **Salida:** decide sin comprobar en las situaciones acordadas.
- **Evidencia:** componente de tratamientos con respaldo en TAG; en los demás trastornos es una extrapolación.

**Añadidos desde el protocolo de distimia**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| QIDS-SR16 | Medida principal de depresión | Uso clínico gratuito según su web; condiciones por verificar | Pendiente |
| BDI-II | Alternativa a la QIDS-SR16 | Con licencia (Pearson) | Fuera de Trazo |
| WSAS | Funcionalidad | Uso libre extendido; sin verificar formalmente | Pendiente |
| RRS | Rumiación (activa M-PR) | Por verificar | Pendiente |
| CTQ | Maltrato infantil, solo en la evaluación | Por verificar | Pendiente |
| M-SOC | Módulo nuevo de sobrecontrol, inspirado en RO DBT | — | — |

**Añadidos desde el protocolo de TLP**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Lista propia de criterios de TLP | Medida principal de resultado y seguimiento mensual (9 criterios, 0-4, última semana); no validada | Propia, con referencia al DSM-5-TR sin copiar su texto | Global |
| Tarjeta diaria propia | Registro semanal: autolesiones, ideación, impulsos, consumo, urgencias, habilidades | Propia | Global |
| BSL-23 | Seguimiento opcional (alfa española 0,936; el cambio solo como análisis exploratorio) | ZI de Mannheim: gratis solo para uso no comercial; excluye el comercial | Fuera del Kit y de Trazo; en consulta solo con permiso escrito del ZI |
| CGI-BPD (Pérez et al., 2007) | Alternativa validada en España a la lista propia | Por verificar | Pendiente |
| MSI-BPD | Cribado, corte 7 en la versión española | Por verificar | Pendiente |
| C-SSRS | Riesgo suicida en sesión | Gratis en atención clínica, también en la historia clínica electrónica del proveedor (Columbia); en un producto comercial como Trazo, pendiente de aclarar con Columbia y Clario | En papel o historia propia; fuera del Kit |
| M-TEPT | Módulo nuevo: TEPT comórbido con la ruta manualizada y la disposición que pida esa ruta | — | — |
| Ruta TFP | Ruta alternativa, no módulo; solo con formación acreditada y supervisión. IFS en TLP queda como lenguaje de formulación, sin módulo | — | — |

**Añadidos desde el protocolo de TNP**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Lista propia de TNP | Medida principal (11 dominios, 0-4, quincenal); no validada | Propia, con referencia al DSM-5-TR sin copiar su texto | Global |
| Conductas objetivo contadas | Conducta semanal personalizada (ira, conflictos, días perdidos) | Propia | Global |
| LPFS-BF 2.0 | Gravedad y funcionamiento de la personalidad, cada 12 sesiones | De Viersprong: papel gratis solo si no se cobra al paciente; electrónica con permiso | Fuera del Kit hasta permiso escrito |
| PID-5-BF | Rasgos, en la línea base y al cerrar fase | APA: libre para uso clínico con tus pacientes; apps con permiso | Papel o historia propia; Kit pendiente |
| B-PNI, HSNS, NARQ | Secundarios del narcisismo | No verificadas | Pendiente |
| M-REG | Módulo nuevo: ira, impulsividad o consumo, con habilidades DBT en formato individual | — | — |
| M-TCC | Módulo nuevo: depresión o perfeccionismo que paraliza | — | — |

**Añadidos desde el protocolo de anorexia nerviosa**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Peso e IMC con gráfico | Medida física principal, en cada sesión (pesaje colaborativo) | Propia | Global |
| Registro alimentario y de conductas | Comidas, restricción, atracones, purgas, ejercicio, chequeo corporal | Propio | Global |
| EDE-Q 6.0 | Psicopatología alimentaria cada 4 semanas; normas españolas en jóvenes | Libre para uso clínico no comercial (CBTe/CREDO); software, por confirmar | Papel o historia propia; Kit pendiente |
| CIA 3.0 | Deterioro cada 4 semanas | Igual que la EDE-Q | Papel o historia propia; Kit pendiente |
| Semáforo médico MEED | Criterios rojos y ámbar que interpreta el médico | Guía pública | Global (como referencia) |
| M-FLEX | Módulo nuevo: remediación cognitiva o RO-DBT ante rigidez | — | — |
| M-DBT | Módulo de habilidades DBT ante autolesión o purgas con desregulación | — | — |

**Añadidos desde el protocolo de depresión mayor**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| PHQ-9 | Medida principal en cada sesión; gravedad separada del diagnóstico; total solo con los 9 ítems | Libre total | Global |
| Objetivos funcionales propios | Funcionamiento dentro del Kit (1-3 objetivos con línea base) | Propia | Global |
| WSAS | Funcionamiento en C0, al final y en el seguimiento | Sin verificar; uso muy extendido en el NHS | Papel o historia propia; Kit pendiente |
| QIDS-SR16 | Alternativa de gravedad | Protegido; descarga gratuita para uso clínico propio; a usuarios comerciales se les pueden cobrar tasas | Papel o historia propia; fuera del Kit |
| SHAPS | Anhedonia (activa M-ANH) | Por verificar | Pendiente; mientras, registro propio |
| BADS-SF | Activación conductual | Por verificar | Pendiente; mientras, registro de actividad |
| MDQ | Cribado de hipomanía | Permisos y licencias por Jones & Bartlett; la copia académica prohíbe el uso comercial | Fuera del Kit; preguntas propias en entrevista |
| HCL-32 | Cribado de hipomanía | Por verificar | Pendiente |
| Registro de actividad y ánimo | Conducta semanal (placer, dominio, evitación) | Propio | Global |
| Diario de sueño, minutos de rumiación, intrusiones por semana | Medidas de M-INS, M-RUM y M-EMDR | Propios | Global |
| M-RUM | Módulo nuevo: rumiación con piezas de la RFCBT de Watkins (en distimia, la rumiación sigue en M-PR) | — | — |
| M-ANH | Módulo nuevo: anhedonia con piezas del tratamiento de afecto positivo de Craske | — | — |
| M-INS | Módulo nuevo: insomnio con TCC-I y diario de sueño (ISI fuera) | — | — |
| M-INT | Módulo nuevo: duelo, disputa, transición de rol o pareja, con técnicas de TIP, resolución de problemas o derivación | — | — |
| M-EJ | Módulo nuevo: ejercicio dentro de la AC; no cuenta en el máximo | — | — |

En este protocolo el ítem 9 del PHQ-9 pide una valoración en la misma sesión y no lanza una alerta inmediata: las alertas siguen desactivadas hasta las simulaciones, como en TLP v3.1. Esa regla prevalece sobre las reglas automáticas de este catálogo.

**Añadidos desde el protocolo de síndrome de burnout**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| BAT-12 (Burnout Assessment Tool, versión corta) | Gravedad principal, cada sesión; versión española en *Current Psychology* (2025) | Uso gratuito sin permiso, sin modificar y citando; uso en software comercial no mencionado | Privado; global si los autores lo confirman por escrito |
| KEDS (Karolinska) | Alternativa de gravedad; cambio fiable local ≥ 5 (cálculo propio) | Sin verificar | Pendiente |
| CBI (Copenhagen) | Línea base y cierre | Contradictoria (dominio público frente a uso no comercial) | Pendiente |
| ERI (Siegrist) | Contexto laboral | Registro con el autor; sin verificar | Pendiente; mientras, el mapa de exigencias propio |
| OLBI, SMBM, PSS-10 | Alternativas | Sin verificar | Pendiente |
| MBI, CESQT | — | De pago (Mind Garden, TEA) | Fuera |
| Registro de energía y trabajo; mapa de exigencias; registro de límites | Conducta, funcionalidad (situación laboral, horas, días de baja) y contexto | Propios | Global |
| M-PERF · Perfeccionismo y sobrecompromiso | Experimentos con reglas de rendimiento | — | Módulo |
| M-ASER · Límites y asertividad | Guion, ensayo y práctica graduada | — | Módulo |
| M-LAB · Trabajo | Fase de retorno del protocolo de burnout, como módulo en otros protocolos (ya en depresión mayor) | — | Módulo transversal |

El burnout (QD85) no es un trastorno mental: ninguna escala de burnout hace el diferencial con la depresión, que se valora en entrevista y con el PHQ-9.

**Añadidos desde el protocolo de TEPT**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| PCL-5 | Medida principal en cada sesión; corte 31-33; 10 puntos como cambio relevante (extrapolado del PCL) | Dominio público | Global |
| ITQ | TEPT complejo (CIE-11) en C0, fin del núcleo y alta | Libre sin modificar; uso en software por confirmar | Privado hasta confirmar |
| CAPS-5 | Entrevista diagnóstica e informes | Por solicitud al National Center for PTSD | Fuera de Trazo |
| EGS-R | Entrevista española de gravedad del TEPT | Sin verificar | Pendiente; en sesión |
| PTCI, TRGI | Cogniciones postraumáticas y culpa | Sin verificar | Pendiente |
| Registro de pesadillas; registro de exposición en vivo | Medidas de M-PES y de la fase 4 | Propios | Global |
| M-REG · Regulación breve | Solo con indicación observable; no es fase obligatoria | — | Módulo |
| M-PES · Pesadillas | Ensayo en imaginación (evidencia insuficiente) | — | Módulo |
| M-COPE · Consumo | Prevención de recaídas integrada | — | Módulo |

En TEPT, EMDR es núcleo (por defecto) y no módulo.

**Añadidos desde el protocolo de TAG**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| GAD-7 | Medida principal cada sesión; criterios de NHS Talking Therapies (mejoría fiable −4, recuperación < 8, empeoramiento +4) | Libre total | Global |
| PSWQ / PSWQ-11 español | Preocupación, C0 y mensual | Original de dominio público según su autor; traducción española sin verificar | Privado hasta confirmar |
| PSWQ-A | Preocupación en mayores | Sin verificar | Pendiente |
| IUS-12 | Proceso de intolerancia a la incertidumbre | Sin verificar; sin validación española revisada por pares localizada | Pendiente; papel |
| MCQ-30 | Proceso metacognitivo (solo si MCT) | Solo investigación y educación | Fuera |
| Registro de preocupaciones; exposición en imaginación; relajación; preocupación aplazada | Medidas propias | Propias | Global |
| M-RELAX · Relajación aplicada | Tensión muscular que impide el trabajo | — | Módulo |
| M-POS · Preocupación pospuesta | Incontrolabilidad | — | Módulo |

**Añadidos desde el protocolo de ansiedad social**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| SPIN | Principal en checkpoints; corte 19 y cambio 10 según NHS Talking Therapies (convención local) | Copyright de J. Davidson; requiere permiso | Fuera; papel con permiso |
| LSAS / LSAS-SR | Alternativa principal; validación española por entrevista (Bobes 1999) | Copyright de M. R. Liebowitz; requiere permiso | Fuera; papel con permiso |
| Mini-SPIN | Cribado | Probablemente igual que la SPIN | Fuera |
| WSAS | Funcionalidad | Permiso pendiente | Pendiente |
| SPWSS, SBQ, SCQ (Oxford) | Proceso y mecanismo | Condiciones pendientes | Pendiente; papel |
| Mi semana social; atención fuera; experimento social; plan | Medidas propias | Propias | Privado (Trazo) |
| M-HHSS · Habilidades sociales | Déficit observable en vídeo | — | Módulo |
| M-SUST · Sustancias como conducta de seguridad | Consumo antes o durante situaciones sociales | — | Módulo |

**Añadidos desde el protocolo de agorafobia**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Mobility Inventory (MI) | Principal (evitación, subescala solo) si hay permiso; caso ≥ 2,3 y cambio 0,73 según NHS Talking Therapies | Declaración pública solo para investigación | No se usa hasta permiso clínico del titular |
| Medida APA de gravedad de la agorafobia | Semanal | La APA permite uso clínico en papel o sistema propio; pide permiso para app comercial, traducción o modificación | Papel solo con formulario español autorizado identificado; fuera de Trazo hasta permiso de la APA |
| PDSS-SR | Solo si hay pánico; mejoría descriptiva, sin umbral de remisión propio | Permiso no acreditado | Papel solo con formulario y autorización aplicables documentados; si no, seguimiento clínico sin esa escala |
| ACQ y BSQ | Mecanismo, opcional | Libres para investigación; no para venta | Papel |
| PAS (Bandelow) | — | Comercial | Fuera |
| Semana de salidas; plan para seguir saliendo | Medidas propias | Propias | Privado (Trazo) |
| M-MED · Coordinación médica | Miedo a caer, vértigo, cardiopatía, colon irritable | — | Módulo |
| M-DOM · Inicio en casa o por vídeo | No llega a la consulta | — | Módulo |
| M-ACOMP · Acompañante | Acomodación observable | — | Módulo |

**Añadidos desde el protocolo de fobia específica**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| BAT idiográfico | Principal: paso más alto, miedo y expectativa | Propio | Sesión |
| Medida APA de gravedad de la fobia específica | C0, C1, alta y seguimientos | La APA permite ciertos usos clínicos en papel o sistema propio; pide permiso para app comercial, traducción o modificación. Estudio español solo de una versión modificada de 6 meses en universitarios (Vidal-Arenas 2021) | Papel solo con versión española autorizada identificada; fuera de Trazo; si no, BAT y objetivos |
| Cuestionarios por tipo (FSQ, SPQ, ansiedad dental, EmetQ-13, sangre-inyección) | Opcionales | Sin verificar | Papel con permiso |
| Mi semana con el miedo; tensión aplicada; plan | Medidas propias | Propias | Privado (Trazo) |
| M-TA · Tensión aplicada | Sangre-inyección-daño con desmayo | — | Módulo |

**Añadidos desde el protocolo de ansiedad por enfermedad**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| SHAI-18 (Salkovskis 2002; versión española de Arnáez, García-Soriano, López-Santiago y Belloch, 2019) | Principal: C0, C1, alta y refuerzos | El suplemento original permite usarlo sin modificaciones; no cubre por sí solo la traducción española ni el software: documentar cobertura y modalidad | Papel solo con permiso documentado; fuera de Trazo |
| Whiteley-7/8; CSS-12; SSD-12; SSS-8; HAPYS | Opcionales (cibercondría, carga somática, por poderes) | No verificadas; descarga libre no es permiso para software | Papel solo con permiso |
| PHQ-15 | Carga somática en C0 y alta | Libre total (Pfizer) | Global (ya en Trazo) |
| WSAS | Funcionalidad | Copyright de Isaac Marks | Papel solo con permiso |
| Lista propia de criterios de ansiedad por enfermedad | Diagnóstico | Texto propio con referencia al DSM-5-TR | Sesión (Kit) |
| Mi semana con la salud; mi círculo; plan de prevención | Medidas propias | Propias | Privado (Trazo) |
| M-AP · Coordinación con atención primaria | Consultas, pruebas o urgencias repetidas; síntomas somáticos | — | Módulo |
| M-FAM · Familia y reafirmación | Reafirmación diaria de convivientes | — | Módulo |
| M-INT · Exposición interoceptiva | Miedo a las sensaciones o pánico comórbido | — | Módulo (del protocolo de pánico) |

**Añadidos desde el protocolo de insomnio**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| ISI (Morin) | Principal: C0, C1, alta y refuerzos | © Charles M. Morin, distribuido por Mapi Research Trust. Gratuidad, tarifa y versión española autorizada sin verificar; confirmar el permiso para papel y para digital por separado. Sin ISI autorizado, entrevista y diario | Papel en sesión; fuera de Trazo hasta licencia |
| Diario de sueño propio (A-MOD-INS), ampliado con somnolencia, aviso de seguridad y fármacos | Conducta y síntomas noche a noche | Propio; no copia el Consensus Sleep Diary (uso comercial con permiso de Carney) | Privado (Trazo) |
| Epworth | Somnolencia durante la ventana | Mapi; siempre con licencia | Papel con licencia; mientras tanto, ítems del diario |
| AIS, PSQI, DBAS-16, PSAS, GSES, FIRST | Opcionales | PSQI con licencia comercial de Pittsburgh; resto sin titular verificado | Papel solo con permiso |
| STOP-Bang | Cribado de apnea | University Health Network; licencia para software | Preguntas propias en sesión |
| M-HIP · Retirada de hipnóticos | Uso habitual de hipnóticos | — | Módulo (coordinado con el médico) |
| M-CIRC · Ritmo circadiano; M-BIP · Insomnio en bipolar; M-REL · Relajación aplicada | Fase retrasada o turnos; bipolar; tensión física alta | — | Módulos |
| M-INS (actualizado) | Versión corta dentro de otros protocolos; mismas reglas de seguridad de la ventana; escalada al protocolo de insomnio con ISI ≥ 15 o si persiste 4 semanas | — | Módulo |

**Añadidos desde el protocolo de duelo prolongado**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Diario del duelo, acercamientos, objetivos y plan (A-DUE-*) | Medidas propias; principal | Propias | Privado (Trazo) |
| TGI-SR+ (versión española, Fernández-Alcántara 2025) | Síntomas en C0, cada 4 sesiones, alta y seguimientos; cortes no diagnósticos | Descarga gratuita en OSF; licencia y uso en software sin verificar | Papel tras comprobar condiciones; fuera de Trazo |
| PG-13-R | Alternativa de síntomas | Gratis para uso clínico con permiso de Cornell; formulario en español de España no identificado | Solo con permiso |
| ICG/IDC | — | Sin verificar | No se usa |
| M-ESC · Escucha de la grabación | Solo si se acuerda en sesión | — | Módulo |
| M-FAM · Para quien acompaña | El paciente quiere implicar a un allegado | — | Módulo |

**Añadidos desde el protocolo de trastorno adaptativo**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Mi semana (dos preguntas propias, rol y paso), lista de problemas y plan (A-ADA-*) | Medidas propias; principal | Propias | Privado (Trazo) |
| PHQ-9 y GAD-7 | Síntomas asociados, cada 2 sesiones | Libres | Global |
| ADNM-20 (versión española, Quero 2024) | Síntomas específicos en C0, revisión y alta; cortes no diagnósticos; ventana del formulario español por aclarar | Sin licencia explícita; artículo CC BY-NC-ND; permiso de los autores pendiente | Papel solo con permiso; fuera de Trazo |
| IADQ, PSS, WSAS, DASS-21 | — | Sin verificar o con advertencia de uso | No se usan |
| M-LAB · Trabajo y baja (D-ADA-LAB) | Baja, riesgo de baja o evitación del trabajo; no autoriza trabajar durante la baja | — | Módulo |

**Añadidos desde el protocolo de estrés agudo**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Mi semana tras el suceso (A-EST-SEM: intrusiones, evitación, sueño y una actividad) | Medida propia; principal | Propia | Privado (Trazo) |
| PCL-5 (último mes) | Al cumplirse el mes y en los seguimientos de 3 y 6 meses; corte y cambio de 10 puntos como dato, no como diagnóstico | Dominio público; traducción española no validada en investigación publicada | Global |
| PHQ-9 y GAD-7 | C0 y revisión del mes | Libres | Global |
| Medida de la APA de síntomas de estrés agudo, ASDS, TSQ, IES-R | — | Sin traducción autorizada, sin versión española o sin licencia verificada | No se usan |
| M-ANC · Anclaje | Desconexión que impide trabajar el relato | — | Módulo |
| M-PROB · Problemas prácticos | Gestiones que desbordan tras el suceso | — | Módulo |
| M-EMDR · EMDR de eventos recientes | Preferencia expresa, rechazo informado o falta de respuesta; varias sesiones, no sesión única | — | Módulo |

**Añadidos desde el protocolo de TDAH adulto**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Mi semana (A-TDA-SEM: tareas hechas, días con agenda, retrasos y tarea aplazada) | Medida propia; principal | Propia | Privado (Trazo) |
| ASRS v1.1 de 6 preguntas | Contexto en C0 y, si acaso, a los 6 meses; es un cribado con ventana larga, no mide el cambio a corto plazo | Autorización gratuita condicionada a fidelidad, cita y copyright; no es dominio público | Global |
| PHQ-9 y GAD-7 | C0, revisión y alta | Libres | Global |
| DIVA-5 | Entrevista diagnóstica con infancia y edad adulta | De pago (10 euros por clínico); no se incorpora a Trazo sin contrato con la fundación; el español figura en el selector, PDF no adquirido | Papel o PDF oficial |
| WFIRS-S | Funcionamiento por áreas, descriptivo; validación española específica no verificada y edición autorizada por identificar | Gratis para clínicos sin modificar; software comercial con permiso de la autora | Papel hasta tener permiso |
| WURS, CAARS, escalas de Barkley, Brown, BRIEF-A, ASRS de 18 ítems, ASRS-5 | — | De pago, sin baremo español o sin permiso | No se usan |
| M-ALL · Con quien convive | Sesiones conjuntas de psicoeducación y acuerdos | — | Módulo |
| M-REG · Regulación emocional | Explosiones, impulsividad o autolesión; apoyo | — | Módulo |
| M-MIND · Atención plena | Preferencia, o distracción y reactividad que siguen con el sistema en uso | — | Módulo |

**Añadidos desde el protocolo de trastorno dismórfico corporal**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Mi semana con la preocupación (A-TDC-SEM: horas al día, comprobaciones, camuflaje, reafirmación, evitación y convicción) | Medida propia; principal | Propia | Privado (Trazo) |
| PHQ-9 y GAD-7 | C0, revisión y alta | Libres | Global |
| BDD-YBOCS (entrevista del clínico, 12 ítems) | Gravedad, opcional; sin validación española localizada. Las definiciones de respuesta (reducción del 30 % o más) y de remisión (16 o menos) son de investigación, no criterio individual | Autorización previa del titular (OCD Scales) y del codesarrollador; software y traducción exigen licencia propia | Papel solo con permiso y versión autorizada |
| DCQ (7 ítems) | Cribado; estudio español con 920 universitarios y personas de población general, sin muestra clínica | Licencia sin verificar | No se carga hasta verificarla |
| AAI, COPS, BDDQ, BABS, BSQ y similares, MASS, MDDI | — | Sin versión española, sin licencia verificada o no miden TDC | No se usan |
| M-PROC · Procedimiento previsto | Informar, proponer aplazar y coordinar; no se prohíbe | — | Módulo |
| M-FAM · Familia o pareja | Reafirmación, ayuda en rituales o pago de procedimientos | — | Módulo |
| M-HAB · Rascado o arrancado | Inversión del hábito junto a la exposición | — | Módulo |
| M-MUSC · Dismorfia muscular | Ejercicio, dieta y sustancias; valoración médica | — | Módulo |
| M-IMG · Rescripción de imágenes | Imagen intrusa ligada a un recuerdo de burla | — | Módulo |

**Añadidos desde el protocolo de tricotilomanía**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Mi semana con el arrancado (A-TRI-SEM) y registro de episodios (A-TRI-REG) | Medidas propias; principales | Propias | Privado (Trazo) |
| PHQ-9 y GAD-7 | C0, revisión y alta | Libres | Global |
| MGH-HPS (7 ítems, semana previa) | Gravedad, opcional; sin validación española localizada ni corte oficial | Derechos de Karger Publishers (1995); otros usos requieren consultar al titular (el aviso consultado solo cede derechos para un estudio concreto); no consta si hay tarifa | No se carga; papel solo con permiso y versión española autorizada |
| MIST-A, NIMH-TSS, NIMH-TIS, PITS, TDI-R, AAQ-TTM, CGI | — | Sin versión española localizada o titularidad sin verificar | No se usan |

**Añadidos desde el protocolo de trastorno de excoriación**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Mi semana con el rascado (A-EXC-SEM) y registro de episodios (A-EXC-REG) | Medidas propias; principales | Propias | Privado (Trazo) |
| PHQ-9 y GAD-7 | C0, revisión y alta | Libres | Global |
| SPS-R (8 ítems, semana previa) | Gravedad, opcional; versión en español validada en Paraguay con muestra reclutada en línea (Barrios 2020: 637 encuestados, 499 con síntomas seleccionados), sin muestra clínica española | El artículo español documenta una autorización de Keuthen para ese estudio; no es una licencia general. Derechos del original y de la traducción por delimitar | No se carga por ahora; delimitar derechos antes de reproducirla (si una licencia aplicable cubre el uso, no hace falta un permiso específico) |
| SPIS (10 ítems) y forma breve | Impacto, opcional; versión en español validada en Paraguay (Barrios 2021, 281 personas, transversal; sin datos de sensibilidad al cambio) | Artículo español con licencia CC BY 4.0; no resuelve por sí solo los derechos del original | No se carga por ahora; delimitar derechos del original antes de reproducirla |
| MIDAS, NE-YBOCS, SP-SAS, Skin Picking Reward Scale, SPD-D, CGI | — | Sin versión española localizada o condiciones sin verificar | No se usan |
| Módulos M-DERM (A-EXC-DERM), M-OTRA (A-EXC-OTRA), M-NOCHE (A-EXC-NOCHE), M-REG (D-EXC-REG, A-EXC-EMO), M-COG (A-EXC-COG), M-FAM (D-EXC-FAM, A-EXC-FAM) | Piezas propias del workflow 22 | Propias | Privado (Trazo) |

**Añadidos desde el protocolo de trastorno por atracón**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Mi semana con la comida (A-ATR-SEM) y registro de comidas (A-ATR-REG) | Medidas propias; principales | Propias | Privado (Trazo) |
| EDE-Q 6.0 (28 ítems, 28 días) | C0, mitad, alta y seguimientos; uso descriptivo. Antecedentes españoles indirectos (versiones anteriores, en estudiantes) | CBT-E/CREDO: uso clínico o de investigación no comercial, también digital, con condiciones; no cubre servicios o productos comerciales o de pago | Test privado (`ede-q`), como asignación suelta; **cobertura del uso concreto en Trazo pendiente de acreditar** |
| CIA 3.0 (16 ítems, 28 días) | Deterioro: C0, alta y seguimientos, tras el EDE-Q; total solo con 12 de 16 respuestas; el 16 es referencia del original, no criterio de alta | Mismas condiciones que el EDE-Q | Test privado (`cia`), como asignación suelta; cobertura pendiente de acreditar |
| PHQ-9 y GAD-7 | C0, mitad y alta | Libres | Global |
| BES, BEDS-7, YFAS 2.0, LOCES, EDE-QS, EDE en entrevista | — | Copyright sin aclarar, de pago para uso comercial, sin validación española o medida de ensayos | No se usan |
| Módulos M-DX (D-ATR-DX), M-COMP (D-ATR-COMP), M-FARM (A-ATR-FARM), M-FAM (D-ATR-FAM, A-ATR-FAM), M-NUT (en sesión) | Piezas propias del workflow 23; el diagnóstico solo se nombra en M-DX | Propias | Privado (Trazo) |

**Añadidos desde el protocolo de trastorno de síntomas somáticos**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Hoja semanal de síntomas físicos (A-SOM-SEM) | Medida propia; principal. Intensidad e interferencia de 0 a 10, actividad, comprobaciones, consultas no programadas, objetivo, síntoma nuevo | Propia | Privado (Trazo) |
| PHQ-15 (15 ítems, 4 semanas) | Carga de síntomas en C0, mitad, alta y seguimientos; uso descriptivo, sin cortes para decidir: en este protocolo mandan sus checkpoints sobre las reglas generales de este catálogo (sin clasificación automática, cambio fiable, remisión ni propuesta de alta). 15 ítems, cuatro semanas, 0 a 2, suma de 0 a 30; lo ausente no se imputa. Versión española de Ros Montalbán 2010, en pacientes de psiquiatría con depresión o ansiedad | PHQ Screeners: sin permiso para reproducir, traducir, mostrar o distribuir; exceptuado de las restricciones generales de copyright de Pfizer | Global (ya en Trazo) |
| PHQ-9 y GAD-7 | C0, mitad y alta | Libres | Global |
| SSD-12, SSS-8, Whiteley, WSAS, WHODAS 2.0, PCS, SF-36, SF-12, EQ-5D | — | Sin validación española localizada, sin condiciones publicadas, con permiso pendiente o de pago para uso comercial | No se usan |
| Módulos M-DX (D-SOM-DX), M-MED (A-SOM-MED), M-ENERG (D-SOM-ENERG, A-SOM-ENERG), M-DOLOR (D-SOM-DOLOR), M-FAM (D-SOM-FAM, A-SOM-FAM), M-SALUD, M-ANALG | Piezas propias del workflow 24; el diagnóstico solo se nombra en M-DX; M-ENERG manda sobre las demás tareas | Propias | Privado (Trazo) |

**Añadidos desde el protocolo de trastorno neurológico funcional (conversión)**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Diario de crisis (A-TNF-CRI) y hoja semanal (A-TNF-SEM) | Medidas propias; principales. Un día sin apunte es «sin dato»; se comparan ventanas equivalentes con la cobertura a la vista. En este protocolo mandan sus checkpoints sobre las reglas generales de este catálogo: sin clasificación automática, cambio fiable, remisión ni propuesta de alta | Propias | Privado (Trazo) |
| PHQ-9 y GAD-7 | C0, mitad y alta; no determinan la evolución del cuadro | Libres | Global |
| DES-B y PCL-5 | Solo con los módulos M-DISOC y M-EMDR. DES-B: 8 ítems, siete días, 0 a 4; no se calcula con tres o más omitidos; sin adaptación española validada acreditada. PCL-5: la traducción española que ofrece el VA no tiene validación publicada, y el formulario exacto está pendiente de acreditar; anotar archivo, idioma y periodo | APA (reproducción con atribución); dominio público (VA) | Global |
| WSAS, CORE-10, EQ-5D, SF-36, DES-II, SDQ-20, B-IPQ, CGI-I, S-FMDRS, QOLIE-31 | — | Permiso sin acreditar, licencia no comercial (CORE-10: CC BY-NC-ND), de pago o condiciones no publicadas | No se usan |
| Módulos M-DX (D-TNF-DX), M-CRISIS (D-TNF-SEG, A-TNF-CRI, D-TNF-PRES), M-NEURO (A-TNF-NEURO), M-REHAB (D-TNF-REHAB, A-TNF-OBJ), M-FAM (D-TNF-FAM), M-DISOC, M-MOTIV, M-PANICO | Piezas propias del workflow 25; el diagnóstico solo se nombra en M-DX; M-CRISIS es la ruta de crisis del núcleo | Propias | Privado (Trazo) |

**Añadidos desde el protocolo de despersonalización / desrealización**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Hoja semanal (A-DPR-SEM) | Medida principal. Últimos siete días con fecha: intensidad media e interferencia (0–10), minutos al día de comprobación y de búsqueda, evitado y recuperado. Una semana sin apunte es «sin dato»; se comparan ventanas equivalentes con la cobertura a la vista. En este protocolo mandan sus checkpoints sobre las reglas generales de este catálogo: sin clasificación automática, cambio fiable, remisión ni escalada por puntuación | Propia | Privado (Trazo) |
| DES-B (DES-B—Modified, APA) | Complemento descriptivo, solo con un formulario identificado y adecuado en castellano; si no, entrevista y hoja semanal. 8 ítems, siete días, 0 a 4; total 0 a 32 y media; se pide completar los ocho; con uno o dos en blanco, prorrateo del formulario oficial; con tres o más no se calcula. Sin corte, traducción española cotejada ni validación localizadas. Anotar archivo, idioma y atribución | Dominio público con atribución (formulario de la APA) | Global |
| PHQ-9 y GAD-7 | Inicio, cada cuatro sesiones y alta; no determinan la evolución del cuadro | Libres | Global |
| CDS (Cambridge) | Opcional, solo con permiso. 29 ítems, seis meses (ventana que se solapa entre inicio y alta). Versión española (Molina Castillo 2006): 130 pacientes sin casos del trastorno primario; kappa ponderada de 0,39 para la clasificación con el corte de 71. No se usa como diagnóstico ni como criterio de alta | No publicada; versión española «previa solicitud a los autores» | Pendiente; privado si se obtiene |
| WSAS, CDS-2, DES-II | — | Permiso sin acreditar, sin validación española o licencia no verificada | No se usan |
| Módulos M-DX (D-DPR-DX), M-MED (A-SOM-MED), M-CONS (D-DPR-CONS, A-DPR-CONS), M-FAM (D-DPR-FAM, A-SOM-FAM), M-DEP, M-RUM, M-SUE, M-EMO, M-EMDR, M-PAN | Piezas propias y compartidas del workflow 26; el diagnóstico solo se nombra en M-DX; M-PAN en sesión, sin pieza | Propias | Privado (Trazo) |

**Añadidos desde el protocolo de amnesia disociativa**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Hoja semanal (A-AMN-SEM) | Últimos siete días con fecha: interferencia media de la memoria y malestar medio (0–10), objetivo de vida. El número de ratos perdidos solo si la presentación los incluye y se ha acordado. No pregunta por recuerdos nuevos. Una semana sin apunte es «sin dato». En este protocolo mandan sus revisiones sobre las reglas generales de este catálogo: sin clasificación automática, cambio fiable, remisión ni escalada por puntuación | Propia | Privado (Trazo) |
| Registro inicial de lo que recuerda y mapa de lagunas | Los lleva el terapeuta en las notas clínicas: literal, fechado, y para cada fragmento cómo volvió (sin clave, tras clave, tras información) y su fuente. Descriptivo; no se puntúa ni se guarda en la aplicación | Propio | Notas clínicas |
| Registro de claves (A-AMN-CLAVE) | Fase 3, voluntario: qué clave, quién la eligió, con quién, qué pasó y la fuente. No recoge el contenido de lo recordado | Propio | Privado (Trazo) |
| PHQ-9 y GAD-7 | Inicio, cada cuatro sesiones y alta; no determinan la evolución del cuadro | Libres | Global |
| PCL-5 | Solo con M-TRAUMA, según el protocolo de TEPT | Dominio público (VA) | Global |
| DES-B, DES-II, SDQ-20, MID, DIS-Q, MDI, SCID-D, DDIS, WSAS | — | Sin función en este protocolo, licencia o uso en software sin verificar, comerciales, sin validación española independiente o permiso sin acreditar | No se usan |
| Módulos M-MED (A-SOM-MED), M-LEGAL (D-AMN-LEGAL), M-TRAUMA, M-REAP (D-AMN-REAP, A-AMN-BIO), M-DEP, M-SUE, M-CONS (D-AMN-CONSU), M-FAM (D-AMN-FAM, A-SOM-FAM) y piezas opcionales M-EXP (D-AMN-DX) y M-VUELTA (A-AMN-VUELTA) | Piezas propias y compartidas del workflow 27; el diagnóstico solo se nombra en D-AMN-DX; el consentimiento específico es D-AMN-CONS | Propias | Privado (Trazo) |

**Añadidos desde el protocolo de pesadillas**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Hoja semanal propia | Medida principal. Últimos siete días con fecha: noches con pesadilla (0–7), número de pesadillas, malestar medio y afectación del día siguiente (0–10), calidad del sueño (0–10), días de práctica. Línea base: la semana anterior de memoria y una semana registrada. Una semana sin apunte es «sin dato». En este protocolo mandan sus revisiones sobre las reglas generales de este catálogo: sin clasificación automática, cambio fiable, remisión ni escalada por puntuación | Propia | Privado (Trazo) |
| PHQ-9 y GAD-7 | Inicio y final; no determinan la evolución del cuadro | Libres | Global |
| PCL-5 | Solo con sospecha de TEPT o con M-TEPT, según el protocolo de TEPT | Dominio público (VA) | Global |
| Nightmare Disorder Index | 5 ítems, último mes. Versión en español validada en Perú (2025), no en España | Sin verificar | Pendiente; no se usa |
| NDQ, NFQ, DDNSI, NSI, TRNS, PSQI-A, ISI, WSAS | — | Sin validación española peninsular localizada, licencia no verificada o permiso digital sin acreditar | No se usan |

**Añadidos desde el protocolo de trastorno explosivo intermitente**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Registro semanal propio | Medida principal. Últimos siete días con fecha: arrebatos solo verbales, con agresión física sin daño, con destrozos y con lesión; intensidad máxima (0–10); impulsos contenidos; consumo en las horas previas; estrategia usada. Línea base: dos semanas anteriores de memoria y una registrada. En este protocolo mandan sus revisiones sobre las reglas generales de este catálogo: sin clasificación automática, cambio fiable, remisión ni escalada por puntuación | Propia | Privado (Trazo) |
| PHQ-9 y GAD-7 | Inicio, revisión de la sesión 6 y final, en sesión; el PHQ-9 en cada revisión con M-DEP (versión 1.1) | Libres | Global |
| AUDIT | Inicio y revisión de M-OH, en papel; cortes orientativos 8 en varones y 6 en mujeres | Libre para uso no comercial según la OMS; pendiente de confirmar para Trazo | Pendiente |
| Objetivos acordados con escala de logro 0–10 | Funcionamiento (versión 1.1) | Propia | — |
| Indicadores de control en la pareja | Preguntas propias a solas; no es un test ni puntúa (versión 1.1) | Propia | En sesión |
| STAXI-2 | Opcional, en papel y comprado | Comercial (Hogrefe TEA); el editor prohíbe integrarlo sin permiso | Fuera de Trazo |
| DAR-R | Validado en España (Kannis-Dymand 2019) | Sin verificar | Pendiente; no se usa |
| OAS-M, Buss-Perry, NAS-PI, BIS-11, UPPS-P | — | Sin verificar o sin validación española localizada | No se usan |
| HCR-20 V3 y SARA-v3 | Guía para ordenar la entrevista de riesgo, solo con formación; no dan una probabilidad individual | Comerciales (Edicions UB) | Fuera de Trazo |

**Añadidos desde el protocolo de trastorno de juego**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Registro semanal propio | Medida principal. Últimos siete días con fecha: días con juego, tipo y canal, dinero apostado y pérdida neta, tiempo, ganas más fuertes (0–10), veces que las aguantó, dinero pedido o deudas nuevas, ocultación, barreras puestas, consumo al jugar. Línea base: el último mes de memoria y una semana registrada. En este protocolo mandan sus revisiones sobre las reglas generales de este catálogo: sin clasificación automática, cambio fiable, remisión ni escalada por puntuación | Propia | Privado (Trazo) |
| PHQ-9 y GAD-7 | Inicio y final, en sesión | Libres | Global |
| AUDIT | Inicio | Libre según la OMS; pendiente de confirmar para Trazo | Pendiente |
| PGSI | 9 ítems, últimos doce meses; validado en España en apostadores deportivos (López-González 2018); no mide el cambio semanal | Licencia no comercial (según la auditoría) | No se usa en Trazo |
| G-SAS (adaptación española, Díaz-Sanahuja 2023) | Síntomas y ganas de jugar en los últimos 7 días; sin cortes diagnósticos | Artículo publicado; permiso de la escala original (Kim 2009) sin confirmar | Pendiente de permiso |
| SOGS, NODS, PG-YBOCS, GRCS | — | Licencia o validación española sin verificar | No se usan |

**Añadidos desde el protocolo de bulimia nerviosa** (versión 1.1)

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Mi semana con la comida (A-ALI-SEM) | Medida principal: atracones grandes y pequeños, vómitos, laxantes (días y número), diuréticos, ayuno, ejercicio para compensar, insulina, comida regular, registro, señales físicas y pensamientos de hacerse daño. Ventana de siete días; sin dato no es cero | Propia, sin validar | Privado (Trazo) |
| EDE-QS | Evaluación, Etapa 2, alta y seguimientos. 15 o más, probable trastorno alimentario (Prnjak 2020); no es corte de remisión | Artículo CC BY; derivado de la EDE-Q © Fairburn y Beglin; traducción propia no validada | Privado (cargado) |
| CIA 3.0 | Evaluación, alta y seguimientos; solo la puntuación global | CREDO, uso no comercial; traducción propia no validada | Privado (cargado) |
| EDE-Q 6.0 completa | Solo en papel, si se quiere comparar con los ensayos. Normas españolas de 12 a 21 años: no para adultos | CREDO: un portal de pago necesita autorización escrita | Papel |
| C-SSRS | Guía de entrevista del riesgo suicida; no estratifica | Clínica gratis; producto comercial por aclarar | Papel |
| ASRS-6 y PCL-5 | Cribados de TDAH y TEPT si hay indicios | Ver sus filas | Privado (cargados) |
| DERS-16 y BSL-23 | Regulación emocional y rasgos límite | Licencia sin verificar o no comercial | No se usan |

**Añadidos desde el protocolo de trastorno de la personalidad evitativo** (versión 1.1)

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Registro semanal corto | Medida principal de conducta. Últimos siete días con fecha: situaciones afrontadas (con los contactos que inició), situaciones evitadas, vergüenza más alta (0–10), paso hacia un objetivo, consumo para afrontar; espacio opcional para lo que no dijo en sesión y pregunta de riesgo. Línea base: el último mes de memoria y dos semanas registradas. En este protocolo mandan sus revisiones sobre las reglas generales de este catálogo | Propia, sin validar | Privado (Trazo) |
| Objetivos de vida como conductas comprobables | Medida principal de funcionamiento, con logro 0–10 en cada revisión | — | Privado (Trazo) |
| Pregunta sobre la relación | Al final de cada sesión, para detectar roces | Propia, sin validar | En sesión |
| PHQ-9 y GAD-7 | Inicio, sesión 10, sesión 20 y final. Bandas orientativas: PHQ-9 de 10 a 19 orienta a M-DEP; 20 o más, depresión primero | Libres | Global |
| PID-5-BF | Inicio y final, solo descripción de rasgos | APA: libre para uso clínico con los propios pacientes | Privado |
| AUDIT | Inicio y al activar M-OH. 8 o más en varones y 6 o más en mujeres, consumo de riesgo; 20 o más, probable dependencia | Libre según la OMS; pendiente de confirmar para Trazo | En papel |
| SCID-5-PD (sección de este trastorno) | Diagnóstico y diferencial en la fase 0, si se dispone | Con licencia de editorial | En papel |
| LPFS-BF 2.0 | Funcionamiento de la personalidad; la medida de gravedad que falta | De Viersprong: electrónica con permiso | Pendiente; no se usa |
| SPIN, LSAS, YSQ, SMI, IIP, escalas de vergüenza | — | Derechos de autor o licencia sin verificar | No se usan |

**Añadidos desde el protocolo de trastorno de la personalidad dependiente**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Registro semanal propio | Medida principal. Últimos siete días con fecha: decisiones tomadas sin consultar, peticiones de tranquilización, desacuerdos o noes expresados, ratos a solas, pasos de autonomía y nervios (0–10). Línea base: el último mes de memoria y dos semanas registradas | Propia | Privado |
| PHQ-9, GAD-7, PID-5-BF y AUDIT | Apoyo, como en el protocolo de evitativo | Las ya anotadas | — |
| Escalas de dependencia (RPT, IDI, CDE, IRIDS-100, ASA-27, Rathus) | No se usan | Sin verificar | Fuera de Trazo |

**Añadidos desde el protocolo de trastorno obsesivo-compulsivo de la personalidad**

| Instrumento o módulo | Uso | Licencia | Ámbito |
| --- | --- | --- | --- |
| Registro semanal propio, corto | Medida principal. Últimos siete días con fecha, no más de dos minutos y con cifras aproximadas: horas de trabajo y de descanso, tareas delegadas, tareas dejadas «suficientemente bien», tiempo repasando, roces por querer controlar, ocio sin objetivo, cambios de plan aceptados y malestar (0–10) | Propia | Privado |
| PHQ-9, GAD-7, PID-5-BF y AUDIT | Apoyo | Las ya anotadas | — |
| POPS, CPQ | No se usan: sin versión española validada | Sin verificar | Fuera de Trazo |
| FMPS, DUWAS | Con validación española; no se usan hasta confirmar la licencia | Sin verificar | Pendiente |

## Huecos y cómo cubrirlos

Ocho protocolos no tienen un instrumento libre específico. En todos se puede trabajar con una combinación de medida general libre y registro propio. Un registro propio no tiene problema de licencia y sirve también como documento de trabajo.

| Protocolo | Solución propuesta |
| --- | --- |
| Dismórfico corporal | Entrevista clínica + registro propio de comprobaciones (espejo, comparación) y tiempo dedicado al día |
| Conversión (trastorno neurológico funcional) | Diario de crisis y hoja semanal propios; mandan los checkpoints de su protocolo (25) |
| Pesadillas | Hoja semanal propia del protocolo 28 (noches con pesadilla, número, malestar, día siguiente, calidad del sueño, práctica); mandan sus revisiones |
| Insomnio | Diario de sueño propio (latencia, despertares, eficiencia). ISI solo si se pide acceso a Mapi |
| Explosivo intermitente | Registro propio de episodios (disparador, intensidad, conducta, consecuencia) |
| Evitativo, dependiente y obsesivo-compulsivo de la personalidad | PID-5 para rasgos + entrevista; seguimiento con objetivos individuales medibles |

En personalidad, la falta de autoinformes libres específicos no es grave: la evaluación estructural (TFP, entrevista) es la que manda, y el seguimiento puede hacerse con objetivos individuales.

## Síntomas sin escala: lista de criterios propia

Donde no hay escala se usan los criterios del DSM-5-TR, pero con una lista redactada con tus palabras, no con el texto del manual. La APA exige permiso escrito para cualquier uso de su contenido, comercial o no.

Cómo se construye cada lista:

1. Un ítem por síntoma, redactado con palabras propias y en lenguaje del paciente, con la referencia al criterio (por ejemplo, «criterio A, síntoma 3») sin copiar su texto.
2. Cada ítem se puntúa como presente o ausente, intensidad de 0 a 10 y frecuencia en la última semana.
3. La parte de presencia y diagnóstico la rellena el clínico en sesión. La intensidad y la frecuencia pueden ir por workflow.
4. Medida de cambio: número de criterios cumplidos e intensidad media.

Se aplica a dismórfico corporal, explosivo intermitente y los tres trastornos de personalidad sin escala libre. En insomnio se combina con el diario de sueño.

La CIE-11 tiene licencia CC BY-ND 3.0 IGO: permite usarla pero no hacer adaptaciones. Aun así, la lista con palabras propias es la opción más limpia para la biblioteca común.

Criterio de mejora para estas listas (convención propia, sin validar): deja de cumplirse el criterio diagnóstico (solo si se cumplía al empezar: un paciente puede seguir un protocolo sin cumplirlo si es donde mejor encaja), o la intensidad media baja un 30 % o más respecto a la línea base. En pesadillas no se aplica este criterio: mandan las revisiones del protocolo 28, sin porcentajes.

## Workflows al paciente

La regla general: todo lo que el paciente puede rellenar solo sale por workflow antes de la sesión, y la sesión se dedica a revisarlo y a trabajar. Los cuestionarios heteroaplicados (PDSS en su versión de entrevista, DIVA-5, Y-BOCS) se quedan en consulta.

**Plantilla común para cualquier protocolo**

| Momento | Qué se envía | Tipo |
| --- | --- | --- |
| Antes de S1 | Consentimiento, historia breve, PHQ-9, GAD-7 y medida transversal de nivel 1 | Cribado general |
| Tras S1 | Batería de síntomas probables de la ficha del trastorno | Cribado de módulos |
| Semanal | Registro propio del síntoma (ataques, sueño, episodios, comprobaciones) | Documento de trabajo propio |
| Cada 4 sesiones | Instrumento principal del protocolo | Seguimiento |
| Al abrir cada fase | Material de la fase y tarea entre sesiones | Documento de trabajo propio |
| Al cerrar un módulo | Instrumento del módulo (comprueba el criterio de salida) | Seguimiento |
| Alta, +1 mes, +3 meses | Instrumento principal + plan de recaídas | Seguimiento |

**Ejemplo: pánico**

| Momento | Qué se envía |
| --- | --- |
| Antes de S1 | Cribado general + medida APA de gravedad del pánico (autoaplicada) |
| Tras S1 | ASI-3, AAQ-II, DES-II, GAD-7, PCL-5 |
| Desde S1, semanal | Registro de ataques: fecha, disparador, pico 0-10, interpretación, conducta |
| Antes de S3 | Ficha del círculo del pánico para rellenar con su último ataque |
| Fase 3, diario | Hoja de exposición: ejercicio, predicción 0-100, resultado, aprendizaje |
| Fase 4 | Práctica entre sesiones con el vigilante, con trabajo de permiso de la parte |
| Fase 5 | Registro de cambios entre sesiones de EMDR y recursos de estabilización |
| Fase 6 | Hoja de valores y acción comprometida; plan de recaídas |
| Cada 4 sesiones y seguimiento | Medida APA de gravedad del pánico (la PDSS de entrevista se pasa en sesión) |

Todos los documentos de trabajo son tuyos, así que no tienen problema de licencia y pueden ir en Trazo sin restricciones. Son la parte del workflow que más tiempo de consulta ahorra.

## Checkpoints de retest

Cada protocolo mide en puntos fijos y el Kit clasifica el cambio de forma automática. El paciente ve su gráfico después de revisarlo contigo en sesión.

**Calendario**

| Checkpoint | Cuándo | Qué se mide |
| --- | --- | --- |
| C0 · Línea base | S1 | Instrumento principal + cribado de módulos |
| C1, C2… | Cada 4 sesiones y en cada cambio de fase | Instrumento principal |
| Módulo | Al activarlo y al cerrarlo | Instrumento del módulo |
| Semanal | Todas las semanas | Registro propio del síntoma (frecuencia e intensidad) |
| Alta, +1 mes, +3 meses | Cierre y seguimiento | Instrumento principal + objetivos acordados |

**Criterios de cambio**

| Instrumento | Mejora fiable | Remisión o rango normal |
| --- | --- | --- |
| PHQ-9 | Baja 5 puntos o más | < 5 remisión; < 10 recuperación |
| GAD-7 | Baja 4 puntos o más | < 5 remisión; < 10 recuperación |
| PCL-5 | Baja 10 puntos o más | Por debajo de 31-33 |
| PDSS | Baja un 40 % o más | 5 o menos |
| Resto de escalas | Índice de cambio fiable (Jacobson y Truax), con la DE y la fiabilidad de cada instrumento | Punto de corte del instrumento |
| Listas propias | Deja de cumplir el criterio o la intensidad media baja un 30 % | Sin criterio cumplido |

El Kit calcula el cambio mínimo fiable de cada escala con esta fórmula, donde DE es la desviación típica de la muestra clínica y r la fiabilidad test-retest:

```latex
\Delta_{\text{fiable}} = 1{,}96 \cdot DE \cdot \sqrt{2(1 - r)}
```

Cada checkpoint queda clasificado como mejora fiable, sin cambio fiable, empeoramiento fiable o remisión.

**Lo que ve el paciente**

1. Un gráfico de su puntuación en el tiempo, con las bandas de gravedad y las fases marcadas. Solo se compara consigo mismo.
2. Una frase en lenguaje llano por checkpoint: «Has pasado de 16 a 9. Es más que el margen de error del cuestionario».
3. Sus objetivos acordados (por ejemplo, conducir por autovía) como hitos conseguidos, junto a las puntuaciones. Para muchos pacientes esto pesa más que el número.
4. El resultado llega primero al clínico y se publica al paciente tras revisarlo en sesión, para que un empeoramiento no lo lea solo en casa.

**Revisión en sesión (5 minutos al inicio de cada sesión con checkpoint)**

1. Enseñar el gráfico.
2. Preguntar: «¿Qué notas tú que ha cambiado?».
3. Preguntar: «¿Hay alguna parte a la que le cueste creerse esta mejora?». Las partes críticas suelen descontar el progreso, y eso es material de trabajo.

**Reglas automáticas**

- Ítem 9 del PHQ-9 por encima de 0 en cualquier checkpoint: pide una valoración clínica en la misma sesión, con preguntas directas, y el paciente ve en ese momento los recursos de crisis (024 y 112). No lanza una alerta al clínico: las alertas en tiempo real siguen desactivadas hasta fijar el circuito y hacer las simulaciones.
- Empeoramiento fiable: alerta al clínico antes de la siguiente sesión.
- Dos checkpoints seguidos sin mejora fiable: el Kit propone revisar la formulación, los módulos activos o el protocolo.
- Remisión en dos checkpoints seguidos: el Kit propone pasar a la fase 6 o preparar el alta.

## Fuentes

- [APA — Medida transversal de nivel 1 del DSM-5-TR (condiciones de uso)](https://psychiatry.org/File%20Library/Psychiatrists/Practice/DSM/DSM-5-TR/APA-DSM5TR-Level1MeasureAdult.pdf)
- [APA — Medida de gravedad del pánico (condiciones de uso y permiso para EHR comerciales)](https://www.psychiatry.org/File%20Library/Psychiatrists/Practice/DSM/DSM-5-TR/APA-DSM5TR-SeverityMeasureForPanicDisorderAdult.pdf)
- [APA — Gravedad de síntomas disociativos, DES-B (dominio público)](https://www.psychiatry.org/getcontentasset/40a74f7f-d18c-4088-8464-653073c74452/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/apa-dsm5tr-severityofdissociativesymptomsadult?language=en)
- [PHQ-9 y GAD-7 — sin permiso necesario](https://camcops.readthedocs.io/en/stable/_sources/tasks/phq9.rst.txt)
- [PCL-5 — National Center for PTSD](https://deploymentpsych.org/sites/default/files/member_resource/COP_Toolkit/Metrics_Series-PTSD_Checklist_PCL.docx)
- [ASRS v1.1 — Harvard (permisos)](https://www.hcp.med.harvard.edu/ncs/asrs.php)
- [DIVA 2.0 — acceso libre (Ramos-Quiroga et al.)](https://moodle.studiumdigitale.uni-frankfurt.de/moodle/pluginfile.php/880639/mod_folder/content/0/ramos-quiroga-et-al-2016-criteria-and-concurrent-validity-of-diva-2-0-a-semi-structured-diagnostic-interview-for-adult.pdf)
- [DOCS — condiciones de uso](https://docs.web.unc.edu/?p=59)
- [PDSS — permiso de uso clínico de Shear](https://goodmedicine.org.uk/blog/handouts-questionnaires-for-improved-assessment-monitoring-of-panic-disorder)
- [DES-II — permiso de los autores](https://www.psychdb.com/_media/dissociative-disorders/des-ii.pdf)
- [PG-13-R — solicitud de uso](https://endoflife.weill.cornell.edu/pg-13)
- [EDE-Q — condiciones de uso (CORC)](https://www.corc.uk.net/outcome-experience-measures/directory-of-outcome-measures/eating-disorder-examination-questionnaire-ede-q/)
- [ISI — Mapi Research Trust](https://eprovide.mapi-trust.org/isi-insomnia-severity-index)
- [Nightmare Disorder Index — licencias en Mapi](https://insomnia.arizona.edu/scisd)
- [Y-BOCS — licencia para uso digital](https://www.tacklit.com/assessments/yale-brown-obsessive-compulsive-scale-ybocs)
- [Y-BOCS en CamCOPS (herramienta sin texto de la escala)](https://camcops.readthedocs.io/en/latest/tasks/ybocs.html)
- [LSAS — licencia comercial no documentada](https://www.tacklit.com/assessments/liebowitz-social-anxiety-scale-lsas)
- [BSL-23 — validación española (Soler et al., 2013)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3658905/)
- [ASI-3 — validación española (Psicothema)](https://www.psicothema.com/pdf/4813.pdf)
- [ASI-3 — el repositorio remite al autor para permisos](https://arc.psych.wisc.edu/self-report/anxiety-sensitivity-index-asi/)

- [APA — permisos y licencias del contenido del DSM-5](https://appi.org/customer-service/permissions)
- [CIE-11 — licencia CC BY-ND 3.0 IGO](https://icd.who.int/docs/icd-api/license)
- [Mejora fiable con PHQ-9 (5 puntos) y GAD-7 (4 puntos)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12709161/table/table3)
- [Cambio mínimo importante según gravedad inicial (Bauer-Staeb et al., 2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8485844)
- [PCL-5 — 10 puntos como indicador de respuesta](https://www.ptsd.va.gov/professional/assessment/adult-sr/ptsd-checklist.asp)
- [Jacobson y Truax (1991) — cambio clínicamente significativo e índice de cambio fiable](https://pubmed.ncbi.nlm.nih.gov/2002127/)
- [Lambert — seguimiento del progreso y feedback en la práctica habitual](https://sjsu.edu/people/jennifer.gregg/courses/c2/s0/Lambert-presidential.pdf)
