/* E51: zet een VRM of GLB in een andere houding met zijn eigen botten en gewichten, en geeft een gewoon GLB-bestand terug
 * in het geheugen (punten, bindmatrices en botten samen verplaatst). Zo leest lezer.js van de gewrichten-check het zonder
 * wijziging. Lineair gemengd, net als de Armature-modifier van Blender (Preserve Volume uit).
 *   houding(buf, {been: graden naar buiten per been, voet: true = voetzool blijft vlak, arm: graden omlaag,
 *                 kier: mm vrij tot het midden onder het kruis, smal: deel dat de broek dunner wordt, mm: hoogte figuur}) */
"use strict";
const I = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1];
const maal = (a, b) => { const o = new Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) { let s = 0; for (let k = 0; k < 4; k++) s += a[k * 4 + r] * b[c * 4 + k]; o[c * 4 + r] = s; } return o; };
function inv(m) { // affien
  const d = m[0] * (m[5] * m[10] - m[9] * m[6]) - m[4] * (m[1] * m[10] - m[9] * m[2]) + m[8] * (m[1] * m[6] - m[5] * m[2]);
  const a = [(m[5] * m[10] - m[9] * m[6]) / d, (m[9] * m[2] - m[1] * m[10]) / d, (m[1] * m[6] - m[5] * m[2]) / d, 0, (m[8] * m[6] - m[4] * m[10]) / d, (m[0] * m[10] - m[8] * m[2]) / d, (m[4] * m[2] - m[0] * m[6]) / d, 0,
    (m[4] * m[9] - m[8] * m[5]) / d, (m[8] * m[1] - m[0] * m[9]) / d, (m[0] * m[5] - m[4] * m[1]) / d, 0, 0, 0, 0, 1];
  for (let r = 0; r < 3; r++) a[12 + r] = -(a[r] * m[12] + a[4 + r] * m[13] + a[8 + r] * m[14]);
  return a;
}
function trs(n) {
  if (n.matrix) return n.matrix;
  const [x, y, z, w] = n.rotation || [0, 0, 0, 1], s = n.scale || [1, 1, 1], t = n.translation || [0, 0, 0];
  return [(1 - 2 * (y * y + z * z)) * s[0], 2 * (x * y + z * w) * s[0], 2 * (x * z - y * w) * s[0], 0, 2 * (x * y - z * w) * s[1], (1 - 2 * (x * x + z * z)) * s[1], 2 * (y * z + x * w) * s[1], 0,
    2 * (x * z + y * w) * s[2], 2 * (y * z - x * w) * s[2], (1 - 2 * (x * x + y * y)) * s[2], 0, t[0], t[1], t[2], 1];
}
const punt = (m, p) => [m[0] * p[0] + m[4] * p[1] + m[8] * p[2] + m[12], m[1] * p[0] + m[5] * p[1] + m[9] * p[2] + m[13], m[2] * p[0] + m[6] * p[1] + m[10] * p[2] + m[14]];
function omZ(plek, graden) { // draaien om de voor-achteras door een punt
  const c = Math.cos(graden * Math.PI / 180), s = Math.sin(graden * Math.PI / 180), [x, y] = plek;
  return [c, s, 0, 0, -s, c, 0, 0, 0, 0, 1, 0, x - c * x + s * y, y - s * x - c * y, 0, 1];
}

