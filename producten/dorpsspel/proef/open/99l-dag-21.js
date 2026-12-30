// Versie D: dag 21 in dezelfde vorm als dag 2 tot en met 20. Zinnen: 39-(28 z's)-dag21-en.js
// Een rustdag zonder raadsel. De dag zelf (de blaadjes, Ada, de stoel) blijft in src/59-w21-dag.js. Test: test/open21.js
(() => {
  const E = D.boekje, V = D.vraag23, V21 = D.vrij21, L = D.DAG21_EN; if (!E || !V || !V21?.LIJST || !L) return;
  const M = D.motor, { S, klank } = M, G = D.GESPREK.vrij21, H = L.hint, leeg = { zag: {}, weet: {}, groet: {} }, n = () => S.vrij?.eentwintig || leeg, z = () => n().zag, dag21 = () => E.vrij() && /^v21/.test(S.stap) && !!S.vrij.eentwintig, vrij = () => dag21() && S.stap === 'v21vrij', pijl = V21.pijl, nacht = V21.nacht, KE = () => S.keus ||= {};

  Object.assign(E.PIX, { d21terug: ['............', '...wwwwwww..', '..wwwwwww...', '..wbbbbww...', '..wwwwwww...', '..wbbbwww...', '..wwwwwww...', 'dddddddddddd', 'dddddddddddd'], d21houd: ['...pppppp...', '..pppppppp..', '.pppwwwwppp.', '.ppwwwwwwpp.', '.ppwbbbwwpp.', '.ppwwwwwwpp.', '.ppwbbwwwpp.', '.pppppppppp.', '.pp.pp.pp.p.'], d21hoop: ['..........oo', '.........oo.', '........oo..', '.......oo...', '......oo....', '.....oo.....', '....ww......', '...bb.......', '............'], d21stoel: ['..h.....h...', '..hhhhhhh...', '..h.....h...', '..hhhhhhh...', '..h.....h...', '..ddddddddd.', '..d.......d.', '..d.......d.', '..d.........'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen
  const KLUSJE = { eieren21: ['kaat', () => { klank.pak(); return [...G.eieren, ...G.eierenklaar]; }], klok21: ['mina', () => { D.dagbasis.speel('klokslag', .25, { toon: 1.6 }); return G.klokspel; }], vis21: ['joop', () => G.vissen], koppen21: ['hank', () => G.koppen[{ ja: 'weet', half: 'half' }[S.vrij.vijf?.hank] || 'niets']] };
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[21] = { ...Object.fromEntries(['niemand', 'bang'].flatMap(k => Object.keys(L[k]).map(id => [k + '21' + id, k + '21']))), ...Object.fromEntries(Object.keys(L.dictee).map(id => ['nog21' + id, 'nog21'])), ...Object.fromEntries(Object.keys(KLUSJE).map(k => [k, k])) };
  for (const k of ['niemand21', 'bang21', 'nog21', ...Object.keys(KLUSJE)]) V.BEKEND[k] = () => false;
  V.RONDES[21] = id => { const q = V.vraag(21, id), l = [], o = (k, t, r) => l.push(q(k, { altijd: 1, blijft: 1, t: L.knop[t], als: () => true, r })); if (nacht()) { for (const k in KLUSJE) if (KLUSJE[k][0] === id) o(k, k, KLUSJE[k][1]); for (const k of ['niemand', 'bang']) if (L[k][id]) o(k + '21' + id, k + '21', () => L[k][id]); } else if (L.dictee[id]) o('nog21' + id, 'nog21', () => L.dictee[id]); return [l, ...rest3(id)]; };
  const gratis = id => { if (!vrij()) return null; const e = (V21.LIJST[id] || []).find(q => !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 21, e } : null; };

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V21.klaar();
  const lijn = () => { if (n().fase === 'blad') return [[H.blad, pijl('blad21')]]; if (n().fase === 'ada') return [[H.ada, pijl('ada')]]; if (!nacht()) return [[H.dictee, null]]; const l = []; if (!z().nul) l.push([H.kaat, pijl('kaat')]); else if (!z().zienstaan) l.push([H.kaat2, pijl('kaat')]); if (!z().geenlicht) l.push([H.prul, pijl('prul')]); for (const id of ['bol', 'mina']) if (gratis(id)) l.push([H[id], pijl(id)]); return l.length ? l : [[H.niets, null]]; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [[H.eruit, deur()]], dag: lijn, binnen: () => [[H.eruit, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol'; if (S.zit && n().stoel) return [[H.zit, null], [Yh.bed, pijl('hol')]]; return [...(!nacht() || n().stoel ? [] : [inhol ? [H.eruit, deur()] : [H.stoel, pijl('stoel21')]]), inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; } };

  V.meld(21, { naam: 'eentwintig', api: V21, stappen: ['v21vrij', 'v21avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V21.LIJST).filter(gratis) : [],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, q.fase, q.streng, q.stomp, q.stoel, S.stap]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf opschrijft. Over het lege vak zegt niemand iets
  const schrijf = (vlag, zin, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (E.ding(p)) return; V.brief(21, 'gloop', '', p); if (!zin) return; klank.schrijf?.(); M.meld(zin, 5); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !dag21() || S.zwart || D.praatNu() || S.straks || V21.bezig) return uit_; if (n().stomp) schrijf('b_blad', '', KE().n10_blaadjes === 'gehouden' ? 'd21houd' : 'd21terug'); if (z().hoop) schrijf('b_hoop', L.brief.hoop, 'd21hoop'); if (n().stoel) schrijf('b_stoel', '', 'd21stoel'); return uit_; }; }

  // ---- meteen op dag 21 beginnen
  { const oud = D.sprong.v21; D.sprong.v21 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^21/.test(k))); }; }
})();
