/* node --expose-gc test-spreid.js [map met modellen]: de tweede uitslag, met de benen uit elkaar. Eerst zelfgemaakte figuren, dan pagina.js met de
 * schakelaar aan en uit (namaakpagina, geen browser), en als de map er is de tien echte figuren naast de uitslag van E51. */
const fs = require("fs"), path = require("path"), assert = require("assert"), { figuur, lijf, broek, aankleden } = require("./test-kunst.js"), BH = require("./lezer.js"), GC = require("./gewrichten.js"), S = require("./spreid.js");
const goed = (n) => console.log("goed", n), rijtje = (u) => u.map((g) => +g.ja).join("");
const doe = (buf, mm = 300) => { // hetzelfde als de pagina: eerste uitslag, dan alleen als het zin heeft de tweede
  const m = GC.meet(BH.lees("x.vrm", buf).stukken), een = GC.oordeel(m, mm); if (!S.nodig(m, een)) return { m, een, soort: "niet nodig" };
  const p = S.reken("x.vrm", buf, BH.lees, GC); return { m, een, p, soort: p.soort, t: p.soort === "klaar" ? S.tweede(m, p, mm, GC.oordeel) : null };
};
const stof = (o) => aankleden({ lijf: [...lijf(), o], stof: lijf().length });
const koker = (onder, r) => { const P = [], T = [], n = 24, R = 12; for (let k = 0; k <= R; k++) for (let i = 0; i < n; i++) { const h = (2 * Math.PI * i) / n, y = onder + ((1.05 - onder) * k) / R, q = r + ((0.15 - r) * k) / R; P.push([q * Math.cos(h), y, 0.8 * q * Math.sin(h)]); if (k < R) { const a = k * n + i, b = k * n + ((i + 1) % n); T.push([a, b, a + n], [b, b + n, a + n]); } } return { P, T }; };

