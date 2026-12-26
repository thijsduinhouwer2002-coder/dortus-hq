// Versie D: de weg naar de haven gaat op dag 1 pas open als iemand voor je instaat bij Hank (DAG-1-VRIJ.md, deel D). Vanaf dag 2 is hij altijd open.
// Onthouden in S.vrij.v: hank = 1 (hij legde het uit), instaat = 'truus' (wie een goed woord doet), haven = 1 (de ketting ligt op de grond), prulwoord = 1. src/66-rand-open.js vraagt aan D.havendicht of de weg dicht moet
(() => {
  const E = D.boekje; if (!E) return;
  const M = D.motor, { S, ik, wie, w, klank, praat, roep, kijk } = M, W = D.w1rond, H = D.w1hulp, Z = D.VRIJ1_EN.haven, v = () => S.vrij?.v || {}, U = w.uitgang.haven, PLEK = [1512, 896], vrij = () => E.dag1() && S.stap === 'w1vrij';
  D.havendicht = () => E.dag1() && !v().haven;

  // ---- de ketting, in plaats van de slagboom: twee paaltjes met een ketting ertussen, of los op de grond
  const ketting = los => { const c = D.mk(92, 26), g = c.getContext('2d'), v_ = (k, x, y, b, h) => { g.fillStyle = k; g.fillRect(x, y, b, h); };
    for (const x of [2, 84]) { v_('#3a2230', x - 1, 3, 8, 23); v_('#8f5a42', x, 4, 6, 21); v_('#c98f5a', x, 4, 2, 21); v_('#6b4038', x + 4, 4, 2, 21); v_('#e0ac74', x, 4, 6, 1); if (!los || x < 9) v_('#5a5a70', x + (x < 9 ? 5 : -1), 8, 2, 3); }
    for (let x = 9; x < 84; x += 3) { const u = (x - 46) / 38, y = los ? 21 + (x * 7 % 3) : Math.round(9 + 9 * (1 - u * u)), om = (x / 3 | 0) & 1; v_('#2a2438', x - 1, y - 1, 5, om ? 4 : 5); v_(om ? '#8a8aa4' : '#c0c0d4', x, y, 3, om ? 2 : 3); if (!om) v_('#5a5a70', x + 1, y + 1, 1, 1); } return c; };
  U.wat.forEach(q => { const c = ketting(q.open), voet = q.d.voet; Object.assign(q.d, { c, x: 1480 - 46, y: 918 - 26 + 1, voet }); q.s.c = D.mk(1, 1); });

  // ---- Hank staat vandaag bij zijn ketting. Morgen staat hij weer bij Dot
  const hank = () => D.buren.lijst.hank; let was = null;
  const zet = () => { const m = hank(); if (!m) return; if (vrij()) { if (!was) { was = { x: m.x, y: m.y, r: m.r, links: m.links, bezig: m.bezig }; Object.assign(m, { x: PLEK[0], y: PLEK[1], r: 'onder', links: false, bezig: 0 }); } } else if (was) { Object.assign(m, was); was = null; } };
  const opent = () => { v().haven = 1; klank.klop(); klank.bonk?.(); for (const x of [1450, 1480, 1510]) S.fx.push({ stof: 1, x, y: 914, t: 0 }); };
  const praathank = () => { const q = v(), m = hank(); kijk(m, ik.x - m.x, ik.y - m.y); kijk(ik, m.x - ik.x, m.y - ik.y); if (q.instaat) return E.metbuur(m, () => praat([Z.open[q.instaat], ...Z.zakt], opent)); if (!q.hank) return E.metbuur(m, () => praat(Z.eerste, () => { q.hank = 1; })); q.hanknog = (q.hanknog || 0) + 1; klank.praat('hank'); roep(m, Z.nog[(q.hanknog - 1) % Z.nog.length], 4); };
  const tilop = () => { const m = hank(); if (!m || v().hank) return praathank(); klank.praat('hank'); kijk(m, ik.x - m.x, ik.y - m.y); roep(m, Z.optillen, 3); };
  { const R = D.reis, oud = R.kansen; R.kansen = k => oud((o, ...a) => o === U && vrij() && !S.kamer ? k({ x: 1480, y: 908, hoog: 20 }, 34, 'bekijken', tilop, 0, 'lift the chain') : k(o, ...a)); }
  { const T = D.dagen.w1vrij, ok = T.kansen; T.kansen = k => { const m = hank(), dicht = vrij() && D.havendicht(); ok((o, ...a) => { if (dicht && o === m) return; k(o, ...a); }); if (dicht && m && !S.kamer && !S.oord && !S.zwart && !W.bezig()) k(m, 42, 'praten', praathank, 30, 'praten'); }; }

  // ---- een goed woord: alleen van wie je vandaag echt hielp. Mina is een kind, en Piffle overweegt het
  const hielp = { kaat: () => S.vrij.k.kaat > 1 || W.r().kaat === 3, truus: () => S.vrij.k.truus > 1, bol: () => W.r().bol === 3, sjaan: () => W.r().sjaan === 3 };
  E.extra.push(m => { const q = v(), id = m.id; if (S.stap !== 'w1vrij' || !q.hank || q.instaat || q.haven) return null; const rij = doe => ['instaan', Z.vraag, doe];
    if (id === 'prul') return rij(() => { praat(q.prulwoord ? [['prul', Z.prulweer]] : Z.prul); q.prulwoord = 1; }); if (id === 'mina') return q.minawoord ? null : rij(() => { q.minawoord = 1; praat([Z.mina]); });
    if (!hielp[id]?.()) return null; return rij(() => id === 'kaat' && q.binnen ? praat([Z.kaatnee]) : praat(Z.instaan[id], () => { q.instaat = id; })); });
  { const oud = D.stap; D.stap = dt => { zet(); return oud(dt); }; }
})();
