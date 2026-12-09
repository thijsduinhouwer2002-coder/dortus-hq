// Node test for dortus/tools/lithophane/litho.js: builds flat and curved meshes, writes STLs for trimesh.
import { thicknessMap, gridFor, adjust, buildMesh, extents, trisToSTL, signedVolume } from "/home/claude/dortus/tools/lithophane/litho.js";
import { writeFileSync } from "fs";
const w = 300, h = 200;
const gray = (cols, rows) => { const g = new Float32Array(cols * rows); for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) g[j * cols + i] = 0.5 + 0.5 * Math.sin(i / 7) * Math.cos(j / 5); return g; };
let ok = true;
for (const c of [
  { name: "flat", shape: "flat", width: 100, thin: 0.8, thick: 3, frame: 3 },
  { name: "curved", shape: "curved", width: 120, arc: 120, thin: 0.8, thick: 3, frame: 2 },
  { name: "curved300", shape: "curved", width: 150, arc: 300, thin: 0.6, thick: 2.4, frame: 0 },
  { name: "small", shape: "flat", width: 20, thin: 0.8, thick: 3, frame: 0, maxCols: 3 },
]) {
  const g = gridFor(w, h, c.width, c.maxCols || 400);
  const t = thicknessMap(gray(g.cols, g.rows), g.cols, g.rows, { ...c, pixel: g.pixel });
  const m = buildMesh(t, g.cols, g.rows, { ...c, pixel: g.pixel });
  const e = extents(m);
  writeFileSync(`/tmp/claude-0/-home-claude/d0112875-1b02-597b-9bf0-36618ff1e737/scratchpad/${c.name}.stl`, Buffer.from(trisToSTL(m)));
  console.log(c.name, g.cols, "x", g.rows, "pixel", g.pixel.toFixed(3), "size", e.size.map((v) => v.toFixed(2)).join(" x "), "vol", (signedVolume(m) / 1000).toFixed(2), "cm3", "tris", m.length / 9);
  if (c.shape === "flat" && (Math.abs(e.size[0] - c.width) > 1e-3 || (c.frame > 0 && Math.abs(e.size[2] - c.thick) > 1e-3))) { ok = false; console.log("  FOUT maat"); }
}
// tall and portrait photos: the longest side stays at most 400 points (keurder 9 dec, Moet 2)
for (const [pw, ph, wmm] of [[1200, 1600, 100], [500, 2000, 100], [500, 2000, 400], [4000, 3000, 100]]) {
  const g = gridFor(pw, ph, wmm);
  const tris = 2 * (g.cols - 1) * (g.rows - 1) + 2 * (g.cols + g.rows) + 4 * (g.cols - 1 + g.rows - 1);
  const good = Math.max(g.cols, g.rows) <= 400 && Math.abs(g.heightMm / wmm - ph / pw) < 0.02;
  console.log(`foto ${pw}x${ph} op ${wmm} mm: raster ${g.cols} x ${g.rows}, ${(g.heightMm).toFixed(1)} mm hoog, ~${(tris * 50 / 1e6).toFixed(1)} MB`, good ? "goed" : "FOUT");
  if (!good) ok = false;
}
const a = adjust(new Float32Array([0, 0.25, 0.5, 1]), 0.2, 2);
if (Math.abs(a[1] - 0.1) > 1e-6 || a[0] !== 0 || a[3] !== 1) { ok = false; console.log("FOUT adjust", a); }
console.log(ok ? "ALLES GOED" : "FOUT");
