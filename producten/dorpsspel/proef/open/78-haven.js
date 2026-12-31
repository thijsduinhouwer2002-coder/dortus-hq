// Versie D: de weg naar de haven gaat op dag 1 pas open als iemand voor je instaat bij Hank (DAG-1-VRIJ.md, deel D). Lukt dat niet, dan kan het op dag 2 tot en met 4 nog steeds. Pas op dag 5 haalt Hank hem zelf weg, en zegt hij waarom (Thijs, 31 december: hij stond ineens open terwijl hij nog strak hing).
// Onthouden in S.vrij.v: hank = 1 (hij legde het uit), instaat = 'truus' (wie een goed woord doet), haven = 1 (de ketting ligt op de grond), prulwoord = 1. src/66-rand-open.js vraagt aan D.havendicht of de weg dicht moet
(() => {
  const E = D.boekje; if (!E) return;
  const M = D.motor, { S, ik, wie, w, klank, praat, roep, kijk } = M, W = D.w1rond, H = D.w1hulp, Z = D.VRIJ1_EN.haven, v = () => S.vrij?.v || {}, U = w.uitgang.haven, PLEK = [1512, 896], vrij = () => E.dag1() && S.stap === 'w1vrij';
  const dag = () => +(/^v(\d+)/.exec(S.stap)?.[1] || 0), later = () => !!S.vrij?.v && dag() > 1;
  D.havendicht = () => (E.dag1() || later()) && !v().haven;

  // ---- de ketting, in plaats van de slagboom: twee paaltjes met een ketting ertussen, of los op de grond
  const ketting = los => { const c = D.mk(92, 26), g = c.getContext('2d'), v_ = (k, x, y, b, h) => { g.fillStyle = k; g.fillRect(x, y, b, h); };
    for (const x of [2, 84]) { v_('#3a2230', x - 1, 3, 8, 23); v_('#8f5a42', x, 4, 6, 21); v_('#c98f5a', x, 4, 2, 21); v_('#6b4038', x + 4, 4, 2, 21); v_('#e0ac74', x, 4, 6, 1); v_('#5a5a70', x + (x < 9 ? 5 : -1), 8, 2, 3); }
    const schakel = (x, y, om) => { v_('#2a2438', x - 1, y - 1, 5, om ? 4 : 5); v_(om ? '#8a8aa4' : '#c0c0d4', x, y, 3, om ? 2 : 3); if (!om) v_('#5a5a70', x + 1, y + 1, 1, 1); };
    // los: hij hangt recht langs het linker paaltje naar beneden en ligt daar op een hoopje. Het pad is leeg
    if (los) { for (let i = 0; i < 4; i++) schakel(9 + (i & 1), 9 + i * 3, i & 1); [[9, 21], [12, 22], [15, 21], [18, 22], [21, 21], [19, 19], [16, 18], [13, 19], [24, 22], [11, 20]].forEach(([x, y], i) => schakel(x, y, i & 1)); return c; }
    for (let x = 9; x < 84; x += 3) { const u = (x - 46) / 38, y = Math.round(9 + 9 * (1 - u * u)); schakel(x, y, (x / 3 | 0) & 1); } return c; };
  U.wat.forEach(q => { const c = ketting(q.open), voet = q.d.voet; Object.assign(q.d, { c, x: 1480 - 46, y: 918 - 26 + 1, voet }); q.s.c = D.mk(1, 1); });

  // ---- Hank staat vandaag bij zijn ketting. Morgen staat hij weer bij Dot
  const hank = () => D.buren.lijst.hank; let was = null;
  const bijpad = d => !S.kamer && !S.oord && Math.hypot(ik.x - 1480, ik.y - 910) < d;
  const zet = () => { const m = hank(); if (!m) return; if (was && later() && S.oord) { was = null; return; } if (vrij() || later() && (D.havendicht() ? bijpad(was ? 460 : 380) : was && bijpad(460))) { if (!was) { was = { x: m.x, y: m.y, r: m.r, links: m.links, bezig: m.bezig }; Object.assign(m, { x: PLEK[0], y: PLEK[1], r: 'onder', links: false, bezig: 0 }); } else if (later() && m.y !== PLEK[1]) Object.assign(m, { x: PLEK[0], y: PLEK[1], r: 'onder', links: false, kamer: null, loopt: false }); } else if (was) { Object.assign(m, was); was = null; } };
  const opent = () => { v().haven = 1; klank.klop(); klank.bonk?.(); for (const x of [1450, 1480, 1510]) S.fx.push({ stof: 1, x, y: 914, t: 0 }); };
  const praathank = () => { const q = v(), m = hank(); kijk(m, ik.x - m.x, ik.y - m.y); kijk(ik, m.x - ik.x, m.y - ik.y); if (q.instaat) return E.metbuur(m, () => praat([Z.open[q.instaat], ...Z.zakt], opent)); if (!q.hank) return E.metbuur(m, () => praat(Z.eerste, () => { q.hank = 1; })); q.hanknog = (q.hanknog || 0) + 1; klank.praat('hank'); roep(m, Z.nog[(q.hanknog - 1) % Z.nog.length], 4); };
  const tilop = () => { const m = hank(); if (!m || v().hank) return praathank(); klank.praat('hank'); kijk(m, ik.x - m.x, ik.y - m.y); roep(m, Z.optillen, 3); };
  { const R = D.reis, oud = R.kansen; R.kansen = k => oud((o, ...a) => o === U && vrij() && !S.kamer ? k({ x: 1480, y: 908, hoog: 20 }, 34, 'bekijken', tilop, 0, 'lift the chain') : k(o, ...a)); }
  { const T = D.dagen.w1vrij, ok = T.kansen; T.kansen = k => { const m = hank(), dicht = vrij() && D.havendicht(); ok((o, ...a) => { if (dicht && o === m) return; k(o, ...a); }); if (dicht && m && !S.kamer && !S.oord && !S.zwart && !W.bezig()) k(m, 42, 'praten', praathank, 30, 'praten'); }; }

  // op dag 2 tot en met 4 moet je hem net zo goed verdienen (Thijs, 31 december: hij ging vanzelf open). Zelfde gesprek, zelfde goede woord. Pas op dag 5 heeft het verhaal de haven nodig
  const nogdicht = () => later() && dag() < 5 && /^v\dvrij$/.test(S.stap) && D.havendicht() && !S.kamer && !S.oord;
  { const R = D.reis, oud = R.kansen; R.kansen = k => { if (nogdicht() && hank() && was) k({ x: 1480, y: 908, hoog: 20 }, 34, 'bekijken', tilop, 0, 'lift the chain'); oud((o, ...a) => { if (o === U && nogdicht()) return; k(o, ...a); }); }; }
  for (const st of ['v2vrij', 'v3vrij', 'v4vrij']) { const T = D.dagen[st], ok = T?.kansen; if (!ok) continue; T.kansen = k => { const m = hank(), dicht = nogdicht() && was && m; ok((o, ...a) => { if (dicht && o === m) return; k(o, ...a); }); if (dicht && !S.zwart && !D.praatNu()) k(m, 42, 'praten', praathank, 30, 'praten'); }; }

  // ---- een goed woord: alleen van wie je echt hielp. Mina is een kind, en Piffle overweegt het
  const hielp = { kaat: () => S.vrij.k.kaat > 1 || W.r().kaat === 3, truus: () => S.vrij.k.truus > 1, bol: () => W.r().bol === 3, sjaan: () => W.r().sjaan === 3 };
  // wie je op dag 1 hielp blijft tellen, en op dag 2 tot en met 4 telt ook een klus van die dagen
  const dag1hulp = () => { for (const id in hielp) if (!v().hielp?.[id] && hielp[id]()) (v().hielp ||= {})[id] = 1; };
  const laterhulp = { kaat: () => S.vrij.twee?.zag.kaatklaar, bol: () => S.vrij.twee?.zag.bolwerkklaar || S.vrij.vier?.zag.bolwerkklaar, truus: () => S.vrij.drie?.houd, dot: () => S.vrij.drie?.steen };
  D.havenwoord = m => { const q = v(), id = m.id; if (!later() || dag() > 4 || !/vrij$/.test(S.stap) || !q.hank || q.instaat || q.haven) return []; const nu = laterhulp[id]?.(), l = nu ? Z.instaanlater[id] : q.hielp?.[id] ? Z.instaan[id] : null; return l ? [['instaan', Z.vraag, () => praat(l, () => { q.instaat = id; })]] : []; };
  E.extra.push(m => { const q = v(), id = m.id; if (S.stap !== 'w1vrij' || !q.hank || q.instaat || q.haven) return null; const rij = doe => ['instaan', Z.vraag, doe];
    if (id === 'prul') return rij(() => { praat(q.prulwoord ? [['prul', Z.prulweer]] : Z.prul); q.prulwoord = 1; }); if (id === 'mina') return q.minawoord ? null : rij(() => { q.minawoord = 1; praat([Z.mina]); });
    if (!hielp[id]?.()) return null; return rij(() => id === 'kaat' && q.binnen ? praat([Z.kaatnee]) : praat(Z.instaan[id], () => { q.instaat = id; })); });
  // vanaf dag 5: kom je bij de ketting en is hij nog dicht, dan haalt Hank hem weg waar je bij staat. Zo raakt niemand vast als een dag de haven nodig heeft
  const kan = () => S.fase === 'spel' && !S.zwart && !S.film && !S.straks && !D.praatNu() && !M.SCHERMEN.some(n => D[n]?.aan);
  const haaltweg = () => { if (S.stap === 'w1vrij') dag1hulp(); if (!later() || dag() < 5 || !D.havendicht() || !bijpad(74) || !kan()) return; const m = hank(); if (!m) { opent(); /* Hank is zelf ergens anders, bijvoorbeeld op dag 5 bij de pont: dan mag niemand hier vastlopen */ return; } kijk(m, ik.x - m.x, ik.y - m.y);
    if (/^v\d+vrij$/.test(S.stap)) { ik.loopt = false; return E.metbuur(m, () => praat(v().instaat ? [Z.open[v().instaat], ...Z.zakt] : [...(v().hank ? Z.later : Z.laternieuw), ...Z.zakt], opent)); }
    if (!/avond|nacht/.test(S.stap)) { opent(); klank.praat('hank'); roep(m, Z.laterkort, 4); } else opent(); };
  { const oud = D.stap; D.stap = dt => { zet(); const uit = oud(dt); if (S.vrij?.v) { if (later()) zet(); haaltweg(); } return uit; }; }
})();
