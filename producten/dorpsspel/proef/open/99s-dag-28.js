// Versie D: dag 28 in dezelfde vorm als dag 2 tot en met 27. Zinnen: 39-(35 z's)-dag28-en.js
// De dag zelf blijft in src/59-w28-dag.js, de schermen in src/59-w27-doek.js. Test: test/open28.js
(() => {
  const E = D.boekje, V = D.vraag23, V28 = D.vrij28, L = D.DAG28_EN; if (!E || !V || !V28?.LIJST || !L) return;
  const M = D.motor, { S } = M, G = D.GESPREK.vrij28, H = L.hint, leeg = { zag: {}, weet: {}, gezien: {}, klaarmet: [], pot: [] }, n = () => S.vrij?.achtentwintig || leeg, z = () => n().zag, dag28 = () => E.vrij() && /^v28/.test(S.stap) && !!S.vrij.achtentwintig, vrij = () => dag28() && S.stap === 'v28vrij', pijl = V28.pijl;
  Object.assign(E.PIX, { d28letters: ['............', 'bbbbb.bbbbb.', 'b...b.b...b.', 'b.p.b.b.p.b.', 'b.p.b.b.p.b.', 'b.p.b.b.p.b.', 'b...b.b...b.', 'bbbbb.bbbbb.', '............'], d28doek: ['p..........p', 'pppppppppppp', 'bbb.bbb.bbb.', 'b.b.b.b.b.b.', 'b.b.b.b.b.b.', 'bbb.bbb.bbb.', '............', '....bbb.....', '....bbb.....'], d28poot: ['............', '...b..b.....', '..bb.bb.b...', '.....b..bb..', '..b.bbb..b..', '.bb.bbbb....', '....bbbb....', '.....bb.....', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vraag: wat vind je van het spandoek? Iedereen zegt er één ding over, en het hangt ervan af wat er hangt
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t))), wie = Object.keys(G.onder.luck);
  V.ONDERWERP[28] = Object.fromEntries(wie.map(id => ['doek28' + id, 'doek28'])); V.BEKEND.doek28 = () => false;
  V.RONDES[28] = id => { const q = V.vraag(28, id), l = [], k = S.keus?.d28_doek || 'niets'; if (V28.na('bouw') && wie.includes(id)) l.push(q('doek28' + id, { altijd: 1, blijft: 1, t: L.knop.doek28, als: () => true, r: () => [[id, G.onder[S.keus?.d28_doek || 'niets'][id]]] })); return [l, ...rest3(id)]; };
  const gratis = id => { if (!vrij() || V28.bezet() === 1) return null; const e = (V28.LIJST[id] || []).find(q => !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 28, e } : null; };

  // ---- hints
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V28.klaar();
  const lijn = () => { const N = n(), f = N.fase, q = D.doek.staat(); if (V28.bezet() === 1) return q?.wat === 'leg' ? q.tak === 'vak' ? [[H.vak, null]] : [[H.tak, null], [H.alle, null]] : [[H.hang, null]]; if (f === 'letters') return V28.IDS.filter(k => !N.gezien[k]).map(k => [H['vel_' + k], V28.waar('vel_' + k)]); if (f === 'leg') return [[H.leg, V28.waar('gras')]]; if (f === 'lijn') return [[H.lijn, pijl('truus')]];
    const b = V28.werk(); if (b === 'dot') return [[N.mee === 'stoel' ? H.dotneer : H.dotpak, null]]; if (b) return [[H[b], null]]; if (f === 'bouw') return [[H.help, pijl(V28.VIJF.find(V28.mag))]]; return [[H.klaar, null]]; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [[H.buiten, deur()]], dag: lijn, binnen: () => [[H.buiten, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint; return [S.kamer === 'hol' ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; } };

  V.meld(28, { naam: 'achtentwintig', api: V28, stappen: ['v28vrij', 'v28avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V28.LIJST).filter(gratis) : [],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, q.fase, Object.keys(q.gezien).length, q.mee, q.klaarmet.length, q.pot.length, q.stoel, V28.bezet(), S.stap]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf opschrijft. Zonder melding
  const schrijf = (vlag, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (!E.ding(p)) V.brief(28, 'gloop', '', p); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !dag28() || S.zwart || D.praatNu() || S.straks || V28.bezet()) return uit_; if (z().poot) schrijf('b_poot', 'd28poot'); if (V28.na('leg')) schrijf('b_letters', 'd28letters'); if (z().beide) schrijf('b_doek', 'd28doek'); return uit_; }; }

  // ---- meteen op dag 28 beginnen
  { const oud = D.sprong.v28; D.sprong.v28 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^28/.test(k))); }; }
})();
