/* node test.js [map met modellen]: voorspeld naast echt. Modellen staan niet in de repo (zie LEESMIJ.md).
 * Volgorde: nek, schouder L R, elleboog L R, heup L R, knie L R. "?" = een van de twee schouders, welke is niet bekend. */
const fs = require("fs"), path = require("path"), BH = require("./lezer.js"), GC = require("./gewrichten.js");
const map = process.argv[2] || "C:/Users/thijs/Projects/dortus-uitgaven/gewrichten-check-modellen";
const ECHT = [["D.glb", 300, "111111111"], ["E.glb", 300, "111111111"], ["F.glb", 300, "011111111"], ["avatar_g.glb", 300, "011111111"], ["Victoria_Rubin.vrm", 300, "011111111"], ["Sendagaya_Shino.vrm", 300, "000111111"],
  ["Sakurada_Fumiriya.vrm", 300, "100110000"], ["AvatarSample_C.vrm", 300, "0??110000"], ["AvatarSample_A.vrm", 300, "000110000"], ["AvatarSample_B.vrm", 300, "000000000"], ["D.glb", 250, "111111111"], ["D.glb", 170, "011000011"]];
let goed = 0, n = 0, mis = 0;
for (const [f, mm, echt] of ECHT) {
  const p = path.join(map, f); if (!fs.existsSync(p)) { console.log("overgeslagen, niet gevonden:", f); continue; }
  const b = fs.readFileSync(p), m = GC.meet(BH.lees(f, b.buffer.slice(b.byteOffset, b.byteOffset + b.length)).stukken), uit = GC.oordeel(m, mm), v = uit.map((g) => +g.ja);
  let g = v.filter((x, i) => echt[i] === String(x)).length; if (echt.includes("?")) g += v[1] + v[2] === 1 ? 2 : 1; // een van de twee klopt dan altijd
  if (mm === 300) { goed += g; n += 9; }
  if (/^(D|E|avatar_g)/.test(f) && g !== 9) mis++; // deze horen altijd te kloppen
  console.log(f.padEnd(24), mm, "voorspeld", v.join(""), "echt", echt, g + "/9", uit.filter((x) => x.reden).map((x) => x.naam + "=" + x.reden).join(" "));
}
console.log(`30 cm: ${goed} van ${n} goed`); process.exit(mis || (n === 90 && goed < 83) ? 1 : 0);
