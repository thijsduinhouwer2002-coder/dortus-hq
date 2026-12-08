// Node test for dortus.com/tools/weight/ (tak webtool-weger van repo dortus).
// Draai: DORTUS=/pad/naar/dortus MF=/pad/naar/node_modules/manifold-3d/manifold.js node test-weight.mjs
// Checkt: kubus met de hand nagerekend, zwaard: measure() gelijk aan Manifold, schil en vulling, meters en kosten.
// Schrijft volumes naar volumes.json zodat trimesh-check.py ze naast trimesh legt.
import fs from "fs";
const D = process.env.DORTUS;
const { parseSTL, toManifold } = await import(D + "/tools/split/knip.js");
const { measure, printedVolume, usage, num } = await import(D + "/tools/weight/weger.js");
const wasm = await (await import(process.env.MF)).default(); wasm.setup();
let fout = 0;
const near = (a, b, tol, wat) => { const ok = Math.abs(a - b) <= tol; if (!ok) fout++; console.log(ok ? "GOED" : "FOUT", wat, +a.toFixed(4), ok ? "" : "verwacht " + b); };

// kubus 20 mm: volume 8000 mm3, oppervlak 2400 mm2
const q = (a, b, c, d) => [...a, ...b, ...c, ...a, ...c, ...d];
const S = 20, P = (x, y, z) => [x * S, y * S, z * S];
const cube = new Float32Array([
  ...q(P(0,0,0), P(0,1,0), P(1,1,0), P(1,0,0)), ...q(P(0,0,1), P(1,0,1), P(1,1,1), P(0,1,1)),
  ...q(P(0,0,0), P(1,0,0), P(1,0,1), P(0,0,1)), ...q(P(0,1,0), P(0,1,1), P(1,1,1), P(1,1,0)),
  ...q(P(0,0,0), P(0,0,1), P(0,1,1), P(0,1,0)), ...q(P(1,0,0), P(1,1,0), P(1,1,1), P(1,0,1)),
]);
const mc = measure(cube);
near(mc.volume, 8000, 1e-6, "kubus volume mm3"); near(mc.area, 2400, 1e-6, "kubus oppervlak mm2");
const m = toManifold(wasm, cube);
near(m.volume(), 8000, 1e-3, "kubus volume Manifold"); near(m.surfaceArea(), 2400, 1e-3, "kubus oppervlak Manifold");
// schil 1,2 mm: 2400*1,2 = 2880, rest 5120 op 15% = 768, samen 3648 (met de hand)
near(printedVolume(8000, 2400, 1.2, 0.15), 3648, 1e-9, "kubus gedrukt 1,2 mm 15%");
near(printedVolume(8000, 2400, 5, 0.15), 8000, 1e-9, "dikke schil nooit meer dan het model");
near(printedVolume(8000, 2400, 1.2, 1), 8000, 1e-9, "100% vulling is massief");
// 8 cm3 PLA 1,24 = 9,92 g; 1,75 mm: 8000 / 2,4053 / 1000 = 3,326 m; 1 kg voor 20: 0,1984
const u = usage(8000, { density: 1.24, diameter: 1.75, spoolGrams: 1000, spoolPrice: 20 });
near(u.grams, 9.92, 1e-9, "gram"); near(u.meters, 8000 / (Math.PI * 0.875 ** 2) / 1000, 1e-9, "meter"); near(u.meters, 3.326, 0.001, "meter afgerond");
near(u.cost, 0.1984, 1e-9, "kosten");
near(usage(2405.28, { density: 1.24, diameter: 1.75, spoolGrams: 1000, spoolPrice: 20 }).grams, 2.98, 0.01, "1 m 1,75 PLA is ongeveer 3 g (FAQ)");
// invoer
near(num("1,27", 0.3, 10, 1.24), 1.27, 0, "komma als punt"); near(num("abc", 0.3, 10, 1.24), 1.24, 0, "abc wordt standaard");
near(num("-1", 0, 100, 15), 15, 0, "-1 wordt standaard"); near(num("", 0, 100, 15), 15, 0, "leeg wordt standaard");

// zwaard: driehoek-formule tegen Manifold
const sword = parseSTL(new Uint8Array(fs.readFileSync(D + "/tools/split/example-sword.stl")).buffer);
const ms = measure(sword);
const sm = toManifold(wasm, sword);
console.log("zwaard measure:", ms.volume.toFixed(1), "mm3, Manifold:", sm.volume().toFixed(1), "mm3");
near(sm.volume() / ms.volume, 1, 0.005, "zwaard Manifold / driehoeken");
fs.writeFileSync(new URL("volumes.json", import.meta.url), JSON.stringify({ kubus: [mc.volume, mc.area], zwaard: [sm.volume(), sm.surfaceArea()] }));
console.log(fout ? `${fout} FOUT` : "alles GOED");
process.exit(fout ? 1 : 0);
