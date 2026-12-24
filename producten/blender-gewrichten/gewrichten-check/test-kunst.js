/* node test-kunst.js                kapotte en vreemde bestanden: komt er steeds een nette uitslag of melding?
 * node test-kunst.js schrijf MAP    zet proefbestanden klaar om in de pagina te slepen
 * Alle figuren worden hier uit bollen en buizen gemaakt. Zelf gemaakt, dus zonder rechten van anderen. */
const fs = require("fs"), path = require("path"), BH = require("./lezer.js"), GC = require("./gewrichten.js");
// omwentelingsvorm langs een lijn a naar b; ringen = [plaats 0..1, straal], z = platter of dikker van voor naar achter
function buis(a, b, ringen, plat = 1, n = 16) {
  const P = [], T = [], d = [0, 1, 2].map((c) => b[c] - a[c]), l = Math.hypot(...d), w = d.map((x) => x / l), u = Math.abs(w[1]) > 0.8 ? [1, 0, 0] : [0, 1, 0], v = [0, 0, 1];
  for (const [t, r] of ringen) for (let i = 0; i < n; i++) { const h = (2 * Math.PI * i) / n; P.push([0, 1, 2].map((c) => a[c] + d[c] * t + r * (Math.cos(h) * u[c] + plat * Math.sin(h) * v[c]))); }
  for (let k = 0; k + 1 < ringen.length; k++) for (let i = 0; i < n; i++) { const p = k * n + i, q = k * n + ((i + 1) % n); T.push([p, q, p + n], [q, q + n, p + n]); }
  const z = (ringen.length - 1) * n; for (let i = 1; i + 1 < n; i++) T.push([0, i, i + 1], [z, z + i, z + i + 1]);
  return { P, T };
}
const bol = (m, r, plat = 1) => buis([m[0], m[1] - r, m[2]], [m[0], m[1] + r, m[2]], [0, 0.07, 0.2, 0.35, 0.5, 0.65, 0.8, 0.93, 1].map((t) => [t, Math.max(0.002, r * Math.sqrt(1 - (2 * t - 1) ** 2))]), plat);
const lid = (a, b, r0, r1) => buis(a, b, [[-0.04, r0 * 0.6], [0, r0], [0.5, (r0 + r1) / 2], [1, r1], [1.04, r1 * 0.6]]);
const HOOFD = [["C_Hips", 0, 0.98], ["C_Neck", 0, 1.42], ["C_Head", 0, 1.5]], ZIJ = [["UpperArm", 0.17, 1.36], ["LowerArm", 0.43, 1.36], ["Hand", 0.67, 1.36], ["UpperLeg", 0.1, 0.92], ["LowerLeg", 0.11, 0.5], ["Foot", 0.11, 0.08]];
const BOT = HOOFD.concat(...[["L", 1], ["R", -1]].map(([k, s]) => ZIJ.map(([n, x, y]) => [k + "_" + n, s * x, y])));
function lijf(jas) {
  const D = [bol([0, 1.64, 0], 0.13), buis([0, 1.38, 0], [0, 1.56, 0], [[0, 0.045], [1, 0.045]]), buis([0, 0.86, 0], [0, 1.42, 0], [[0, 0.13], [0.15, 0.165], [0.5, 0.12], [0.85, 0.16], [1, 0.07]], 0.65)];
  for (const s of [1, -1]) D.push(lid([s * 0.12, 1.36, 0], [s * 0.43, 1.36, 0], 0.05, 0.042), lid([s * 0.43, 1.36, 0], [s * 0.67, 1.36, 0], 0.042, 0.032), bol([s * 0.72, 1.36, 0], 0.05),
    lid([s * 0.1, 0.92, 0], [s * 0.11, 0.5, 0], 0.08, 0.055), lid([s * 0.11, 0.5, 0], [s * 0.11, 0.08, 0], 0.055, 0.04), buis([s * 0.11, 0.045, -0.05], [s * 0.11, 0.045, 0.15], [[0, 0.03], [0.1, 0.044], [0.9, 0.044], [1, 0.03]]));
  if (jas) D.push(buis([0, 0.3, 0], [0, 1.1, 0], [[0, 0.24], [0.8, 0.17], [1, 0.13]], 0.8)); // lange jas: maakt de benen een stuk
  return D;
}
/* Voor de tweede uitslag (test-spreid.js): dezelfde figuur met een broek, en met botten in een keten en gewichten, zoals VRoid Studio ze maakt. */
function broek(wijd = 0.115) { // twee pijpen die elkaar van kruis tot enkel raken
  return lijf().concat([1, -1].map((s) => buis([s * 0.1, 0.12, 0], [s * 0.1, 0.9, 0], [[0, wijd], [0.95, wijd], [1, wijd * 0.9]], 0.9)));
}
function aankleden(o = {}) { // o.lijf: de delen; o.stof: nummer van het deel dat om beide benen hangt (jas of rok uit een stuk)
  const delen = o.lijf || lijf(), buf = figuur({ ...o, lijf: delen }), deel = delen.flatMap((d, i) => d.P.map(() => i)), midden = delen.map((d) => d.P.reduce((t, p) => t + p[0], 0) / d.P.length);
  const b = Buffer.from(buf), nj = b.readUInt32LE(12), j = JSON.parse(b.subarray(20, 20 + nj).toString()), bin = b.subarray(28 + nj), P = new Float32Array(new Uint8Array(bin.subarray(0, j.accessors[0].count * 12)).buffer), n = P.length / 3;
  const nr = (naam) => BOT.findIndex(([q]) => q === naam), J = new Uint16Array(n * 4), G = new Float32Array(n * 4);
  for (let i = 0; i < n; i++) {
    const [x, y] = [P[i * 3], P[i * 3 + 1]], m = midden[deel[i]], k = (Math.abs(m) > 0.05 ? m : x) > 0 ? "L_" : "R_", been = y > 0.5 ? "UpperLeg" : y > 0.1 ? "LowerLeg" : "Foot", zet = (c, naam, w) => { J[i * 4 + c] = nr(naam); G[i * 4 + c] = w; };
    if (deel[i] === o.stof) { const w = Math.min(1, Math.max(0, 0.5 + x / 0.3)); zet(0, "L_UpperLeg", w); zet(1, "R_UpperLeg", 1 - w); }
    else if (y < 0.9) zet(0, k + been, 1); else zet(0, Math.abs(x) > 0.67 ? k + "Hand" : Math.abs(x) > 0.43 ? k + "LowerArm" : Math.abs(x) > 0.17 ? k + "UpperArm" : y > 1.5 ? "C_Head" : "C_Hips", 1);
  }
  const keten = { LowerArm: "UpperArm", Hand: "LowerArm", LowerLeg: "UpperLeg", Foot: "LowerLeg" }, wortel = j.nodes[j.scenes[0].nodes[0]];
  for (const k of ["L_", "R_"]) for (const [kind, ouder] of Object.entries(keten)) {
    const a = nr(k + kind), q = nr(k + ouder); wortel.children = wortel.children.filter((c) => c !== a); (j.nodes[q].children = j.nodes[q].children || []).push(a);
    j.nodes[a].translation = BOT[a].slice(1).map((x, c) => x - BOT[q][c + 1]).concat(0);
  }
  const extra = [Buffer.from(J.buffer), Buffer.from(G.buffer)], A = j.meshes[0].primitives[0].attributes; let van = bin.length;
  extra.forEach((e, i) => { j.bufferViews.push({ buffer: 0, byteOffset: van, byteLength: e.length }); van += e.length; j.accessors.push({ bufferView: j.bufferViews.length - 1, componentType: i ? 5126 : 5123, count: n, type: "VEC4" }); A[i ? "WEIGHTS_0" : "JOINTS_0"] = j.accessors.length - 1; });
  j.buffers[0].byteLength = van;
  let kop = Buffer.from(JSON.stringify(j)); kop = Buffer.concat([kop, Buffer.alloc((4 - (kop.length % 4)) % 4, 32)]);
  const h = Buffer.alloc(20), c = Buffer.alloc(8); [0x46546c67, 2, 28 + kop.length + van, kop.length, 0x4e4f534a].forEach((x, i) => h.writeUInt32LE(x, i * 4)); c.writeUInt32LE(van, 0); c.writeUInt32LE(0x004e4942, 4);
  const u = Buffer.concat([h, kop, c, bin, ...extra]); return u.buffer.slice(u.byteOffset, u.byteOffset + u.length);
}
function figuur(o = {}) {
  const pos = [], ix = [];
  for (const d of o.lijf || lijf(o.jas)) { const b = pos.length / 3; d.P.forEach((p) => pos.push(...p)); d.T.forEach((t) => ix.push(...t.map((i) => i + b))); }
  const nodes = [], skins = [], roots = [], im = [], wortel = o.los || [0, 0, 0];
  for (const [, x, y] of BOT) im.push(1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, -x, -y, 0, 1);
  for (let k = 0; k < (o.aantal || 1); k++) {
    const j0 = nodes.length; BOT.forEach(([n, x, y]) => nodes.push({ name: o.naam ? o.naam(n, k) : "J_Bip_" + n, translation: [x, y, 0] }));
    nodes.push({ name: "Body", mesh: 0, ...(o.zonderSkelet ? {} : { skin: k }) });
    if (!o.zonderSkelet) skins.push({ joints: BOT.map((_, i) => j0 + i), inverseBindMatrices: 2 });
    nodes.push({ children: Array.from({ length: BOT.length + 1 }, (_, i) => j0 + i), translation: [k * (o.afstand || 2), 0, 0], ...(o.schaal ? { scale: o.schaal } : {}), ...(o.draai ? { rotation: o.draai } : {}) });
    roots.push(nodes.length - 1);
  }
  if (o.ding) { nodes.push({ name: "Cube", mesh: 0, translation: o.ding }); roots.push(nodes.length - 1); }
  const stuk = [Buffer.from(new Float32Array(pos).buffer), Buffer.from(new Uint32Array(ix).buffer), Buffer.from(new Float32Array(im).buffer)], bin = Buffer.concat(stuk);
  let van = 0; const bufferViews = stuk.map((s) => { const v = { buffer: 0, byteOffset: van, byteLength: s.length }; van += s.length; return v; });
  const lo = [0, 1, 2].map((c) => Math.fround(Math.min(...pos.filter((_, i) => i % 3 === c)))), hi = [0, 1, 2].map((c) => Math.fround(Math.max(...pos.filter((_, i) => i % 3 === c))));
  const j = { asset: { version: "2.0", generator: "Dortus test-kunst.js" }, scene: 0, scenes: [{ nodes: roots }], nodes, meshes: [{ primitives: [{ attributes: { POSITION: 0 }, indices: 1 }] }], ...(skins.length ? { skins } : {}),
    accessors: [{ bufferView: 0, componentType: 5126, count: pos.length / 3, type: "VEC3", min: lo, max: hi }, { bufferView: 1, componentType: 5125, count: ix.length, type: "SCALAR" }, { bufferView: 2, componentType: 5126, count: BOT.length, type: "MAT4" }], bufferViews, buffers: [{ byteLength: bin.length }] };
  if (o.pas) o.pas(j);
  let s = Buffer.from(JSON.stringify(j)); s = Buffer.concat([s, Buffer.alloc((4 - (s.length % 4)) % 4, 32)]);
  const h = Buffer.alloc(20), b = Buffer.alloc(8);
  [0x46546c67, 2, 28 + s.length + bin.length, s.length, 0x4e4f534a].forEach((x, i) => h.writeUInt32LE(x, i * 4)); b.writeUInt32LE(bin.length, 0); b.writeUInt32LE(0x004e4942, 4);
  const u = Buffer.concat([h, s, b, bin]); return u.buffer.slice(u.byteOffset, u.byteOffset + u.length);
}
const EEN = /There is more than one character/, VER = /lies far away from the character \(the part is called "Cube"\)/, LIG = /lying down, tilted or upside down/, q = Math.SQRT1_2;
// [naam, bestand, wat er hoort te komen: een patroon in de melding, of het aantal gewrichten bij 30 cm]
const PROEF = [
  ["figuur", () => figuur(), 9], ["figuur-lange-jas", () => figuur({ jas: 1 }), 5], ["schaal 100", () => figuur({ schaal: [100, 100, 100] }), 9], ["schaal 0,001", () => figuur({ schaal: [0.001, 0.001, 0.001] }), 9], ["gespiegeld", () => figuur({ schaal: [-1, 1, 1] }), 9],
  ["twee-figuren", () => figuur({ aantal: 2 }), EEN], ["twee op 30 m", () => figuur({ aantal: 2, afstand: 30 }), EEN], ["twee, namen met .001", () => figuur({ aantal: 2, naam: (n, k) => "J_Bip_" + n + (k ? ".001" : "") }), EEN], ["twee door elkaar", () => figuur({ aantal: 2, afstand: 0.3 }), EEN],
  ["voorwerp-ver-weg", () => figuur({ ding: [0, 60, 0] }), VER], ["voorwerp opzij, 5 m", () => figuur({ ding: [5, 0, 0] }), VER], ["liggend", () => figuur({ draai: [q, 0, 0, q] }), LIG], ["op zijn kop", () => figuur({ draai: [1, 0, 0, 0] }), LIG],
  ["heel breed, geen hoofd of benen", () => figuur({ lijf: [bol([0, 1.4, 0], 0.1), bol([90, 1.4, 90], 0.1)], naam: (n) => (/Arm|Hand/.test(n) ? "J_Bip_" + n : "x") }), /too big for this page/], ["plat vlak", () => figuur({ lijf: lijf().map((d) => ({ P: d.P.map((p) => [p[0], 1.3, p[2]]), T: d.T })) }), /completely flat/], ["zonder skelet", () => figuur({ zonderSkelet: 1 }), "geen botten"], ["vreemde botnamen", () => figuur({ naam: (n, k) => "bone_" + n.length }), "geen botten"],
  ["te veel driehoeken", () => figuur({ pas: (j) => { j.accessors[1].count = 1600000; } }), /triangles, too many/], ["leeg", () => new ArrayBuffer(0), /not a binary/], ["tekst", () => new TextEncoder().encode("dit is gewoon een tekstbestand, geen model").buffer, /not a binary/], ["half bestand", () => figuur().slice(0, 9000), /cut off/],
];
module.exports = { figuur, lijf, broek, aankleden, PROEF };
if (require.main === module) {
  if (process.argv[2] === "schrijf") {
    const map = process.argv[3]; fs.mkdirSync(map, { recursive: true });
    for (const [n, maak] of PROEF) if (/^(figuur|twee-figuren|voorwerp-ver-weg|liggend|figuur-lange-jas)$/.test(n)) { const b = Buffer.from(maak()); fs.writeFileSync(path.join(map, n + ".vrm"), b); console.log(n + ".vrm", Math.round(b.length / 1024), "kB"); }
  } else {
    let mis = 0;
    for (const [n, maak, hoort] of PROEF) {
      const t = performance.now(); let uit;
      try { const m = GC.meet(BH.lees("x.vrm", maak()).stukken); uit = m.herkend ? GC.oordeel(m, 300).filter((g) => g.ja).length : "geen botten"; } catch (e) { uit = e.netjes ? e.message : "KALE FOUT: " + e.message; }
      const ok = hoort instanceof RegExp ? hoort.test(uit) : hoort === uit; if (!ok) mis++;
      console.log(ok ? "goed" : "MIS ", n.padEnd(32), ((performance.now() - t) / 1000).toFixed(1) + " s", uit);
    }
    console.log(`${PROEF.length - mis} van ${PROEF.length} goed, geheugen hooguit ${Math.round(process.resourceUsage().maxRSS / 1024)} MB`); process.exit(mis ? 1 : 0);
  }
}
