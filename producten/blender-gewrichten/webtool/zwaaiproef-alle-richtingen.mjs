import Module from "manifold-3d";
import fs from "fs";
import { makeJoint, toManifold, parseSTL, meshToSTL } from "./gewricht.mjs";
const w = await Module(); w.setup();
const file=process.argv[2], dir=process.argv[3]||"+Z", h=+process.argv[4];
const b=fs.readFileSync(file); const model=toManifold(w, parseSTL(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength)));
for (const swing of [20,25,30]) {
  const r = makeJoint(w, model, { dir, height:h, diameter:0, clearance:0.2, swing });
  const [cx,cy,cz]=r.centre;
  let worst=0; const res=[];
  for (const ang of [0,5,10,15,20,25,30,swing]) if (ang<=swing) for (const ax of [[1,0,0],[0,1,0],[-1,0,0],[0,-1,0],[0.707,0.707,0],[-0.707,0.707,0]]) {
    const rot=[ang*ax[0],ang*ax[1],0];
    const a=r.ballPart.translate([-cx,-cy,-cz]).rotate(rot).translate([cx,cy,cz]);
    const ov=a.intersect(r.socketPart).volume(); worst=Math.max(worst,ov);
  }
  const over=r.ballPart.translate([-cx,-cy,-cz]).rotate([swing+8,0,0]).translate([cx,cy,cz]).intersect(r.socketPart).volume();
  console.log(file.split('/').pop(),dir,"swing",swing,"d",r.diameter,"top",r.sizes.top.toFixed(2),"worst overlap 0..swing",worst.toFixed(4),"at swing+8:",over.toFixed(2),"genus",r.ballPart.genus(),r.socketPart.genus(),"vol",r.ballPart.volume().toFixed(0),r.socketPart.volume().toFixed(0), r.notes.join(" "));
  if (swing===30){fs.writeFileSync(`${process.argv[5]||'.'}/ball.stl`,Buffer.from(meshToSTL(r.ballPart)));fs.writeFileSync(`${process.argv[5]||'.'}/socket.stl`,Buffer.from(meshToSTL(r.socketPart)));}
}
