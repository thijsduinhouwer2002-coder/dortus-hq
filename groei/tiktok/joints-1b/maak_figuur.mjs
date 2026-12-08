// Eigen ledenpop van Dortus (CC0), met code gemaakt: 120 mm hoog, Z omhoog, armen iets uit (A-houding),
// zodat een snede op de nek alleen de nek raakt. Uitvoer: figuur.stl (dicht, één stuk).
import Module from 'manifold-3d';
import fs from 'fs';
const w = await Module(); w.setup();
const { Manifold } = w;
const bol = (r, [x, y, z], s = [1, 1, 1]) => Manifold.sphere(r, 64).scale(s).translate([x, y, z]);
const staaf = (a, b, ra, rb = ra) => Manifold.hull([bol(ra, a), bol(rb, b)]);
const delen = [
  bol(11, [0, 0, 108], [1, 0.95, 1.18]),          // hoofd
  staaf([0, 0, 84], [0, 0, 100], 7),               // nek
  bol(1, [0, 0, 70], [18, 11, 18]),                // borst
  staaf([0, 0, 62], [0, 0, 50], 13, 14),           // buik en heup
  bol(6.5, [-17, 0, 81]), bol(6.5, [17, 0, 81]),   // schouders
  staaf([-17, 0, 81], [-26, 0, 60], 5.5, 5),       // bovenarmen
  staaf([17, 0, 81], [26, 0, 60], 5.5, 5),
  staaf([-26, 0, 60], [-31, 2, 40], 5, 4.5),       // onderarmen
  staaf([26, 0, 60], [31, 2, 40], 5, 4.5),
  bol(5.5, [-32, 2, 36], [1, 0.8, 1.2]), bol(5.5, [32, 2, 36], [1, 0.8, 1.2]), // handen
  staaf([-8, 0, 46], [-9, 0, 26], 7.5, 6.5),       // bovenbenen
  staaf([8, 0, 46], [9, 0, 26], 7.5, 6.5),
  staaf([-9, 0, 26], [-10, 0, 8], 6.5, 5),         // onderbenen
  staaf([9, 0, 26], [10, 0, 8], 6.5, 5),
  staaf([-10, -2, 4], [-10, 8, 4], 5),             // voeten
  staaf([10, -2, 4], [10, 8, 4], 5),
];
let fig = delen.reduce((a, b) => a.add(b));
fig = fig.translate([0, 0, -fig.boundingBox().min[2]]);
const m = fig.getMesh(); const n = m.numTri;
const buf = Buffer.alloc(84 + n * 50); buf.writeUInt32LE(n, 80);
for (let t = 0; t < n; t++) {
  const o = 84 + t * 50;
  for (let k = 0; k < 3; k++) { const v = m.triVerts[t * 3 + k]; for (let c = 0; c < 3; c++) buf.writeFloatLE(m.vertProperties[v * m.numProp + c], o + 12 + k * 12 + c * 4); }
}
fs.writeFileSync('figuur.stl', buf);
const bb = fig.boundingBox();
console.log('driehoeken', n, 'maat', [0, 1, 2].map(k => (bb.max[k] - bb.min[k]).toFixed(1)).join(' x '), 'genus', fig.genus(), 'status', fig.status());
