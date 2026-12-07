import Module from 'manifold-3d';
const K = await import(process.env.KNIP || '/home/claude/dortus/tools/split/knip.js');
const wasm = await Module(); wasm.setup();
for (const [name, m] of [['staaf 14x14x400', wasm.Manifold.cube([14,14,400], true)], ['plank 60x12x400', wasm.Manifold.cube([60,12,400], true)]]) {
  const r = await K.splitModel(wasm, m, [256,256,256], { magnets: true });
  console.log(name, JSON.stringify({ parts: r.parts.length, joins: r.joins, notes: r.notes }));
}
