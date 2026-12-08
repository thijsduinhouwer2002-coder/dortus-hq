// Node test voor dortus.com/tools/text/ (tak webtool-text van repo dortus).
// Draai: DORTUS=/pad/dortus MF=/pad/node_modules/manifold-3d/manifold.js OT=/pad/node_modules/opentype.js/dist/opentype.module.js node test-text.mjs
// Checkt: reliëf voegt toe, graveren haalt weg (zelfde lettervolume), maat groeit precies met de hoogte,
// letters leesbaar op alle zes kanten (een L heeft zijn zwaartepunt links onder), uitkomst dicht; schrijft uit_*.stl.
import fs from "fs";
const D = process.env.DORTUS;
const T = await import(D + "/tools/text/tekst.js");
const opentype = (await import(process.env.OT)).default;
const wasm = await (await import(process.env.MF)).default(); wasm.setup();
const font = opentype.parse(fs.readFileSync(D + "/tools/text/Poppins-Bold.ttf").buffer);
let fout = 0;
const yes = (c, wat) => { if (!c) fout++; console.log(c ? "GOED" : "FOUT", wat); };
const near = (a, b, tol, wat) => yes(Math.abs(a - b) <= tol, `${wat} ${(+a).toFixed(3)} (verwacht ${b} +-${tol})`);
const centroid = (m) => { const t = T.manifoldToTris(m); let V = 0, c = [0, 0, 0];
  for (let i = 0; i < t.length; i += 9) { const v = (t[i] * (t[i + 4] * t[i + 8] - t[i + 5] * t[i + 7]) - t[i + 1] * (t[i + 3] * t[i + 8] - t[i + 5] * t[i + 6]) + t[i + 2] * (t[i + 3] * t[i + 7] - t[i + 4] * t[i + 6])) / 6;
    V += v; for (let k = 0; k < 3; k++) c[k] += v * (t[i + k] + t[i + 3 + k] + t[i + 6 + k]) / 4; }
  return c.map((x) => x / V); };
// 1. naamplaatje: reliëf en graveren
const tag = T.exampleTag(wasm), ttag = T.manifoldToTris(tag);
const up = T.addText(wasm, tag, ttag, font, "MAX", { face: "top", mode: "raise", height: 10, depth: 1 });
const dn = T.addText(wasm, tag, ttag, font, "MAX", { face: "top", mode: "engrave", height: 10, depth: 1 });
yes(up.after > up.before, `plaatje reliëf: volume omhoog ${up.before.toFixed(1)} -> ${up.after.toFixed(1)}`);
yes(dn.after < dn.before, `plaatje graveren: volume omlaag ${dn.before.toFixed(1)} -> ${dn.after.toFixed(1)}`);
near(up.after - up.before, dn.before - dn.after, 0.5, "reliëf erbij = graveren eraf (mm3)");
near(up.size[2], 4, 0.001, "plaatje reliëf: hoogte 3 + 1");
near(up.textHeight, 10, 0.05, "hoofdletters 10 mm hoog");
yes(up.parts === 1 && dn.parts === 1, "plaatje: één deel");
fs.writeFileSync("uit_tag_reliëf.stl", Buffer.from(T.trisToSTL(T.manifoldToTris(up.out))));
fs.writeFileSync("uit_tag_graveren.stl", Buffer.from(T.trisToSTL(T.manifoldToTris(dn.out))));
// 2. kubus 30 mm, een L op elke kant: leesbaar van buitenaf
const cube = wasm.Manifold.cube([30, 30, 30], true), tc = T.manifoldToTris(cube);
for (const [k, f] of Object.entries(T.FACES)) {
  const r = T.addText(wasm, cube, tc, font, "L", { face: k, mode: "raise", height: 16, depth: 2 });
  const extra = r.out.subtract(cube), c = centroid(extra);
  const dot = (a) => a[0] * c[0] + a[1] * c[1] + a[2] * c[2];
  yes(dot(f.right) < -0.5 && dot(f.up) < -0.5 && dot(f.out) > 15, `kubus ${k}: L leesbaar (rechts ${dot(f.right).toFixed(1)}, op ${dot(f.up).toFixed(1)}, uit ${dot(f.out).toFixed(1)})`);
  near(Math.max(...r.size), 32, 0.001, `kubus ${k}: 2 mm erbij aan die kant`);
  const g = T.addText(wasm, cube, tc, font, "L", { face: k, mode: "engrave", height: 16, depth: 2 });
  near(g.before - g.after, r.after - r.before, 0.5, `kubus ${k}: graveren haalt hetzelfde weg`);
  fs.writeFileSync(`uit_kubus_${k}.stl`, Buffer.from(T.trisToSTL(T.manifoldToTris(r.out))));
  extra.delete(); r.out.delete(); g.out.delete();
}
// 3. bol: oneven plek wordt gemeld, letters naast het model worden geteld
const ball = wasm.Manifold.sphere(20, 96), tb = T.manifoldToTris(ball);
const b = T.addText(wasm, ball, tb, font, "HI", { face: "front", mode: "engrave", height: 8, depth: 1 });
yes(b.spread > 0.3 && b.spread < 3, `bol: oneffen plek gemeld (${b.spread.toFixed(2)} mm)`);
const miss = T.addText(wasm, tag, ttag, font, "MAX", { face: "top", mode: "raise", height: 10, depth: 1, dx: 40 });
yes(miss.miss > 0, `plaatje: letters over de rand geteld (${miss.miss} van ${miss.rays})`);
fs.writeFileSync("uit_bol_graveren.stl", Buffer.from(T.trisToSTL(T.manifoldToTris(b.out))));
console.log(fout ? `${fout} FOUT` : "ALLES GOED");
process.exit(fout ? 1 : 0);
