// node exportproef-check.js <uitvoermap van exportproef.py>   legt de check naast wat Blender zelf deed
"use strict";
const fs = require("fs"), path = require("path"), K = require("./kern.js"), advies = require("./advies.js"), map = process.argv[2];
const U = JSON.parse(fs.readFileSync(path.join(map, "uitslag.json"), "utf8")), rij = []; let mis = 0;
const eis = (goed, tekst) => { if (!goed) { mis++; console.log("MIS  " + tekst); } };
for (const p of U.proeven) for (const soort of ["gekoppeld", "ctrlz"]) {
  const b = fs.readFileSync(path.join(map, p[soort])), r = K.controleer(K.lees(p[soort], b.buffer.slice(b.byteOffset, b.byteOffset + b.length)));
  const uit = advies(r, false), aan = advies(r, true), echt = p.foutmeldingen > 0 || p.zonder_gewicht > 0, som = (f) => r.stukken.reduce((a, s) => a + f(s), 0);
  rij.push({ bestand: p[soort], fout: p.foutmeldingen, zonderGewicht: p.zonder_gewicht, botten: r.rig, overgeslagen: r.over.length, punten: r.punten, blenderPunten: p.punten, verborgen: som((s) => s.blind.delen), naSamenvoegen: som((s) => s.blindGelast.delen), kopVinkjeUit: uit.kop, kopVinkjeAan: aan.kop });
  if (soort === "gekoppeld") {
    eis(r.rig && !r.over.length, `${p[soort]}: elke mesh hoort aan het skelet te hangen`);
    eis(!echt || (uit.slecht && aan.slecht), `${p[soort]}: Blender liet punten leeg, de check moet waarschuwen (met en zonder vinkje)`);
    eis(p.stand !== "samen" || (som((s) => s.blindGelast.delen) > 0) === echt, `${p[soort]}: na samenvoegen hoort de uitslag gelijk te zijn aan die van Blender`);
    eis(p.stand !== "ruw" || uit.slecht === echt, `${p[soort]}: zonder vinkje hoort de uitslag gelijk te zijn aan die van Blender`);
  } else eis(!r.rig, `${p[soort]}: de uitleg zegt dat de koppeling na Ctrl+Z ontbreekt, maar hij is er wel`);
}
console.table(rij);
const g = (f, s) => U.proeven.find((p) => p.figuur === f && p.stand === s);
eis(g("Knight", "ruw").foutmeldingen > 0, "Knight ruw hoort de fout te geven, anders bewijst de proef niets"); eis(g("CesiumMan", "ruw").foutmeldingen === 0, "CesiumMan ruw hoort te lukken");
console.log(`Samenvoegen bij Knight: fout ${g("Knight", "ruw").foutmeldingen} naar ${g("Knight", "samen").foutmeldingen}, punten zonder gewicht ${g("Knight", "ruw").zonder_gewicht} naar ${g("Knight", "samen").zonder_gewicht} (de check verwacht 0).`);
console.log(mis ? `${mis} keer MIS` : "exportproef: alles klopt"); process.exitCode = mis ? 1 : 0;
