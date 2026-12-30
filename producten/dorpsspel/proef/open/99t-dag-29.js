// Versie D: dag 29 en nacht 15 in dezelfde vorm als dag 2 tot en met 28. Zinnen: 39-(36 z's)-dag29-en.js
// De dag zelf blijft in src/59-w29-dag.js, de schermen in src/59-w28-laden.js. Test: test/open29.js
(() => {
  const E = D.boekje, V = D.vraag23, V29 = D.vrij29, L = D.DAG29_EN; if (!E || !V || !V29?.LIJST || !L) return;
  const M = D.motor, { S } = M, H = L.hint, leeg = { zag: {}, weet: {} }, n = () => S.vrij?.negenentwintig || leeg, z = () => n().zag, dag29 = () => E.vrij() && /^v29/.test(S.stap) && !!S.vrij.negenentwintig, vrij = () => dag29() && S.stap === 'v29vrij', pijl = V29.pijl, BN = D.BOEK.n15_EN;
  Object.assign(E.PIX, { d29half: ['............', '.ppp....ppp.', 'ppppp..ppppp', 'pwpwp..pwpwp', 'pbpbp..pbpbp', 'ppppp..ppppp', 'ppppp..ppppp', '............', '............'], d29laden: ['bbbbbbbbbbbb', 'bhhhhbbhhhhb', 'bhwwhbbhwwhb', 'bhhhhbbhhhhb', 'bbbbbbbbbbbb', 'bhhhhbbhhhhb', 'bhwwhbbhwwhb', 'bhhhhbbhhhhb', 'bbbbbbbbbbbb'], d29stempel: ['....bbbb....', '.....bb.....', '.....bb.....', '...bbbbbb...', '...rrrrrr...', '............', 'wwwwwwwwwwww', 'wdddwwwrrrww', 'wwwwwwwwwwww'], n29lap: ['............', '..pppppp....', '.pppppppp...', '.ppdpdpdpp..', '.pppppppppp.', '..ppppppppp.', '....pppppp..', '............', '............'], n29brief: ['............', 'oooooooooooo', 'odoooooooodo', 'ooddooooddoo', 'ooooddddoooo', 'oooooooooooo', 'oooooooooooo', 'oooooooooooo', '............'] });
  const DING = { ...L.ding, n29lap: BN.lap, n29open: BN.open, n29dicht: BN.dicht }; E.PIX.n29open = E.PIX.n29dicht = E.PIX.n29brief; for (const id in DING) E.DING.unshift([/^(?!)/, id, [id], DING[id]]);

  // ---- de vraag: waar bewaart hij zijn papieren? Tot het gevonden is
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t))), wie = Object.keys(L.onder);
  V.ONDERWERP[29] = Object.fromEntries(wie.map(id => ['papier29' + id, 'papier29'])); V.BEKEND.papier29 = () => false;
  V.RONDES[29] = id => { const q = V.vraag(29, id), l = []; if (!V29.na('wig') && wie.includes(id)) l.push(q('papier29' + id, { altijd: 1, t: L.knop.papier29, als: () => true, r: () => [[id, L.onder[id]]] })); return [l, ...rest3(id)]; };
  const gratis = id => { if (!vrij()) return null; const e = (V29.LIJST[id] || []).find(q => !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 29, e } : null; };

  // ---- hints
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V29.klaar();
  const scherm = () => { const q = D.laden.staat(); if (q.wat === 'stamp') return [[q.hits ? H.drie : H.stamp, null]]; if (q.wat === 'wip') return [[H.wipspel, null]]; if (q.wat !== 'nacht') return [];
    if (q.fase === 'hoed') return [[H.meld, null]]; if (!q.los) return [[H.splits, null]]; if (q.stempel) return [[H.op, null]]; if (q.houd != null) return [[q.geel === 1 ? H.brief : q.geel === 2 ? H.onder : H.blader, null]]; if (!q.veer) return [[H.vier, null]]; if (q.h[0].v && q.h[1].v) return [[H.houd, null]]; if (q.hoed === 0) return [[H.later, null], [H.stapel, null]]; if (!q.boek) return [[H.boek, null], [H.later, null]]; return [[H.af, null]]; };
  const lijn = () => { const f = V29.fasenu(); if (V29.bezet() === 1) return scherm(); if (f === 'bed') return z().deur ? [[H.bed, V29.waar('hal29')]] : [[H.deur, pijl('truus')]]; if (f === 'stamp') return [[H.bed, V29.waar('hal29')]]; if (f === 'wig') return [[H.wig, pijl('truus')]]; if (f === 'wip') return [[H.wip, pijl('mina')]]; return [...(z().teunwerk ? [] : [[H.teun, pijl('teun')]]), [H.klaar, null]]; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [[H.buiten, deur()]], dag: lijn, binnen: () => [[H.buiten, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint, k = n().nf; if (V29.bezet() === 1) return scherm(); if (!n().nacht && !S.kamer) return [k === 'heen' ? [H.heen, V29.waar('hal29')] : k === 'hoed' ? [H.hoed, V29.waar('aamb29')] : k === 'loop' ? [H.mee, pijl('truus')] : k ? [H.raam, V29.waar('smid29')] : [H.vilt, pijl('truus')]]; return [S.kamer === 'hol' ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; } };

  V.meld(29, { naam: 'negenentwintig', api: V29, stappen: ['v29vrij', 'v29avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V29.LIJST).filter(gratis) : [],
    stand: () => { const q = n(), s = D.laden.staat(); return [Object.keys(q.zag).length, q.fase, q.nf, V29.bezet(), S.stap, s?.hits, s?.n, s?.los, s?.hoed, s?.boek, s?.houd, s?.geel, s?.stempel, s?.nl]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf opschrijft. Zonder melding
  const schrijf = (vlag, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (!E.ding(p)) V.brief(29, 'gloop', '', p); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !dag29() || S.zwart || D.praatNu() || S.straks || V29.bezet()) return uit_; if (V29.na('vrij')) schrijf('b_half', 'd29half'); if (z().la_nietnu) schrijf('b_lap', 'n29lap'); if (n().nf === 'hoed') { schrijf('b_laden', 'd29laden'); schrijf('b_stempel', 'd29stempel'); const k = S.keus.n15_brief; if (k === 'open' || k === 'dicht') schrijf('b_brief', 'n29' + k); } return uit_; }; }

  // ---- meteen op dag 29 beginnen
  { const oud = D.sprong.v29; D.sprong.v29 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^29/.test(k))); }; }
})();
