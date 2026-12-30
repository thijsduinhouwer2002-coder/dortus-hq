// Versie D: dag 30 in dezelfde vorm als dag 2 tot en met 29. Zinnen: 39-(37 z's)-dag30-en.js
// De dag zelf blijft in src/59-w30-dag.js, de schermen in src/59-w29-bos.js. Test: test/open30.js
(() => {
  const E = D.boekje, V = D.vraag23, V30 = D.vrij30, L = D.DAG30_EN; if (!E || !V || !V30?.LIJST || !L) return;
  const M = D.motor, { S } = M, H = L.hint, leeg = { zag: {}, weet: {} }, n = () => S.vrij?.dertig || leeg, z = () => n().zag, dag30 = () => E.vrij() && /^v30/.test(S.stap) && !!S.vrij.dertig, vrij = () => dag30() && S.stap === 'v30vrij', pijl = V30.pijl;
  Object.assign(E.PIX, { d30brug: ['............', '............', 'hhhhhhhhhhhh', 'dhdhdhdhdhdh', 'hhhhhhhhhhhh', 'b..b....b..b', 'b..b....b..b', 'bggggggggggb', '............'], d30pan: ['............', '..bbbbbbb...', '.bdddddddb..', '.bbbbbbbbbhh', '.bdddddddb..', '.bdddddddb..', '..bbbbbbb...', '............', '............'], d30vak: ['............', 'bbbbbbbbbbbb', 'bwwwwwwwwwwb', 'bwppppppwwwb', 'bwwwwwwwwwwb', 'bwppppwwwwwb', 'bwwwwwwwwwwb', 'bbbbbbbbbbbb', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vraag: loop je mee? Iedereen heeft een smoes
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t))), wie = Object.keys(L.onder).filter(k => k !== 'kaat');
  V.ONDERWERP[30] = Object.fromEntries(wie.map(id => ['mee30' + id, 'mee30'])); V.BEKEND.mee30 = () => false;
  V.RONDES[30] = id => { const q = V.vraag(30, id), l = []; if (V30.fasenu() === 'vrij' && wie.includes(id)) l.push(q('mee30' + id, { altijd: 1, t: L.knop.mee30, als: () => true, r: () => [[id, L.onder[id]]] })); return [l, ...rest3(id)]; };
  const gratis = id => { if (!vrij()) return null; const e = (V30.LIJST[id] || []).find(q => !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 30, e } : null; };

  // ---- hints
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V30.klaar();
  const scherm = () => { const q = D.bos.staat(); if (V30.bezet() === 8) return [[H.vak, null]]; if (!q) return []; if (q.wat === 'brug') return [[H.hou, null]]; const f = q.o.st.fase; if (q.duw) return [[H.duw, null]]; if (q.zit) return [[H.rust, null]]; const l = !f ? [[H.deur, null]] : f === 'water' ? [[q.water ? H.draag : H.water, null]] : f === 'hout' ? [[q.houtje ? q.droog < 1 ? H.droog : H.breng : H.hout, null]] : [[H.kruk, null]]; if (q.o.st.maak > 1 && !q.water && !q.houtje) l.push([H.gemaakt, null]); return l; };
  const lijn = () => { const f = V30.fasenu(); if (V30.bezet()) return scherm(); if (f === 'geen') return [[H.geen, null]]; if (f === 'hoed') return [[V30.put() ? H.put : H.aambeeld, pijl('prul')]]; if (f === 'laatste') return [[H.laatste, pijl('truus')]]; return [[H.vrij, V30.waar30()]]; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => V30.fasenu() === 'vrij' ? H.bank : D.DAG29_EN.hint.bank, ochtend: () => [[H.buiten, deur()]], dag: lijn, binnen: () => [[H.buiten, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint; if (V30.bezet()) return scherm(); if (V30.open() && !S.kamer) return [[H.over, V30.waar30()]]; return [S.kamer === 'hol' ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; } };

  V.meld(30, { naam: 'dertig', api: V30, stappen: ['v30vrij', 'v30avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V30.LIJST).filter(gratis) : [],
    stand: () => { const q = n(), s = D.bos.staat(); return [Object.keys(q.zag).length, q.fase, V30.bezet(), S.stap, s?.n, q.bos?.fase, q.bos?.maak, !!s?.water, s?.houtje, s?.droog >= 1, s?.zit, !!s?.duw]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf opschrijft. Zonder melding
  const schrijf = (vlag, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (!E.ding(p)) V.brief(30, 'gloop', '', p); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !dag30() || S.zwart || D.praatNu() || S.straks || V30.bezet()) return uit_; if (V30.fasenu() === 'vrij') schrijf('b_brug', 'd30brug'); if (z().pan) schrijf('b_pan', 'd30pan'); if (n().wie) schrijf('b_vak', 'd30vak'); return uit_; }; }

  // ---- meteen op dag 30 beginnen
  { const oud = D.sprong.v30; D.sprong.v30 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^30/.test(k))); }; }
})();
