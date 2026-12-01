#!/usr/bin/env python3
"""Construye las piezas y la carga de los workflows.

Entradas
  workflows/piezas/apps/*.json   especificaciones de apps (diccionario id -> spec)
  workflows/piezas/docs/*.md     documentos (la primera línea «# Título»)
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


def main():
    apps, docs = cargar_apps(), cargar_docs()
    solapados = set(apps) & set(docs)
    if solapados:
        sys.exit(f"Ids repetidos entre apps y documentos: {solapados}")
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
        lineas_md = []
        for w in p["workflows_trazo"]:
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
                    esperado = "app" if pid in apps else "documento"
                    if s["tipo"] != esperado:
                        sys.exit(f"{f.name} · {w['nombre']}: {pid} es {esperado}, no {s['tipo']}")
                    paso["html"] = paginas[pid]
                    paso["pieza"] = pid
                    usadas.add(pid)
                pasos.append(paso)
            nombre = w["nombre"]
            sql.append(f"delete from public.workflows w using auth.users u where u.email = '__EMAIL_CLINICO__' and w.clinico_id = u.id and w.nombre = {sql_literal(nombre, 'n')};")
            sql.append("insert into public.workflows (clinico_id, nombre, descripcion, pasos, publicado)\n"
                       f"select u.id, {sql_literal(nombre, 'n')}, {sql_literal(w['descripcion'], 'd')}, "
                       f"{sql_literal(json.dumps(pasos, ensure_ascii=False))}::jsonb, false\n"
                       "from auth.users u where u.email = '__EMAIL_CLINICO__';")
        sql.append("commit;")
        (carga / f"{f.stem}.sql").write_text("\n".join(sql) + "\n", encoding="utf-8")
        escribir_md(f, p, apps, docs)
        print(f"{f.stem}: {len(p['workflows_trazo'])} workflows, {sum(len(w['pasos']) for w in p['workflows_trazo'])} pasos")
    sin_uso = set(paginas) - usadas
    if sin_uso:
        print("Piezas sin usar en ningún workflow:", ", ".join(sorted(sin_uso)))
    print(f"{len(apps)} apps y {len(docs)} documentos construidos en workflows/dist/")


def escribir_md(f, p, apps, docs):
    def titulo(pid):
        return apps[pid]["titulo"] if pid in apps else docs[pid]["titulo"]
    out = [f"# Workflow del paciente · {p['nombre']}", "",
           f"Versión {p['version']} · Protocolo: `{p['protocolo_ref']}` · Archivo generado desde `{f.name}` por `_motor/construir.py`. No editar a mano.", "",
           "Para uso clínico propio en la cuenta privada de Trazo (`publicado: false`). El Kit de sesión no envía nada: lee de Trazo los tests y registros para mostrar el progreso.", "",
           p.get("notas", ""), "", "## Qué se asigna y cuándo", "",
           "| Workflow de Trazo | Cuándo se asigna | Pasos (demora en días desde el paso anterior) |", "| --- | --- | --- |"]
    for w in p["workflows_trazo"]:
        pasos = []
        for s in w["pasos"]:
            nom = s["titulo"] if s["tipo"] == "test" else f"{s['titulo']} ({s['pieza']})"
            pasos.append(f"{nom}{' +' + str(s.get('delay_dias', 0)) if s.get('delay_dias') else ''}")
        out.append(f"| {w['nombre']} | {w['cuando_asignar']} | {'; '.join(pasos)} |")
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
        if pid in apps:
            a = apps[pid]
            campos = ", ".join(c["id"] for c in a["campos"])
            out.append(f"| {pid} | {a['titulo']} | App ({a['modo']}) | {campos} |")
        else:
            out.append(f"| {pid} | {docs[pid]['titulo']} | Documento | — |")
    (WF / f"{f.stem}.md").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
