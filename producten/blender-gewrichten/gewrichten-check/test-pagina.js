/* node test-pagina.js: draait pagina.js met een namaakpagina en namaakwerkers. Geen browser, dus geen toets van het uiterlijk. */
const fs = require("fs"), path = require("path"), assert = require("assert"), { figuur } = require("./test-kunst.js"), GC = require("./gewrichten.js"), BH = require("./lezer.js");
const els = {}, werkers = [], geteld = [], echt = { setInterval, clearInterval, now: Date.now }; let nu = 0, tikken = new Map(), id = 0;
const el = () => ({ hidden: false, textContent: "", className: "", value: "30", width: 760, height: 860, kind: [], classList: { toggle() {} }, addEventListener(t, f) { this["on" + t] = f; }, setAttribute() {}, focus() {}, scrollIntoView() {}, append(...k) { this.kind.push(...k); }, getContext: () => new Proxy({}, { get: () => () => {}, set: () => true }) });
Object.assign(globalThis, { GewrichtenCheck: GC, BoneHeat: BH, document: { getElementById: (i) => els[i] || (els[i] = el()), createElement: el }, window: { addEventListener() {}, umami: { track: (n, d) => geteld.push([n, d]) } },
  Worker: class { constructor() { this.leeft = true; werkers.push(this); } postMessage(m) { this.m = m; } terminate() { this.leeft = false; } } });
globalThis.setInterval = (f) => { tikken.set(++id, f); return id; }; globalThis.clearInterval = (i) => tikken.delete(i); Date.now = () => nu;
(0, eval)(fs.readFileSync(path.join(__dirname, "pagina.js"), "utf8"));
const even = () => new Promise((r) => setTimeout(r, 5)), bezig = () => werkers.filter((w) => w.leeft).length, na = (s) => { nu += s * 1000; [...tikken.values()].forEach((f) => f()); };
const kies = async (name, buf = new ArrayBuffer(9)) => { els.kies.onchange({ target: { files: [{ name, size: buf.byteLength, arrayBuffer: async () => buf }] } }); await even(); };
const goed = (n) => console.log("goed", n);
(async () => {
  await kies("a.vrm"); assert.equal(bezig(), 1); na(12);
  assert.equal(els.wacht.textContent, "Checking your character ... 12 s. Usually under half a minute, longer on a busy computer."); assert.equal(els.wacht.hidden, false); goed("de wachttekst telt mee: " + els.wacht.textContent);
  const oud = werkers[0]; await kies("b.vrm"); assert.equal(oud.leeft, false); assert.equal(bezig(), 1); assert.equal(tikken.size, 1); assert.match(els.wacht.textContent, / 0 s\./); goed("een tweede bestand stopt het eerste, en de teller begint opnieuw");
  oud.onmessage({ data: { fout: "oud" } }); assert.notEqual(els.stand.textContent, "oud"); goed("een laat antwoord van het eerste bestand telt niet meer");
  werkers[1].onmessage({ data: { fout: "This model has more than 500,000 triangles, too many for this page. Export only the mesh that fails." } });
  assert.equal(els.stand.textContent, "This character has more than 500,000 triangles, too many for this page. Export it again with fewer polygons."); assert.equal(bezig() + tikken.size, 0); assert.equal(els.wacht.hidden, true); goed("eigen melding bij te veel driehoeken, teller weg");
  await kies("c.vrm"); await kies("foto.png"); assert.equal(bezig(), 0); assert.match(els.stand.textContent, /\.vrm or \.glb/); goed("een fout bestand stopt het vorige ook");
  await kies("d.vrm"); na(181); assert.equal(bezig() + tikken.size, 0); assert.match(els.stand.textContent, /takes too long/); goed("na 3 minuten stoppen met uitleg");
  for (const [naam, o, n, tip] of [["figuur", {}, 9, true], ["figuur met lange jas", { jas: 1 }, 5, false]]) {
    await kies("e.vrm"); werkers.at(-1).onmessage({ data: { uit: GC.meet(BH.lees("e.vrm", figuur(o)).stukken) } });
    assert.equal(els.kop.textContent, `Pro will likely place ${n} of 9 joints`); assert.equal(els.uit.hidden, false); assert.equal(els.tip.hidden, tip); assert.equal(els.metpro.hidden, false); goed(`uitslag ${naam}: ${els.kop.textContent}`);
  }
  assert.deepEqual(geteld.at(-1), ["gewrichten-check-klaar", { aantal: 5, vroid: "ja" }]); goed("de meter krijgt alleen aantal en soort");
  console.log("alles goed"); process.exit(0);
})().catch((e) => { console.error("MIS", e.message); process.exit(1); });
