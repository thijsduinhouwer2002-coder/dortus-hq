/* node test.js [map met modellen]: voorspeld naast echt. Modellen staan niet in de repo (zie LEESMIJ.md).
 * Volgorde: nek, schouder L R, elleboog L R, heup L R, knie L R. "?" = een van de twee schouders, welke is niet bekend. */
const fs = require("fs"), path = require("path"), BH = require("./lezer.js"), GC = require("./gewrichten.js");
const map = process.argv[2] || "C:/Users/thijs/Projects/dortus-uitgaven/gewrichten-check-modellen";
const ECHT = [["D.glb", 300, "111111111"], ["E.glb", 300, "111111111"], ["F.glb", 300, "011111111"], ["avatar_g.glb", 300, "011111111"], ["Victoria_Rubin.vrm", 300, "011111111"], ["Sendagaya_Shino.vrm", 300, "000111111"],
  ["Sakurada_Fumiriya.vrm", 300, "100110000"], ["AvatarSample_C.vrm", 300, "0??110000"], ["AvatarSample_A.vrm", 300, "000110000"], ["AvatarSample_B.vrm", 300, "000000000"], ["D.glb", 250, "111111111"], ["D.glb", 170, "011000011"]];
let goed = 0, n = 0, mis = 0; const alle = [];
for (const [f, mm, echt] of ECHT) {
  const p = path.join(map, f); if (!fs.existsSync(p)) { console.log("overgeslagen, niet gevonden:", f); continue; }
  if (global.gc) global.gc(); // node --expose-gc houdt het geheugen laag
  const b = fs.readFileSync(p), m = GC.meet(BH.lees(f, b.buffer.slice(b.byteOffset, b.byteOffset + b.length)).stukken), uit = GC.oordeel(m, mm), v = uit.map((g) => +g.ja);
  let g = v.filter((x, i) => echt[i] === String(x)).length; if (echt.includes("?")) g += v[1] + v[2] === 1 ? 2 : 1; // een van de twee klopt dan altijd
  if (mm === 300) { goed += g; n += 9; alle.push({ m, echt }); }
  if (/^(D|E|avatar_g)/.test(f) && g !== 9) mis++; // deze horen altijd te kloppen
  console.log(f.padEnd(24), mm, "voorspeld", v.join(""), "echt", echt, g + "/9", uit.filter((x) => x.reden).map((x) => x.naam + "=" + x.reden).join(" "));
}
console.log(`30 cm: ${goed} van ${n} goed`);

/* Weglaatproef: grens instellen op negen figuren, het tiende voorspellen (het midden van de beste grenzen).
 * Alleen NEK, SCHOUDER en DIJ zijn op de figuren ingesteld. ELLEBOOG en BEEN volgen uit Pro en blijven staan; "streng" stelt ook die opnieuw in. */
if (alle.length === 10) {
  const SOORT = ["NECK", "SHOULDER", "SHOULDER", "ELBOW", "ELBOW", "HIP", "HIP", "KNEE", "KNEE"], STAP = { NECK: 0.1, SHOULDER: 0.01, ELBOW: 0.1, HIP: 0.6, KNEE: 0.1 }, VAST = { ELBOW: 4.0, KNEE: 1.8 };
  const zeg = (g, s, x) => { // zelfde regels als oordeel() in gewrichten.js
    const los = g.plekken.filter((p) => !p.leeg && !p.romp && !p.ander); if (!g.bot || !los.length) return false;
    if (s === "HIP") return g.lang * 300 >= x;
    if (s === "SHOULDER") return los.some((p) => p.straal <= x * g.lang);
    return los.some((p) => (s !== "NECK" || p.t > 0) && p.dik * 300 >= x);
  };
  const tel = (f, s, x) => { // [goed, te hoopvol, te somber]
    const ix = [0, 1, 2, 3, 4, 5, 6, 7, 8].filter((i) => SOORT[i] === s), v = ix.map((i) => zeg(f.m.gewrichten[i], s, x)), ja = v.filter(Boolean).length;
    if (f.echt[ix[0]] === "?") return ja === 1 ? [2, 0, 0] : ja ? [1, 1, 0] : [1, 0, 1];
    const r = [0, 0, 0]; ix.forEach((i, k) => r[v[k] === (f.echt[i] === "1") ? 0 : v[k] ? 1 : 2]++); return r;
  };
  for (const streng of [false, true]) {
    const som = [0, 0, 0], per = [];
    for (const s of Object.keys(STAP)) {
      let g = 0;
      alle.forEach((f, i) => {
        let x = VAST[s];
        if (streng || x === undefined) { const maten = Array.from({ length: 201 }, (_, k) => k * STAP[s]), sc = maten.map((q) => alle.reduce((t, o, j) => t + (j === i ? 0 : tel(o, s, q)[0]), 0)), top = Math.max(...sc), best = maten.filter((_, k) => sc[k] === top); x = best[best.length >> 1]; }
        const r = tel(f, s, x); g += r[0]; r.forEach((q, k) => { som[k] += q; });
      });
      per.push(`${s} ${g}`);
    }
    console.log(`weglaten${streng ? ", streng" : ""}: ${som[0]} van 90 goed, ${som[1]} te hoopvol, ${som[2]} te somber (${per.join(", ")})`);
  }
}
console.log(`geheugen hooguit ${Math.round(process.resourceUsage().maxRSS / 1024)} MB`);
process.exit(mis || (n === 90 && goed < 83) ? 1 : 0);
