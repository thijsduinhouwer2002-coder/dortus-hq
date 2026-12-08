// Maakt het voorbeeld voor /tools/orient/: een T-beugel die verkeerd om staat (dwarsbalk boven, armen hangen over).
// Draai: DORTUS=... MF=.../manifold-3d/manifold.js node maak-voorbeeld.mjs
import fs from "fs";
const D = process.env.DORTUS;
const { trisToSTL } = await import(D + "/tools/orient/richt.js");
const w = await (await import(process.env.MF)).default(); w.setup();
const { Manifold } = w;
const stem = Manifold.cube([16, 16, 44]).translate([-8, -8, 0]);
const bar = Manifold.cube([64, 16, 10]).translate([-32, -8, 44]);
const hole = Manifold.cylinder(30, 3.2, 3.2, 32).rotate([90, 0, 0]).translate([22, 15, 49]);
const hole2 = Manifold.cylinder(30, 3.2, 3.2, 32).rotate([90, 0, 0]).translate([-22, 15, 49]);
const m = stem.add(bar).subtract(hole).subtract(hole2);
const mesh = m.getMesh(); const out = new Float32Array(mesh.triVerts.length * 3);
for (let i = 0; i < mesh.triVerts.length; i++) for (let k = 0; k < 3; k++) out[i * 3 + k] = mesh.vertProperties[mesh.triVerts[i] * mesh.numProp + k];
fs.writeFileSync(D + "/tools/orient/example-t-bracket.stl", Buffer.from(trisToSTL(out)));
console.log("volume", m.volume().toFixed(1), "driehoeken", out.length / 9);