/* ---------- 1. figuren ---------- */
const BROEK = aankleden({ lijf: broek() }), KAAL = aankleden();
{
  const kopie = Buffer.from(BROEK.slice(0)), r = S.zet(BROEK, 10), a = BH.lees("x.vrm", BROEK).stukken[0], b = BH.lees("x.vrm", r.buf).stukken[0], bot = (s, n) => s.botten.find((q) => q.naam === "J_Bip_" + n).a;
  assert.ok(kopie.equals(Buffer.from(BROEK)), "het origineel mag niet veranderen");
  const verwacht = (q) => 0.1 + 0.01 * Math.cos(Math.PI / 18) + q * Math.sin(Math.PI / 18); // draaien om de heup op (0,1; 0,92)
  assert.ok(Math.abs(bot(b, "L_Foot")[0] - verwacht(0.84)) < 1e-6 && Math.abs(bot(b, "R_Foot")[0] + verwacht(0.84)) < 1e-6 && Math.abs(bot(b, "L_LowerLeg")[0] - verwacht(0.42)) < 1e-6);
  for (const n of ["C_Head", "L_Hand", "L_UpperLeg"]) assert.ok(bot(a, n).every((x, c) => Math.abs(x - bot(b, n)[c]) < 1e-6));
  goed("10 graden: enkel en knie staan waar ze horen, hoofd, hand en heup blijven, het origineel blijft heel");
  const kantelt = (s) => { const y = []; for (let i = 0; i < a.punten.length; i += 3) if (a.punten[i + 1] < 0.1 && a.punten[i] > 0) y.push(s.punten[i + 1] - a.punten[i + 1]); return Math.max(...y) - Math.min(...y); };
  assert.ok(kantelt(b) < 1e-6); goed("de voet gaat recht opzij en omhoog en kantelt niet, dus de zool blijft vlak");
}
{
  const r = doe(BROEK); assert.equal(rijtje(r.een), "111110000"); assert.ok(r.een.slice(5).every((g) => g.reden === "benen")); assert.equal(r.soort, "klaar");
  assert.ok(r.t.winst); assert.equal(r.t.n, r.t.n0 + r.t.erbij.length); assert.ok(r.p.hoek >= S.LAAGST); assert.ok(r.t.erbij.includes("L KNEE") && r.t.erbij.includes("R KNEE"));
  goed(`broek waarvan de pijpen elkaar raken: ${r.t.n0} van 9, met ${r.p.hoek} graden ${r.t.n} van 9 (${rijtje(r.t.uit)}), kleiner ook genoeg: ${r.p.kleiner.join() || "nee"}`);
  const laag = S.tweede(r.m, r.p, 100, GC.oordeel); assert.equal(laag.erbij.filter((n) => /HIP/.test(n)).length, 0); goed(`op 10 cm hoogte vallen de heupen af: ${rijtje(laag.uit)}`);
  const wankel = S.tweede(r.m, { ...r.p, grof: r.m }, 300, GC.oordeel); assert.equal(wankel.winst, false); goed("lukt het bij de ene blokjesmaat wel en bij de andere niet, dan telt het niet");
}
assert.equal(doe(KAAL).soort, "niet nodig"); goed("benen al los: geen tweede uitslag");
assert.equal(doe(stof(koker(0.2, 0.26))).soort, "stof"); goed("lange jas: niets beloven");
assert.equal(doe(stof(koker(0.42, 0.2))).soort, "stof"); goed("rok tot net onder de knie: niets beloven");
{ const wijd = doe(aankleden({ lijf: broek(0.33) })); assert.ok(wijd.soort === "stof" || !wijd.t.winst); goed(`pijpen die ook bij 15 graden nog in elkaar zitten: geen winst (${wijd.soort})`); }
{ const r = doe(aankleden({ lijf: broek(), naam: (n) => n.replace(/^C_/, "").replace(/^([LR])_(.*)/, "$2.$1") })); assert.equal(r.soort, "niet nodig"); assert.equal(r.een[7].reden, "benen"); goed("ander skelet dan VRoid: geen tweede uitslag"); }
assert.equal(S.reken("x.vrm", figuur({ jas: 1 }), BH.lees, GC).soort, "kan-niet"); goed("zonder gewichten in het bestand: niet proberen");

{ // werker-spreid.js in een lege omgeving, met dezelfde drie bestanden als in de browser
  const vm = require("vm"), post = [], c = vm.createContext({ onmessage: null, TextDecoder, TextEncoder, postMessage: (m) => post.push(m) }), draai = (...f) => f.forEach((n) => vm.runInContext(fs.readFileSync(path.join(__dirname, n), "utf8"), c)); c.self = c; c.importScripts = draai;
  draai("werker-spreid.js"); c.onmessage({ data: { naam: "x.vrm", buf: BROEK } });
  assert.deepEqual(post.map((m) => m.stap || m.uit.soort), [1, 2, 3, 4, 5, "klaar"]); assert.equal(post.at(-1).uit.hoek, 10); c.onmessage({ data: { naam: "x.vrm", buf: new ArrayBuffer(5) } }); assert.ok(post.at(-1).mis); goed("de werker geeft vijf stappen en dan de uitslag, en meldt een kapot bestand");
}