function houding(bron, o) {
  const b = Buffer.from(bron), nj = b.readUInt32LE(12), js = JSON.parse(b.subarray(20, 20 + nj).toString("utf8")), van = 20 + nj + 8;
  const N = js.nodes, ouder = new Array(N.length).fill(-1); N.forEach((n, i) => (n.children || []).forEach((c) => { ouder[c] = i; }));
  const W = []; const wm = (i) => W[i] || (W[i] = ouder[i] < 0 ? trs(N[i]) : maal(wm(ouder[i]), trs(N[i]))); N.forEach((_, i) => wm(i));
  const bot = (naam) => { const i = N.findIndex((n) => n.name === "J_Bip_" + naam); if (i < 0) throw new Error("bot ontbreekt: " + naam); return i; };
  const kop = (i) => [W[i][12], W[i][13], W[i][14]];
  const D = N.map(() => I); // wat elk bot doet, in scenecoordinaten
  const onder = (i, m) => { D[i] = maal(m, D[i]); (N[i].children || []).forEach((c) => onder(c, m)); };
  const heup = { L: kop(bot("L_UpperLeg")), R: kop(bot("R_UpperLeg")) }, mid = (heup.L[0] + heup.R[0]) / 2, kant = { L: Math.sign(heup.L[0] - mid), R: Math.sign(heup.R[0] - mid) };
  for (const k of "LR") {
    if (o.been) {
      const dij = bot(k + "_UpperLeg"), voet = bot(k + "_Foot"), t = omZ(kop(dij), kant[k] * o.been);
      if (o.voet) onder(voet, omZ(kop(voet), -kant[k] * o.been)); // eerst de voet terug, dan het hele been naar buiten
      onder(dij, t);
    }
    if (o.arm) { const a = bot(k + "_UpperArm"); onder(a, omZ(kop(a), -kant[k] * o.arm)); }
  }
  const lees = (a, i, c) => { // een getal uit accessor a
    const v = js.bufferViews[a.bufferView], n = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4, MAT4: 16 }[a.type], m = { 5121: 1, 5123: 2, 5125: 4, 5126: 4 }[a.componentType], p = van + (v.byteOffset || 0) + (a.byteOffset || 0) + i * (v.byteStride || n * m) + c * m;
    return a.componentType === 5126 ? b.readFloatLE(p) : a.componentType === 5125 ? b.readUInt32LE(p) : a.componentType === 5123 ? b.readUInt16LE(p) / (a.normalized ? 65535 : 1) : b[p] / (a.normalized ? 255 : 1);
  };
  const zet = (a, i, c, x) => { const v = js.bufferViews[a.bufferView], n = a.type === "MAT4" ? 16 : 3; b.writeFloatLE(x, van + (v.byteOffset || 0) + (a.byteOffset || 0) + i * (v.byteStride || n * 4) + c * 4); };
  const info = { verplaatst: 0, meest: 0 }, gedaan = new Set(), stof = [];
  let lo = 1 / 0, hi = -1 / 0;
  const alle = N.filter((n) => n.mesh !== undefined && n.skin !== undefined);
  // hoogte van het figuur, om mm om te rekenen (en voor de schaal na het spreiden)
  const bijSkin = js.skins.map((s) => { const a = js.accessors[s.inverseBindMatrices]; return s.joints.map((j, k) => Array.from({ length: 16 }, (_, c) => lees(a, k, c))); });
  const M = js.skins.map((s, i) => maal(W[s.joints[0]], bijSkin[i][0])); // van bindruimte naar de scene
  for (const n of alle) for (const pr of js.meshes[n.mesh].primitives) { const a = js.accessors[pr.attributes.POSITION], idx = js.accessors[pr.indices]; for (let q = 0; q < idx.count; q += 3) { const i = lees(idx, q, 0), y = punt(M[n.skin], [0, 1, 2].map((c) => lees(a, i, c)))[1]; if (y < lo) lo = y; if (y > hi) hi = y; } }
  const eenMm = (hi - lo) / (o.mm || 300);
  const beenVan = {}; for (const k of "LR") for (const q of ["UpperLeg", "LowerLeg", "Foot", "ToeBase"]) { const i = bot(k + "_" + q); beenVan[i] = k; }
  const hoort = N.map((_, i) => { let q = i; while (q >= 0 && !beenVan[q]) q = ouder[q]; return q >= 0 ? beenVan[q] : null; });
  const as = {}; for (const k of "LR") as[k] = [heup[k], kop(bot(k + "_LowerLeg")), kop(bot(k + "_Foot"))];
  for (const n of alle) for (const pr of js.meshes[n.mesh].primitives) {
    const sleutel = pr.attributes.POSITION; if (gedaan.has(sleutel)) continue; gedaan.add(sleutel);
    const P = js.accessors[sleutel], J = js.accessors[pr.attributes.JOINTS_0], G = js.accessors[pr.attributes.WEIGHTS_0], sk = js.skins[n.skin], m = M[n.skin], mi = inv(m);
    for (let i = 0; i < P.count; i++) {
      let p = punt(m, [0, 1, 2].map((c) => lees(P, i, c))), som = 0; const q = [0, 0, 0], w = { L: 0, R: 0 }, g = [0, 1, 2, 3].map((c) => lees(G, i, c)), j = [0, 1, 2, 3].map((c) => sk.joints[lees(J, i, c)]), oud = p;
      for (let c = 0; c < 4; c++) if (hoort[j[c]]) w[hoort[j[c]]] += g[c];
      const k = w.L >= w.R ? "L" : "R";
      if (o.smal && w[k] > 0.5 && p[1] < heup[k][1]) { // naar de as van het been toe; hoger aan het been geleidelijk minder
        const [h, kn, vt] = as[k], hoog = p[1] > kn[1], a = hoog ? h : kn, z = hoog ? kn : vt, t = Math.max(0, Math.min(1, (p[1] - a[1]) / (z[1] - a[1])));
        if (p[1] > vt[1]) { const f = 1 - o.smal * Math.min(1, (h[1] - p[1]) / (0.25 * (h[1] - kn[1]))); p = [a[0] + (z[0] - a[0]) * t + (p[0] - a[0] - (z[0] - a[0]) * t) * f, p[1], a[2] + (z[2] - a[2]) * t + (p[2] - a[2] - (z[2] - a[2]) * t) * f]; }
      }
      if (o.kier && w[k] > 0.3 && p[1] < heup[k][1] - 0.047 * (hi - lo) && (p[0] - mid) * kant[k] < o.kier * eenMm) p = [mid + kant[k] * o.kier * eenMm, p[1], p[2]];
      for (let c = 0; c < 4; c++) if (g[c] > 0) { const r = punt(D[j[c]], p); som += g[c]; for (let d = 0; d < 3; d++) q[d] += g[c] * r[d]; }
      const uit = som > 0 ? q.map((x) => x / som) : p, ver = Math.hypot(uit[0] - oud[0], uit[1] - oud[1], uit[2] - oud[2]);
      if (ver > 1e-6) { info.verplaatst++; info.meest = Math.max(info.meest, ver / eenMm); const r = punt(mi, uit); for (let d = 0; d < 3; d++) zet(P, i, d, r[d]); }
    }
  }
  js.skins.forEach((s, si) => { const a = js.accessors[s.inverseBindMatrices], mi = inv(M[si]); s.joints.forEach((j, k) => { if (D[j] === I) return; const d = maal(mi, maal(D[j], M[si])), r = maal(bijSkin[si][k], inv(d)); for (let c = 0; c < 16; c++) zet(a, k, c, r[c]); }); });
  // botten mee: nieuwe wereldmatrix, en daaruit de eigen matrix van elk bot
  const W2 = W.map((w, i) => maal(D[i], w));
  N.forEach((n, i) => { if (D[i] === I && (ouder[i] < 0 || D[ouder[i]] === I)) return; const l = ouder[i] < 0 ? W2[i] : maal(inv(W2[ouder[i]]), W2[i]); delete n.translation; delete n.rotation; delete n.scale; n.matrix = l; });
  let kopje = Buffer.from(JSON.stringify(js), "utf8"); if (kopje.length % 4) kopje = Buffer.concat([kopje, Buffer.alloc(4 - (kopje.length % 4), 32)]);
  const h = Buffer.alloc(20); h.writeUInt32LE(0x46546c67, 0); h.writeUInt32LE(2, 4); h.writeUInt32LE(20 + kopje.length + b.length - (van - 8), 8); h.writeUInt32LE(kopje.length, 12); h.writeUInt32LE(0x4e4f534a, 16);
  const klaar = Buffer.concat([h, kopje, b.subarray(van - 8)]);
  return { buf: klaar.buffer.slice(klaar.byteOffset, klaar.byteOffset + klaar.length), info, eenMm, hoog: hi - lo, mid };
}
module.exports = { houding };
