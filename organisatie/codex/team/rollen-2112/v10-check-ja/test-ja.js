/* node test-ja.js SITEMAP TESTMAP [OUDE_PAGINA.JS]
 * SITEMAP = map van de site met de patch erop. TESTMAP = producten/blender-gewrichten/gewrichten-check (voor test-kunst.js).
 * Toetst: Japanse pagina, Japanse uitslagen en alle meldingen; en met OUDE_PAGINA.JS dat de Engelse pagina letter voor letter hetzelfde doet. */
const fs = require("fs"), path = require("path"), assert = require("assert");
const [SITE, TEST, OUD] = process.argv.slice(2).map((p) => path.resolve(p)), EN = path.join(SITE, "click-joints/joint-check"), JA = path.join(SITE, "ja/click-joints/joint-check");
const { figuur } = require(path.join(TEST, "test-kunst.js")), BH = require(path.join(EN, "lezer.js")), GC = require(path.join(EN, "gewrichten.js")), lees = (...p) => fs.readFileSync(path.join(...p), "utf8");
const goed = (n) => console.log("goed", n), echt = { setInterval, clearInterval, now: Date.now };
const JAPANS = /[\u3040-\u30ff\u4e00-\u9fff]/, ENGELS = /[A-Za-z]{2,} [a-z]{2,}/; // twee gewone Engelse woorden achter elkaar

