// Node test for dortus.com/tools/repair/ (tak webtool-repair van repo dortus).
// Draai: DORTUS=/pad/naar/dortus MF=/pad/naar/node_modules/manifold-3d/manifold.js OUT=/tmp node test-repair.mjs
// Maakt het voorbeeldzwaard kapot (15 driehoeken weg, elke 41e omgedraaid, elke 500e dubbel), repareert het,
// checkt met manifold-3d en schrijft STL's naar OUT voor trimesh.
// BEELDJE=pad.stl: een rechtop staand beeldje op een voet moet rechtop blijven (kept true, Z gelijk), moet 1 Lotte #1189.
// THOUDING=pad.stl (proef/t-houding.stl, maak met maak-t-houding.mjs): rechtop, op zijn rug en 0,5 graad scheef moeten
// alle drie op de voet eindigen (zelfde contact als rechtop), kan 3 Daan #1196.
import fs from "fs";
const D = process.env.DORTUS, OUT = process.env.OUT || ".";
const { parseSTL } = await import(D + "/tools/split/knip.js");
const { repair, flatRotation, placeOnBed, contactArea } = await import(D + "/tools/repair/herstel.js");
const { trisToSTL, extents } = await import(D + "/tools/scale/schaal.js");
const wasm = await (await import(process.env.MF)).default(); wasm.setup();
function check(tris, label) {
  const r = repair(tris);
  const mesh = new wasm.Mesh({ numProp: 3, vertProperties: new Float32Array(r.tris), triVerts: Uint32Array.from({ length: r.tris.length / 3 }, (_, i) => i) });
  mesh.merge();
  const m = new wasm.Manifold(mesh);
  const h = m.hull().getMesh();
  const hv = new Float32Array((h.vertProperties.length / h.numProp) * 3);
  for (let i = 0; i < hv.length; i++) hv[i] = h.vertProperties[Math.floor(i / 3) * h.numProp + (i % 3)];
  const fi = flatRotation(r.tris, { verts: hv, tris: h.triVerts });
  const placed = placeOnBed(r.tris, fi.R);
  console.log(label, JSON.stringify(r.report), "status", m.status(), "vol", m.volume().toFixed(1), "placed", extents(placed).size.map((v) => v.toFixed(2)).join("x"), "contact", contactArea(placed).toFixed(1), "kept", fi.kept);
  fs.writeFileSync(`${OUT}/${label}.stl`, Buffer.from(trisToSTL(placed)));
}
const lees = (f) => parseSTL(new Uint8Array(fs.readFileSync(f)).buffer); // niet .buffer van een Buffer: kleine bestanden zitten in een gedeelde pool
if (process.env.BEELDJE) check(lees(process.env.BEELDJE), "beeldje");
const s = lees(D + "/tools/split/example-sword.stl");
check(s, "heel");
const br = [];
for (let t = 0; t < s.length / 9; t++) {
  if (t % 97 === 5 && t < 15 * 97) continue;
  const p = s.slice(t * 9, t * 9 + 9);
  if (t % 41 === 3) br.push(...p.slice(6, 9), ...p.slice(3, 6), ...p.slice(0, 3)); else br.push(...p);
  if (t % 500 === 7) br.push(...p);
}
check(new Float32Array(br), "kapot");
const quad = (a, b, c, d) => [...a, ...b, ...c, ...a, ...c, ...d];
check(new Float32Array([...quad([0,0,0],[0,20,0],[10,20,0],[10,0,0]), ...quad([0,0,0],[10,0,0],[10,0,30],[0,0,30]), ...quad([10,0,0],[10,20,0],[10,20,30],[10,0,30]), ...quad([10,20,0],[0,20,0],[0,20,30],[10,20,30]), ...quad([0,20,0],[0,0,0],[0,0,30],[0,20,30])]), "open-doos");

if (process.env.THOUDING) {
  const rot = (t, ax, deg) => { const a = deg * Math.PI / 180, c = Math.cos(a), si = Math.sin(a), o = new Float32Array(t.length);
    for (let i = 0; i < t.length; i += 3) { const x = t[i], y = t[i + 1], z = t[i + 2];
      if (ax === "x") { o[i] = x; o[i + 1] = c * y - si * z; o[i + 2] = si * y + c * z; } else { o[i] = c * x + si * z; o[i + 1] = y; o[i + 2] = -si * x + c * z; } }
    return o; };
  const t0 = lees(process.env.THOUDING);
  check(t0, "t-rechtop"); check(rot(t0, "x", -90), "t-rug"); check(rot(t0, "y", 0.5), "t-scheef");
}
