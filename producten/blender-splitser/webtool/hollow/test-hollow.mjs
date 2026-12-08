// Node test voor dortus.com/tools/hollow/ (tak webtool-hollow van repo dortus).
// Draai: DORTUS=/pad/naar/dortus MF=/pad/naar/node_modules/manifold-3d/manifold.js node test-hollow.mjs
// Checkt: bol en kubus met bekende wand, gaten raken de holte, uitkomst dicht; schrijft uit_*.stl voor trimesh-check.py.
import fs from "fs";
const D = process.env.DORTUS;
const { parseSTL, toManifold } = await import(D + "/tools/split/knip.js");
const H = await import(D + "/tools/hollow/hol.js");
const wasm = await (await import(process.env.MF)).default(); wasm.setup();
const { Manifold } = wasm;
let fout = 0;
const near = (a, b, tol, wat) => { const ok = Math.abs(a - b) <= tol; if (!ok) fout++; console.log(ok ? "GOED" : "FOUT", wat, +(+a).toFixed(3), ok ? "" : "verwacht " + b + " +-" + tol); };
const yes = (c, wat) => { if (!c) fout++; console.log(c ? "GOED" : "FOUT", wat); };
const run = (naam, m, opts) => {
  const tris = H.manifoldToTris(m);
  const t = Date.now();
  const r = H.hollow(wasm, m, tris, opts);
  console.log(`${naam}: ${tris.length / 9} drieh, raster ${r.v.toFixed(3)} mm, ${Date.now() - t} ms, voor ${r.before.toFixed(0)} na ${r.out ? r.after.toFixed(0) : "-"} mm3`);
  return { r, tris };
};
// 1. bol r 20, wand 2: holte is bol r 18
{
  const m = Manifold.sphere(20, 96);
  const { r } = run("bol r20 wand 2 geen gat", m, { wall: 2, holes: 0 });
  const vin = r.inner.volume(), vt = 4 / 3 * Math.PI * 18 ** 3;
  near(Math.cbrt(vin / (4 / 3 * Math.PI)), 18 - r.v / 2, r.v * 0.6, "bol: straal holte (wand tussen 2 en 2 plus raster)");
  near(r.out.decompose().length, 2, 0, "bol zonder gat: 2 schillen (buiten en binnen, dicht)");
  const bb = r.inner.boundingBox();
  near((bb.max[2] - bb.min[2]) / 2, 18 - r.v / 2, r.v * 0.6, "bol: holte hoogte/2");
  fs.writeFileSync("uit_bol_geengat.stl", Buffer.from(H.trisToSTL(H.manifoldToTris(r.out))));
}
// 2. kubus 40, wand 3, 2 gaten 4 mm: gaten van onder naar de holte, één stuk
{
  const m = Manifold.cube([40, 40, 40], false);
  const { r } = run("kubus 40 wand 3, 2 gaten 4", m, { wall: 3, holes: 2, holeD: 4 });
  const bb = r.inner.boundingBox();
  near(bb.min[0], 3 + r.v / 2, r.v * 0.6, "kubus: wand links");
  near(40 - bb.max[2], 3 + r.v / 2, r.v * 0.6, "kubus: wand boven");
  near(bb.min[2], 3 + r.v / 2, r.v * 0.6, "kubus: wand onder");
  yes(r.holes.length === 2, "kubus: 2 gaten");
  near(r.out.decompose().length, 1, 0, "kubus met gat: één stuk (holte open naar buiten)");
  near(r.out.genus(), 1, 0, "kubus 2 gaten: genus 1 (holte via twee gaten verbonden)");
  for (const h of r.holes) { yes(h.z0 < 0 && h.z1 > 3, `gat op ${h.x.toFixed(1)},${h.y.toFixed(1)} van z ${h.z0.toFixed(2)} tot ${h.z1.toFixed(2)}`); }
  const sep = Math.hypot(r.holes[0].x - r.holes[1].x, r.holes[0].y - r.holes[1].y); yes(sep > 8, `gaten uit elkaar: ${sep.toFixed(1)} mm`);
  // verwacht volume: 40^3 - 34^3 holte - 2 gaten door 3 mm bodem
  near(r.after, 40 ** 3 - (34 - r.v) ** 3 - 2 * Math.PI * 4 * 3, 900, "kubus: volume na (raster, gaten)");
  fs.writeFileSync("uit_kubus_2gaten.stl", Buffer.from(H.trisToSTL(H.manifoldToTris(r.out))));
}
// 3. te dikke wand: geen holte
{
  const m = Manifold.cube([10, 10, 10], false);
  const { r } = run("kubus 10 wand 6", m, { wall: 6, holes: 1 });
  yes(r.out === null, "wand dikker dan half model: geen holte, nette melding");
}
// 4. voorbeelden uit de site
for (const f of ["tools/split/example-sword.stl", "tools/joint/example-arm.stl", "tools/hollow/example-bust.stl"]) {
  if (!fs.existsSync(D + "/" + f)) { console.log("(info) geen", f); continue; }
  const buf = fs.readFileSync(D + "/" + f);
  const tr = parseSTL(buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.length)); const tris = tr.tris || tr;
  const m = toManifold(wasm, tris);
  const t = Date.now();
  const r = H.hollow(wasm, m, tris, { wall: 2, holes: 1, holeD: 4 });
  console.log(`${f}: ${tris.length / 9} drieh, raster ${r.v.toFixed(3)}, ${Date.now() - t} ms, voor ${r.before.toFixed(0)} na ${r.out ? r.after.toFixed(0) : "geen holte"}`);
  if (r.out) {
    yes(r.after < r.before, f + ": lichter");
    const nm = f.split("/").pop().replace(".stl", "");
    fs.writeFileSync("uit_" + nm + ".stl", Buffer.from(H.trisToSTL(H.manifoldToTris(r.out))));
    // voor de wandmeting in trimesh-check.py: het origineel en de holte
    fs.writeFileSync("wand_" + nm + "_orig.stl", Buffer.from(H.trisToSTL(tris)));
    fs.writeFileSync("wand_" + nm + "_holte.stl", Buffer.from(H.trisToSTL(H.manifoldToTris(r.inner))));
    fs.writeFileSync("wand_" + nm + "_raster.txt", String(r.v));
  }
}
console.log(fout ? `${fout} FOUT` : "ALLES GOED");
process.exit(fout ? 1 : 0);
