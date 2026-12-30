// Versie D: dag 22 in dezelfde vorm als dag 2 tot en met 21. Zinnen: 39-(29 z's)-dag22-en.js
// De dag zelf (de boom, het roepen, de boot, de lantaarn) blijft in src/59-w22-dag.js en src/59-lichtpad.js. Test: test/open22.js
(() => {
  const E = D.boekje, V = D.vraag23, V22 = D.vrij22, L = D.DAG22_EN; if (!E || !V || !V22?.LIJST || !L) return;
  const M = D.motor, { S, klank } = M, G = D.GESPREK.vrij22, H = L.hint, leeg = { zag: {}, weet: {}, riep: {} }, n = () => S.vrij?.tweeentwintig || leeg, z = () => n().zag, dag22 = () => E.vrij() && /^v22/.test(S.stap) && !!S.vrij.tweeentwintig, vrij = () => dag22() && S.stap === 'v22vrij', pijl = V22.pijl, KE = () => S.keus ||= {}, f = () => n().fase, los = () => ['terug', 'klaar'].includes(f()), weet = k => !!n().weet?.terug?.[k];

  Object.assign(E.PIX, { d22twee: ['............', '..oooooooo..', '............', 'oooooooooooo', '............', '..oooooooo..', '............', 'oooooooooooo', '............'], d22hond: ['............', '......oooo..', '............', '.....ooooooo', '............', '......oooo..', '............', '.....ooooooo', '............'], d22kroos: ['gggggggggggg', '............', '............', '............', 'gggggggggggg', 'gg.ggg..gggg', 'g.g...gg.ggg', 'ggggggggg...', 'gggggggggggg'], d22vet: ['............', '...bb.......', '....bb......', '.....bb.....', 'h.....bb...h', 'hh.....bb.hh', '.hhhhhhhhhh.', '..hhhhhhhh..', '............'], d22vel: ['wwwwwwwwwwww', 'w..o.wwwwwww', 'w...obbwbbbw', 'w..owwwwwwww', 'wwwbbbwbbwww', 'wwwwwwwwwwww', 'wbbwbbbbwwww', 'wwwwwwwwwwww', '............'], d22vogel: ['...hh.......', '..hhhooo....', '...hh.......', '...hhh......', '....hhhhh...', '..pphhhhhpp.', '.pppppppppp.', '.pppppppppp.', '..pppppppp..'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  const WIE = [...Object.keys(L.roep), 'kaat', 'vera', 'joop', 'ivo', 'otis', 'prul'];
  V.ONDERWERP[22] = { ...Object.fromEntries(WIE.map(id => ['roep22' + id, 'roep22'])), haal22: 'haal22', vera22: 'vera22', joop22: 'joop22' };
  for (const k of ['roep22', 'haal22', 'vera22', 'joop22']) V.BEKEND[k] = () => false;
  V.RONDES[22] = id => { const q = V.vraag(22, id), l = [], o = (k, t, r) => l.push(q(k, { altijd: 1, blijft: 1, t: L.knop[t], als: () => true, r })); if (!los()) return [l, ...rest3(id)];
    if (id === 'fenna' && f() === 'terug' && Object.keys(n().riep).length) o('haal22', 'haal22', () => { V22.haalt(); return G.haal.slice(1); });
    if (id === 'vera' && KE().n22_vera && !n().vogel) o('vera22', 'vera22', () => { n().vogel = 1; klank.pak(); return G.verawerk; });
    if (id === 'joop' && !n().touw) o('joop22', 'joop22', () => { n().touw = 1; klank.pak(); return G.joopwerk; });
    const st = G.stuk[id]; if (st || G.mis[id] || L.roep[id]) o('roep22' + id, 'roep22', () => { if (st) V22.weet('terug', id); return st || G.mis[id] || L.roep[id]; }); return [l, ...rest3(id)]; };
  const gratis = id => { if (!vrij()) return null; const e = (V22.LIJST[id] || []).find(q => !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 22, e } : null; };

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V22.klaar();
  const lijn = () => { const F = f(), l = [], N = n(); if (V22.vaar()) return [[H.wijs, null]]; if (F === 'ruzie') return [[H.ruzie, pijl('kaat')]]; if (F === 'boom') return [[H.boom, V22.waar('boom22')]]; if (F === 'fenna') return [[H.fenna, pijl('fenna')]];
    if (N.touw === 2) l.push([H.knoop, V22.waar('knoop22')]);
    if (F === 'terug') { const mis = ['eiland', 'riet', 'rots'].filter(k => !N.riep[k]); if (mis.length === 3) l.push([H.roep, V22.waar('eiland')]); else if (!N.riep.rots) l.push([H.roep2, V22.waar(mis[0])]); else l.push([H.haal, pijl('fenna')]); }
    if (N.vogel === 1) l.push([H.lig, V22.waar('riet22')]); if (N.touw === 1) l.push([H.touw, V22.waar('steiger22')]);
    if (F === 'terug' && N.riep.rots) { const wie = ['kaat', 'vera', 'joop'].find(k => !weet(k)); if (wie) l.push([H['vraag' + wie], pijl(wie)]); }
    if (gratis('vera')) l.push([H.vera, pijl('vera')]); if (KE().n22_vera && !N.vogel) l.push([H.vera2, pijl('vera')]); if (!N.touw) l.push([H.joop, pijl('joop')]); return l.length ? l : [[H.niets, null]]; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [[H.eruit, deur()]], dag: lijn, binnen: () => [[f() === 'ruzie' ? H.eruit : H.buiten, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol', q = D.rivier.licht.staat(); if (q) return q.fase === 'vrij' ? [[H.vrij, null]] : q.vast > 1 ? [[H.volg, null]] : [[H.glas, null], [H.dun, null]]; return [...(n().glas ? [] : [inhol ? [H.buiten, deur()] : [H.schemer, pijl('fenna')]]), inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; } };

  V.meld(22, { naam: 'tweeentwintig', api: V22, stappen: ['v22vrij', 'v22avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V22.LIJST).filter(gratis) : [],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, q.fase, q.duw, Object.keys(q.riep).length, q.vogel, q.touw, q.glas, S.stap]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf tekent. Zonder melding: hij zegt nergens dat het iets betekent
  const schrijf = (vlag, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (!E.ding(p)) V.brief(22, 'gloop', '', p); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !dag22() || S.zwart || D.praatNu() || S.straks || V22.bezig) return uit_; const N = n(); if (N.vogel === 2) schrijf('b_vogel', 'd22vogel'); if (N.vel) schrijf('b_vel', 'd22vel'); if (N.glas) for (const k of ['kroos', 'vet', 'twee', 'hond']) schrijf('b_' + k, 'd22' + k); return uit_; }; }

  // ---- meteen op dag 22 beginnen
  { const oud = D.sprong.v22; D.sprong.v22 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^22/.test(k))); }; }
})();
