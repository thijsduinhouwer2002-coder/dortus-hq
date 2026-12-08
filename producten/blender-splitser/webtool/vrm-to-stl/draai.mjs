// Node-test voor /tools/vrm-to-stl/: zelfde code als de pagina. Gebruik: node draai.mjs <bestand.vrm> <uitmap>
import fs from "node:fs";
const Module = (await import(process.env.MF || "/tmp/nm/node_modules/manifold-3d/manifold.js")).default;
const site = process.env.SITE || "/home/claude/dortus/tools/vrm-to-stl";
const { readVRM, buildTris, makeSolid, solidStep } = await import(site + "/vrm.js");
const { extents, manifoldToTris, trisToSTL } = await import(site + "/vox.js");
const [file, out = "uit"] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const buf = fs.readFileSync(file); const ab = buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.length);
const vrm = readVRM(ab);
console.log("versie", vrm.version, "botten", Object.keys(vrm.bones).length, "delen", vrm.parts.map(p => `${p.name}:${p.tris}${p.on ? "" : "(uit)"}`).join(", "));
const wasm = await Module(); wasm.setup();
let fout = 0;
for (const pose of (process.env.POSE || "rest,down").split(",")) for (const h of (process.env.H || "150,250").split(",").map(Number)) {
  const t0 = Date.now();
  const { tris, moved } = buildTris(vrm, { pose, heightMM: h });
  const e = extents(tris);
  fs.writeFileSync(`${out}/${pose}-${h}-los.stl`, Buffer.from(trisToSTL(tris)));
  const v = solidStep(e.size);
  const m = makeSolid(wasm, tris, v);
  const st = manifoldToTris(m); const es = extents(st);
  fs.writeFileSync(`${out}/${pose}-${h}-dicht.stl`, Buffer.from(trisToSTL(st)));
  // armen omlaag: op schouderhoogte (70 tot 85% van de hoogte) mag niets verder opzij steken dan 15% van de hoogte (goed: 12%)
  // (keurder 8 dec: bij VRM 1.0 bleven vinnen huid en mouw in T-houding staan, tot 30 mm opzij bij 150 mm)
  let schouder = 0;
  for (let i = 0; i < st.length; i += 3) if (st[i + 2] > 0.7 * h && st[i + 2] < 0.85 * h) schouder = Math.max(schouder, Math.abs(st[i]));
  const vinOk = pose !== "down" || schouder < 0.15 * h;
  const ok = Math.abs(e.size[2] - h) < 0.01 && Math.abs(es.size[2] - h) < 2 * v + 0.01 && vinOk;
  if (!ok) fout++;
  console.log(pose, h, "mm: los", e.size.map(x => x.toFixed(1)).join(" x "), "| dicht", es.size.map(x => x.toFixed(1)).join(" x "), "raster", v.toFixed(2), "mm, volume", (m.volume() / 1000).toFixed(1), "cm3, armen", moved.join("+") || "-", "schouder opzij", schouder.toFixed(1), "mm, stukken", m.kept, `${Date.now() - t0} ms`, ok ? "GOED" : "FOUT");
  m.delete();
}
console.log(fout ? "FOUTEN " + fout : "ALLES GOED");
