// node test.js <map dortus-uitgaven>   vergelijkt de voorspelling met wat Blender 5.3.0 echt deed
"use strict";
const fs = require("fs"), path = require("path"), K = require("./kern.js"), W = require("./waarheid.json"), advies = require("./advies.js"), wortel = process.argv[2];
const rij = [], som = (q, f) => q.stukken.reduce((a, s) => a + f(s), 0);
for (const w of W.modellen) {
  const b = fs.readFileSync(path.join(wortel, w.pad)), t = process.cpuUsage().user;
  const m = K.lees(w.pad, b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength)), r = K.controleer(m), ms = Math.round((process.cpuUsage().user - t) / 1000), z = K.controleer(m, { zonderBotten: true });
  for (const eigen of [false, true]) { const a = advies(r, eigen); if (w.leeg > 0 && (!a.slecht || /no hidden/.test(a.kop) || (som(r, (s) => s.blindGelast.delen) < som(r, (s) => s.blind.delen) && !a.stappen.some((s) => s.t === "Merge the doubled points")))) { console.log("MIS advies:", w.naam, eigen ? "vinkje aan" : "vinkje uit", a.kop); process.exitCode = 1; } }
  rij.push({ naam: w.naam, fout: w.fout, leeg: w.leeg, punten: r.punten, delen: som(r, (s) => s.delen), blind: som(r, (s) => s.blind.delen), blindPt: som(r, (s) => s.blind.punten), x10: som(r, (s) => s.blind.groter), gelast: som(r, (s) => s.blindGelast.delen), split: som(r, (s) => s.blindGesplitst), splitEcht: w.split, zonder: som(z, (s) => s.blind.delen), hoogte: +r.maat.toFixed(2), ms });
}
console.table(rij);
const tel = (naam, f, echt, rijen = rij) => { const a = [0, 0, 0, 0]; rijen.forEach((r) => { a[(echt(r) ? 0 : 2) + (f(r) ? 0 : 1)]++; }); console.log(naam.padEnd(46), `echt mis en voorspeld ${a[0]}/${a[0] + a[1]}, echt goed en voorspeld ${a[3]}/${a[2] + a[3]}, samen ${a[0] + a[3]}/${rijen.length}`); };
tel("met botten: foutmelding", (r) => r.blind > 0, (r) => r.fout);
tel("met botten: minstens 1 punt zonder gewicht", (r) => r.blind > 0, (r) => r.leeg > 0);
tel("zonder botten: foutmelding", (r) => r.zonder > 0, (r) => r.fout);
tel("zonder botten: minstens 1 punt zonder gewicht", (r) => r.zonder > 0, (r) => r.leeg > 0);
tel("simpele regel (meer dan 1 los deel): fout", (r) => r.delen > 1, (r) => r.fout);
tel("na splitsen: nog een foutmelding", (r) => r.split > 0, (r) => r.splitEcht > 0, rij.filter((r) => r.splitEcht !== undefined));
console.log("aantal lege punten, waar Blender niet stopte:", rij.filter((r) => !r.fout).map((r) => `${r.naam} echt ${r.leeg} voorspeld ${r.blindPt}`).join("; "));
console.log(process.exitCode ? "advies: MIS" : "advies: bij elk model met lege punten een waarschuwing en de stap samenvoegen waar die helpt, vinkje aan en uit");
