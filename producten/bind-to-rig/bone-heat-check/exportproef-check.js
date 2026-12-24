// node exportproef-check.js <uitvoermap van exportproef.py> [--schrijf]   legt de check naast wat Blender zelf deed
// --schrijf bewaart de metingen in exportproef-samenvatting.json; test-keuring.js toetst daarmee, zonder de .glb's.
"use strict";
const fs = require("fs"), path = require("path"), K = require("./kern.js"), advies = require("./advies.js"), DOEL = path.join(__dirname, "exportproef-samenvatting.json");
const som = (r, f) => r.stukken.reduce((a, s) => a + f(s), 0);
// b = { figuur, stand, soort, fout, zonderGewicht, meshes, meting }; geeft een lijst met wat niet klopt
function oordeel(b, a) {
  const mis = [], r = b.meting, eis = (goed, t) => { if (!goed) mis.push(t); }, ruw = som(r, (s) => s.blind.delen), na = som(r, (s) => s.blindGelast.delen), zg = som(r, (s) => s.zonderGewicht || 0), echt = b.fout > 0 || b.zonderGewicht > 0;
  eis(r.rig && r.stukken.length === b.meshes && !r.over.length, `elke mesh hoort met botten gemeten te worden (${r.stukken.length} van ${b.meshes})`);
  if (b.stand === "ruw") eis(ruw > 0 === echt, "ruwe telling anders dan Blender"); else eis(na > 0 === echt, "telling na samenvoegen anders dan Blender");
  eis(!/no hidden/.test(a.kop) || !echt, "'no hidden parts' bij een echte mislukking");
  eis(!echt || a.stappen[0].t === "Merge the doubled points", "stap samenvoegen hoort bovenaan");
  eis(echt || !/probably fail|first/.test(a.kop), `Blender slaagde, maar de kop is: ${a.kop}`);
  if (b.soort === "gekoppeld") { eis(zg > 0 === b.zonderGewicht > 0, "punten zonder gewicht niet gelijk aan Blender"); eis(!echt || a.kop === "Merge the doubled points first", `mislukt in Blender, maar de kop is: ${a.kop}`); }
  return mis;
}
module.exports = { oordeel };
if (require.main === module) {
  const map = process.argv[2], U = JSON.parse(fs.readFileSync(path.join(map, "uitslag.json"), "utf8")), S = { blender: U.blender, bestanden: [] }, rij = []; let mis = 0;
  for (const p of U.proeven) for (const soort of ["gekoppeld", "ctrlz"]) {
    const d = fs.readFileSync(path.join(map, p[soort])), r = K.controleer(K.lees(p[soort], d.buffer.slice(d.byteOffset, d.byteOffset + d.length)));
    r.maat = +r.maat.toFixed(4); for (const s of r.stukken) { delete s.beeld; delete s.blind.masker; delete s.blindGelast.masker; }
    const b = { bestand: p[soort], figuur: p.figuur, stand: p.stand, soort, meshes: p.meshes, puntenBlender: p.punten, fout: p.foutmeldingen, zonderGewicht: p.zonder_gewicht, meting: r }, a = advies(r), m = oordeel(b, a);
    S.bestanden.push(b); m.forEach((t) => { mis++; console.log("MIS  " + p[soort] + ": " + t); });
    rij.push({ bestand: p[soort], fout: b.fout, zonderGewicht: b.zonderGewicht, inBestand: som(r, (s) => s.zonderGewicht || 0), punten: r.punten, blender: p.punten, ruw: som(r, (s) => s.blind.delen), naSamenvoegen: som(r, (s) => s.blindGelast.delen), kop: a.kop });
  }
  console.table(rij);
  const g = (f, s) => U.proeven.find((p) => p.figuur === f && p.stand === s);
  console.log(`Samenvoegen bij Knight: fout ${g("Knight", "ruw").foutmeldingen} naar ${g("Knight", "samen").foutmeldingen}, punten zonder gewicht ${g("Knight", "ruw").zonder_gewicht} naar ${g("Knight", "samen").zonder_gewicht}.`);
  if (process.argv.includes("--schrijf")) fs.writeFileSync(DOEL, JSON.stringify(S, null, 1) + "\n");
  console.log(mis ? `${mis} keer MIS` : "exportproef: alles klopt"); process.exitCode = mis ? 1 : 0;
}
