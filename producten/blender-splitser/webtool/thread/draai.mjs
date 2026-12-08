// Node test for /tools/thread/: makes every size, writes STLs to out/ and prints key numbers.
import Module from 'manifold-3d';
import fs from 'fs';
const T = await import('/home/claude/dortus/tools/thread/thread.js');
const K = await import('/home/claude/dortus/tools/split/knip.js');
const cases = [
  ...Object.keys(T.SIZES).map((size) => ({ size, length: 20, clearance: 0.2, head: 'hex' })),
  { size: 'M8', length: 40, clearance: 0.05, head: 'none' },
  { size: 'custom', d: 40, p: 3, length: 15, clearance: 0.3, head: 'hex' },
  { size: 'M6', length: 4, clearance: 1, head: 'hex' },
  // rods that came out in two pieces before (keurder 8 dec), and big sizes long enough for the overlap test
  { size: 'M5', length: 20, clearance: 0.2, head: 'none' },
  { size: 'M16', length: 20, clearance: 0.2, head: 'none' },
  { size: 'M8', length: 77, clearance: 0.2, head: 'none' },
  { size: 'M16', length: 150, clearance: 0.2, head: 'none' },
  { size: 'custom', d: 40, p: 3, length: 60, clearance: 0.2, head: 'none' },
  { size: 'M30', length: 4, clearance: 0.2, head: 'none' },
  { size: 'M24', length: 40, clearance: 0.3, head: 'hex' },
  { size: 'M30', length: 45, clearance: 0.2, head: 'hex' },
];
fs.mkdirSync('out', { recursive: true });
let ok = true;
for (const c of cases) {
  const t0 = Date.now();
  // fresh engine per case, like the page does per build (shapes are not freed one by one)
  const wasm = await Module(); wasm.setup();
  const r = T.makeSet(wasm, c); const tag = T.fileTag(r.o) + (r.o.head === 'none' ? '_rod' : '');
  // every fit test nut must keep thread to grip: all clearances between 0 and the cap, yours among them
  const depth = 0.5413 * r.o.p;
  if (r.test.clears.some((v, i) => i && v <= r.test.clears[i - 1]) || r.test.clears.some((v) => v < 0 || v > r.o.maxClear + 1e-9) || r.test.yours < 0 || r.o.maxClear > depth / 2 + 1e-9) { ok = false; console.log('  FOUT speling', r.test.clears, r.o.maxClear); }
  if (r.bolt.isEmpty() || r.bolt.volume() < 1) { ok = false; console.log('  FOUT leeg'); }
  for (const [n, m] of [['bolt', r.bolt], ['nut', r.nut], ['test', r.test.solid], ['hole', r.hole]]) {
    if (m.status() !== 'NoError' && m.status() !== 0) { console.log('status', n, m.status()); ok = false; }
    fs.writeFileSync(`out/${tag}_${n}.stl`, Buffer.from(K.meshToSTL(m)));
  }
  // nut screwed on the bolt at a few heights and turns: overlap must be zero when clearance > 0
  const nutM = r.nut;
  const base = r.o.head === 'hex' ? r.o.k - r.o.p / 2 : 0; // the thread starts half a pitch inside the head
  let maxOv = 0;
  if (r.o.length >= r.o.m + 2 * r.o.p) for (const turn of [0, 0.25, 0.5]) {
    const z = base + r.o.p * (1 + turn); // on the thread: whole pitches plus turn, rotated to match
    const placed = nutM.rotate([0, 0, 360 * turn]).translate([0, 0, base + r.o.p * Math.round((r.o.length - r.o.m) / 2 / r.o.p) + r.o.p * turn]);
    const ov = r.bolt.intersect(placed).volume();
    maxOv = Math.max(maxOv, ov);
  }
  // control: the same nut turned a quarter without moving up must hit the bolt (else this test proves nothing)
  let ctrl = 0;
  if (r.o.length >= r.o.m + 2 * r.o.p) ctrl = r.bolt.intersect(nutM.rotate([0, 0, 90]).translate([0, 0, base + r.o.p * Math.round((r.o.length - r.o.m) / 2 / r.o.p)])).volume();
  if (r.o.length >= r.o.m + 2 * r.o.p && ctrl < 0.01) { ok = false; console.log('  FOUT controle raakt niet'); }
  console.log(tag, `control=${ctrl.toFixed(2)} mm3`, `head=${r.o.head} d=${r.o.d} p=${r.o.p} s=${r.o.s} m=${r.o.m}`, `tris bolt=${r.bolt.numTri()} nut=${r.nut.numTri()}`, `overlap nut/bolt=${maxOv.toFixed(4)} mm3`, `clears=${JSON.stringify(r.test.clears)}`, `${Date.now() - t0} ms`);
  if (r.o.clearance > 0 && maxOv > 0.001) { ok = false; console.log('  FOUT overlap'); }
}
console.log(ok ? 'NODE ALLES GOED' : 'NODE FOUT');
