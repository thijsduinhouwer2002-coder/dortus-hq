// Versie D: dag 18 in dezelfde vorm als dag 2 tot en met 17. Zinnen: 39-zzzzzzzzzzzzzzzzzzzzzzzzz-dag18-en.js
// De dag zelf (de klas, de kaars, de windvaan, de kinderen op het dak, de nacht) blijft in src/59-w18-dag.js, de klas en de wachtkamer in 57-dag-17.js, de nacht in 59-dokter.js. De schoorsteen (59-rook.js) doet hier niet mee: de dag was te vol. Test: test/open18.js
(() => {
  const E = D.boekje, V = D.vraag23, V18 = D.vrij18, L = D.DAG18_EN; if (!E || !V || !V18?.fasenu || !L) return;
  const M = D.motor, { S, klank } = M, H = L.hint, leeg = { zag: {}, weet: {}, kids: 0, vaan: 0 }, n = () => S.vrij?.achttien || leeg, z = () => n().zag, dag18 = () => E.vrij() && /^v18/.test(S.stap) && !!S.vrij.achttien, vrij = () => dag18() && S.stap === 'v18vrij', pijl = V18.pijl, f = V18.fasenu, w = () => S.d17?.w || 0;

  Object.assign(E.PIX, { d18klas: ['............', '.rr......rr.', '.rr......rr.', '.bb......bb.', '.bbbb..bbbb.', '.bbbb..bbbb.', '.b..b..b..b.', '.b..b..b..b.', '............'], d18pijp: ['...gggg.....', '..gg..gggg..', '....gg..gg..', '..bbbb......', '...bbbb.....', '...bbb......', '...bbb......', '...bbb......', '..bbbbb.....'], d18lei: ['bbbbbbbbbbbb', 'bggggggggggb', 'bgwwwgwwwwgb', 'bggggggggggb', 'bgwwwwgwwwgb', 'bggggggggggb', 'bgwwwgwwwwgb', 'bggggggggggb', 'bbbbbbbbbbbb'],
    d18links: ['.bbbbbbbbbb.', '.bggggbggggb', '.bggggbggggb', '.bbbbbbbbbb.', '.bggggbggggb', '.bbbbbbbbbb.', '............', '...bb..bb...', '..bbb..bbb..'], d18naald: ['............', '..wwwwwwww..', '.wwwwwwwwww.', '.wgwwgwwgww.', '.wwgwwgwwgw.', '.wwwgwwgwww.', '.wwwwwwwwww.', '..wwwwwwww..', '............'] });
  E.PIX.d18links = ['.bbbbbbbbbb.', '.bggggbgggb.', '.bggggbgggb.', '.bbbbbbbbbb.', '.bggggbgggb.', '.bbbbbbbbbb.', '............', '...bb..bb...', '..bbb..bbb..'];
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[18] = Object.fromEntries([...Object.keys(L.dokter).map(k => ['dokter' + k, 'dokter18']), ...Object.keys(L.school).map(k => ['school' + k, 'school18'])]); V.BEKEND.dokter18 = V.BEKEND.school18 = () => false;
  V.RONDES[18] = id => { const q = V.vraag(18, id), l = []; for (const k of ['dokter', 'school']) if (L[k][id]) l.push(q(k + id, { altijd: 1, blijft: 1, t: L.knop[k + '18'], als: () => true, r: () => L[k][id] })); return [l, ...rest3(id)]; };

  // wat er uit zichzelf komt
  const NIET = new Set(['verawerk', 'adawerk']), gratis = id => { if (!vrij()) return null; const e = (V18.LIJST[id] || []).find(q => !NIET.has(q[0]) && !z()[q[0]] && (q[0] !== 'adaklaar' || z().adawerk) && q[1]()); return e ? { k: e[0], d: 18, e } : null; };
  Object.assign(V.KLUS, {
    vaan: { wie: 'vera', dag: 18, zag: 'verawerk', mag: () => !!n().dakaf, l: () => [['gloop', L.knop.vaan], ...D.GESPREK.vrij18.verawerk], ja: () => { z().verawerk = 1; }, loopt: () => !!z().verawerk && !z().veraklaar, af: () => !!z().veraklaar, bord: () => [...L.bord.vaan, pijl('vera'), `${n().vaan}/3`] },
    dak: { wie: 'ada', dag: 18, zag: 'adawerk', mag: () => !!n().dakaf && f() === 'wim', l: () => [['gloop', L.knop.dak], ...D.GESPREK.vrij18.adawerk], ja: () => { z().adawerk = 1; n().kids = 0; }, loopt: () => !!z().adawerk && !z().adaklaar, af: () => !!z().adaklaar, bord: () => n().kids < 7 ? [...L.bord.dak, pijl('dak18'), `${n().kids}/7`] : [...L.bord.dakklaar, pijl('ada')] } }); V.KLAAR.push('vaan', 'dak');

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V18.klaar(), inwacht = () => S.kamer === 'wacht';
  const lijn = () => { const q = f(); if (q === 'klas') return [[H.klas, null]]; if (q === 'vlam') return S.kamer === 'klas' ? [[H.wijs, null]] : [[H.kaars, pijl('klas18')]]; if (q !== 'wim') return [[H.zwaai, pijl('ada')]]; if (!inwacht()) return w() >= 4 ? [] : [[H.wim, pijl('wim18')]]; const [k, p] = D.d17.wdoel(); return H[k] ? [[H[k], p]] : []; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [[H.eruit, deur()]], alleen: () => !(f() === 'wim' && w() >= 4) && !['vaan', 'dak'].some(k => V.KLUS[k].loopt()), dag: lijn, binnen: () => S.kamer === 'klas' && f() === 'vlam' || inwacht() && f() === 'wim' ? lijn() : [[S.kamer === 'dokter' ? H.leeg : H.eruit, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol'; return [...(n().nacht ? [] : [inwacht() ? [H.wekhier, pijl('wek18')] : [S.kamer === 'dokter' ? H.leeg : inhol ? H.eruit : H.wek, inhol || S.kamer === 'dokter' ? deur() : pijl('wek18')]]), inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; } };

  V.meld(18, { naam: 'achttien', api: V18, stappen: ['v18vrij', 'v18avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V18.LIJST).filter(gratis) : [],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, f(), q.vaan, q.kids, w(), S.stap]; }, voorbank: () => [], antwoord: () => f() !== 'klas' && f() !== 'vlam' && w() < 3 && L.antwoord });

  // ---- wat Gloop zelf opschrijft
  const schrijf = (vlag, zin, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (E.ding(p)) return; V.brief(18, 'gloop', '', p); if (!zin) return; klank.schrijf?.(); M.meld(zin, 5); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !vrij() || S.zwart || D.praatNu() || S.straks || V18.bezig) return uit_; const q = f(); if (q === 'vlam') schrijf('b_klas', L.brief.klas, 'd18klas'); if (q === 'zwaai' || q === 'wim') schrijf('b_pijp', L.brief.pijp, 'd18pijp'); if (q === 'wim' && w() > 2) schrijf('b_lei', L.brief.lei, 'd18lei'); return uit_; }; }

  // ---- na de laatste patiënt: de speler zoekt zelf wat erbij hoort. Fout mag, dan valt dat antwoord weg. Niet weten mag ook
  V18.nadenacht = dan => { schrijf('b_links', '', 'd18links'); schrijf('b_naald', '', 'd18naald'); const O = L.voet, l = [...(S.vrij.vijftien?.zag.joopthuis ? ['klompen'] : []), 'stoel', 'trap', 'weetniet'], K = S.keus ||= {};
    const vraag = (rij, zin) => { let volg = null; M.praat([['gloop', zin, rij.map(k => [O[k][0], 1, O[k][1], () => { if (k === 'trap' || k === 'weetniet') K.n9_voet = k; else volg = rij.filter(q => q !== k); }])]], () => volg ? vraag(volg, O.nog) : dan()); }; vraag(l, O.vraag); };

  // ---- meteen op dag 18 beginnen
  { const oud = D.sprong.v18; D.sprong.v18 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^18/.test(k))); }; }
})();
