#!/usr/bin/env python3
"""Construye UN workflow personalizado para un paciente («Paciente · <código>») con las piezas del repo
Protocolos-clinicos y, si hace falta, con piezas nuevas escritas para él. Lo usa la skill «sombrero-seleccionador».

El JSON del paciente NO se guarda en el repo (es público). Formato: el de workflows/NN-*.json
(bloques en «workflows_trazo»: un inicio, fases numeradas, seguimiento, paralelos con "rol": "paralelo"
y módulos «al_activar_M-XXX»), más:
  "codigo":             código sin datos identificativos (letras, números y guiones), p. ej. "P-1204"
  "protocolo_base":     protocolo de partida o "ninguno" (solo para la ficha)
  "dx_aceptado":        true si el paciente conoce y acepta su diagnóstico (permite nombrarlo)
  "palabras_sensibles": opcional, términos extra que no deben salir en lo que ve el paciente
  "clasificacion":      lista de necesidades [{"necesidad","evidencia","prioridad","respuesta"}] (va a la ficha)
  "notas":              por qué este diseño (va a la ficha)
  "piezas_nuevas":      opcional {"apps": {"A-XX-YY": spec}, "docs": {"D-XX-YY": "markdown con # Título"}}

Uso:
  python3 personalizar.py --paciente paciente.json --salida CARPETA_FUERA_DEL_REPO [--repo RAIZ_REPO]

Nada se construye si algún paso quedaría vacío en Trazo: tests no cargados, piezas inexistentes,
apps sin campos o documentos sin contenido real.
"""
import argparse, importlib.util, json, pathlib, re, sys

SENSIBLES = ["límite", "limite", "tlp", "borderline", "narcis", "anorexia", "bulimia"]
TESTS_CARGADOS = {"ya_en_trazo", "cargado_privado"}
RELLENO = re.compile(r"\b(todo|tbd|lorem|ipsum|pendiente de redactar|por completar|por escribir|xxx)\b|\[\s*\]|\.\.\.\s*$|…\s*$",
                     re.I | re.M)
TIPOS = {"texto", "texto_largo", "numero", "fecha", "hora", "escala", "si_no", "opcion", "multiple"}


