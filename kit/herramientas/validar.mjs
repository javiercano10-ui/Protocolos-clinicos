// Comprueba que los JSON del Kit cumplen el formato kit-2 (kit/FORMATO.md).
// Uso: node kit/herramientas/validar.mjs   (desde la raíz del repositorio)
// Sale con código 1 si algún archivo no cumple el formato. Lo pendiente (null)
// no es un error: se lista aparte.
import fs from 'node:fs';
import path from 'node:path';
import { OBLIGATORIAS, CAMPOS_MODULO, escribirJSON } from './formato.mjs';

const DIR = path.resolve('kit');
const esObj = v => v != null && typeof v === 'object' && !Array.isArray(v);
const esLista = v => Array.isArray(v);
const oNull = f => v => v === null || f(v);
const TIPOS = {
  esquema: v => v === 'kit-2', trastorno: v => typeof v === 'string', version: oNull(v => typeof v === 'string'),
  nombre: v => typeof v === 'string', codigo: v => esLista(v) && v.every(x => typeof x === 'string'),
  asignacion: esObj, decisiones: oNull(esObj), seguridad: oNull(esObj), sintomas_probables: oNull(esLista),
  fases: esLista, complementos: oNull(esLista), max_modulos_activos: oNull(esObj), instrumentos: esObj,
  checkpoints: esLista, criterios: oNull(esObj), alertas: oNull(esLista), reentrada: oNull(esObj),
  revision_sin_cambio: oNull(esObj), derivaciones: oNull(esLista), fuera_del_protocolo: oNull(esLista),
  grafico_paciente: oNull(esLista), lenguaje_formulacion: oNull(v => v === false || esObj(v)), nucleo_protegido: oNull(v => v === false || esObj(v)),
};

let errores = 0;
const pendientes = {};
for (const archivo of fs.readdirSync(DIR).filter(f => f.endsWith('.json')).sort()) {
  const id = archivo.slice(0, -5);
  const texto = fs.readFileSync(path.join(DIR, archivo), 'utf8');
  const e = [];
  let j;
  try { j = JSON.parse(texto); } catch (err) { console.log(`✗ ${archivo}: no se puede leer (${err.message})`); errores++; continue; }

  const claves = Object.keys(j);
  OBLIGATORIAS.forEach((k, i) => {
    if (!(k in j)) e.push(`falta la clave \`${k}\``);
    else if (!TIPOS[k](j[k])) e.push(`\`${k}\` no tiene el tipo esperado`);
    else if (claves[i] !== k) e.push(`\`${k}\` no está en su sitio (orden de FORMATO.md)`);
  });
  if (j.trastorno !== id) e.push(`\`trastorno\` debe valer «${id}»`);
  if (esObj(j.seguridad) && !('evaluar' in j.seguridad && (j.seguridad.evaluar === null || esLista(j.seguridad.evaluar)))) e.push('`seguridad.evaluar` debe ser una lista o null');
  if ((j.fases || []).some(f => !('minimos_salida' in f) || !(f.minimos_salida === null || esLista(f.minimos_salida)))) e.push('cada fase necesita `minimos_salida` (lista o null)');
  for (const m of j.complementos || []) for (const k of CAMPOS_MODULO) if (!(k in m)) e.push(`el módulo ${m.id} no tiene \`${k}\``);
  if (esObj(j.max_modulos_activos)) {
    const m = j.max_modulos_activos;
    if (typeof m.n !== 'number' || !(m.cuentan === null || esLista(m.cuentan)) || !esLista(m.no_cuentan)) e.push('`max_modulos_activos` necesita `n`, `cuentan` y `no_cuentan`');
  }
  const ids = (j.checkpoints || []).map(c => c.id);
  if (ids.some(x => x == null)) e.push('hay checkpoints sin `id`');
  if (new Set(ids).size !== ids.length) e.push('hay checkpoints con el mismo `id`');
  if ((j.derivaciones || []).some(d => !esObj(d) || d.id == null)) e.push('cada derivación debe ser un objeto con `id`');
  if (texto !== escribirJSON(j)) e.push('el archivo no tiene el formato de escritura común (sangría o líneas); se arregla con la migración');

  // Pendiente de definir
  const p = OBLIGATORIAS.filter(k => j[k] === null);
  if (esObj(j.seguridad) && j.seguridad.evaluar === null) p.push('seguridad.evaluar');
  const fasesSin = (j.fases || []).filter(f => f.minimos_salida === null).map(f => f.n);
  if (fasesSin.length) p.push(`minimos_salida (fases ${fasesSin.join(', ')})`);
  const modsSin = (j.complementos || []).filter(m => m.medida === null || m.salida === null).map(m => m.id);
  if (modsSin.length) p.push(`medida o salida de ${modsSin.join(', ')}`);
  if (p.length) pendientes[id] = p;

  if (e.length) { errores++; console.log(`✗ ${archivo}`); e.forEach(x => console.log(`    - ${x}`)); }
}

console.log(errores ? `\n${errores} archivo(s) no cumplen el formato.` : `\nLos ${fs.readdirSync(DIR).filter(f => f.endsWith('.json')).length} archivos cumplen el formato kit-2.`);
console.log('\nPendiente de definir (null):');
for (const [id, p] of Object.entries(pendientes)) console.log(`  ${id}: ${p.join('; ')}`);
process.exit(errores ? 1 : 0);
