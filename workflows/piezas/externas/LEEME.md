# Piezas externas (HTML incrustado tal cual)

Aquí van piezas hechas fuera de este repositorio, por ejemplo una app generada en «Procesar» de Trazo. `construir.py` no las transforma: copia el HTML tal cual a `dist/` y lo incrusta en el SQL de carga del workflow que la use.

## Cómo añadir una

1. Guarda el HTML completo como `<ID>.html`, con un id en mayúsculas del tipo `A-EXT-NOMBRE` (o `A-EXC-ALGO` si es de un protocolo concreto). El id no puede repetir el de otra pieza.
2. Opcional: al lado, `<ID>.json` con `{"tipo": "app", "titulo": "Título que verá el paciente"}`. Sin este archivo se toma como app y el título sale del `<title>` del HTML. Para una hoja de solo lectura, `"tipo": "documento"`.
3. Úsala en el workflow como cualquier otra pieza: `{"tipo": "app", "titulo": "…", "pieza": "<ID>", "delay_dias": 0}`.
4. Ejecuta `python3 workflows/_motor/construir.py`.

## Lo que comprueba el generador

- Que es una página HTML completa y con título.
- Que no es una plantilla sin rellenar (no queda el marcador `__APP_DATA__` ni `__SPEC__`).
- Que, si es una app, responde al portal: recibe `trazo_request` y contesta con `trazo_progress` (las apps de «Procesar» ya lo hacen). Si una pieza no lo hace a propósito, se declara `"sin_progreso": true` en su `.json`.

## Lo que no hace

- No revisa el contenido clínico ni los avisos de seguridad de la pieza: una app externa no lleva el aviso de 112 y 024 ni las métricas del motor de este repositorio, salvo que los traiga ella.
- El Kit solo recibe el resumen que envíe la propia pieza.

## Datos de pacientes

**Este repositorio es público.** Una app de «Procesar» se genera a partir de una sesión y puede llevar datos de un paciente. Aquí solo se suben piezas genéricas o con datos ficticios. Una app hecha para un paciente concreto se añade al workflow desde el editor de Trazo, no desde aquí.
