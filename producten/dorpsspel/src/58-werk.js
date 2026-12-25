// Een dag meewerken: het deel dat de werkplekken delen. De werkplekken zelf staan in 59-werk-<plek>.js.
// Een handeling is een los blok: water halen, kneden, slaan. Het verhaal zet ze op volgorde en laat er mensen tussendoor praten.
//   D.werk.start('smidse', 'slaan', { ronde: 1, klaar(u) {} })   ronde 1 doet iemand voor, 2 doe je zelf, 3 heeft één verrassing. u = { goed: 0 tot 2, ... }
//   D.werk.nu()     { plek, naam, ronde } of null           D.werk.keer('smidse', 'slaan')   hoe vaak hij af is
//   D.werk.doel()   [x, y, waar] voor de pijl, of null      D.werk.stop()                    breekt af zonder klaar te roepen
//   D.werk.uitleg() één korte zin: wat je nu moet doen, voor boven in beeld
//   D.werk.stand('bakkerij').etalage = 2                    wat je ziet als het werk gedaan is. Blijft bewaard.
// Alles wat bewaard moet blijven staat in S.werk en is gewone tekst en getallen. Na het laden: D.werk.hervat({ klaar }).
// Zo meld je een werkplek aan:
//   D.werk.maak('smidse', { stand: { rek: 0 }, doe: { slaan: { uitleg: 'Sla op de maat', waar: (d, M) => [x, y, 'smidse'], begin(d, M), tik(dt, d, M), kansen(k, d, M), onder(g, cx, cy, d, M), teken(g, cx, cy, d, M), stop(d, M) } },
//     tik(dt, stand, M), onder(g, cx, cy, stand, M), teken(g, cx, cy, stand, M) })                       d is het geheugen van deze handeling (d.ronde staat er al in)
//   Een handeling is af met D.werk.af({ goed: 2 }).
(() => {
  const M = D.motor, { S } = M, P = {}; let klaar = null, pauze = null;
  const B = () => { const b = S.werk = S.werk || {}; b.keer = b.keer || {}; b.stand = b.stand || {}; return b; }, nu = () => S.werk?.nu || null, blok = () => { const n = nu(); return n && P[n.plek]?.doe[n.naam]; };
  const W = D.werk = { P, nu, maak: (id, o) => { P[id] = o; }, stand: id => { const s = B().stand; return s[id] = s[id] || { ...(P[id]?.stand || {}) }; }, keer: (id, n) => S.werk?.keer?.[id + '.' + n] || 0,
    start: (plek, naam, o = {}) => { if (!P[plek]?.doe[naam]) throw new Error(`werk: ${plek}.${naam} bestaat niet`); W.stop(); klaar = o.klaar || null; pauze = o.tussen || null; B().nu = { plek, naam, ronde: o.ronde || 1, d: { ...(o.d || {}), ronde: o.ronde || 1 } }; blok().begin?.(nu().d, M); },
    hervat: (o = {}) => { klaar = o.klaar || klaar; pauze = o.tussen || pauze; const n = nu(); if (n) blok()?.hervat?.(n.d, M); return !!n; },
    // midden in een handeling wil het verhaal soms praten: start(..., { tussen(stuk, d) {} }). De handeling meldt tussen('haak1') en staat stil zolang wacht() waar is. Het verhaal roept verder().
    tussen: stuk => { const n = nu(); if (!n || !pauze) return false; n.wacht = stuk; pauze(stuk, n.d); return true; }, wacht: () => nu()?.wacht || null, verder: () => { const n = nu(); if (n) delete n.wacht; },
    stop: () => { const n = nu(); if (!n) return; blok()?.stop?.(n.d, M); S.werk.nu = null; klaar = null; },
    af: (u = {}) => { const n = nu(); if (!n) return; const f = klaar, k = B().keer, q = n.plek + '.' + n.naam; blok().stop?.(n.d, M); k[q] = (k[q] || 0) + 1; S.werk.nu = null; klaar = null; f?.({ goed: 1, ...u }); },
    doel: () => { const n = nu(); const p = n && blok().waar?.(n.d, M); return p ? p[2] && !R.WEG[p[2]] ? [p[0], p[1]] : p : null; }, uitleg: () => { const b = blok(); return b ? typeof b.uitleg === 'function' ? b.uitleg(nu().d, M) : b.uitleg : ''; } };
  const kan = () => S.fase === 'spel', R = D.reis, { tik, kansen, onder, teken } = R;
  R.tik = dt => { tik(dt); if (!kan()) return; for (const id in P) P[id].tik?.(dt, W.stand(id), M); if (!S.zwart && !D.praatNu()) blok()?.tik?.(dt, nu().d, M); };
  R.kansen = k => { kansen(k); if (kan()) blok()?.kansen?.(k, nu().d, M); };
  const laag = (naam, oud) => (g, cx, cy) => { oud(g, cx, cy); if (!kan()) return; for (const id in P) P[id][naam]?.(g, cx, cy, W.stand(id), M); blok()?.[naam]?.(g, cx, cy, nu().d, M); };
  R.onder = laag('onder', onder); R.teken = laag('teken', teken);
  // Een proef zonder verhaal: elke handeling drie rondes achter elkaar. D.werk.proef('smidse')
  W.proef = (id, einde) => { const l = Object.keys(P[id].doe).flatMap(n => [1, 2, 3].map(r => [n, r])); const door = () => { const q = l.shift(); if (!q) return einde?.(); W.start(id, q[0], { ronde: q[1], klaar: () => M.straks(.8, door) }); }; door(); };
  // in de proef wijst de pijl naar het werk
  const doel = D.doel; W.wijst = false; D.doel = () => { const d = doel(); if (!W.wijst || !nu()) return d; const p = W.doel(), z = W.uitleg(); return R.wijs([z, '', p, d[3], 'werk']); };
})();
