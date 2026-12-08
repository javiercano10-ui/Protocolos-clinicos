// Migración de una sola vez de los JSON del Kit al formato kit-2 (kit/FORMATO.md).
// Solo cambia la FORMA: mueve, renombra y cambia tipos. No añade contenido clínico:
// lo que falta queda en null y se lista en la salida.
//
// Uso: node kit/herramientas/migrar-a-kit-2.mjs   (desde la raíz del repositorio)
import fs from 'node:fs';
import path from 'node:path';
import { escribirJSON, ordenar, CAMPOS_MODULO } from './formato.mjs';

const DIR = path.resolve('kit');
const esObj = v => v != null && typeof v === 'object' && !Array.isArray(v);
const cambios = {};
const anota = (id, t) => (cambios[id] = cambios[id] || []).push(t);

for (const archivo of fs.readdirSync(DIR).filter(f => f.endsWith('.json')).sort()) {
  const id = archivo.slice(0, -5);
  const j = JSON.parse(fs.readFileSync(path.join(DIR, archivo), 'utf8'));
  const a = t => anota(id, t);

  j.esquema = 'kit-2';

  if (j.trastorno !== id) { a(`trastorno: «${j.trastorno}» → «${id}»`); j.trastorno = id; }
  if (j.version != null && typeof j.version !== 'string') { a(`version: ${j.version} → "${j.version}"`); j.version = String(j.version); }
  if (typeof j.codigo === 'string') { a('codigo: texto → lista'); j.codigo = [j.codigo]; }

  // --- Máximo de módulos ---------------------------------------------------
  if (j.max_complementos_activos !== undefined) {
    if (j.max_modulos_activos === undefined) j.max_modulos_activos = j.max_complementos_activos;
    delete j.max_complementos_activos;
    a('max_complementos_activos → max_modulos_activos');
  }
  if (j.max_modulos_activos === undefined && esObj(j.reglas) && typeof j.reglas.max_modulos_activos === 'number') {
    j.max_modulos_activos = j.reglas.max_modulos_activos;
    delete j.reglas.max_modulos_activos;
    a('reglas.max_modulos_activos → max_modulos_activos');
  }
  if (typeof j.max_modulos_activos === 'number') {
    j.max_modulos_activos = { n: j.max_modulos_activos };
    a('max_modulos_activos: número → objeto');
  }
  if (esObj(j.max_modulos_activos)) {
    const m = j.max_modulos_activos;
    const resto = Object.fromEntries(Object.entries(m).filter(([k]) => !['n', 'cuentan', 'no_cuentan', 'no_cuentan_ni_esperan'].includes(k)));
    let noCuentan = m.no_cuentan || [];
    let niEsperan;
    if (Array.isArray(m.no_cuentan_ni_esperan)) {
      noCuentan = [...new Set([...noCuentan, ...m.no_cuentan_ni_esperan])];
      niEsperan = true;
      a('no_cuentan_ni_esperan: lista → no_cuentan + no_cuentan_ni_esperan: true');
    }
    j.max_modulos_activos = Object.assign({ n: m.n, cuentan: Array.isArray(m.cuentan) ? m.cuentan : null, no_cuentan: noCuentan },
      niEsperan ? { no_cuentan_ni_esperan: true } : {}, resto);
  }

  // --- Módulos -------------------------------------------------------------
  if (Array.isArray(j.complementos)) {
    const max = j.max_modulos_activos;
    let deducidos = 0;
    j.complementos = j.complementos.map(c => {
      const out = {};
      for (const k of CAMPOS_MODULO) out[k] = c[k] !== undefined ? c[k] : null;
      if (typeof c.cuenta_en_max !== 'boolean' && max) {
        // Se deduce de las listas del propio protocolo, no se inventa.
        out.cuenta_en_max = max.no_cuentan.includes(c.id) ? false : (max.cuentan ? max.cuentan.includes(c.id) : true);
        deducidos++;
      }
      for (const k of Object.keys(c)) if (!(k in out)) out[k] = c[k];
      return out;
    });
    if (deducidos) a(`cuenta_en_max deducido de max_modulos_activos en ${deducidos} módulos`);
  }

  // --- Seguridad -----------------------------------------------------------
  if (esObj(j.seguridad)) {
    const s = j.seguridad;
    let evaluar = s.evaluar;
    if (evaluar === undefined && Array.isArray(s.preguntar_directo)) { evaluar = s.preguntar_directo; a('seguridad.preguntar_directo → seguridad.evaluar'); }
    const resto = Object.fromEntries(Object.entries(s).filter(([k]) => k !== 'evaluar' && k !== 'preguntar_directo'));
    j.seguridad = Object.assign({ evaluar: Array.isArray(evaluar) ? evaluar : null }, resto);
  }

  // --- Instrumentos ----------------------------------------------------------
  if (j.instrumentos === undefined && j.instrumento_principal !== undefined) {
    j.instrumentos = { principal: j.instrumento_principal };
    delete j.instrumento_principal;
    a('instrumento_principal → instrumentos.principal');
  }

  // --- Fases ---------------------------------------------------------------
  if (Array.isArray(j.fases)) {
    j.fases = j.fases.map(f => {
      const out = { n: f.n, nombre: f.nombre ?? null, sesiones_estimadas: f.sesiones_estimadas ?? null,
        minimos_salida: Array.isArray(f.minimos_salida) ? f.minimos_salida : null };
      for (const k of Object.keys(f)) if (!(k in out)) out[k] = f[k];
      return out;
    });
  }

  // --- Checkpoints -----------------------------------------------------------
  if (esObj(j.checkpoints)) {
    const c = j.checkpoints;
    const lista = [];
    const comun = {};
    const pareceId = k => /^C\d/.test(k) || k === 'cada_sesion';
    if (Object.keys(c).some(k => /^C\d/.test(k))) {
      for (const [k, v] of Object.entries(c)) {
        if (pareceId(k)) lista.push({ id: k, instrumentos: v });
        else comun[k] = v;
      }
    } else {
      const porRevision = c.cada_checkpoint ?? c.en_cada_revision ?? null;
      if (c.cada_sesion !== undefined) lista.push({ id: 'cada_sesion', evento: 'cada_sesion', instrumentos: c.cada_sesion });
      for (const cuando of Array.isArray(c.cuando) ? c.cuando : []) lista.push({ id: cuando, evento: cuando, instrumentos: porRevision });
      for (const [k, v] of Object.entries(c)) if (!['cada_sesion', 'cuando', 'cada_checkpoint', 'en_cada_revision'].includes(k)) comun[k] = v;
    }
    j.checkpoints = lista;
    if (Object.keys(comun).length) j.checkpoints_comun = comun;
    a(`checkpoints: objeto → lista de ${lista.length}` + (Object.keys(comun).length ? ' + checkpoints_comun' : ''));
  }
  if (Array.isArray(j.checkpoints)) {
    j.checkpoints.forEach((cp, i) => { if (cp.id == null) { a(`checkpoint ${i} sin id`); } });
  }

  // --- Núcleo protegido ------------------------------------------------------
  if (esObj(j.nucleo_protegido)) {
    const np = j.nucleo_protegido;
    if (np.registrar_cada_sesion !== undefined || esObj(np.regla)) {
      const regla = esObj(np.regla) ? np.regla : {};
      const out = {
        registrar: np.registrar_cada_sesion ?? np.registrar ?? null,
        sesiones_seguidas_sin_nucleo_para_revisar: regla.sesiones_consecutivas_desplazadas ?? np.sesiones_seguidas_sin_nucleo_para_revisar ?? null,
        acciones: regla.acciones ?? np.acciones ?? null,
      };
      const reglaResto = Object.fromEntries(Object.entries(regla).filter(([k]) => !['sesiones_consecutivas_desplazadas', 'acciones'].includes(k)));
      for (const [k, v] of Object.entries(np)) if (!['registrar_cada_sesion', 'registrar', 'regla'].includes(k)) out[k] = v;
      Object.assign(out, reglaResto);
      j.nucleo_protegido = out;
      a('nucleo_protegido: nombres unificados');
    }
  }

  // --- Derivaciones ------------------------------------------------------------
  if (esObj(j.derivaciones)) {
    const lista = [];
    const reglas = {};
    for (const [k, v] of Object.entries(j.derivaciones)) {
      if (typeof v === 'boolean') reglas[k] = v;
      else if (esObj(v)) lista.push(Object.assign({ id: k }, v));
      else lista.push({ id: k, a: v });
    }
    j.derivaciones = lista;
    if (Object.keys(reglas).length) j.derivaciones_reglas = reglas;
    a(`derivaciones: objeto → lista de ${lista.length}`);
  }

  // --- Reentrada -----------------------------------------------------------------
  if (typeof j.reentrada === 'string') { j.reentrada = { descripcion: j.reentrada }; a('reentrada: texto → objeto'); }

  const final = ordenar(j);
  const pendientes = ['seguridad', 'sintomas_probables', 'max_modulos_activos', 'criterios', 'alertas', 'reentrada',
    'revision_sin_cambio', 'derivaciones', 'fuera_del_protocolo', 'grafico_paciente', 'lenguaje_formulacion', 'nucleo_protegido', 'version']
    .filter(k => final[k] == null);
  if (final.seguridad && final.seguridad.evaluar == null) pendientes.push('seguridad.evaluar');
  if ((final.fases || []).some(f => f.minimos_salida == null)) pendientes.push('fases[].minimos_salida');
  const modsNull = (final.complementos || []).filter(c => c.medida == null || c.salida == null).map(c => c.id);
  if (modsNull.length) pendientes.push(`complementos sin medida o salida: ${modsNull.join(', ')}`);
  if (pendientes.length) a('PENDIENTE (null): ' + pendientes.join(', '));

  fs.writeFileSync(path.join(DIR, archivo), escribirJSON(final));
}

for (const [id, l] of Object.entries(cambios)) {
  console.log(`\n## ${id}`);
  l.forEach(t => console.log('- ' + t));
}
