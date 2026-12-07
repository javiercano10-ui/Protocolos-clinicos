#!/usr/bin/env python3
"""Construye las piezas y la carga de los workflows.

Entradas
  workflows/piezas/apps/*.json   especificaciones de apps (diccionario id -> spec)
  workflows/piezas/docs/*.md     documentos (la primera línea «# Título»)
  workflows/piezas/externas/*.html  piezas hechas fuera (p. ej. apps de «Procesar» de Trazo):
                                 el HTML se incrusta tal cual, sin pasar por el motor.
                                 Opcional, al lado, <ID>.json con {"tipo": "app"|"documento",
                                 "titulo": "...", "sin_progreso": true|false}
  workflows/NN-*.json            workflows de cada protocolo
  tests/catalogo-tests.json      tests disponibles (biblioteca de Trazo + privados)

Salidas
  workflows/dist/<ID>.html       una página por pieza
  workflows/NN-*.md              ficha legible de cada protocolo (generada)
  workflows/carga/NN-*.sql       SQL para cargar los workflows en la cuenta del clínico

Uso: python3 workflows/_motor/construir.py
"""
import json, pathlib, re, sys, html
import markdown

RAIZ = pathlib.Path(__file__).resolve().parents[2]
WF = RAIZ / "workflows"
MOTOR = (WF / "_motor" / "registro.html").read_text(encoding="utf-8")
DOC_CSS = """
:root{--cream:#fdf8f2;--border:#e8d8c4;--ink:#2c2416;--ink-light:#6b5744;--muted:#a08c7a;--gold:#b8860b;--gold-pale:#f9f0d8}
*{box-sizing:border-box}body{margin:0;background:var(--cream);color:var(--ink);font-family:'DM Sans','Source Sans 3','Segoe UI',system-ui,sans-serif;font-size:16px;line-height:1.6}
.wrap{max-width:720px;margin:0 auto;padding:24px 18px 40px}
h1{font-family:'Playfair Display',Georgia,serif;font-size:26px;line-height:1.25;margin:0 0 6px}
h2{font-family:'Playfair Display',Georgia,serif;font-size:19px;margin:26px 0 8px}
h3{font-size:16px;margin:18px 0 6px}
p,li{color:var(--ink-light)}ul,ol{padding-left:22px}li{margin:4px 0}
strong{color:var(--ink)}
blockquote{margin:14px 0;padding:12px 16px;background:var(--gold-pale);border-left:4px solid var(--gold);border-radius:6px}
blockquote p{margin:0;color:#6b5418}
table{border-collapse:collapse;width:100%;margin:12px 0;font-size:15px}th,td{border:1px solid var(--border);padding:8px;text-align:left;vertical-align:top}th{background:#f5ede0}
.pie{margin-top:30px;padding-top:12px;border-top:1px solid var(--border);font-size:13px;color:var(--muted)}
"""
PIE_DOC = ("Este material acompaña tu tratamiento y no sustituye a la sesión. Coméntalo con tu psicólogo. "
           "Este espacio no es un canal de crisis: si estás en peligro ahora, llama al 112; si necesitas hablar con alguien, al 024.")

TRAZO_TESTS = {"phq-9", "gad-7", "phq-15", "who-5", "dass-21", "alianza-breve"}


