// Node test voor dortus.com/tools/keychain/ (tak webtool-keychain van repo dortus).
// Draai: DORTUS=/pad/dortus MF=/pad/node_modules/manifold-3d/manifold.js OT=/pad/node_modules/opentype.js/dist/opentype.module.js node test-keychain.mjs
// Checkt per vorm en gatplek: één deel, gat gaat er echt door, maten, reliëf erbij = graveren eraf; schrijft uit_*.stl.
import fs from "fs";
const D = process.env.DORTUS;
const K = await import(D + "/tools/keychain/sleutelhanger.js");
const opentype = (await import(process.env.OT)).default;
const wasm = await (await import(process.env.MF)).default(); wasm.setup();
const font = opentype.parse(fs.readFileSync(D + "/tools/keychain/Poppins-Bold.ttf").buffer);
let fout = 0;
const yes = (c, wat) => { if (!c) fout++; console.log(c ? "GOED" : "FOUT", wat); };
const near = (a, b, tol, wat) => yes(Math.abs(a - b) <= tol, `${wat} ${(+a).toFixed(3)} (verwacht ${b} +-${tol})`);
const base = { holeD: 5, margin: 4, thick: 3, height: 10, depth: 1, spacing: 0 };
// gat door: een dun staafje door het gatmidden mag het model niet raken
const holeFree = (r) => { const pin = wasm.Manifold.cylinder(20, 0.5, 0.5, 16, true).translate([r.holeAt[0], r.holeAt[1], 0]); const x = r.out.intersect(pin); const v = x.volume(); pin.delete(); x.delete(); return v < 1e-6; };
// naast het gat (op de ring) moet wel materiaal zitten
const ringThere = (r, o) => { const p = wasm.Manifold.cylinder(20, 0.3, 0.3, 12, true).translate([r.holeAt[0] + o.holeD / 2 + r.wall / 2, r.holeAt[1], 0]); const x = r.out.intersect(p); const v = x.volume(); p.delete(); x.delete(); return v > 1e-3; };
for (const shape of Object.keys(K.SHAPES)) for (const hole of ["left", "top", "none"]) {
  const o = { ...base, shape, hole, mode: "raise" };
  const up = K.makeKeychain(wasm, font, "Emma", o);
  const dn = K.makeKeychain(wasm, font, "Emma", { ...o, mode: "engrave" });
  const tag = `${shape}/${hole}`;
  yes(up.parts === 1 && dn.parts === 1 && up.platePieces === 1, `${tag}: één deel (reliëf ${up.parts}, graveren ${dn.parts})`);
  near(up.size[2], 4, 0.001, `${tag}: reliëf hoogte 3 + 1`);
  near(dn.size[2], 3, 0.001, `${tag}: gegraveerd hoogte 3`);
  near(K.makeKeychain(wasm, font, "EH", o).textHeight, 10, 0.05, `${tag}: hoofdletters (EH) 10 mm`); // zelfde marge als /tools/text/ (lettertype zegt 697, de E is 694 eenheden); lekt een beetje geheugen, maakt in een test niet uit
  const plateV = up.plate.volume();
  near(up.volume - plateV, plateV - dn.volume, 0.5, `${tag}: reliëf erbij = graveren eraf (mm3)`);
  yes(up.outsideArea < 1e-6, `${tag}: tekst helemaal op de plaat`);
  if (hole !== "none") {
    yes(holeFree(up) && holeFree(dn), `${tag}: gat ${o.holeD} mm gaat er helemaal door`);
    yes(ringThere(up, o), `${tag}: ring rond het gat heeft materiaal`);
  } else yes(up.holeAt === null, `${tag}: geen gat`);
  fs.writeFileSync(`uit_${shape}_${hole}_reliëf.stl`, Buffer.from(K.trisToSTL(K.manifoldToTris(up.out))));
  fs.writeFileSync(`uit_${shape}_${hole}_graveren.stl`, Buffer.from(K.trisToSTL(K.manifoldToTris(dn.out))));
  if (shape === "rounded" && hole === "left") {
    // maat: tekstbreedte + 2 x rand + strook voor het gat (5 + muur 2.5)
    near(up.size[0], up.width + 8 + 5 + up.wall, 0.01, `${tag}: breedte = tekst + rand + gatstrook`);
    near(up.size[1], up.textHeight + 8, 0.01, `${tag}: hoogte = teksthoogte (Emma, a zakt 0,07 onder de lijn) + 2 x 4`);
    fs.writeFileSync(`uit_tweekleur_letters.stl`, Buffer.from(K.trisToSTL(K.manifoldToTris(up.letters))));
    fs.writeFileSync(`uit_tweekleur_plaat.stl`, Buffer.from(K.trisToSTL(K.manifoldToTris(up.plate))));
    near(up.letters.boundingBox().min[2], 3, 0.001, `${tag}: tweekleur letters beginnen op de plaat`);
  }
  for (const r of [up, dn]) { r.out.delete(); r.plate.delete(); r.letters.delete(); }
}
// twee regels en los staande woorden bij "volgt de letters"
const two = K.makeKeychain(wasm, font, "Hi\nBob", { ...base, shape: "outline", hole: "left", mode: "raise" });
console.log("info: outline twee regels, plaatdelen", two.platePieces, "delen", two.parts);
const thin = K.makeKeychain(wasm, font, "I I", { ...base, margin: 1, spacing: 6, shape: "outline", hole: "none", mode: "raise" });
yes(thin.platePieces > 1, `outline met smalle rand en losse letters: meldt ${thin.platePieces} losse stukken (pagina waarschuwt)`);
// graveren dieper dan de plaat
const deep = K.makeKeychain(wasm, font, "O", { ...base, depth: 5, shape: "rounded", hole: "left", mode: "engrave" });
yes(deep.parts > 1, `graveren 5 mm in plaat 3 mm: ${deep.parts} delen (pagina waarschuwt)`);
console.log(fout ? `${fout} FOUT` : "ALLES GOED");
