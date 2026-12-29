// Versie D: dag 12 in dezelfde vorm als dag 2 tot en met 11. Zinnen: 39-zzzzzzzzzzzzzzzzzzz-dag12-en.js
// De dag zelf (het touw, de deken, de appel, de bloemen, de dichte deur) blijft in src/59-w12-dag.js, de nacht in src/51-nacht-6.js en 56-droom.js. Test: test/open12.js
// De stilte na de laatste lap blijft leeg: vannacht komt er niets in het boekje, en Gloop zegt er niets over.
(() => {
  const E = D.boekje, V = D.vraag23, V12 = D.vrij12, L = D.DAG12_EN; if (!E || !V || !V12 || !L) return;
  const M = D.motor, { S, P, klank, tel } = M, G = D.GESPREK.vrij12, H = L.hint, leeg = { zag: {}, weet: { lap: {} }, nat: [0, 0, 0], fase: '' }, n = () => S.vrij?.twaalf || leeg, z = () => n().zag, dag12 = () => E.vrij() && /^v12/.test(S.stap) && !!S.vrij.twaalf, vrij = () => dag12() && S.stap === 'v12vrij', pijl = V12.pijl, L11 = M.lijn11, LP = L11.plek, K = 'akkers';

  Object.assign(E.PIX, { d12lijn: ['b.........b.', 'b.gg.gg...b.', 'bgggggggg.b.', '..gg.gg..gb.', '..........b.', '.dd.......b.', 'dddddddd..b.', '..dddddd....', '..d.d.d.d...'], d12deken: ['............', '.oggwbdrh...', '.oggwbdrhh..', '.oggwbdrh...', '.oggwbdrhh..', '.oggwbdrh...', '.oggwbdrh...', '............'], d12hand: ['....ddd.....', '...ddddd....', '..ddddddd...', '..d.d.d.d...', '..d.d.d.d...', '............', 'gg..ww..bb..', 'gg..ww..bb..', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vraag van vandaag: iedereen droomt wat hij ruikt
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[12] = Object.fromEntries(Object.keys(L.droom).map(k => ['vraag' + k, 'droom12'])); V.BEKEND.droom12 = () => false;
  V.RONDES[12] = id => [L.droom[id] ? [V.vraag(12, id)('vraag' + id, { altijd: 1, t: L.knop.vraag12, als: () => true, r: () => L.droom[id] })] : [], ...rest3(id)];

  // wat er uit zichzelf komt
  const uit = (id, k) => V12.LIJST[id].find(q => q[0] === k), gratis = id => { if (!vrij()) return null; if (id === 'bol' && S.keus?.bolstoel === 'zitten' && !z().bolstoel) return { k: 'bolstoel', d: 12, e: ['bolstoel', 0, () => D.GESPREK.vrij11.d12stoel] }; const k = id === 'kaat' ? 'kaathoed' : id === 'nell' && z().nellwerk ? 'nellwerkklaar' : '', e = k && uit(id, k); return e && !z()[k] && e[1]() ? { k, d: 12, e } : null; };
  Object.assign(V.KLUS, {
    pet: { wie: 'otis', dag: 12, zag: 'otiswerk', mag: () => true, l: () => [['gloop', L.knop.pet], ...G.otiswerk], ja: () => { z().otiswerk = 1; }, loopt: () => !!z().otiswerk && !z().otiswerkklaar, af: () => !!z().otiswerkklaar, bord: () => [...L.bord.pet, pijl('appel')] },
    bloemen: { wie: 'nell', dag: 12, zag: 'nellwerk', mag: () => true, l: () => [['gloop', L.knop.bloemen], ...G.nellwerk], ja: () => { z().nellwerk = 1; }, loopt: () => !!z().nellwerk && !n().nat.every(q => q >= 2), af: () => n().nat.every(q => q >= 2), bord: () => [...L.bord.bloemen, pijl('bloem'), `${n().nat.filter(q => q >= 2).length}/3`] } }); V.KLAAR.push('pet', 'bloemen');

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && !!z().lappen, op = (o, h = 40) => [o.x, o.y - h, K];
  const lijn = () => { if (n().fase !== 'lijn') return [[H.sleep, null]]; const q = L11.stand(), h = q.hond, bezig = h.naar || h.bezig > 0; if (bezig) return [[H.wacht, null]]; const nat = q.gehad.includes('zeep'), wat = nat ? 'appel' : 'zeep', heeft = tel(wat); return [...(tel('zeep') || tel('appel') || tel('hooi') ? [] : [[H.slok, op(LP.TOBBE)]]), [nat ? H.appel : H.zeep, heeft ? op(M.hond, 26) : op(nat ? LP.MAND : LP.TOBBE)], [H.blaas, op(LP.PR, 48)]]; };
  const NACHT = { n6In: () => [[S.oord === K && S.kamer === K ? H.raam : S.kamer && S.kamer !== S.oord ? H.eruit : H.raam, S.oord === K ? [418, 628, K] : pijl('huis')]], n6Muts: () => [[H.balk, [447, 74]]], n6Kaat: () => [[H.bed, [451, 174]]], n6Slaap: () => [[S.kamer === 'hol' ? D.DAG23_EN.hint.bedhier : H.thuis, pijl('hol')]] };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: lijn, dag: () => z().lappen ? [] : [[H.deken, pijl('deken')]], binnen: () => S.kamer === 'mina' && !z().lappen ? [[H.stoel, pijl('deken')]] : [[H.eruit, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol'; return [[H.klop, inhol ? deur() : pijl('huis')], inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; }, nacht: () => NACHT[S.stap]?.() || [] };

  V.meld(12, { naam: 'twaalf', api: V12, stappen: ['v12ochtend', 'v12vrij', 'v12avond', ...Object.keys(NACHT)], R, extra: () => [], gratis, praat: G.los, wil: () => vrij() && gratis('kaat') ? ['kaat'] : [],
    stand: () => { const q = n(), l = S.stap === 'v12ochtend' ? L11.stand() : {}; return [Object.keys(q.zag).length, Object.keys(q.weet.lap).length, q.fase, q.nat.join(), q.nacht, l.gehad?.join(), l.dronk, S.stap === 'v12ochtend' ? ['zeep', 'appel', 'hooi'].filter(tel).join() : '']; }, voorbank: () => klaar() ? [] : [['gloop', L.open]], antwoord: () => !!z().lappen && L.antwoord });

  // ---- wat Gloop zelf opschrijft
  const schrijf = (vlag, zin, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (E.ding(p)) return; V.brief(12, 'gloop', '', p); klank.schrijf?.(); M.meld(zin, 5); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !vrij() || S.zwart || D.praatNu() || S.straks || V12.bezig) return uit_; if (z().lijn) schrijf('b_lijn', L.brief.lijn, 'd12lijn'); if (z().lappen) { schrijf('b_deken', L.brief.deken, 'd12deken'); schrijf('b_hand', L.brief.hand, 'd12hand'); } return uit_; }; }

  // ---- meteen op dag 12 beginnen
  { const oud = D.sprong.v12; D.sprong.v12 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^12/.test(k))); }; }
})();
