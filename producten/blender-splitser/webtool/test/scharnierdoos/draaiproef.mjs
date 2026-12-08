import Module from "manifold-3d";
import fs from "fs";
const D = await import(process.argv[2]);
const w = await Module(); w.setup();
const cases = [{}, { w: 30, d: 20, h: 15, lid: 6, corner: 0 }, { w: 120, d: 80, h: 50, lid: 20, wall: 3, clearance: 0.5, corner: 8 }];
for (const [i, o] of cases.entries()) {
  const { box, lid, sizes: s } = D.makeBox(w, o);
  console.log(`case ${i}: W ${s.W} D ${s.Dp} H ${s.H}+${s.L} R ${s.R.toFixed(2)} n ${s.n} seg ${s.seg.toFixed(2)} len ${s.len.toFixed(1)} | box gen ${box.genus()} vol ${box.volume().toFixed(0)} lid gen ${lid.genus()}`);
  let worst = 0, line = [];
  for (let a = 0; a <= 180; a += 5) { const v = D.openLid(lid, s, a).intersect(box).volume(); worst = Math.max(worst, v); if (a % 30 === 0 || v > 1e-4) line.push(`${a}:${v.toFixed(4)}`); }
  console.log("  overlap", line.join(" "), "max", worst.toFixed(4));
  fs.writeFileSync(`${process.argv[3]}/box${i}.stl`, Buffer.from(D.meshToSTL(box)));
  fs.writeFileSync(`${process.argv[3]}/lid${i}.stl`, Buffer.from(D.meshToSTL(D.lidForPrint(lid, s))));
}