function pagina(bron, taal) { // draait pagina.js in een namaakpagina
  const els = {}, werkers = [], geteld = []; let nu = 0, id = 0; const tikken = new Map();
  const el = () => ({ hidden: false, textContent: "", className: "", value: "30", width: 760, height: 860, kind: [], attr: {}, classList: { toggle() {} }, addEventListener(t, f) { this["on" + t] = f; }, setAttribute(k, v) { this.attr[k] = v; }, focus() {}, scrollIntoView() {}, append(...k) { this.kind.push(...k); }, getContext: () => new Proxy({}, { get: () => () => {}, set: () => true }) });
  const lijst = () => { const e = el(); let t = ""; Object.defineProperty(e, "textContent", { get: () => t, set: (v) => { t = v; e.kind = []; } }); return e; };
  const window = { addEventListener() {}, umami: { track: (n, d) => geteld.push([n, d]) } }, document = { getElementById: (i) => els[i] || (els[i] = i === "lijst" ? lijst() : el()), createElement: el };
  class Worker { constructor(u) { this.url = u; this.leeft = true; werkers.push(this); } postMessage() {} terminate() { this.leeft = false; } }
  const D8 = class extends Date { static now() { return nu; } };
  const draai = (code) => new Function("window", "document", "Worker", "GewrichtenCheck", "BoneHeat", "setInterval", "clearInterval", "Date", code)(window, document, Worker, GC, BH, (f) => { tikken.set(++id, f); return id; }, (i) => tikken.delete(i), D8);
  if (taal) draai(taal); draai(bron);
  const beeld = () => JSON.stringify({ stand: els.stand && [els.stand.textContent, els.stand.className], wacht: els.wacht && [els.wacht.textContent, els.wacht.hidden], kop: els.kop && els.kop.textContent, cm: els.cm && [els.cm.textContent, els.hoogte.attr], uit: els.uit && els.uit.hidden, anderrig: els.anderrig && els.anderrig.hidden, tip: els.tip && els.tip.hidden, metpro: els.metpro && els.metpro.hidden, lijst: els.lijst && els.lijst.kind.map((l) => [l.className, ...l.kind.map((x) => x.textContent)]), geteld });
  return { els, werkers, window, beeld, na: (s) => { nu += s * 1000; [...tikken.values()].forEach((f) => f()); },
    kies: async (name, size = 9, stuk) => { els.kies.onchange({ target: { files: [{ name, size, arrayBuffer: async () => { if (stuk) throw Error("x"); return new ArrayBuffer(9); } }] } }); await new Promise((r) => setTimeout(r, 3)); } };
}
// elke melding die lezer.js of gewrichten.js kan geven, met de invulling zoals de bezoeker hem krijgt
const meldingen = [...(lees(EN, "lezer.js") + lees(EN, "gewrichten.js")).matchAll(/throw fout\(\s*("(?:[^"\\]|\\.)*"|`[^]*?`\s*\))/g)].map((m) => m[1].startsWith('"') ? JSON.parse(m[1]) : m[1].replace(/\)$/, "").trim())
  .flatMap((s) => s[0] !== "`" ? [s] : /far away/.test(s) ? ["", ' (the part is called "Sword of light")'].map((d) => `Something in this file lies far away from the character${d}, so the check would go wrong. Remove it, export again and drop the new file here.`) : ["This model has more than 500,000 triangles, too many for this page. Export only the mesh that fails."])
  .filter((s) => !/^Please use a \.glb, \.obj/.test(s)); // kan hier niet: pagina.js laat alleen .vrm en .glb door
const modellen = ["", "jas", "rok", "broek"].map((o) => { try { return GC.meet(BH.lees("e.vrm", figuur(o ? { [o]: 1 } : {})).stukken); } catch (e) { return null; } }).filter(Boolean);
const nep = (reden, ja) => ({ ...modellen[0], nep: { reden, ja } }), oordeel0 = GC.oordeel; // elke reden een keer, ook die de zelfgemaakte figuren niet geven
GC.oordeel = (m, mm) => oordeel0(m, mm).map((g) => !m.nep ? g : ["dun", "kort"].includes(m.nep.reden) ? { ...g, ja: mm >= 350, reden: mm >= 350 ? null : m.nep.reden } : { ...g, ja: m.nep.ja, reden: m.nep.ja ? null : m.nep.reden });
const REDENEN = ["bot", "leeg", "benen", "haar", "vast", "romp", "dun", "kort"];

async function alles(p, zie) { // alle wegen door de pagina
  const { els, werkers } = p, laatste = () => werkers.at(-1);
  await p.kies("foto.png"); zie("fout bestand"); await p.kies("a.vrm", 151 * 1024 * 1024); zie("te groot"); await p.kies("a.vrm", 9, true); zie("niet te openen");
  await p.kies("a.vrm"); zie("begin"); p.na(12); zie("12 s"); p.na(180); zie("te lang");
  for (const fout of [...meldingen, "", "Iets onbekends uit een nieuwe versie"]) { await p.kies("a.vrm"); laatste().onmessage({ data: { fout } }); zie("melding: " + fout.slice(0, 50)); }
  await p.kies("a.vrm"); laatste().onmessage({ data: { start: true } }); laatste().onerror({ preventDefault() {} }); zie("halverwege");
  await p.kies("a.vrm"); laatste().onmessage({ data: { uit: { ...modellen[0], herkend: 0 } } }); zie("geen botten");
  for (const uit of [...modellen, { ...modellen[0], vroid: false }, ...REDENEN.map((r) => nep(r, false))]) {
    els.hoogte.value = "30"; await p.kies("a.vrm"); laatste().onmessage({ data: { uit } }); zie("uitslag");
    for (const h of ["17", "25", "40"]) { els.hoogte.value = h; els.hoogte.oninput(); zie("hoogte " + h); }
  }
}
(async () => {
  const nieuw = lees(EN, "pagina.js"), teksten = lees(JA, "teksten.js"); assert.ok(meldingen.length >= 13); goed(`${meldingen.length} meldingen uit de bron gehaald, ${modellen.length} zelfgemaakte figuren`);
  if (process.argv[4]) {
    const a = [], b = [], p = pagina(lees(OUD)), q = pagina(nieuw);
    await alles(p, (n) => a.push([n, p.beeld()])); await alles(q, (n) => b.push([n, q.beeld()]));
    assert.deepEqual(b, a); assert.deepEqual(q.werkers.map((w) => w.url), p.werkers.map((w) => w.url)); goed(`Engels: ${a.length} standen van de pagina letter voor letter gelijk aan de oude pagina.js`);
  }
  // zelfde namen als in pagina.js
  const w = {}; new Function("window", teksten)(w); const T = w.JOINT_CHECK_TEXT, blok = nieuw.slice(nieuw.indexOf("Object.assign({"), nieuw.indexOf("}, window.JOINT_CHECK_TEXT)")), namen = [...blok.matchAll(/^ {4}(\w+): /gm)].map((m) => m[1]);
  assert.ok(namen.length > 25); assert.deepEqual(Object.keys(T).sort(), [...namen].sort()); goed(`teksten.js heeft alle ${namen.length} namen, geen een te veel`);
  const zinnen = new Set(), p = pagina(nieuw, teksten), ruw = new Set();
  await alles(p, (n) => { const b = JSON.parse(p.beeld()); for (const z of [b.stand && b.stand[0], b.wacht && b.wacht[0], b.kop, ...(b.lijst || []).flatMap((l) => l.slice(1))]) if (z) { zinnen.add(z); if (!JAPANS.test(z) || ENGELS.test(z.replace(/「[^」]*」/g, "").replace(/VRoid Studio/g, ""))) ruw.add(n + ": " + z); } });
  assert.deepEqual([...ruw], []); goed(`Japans: ${zinnen.size} verschillende zinnen gezien, nergens Engels`);
  const kapot = T.kapot; for (const m of meldingen) if (!/too many|could not be read/.test(m)) assert.notEqual(T.melding(m), kapot, m); assert.match(T.melding(meldingen.find((m) => /Sword/.test(m))), /「Sword of light」/); goed("elke melding heeft een eigen Japanse zin, de naam van het deel komt mee");
  assert.ok(p.werkers.every((x) => x.url === "/click-joints/joint-check/werker.js") && fs.existsSync(path.join(SITE, p.werkers[0].url))); goed("de werker komt van het goede adres");
  // de pagina zelf
  const en = lees(EN, "index.html"), ja = lees(JA, "index.html"), ids = (t) => [...t.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]); assert.deepEqual(ids(ja), ids(en)); goed("zelfde id's in dezelfde volgorde als de Engelse pagina");
  const getal = (t, van) => (t.slice(t.indexOf(van)).replace(/<[^>]+>/g, " ").match(/\d+/g) || []); for (const g of ["79", "90", "13", "20", "30", "25"]) assert.ok(getal(ja, 'id="sure"').includes(g), g); goed("cijfers 79 van 90, 13 van 20, 30 en 25 cm staan er");
  const alt = (t) => [...t.matchAll(/<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"/g)].map((m) => m[1] + " " + m[2]).sort(); assert.deepEqual(alt(ja), alt(en)); assert.equal(alt(ja).length, 3); goed("hreflang heen en terug gelijk");
  for (const t of ["index.html", "teksten.js"]) assert.doesNotMatch(lees(JA, t), /macOS|3MF|AI|[\u2013\u2014]|プリントしました|カチッ/); goed("geen macOS, 3MF, AI, gedachtestreepje of printclaim");
  console.log("alles goed"); process.exit(0);
})().catch((e) => { console.error("MIS", e.message); process.exit(1); });
