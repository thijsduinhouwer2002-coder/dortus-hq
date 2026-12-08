import Module from "manifold-3d";
import fs from "fs";
import { parseSTL, toManifold } from "./gewricht.mjs";
const w = await Module(); w.setup();
const rd = (f) => { const b = fs.readFileSync(f); return toManifold(w, parseSTL(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength))); };
const box = rd(process.argv[2]); let lid = rd(process.argv[3]);
const Dp = 44, H = 32, L = 14, ya = -3.15, za = 32;
lid = lid.translate([0, -Dp, -(H + L)]).rotate([180, 0, 0]);   // back to the closed position
let worst = 0; const out = [];
for (let a = 0; a <= 180; a += 5) { const v = lid.translate([0, -ya, -za]).rotate([a, 0, 0]).translate([0, ya, za]).intersect(box).volume(); worst = Math.max(worst, v); if (a % 45 === 0) out.push(`${a}:${v.toFixed(4)}`); }
console.log("web STL swing", out.join(" "), "max", worst.toFixed(4));
// lid must sit on the box rim when closed: gap check, lid lowered 0.05 should overlap the rim
console.log("closed, lid 0.05 lower overlaps rim:", lid.translate([0,0,-0.05]).intersect(box).volume().toFixed(2), "mm3");
