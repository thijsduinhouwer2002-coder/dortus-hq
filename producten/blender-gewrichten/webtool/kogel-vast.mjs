import Module from "manifold-3d";
import fs from "fs";
import { makeJoint, toManifold, parseSTL, rotTo, apply } from "./gewricht.mjs";
const w = await Module(); w.setup(); const {Manifold}=w;
const [file,dir,h]=[process.argv[2],process.argv[3],+process.argv[4]];
const b=fs.readFileSync(file); const model=toManifold(w, parseSTL(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength)));
for (const swing of [20,30]) {
const r = makeJoint(w, model, { dir, height:h, diameter:0, clearance:0.2, swing });
const up = apply([...(()=>{const R=rotTo(dir);return [R[0],R[3],R[6],R[1],R[4],R[7],R[2],R[5],R[8]]})()],[0,0,1]);
// pull a bare ball (radius r) out along the axis: find the first lift where it hits the socket
let hit=null;
for (let d=0.05; d<r.sizes.r*2; d+=0.05){ const s=Manifold.sphere(r.sizes.r,96).translate(r.centre.map((c,i)=>c+up[i]*d)); if (s.intersect(r.socketPart).volume()>1e-4){hit=d;break;} }
console.log(file,dir,"swing",swing,"ball pulled out hits socket after",hit&&hit.toFixed(2),"mm (held if not null), lip opening/r", (r.sizes.op/r.sizes.r).toFixed(2));
}
