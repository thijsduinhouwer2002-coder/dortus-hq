// Proef #1042: kopieer tools/joint/gewricht.js (tak webtool-gewricht in dortus) naar gewricht.mjs hiernaast, npm i manifold-3d@3.5.4, node proef_node.mjs; daarna python3 controle_speling.py .
import Module from "manifold-3d";
import fs from "fs";
import { makeJoint, toManifold, parseSTL, meshToSTL } from "./gewricht.mjs";
const w = await Module(); w.setup();
const { Manifold } = w;
// example arm: upper arm 14 mm, elbow, forearm 12 mm, hand; along Z, 90 mm
const seg = 64;
let arm = Manifold.cylinder(42, 7, 6.2, seg).translate([0,0,4])
  .add(Manifold.sphere(7, seg).translate([0,0,4]))
  .add(Manifold.sphere(6.4, seg).translate([0,0,46]))
  .add(Manifold.cylinder(36, 6.2, 5, seg).translate([0,0,46]))
  .add(Manifold.sphere(6.5, seg).scale([1,0.7,1.2]).translate([0,0,84]));
arm = arm.translate([0,0,-arm.boundingBox().min[2]]);
fs.writeFileSync("example-arm.stl", Buffer.from(meshToSTL(arm)));
const tris = parseSTL(fs.readFileSync("example-arm.stl").buffer.slice(0));
const model = toManifold(w, tris);
console.log("arm bbox", model.boundingBox(), "vol", model.volume().toFixed(1));
for (const [dir,h] of [["+Z",46],["-Z",-46],["+X",0]]) {
  try {
    const t0=Date.now();
    const r = makeJoint(w, model, { dir, height: h, diameter: 0, clearance: 0.2 });
    console.log(dir, "d", r.diameter, "width", r.width.toFixed(2), "centre", r.centre.map(v=>v.toFixed(2)), "ms", Date.now()-t0, r.notes, "statusA", r.ballPart.status(), "genusA", r.ballPart.genus(), "genusB", r.socketPart.genus());
    if (dir==="+Z") { fs.writeFileSync("ball.stl", Buffer.from(meshToSTL(r.ballPart))); fs.writeFileSync("socket.stl", Buffer.from(meshToSTL(r.socketPart))); fs.writeFileSync("meta.json", JSON.stringify({centre:r.centre, r:r.sizes.r, s:r.clearance})); }
  } catch(e) { console.log(dir, "ERR", e.message); }
}
