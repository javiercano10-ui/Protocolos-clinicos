// Piezas compartidas del formato kit-2: orden de claves y escritura del archivo.
// Ver kit/FORMATO.md.

export const OBLIGATORIAS = [
  'esquema', 'trastorno', 'version', 'nombre', 'codigo', 'asignacion', 'decisiones',
  'seguridad', 'sintomas_probables', 'fases', 'complementos', 'max_modulos_activos',
  'instrumentos', 'checkpoints', 'criterios', 'alertas', 'reentrada', 'revision_sin_cambio',
  'derivaciones', 'fuera_del_protocolo', 'grafico_paciente', 'lenguaje_formulacion', 'nucleo_protegido',
];

export const CAMPOS_MODULO = ['id', 'indicacion', 'medida', 'salida', 'cuenta_en_max'];

const ANCHO = 100;

// JSON con dos espacios, pero lo corto en una línea (como estaban escritos a mano).
export function escribirJSON(valor) {
  const plano = v => JSON.stringify(v);
  function fmt(v, sangria, prefijo) {
    const linea = plano(v);
    if (v === null || typeof v !== 'object' || sangria.length + prefijo.length + linea.length <= ANCHO) {
      return prefijo + (typeof v === 'object' && v !== null ? espaciar(linea, v) : linea);
    }
    const dentro = sangria + '  ';
    if (Array.isArray(v)) {
      if (!v.length) return prefijo + '[]';
      return prefijo + '[\n' + v.map(x => fmt(x, dentro, dentro)).join(',\n') + '\n' + sangria + ']';
    }
    const ks = Object.keys(v);
    if (!ks.length) return prefijo + '{}';
    return prefijo + '{\n' + ks.map(k => fmt(v[k], dentro, dentro + JSON.stringify(k) + ': ')).join(',\n') + '\n' + sangria + '}';
  }
  // Una línea legible: {"a": 1, "b": [1, 2]}
  function espaciar(_, v) {
    if (v === null || typeof v !== 'object') return JSON.stringify(v);
    if (Array.isArray(v)) return '[' + v.map(x => espaciar(null, x)).join(', ') + ']';
    return '{' + Object.keys(v).map(k => JSON.stringify(k) + ': ' + espaciar(null, v[k])).join(', ') + '}';
  }
  return fmt(valor, '', '') + '\n';
}

// Ordena: obligatorias primero (en su orden), luego el resto como venía.
export function ordenar(j) {
  const out = {};
  for (const k of OBLIGATORIAS) out[k] = k in j ? j[k] : null;
  for (const k of Object.keys(j)) if (!(k in out)) out[k] = j[k];
  return out;
}
