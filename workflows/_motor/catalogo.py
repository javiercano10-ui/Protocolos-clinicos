#!/usr/bin/env python3
"""Catálogo de fases, módulos y piezas de todos los protocolos del repo Protocolos-clinicos.

Uso:
  python3 catalogo.py                 # todos los protocolos, resumido
  python3 catalogo.py --protocolo 04  # uno o varios (04,29,23), con pasos
  python3 catalogo.py --piezas        # índice de piezas (id, tipo, título)
  python3 catalogo.py --buscar ira    # bloques y piezas cuyo texto contiene la palabra
"""
import argparse, importlib.util, json, pathlib, sys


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
    ap.add_argument("--protocolo", help="números separados por comas, p. ej. 04,29")
    ap.add_argument("--piezas", action="store_true")
    ap.add_argument("--buscar")
    a = ap.parse_args()
    c = cargar_motor(a.repo)
    apps, docs, ext = c.cargar_apps(), c.cargar_docs(), c.cargar_externas()

    def titulo(pid):
        if pid in apps: return apps[pid]["titulo"]
        if pid in docs: return docs[pid]["titulo"]
        if pid in ext: return ext[pid]["titulo"]
        return "?"

    if a.piezas:
        print("| Id | Tipo | Título |\n| --- | --- | --- |")
        for pid in sorted(set(apps) | set(docs) | set(ext)):
            tipo = "app" if pid in apps or (pid in ext and ext[pid]["tipo"] == "app") else "documento"
            print(f"| {pid} | {tipo} | {titulo(pid)} |")
        return

    filtro = set(a.protocolo.split(",")) if a.protocolo else None
    q = a.buscar.lower() if a.buscar else None
    for f in sorted((c.WF).glob("[0-9][0-9]-*.json")):
        num = f.stem[:2]
        if num == "00" and not filtro:
            continue
        if filtro and num not in filtro:
            continue
        p = json.loads(f.read_text(encoding="utf-8"))
        bloques = []
        for w in p["workflows_trazo"]:
            rol = c.rol_de(w) if num != "00" else "común"
            pasos = [(s.get("pieza") or s.get("test_id"), s.get("delay_dias", 0)) for s in w["pasos"]]
            texto = (w["nombre"] + " " + w.get("descripcion", "") + " " +
                     " ".join(titulo(x) for x, _ in pasos)).lower()
            if q and q not in texto:
                continue
            bloques.append((rol, w, pasos))
        if not bloques:
            continue
        print(f"\n## {num} · {p['nombre']}  (protocolo: {p.get('protocolo_ref','')})")
        for rol, w, pasos in bloques:
            linea = f"- [{rol}] {w['nombre']} — {w.get('descripcion','')[:160]}"
            print(linea)
            if filtro or q:
                print("    " + "; ".join(f"{x}{' +'+str(d) if d else ''} «{titulo(x) if x in apps or x in docs or x in ext else 'test'}»" for x, d in pasos))
        if filtro and p.get("asignaciones_sueltas"):
            for s in p["asignaciones_sueltas"]:
                print(f"- [suelta] {s['id']}: {s['descripcion'][:160]}")


if __name__ == "__main__":
    main()
