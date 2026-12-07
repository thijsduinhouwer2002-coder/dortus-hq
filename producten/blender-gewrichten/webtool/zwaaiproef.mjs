import Module from "manifold-3d";
import fs from "fs";
import { makeJoint, toManifold, parseSTL, meshToSTL } from "./gewricht.mjs";
const w = await Module(); w.setup(); const {Manifold}=w;
const file=process.argv[2]||"example-arm.stl", h=+(process.argv[3]||46);
const model = toManifold(w, (()=>{const b=fs.readFileSync(file);return parseSTL(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength));})());
for (const swing of [30,20]) {
const r = makeJoint(w, model, { dir:"+Z", height:h, diameter:0, clearance:0.2, swing });
const [cx,cy,cz]=r.centre;
console.log("swing",swing,"d",r.diameter,"width",r.width.toFixed(2),"cz",cz.toFixed(2),"notes",r.notes);
fs.writeFileSync(`ball${swing}.stl`, Buffer.from(meshToSTL(r.ballPart))); fs.writeFileSync(`socket${swing}.stl`, Buffer.from(meshToSTL(r.socketPart)));
for (const ang of [0,2,5,10,20,30]) {
  const a = r.ballPart.translate([-cx,-cy,-cz]).rotate([ang,0,0]).translate([cx,cy,cz]);
  const ov = a.intersect(r.socketPart).volume();
  // overlap of only the ball+neck region vs body
  console.log(`  ${ang} deg overlap ${ov.toFixed(2)} mm3`);
}}
