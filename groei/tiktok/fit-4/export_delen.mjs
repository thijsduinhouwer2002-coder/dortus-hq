// Will it fit Part 4 v4: de echte bestanden die de gratis knipper (knip.js uit de repo dortus) maakt voor de A1: delen met gaten, plus één pen.
// Schrijft rauw/delen/deel_N.stl, rauw/delen/pen.stl en rauw/delen/gaten.json (plek en richting van elk gat).
// Gebruik: MANIFOLD_DIR=<map met node_modules/manifold-3d@3.5.4> node export_delen.mjs olifant-340mm.stl
import fs from "fs";
const Module = (await import(process.env.MANIFOLD_DIR + '/node_modules/manifold-3d/manifold.js')).default; const K = await import('/home/claude/dortus/tools/split/knip.js');
const wasm = await Module(); wasm.setup();
const buf = fs.readFileSync(process.argv[2]); const tris = K.parseSTL(buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.length));
const p = K.PRINTERS.find(x => x[0] === 'A1');
const r = await K.splitModel(wasm, K.toManifold(wasm, tris), p[2]);
r.parts.forEach((q, i) => fs.writeFileSync(`rauw/delen/deel_${i + 1}.stl`, Buffer.from(K.meshToSTL(q.original))));
const pins = r.pinFiles[0].solid.decompose(); const one = pins[0]; const b = one.boundingBox();
const c = [0,1,2].map(i => (b.max[i] + b.min[i]) / 2);
fs.writeFileSync('rauw/delen/pen.stl', Buffer.from(K.meshToSTL(one.translate(c.map(v => -v)))));
fs.writeFileSync('rauw/delen/gaten.json', JSON.stringify({ holes: r.holes, pinCount: r.pinCount, pinFiles: r.pinFiles.map(f => [f.name, f.count]), penMaat: [0,1,2].map(i => +(b.max[i]-b.min[i]).toFixed(2)) }, null, 1));
console.log('delen', r.parts.length, 'pennen', r.pinCount, r.pinFiles.map(f => f.name).join(','), 'gat0', JSON.stringify(r.holes[0]));
