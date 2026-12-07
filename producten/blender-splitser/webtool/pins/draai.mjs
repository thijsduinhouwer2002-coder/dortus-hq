import Module from 'manifold-3d';
import fs from 'fs';
const P = await import('/home/claude/dortus/tools/pins/pins.js');
const K = await import('/home/claude/dortus/tools/split/knip.js');
const wasm = await Module(); wasm.setup();
const cases = [
 {shape:'round', d:5, length:12, clearance:0.2, count:4},
 {shape:'d', d:5, length:12, clearance:0.2, count:1},
 {shape:'square', d:8, length:20, clearance:0.15, count:9},
 {shape:'round', d:2, length:4, clearance:0, count:50},
 {shape:'d', d:20, length:60, clearance:1, count:2},
];
fs.mkdirSync('out',{recursive:true});
for (const c of cases) {
  const r = P.makeSet(wasm, c); const tag = P.fileTag(r.o);
  for (const [n,m] of [['pins',r.pins.all],['pin1',r.pins.one],['hole',r.hole],['block',r.block.solid]]) {
    if (m.status && m.status() !== 'NoError' && m.status()!==0) console.log('status', m.status());
    fs.writeFileSync(`out/${tag}_${n}.stl`, Buffer.from(K.meshToSTL(m)));
  }
  console.log(tag, JSON.stringify(r.block.clears), r.block.size.map(v=>v.toFixed(1)).join('x'));
}
