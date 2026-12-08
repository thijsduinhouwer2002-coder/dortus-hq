import Module from "manifold-3d";
import fs from "fs";
import { toManifold, parseSTL } from "./gewricht.mjs";
const w = await Module(); w.setup();
const ld=f=>{const b=fs.readFileSync(f);return toManifold(w, parseSTL(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength)));};
const A=ld(process.argv[2]), B=ld(process.argv[3]); const c=process.argv[4].split(',').map(Number);
let worst=0;
for (let ang=0; ang<=30; ang+=2.5) for (let k=0;k<12;k++){ const ph=k*Math.PI/6; const rot=[ang*Math.cos(ph),ang*Math.sin(ph),0];
 worst=Math.max(worst, A.translate(c.map(v=>-v)).rotate(rot).translate(c).intersect(B).volume()); }
const past=[34,38].map(a=>A.translate(c.map(v=>-v)).rotate([a,0,0]).translate(c).intersect(B).volume().toFixed(2));
console.log("browser STL: worst overlap 0..30 deg, 12 directions:",worst.toFixed(4),"mm3; overlap at 34/38 deg:",past.join("/"));
