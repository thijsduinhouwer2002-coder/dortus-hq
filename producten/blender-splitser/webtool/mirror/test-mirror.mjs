// Node test voor dortus.com/tools/mirror/ (tak webtool-spiegel van repo dortus).
// Draai: DORTUS=/pad/naar/dortus MF=/pad/naar/node_modules/manifold-3d/manifold.js node test-mirror.mjs
// Checkt: spiegel niet binnenstebuiten (volume met teken blijft positief), maten, links-rechts, half naar heel.
// Schrijft de uitkomsten als STL naar uit_*.stl zodat trimesh-check.py ze nakijkt.
import fs from "fs";
const D = process.env.DORTUS;
const { parseSTL, toManifold } = await import(D + "/tools/split/knip.js");
const S = await import(D + "/tools/mirror/spiegel.js");
const wasm = await (await import(process.env.MF)).default(); wasm.setup();
let fout = 0;
const near = (a, b, tol, wat) => { const ok = Math.abs(a - b) <= tol; if (!ok) fout++; console.log(ok ? "GOED" : "FOUT", wat, +(+a).toFixed(3), ok ? "" : "verwacht " + b); };
const yes = (c, wat) => { if (!c) fout++; console.log(c ? "GOED" : "FOUT", wat); };
const buf = fs.readFileSync(D + "/tools/mirror/example-half-shield.stl");
const half = parseSTL(buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.length));
const tris = half.tris || half;
const v0 = S.signedVolume(tris), e0 = S.extents(tris);
console.log("half schild: volume", v0.toFixed(1), "maat", e0.size.map((v) => v.toFixed(2)).join(" x "));
// zonder hoekwissel zou het volume negatief worden: controle dat de test dat ziet
const naive = new Float32Array(tris); for (let i = 0; i < naive.length; i += 3) naive[i] = -naive[i];
yes(S.signedVolume(naive) < 0, "controle: alleen punten spiegelen geeft binnenstebuiten (negatief volume)");
for (let k = 0; k < 3; k++) {
  const f = S.mirrorInPlace(tris, k), e = S.extents(f);
  near(S.signedVolume(f), v0, 0.5, `spiegel ${S.AXES[k]}: volume gelijk en positief`);
  near(e.min[k], e0.min[k], 1e-3, `spiegel ${S.AXES[k]}: blijft op dezelfde plek (min)`);
  const m = toManifold(wasm, f); near(m.volume(), v0, 0.5, `spiegel ${S.AXES[k]}: Manifold dicht, volume`);
  fs.writeFileSync(`uit_spiegel_${S.AXES[k]}.stl`, Buffer.from(S.trisToSTL(f)));
}
// echt gespiegeld: punt met grootste x komt bij de kleinste
const f0 = S.mirrorInPlace(tris, 0);
yes(Math.abs(f0[0] - (e0.min[0] + e0.max[0] - tris[0])) < 1e-3 && Math.abs(f0[1] - tris[1]) < 1e-6, "spiegel X: eerste punt op x' = min+max-x, y gelijk");
const p = S.mirrorPair(tris, 0, 10), ep = S.extents(p);
near(ep.size[0], 2 * e0.size[0] + 10, 1e-3, "links-rechts X gap 10: breedte 2x + 10");
near(S.signedVolume(p), 2 * v0, 1, "links-rechts: volume 2x");
const mp = toManifold(wasm, p); near(mp.decompose().length, 2, 0, "links-rechts: 2 losse delen");
fs.writeFileSync("uit_links-rechts_X.stl", Buffer.from(S.trisToSTL(p)));
const fs0 = S.flatSide(tris, 0);
yes(fs0.side === "low" && fs0.low > 400, `vlakke kant X gevonden: low ${fs0.low.toFixed(0)} mm2, high ${fs0.high.toFixed(0)}`);
const fsZ = S.flatSide(tris, 2); console.log("vlakke kant Z (info):", fsZ.side, fsZ.low.toFixed(0), fsZ.high.toFixed(0));
const u = toManifold(wasm, S.joinHalf(tris, 0, "low"));
near(u.volume(), 2 * v0, 1, "half naar heel: volume 2x");
near(u.decompose().length, 1, 0, "half naar heel: één stuk");
near(u.genus(), 0, 0, "half naar heel: genus 0 (geen gat)");
const ut = S.manifoldToTris(u), eu = S.extents(ut);
near(eu.size[0], 2 * e0.size[0], 1e-3, "half naar heel: breedte 2x");
near(S.signedVolume(ut), 2 * v0, 1, "half naar heel: volume uit de driehoeken");
fs.writeFileSync("uit_heel_X.stl", Buffer.from(S.trisToSTL(ut)));
// links-rechts langs Z (Lotte #1221 moet 1): kopie naast het origineel op het bed, zelfde onderkant, gap langs X
const pz = S.mirrorPair(tris, 2, 10), ez = S.extents(pz);
near(ez.min[2], e0.min[2], 1e-3, "links-rechts Z: zelfde onderkant (min z)");
near(ez.size[2], e0.size[2], 1e-3, "links-rechts Z: niet erboven (hoogte gelijk)");
near(ez.size[0], 2 * e0.size[0] + 10, 1e-3, "links-rechts Z: naast elkaar langs X met gap 10");
near(S.signedVolume(pz), 2 * v0, 1, "links-rechts Z: volume 2x (niet binnenstebuiten)");
const mpz = toManifold(wasm, pz); near(mpz.decompose().length, 2, 0, "links-rechts Z: 2 losse delen");
fs.writeFileSync("uit_links-rechts_Z.stl", Buffer.from(S.trisToSTL(pz)));
// klein vlak (Lotte #1221 moet 2): echte snijkant geen waarschuwing, klein plat stukje wel
const mh = toManifold(wasm, tris);
const sx = S.smallCut(mh, 0, fs0.low); yes(!sx.small, `half schild X: geen waarschuwing (${fs0.low.toFixed(0)} tegen breedste ${sx.widest.toFixed(0)} mm2)`);
const az = Math.max(fsZ.low, fsZ.high), sz = S.smallCut(mh, 2, az); yes(!sz.small, `half schild Z (plat op bed): geen waarschuwing (${az.toFixed(0)} tegen ${sz.widest.toFixed(0)})`);
// halve bol (r 20), gesneden langs X, met bovenop een klein plat stukje (afgesneden op z 19), zoals Lotte testte
const bol = wasm.Manifold.sphere(20, 64).trimByPlane([1, 0, 0], 0).trimByPlane([0, 0, -1], -19), bt = S.manifoldToTris(bol);
const bx = S.flatSide(bt, 0), ax = Math.max(bx.low, bx.high), bsx = S.smallCut(bol, 0, ax);
yes(!bsx.small, `halve bol X: geen waarschuwing (${ax.toFixed(0)} tegen ${bsx.widest.toFixed(0)})`);
const bz = S.flatSide(bt, 2), azb = bz.side === "high" ? bz.high : bz.low, bsz = S.smallCut(bol, 2, azb);
fs.writeFileSync("uit_halve_bol.stl", Buffer.from(S.trisToSTL(bt)));
yes(azb > 0 && bsz.small, `halve bol Z: waarschuwing (${azb.toFixed(1)} tegen ${bsz.widest.toFixed(0)})`);
const by = S.flatSide(bt, 1), ayb = Math.max(by.low, by.high);
yes(ayb === 0 || S.smallCut(bol, 1, ayb).small, `halve bol Y: geen vlak of waarschuwing (${ayb.toFixed(1)})`);
// half naar heel op de halve bol: een Manifold-unie van twee halven gaf hier genus 1 (knik waar ze raken), joinHalf niet
const bj = toManifold(wasm, S.joinHalf(bt, 0, bx.side));
near(bj.genus(), 0, 0, "halve bol heel X: genus 0"); near(bj.decompose().length, 1, 0, "halve bol heel X: één stuk");
near(bj.volume(), 2 * S.signedVolume(bt), 1, "halve bol heel X: volume 2x");
fs.writeFileSync("uit_bol_heel_X.stl", Buffer.from(S.trisToSTL(S.manifoldToTris(bj))));
fs.writeFileSync("volumes.json", JSON.stringify({ half: v0, size: e0.size }));
console.log(fout ? `${fout} FOUT` : "ALLES GOED");
process.exit(fout ? 1 : 0);
