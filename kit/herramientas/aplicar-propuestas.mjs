// Aplica kit/herramientas/propuestas/<id>.json sobre kit/<id>.json (una vez, tras la revisión de Javier, dic 2026).
// Reglas: `fases` y `complementos` (objeto por id) se mezclan por fase/módulo; `seguridad` se mezcla clave a clave
// si ya existía; el resto se sustituye. Después se reordena y se escribe en el formato común.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { escribirJSON, ordenar } from './formato.mjs';
const KIT = join(dirname(fileURLToPath(import.meta.url)), '..');
const PROP = join(KIT, 'herramientas', 'propuestas');
const esObj = v => v && typeof v === 'object' && !Array.isArray(v);
const informe = [];
for (const f of readdirSync(PROP).filter(f => f.endsWith('.json')).sort()) {
  const id = f.slice(0, -5);
  const ruta = join(KIT, id + '.json');
  const j = JSON.parse(readFileSync(ruta, 'utf8'));
  const p = JSON.parse(readFileSync(join(PROP, f), 'utf8'));
  const hechos = [];
  for (const [k, v] of Object.entries(p)) {
    if (k === 'fases' && esObj(v)) {
      for (const [n, cambio] of Object.entries(v)) {
        const fase = j.fases.find(x => String(x.n) === n);
        if (!fase) throw new Error(`${id}: no existe la fase ${n}`);
        Object.assign(fase, cambio); hechos.push(`fase ${n}`);
      }
    } else if (k === 'complementos' && esObj(v)) {
      for (const [mid, cambio] of Object.entries(v)) {
        const mod = j.complementos.find(x => x.id === mid);
        if (!mod) throw new Error(`${id}: no existe el módulo ${mid}`);
        Object.assign(mod, cambio); hechos.push(mid);
      }
    } else if (k === 'seguridad' && esObj(j.seguridad) && esObj(v)) {
      j.seguridad = { ...v, ...Object.fromEntries(Object.entries(j.seguridad).filter(([kk]) => !(kk in v))) };
      hechos.push('seguridad.' + Object.keys(v).join(','));
    } else { j[k] = v; hechos.push(k); }
  }
  writeFileSync(ruta, escribirJSON(ordenar(j)));
  informe.push(`${id}: ${hechos.join('; ')}`);
}
console.log(informe.join('\n'));
