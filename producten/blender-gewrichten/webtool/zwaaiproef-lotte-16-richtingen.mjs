import Module from "manifold-3d";
import fs from "fs";
import { makeJoint, toManifold, parseSTL, meshToSTL, rotTo, range } from "./gewricht.mjs";
const w = await Module(); w.setup(); const { Manifold } = w;
// Rodrigues rotation about axis k through point c, as column-major 4x4
function rot(k, deg, c) {
  const t = deg * Math.PI / 180, C = Math.cos(t), S = Math.sin(t), V = 1 - C; const [x, y, z] = k;
  const R = [C + x*x*V, x*y*V - z*S, x*z*V + y*S, y*x*V + z*S, C + y*y*V, y*z*V - x*S, z*x*V - y*S, z*y*V + x*S, C + z*z*V];
  const tx = c[0] - (R[0]*c[0] + R[1]*c[1] + R[2]*c[2]), ty = c[1] - (R[3]*c[0] + R[4]*c[1] + R[5]*c[2]), tz = c[2] - (R[6]*c[0] + R[7]*c[1] + R[8]*c[2]);
  return [R[0], R[3], R[6], 0, R[1], R[4], R[7], 0, R[2], R[5], R[8], 0, tx, ty, tz, 1];
}
const cases = [];
const arm = fs.readFileSync("tools/joint/example-arm.stl");
const armM = toManifold(w, parseSTL(arm.buffer.slice(arm.byteOffset, arm.byteOffset + arm.byteLength)));
cases.push(["arm", armM]);
cases.push(["cilinder r9 x80", Manifold.cylinder(80, 9, 9, 64)]);
cases.push(["kegel r12-r6 x70", Manifold.cylinder(70, 12, 6, 64)]);
cases.push(["balk 20x14x60 op X", Manifold.cube([60, 20, 14], true)]);
for (const [name, model] of cases) for (const dir of ["+Z", "-Z", "+X"]) {
  let lo, hi; try { [lo, hi] = range(model, dir); } catch (e) { continue; }
  const bbz = model.transform([...rotTo(dir)].length ? [1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1] : 0);
  for (const swing of [20, 30]) {
    for (const frac of [0.5]) {
      const R = rotTo(dir); const n = [R[6], R[7], R[8]];
      // height in rotated frame: use range from tool
      const h = lo + (hi - lo) * frac;
      let r; try { r = makeJoint(w, model, { dir, height: h, diameter: 0, clearance: 0.2, swing }); } catch (e) { console.log(name, dir, swing, "FOUT:", e.message); continue; }
      const c = r.centre; const u = [R[0], R[1], R[2]], v = [R[3], R[4], R[5]];
      let worst = 0, worstAt = "";
      for (let ang = 2; ang <= swing; ang += 2) for (let k = 0; k < 16; k++) {
        const p = k * Math.PI / 8; const ax = [0,1,2].map(i => Math.cos(p) * u[i] + Math.sin(p) * v[i]);
        const ov = r.ballPart.transform(rot(ax, ang, c)).intersect(r.socketPart).volume();
        if (ov > worst) { worst = ov; worstAt = `${ang}deg az${k*22.5}`; }
      }
      const twist = r.ballPart.transform(rot(n, 90, c)).intersect(r.socketPart).volume();
      const past = [swing + 4, swing + 10].map(a => r.ballPart.transform(rot(u, a, c)).intersect(r.socketPart).volume().toFixed(2));
      // pull ball out along axis (ball side is above the cut, i.e. +n)
      const pull = [0.3, 0.6, 1.0].map(d => r.ballPart.translate(n.map(x => x * d)).intersect(r.socketPart).volume().toFixed(3));
      const vb = r.ballPart.volume(), vs = r.socketPart.volume(), v0 = model.volume();
      console.log(`${name} ${dir} stand ${swing}: d=${r.diameter} overlap 2..${swing} max ${worst.toFixed(4)} ${worstAt} | draai90 ${twist.toFixed(4)} | voorbij +4/+10: ${past} | trek 0.3/0.6/1.0: ${pull} | genus ${r.ballPart.genus()},${r.socketPart.genus()} delen ${r.ballPart.decompose().length},${r.socketPart.decompose().length} | vol model ${v0.toFixed(0)} kogel ${vb.toFixed(0)} kom ${vs.toFixed(0)} weg ${(v0-vb-vs).toFixed(0)} | ${r.notes.join(" ")}`);
      if (name === "arm" && dir === "+Z" && swing === 30) { fs.writeFileSync("arm_ball.stl", Buffer.from(meshToSTL(r.ballPart))); fs.writeFileSync("arm_socket.stl", Buffer.from(meshToSTL(r.socketPart))); }
    }
  }
}