def cargar_apps():
    apps = {}
    for f in sorted((WF / "piezas" / "apps").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for k, v in d.items():
            if k in apps:
                sys.exit(f"Pieza duplicada: {k} ({f.name})")
            v["id"] = k
            apps[k] = v
    return apps


def cargar_docs():
    docs = {}
    for f in sorted((WF / "piezas" / "docs").glob("*.md")):
        t = f.read_text(encoding="utf-8")
        m = re.match(r"#\s+(.+)\n", t)
        if not m:
            sys.exit(f"{f.name}: falta el título «# …»")
        docs[f.stem] = {"titulo": m.group(1).strip(), "md": t}
    return docs


ID_EXTERNA = re.compile(r"[A-Z]-[A-Z0-9]+(?:-[A-Z0-9]+)+")


def cargar_externas():
    """Piezas hechas fuera del repositorio. El HTML se usa tal cual, byte a byte.

    Por defecto son apps y deben hablar con el portal igual que las del motor:
    responder a {type:"trazo_request"} con {type:"trazo_progress", ...}. Las apps
    de «Procesar» de Trazo ya lo hacen. Si una pieza no lo hace a propósito, se
    declara "sin_progreso": true en su <ID>.json.
    """
    externas = {}
    carpeta = WF / "piezas" / "externas"
    if not carpeta.is_dir():
        return externas
    for f in sorted(carpeta.glob("*.html")):
        pid = f.stem
        if not ID_EXTERNA.fullmatch(pid):
            sys.exit(f"externas/{f.name}: el nombre debe ser un id como A-EXT-NOMBRE")
        h = f.read_text(encoding="utf-8")
        meta = {}
        fm = f.with_suffix(".json")
        if fm.exists():
            meta = json.loads(fm.read_text(encoding="utf-8"))
        tipo = meta.get("tipo", "app")
        if tipo not in ("app", "documento"):
            sys.exit(f"externas/{fm.name}: «tipo» debe ser app o documento")
        m = re.search(r"<title[^>]*>(.*?)</title>", h, re.I | re.S)
        titulo = meta.get("titulo") or (html.unescape(m.group(1)).strip() if m else "")
        if not titulo:
            sys.exit(f"externas/{f.name}: falta el título (<title> en el HTML o «titulo» en {fm.name})")
        if not re.search(r"<html|<!doctype", h, re.I):
            sys.exit(f"externas/{f.name}: no parece una página HTML completa")
        if "__APP_DATA__" in h or "__SPEC__" in h:
            sys.exit(f"externas/{f.name}: es una plantilla sin rellenar (queda un marcador de datos)")
        if "$wf$" in h:
            sys.exit(f"externas/{f.name}: contiene «$wf$», que no puede ir en el SQL de carga")
        if tipo == "app" and not meta.get("sin_progreso") and not ("trazo_request" in h and "trazo_progress" in h):
            sys.exit(f"externas/{f.name}: la app no responde al portal (trazo_request / trazo_progress). "
                     f"Si es a propósito, pon \"sin_progreso\": true en {fm.name}")
        externas[pid] = {"titulo": titulo, "tipo": tipo, "html": h}
    return externas


def validar_app(a):
    tipos = {"texto", "texto_largo", "numero", "fecha", "hora", "escala", "si_no", "opcion", "multiple"}
    assert a.get("modo") in ("entradas", "ficha"), a["id"]
    assert a.get("titulo") and a.get("intro"), a["id"]
    ids = set()
    for c in a["campos"]:
        assert c["tipo"] in tipos, (a["id"], c)
        assert re.fullmatch(r"[a-z0-9_]+", c["id"]), (a["id"], c["id"])
        assert c["id"] not in ids, (a["id"], c["id"])
        ids.add(c["id"])
        if c["tipo"] == "escala":
            assert "min" in c and "max" in c, (a["id"], c["id"])
        if c["tipo"] in ("opcion", "multiple"):
            assert c.get("opciones"), (a["id"], c["id"])


def html_app(a):
    spec = json.dumps(a, ensure_ascii=False).replace("</", "<\\/")
    assert MOTOR.count("const SPEC = __SPEC__;") == 1
    return MOTOR.replace("const SPEC = __SPEC__;", "const SPEC = " + spec + ";", 1)


def html_doc(d):
    cuerpo = markdown.markdown(d["md"], extensions=["tables"])
    return (f'<!DOCTYPE html>\n<html lang="es"><head><meta charset="UTF-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1.0">'
            f'<title>{html.escape(d["titulo"])}</title><style>{DOC_CSS}</style></head>'
            f'<body><div class="wrap">{cuerpo}<div class="pie">{PIE_DOC}</div></div></body></html>')


def sql_literal(texto, etiqueta="wf"):
    marca = f"${etiqueta}$"
    assert marca not in texto
    return f"{marca}{texto}{marca}"


FASE_NUM = re.compile(r"^(\d+)(?:-\d+)?\s·\s")


def rol_de(w):
    """Papel de cada bloque dentro del workflow único del protocolo.

    inicio · fase · seguimiento → carril principal, en ese orden (cada paso se abre
        al completar el anterior más su demora).
    paralelo → registro que corre a la vez que las fases, por tiempo, sin bloquear.
    modulo → carril que llega apagado; el clínico lo activa para cada paciente.
    sesion → test de cada sesión: se queda como workflow suelto de un paso.
    Se puede fijar a mano con "rol" en el JSON del protocolo.
    """
    if w.get("rol"):
        return w["rol"]
    c, resto = w["cuando_asignar"], w["nombre"].split(" · ", 1)[-1]
    if c == "al_dar_la_primera_cita":
        return "inicio"
    if c == "cada_sesion":
        return "sesion"
    if c in ("al_alta", "inicio_mantenimiento") or resto.startswith(("Seguimiento", "Mantenimiento")):
        return "seguimiento"
    if c.startswith(("al_activar_", "al_elegir_", "si_")) or c == "insomnio_corta_duracion":
        return "modulo"
    if FASE_NUM.match(resto):
        return "fase"
    return "paralelo"


def nombre_visible(p):
    """Nombre del workflow en Trazo: «Protocolo · <nombre del protocolo>».

    Solo lo ve el clínico: la tabla `workflows` solo la lee su clínico (RLS), las
    actividades del paciente no copian el nombre y el portal solo muestra los
    títulos de los pasos. Por eso puede llevar el diagnóstico (decisión de Javier,
    7 dic 2026). Lo que sí ve el paciente, los títulos y el contenido de los
    pasos, sigue sin nombrar diagnósticos sensibles fuera de M-DX."""
    return f"Protocolo · {p['nombre']}"


def nombres_antiguos(p, sesion):
    """Nombres de versiones anteriores, que cada SQL borra para no dejar duplicados."""
    viejos = [f"Plan de trabajo {p['_num']}"]
    viejos += [f"Plan de trabajo {p['_num']} · {w['nombre'].split(' · ', 1)[-1]}" for w in sesion]
    return viejos


def unificar(p, pasos_de):
    """Un solo workflow por protocolo: carril principal + paralelos + módulos.

    Devuelve (workflow_unico, sueltos). `pasos_de(w)` da los pasos ya construidos
    de un bloque. Los campos de carril los entiende Trazo desde la migración 0066.
    """
    bloques = {"inicio": [], "fase": [], "seguimiento": [], "paralelo": [], "modulo": [], "sesion": []}
    for w in p["workflows_trazo"]:
        bloques[rol_de(w)].append(w)
    if len(bloques["inicio"]) != 1:
        sys.exit(f"{p['protocolo']}: debe haber exactamente un bloque de inicio")
    bloques["fase"].sort(key=lambda w: int(FASE_NUM.match(w["nombre"].split(" · ", 1)[-1]).group(1)))

    def etiqueta(w, rol):
        resto = w["nombre"].split(" · ", 1)[-1]
        if rol == "inicio":
            return "Inicio"
        if rol == "fase":
            return "Fase " + resto
        return resto

    pasos, resumen = [], []
    for rol in ("inicio", "fase", "seguimiento"):
        for w in bloques[rol]:
            fase = etiqueta(w, rol)
            resumen.append(("principal", fase, w))
            for s in pasos_de(w):
                pasos.append({**s, "fase": fase, "disparo": "completar"})
    primera_fase = etiqueta(bloques["fase"][0], "fase") if bloques["fase"] else None
    for w in bloques["paralelo"]:
        carril = etiqueta(w, "paralelo")
        resumen.append(("paralelo", carril, w))
        for i, s in enumerate(pasos_de(w)):
            paso = {**s, "carril": carril, "disparo": "tiempo"}
            if i == 0 and primera_fase:
                paso["empieza_con_fase"] = primera_fase
            pasos.append(paso)
    for w in bloques["modulo"]:
        carril = etiqueta(w, "modulo")
        resumen.append(("modulo", carril, w))
        for s in pasos_de(w):
            pasos.append({**s, "carril": carril, "modulo": True, "disparo": "completar"})

    n_par, n_mod = len(bloques["paralelo"]), len(bloques["modulo"])
    descripcion = (f"Protocolo completo: inicio, {len(bloques['fase'])} fases y seguimiento en secuencia "
                   f"(cada paso se abre al completar el anterior)"
                   + (f"; {n_par} registro{'s' if n_par != 1 else ''} en paralelo por semanas" if n_par else "")
                   + (f"; {n_mod} módulo{'s' if n_mod != 1 else ''} que llegan apagados y se activan por paciente" if n_mod else "")
                   + ".")
    # El nombre solo lo ve el clínico (ver nombre_visible).
    visible = nombre_visible(p)
    unico = {"nombre": visible, "descripcion": descripcion, "pasos": pasos}
    sesion = [{**w, "nombre": f"{p['nombre']} · {w['nombre'].split(' · ', 1)[-1]}"} for w in bloques["sesion"]]
    return unico, sesion, resumen


def main():
    apps, docs, externas = cargar_apps(), cargar_docs(), cargar_externas()
    solapados = (set(apps) & set(docs)) | (set(externas) & (set(apps) | set(docs)))
    if solapados:
        sys.exit(f"Ids repetidos entre apps, documentos y piezas externas: {solapados}")
    for a in apps.values():
        validar_app(a)
    tests = json.loads((RAIZ / "tests" / "catalogo-tests.json").read_text(encoding="utf-8"))
    tests_ok = {t["id"] for t in tests["tests"] if t["ambito"] in ("global", "privado")} | TRAZO_TESTS

    dist = WF / "dist"; dist.mkdir(exist_ok=True)
    paginas = {}
    for k, a in apps.items():
        paginas[k] = html_app(a)
    for k, d in docs.items():
        paginas[k] = html_doc(d)
    for k, e in externas.items():
        paginas[k] = e["html"]  # tal cual, sin motor ni plantilla
    for k, h in paginas.items():
        (dist / f"{k}.html").write_text(h, encoding="utf-8")

    carga = WF / "carga"; carga.mkdir(exist_ok=True)
    usadas = set()
    for f in sorted(WF.glob("[0-9][0-9]-*.json")):
        p = json.loads(f.read_text(encoding="utf-8"))
        sql = [f"-- Carga de workflows · {p['nombre']} · generado por construir.py. No editar a mano.",
               "-- Sustituir __EMAIL_CLINICO__ por el correo de la cuenta de Trazo del clínico.",
               "-- Los workflows quedan privados (publicado = false). Se pueden volver a cargar: borra antes los del mismo nombre.",
               "begin;"]
        def pasos_de(w):
            pasos = []
            for s in w["pasos"]:
                paso = {"tipo": s["tipo"], "titulo": s["titulo"], "delay_dias": s.get("delay_dias", 0)}
                if s["tipo"] == "test":
                    if s["test_id"] not in tests_ok:
                        sys.exit(f"{f.name} · {w['nombre']}: test no disponible {s['test_id']}")
                    paso["test_id"] = s["test_id"]
                else:
                    pid = s["pieza"]
                    if pid not in paginas:
                        sys.exit(f"{f.name} · {w['nombre']}: falta la pieza {pid}")
                    esperado = externas[pid]["tipo"] if pid in externas else ("app" if pid in apps else "documento")
                    if s["tipo"] != esperado:
                        sys.exit(f"{f.name} · {w['nombre']}: {pid} es {esperado}, no {s['tipo']}")
                    paso["html"] = paginas[pid]
                    paso["pieza"] = pid
                    usadas.add(pid)
                pasos.append(paso)
            return pasos

        # Los comunes son workflows sueltos de un paso. Cada protocolo se carga como
        # UN workflow (más los tests «de la sesión», que se asignan sesión a sesión).
        # Antes se borran también los nombres de la versión por bloques, para que
        # no queden duplicados en la cuenta.
        if f.stem.startswith("00-"):
            a_cargar, resumen = p["workflows_trazo"], None
            a_cargar = [{**w, "pasos": pasos_de(w)} for w in a_cargar]
        else:
            p["_num"] = f.stem[:2]
            unico, sesion, resumen = unificar(p, pasos_de)
            a_cargar = [unico] + [{**w, "pasos": pasos_de(w)} for w in sesion]
        nombres_viejos = [w["nombre"] for w in p["workflows_trazo"]]
        if not f.stem.startswith("00-"):
            nombres_viejos += nombres_antiguos(p, [w for w in p["workflows_trazo"] if rol_de(w) == "sesion"])
        for nombre in dict.fromkeys(nombres_viejos + [w["nombre"] for w in a_cargar]):
            sql.append(f"delete from public.workflows w using auth.users u where u.email = '__EMAIL_CLINICO__' and w.clinico_id = u.id and w.nombre = {sql_literal(nombre, 'n')};")
        for w in a_cargar:
            sql.append("insert into public.workflows (clinico_id, nombre, descripcion, pasos, publicado)\n"
                       f"select u.id, {sql_literal(w['nombre'], 'n')}, {sql_literal(w['descripcion'], 'd')}, "
                       f"{sql_literal(json.dumps(w['pasos'], ensure_ascii=False))}::jsonb, false\n"
                       "from auth.users u where u.email = '__EMAIL_CLINICO__';")
        sql.append("commit;")
        (carga / f"{f.stem}.sql").write_text("\n".join(sql) + "\n", encoding="utf-8")
        escribir_md(f, p, apps, docs, resumen, externas)
        print(f"{f.stem}: {len(a_cargar)} workflow(s), {sum(len(w['pasos']) for w in a_cargar)} pasos")
    sin_uso = set(paginas) - usadas
    if sin_uso:
        print("Piezas sin usar en ningún workflow:", ", ".join(sorted(sin_uso)))
    print(f"{len(apps)} apps y {len(docs)} documentos construidos en workflows/dist/"
          + (f"; {len(externas)} pieza(s) externa(s) incrustada(s) tal cual" if externas else ""))


def escribir_md(f, p, apps, docs, resumen=None, externas=None):
    externas = externas or {}
    def titulo(pid):
        return apps[pid]["titulo"] if pid in apps else docs[pid]["titulo"]

    def lista_pasos(w):
        pasos = []
        for s in w["pasos"]:
            nom = s["titulo"] if s["tipo"] == "test" else f"{s['titulo']} ({s['pieza']})"
            pasos.append(f"{nom}{' +' + str(s.get('delay_dias', 0)) if s.get('delay_dias') else ''}")
        return "; ".join(pasos)

    out = [f"# Workflow del paciente · {p['nombre']}", "",
           f"Versión {p['version']} · Protocolo: `{p['protocolo_ref']}` · Archivo generado desde `{f.name}` por `_motor/construir.py`. No editar a mano.", "",
           "Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.", "",
           p.get("notas", "")]
    if resumen:
        donde = {"principal": "Secuencia principal (al completar el anterior)",
                 "paralelo": "En paralelo, por tiempo (empieza con la primera fase)",
                 "modulo": "Módulo: llega apagado; se activa por paciente"}
        out += ["", f"## Workflow único: «{nombre_visible(p)}» (ese nombre solo lo ve el clínico)", "",
                "Se asigna una vez, al dar la primera cita. Dentro, cada bloque va en su carril:", "",
                "| Bloque | Dónde va | Pasos (demora en días) |", "| --- | --- | --- |"]
        for tipo, etiqueta, w in resumen:
            out.append(f"| {etiqueta} | {donde[tipo]} | {lista_pasos(w)} |")
        sesion = [w for w in p["workflows_trazo"] if rol_de(w) == "sesion"]
        if sesion:
            out += ["", "Se quedan como workflows sueltos, para asignar en cada sesión: "
                    + ", ".join(f"«{w['nombre']}»" for w in sesion) + "."]
    else:
        out += ["", "## Qué se asigna y cuándo", "",
                "| Workflow de Trazo | Cuándo se asigna | Pasos (demora en días desde el paso anterior) |", "| --- | --- | --- |"]
        for w in p["workflows_trazo"]:
            out.append(f"| {w['nombre']} | {w['cuando_asignar']} | {lista_pasos(w)} |")
    if p.get("asignaciones_sueltas"):
        out += ["", "## Asignaciones sueltas", ""]
        out += [f"- **{a['id']}:** {a['descripcion']}" for a in p["asignaciones_sueltas"]]
    if p.get("fuera_de_trazo"):
        out += ["", "## Fuera de Trazo", "", "| Medida | Motivo | Uso |", "| --- | --- | --- |"]
        out += [f"| {x['id']} | {x['motivo']} | {x.get('uso', '—')} |" for x in p["fuera_de_trazo"]]
    ids = []
    for w in p["workflows_trazo"]:
        for s in w["pasos"]:
            if s.get("pieza") and s["pieza"] not in ids:
                ids.append(s["pieza"])
    out += ["", "## Piezas que usa", "", "| Id | Pieza | Tipo | Lo que guarda para el Kit |", "| --- | --- | --- | --- |"]
    for pid in ids:
        if pid in externas:
            e = externas[pid]
            out.append(f"| {pid} | {e['titulo']} | {'App' if e['tipo'] == 'app' else 'Documento'} externa (HTML incrustado tal cual) | El resumen que envíe la propia pieza |")
        elif pid in apps:
            a = apps[pid]
            campos = ", ".join(c["id"] for c in a["campos"])
            out.append(f"| {pid} | {a['titulo']} | App ({a['modo']}) | {campos} |")
        else:
            out.append(f"| {pid} | {docs[pid]['titulo']} | Documento | — |")
    (WF / f"{f.stem}.md").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
