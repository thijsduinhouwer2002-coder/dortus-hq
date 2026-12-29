// Versie D: dag 10 in dezelfde vorm als dag 2 tot en met 9. Zinnen: 39-zzzzzzzzzzzzzzzzz-dag10-en.js
// De dag zelf (het dak, het touwtje, de weegschaal, Crows, de kaarttafel) blijft in src/59-w10-dag.js en de schermen daaromheen. Test: test/open10.js
(() => {
  const E = D.boekje, V = D.vraag23, V10 = D.vrij10, L = D.DAG10_EN; if (!E || !V || !V10 || !L) return;
  const M = D.motor, { S, P, klank } = M, N = D.NAMEN_EN, G = D.GESPREK.vrij10, H = L.hint, T = D.dagen, leeg = { zag: {}, weet: { drie: {}, kar: {} }, geit: 0, fase: '' }, n = () => S.vrij?.tien || leeg, z = () => n().zag, dag10 = () => E.vrij() && /^v10/.test(S.stap) && !!S.vrij.tien, vrij = () => dag10() && S.stap === 'v10vrij', pijl = V10.pijl;

  Object.assign(E.PIX, { d10schaal: ['.....gg.....', '.....gg.....', '.gggggggggg.', '.g...gg...g.', '.g...gg...g.', 'hhh..gg..ddd', 'hhh..gg..ddd', '.....gg.....', '...gggggg...'], d10kraaien: ['............', '.wwwww......', '.wwwww.dddd.', '.wgggw.dwwd.', '.wgggw.dddd.', '.wwwww.dwwd.', '.wwwww.dddd.', '............'], d10kar: ['............', 'b..........b', 'bbbbbbbbbbbb', '.bhhhhhhhhb.', '.bbbbbbbbbb.', '..dd....dd..', '.dggd..dggd.', '..dd....dd..', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[10] = Object.fromEntries(Object.keys(L.zeg).map(k => [k, 'drie10'])); V.BEKEND.drie10 = () => false;
  V.RONDES[10] = id => { const q = V.vraag(10, id), k = 'vraag' + id; return [L.zeg[k] ? [q(k, { altijd: 1, t: L.knop.vraag10, als: () => true, r: () => L.zeg[k] })] : [], ...rest3(id)]; };

  // wat er uit zichzelf komt: alles uit de lijst van de dag, behalve de klussen, het kaartspel en het brood
  const uit = (id, k) => (V10.LIJST[id] || []).find(q => q[0] === k), gratis = id => { const e = vrij() && (V10.LIJST[id] || []).find(q => !/werk$|kraaien2|brood/.test(q[0]) && !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 10, e } : null; };
  const extra = m => !vrij() ? [] : [...(/^(mina|bol)$/.test(m.id) && !z().kraaien2 ? [['kraaien', L.knop.kraaien, V10.kraaien]] : []), ...(m.id === 'bol' && !z().brood ? [['brood', L.knop.brood, () => V10.zegen(m, uit('bol', 'brood'))]] : [])];
  Object.assign(V.KLUS, {
    geit: { wie: 'cora', dag: 10, zag: 'corawerk', mag: () => true, l: () => [['gloop', L.knop.geit], ...G.corawerk], ja: () => { n().zag.corawerk = 1; }, loopt: () => !!z().corawerk && n().geit < 3, af: () => n().geit >= 3, bord: () => [...L.bord.geit, pijl('geit'), `${n().geit}/3`] },
    trekzak: { wie: 'lou', dag: 10, zag: 'louwerk', mag: () => true, l: () => [['gloop', L.knop.trekzak], ...G.louwerk], ja: () => { n().zag.louwerk = 1; V10.trekzak(); }, loopt: () => !!z().louwerk && !n().trekzak, af: () => !!n().trekzak, bord: () => [...L.bord.trekzak, pijl('lou')] } }); V.KLAAR.push('geit', 'trekzak');

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), beugel = () => M.tel('beugel') && S.keus?.molen !== 'draait';
  const draad = () => { const g = z(); if (!g.waaromkaat && !g.waaromteun) return ['kaat', 'kaat']; if (!g.waaromkaat) return ['kaat', 'kaat']; if (!g.waaromteun) return ['teun', 'teun']; if (!g.voordoen && (g.waaromkaat2 && g.waaromteun2)) return ['schaal', 'molen']; if (!g.waaromkaat2) return ['kaat2', 'kaat']; if (!g.waaromteun2 && !g.voordoen) return ['teun2', 'teun']; return null; };
  const klaar = () => vrij() && !!z().voordoen, R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => z().dak ? [[H.touw, pijl('teun')]] : [[H.ochtend, pijl('mina')]],
    dag: () => { const d = draad(), g = z(), l = d ? [[H[d[0]], pijl(d[1])]] : []; if (g.voordoen && !g.zegkaat) l.push([H.zeg, pijl('kaat')]); if (!d && !g.kraaien2) l.push([H.kist, pijl('kist')]); if (S.vrij.krat) l.push([H.krat, pijl('krat')]); if (beugel()) l.push([H.molen, pijl('molen')]); if (S.keus?.jij && !g.jijgoed) l.push([H.truus, pijl('truus')]); return l; },
    binnen: () => [[H.eruit, deur()]],
    avond: () => { const g = z(), Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol', bed = inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]; return [!g.glas ? [H.raam, inhol ? deur() : pijl('raam')] : !g.slaapt ? [H.roep, inhol ? deur() : pijl('hok')] : [H.hoed, inhol ? deur() : pijl('hok')], ...(g.glas && S.oord ? [] /* je bent al bij het hok op de akkers */ : [bed])]; },
    nacht: () => n().fase === 'thuis' ? [] : [S.kamer === 'herberg' ? [H.stoel, pijl('inn')] : [H.inn, pijl('inn')]] };

  V.meld(10, { naam: 'tien', api: V10, stappen: ['v10ochtend', 'v10vrij', 'v10avond', 'v10nacht'], R, extra, gratis, praat: L.praat,
    wil: () => !vrij() ? [] : !z().waaromkaat && !z().waaromteun ? ['kaat', 'teun'] : ['kaat', 'teun', 'cora', 'lou'].filter(id => /2$|zegkaat|klaar$/.test(gratis(id)?.k || '') && !/^touw/.test(gratis(id).k)),
    stand: () => { const q = n(); return [Object.keys(q.zag).length, q.geit, q.trekzak, q.fase, q.nacht]; },
    voorbank: () => klaar() ? [] : [['gloop', z().waaromkaat2 || z().waaromteun2 ? L.schaal : L.open]], antwoord: () => klaar() && !n().weet.kar.weg && L.antwoord });

  // ---- wat Gloop zelf opschrijft
  const schrijf = (vlag, zin, l) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; let nieuw = 0; for (const [w, t, p] of l) if (p ? !E.ding(p) : !E.bladen().some(b => b.w === w && b.t.includes(t.slice(0, 18)))) { V.brief(10, w, t, p); nieuw = 1; } if (nieuw) { klank.schrijf?.(); M.meld(zin, 5); } };
  { const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.fase !== 'spel' || !dag10() || S.zwart || D.praatNu() || S.straks || V10.bezig) return uit; const g = z(), q = n(); if (S.stap === 'v10nacht' && !S.kamer && q.fase === 'tafel' && !g.alskaat && S.sinds > .6) { g.alskaat = 1; M.roep(M.ik, L.alskaat, 6); }
      if (g.licht && g.touw) schrijf('b_licht', L.brief.licht, [['prul', 'We are not afraid of chickens.']]);
      if (g.waaromkaat2 && g.waaromteun2) schrijf('b_getal', L.brief.getallen, [['kaat', 'I brought him ten sacks of grain. He paid me for seven.'], ['teun', 'The scale said seven. That\'s what a scale is for...']]);
      if (g.voordoen) schrijf('b_schaal', L.brief.schaal, [['gloop', '', 'd10schaal']]); if (g.kraaien2) schrijf('b_kraaien', L.brief.kraaien, [['gloop', '', 'd10kraaien']]);
      if (q.nacht) schrijf('b_kar', L.brief.kar, [...(q.weet.drie.duim ? [['teun', `It was my thumb, ${N.kaat}. On the scale.`]] : []), ['teun', 'In the morning it was. Scrubbed. Rain doesn\'t scrub.'], ['gloop', '', 'd10kar']]); return uit; }; }
  { const T1 = T.v10avond, oud = T1.kansen; T1.kansen = k => oud((o, r, soort, ...a) => k(o, o === P.hol && soort === 'naar binnen' ? 64 : r, soort, ...a)); }

  // Esc stopt een kaartspel, de weegschaal en de trekzak: je kunt later verder
  addEventListener('keydown', e => { if (e.key !== 'Escape' || S.fase !== 'spel' || S.stap !== 'v10vrij' || D.praatNu() || S.zwart) return; const s = ['weeg10', 'trekzak10', 'kist'].find(q => D[q].aan); if (!s) return; e.preventDefault(); e.stopImmediatePropagation(); if (!e.repeat) { D[s].dicht(); S.zwart = .5; S.zwartF = null; } }, true);

  // een antwoord dat Kate nooit zou geven: Gloop merkt het zelf. In nacht 1 was dat Tilda
  for (const [k, z, i] of [['fout1', L.nietzo, 0], ['fout2', L.nietzo2, 1]]) { const w = D.LOS.w3?.[k]; if (!w) continue; const oud = L.tilda[i]; /* deze twee stonden er alleen in het Nederlands */ Object.defineProperty(w, 1, { enumerable: true, configurable: true, get: () => S.stap === 'v10nacht' ? z : oud }); }
  // het hok in het donker: meteen zeggen wat je nodig hebt, en welke kant je op kruipt
  D.hokhoed.wijs = L.hok; { const oud = D.hokhoed.open; D.hokhoed.open = o => { oud(o); if (o?.wat === 'halen' && D.hokhoed.zeg) D.hokhoed.zeg(L.hok.kip, 10); }; }

  // ---- meteen op dag 10 beginnen
  { const oud = D.sprong.v10; D.sprong.v10 = () => { const vers = !S.vrij?.negen; oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^10/.test(k))); if (vers) for (const p of ['d9hamer', 'd9briefje']) if (!E.ding(p)) V.brief(9, 'gloop', '', p); }; }
})();
