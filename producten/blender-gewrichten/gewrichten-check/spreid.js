/* Rekendeel van de tweede uitslag: dezelfde figuur met de benen uit elkaar. Geen DOM; worker, browser en node.
 *   Spreid.zet(buf, graden)            nieuw GLB-bestand in het geheugen, benen naar buiten, voetzolen vlak; null als dat hier niet kan
 *   Spreid.band(voor, na, gestel)      hangt er na het spreiden nog stof tussen de benen (lange jas of rok)?
 *   Spreid.nodig(meting, uitslag)      heeft een tweede uitslag zin? Alleen VRoid, en alleen als een knie of heup vastzit door de benen
 *   Spreid.reken(naam, buf, lees, G, meld)   alles achter elkaar, voor de worker
 *   Spreid.tweede(eerste, proeven, mm, oordeel)   de uitslag bij een hoogte, meteen
 * Het bestand wordt verdraaid met zijn eigen botten en gewichten, lineair gemengd zoals de Armature-modifier van Blender.
 * Zo leest lezer.js het zonder wijziging. Herkomst: ../proef-benen-los/houding.js (E51). */
(function (root, maak) {
  if (typeof module === "object" && module.exports) module.exports = maak();
  else root.Spreid = maak();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";
  const HOEKEN = [5, 10, 15]; // graden per been
  const LAAGST = 10; // kleinste hoek die we aanraden: 5 is niet in Blender geprobeerd. Lukt 5 daar ook, zet hier dan 5
  const GROF = 270; // tweede blokjesmaat: een knie of heup telt alleen als hij bij beide maten loskomt

  /* ---------- matrices (kolommen, zoals glTF) ---------- */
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
  const punt = (m, x, y, z) => [m[0] * x + m[4] * y + m[8] * z + m[12], m[1] * x + m[5] * y + m[9] * z + m[13], m[2] * x + m[6] * y + m[10] * z + m[14]];
  function omZ(p, graden) { // draaien om de voor-achteras door een punt
    const c = Math.cos((graden * Math.PI) / 180), s = Math.sin((graden * Math.PI) / 180), [x, y] = p;
    return [c, s, 0, 0, -s, c, 0, 0, 0, 0, 1, 0, x - c * x + s * y, y - s * x - c * y, 0, 1];
  }

  /* ---------- de houding ---------- */
  const DEEL = ["UpperLeg", "LowerLeg", "Foot"];
  function open(buf) {
    const dv = new DataView(buf); let p = 12, js = null, bin = -1;
    while (p + 8 <= buf.byteLength) {
      const l = dv.getUint32(p, true), typ = dv.getUint32(p + 4, true);
      if (typ === 0x4e4f534a) js = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, p + 8, l))); else if (typ === 0x004e4942 && bin < 0) bin = p + 8;
      p += 8 + l;
    }
    return { js, bin };
  }
  function zet(bron, graden) {
    const { js, bin } = open(bron), N = (js && js.nodes) || [], skins = (js && js.skins) || [];
    if (bin < 0 || !skins.length) return null;
    const bot = {}; // alleen het skelet van VRoid Studio: daar kennen we de namen en is de voorspelling mee vergeleken
    for (const k of "LR") for (const d of DEEL) { const i = N.findIndex((n) => n.name === `J_Bip_${k}_${d}`); if (i < 0) return null; bot[k + d] = i; }
    const uit = bron.slice(0), dv = new DataView(uit);
    const ouder = new Array(N.length).fill(-1); N.forEach((n, i) => (n.children || []).forEach((c) => { ouder[c] = i; }));
    const W = [], wm = (i) => W[i] || (W[i] = ouder[i] < 0 ? trs(N[i]) : maal(wm(ouder[i]), trs(N[i]))); N.forEach((_, i) => wm(i));
    const kop = (i) => [W[i][12], W[i][13], W[i][14]], heup = { L: kop(bot.LUpperLeg), R: kop(bot.RUpperLeg) }, mid = (heup.L[0] + heup.R[0]) / 2;
    const D = N.map(() => I), onder = (i, m) => { D[i] = maal(m, D[i]); (N[i].children || []).forEach((c) => onder(c, m)); };
    for (const k of "LR") {
      const kant = Math.sign(heup[k][0] - mid), voet = bot[k + "Foot"];
      if (!kant || !(kop(voet)[1] < heup[k][1])) return null; // benen niet links en rechts van het midden, of niet rechtop
      onder(voet, omZ(kop(voet), -kant * graden)); // eerst de voet terug, dan het hele been naar buiten
      onder(bot[k + "UpperLeg"], omZ(heup[k], kant * graden));
    }
    const MAAT = { 5121: 1, 5123: 2, 5125: 4, 5126: 4 }, NC = { VEC3: 3, VEC4: 4, MAT4: 16 };
    const plek = (a, i, c) => { const v = js.bufferViews[a.bufferView], m = MAAT[a.componentType]; return bin + (v.byteOffset || 0) + (a.byteOffset || 0) + i * (v.byteStride || NC[a.type] * m) + c * m; };
    const lees = (a, i, c) => { const p = plek(a, i, c), t = a.componentType; return t === 5126 ? dv.getFloat32(p, true) : t === 5125 ? dv.getUint32(p, true) : t === 5123 ? dv.getUint16(p, true) / (a.normalized ? 65535 : 1) : dv.getUint8(p) / (a.normalized ? 255 : 1); };
    const schrijf = (a, i, c, x) => dv.setFloat32(plek(a, i, c), x, true), kan = (a) => a && a.bufferView !== undefined && !a.sparse && MAAT[a.componentType];
    if (!skins.every((s) => kan(js.accessors[s.inverseBindMatrices]) === 4)) return null;
    const ibm = skins.map((s) => s.joints.map((_, k) => Array.from({ length: 16 }, (_, c) => lees(js.accessors[s.inverseBindMatrices], k, c))));
    const M = skins.map((s, i) => maal(W[s.joints[0]], ibm[i][0])), klaar = new Set(); // van bindruimte naar de scene
    for (const n of N) if (n.mesh !== undefined && n.skin !== undefined) for (const pr of js.meshes[n.mesh].primitives) {
      const A = pr.attributes, P = js.accessors[A.POSITION], J = js.accessors[A.JOINTS_0], G = js.accessors[A.WEIGHTS_0];
      if (klaar.has(A.POSITION)) continue;
      if (kan(P) !== 4 || !kan(J) || !kan(G)) return null;
      klaar.add(A.POSITION);
      const joints = skins[n.skin].joints, m = M[n.skin], mi = inv(m), los = joints.map((j) => D[j] !== I);
      for (let i = 0; i < P.count; i++) {
        const b = [], g = []; let raak = false, som = 0;
        for (let c = 0; c < 4; c++) { const w = lees(G, i, c); if (!(w > 0)) continue; const j = lees(J, i, c); b.push(D[joints[j]]); g.push(w); som += w; raak = raak || los[j]; }
        if (!raak) continue; // dit punt hangt niet aan een been
        const p = punt(m, lees(P, i, 0), lees(P, i, 1), lees(P, i, 2)), q = [0, 0, 0];
        b.forEach((d, c) => { const r = punt(d, p[0], p[1], p[2]); for (let e = 0; e < 3; e++) q[e] += (g[c] * r[e]) / som; });
        punt(mi, q[0], q[1], q[2]).forEach((x, c) => schrijf(P, i, c, x));
      }
    }
    // botten mee: de bindmatrices, en van elk bot dat bewoog de eigen matrix
    skins.forEach((s, si) => s.joints.forEach((j, k) => { if (D[j] !== I) maal(ibm[si][k], inv(maal(inv(M[si]), maal(D[j], M[si])))).forEach((x, c) => schrijf(js.accessors[s.inverseBindMatrices], k, c, x)); }));
    const W2 = W.map((w, i) => maal(D[i], w));
    N.forEach((n, i) => { if (D[i] === I) return; const l = ouder[i] < 0 ? W2[i] : maal(inv(W2[ouder[i]]), W2[i]); delete n.translation; delete n.rotation; delete n.scale; n.matrix = l; });
    const kopje = new TextEncoder().encode(JSON.stringify(js)), nk = Math.ceil(kopje.length / 4) * 4, rest = new Uint8Array(uit, bin - 8), nieuw = new Uint8Array(20 + nk + rest.length), h = new DataView(nieuw.buffer);
    [0x46546c67, 2, nieuw.length, nk, 0x4e4f534a].forEach((x, i) => h.setUint32(i * 4, x, true));
    nieuw.fill(32, 20 + kopje.length, 20 + nk); nieuw.set(kopje, 20); nieuw.set(rest, 20 + nk);
    const been = Math.abs(heup.L[1] - kop(bot.LFoot)[1]);
    return { buf: nieuw.buffer, gestel: { mid, dij: (heup.L[1] + kop(bot.LLowerLeg)[1]) / 2, knie: kop(bot.LLowerLeg)[1], enkel: kop(bot.LFoot)[1], opzij: been * Math.sin((graden * Math.PI) / 180) } };
  }

  /* ---------- lange jas of rok? ----------
   * Gemeten bij 15 graden op de tien figuren van LEESMIJ.md. Stof die onder de knie nog over het midden loopt: broeken 0 driehoeken,
   * lange jassen 29 en 30. Rek onder de halve dij, bij 30 cm: broeken 0 en 7 mm, lange jassen 24 en 26 mm. */
  const REK = 0.04; // 12 mm bij 30 cm
  function band(voor, na, gestel) {
    const hoog = maten(voor).hoog;
    for (let s = 0; s < na.length; s++) {
      const P = na[s].punten, Q = voor[s].punten, D = na[s].driehoeken;
      for (let t = 0; t < D.length; t += 3) {
        const v = [D[t] * 3, D[t + 1] * 3, D[t + 2] * 3], top = Math.max(P[v[0] + 1], P[v[1] + 1], P[v[2] + 1]);
        if (top >= gestel.dij) continue;
        const x = v.map((i) => P[i] - gestel.mid);
        if (top < gestel.knie && Math.min(...x) < 0 && Math.max(...x) > 0) return true;
        for (let e = 0; e < 3; e++) {
          const a = v[e], b = v[(e + 1) % 3], l = Math.hypot(P[a] - P[b], P[a + 1] - P[b + 1], P[a + 2] - P[b + 2]);
          if (l > REK * hoog && l > 1.5 * Math.hypot(Q[a] - Q[b], Q[a + 1] - Q[b + 1], Q[a + 2] - Q[b + 2])) return true;
        }
      }
    }
    return false;
  }
  function maten(stukken) { let lo = 1 / 0, hi = -1 / 0; for (const s of stukken) for (let i = 1; i < s.punten.length; i += 3) { const y = s.punten[i]; if (y < lo) lo = y; if (y > hi) hi = y; } return { hoog: hi - lo }; }

  /* ---------- wanneer proberen, en wat is de uitslag ---------- */
  const BEEN = /HIP|KNEE/, WINST = 2; // minder dan twee knieen of heupen erbij noemen we geen verschil
  const nodig = (meting, uit) => meting.vroid && uit.some((g) => BEEN.test(g.naam) && g.reden === "benen");
  const RUIM = 400; // de hoek kiezen we op de grootste maat van de schuif, dan verspringt hij niet onder het schuiven
  const benen = (uit) => uit.filter((g) => BEEN.test(g.naam) && g.ja).length;
  /* lees = BoneHeat.lees, G = GewrichtenCheck. Geeft {soort: "kan-niet" | "stof" | "klaar", ...}; meld(stap, van) na elke stap. */
  function reken(naam, buf, lees, G, meld) {
    const van = HOEKEN.length + 2, zeg = meld || (() => {}); let stap = 0;
    const proeven = {}, voor = lees(naam, buf).stukken, hoog0 = maten(voor).hoog;
    const doe = (hoek, stukken, fijn) => { const m = G.meet(stukken, { fijn }); zeg(++stap, van); return m; };
    for (const hoek of HOEKEN.slice().sort((a, b) => b - a)) { // de grootste eerst: daaraan zien we of er stof tussen de benen hangt
      const r = zet(buf, hoek);
      if (!r) return { soort: "kan-niet" };
      const st = lees("x.glb", r.buf).stukken;
      if (!stap) { zeg(++stap, van); if (band(voor, st, r.gestel)) return { soort: "stof" }; }
      proeven[hoek] = { hoek, fijn: doe(hoek, st, G.FIJN), rek: maten(st).hoog / hoog0, opzij: r.gestel.opzij / hoog0 };
    }
    const los = (h) => benen(G.oordeel(proeven[h].fijn, RUIM)), mag = HOEKEN.filter((h) => h >= LAAGST), top = Math.max(...mag.map(los)), beste = proeven[mag.find((h) => los(h) === top)];
    beste.grof = G.meet(lees("x.glb", zet(buf, beste.hoek).buf).stukken, { fijn: GROF }); zeg(van, van);
    return { soort: "klaar", ...beste, kleiner: HOEKEN.filter((h) => h < beste.hoek && los(h) >= top) };
  }
  /* Nek, schouders en ellebogen houden de eerste uitslag: daar verandert het spreiden niets aan. */
  function tweede(eerste, proef, mm, oordeel) {
    const een = oordeel(eerste, mm), a = oordeel(proef.fijn, mm * proef.rek), b = oordeel(proef.grof, mm * proef.rek);
    const uit = een.map((g, i) => (BEEN.test(g.naam) ? { ...a[i], ja: a[i].ja && b[i].ja, reden: a[i].reden || b[i].reden } : { ...g, plek: a[i].plek || g.plek }));
    const n0 = een.filter((g) => g.ja).length, n = uit.filter((g) => g.ja).length;
    return { uit, n0, n, winst: n - n0 >= WINST, erbij: uit.filter((g, i) => g.ja && !een[i].ja).map((g) => g.naam), nogNiet: uit.filter((g) => BEEN.test(g.naam) && !g.ja).map((g) => g.naam) };
  }
  return { zet, band, nodig, reken, tweede, HOEKEN, LAAGST, GROF };
});
