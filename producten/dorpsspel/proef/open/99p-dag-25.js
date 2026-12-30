// Versie D: dag 25 in dezelfde vorm als dag 2 tot en met 24. Zinnen: 39-(32 z's)-dag25-en.js
// De dag en nacht 12 zelf blijven in src/59-w25-dag.js en src/59-w24-dragen.js. Test: test/open25.js
(() => {
  const E = D.boekje, V = D.vraag23, V25 = D.vrij25, L = D.DAG25_EN; if (!E || !V || !V25?.LIJST || !L) return;
  const M = D.motor, { S } = M, G = D.GESPREK.vrij25, H = L.hint, leeg = { zag: {}, weet: {}, droeg: {} }, n = () => S.vrij?.vijfentwintig || leeg, z = () => n().zag, dag25 = () => E.vrij() && /^v25/.test(S.stap) && !!S.vrij.vijfentwintig, vrij = () => dag25() && S.stap === 'v25vrij', pijl = V25.pijl, DR = D.dragen;

  // voetstappen als plaatje: hoe diep en hoe ver uit elkaar. Alleen van wie je droeg of boven je had
  const stap = (...k) => Array.from({ length: 9 }, (_, y) => Array.from({ length: 12 }, (_, x) => { if (y === 3) return k.some(([a, d]) => Math.abs(a - x) < 1 && d > 0) ? '.' : 'p'; if (y > 3) return k.some(([a, d]) => a === x && y <= 3 + d) ? 'p' : '.'; return '.'; }).join(''));
  Object.assign(E.PIX, { d25plank: ['............', '............', 'hhhhhhhhhhw.', 'hhhhhhhhhhw.', 'hhhhhhhhhhw.', 'hhhhhhhhhhw.', '............', '............', '............'], d25truus: stap([2, 4], [8, 4]), d25teun: stap([1, 4], [5, 4], [11, 4]), d25sjaan: stap([1, 1], [3, 1], [5, 1], [7, 1], [9, 1], [11, 1]), d25prul: stap([2, 4], [6, 1], [10, 4]), d25kaat: stap([1, 2], [4, 2], [7, 2], [10, 2]), d25mina: ['.....p......', '....ppp.....', '...p.p.p....', '.....p......', '.....p......', '............', '............', 'pppppppppppp', '............'], d25zout: ['............', '.....o......', '.....w......', '.....w......', '.....b......', '..hhhhhhhh..', '.hhhhhhhhhh.', '..hhhhhhhh..', '............'], d25af: ['............', '............', '.hh.........', 'h..hwwwwwwww', 'h..hwwwwwww.', '.hh.d.d.d.d.', '............', '............', '............'], d25hand: ['............', '...d.d.d....', '...d.d.d.d..', '.d.d.d.d.d..', '.d.ddddddd..', '.ddddddddd..', '..ddddddd...', '...ddddd....', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen: wie zaagt er? Iedereen sliep
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t))), WIE = { ...G.over, ...G.rondvraag };
  V.ONDERWERP[25] = Object.fromEntries(Object.keys(WIE).map(id => ['zaag25' + id, 'zaag25'])); V.BEKEND.zaag25 = () => false;
  V.RONDES[25] = id => { const q = V.vraag(25, id), l = []; if (V25.mee() && z().snee && WIE[id]) l.push(q('zaag25' + id, { altijd: 1, blijft: 1, t: L.knop.zaag25, als: () => true, r: () => { n().rond = 1; return WIE[id]; } })); return [l, ...rest3(id)]; };
  const gratis = id => { if (!vrij()) return null; const e = (V25.LIJST[id] || []).find(q => !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 25, e } : null; };

  // ---- hints
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V25.klaar();
  const lijn = () => { const N = n(), q = V25.bezet() && DR.staat(); if (q) return q.rekmag ? [[H.rek, null]] : q.doel === 'draag' ? [[H.draag, null], [H.draag2, null]] : q.doel === 'mina' ? [[H.mina, null]] : [[H.stil, null]]; if (N.fase === 'snee') return [[H.snee, pijl('truus')]]; const l = []; if (N.fase === 'rek' || N.fase === 'draag') l.push([H.brug, pijl('truus')]); if (V25.mee() && !N.rond) l.push([H.vraag, null]); return l.length ? l : [[H.niets, null]]; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [[H.snee, deur()]], dag: lijn, binnen: () => [[H.buiten, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol', bed = inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]; if (V25.bezet()) return [[H.donker, null]]; if (!V25.open()) return [bed]; if (inhol) return [[H.buiten, deur()], bed]; return [z().avond ? [H.lig, V25.waar('brug25')] : [H.avond, pijl('truus')], bed]; } };

  V.meld(25, { naam: 'vijfentwintig', api: V25, stappen: ['v25vrij', 'v25avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V25.LIJST).filter(gratis) : [],
    stand: () => { const q = n(), k = DR.staat(); return [Object.keys(q.zag).length, q.fase, q.tot, q.plank, q.deel, q.nacht, k?.doel, k?.rekmag, S.stap]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf opschrijft. Zonder melding
  const schrijf = (vlag, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (!E.ding(p)) V.brief(25, 'gloop', '', p); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !dag25() || S.zwart || D.praatNu() || S.straks || V25.bezig) return uit_; const N = n(); if (N.zag.snee) schrijf('b_plank', 'd25plank'); for (const id in N.droeg) schrijf('b_' + id, 'd25' + id); if (S.stap === 'v25avond') { if (N.deel > 1) schrijf('b_zout', 'd25zout'); if (N.deel > 2) schrijf('b_af', 'd25af'); if (N.deel > 3) schrijf('b_hand', 'd25hand'); } return uit_; }; }

  // ---- meteen op dag 25 beginnen
  { const oud = D.sprong.v25; D.sprong.v25 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^25/.test(k))); }; }
})();
