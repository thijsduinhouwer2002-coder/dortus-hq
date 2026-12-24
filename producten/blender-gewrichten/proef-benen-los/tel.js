/* node --expose-gc tel.js [--alleen NAAM] [--fijn 300] [--set hoek|anders|arm]   E51: gewrichten opnieuw voorspellen na het spreiden.
 * Leest de figuren, schrijft niets behalve regels op het scherm. Een regel per figuur en stand:
 * stand | rij van negen (nek, schouder L R, elleboog L R, heup L R, knie L R) | aantal | heup en knie | rek van de stof | redenen */
"use strict";
const fs = require("fs"), path = require("path"), { houding } = require("./houding.js");
const BH = require("../gewrichten-check/lezer.js"), GC = require("../gewrichten-check/gewrichten.js");
const arg = (n, d) => { const i = process.argv.indexOf("--" + n); return i < 0 ? d : process.argv[i + 1]; };
const MAP = arg("map", "C:/Users/thijs/Projects/dortus-uitgaven/gewrichten-check-modellen"), fijn = +arg("fijn", GC.FIJN), alleen = arg("alleen", "");
const SETS = {
  hoek: [["0", {}], ["5", { been: 5, voet: true }], ["10", { been: 10, voet: true }], ["15", { been: 15, voet: true }], ["20", { been: 20, voet: true }]],
  anders: [["kier 1 mm", { kier: 1 }], ["smal 10%", { smal: 0.1 }], ["smal 20%", { smal: 0.2 }], ["smal 30%", { smal: 0.3 }], ["10 + kier", { been: 10, voet: true, kier: 1 }], ["10 zonder voet", { been: 10 }]],
  arm: [["arm 30", { arm: 30 }], ["arm 45", { arm: 45 }], ["10 + arm 45", { been: 10, voet: true, arm: 45 }]],
};
const SET = arg("set", "hoek").split(",").flatMap((s) => SETS[s] || [[s, { been: +s, voet: true }]]);
const FIG = ["Sakurada_Fumiriya.vrm", "AvatarSample_A.vrm", "AvatarSample_C.vrm", "AvatarSample_B.vrm", "D.glb", "E.glb", "F.glb", "avatar_g.glb", "Victoria_Rubin.vrm", "Sendagaya_Shino.vrm"];
const hoogte = (st) => { let a = 1 / 0, b = -1 / 0; for (const s of st) for (let i = 1; i < s.punten.length; i += 3) { a = Math.min(a, s.punten[i]); b = Math.max(b, s.punten[i]); } return b - a; };
const randen = (st) => st.map((s) => { const D = s.driehoeken, P = s.punten, l = new Float32Array(D.length); for (let t = 0; t < D.length; t++) { const a = D[t] * 3, b = D[t % 3 === 2 ? t - 2 : t + 1] * 3; l[t] = Math.hypot(P[a] - P[b], P[a + 1] - P[b + 1], P[a + 2] - P[b + 2]); } return l; });
for (const f of FIG) {
  if (alleen && !f.startsWith(alleen)) continue;
  const ruw = fs.readFileSync(path.join(MAP, f)); let L0 = null, h0 = 0;
  for (const [stand, o] of SET) {
    if (global.gc) global.gc();
    if (!L0) { const st = BH.lees(f, ruw.buffer.slice(ruw.byteOffset, ruw.byteOffset + ruw.length)).stukken; L0 = randen(st); h0 = hoogte(st); }
    const r = houding(ruw, { mm: 300, ...o }), st = BH.lees(f, r.buf).stukken, h = hoogte(st), mm = 300 * h / h0, mmPer = 300 / h0;
    // rek: langste nieuwe rand die minstens 1,5 keer zo lang werd en eerst minstens 0,3 mm was; en hoeveel driehoekranden dat zijn
    let ver = 0, n = 0, rand = 0; randen(st).forEach((l, i) => { for (let q = 0; q < l.length; q++) { rand++; if (l[q] > 1.5 * L0[i][q] && l[q] * mmPer > 0.6) { n++; ver = Math.max(ver, l[q] * mmPer); } } });
    const m = GC.meet(st, { fijn }), u = GC.oordeel(m, mm), v = u.map((x) => +x.ja);
    console.log([f.replace(/\..*/, "").padEnd(18), stand.padEnd(14), v.join(""), v.reduce((a, b) => a + b, 0) + "/9", "heup+knie " + v.slice(5).reduce((a, b) => a + b, 0), `hoog ${mm.toFixed(1)}`, `rek ${(100 * n / rand).toFixed(2)}% tot ${ver.toFixed(1)} mm`, `meest ${r.info.meest.toFixed(0)} mm`, u.filter((x) => x.reden).map((x) => x.naam + "=" + x.reden).join(" ")].join(" | "));
  }
}
console.log(`geheugen hooguit ${Math.round(process.resourceUsage().maxRSS / 1024)} MB`);
