// Draait de webtool-code (tools/split/knip.js in repo dortus, tak webtool-knippen) in Node.
// Gebruik: npm i manifold-3d@3.5.4 ; node draai.mjs model.stl uitmap
import Module from 'manifold-3d';
import fs from 'fs';
const K = await import(process.env.KNIP || new URL('../../../../../dortus/tools/split/knip.js', import.meta.url).href);
const wasm = await Module(); wasm.setup();
const [inp, outdir] = process.argv.slice(2);
const buf = fs.readFileSync(inp);
const tris = K.parseSTL(buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.length));
let m; try { m = K.toManifold(wasm, tris); } catch (e) { console.log(JSON.stringify({refused: !!e.refused, msg: e.message})); process.exit(0); }
const t0 = Date.now();
const r = await K.splitModel(wasm, m, [256,256,256], {});
fs.mkdirSync(outdir, {recursive:true});
r.parts.forEach((p,i)=>fs.writeFileSync(`${outdir}/piece_${String(i+1).padStart(2,'0')}.stl`, Buffer.from(K.meshToSTL(p.onBed))));
r.pinFiles.forEach(p=>fs.writeFileSync(`${outdir}/${p.name}`, Buffer.from(K.meshToSTL(p.solid))));
console.log(JSON.stringify({parts:r.parts.length, pins:r.pinCount, files:r.pinFiles.map(p=>p.name), notes:r.notes, repair:m.repair, ms:Date.now()-t0}));
fs.mkdirSync(`${outdir}/orig`, {recursive:true});
r.parts.forEach((p,i)=>fs.writeFileSync(`${outdir}/orig/p${i+1}.stl`, Buffer.from(K.meshToSTL(p.original))));
fs.writeFileSync(`${outdir}/orig/holes.json`, JSON.stringify(r.holes));