/* ---------- 2. de pagina ---------- */
const bron = fs.readFileSync(path.join(__dirname, "pagina.js"), "utf8"), UIT = "const BENEN_LOS = false;";
let els, werkers, tikken, nu = 0, id = 0, geteld, erbij;
const echt = { nu: Date.now };
const el = () => ({ hidden: false, textContent: "", className: "", value: "30", kind: [], attr: {}, classList: { toggle() {} }, addEventListener(t, f) { this["on" + t] = f; }, setAttribute(k, v) { this.attr[k] = v; }, focus() {}, scrollIntoView() {}, append(...k) { this.kind.push(...k); for (const q of k) if (q.id) els[q.id] = q; }, before(...k) { this.append(...k); }, getContext() { this.getekend = (this.getekend || 0) + 1; return new Proxy({}, { get: () => () => {}, set: () => true }); } });
function pagina(aan) {
  els = {}; werkers = []; tikken = new Map(); geteld = []; erbij = [];
  assert.equal(bron.split("BENEN_LOS =").length, 2);
  Object.assign(globalThis, { GewrichtenCheck: GC, BoneHeat: BH, Spreid: S, document: { getElementById: (i) => els[i] || (els[i] = el()), createElement: el, head: { append: (s) => erbij.push(s.src) } }, window: { addEventListener() {}, umami: { track: (n, d) => geteld.push([n, d]) } },
    Worker: class { constructor(f) { this.f = f; this.leeft = true; werkers.push(this); } postMessage(m) { this.m = m; } terminate() { this.leeft = false; } } });
  globalThis.setInterval = (f) => { tikken.set(++id, f); return id; }; globalThis.clearInterval = (i) => tikken.delete(i); Date.now = () => nu;
  (0, eval)(aan === null ? bron : bron.replace(/const BENEN_LOS = \w+;/, `const BENEN_LOS = ${aan};`));
  if (aan) (0, eval)(fs.readFileSync(path.join(__dirname, "spreid-pagina.js"), "utf8"));
}
const kies = async (buf) => { els.kies.onchange({ target: { files: [{ name: "e.vrm", size: buf.byteLength, arrayBuffer: async () => buf }] } }); await new Promise((r) => setTimeout(r, 5)); };
const leven = () => werkers.filter((w) => w.leeft).map((w) => w.f), tekst = (e) => [e.textContent, ...e.kind.map(tekst)].join(" ");
const eerste = (buf) => werkers.at(-1).onmessage({ data: { uit: GC.meet(BH.lees("e.vrm", buf).stukken) } });
(async () => {
  assert.ok(bron.includes(UIT) || bron.includes("const BENEN_LOS = true;"));
  pagina(false); await kies(BROEK); eerste(BROEK);
  assert.equal(els.kop.textContent, "Pro will likely place 5 of 9 joints"); assert.deepEqual([leven(), erbij, els.benen, tikken.size], [[], [], undefined, 0]); goed("schakelaar uit: niets extra geladen, gerekend of getoond");

  pagina(true); assert.deepEqual(erbij, ["spreid.js", "spreid-pagina.js"]); await kies(BROEK); assert.deepEqual(leven(), ["werker.js"]); eerste(BROEK);
  assert.equal(els.kop.textContent, "Pro will likely place 5 of 9 joints"); assert.equal(els.uit.hidden, false); assert.deepEqual(leven(), ["werker-spreid.js"]); assert.match(els.benenstand.textContent, /You can keep using/); goed("schakelaar aan: de eerste uitslag staat er voordat de tweede begint");
  const w = werkers.at(-1), uit = S.reken("e.vrm", w.m.buf, BH.lees, GC, (stap, van) => w.onmessage({ data: { stap, van } })); assert.match(els.benenstop.textContent, /step 5 of 5/); w.onmessage({ data: { uit } });
  const kop = els.benenkop.textContent, alles = tekst(els.benen); assert.match(kop, /^With the legs 1[05] degrees apart: likely [789] of 9$/); assert.match(els.benenstand.textContent, /both knees/); assert.match(alles, /J_Bip_L_UpperLeg.*Figure from rig/s); assert.match(alles, /less sure than the first/); assert.equal(els.benenstop.hidden, true); assert.deepEqual([leven(), tikken.size], [[], 0]); goed("de tweede uitslag: " + kop + " | " + els.benenstand.textContent);
  assert.deepEqual(geteld.at(-1), ["gewrichten-check-benen", { uitslag: "winst" }]);
  els.hoogte.value = "17"; els.hoogte.oninput(); assert.match(tekst(els.benen), / at 17 cm|At 17 cm/); goed("de schuif werkt ook op de tweede uitslag: " + els.benenkop.textContent); els.hoogte.value = "30";

  await kies(BROEK); assert.equal(els.benen.hidden, true); eerste(BROEK); const oud = werkers.at(-1); await kies(KAAL); assert.equal(oud.leeft, false); assert.deepEqual(leven(), ["werker.js"]); oud.onmessage({ data: { uit } }); assert.equal(els.benen.hidden, true); eerste(KAAL); assert.deepEqual([leven(), els.benen.hidden, tikken.size], [[], true, 0]); goed("een nieuw bestand stopt de tweede berekening, en een laat antwoord telt niet");
  await kies(BROEK); eerste(BROEK); els.benenstop.onclick(); assert.deepEqual([leven(), tikken.size, els.uit.hidden], [[], 0, false]); assert.match(els.benenstand.textContent, /You stopped/); els.hoogte.oninput(); assert.match(els.benenstand.textContent, /You stopped/); goed("de knop stopt alleen de tweede");
  await kies(BROEK); eerste(BROEK); nu += 181000; [...tikken.values()].forEach((f) => f()); assert.deepEqual([leven(), tikken.size], [[], 0]); assert.match(els.benenstand.textContent, /did not finish/); goed("na 3 minuten stopt hij zelf");
  await kies(BROEK); eerste(BROEK); werkers.at(-1).onmessage({ data: { mis: true } }); assert.match(els.benenstand.textContent, /still stands/); goed("gaat het mis, dan blijft de eerste uitslag staan");
  await kies(BROEK); eerste(BROEK); werkers.at(-1).onmessage({ data: { uit: { soort: "stof" } } }); assert.match(els.benenkop.textContent, /can't tell/); assert.match(els.benenstand.textContent, /15 degrees apart: .*don't count on extra joints/); assert.doesNotMatch(tekst(els.benenkop) + els.benenstand.textContent, /likely/); goed("lange jas: " + els.benenkop.textContent);
  await kies(BROEK); eerste(BROEK); const m = GC.meet(BH.lees("e.vrm", BROEK).stukken); werkers.at(-1).onmessage({ data: { uit: { ...uit, fijn: m, grof: m } } }); assert.match(els.benenstand.textContent, /no extra joints/); goed("geen verschil: " + els.benenstand.textContent);

  /* ---------- 3. echte figuren, niet in de repo ---------- */
  Date.now = echt.nu;
  const map = process.argv[2] || "C:/Users/thijs/Projects/dortus-uitgaven/gewrichten-check-modellen"; // [bestand, wat er hoort te komen op 30 cm: soort, of [hoek, uitslag]]
  for (const [f, hoort] of [["Sakurada_Fumiriya.vrm", [10, "111111111"]], ["AvatarSample_A.vrm", [15, "000110111"]], ["AvatarSample_B.vrm", "stof"], ["AvatarSample_C.vrm", "stof"], ["D.glb", "niet nodig"], ["E.glb", "niet nodig"], ["F.glb", "niet nodig"], ["avatar_g.glb", "niet nodig"], ["Victoria_Rubin.vrm", "niet nodig"], ["Sendagaya_Shino.vrm", "niet nodig"]]) {
    const p = path.join(map, f); if (!fs.existsSync(p)) { console.log("overgeslagen, niet gevonden:", f); continue; }
    if (global.gc) global.gc();
    const b = fs.readFileSync(p), t0 = performance.now(), r = doe(b.buffer.slice(b.byteOffset, b.byteOffset + b.length)), kreeg = r.t ? [r.p.hoek, rijtje(r.t.uit)] : r.soort;
    assert.deepEqual(kreeg, hoort, f); goed(`${f.padEnd(24)} ${((performance.now() - t0) / 1000).toFixed(1)} s ${JSON.stringify(kreeg)}${r.t ? ` was ${r.t.n0}, kleiner: ${r.p.kleiner}, opzij ${Math.round(r.p.opzij * 300)} mm` : ""}`);
  }
  console.log(`alles goed, geheugen hooguit ${Math.round(process.resourceUsage().maxRSS / 1024)} MB`); process.exit(0);
})().catch((e) => { console.error("MIS", e.message); process.exit(1); });
