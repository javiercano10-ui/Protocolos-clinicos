#!/usr/bin/env python3
"""Construye UN workflow personalizado para un paciente, con las piezas del repo Protocolos-clinicos.

El JSON del paciente NO se guarda en el repo (es público). Tiene el mismo formato que
workflows/NN-*.json (bloques en «workflows_trazo», con inicio, fases numeradas,
seguimiento, paralelos y módulos), más:
  "codigo":          código del paciente sin datos identificativos (p. ej. "JM-1211")
  "protocolo_base":  número del protocolo de partida (p. ej. "04")
  "dx_aceptado":     true si el paciente conoce y acepta su diagnóstico (permite nombrarlo)
  "palabras_sensibles": opcional, lista extra de términos que no deben salir en lo que ve el paciente

Uso:
  python3 personalizar.py --paciente paciente.json --salida CARPETA

Salida: CARPETA/<codigo>.sql (carga en Trazo, borra antes el workflow del mismo nombre)
        CARPETA/<codigo>.md  (ficha legible por carriles, con el peso en KB)
"""
import argparse, importlib.util, json, pathlib, re, sys

SENSIBLES = ["límite", "limite", "tlp", "borderline", "narcis", "anorexia", "bulimia"]


def cargar_motor(repo):
    sys.dont_write_bytecode = True  # no dejar __pycache__ en el repo
    ruta = pathlib.Path(repo) / "workflows" / "_motor" / "construir.py"
    spec = importlib.util.spec_from_file_location("construir", ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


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

    apps, docs, ext = c.cargar_apps(), c.cargar_docs(), c.cargar_externas()
    for x in apps.values():
        c.validar_app(x)
    paginas = {k: c.html_app(v) for k, v in apps.items()}
    paginas.update({k: c.html_doc(v) for k, v in docs.items()})
    paginas.update({k: v["html"] for k, v in ext.items()})
    tests = json.loads((c.RAIZ / "tests" / "catalogo-tests.json").read_text(encoding="utf-8"))
    tests_ok = {t["id"] for t in tests["tests"] if t["ambito"] in ("global", "privado")} | c.TRAZO_TESTS

    def titulo(pid):
        return (apps.get(pid) or docs.get(pid) or ext.get(pid))["titulo"]

    # Diagnósticos sensibles: no pueden salir en lo que ve el paciente salvo en M-DX o si los acepta.
    sensibles = SENSIBLES + [s.lower() for s in p.get("palabras_sensibles", [])]
    avisos = []
    if not p.get("dx_aceptado"):
        for w in p["workflows_trazo"]:
            if "M-DX" in w["nombre"]:
                continue
            for s in w["pasos"]:
                texto = s["titulo"] + " " + (titulo(s["pieza"]) if s.get("pieza") else "")
                if s.get("pieza") in docs:
                    texto += " " + docs[s["pieza"]]["md"]
                for palabra in sensibles:
                    if re.search(rf"\b{re.escape(palabra)}", texto.lower()):
                        avisos.append(f"{w['nombre']} · «{s['titulo']}» nombra «{palabra}»")
    if avisos:
        sys.exit("Diagnóstico sensible visible para el paciente (pon \"dx_aceptado\": true si ya lo acepta, "
                 "o lleva esa pieza a un módulo M-DX):\n  " + "\n  ".join(avisos))

    def pasos_de(w):
        out = []
        for s in w["pasos"]:
            paso = {"tipo": s["tipo"], "titulo": s["titulo"], "delay_dias": s.get("delay_dias", 0)}
            if s["tipo"] == "test":
                if s["test_id"] not in tests_ok:
                    sys.exit(f"{w['nombre']}: test no disponible {s['test_id']}")
                paso["test_id"] = s["test_id"]
            else:
                pid = s["pieza"]
                if pid not in paginas:
                    sys.exit(f"{w['nombre']}: falta la pieza {pid}")
                esperado = ext[pid]["tipo"] if pid in ext else ("app" if pid in apps else "documento")
                if s["tipo"] != esperado:
                    sys.exit(f"{w['nombre']}: {pid} es {esperado}, no {s['tipo']}")
                paso["html"], paso["pieza"] = paginas[pid], pid
            out.append(paso)
        return out

    p.setdefault("nombre", f"Paciente · {codigo}")
    unico, sesion, resumen = c.unificar(p, pasos_de)
    unico["nombre"] = f"Paciente · {codigo}"
    unico["descripcion"] = (f"Workflow personalizado (base: protocolo {p.get('protocolo_base','—')}). "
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
    salida = pathlib.Path(a.salida); salida.mkdir(parents=True, exist_ok=True)
    (salida / f"{codigo}.sql").write_text("\n".join(sql) + "\n", encoding="utf-8")

    kb = sum(len(json.dumps(w["pasos"], ensure_ascii=False).encode()) for w in a_cargar) / 1024
    donde = {"principal": "Secuencia principal (al completar el anterior)",
             "paralelo": "En paralelo, por calendario", "modulo": "Módulo: llega apagado"}
    md = [f"# {unico['nombre']}", "", f"Base: protocolo {p.get('protocolo_base','—')} · "
          f"{sum(len(w['pasos']) for w in a_cargar)} pasos · {kb:.0f} KB en la tabla workflows", "",
          p.get("notas", ""), "", "| Bloque | Carril | Pasos (demora en días) |", "| --- | --- | --- |"]
    for tipo, etiqueta, w in resumen:
        pasos = "; ".join((s["titulo"] if s["tipo"] == "test" else f"{s['titulo']} ({s['pieza']})")
                          + (f" +{s['delay_dias']}" if s.get("delay_dias") else "") for s in w["pasos"])
        md.append(f"| {etiqueta} | {donde[tipo]} | {pasos} |")
    if p.get("asignaciones_sueltas"):
        md += ["", "## Asignaciones sueltas", ""] + [f"- **{s['id']}:** {s['descripcion']}" for s in p["asignaciones_sueltas"]]
    (salida / f"{codigo}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{unico['nombre']}: {sum(len(w['pasos']) for w in a_cargar)} pasos, {kb:.0f} KB → {salida}/{codigo}.sql")


if __name__ == "__main__":
    main()