def cargar_motor(repo):
    sys.dont_write_bytecode = True  # no dejar __pycache__ en el repo
    ruta = pathlib.Path(repo) / "workflows" / "_motor" / "construir.py"
    spec = importlib.util.spec_from_file_location("construir", ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def comprobar_app_nueva(pid, a, errores):
    """Una app nueva tiene que poder usarse tal cual: intro, campos con etiqueta y métricas calculables."""
    if not re.fullmatch(r"A-[A-Z0-9]+(?:-[A-Z0-9]+)+", pid):
        errores.append(f"{pid}: el id de una app nueva debe tener la forma A-XXX-YYY")
    if len(a.get("intro", "").strip()) < 60:
        errores.append(f"{pid}: la intro debe explicar al paciente qué hacer (60 caracteres o más)")
    campos = a.get("campos") or []
    if len(campos) < 2:
        errores.append(f"{pid}: una app necesita al menos 2 campos")
    calculables = {"entradas", "dias_registrados", "riesgo_marcado"} | {x["id"] for x in a.get("metricas_extra", [])}
    for c in campos:
        if c.get("tipo") not in TIPOS:
            errores.append(f"{pid}: el campo {c.get('id')} tiene un tipo no válido ({c.get('tipo')})")
        if len(str(c.get("etiqueta", "")).strip()) < 3:
            errores.append(f"{pid}: el campo {c.get('id')} no tiene etiqueta")
        if c.get("tipo") in ("opcion", "multiple") and any(not str(o).strip() for o in c.get("opciones", [])):
            errores.append(f"{pid}: el campo {c.get('id')} tiene opciones vacías")
        if c.get("tipo") in ("escala", "numero"):
            calculables |= {c["id"] + "_media", c["id"] + "_suma", c["id"] + "_ultimo"}
        if c.get("tipo") == "si_no":
            calculables.add(c["id"] + "_si")
    for s in a.get("mostrar", []):
        if s.get("metrica") not in calculables:
            errores.append(f"{pid}: «mostrar» usa la métrica {s.get('metrica')}, que la app no calcula")
    texto = " ".join([a.get("titulo", ""), a.get("intro", "")] + [str(c.get("etiqueta", "")) for c in campos])
    if RELLENO.search(texto):
        errores.append(f"{pid}: tiene texto de relleno o sin terminar")


def comprobar_doc_nuevo(pid, md, errores):
    """Un documento nuevo tiene que tener título y contenido real, como los del repo (650 caracteres o más)."""
    if not re.fullmatch(r"D-[A-Z0-9]+(?:-[A-Z0-9]+)+", pid):
        errores.append(f"{pid}: el id de un documento nuevo debe tener la forma D-XXX-YYY")
    if not re.match(r"#\s+\S", md):
        errores.append(f"{pid}: el documento debe empezar con «# Título»")
    cuerpo = re.sub(r"^#.*$", "", md, flags=re.M).strip()
    parrafos = [p for p in re.split(r"\n\s*\n", cuerpo) if len(p.strip()) > 40]
    if len(cuerpo) < 650 or len(parrafos) < 3:
        errores.append(f"{pid}: el documento es demasiado corto (al menos 650 caracteres y 3 párrafos o listas con contenido)")
    if RELLENO.search(md):
        errores.append(f"{pid}: tiene texto de relleno o sin terminar")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(pathlib.Path(__file__).resolve().parents[2]),
                    help="raíz del repo (por defecto, la de este script)")
    ap.add_argument("--paciente", required=True)
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()
    c = cargar_motor(a.repo)
    p = json.loads(pathlib.Path(a.paciente).read_text(encoding="utf-8"))
    codigo = p["codigo"]
    if not re.fullmatch(r"[A-Za-z0-9\-]+", codigo):
        sys.exit("«codigo» solo admite letras, números y guiones (sin nombres ni datos del paciente)")
    salida = pathlib.Path(a.salida).resolve()
    if pathlib.Path(a.repo).resolve() in salida.parents or salida == pathlib.Path(a.repo).resolve():
        sys.exit("La salida no puede estar dentro del repo: es público")

    apps, docs, ext = c.cargar_apps(), c.cargar_docs(), c.cargar_externas()
    for x in apps.values():
        c.validar_app(x)

    # Piezas nuevas del paciente: mismas reglas que las del repo, más las de «nunca vacías».
    errores = []
    nuevas = p.get("piezas_nuevas", {})
    for pid, spec in nuevas.get("apps", {}).items():
        if pid in apps or pid in docs or pid in ext:
            errores.append(f"{pid}: ya existe en el repo; usa otro id")
            continue
        spec = {**spec, "id": pid}
        comprobar_app_nueva(pid, spec, errores)
        try:
            c.validar_app(spec)
        except AssertionError as e:
            errores.append(f"{pid}: no pasa validar_app ({e})")
        apps[pid] = spec
    for pid, md in nuevas.get("docs", {}).items():
        if pid in apps or pid in docs or pid in ext:
            errores.append(f"{pid}: ya existe en el repo; usa otro id")
            continue
        comprobar_doc_nuevo(pid, md, errores)
        m = re.match(r"#\s+(.+)\n", md)
        docs[pid] = {"titulo": m.group(1).strip() if m else pid, "md": md}
    ids_nuevos = set(nuevas.get("apps", {})) | set(nuevas.get("docs", {}))

    tests = json.loads((c.RAIZ / "tests" / "catalogo-tests.json").read_text(encoding="utf-8"))
    estado = {t["id"]: t.get("estado") for t in tests["tests"]}
    tests_ok = {i for i, e in estado.items() if e in TESTS_CARGADOS} | c.TRAZO_TESTS

    def titulo(pid):
        return (apps.get(pid) or docs.get(pid) or ext.get(pid) or {"titulo": ""})["titulo"]

    # Estructura: ningún bloque vacío, títulos y demoras válidos, piezas y tests que existen de verdad.
    usadas = set()
    for w in p["workflows_trazo"]:
        if not w.get("pasos"):
            errores.append(f"{w['nombre']}: el bloque no tiene pasos")
        if not w.get("descripcion", "").strip():
            errores.append(f"{w['nombre']}: falta la descripción del bloque")
        for s in w.get("pasos", []):
            if len(s.get("titulo", "").strip()) < 3:
                errores.append(f"{w['nombre']}: hay un paso sin título")
            if not isinstance(s.get("delay_dias", 0), int) or s.get("delay_dias", 0) < 0:
                errores.append(f"{w['nombre']} · «{s.get('titulo')}»: delay_dias debe ser un entero ≥ 0")
            if s.get("tipo") == "test":
                tid = s.get("test_id")
                if tid not in tests_ok:
                    motivo = f"estado «{estado[tid]}»" if tid in estado else "no está en el catálogo"
                    errores.append(f"{w['nombre']} · «{s.get('titulo')}»: el test {tid} no está cargado en Trazo ({motivo}); "
                                   "el paciente vería «Test no disponible». Cárgalo antes o usa otro")
            else:
                pid = s.get("pieza")
                if pid not in apps and pid not in docs and pid not in ext:
                    errores.append(f"{w['nombre']} · «{s.get('titulo')}»: no existe la pieza {pid}")
                    continue
                esperado = ext[pid]["tipo"] if pid in ext else ("app" if pid in apps else "documento")
                if s.get("tipo") != esperado:
                    errores.append(f"{w['nombre']}: {pid} es {esperado}, no {s.get('tipo')}")
                usadas.add(pid)
    for pid in ids_nuevos - usadas:
        errores.append(f"{pid}: pieza nueva que ningún paso usa; quítala o asígnala")
    for s in p.get("asignaciones_sueltas", []):
        if s.get("pieza") and s["pieza"] not in apps and s["pieza"] not in docs and s["pieza"] not in ext:
            errores.append(f"Asignación suelta {s.get('id')}: no existe la pieza {s['pieza']}")

    # Diagnósticos sensibles: no pueden salir en lo que ve el paciente salvo en M-DX o si los acepta.
    if not p.get("dx_aceptado"):
        sensibles = SENSIBLES + [x.lower() for x in p.get("palabras_sensibles", [])]
        for w in p["workflows_trazo"]:
            if "M-DX" in w["nombre"]:
                continue
            for s in w.get("pasos", []):
                pid = s.get("pieza")
                texto = s.get("titulo", "") + " " + (titulo(pid) if pid else "")
                if pid in docs:
                    texto += " " + docs[pid]["md"]
                if pid in apps:
                    texto += " " + json.dumps(apps[pid], ensure_ascii=False)
                for palabra in sensibles:
                    if re.search(rf"\b{re.escape(palabra)}", texto.lower()):
                        errores.append(f"{w['nombre']} · «{s.get('titulo')}» nombra «{palabra}» (pon \"dx_aceptado\": true "
                                       "si ya lo acepta, o lleva el paso a un módulo M-DX)")
    if errores:
        sys.exit("No se construye: algún paso quedaría vacío o mal en Trazo.\n  " + "\n  ".join(dict.fromkeys(errores)))

    paginas = {k: c.html_app(v) for k, v in apps.items() if k in usadas or k in [s.get("pieza") for s in p.get("asignaciones_sueltas", [])]}
    paginas.update({k: c.html_doc(v) for k, v in docs.items() if k in usadas})
    paginas.update({k: v["html"] for k, v in ext.items() if k in usadas})

    def pasos_de(w):
        out = []
        for s in w["pasos"]:
            paso = {"tipo": s["tipo"], "titulo": s["titulo"], "delay_dias": s.get("delay_dias", 0)}
            if s["tipo"] == "test":
                paso["test_id"] = s["test_id"]
            else:
                html = paginas[s["pieza"]]
                if len(re.sub(r"<[^>]+>|\s", "", html)) < 200:
                    sys.exit(f"{s['pieza']}: el HTML generado está vacío")
                paso["html"], paso["pieza"] = html, s["pieza"]
            out.append(paso)
        return out

    p.setdefault("nombre", f"Paciente · {codigo}")
    unico, sesion, resumen = c.unificar(p, pasos_de)
    unico["nombre"] = f"Paciente · {codigo}"
    unico["descripcion"] = (f"Workflow personalizado (base: {p.get('protocolo_base', 'ninguno')}). "
                            + unico["descripcion"].replace("Protocolo completo: ", ""))
    a_cargar = [unico] + [{**w, "nombre": f"Paciente · {codigo} · {w['nombre'].split(' · ', 1)[-1]}",
                           "pasos": pasos_de(w)} for w in sesion]

    sql = [f"-- Workflow personalizado · {unico['nombre']} · generado por personalizar.py. No editar a mano.",
           "-- Sustituir __EMAIL_CLINICO__ por el correo de la cuenta de Trazo del clínico. Privado (publicado = false).",
           "begin;"]
    for w in a_cargar:
        sql.append(f"delete from public.workflows w using auth.users u where u.email = '__EMAIL_CLINICO__' "
                   f"and w.clinico_id = u.id and w.nombre = {c.sql_literal(w['nombre'], 'n')};")
    for w in a_cargar:
        sql.append("insert into public.workflows (clinico_id, nombre, descripcion, pasos, publicado)\n"
                   f"select u.id, {c.sql_literal(w['nombre'], 'n')}, {c.sql_literal(w['descripcion'], 'd')}, "
                   f"{c.sql_literal(json.dumps(w['pasos'], ensure_ascii=False))}::jsonb, false\n"
                   "from auth.users u where u.email = '__EMAIL_CLINICO__';")
    sql.append("commit;")
    salida.mkdir(parents=True, exist_ok=True)
    (salida / f"{codigo}.sql").write_text("\n".join(sql) + "\n", encoding="utf-8")

    n_pasos = sum(len(w["pasos"]) for w in a_cargar)
    kb = sum(len(json.dumps(w["pasos"], ensure_ascii=False).encode()) for w in a_cargar) / 1024
    donde = {"principal": "Secuencia principal", "paralelo": "En paralelo, por calendario", "modulo": "Módulo (apagado)"}
    md = [f"# {unico['nombre']}", "",
          f"Base: {p.get('protocolo_base', 'ninguno')} · {n_pasos} pasos · {kb:.0f} KB en la tabla workflows · "
          f"{len(ids_nuevos)} piezas nuevas", "", p.get("notas", "")]
    if p.get("clasificacion"):
        md += ["", "## Clasificación de necesidades", "", "| Prioridad | Necesidad | En qué se ve | Respuesta en el workflow |",
               "| --- | --- | --- | --- |"]
        for n in p["clasificacion"]:
            md.append(f"| {n.get('prioridad', '')} | {n.get('necesidad', '')} | {n.get('evidencia', '')} | {n.get('respuesta', '')} |")
    md += ["", "## Carriles", "", "| Bloque | Carril | Pasos (demora en días; ★ = pieza nueva) |", "| --- | --- | --- |"]
    for tipo, etiqueta, w in resumen:
        pasos = "; ".join((s["titulo"] if s["tipo"] == "test" else
                           f"{s['titulo']} ({s['pieza']}{' ★' if s['pieza'] in ids_nuevos else ''})")
                          + (f" +{s['delay_dias']}" if s.get("delay_dias") else "") for s in w["pasos"])
        md.append(f"| {etiqueta} | {donde[tipo]} | {pasos} |")
    if p.get("asignaciones_sueltas"):
        md += ["", "## Asignaciones sueltas", ""] + [f"- **{s['id']}:** {s['descripcion']}" for s in p["asignaciones_sueltas"]]
    if ids_nuevos:
        md += ["", "## Piezas nuevas (solo en este workflow)", ""]
        md += [f"- **{pid}** · {titulo(pid)} ({'app' if pid in apps else 'documento'})" for pid in sorted(ids_nuevos)]
    (salida / f"{codigo}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{unico['nombre']}: {n_pasos} pasos, {len(ids_nuevos)} piezas nuevas, {kb:.0f} KB → {salida}/{codigo}.sql")


if __name__ == "__main__":
    main()
