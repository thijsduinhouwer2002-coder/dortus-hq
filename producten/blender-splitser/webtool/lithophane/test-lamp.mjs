// Node test for the lamp shape in dortus/tools/lithophane/litho.js (tak webtool-litho-lamp): writes STLs for trimesh (lamp_check.py).
import { thicknessMap, gridFor, buildLamp, extents, trisToSTL, signedVolume } from "/home/claude/dortus/tools/lithophane/litho.js";
import { writeFileSync } from "fs";
const out = process.argv[2] || ".";
const gray = (cols, rows) => { const g = new Float32Array(cols * rows); for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) g[j * cols + i] = 0.5 + 0.5 * Math.sin(i / 7) * Math.cos(j / 5); return g; };
let ok = true;
for (const c of [
  { name: "lamp60", hoogte: 100, d: 60, thin: 0.8, thick: 3, frame: 3 },
  { name: "lamp40-frame0", hoogte: 80, d: 40, thin: 0.8, thick: 3, frame: 0 },
  { name: "lamp-hoog", hoogte: 250, d: 150, thin: 0.6, thick: 2.4, frame: 2 },
  { name: "lamp-klein", hoogte: 30, d: 30, thin: 0.8, thick: 3, frame: 3 },
]) {
  const circ = Math.PI * c.d;
  // zoals de pagina: raster in de vorm van de buis (omtrek x hoogte min 2 mm vloer), foto bijgesneden
  const g = gridFor(circ, c.hoogte - 2, circ);
  const t = thicknessMap(gray(g.cols, g.rows), g.cols, g.rows, { ...c, pixel: g.pixel, sides: false });
  const m = buildLamp(t, g.cols, g.rows, { pixel: g.pixel, rIn: c.d / 2, floor: 2 });
  const e = extents(m);
  writeFileSync(`${out}/${c.name}.stl`, Buffer.from(trisToSTL(m)));
  const hWant = 2 + g.heightMm;
  // hoogte moet de gekozen hoogte zijn (op een rasterstap na) en de lamp moet op een bed van 256 mm passen (keurder 9 dec, Moet 1)
  if (Math.abs(hWant - c.hoogte) > g.pixel || Math.max(...e.size) > 256) { ok = false; console.log("  FOUT hoogte of te groot"); }
  console.log(c.name, g.cols, "x", g.rows, "size", e.size.map((v) => v.toFixed(2)).join(" x "), "hoogte verwacht", hWant.toFixed(2), "vol", (signedVolume(m) / 1000).toFixed(2), "cm3", "MB", ((84 + m.length / 9 * 50) / 1e6).toFixed(1));
  if (Math.abs(e.size[2] - hWant) > 1e-3 || e.min[2] !== 0 || Math.max(g.cols, g.rows) > 400) { ok = false; console.log("  FOUT maat"); }
}
console.log(ok ? "ALLES GOED" : "FOUT");
