// Node test for dortus.com/tools/fit/ (tak webtool-fit van repo dortus).
// Draai: DORTUS=/pad/naar/dortus MF=/pad/naar/node_modules/manifold-3d/manifold.js node test-fit.mjs
// Checkt: past/gedraaid/te groot met de hand nagerekend op dozen, delen gelijk aan splitModel van de knipper,
// voorbeeldzwaard op schaal 1 en 3 voor alle printers, open doos geeft de melding, inch-hint.
import fs from "fs";
const D = process.env.DORTUS;
const { parseSTL, toManifold, splitModel, PRINTERS } = await import(D + "/tools/split/knip.js");
const { fitStatus, partsFor, unitHint } = await import(D + "/tools/fit/fit.js");
const { extents } = await import(D + "/tools/scale/schaal.js");
const wasm = await (await import(process.env.MF)).default(); wasm.setup();
let fout = 0;
const eq = (a, b, wat) => { const ok = JSON.stringify(a) === JSON.stringify(b); if (!ok) fout++; console.log(ok ? "GOED" : "FOUT", wat, JSON.stringify(a), ok ? "" : "verwacht " + JSON.stringify(b)); };
// A1 is 256 x 256 x 256: bruikbaar 252 x 252 x 254 (2 mm rand, boven 1 keer)
eq(fitStatus([250, 100, 100], [256, 256, 256]), "fits", "250x100x100 op A1");
eq(fitStatus([100, 100, 253], [256, 256, 256]), "fits", "100x100x253 op A1 (boven 254)");
eq(fitStatus([100, 100, 255], [256, 256, 256]), "split", "100x100x255 op A1 (alle kanten max 254)");
eq(fitStatus([240, 100, 100], [250, 210, 220]), "fits", "240x100x100 op MK4");
eq(fitStatus([100, 240, 100], [250, 210, 220]), "turned", "100x240x100 op MK4 (draaien)");
eq(fitStatus([300, 100, 100], [256, 256, 256]), "split", "300x100x100 op A1");
eq(unitHint([4, 2, 1]), "small", "4 mm: inch-hint"); eq(unitHint([5000, 10, 10]), "huge", "5 m: hint"); eq(unitHint([120, 30, 10]), null, "120 mm: geen hint");
// doos 400 x 100 x 100 op A1: 2 delen
const doos = wasm.Manifold.cube([400, 100, 100]);
eq((await partsFor(wasm, doos, [256, 256, 256])).parts, 2, "doos 400x100x100 op A1 delen");
eq((await partsFor(wasm, doos, [180, 180, 180])).parts, 3, "doos 400x100x100 op A1 mini delen");
// zwaard
const s = parseSTL(new Uint8Array(fs.readFileSync(D + "/tools/split/example-sword.stl")).buffer);
for (const f of [1, 3]) {
  const t = s.map((v) => v * f);
  const size = extents(t).size;
  const m = toManifold(wasm, t);
  console.log(`zwaard x${f}`, size.map((v) => v.toFixed(1)).join(" x "), "mm");
  for (const [k, , bed] of PRINTERS) {
    const st = fitStatus(size, bed);
    if (st !== "split") { console.log("  ", k, st); continue; }
    const a = await partsFor(wasm, m, bed);
    const b = await splitModel(wasm, m, bed, {}); // de knipper zelf
    eq([a.parts, a.pins], [b.parts.length, b.pinCount], `  ${k} delen en pinnen gelijk aan de knipper`);
  }
}
// open doos: toManifold gooit, de pagina toont dan 'close the model first'
const quad = (a, b, c, d) => [...a, ...b, ...c, ...a, ...c, ...d];
let open = false;
try { toManifold(wasm, new Float32Array([...quad([0,0,0],[0,20,0],[10,20,0],[10,0,0]), ...quad([0,0,0],[10,0,0],[10,0,30],[0,0,30])])); } catch (e) { open = /not watertight/.test(e.message); }
eq(open, true, "open model geeft 'not watertight'");
console.log(fout ? `${fout} FOUT` : "ALLES GOED");
process.exit(fout ? 1 : 0);
