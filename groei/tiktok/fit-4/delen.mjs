// Meet de delen die de echte knipper (knip.js uit de repo dortus) maakt, per printer. Zo zien we of er een los snippertje tussen zit.
// Gebruik: MANIFOLD_DIR=<map met node_modules/manifold-3d@3.5.4> node delen.mjs kat-320mm.stl A1MINI MK4
import fs from "fs";

const Module = (await import(process.env.MANIFOLD_DIR + '/node_modules/manifold-3d/manifold.js')).default; const K = await import('/home/claude/dortus/tools/split/knip.js');
const wasm = await Module(); wasm.setup();
const [file, ...keys] = process.argv.slice(2);
const buf = fs.readFileSync(file); const tris = K.parseSTL(buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.length));
for (const key of keys) {
  const p = K.PRINTERS.find(x => x[0] === key); const model = K.toManifold(wasm, tris);
  const r = await K.splitModel(wasm, model, p[2]);
  const parts = r.parts || r.done || r;
  const maten = (Array.isArray(parts) ? parts : []).map(q => { const m = q.original; const b = m.boundingBox(); return [0,1,2].map(i => +(b.max[i]-b.min[i]).toFixed(0)); });
  console.log(key, p[2].join('x'), 'delen', maten.length, 'pennen', r.pinCount, 'kleinste maat per deel', maten.map(m => Math.min(...m)).join(','), JSON.stringify(maten));
}
