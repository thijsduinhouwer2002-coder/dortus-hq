// Versie D: dag 26 in dezelfde vorm als dag 2 tot en met 25. Zinnen: 39-(33 z's)-dag26-en.js
// De dag zelf blijft in src/59-w26-dag.js, de ochtend op de brug in src/59-w24-dragen.js. Test: test/open26.js
(() => {
  const E = D.boekje, V = D.vraag23, V26 = D.vrij26, L = D.DAG26_EN; if (!E || !V || !V26?.LIJST || !L) return;
  const M = D.motor, { S } = M, G = D.GESPREK.vrij26, H = L.hint, leeg = { zag: {}, weet: {} }, n = () => S.vrij?.zesentwintig || leeg, z = () => n().zag, dag26 = () => E.vrij() && /^v26/.test(S.stap) && !!S.vrij.zesentwintig, vrij = () => dag26() && S.stap === 'v26vrij', pijl = V26.pijl;
  Object.assign(E.PIX, { d26tien: ['............', 'hhhhh.hhhhh.', 'hhhhh.hhhhh.', '............', 'hhhhh.hhhhh.', 'hhhhh.hhhhh.', '............', 'hhhhh.hhhhh.', '............'], d26kaars: ['............', '.....d......', '....ooo.....', '....ooo.....', '....bbb.....', '....bpb.....', '....bbb.....', '....ooo.....', '..hhhhhhh...'], d26kom: ['............', '...g..g.....', '....g..g....', '............', '.oooooooooo.', '.hhhhhhhhhh.', '..hhhhhhhh..', '...hhhhhh...', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen: wie bracht die plankjes? Bij elkaar zeggen ze wel iets, niemand noemt een naam
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[26] = Object.fromEntries(Object.keys(G.over).map(id => ['plank26' + id, 'plank26'])); V.BEKEND.plank26 = () => false;
  V.RONDES[26] = id => { const q = V.vraag(26, id), l = []; if (V26.mee() && n().fase === 'kate' && G.over[id]) l.push(q('plank26' + id, { altijd: 1, blijft: 1, t: L.knop.plank26, als: () => true, r: () => { n().rond = (n().rond || 0) + 1; (n().rondwie ||= {})[id] = 1; if (['truus', 'otis', 'riek', 'vera', 'wim'].includes(id)) V26.weet25('r_' + id); return G.over[id]; } })); return [l, ...rest3(id)]; };
  const gratis = id => { if (!vrij()) return null; const e = (V26.LIJST[id] || []).find(q => !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 26, e } : null; };

  // ---- hints
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V26.klaar();
  const lijn = () => { const N = n(); if (V26.bezet()) return [[H.brug, null]]; if (N.fase === 'kate') { if (!z().gevraagd) return [[H.kaat, pijl('kaat')]]; const w = ['otis', 'truus', 'wim', 'vera', 'riek'].filter(id => !N.rondwie?.[id]); return Object.keys(N.rondwie || {}).length < 3 && w.length ? [[H['v_' + w[0]], pijl(w[0])], [H.rond, null], [H.stap, null]] : [[H.kaat2, pijl('kaat')], [H.stap, null]]; } const l = []; if (!V26.mee()) { if (!z().spijker) l.push([H.spijker, pijl('truus')]); } else { if (!z().stempel) l.push([H.stempel, pijl('truus')]); if (!N.kaars) l.push([H.stomp, V26.waar('stomp26')]); else if (!z().kaarssal) l.push([H.salkaars, pijl('sjaan')]); } return l.length ? l : [[H.niets, null]]; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [[V26.mee() ? H.brug : H.buiten, deur()]], dag: lijn, binnen: () => [[H.buiten, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol', bed = inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]; if (V26.bezet()) return [[H.zit, null]]; if (!V26.open()) return [bed]; return inhol ? [[H.buiten, deur()], bed] : [[H.stoel, V26.waar('stoel26')], bed]; } };

  V.meld(26, { naam: 'zesentwintig', api: V26, stappen: ['v26vrij', 'v26avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V26.LIJST).filter(gratis) : [],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, q.fase, q.kaars, q.zout, q.zit, V26.bezet(), S.stap]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf opschrijft. Zonder melding
  const schrijf = (vlag, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (!E.ding(p)) V.brief(26, 'gloop', '', p); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !dag26() || S.zwart || D.praatNu() || S.straks || V26.bezig) return uit_; if (z().kate) schrijf('b_tien', 'd26tien'); if (n().kaars) schrijf('b_kaars', 'd26kaars'); if (n().zit) schrijf('b_kom', 'd26kom'); return uit_; }; }

  // ---- meteen op dag 26 beginnen
  { const oud = D.sprong.v26; D.sprong.v26 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^26/.test(k))); }; }
})();
