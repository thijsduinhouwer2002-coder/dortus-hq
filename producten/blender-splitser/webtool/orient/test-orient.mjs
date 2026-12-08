// Node test voor dortus.com/tools/orient/ (tak webtool-orient van repo dortus).
// Draai: DORTUS=/pad/naar/dortus MF=/pad/naar/manifold-3d/manifold.js node test-orient.mjs
import fs from "fs";
const D = process.env.DORTUS;
const { parseSTL } = await import(D + "/tools/split/knip.js");
const O = await import(D + "/tools/orient/richt.js");
const w = await (await import(process.env.MF)).default(); w.setup();
let fout = 0;
const yes = (c, wat) => { if (!c) fout++; console.log(c ? "GOED" : "FOUT", wat); };
const hullOf = (t) => {
  const p = []; for (let i = 0; i < t.length; i += 3) p.push([t[i], t[i + 1], t[i + 2]]);
  const h = w.Manifold.hull(p).getMesh(), hv = new Float32Array((h.vertProperties.length / h.numProp) * 3);
  for (let i = 0; i < hv.length; i++) hv[i] = h.vertProperties[Math.floor(i / 3) * h.numProp + (i % 3)];
  return { verts: hv, tris: h.triVerts };
};
const vol = (t) => { let v = 0; for (let i = 0; i < t.length; i += 9) v += (t[i] * (t[i + 4] * t[i + 8] - t[i + 5] * t[i + 7]) - t[i + 1] * (t[i + 3] * t[i + 8] - t[i + 5] * t[i + 6]) + t[i + 2] * (t[i + 3] * t[i + 7] - t[i + 4] * t[i + 6])) / 6; return v; };
const read = (f) => { const b = fs.readFileSync(f); const r = parseSTL(b.buffer.slice(b.byteOffset, b.byteOffset + b.length)); return r.tris || r; };

// 1. T-beugel: nu verkeerd om (armen hangen over), beste kant = dwarsbalk op het bed
const t = read(D + "/tools/orient/example-t-bracket.stl");
const list = O.rank(t, hullOf(t), 45);
const now = list.find((c) => c.now), best = list[0];
console.log("nu: overhang", now.overhang.toFixed(0), "contact", now.contact.toFixed(0), "hoogte", now.height.toFixed(1));
console.log("beste: overhang", best.overhang.toFixed(0), "contact", best.contact.toFixed(0), "hoogte", best.height.toFixed(1), "richting", best.dir && best.dir.map((x) => x.toFixed(2)));
yes(now.overhang > 700, "zoals geladen hangen de armen over (2 x 24 x 16 = 768 mm2)");
yes(best.overhang < now.overhang / 4, "beste kant heeft veel minder overhang");
yes(!best.now, "beste kant is niet de stand van nu");
const out = O.placeOnBed(t, best.R);
const s = O.size(out);
let mn = Infinity; for (let i = 2; i < out.length; i += 3) mn = Math.min(mn, out[i]);
yes(Math.abs(mn) < 1e-4, "gedraaid model staat op z = 0");
yes(Math.abs(vol(out) - vol(t)) < 1e-3 * vol(t), `volume gelijk (${vol(t).toFixed(1)} -> ${vol(out).toFixed(1)} mm3)`);
yes(vol(out) > 0, "niet binnenstebuiten (volume positief)");
yes(Math.abs(O.measure(out, [[1,0,0],[0,1,0],[0,0,1]], 45).overhang - best.overhang) < 0.5, "meting op de download klopt met de lijst");
fs.writeFileSync("uit_t_beste.stl", Buffer.from(O.trisToSTL(out)));
console.log("maat na draaien", s.map((v) => v.toFixed(1)).join(" x "));

// 2. kubus: geen overhang op welke kant dan ook, stand van nu blijft eerste of gelijk
const cube = w.Manifold.cube([20, 30, 10]); const cm = cube.getMesh(); const ct = new Float32Array(cm.triVerts.length * 3);
for (let i = 0; i < cm.triVerts.length; i++) for (let k = 0; k < 3; k++) ct[i * 3 + k] = cm.vertProperties[cm.triVerts[i] * cm.numProp + k];
const cl = O.rank(ct, hullOf(ct), 45);
yes(cl[0].overhang < 0.01, "kubus: beste kant zonder overhang");
yes(Math.abs(cl[0].contact - 600) < 1, `kubus: grootste vlak op het bed (contact ${cl[0].contact.toFixed(0)} mm2)`);
yes(Math.abs(cl[0].height - 10) < 1e-3, "kubus: laagste stand eerst bij gelijke overhang");

// 3. drempel: los vlak boven het bed, normaal 60 graden van recht omlaag (nz = -0.5)
// bij de 45-graden-regel geen support (grens nz < -0.707), bij een strenge 20-graden-regel wel (grens -0.342)
const c60 = Math.cos(Math.PI / 3), s60 = Math.sin(Math.PI / 3);
// driehoek in het vlak met normaal (s60, 0, -c60), op hoogte 10; plus een plat vloerdriehoekje op z = 0
const tri = (p, q, r) => [...p, ...q, ...r];
const e1 = [0, 1, 0], e2 = [c60, 0, s60]; // twee richtingen in het vlak; e1 x e2 = (s60, 0, -c60)
const P = (a, b) => [a * e1[0] + b * e2[0], 10 + a * e1[1] + b * e2[1], 10 + a * e1[2] + b * e2[2]];
const soup = new Float32Array([...tri(P(0, 0), P(10, 0), P(0, 10)), ...tri([0, 0, 0], [0, 5, 0], [5, 0, 0])]);
const a45 = O.measure(soup, [[1,0,0],[0,1,0],[0,0,1]], 45).overhang, a20 = O.measure(soup, [[1,0,0],[0,1,0],[0,0,1]], 20).overhang;
console.log("vlak 60 graden overhang bij 45:", a45.toFixed(1), "bij 20:", a20.toFixed(1));
yes(a45 === 0, "45-graden-regel: vlak dat 60 graden van omlaag staat hoeft geen support");
yes(Math.abs(a20 - 50 * c60) < 0.01, "20-graden-regel: wel, met oppervlak van onderen gezien (50 x 0,5 = 25 mm2)");

console.log(fout ? `${fout} FOUT` : "ALLES GOED");
process.exit(fout ? 1 : 0);
