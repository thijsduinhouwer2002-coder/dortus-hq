// Versie D: dag 23 in dezelfde vorm als dag 2 tot en met 22. Zinnen: 39-(30 z's)-dag23-en.js
// De dag en nacht 11 zelf blijven in src/59-w23-dag.js en src/59-n11-water.js. Test: test/open23.js
(() => {
  const E = D.boekje, V = D.vraag23, V23 = D.vrij23, L = D.DAG23B_EN; if (!E || !V || !V23?.LIJST || !L) return;
  const M = D.motor, { S } = M, H = L.hint, leeg = { zag: {}, weet: {}, zien: {} }, n = () => S.vrij?.drieentwintig || leeg, z = () => n().zag, dag23 = () => E.vrij() && /^v23/.test(S.stap) && !!S.vrij.drieentwintig, vrij = () => dag23() && S.stap === 'v23vrij', pijl = V23.pijl, BK = 'bakkerij';

  Object.assign(E.PIX, { d23schoen: ['............', '..bbb.......', '..bbb.......', '..bbbb......', '..bbbbbbb...', '..bbbbobbbb.', '..bbbbbbbbb.', '..hhhhhhhhh.', '............'], d23schim: ['..d.........', '.ddd..dd....', '.dddddddd...', '..ddddddd...', '...ddddd....', '...ddd......', '...dddddd...', '...ddddddd..', '............'], d23munt: ['............', 'oo.oo.oo.oo.', 'oo.oo.oo.oo.', '............', 'oo.oo.oo.oo.', 'oo.oo.oo.oo.', '............', 'hhhhhhhhhhhh', '............'], d23raam: ['hhhhhhhhhhhh', 'h....dd....h', 'h...dddd...h', 'h....dd....h', 'h..dddddd..h', 'h.dddddddd.h', 'hhhhhhhhhhhh', '..pp...p....', '............'], d23weg: ['............', '...pppp.....', '..pppppp....', '..pwpwpp....', '..pppppp..o.', '.pppppppp..o', '........oooo', '...........o', '..........o.'], d23piep: ['............', '...hhhh.....', '..h.oo.h....', '..h.oo.h....', '...hhhh.....', '.....hhhh...', '....h.oo.h..', '.....hhhh...', '............'], d23licht: ['............', '.....hhh....', '....h..h....', '....oo......', '...oooo.....', '...oooo..dd.', '....oo..dddd', 'dddddddddddd', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[23] = Object.fromEntries(Object.keys(L.bun).map(id => ['bun23' + id, 'bun23'])); V.BEKEND.bun23 = () => false;
  V.RONDES[23] = id => { const q = V.vraag(23, id), l = []; if (z().meel && L.bun[id]) l.push(q('bun23' + id, { altijd: 1, blijft: 1, t: L.knop.bun23, als: () => true, r: () => { n().rond = 1; return L.bun[id]; } })); return [l, ...rest3(id)]; };
  const gratis = id => { if (!vrij()) return null; const e = (V23.LIJST[id] || []).find(q => !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 23, e } : null; };

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V23.klaar();
  const lijn = () => { const N = n(), l = []; if (V23.bok()) return [[H.bok, null]]; if (N.fase === 'zon') return [[H.zon, null]]; if (!z().meel) l.push([H.meel, pijl('bol')]); else if (!z().meelnog) l.push([H.meel2, pijl('bol')]); if (N.bok < 2) l.push([H.mina, pijl('mina')]); if (z().meel && !N.rond) l.push([H.vraag, null]); return l.length ? l : [[n().rond && z().meel ? H.later : H.niets, null]]; };
  const water = d => { const q = n().water?.[d] || {}, licht = D.rivier.licht.aan, joop = q.mis >= 2 && !z()['joop' + d] ? [[H.joop, pijl('joop')]] : []; if (S.oord !== 'jaagpad') return [[H.terug, V23.waar(d + '23')]]; if (d === 'bank' && !n().water?.aan) return [[H.uit, V23.waar('bank23')]]; const kijk = d === 'riet' ? [[H.riet, null], [H.riet2, null]] : [[H.kroos, null]], keek = z()[d === 'riet' ? 'keek' : 'keek2']; return licht ? kijk : keek ? [...joop, [H.plank, null], ...kijk] : [[H.post, V23.waar(d + '23')]]; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [[H.zon, deur()]], dag: lijn, binnen: () => S.kamer === BK && !z().meel ? [[H.meel2, pijl('bol')]] : S.kamer === BK && !z().meelnog ? [[H.meel2, pijl('bol')], [H.buiten, deur()]] : [[H.buiten, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol', d = V23.deel(), bed = inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]; if (V23.sch()) return [[H.kies, null], [H.knijp, null]]; if (V23.lch()) return [[H.vrij, null]]; if (V23.gor() || V23.rm()?.vast) return [[H.kijk, null]]; if (n().nacht || d === 'klaar') return [bed]; if (inhol) return [[H.buiten, deur()], bed];
      if (d === 'schim') return [[S.oord === 'haven' ? H.schimhier : H.schim, pijl('mina')], bed]; if (d === 'deeg') return [[S.kamer === BK ? H.deeg2 : H.deeg, pijl('bol')], bed]; if (d === 'raam') return S.kamer === BK ? [n().klopte ? [H.raam, V23.waar('raam23')] : [H.kneed, [320, 192]]] : [[H.binnen, V23.waar('raam23')], bed]; if (d === 'riet' || d === 'bank') return water(d); return [[H.eind, V23.waar('licht23')]]; } };

  V.meld(23, { naam: 'drieentwintig', api: V23, stappen: ['v23vrij', 'v23avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V23.LIJST).filter(gratis) : [],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, q.fase, q.bok, q.deel, q.kneed, Object.keys(q.zien || {}).length, q.water?.riet?.mis, q.water?.bank?.mis, q.water?.aan, q.nacht, S.stap]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf tekent. Zonder melding: hij zegt nergens dat het iets betekent
  const schrijf = (vlag, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (!E.ding(p)) V.brief(23, 'gloop', '', p); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !dag23() || S.zwart || D.praatNu() || S.straks || V23.bezig) return uit_; const N = n(); if (N.fase === 'vrij' && S.vrij.tweeentwintig?.glas) schrijf('b_schoen', 'd23schoen'); if (N.zien?.kipenlaars) schrijf('b_schim', 'd23schim'); if (N.zag.man) for (const k of ['munt', 'weg', 'raam']) schrijf('b_' + k, 'd23' + k); if (N.zag.piep) schrijf('b_piep', 'd23piep'); if (N.nacht) schrijf('b_licht', 'd23licht'); return uit_; }; }

  // ---- meteen op dag 23 beginnen
  { const oud = D.sprong.v23; D.sprong.v23 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^23/.test(k))); }; }
})();
