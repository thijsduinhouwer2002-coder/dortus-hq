// Versie D: dag 6 in dezelfde vorm als dag 2 tot en met 5. Zinnen: 39-zzzzzzzzzzzzz-dag6-en.js
// De dag zelf (de kar, het prikbord, de vijf plannen, de soep) blijft in src/50-v6-dag.js, de nacht in src/46-nacht-3.js en 54-tafels.js. Test: test/open6.js
(() => {
  const E = D.boekje, V = D.vraag23, V6 = D.vrij6, L = D.DAG6_EN; if (!E || !V || !V6 || !L) return;
  const M = D.motor, { S, ik, wie, P, klank, roep } = M, T = D.dagen, N = D.NAMEN_EN, G = D.GESPREK.vrij6, PL = V6.plek, v = () => S.vrij.v, leeg = { zag: {}, zie: {}, om: {}, weet: { plein: {}, vanavond: {}, bonen: {} }, naalden: 0, zakken: 0 }, n = () => S.vrij?.zes || leeg, dag6 = () => E.vrij() && /^v6/.test(S.stap) && !!S.vrij.zes, vrij = () => dag6() && S.stap === 'v6vrij', om = () => Object.keys(n().om), genoeg = () => om().length >= 3, af = () => V6.klaar();

  // ---- dingen om op te schrijven
  Object.assign(E.PIX, { d6bol: ['............', '.bbbbbbbbbb.', '.bwdwdwdwdb.', '.bdwdwdwdwb.', '.bbbbbbbbbb.', '..ww....ww..', '.gwwg..gwwg.', '.gwwg..gwwg.', '..gg....gg..'], d6truus: ['............', '..hh....hh..', '..hh....hh..', '..hh....hh..', '..hhh...hhh.', '..bhhhg.bhhg', '..bbbbg.bbbg'], d6fenna: ['............', '.bbbbbbbbbb.', '.bwwwwwwwwb.', '.bwrrwrrrwb.', '.bwwwwwwwwb.', '.bbbbbbbbbb.', '.....bb.....', '.....bb.....', '.....bb.....'], d6joop: ['.........bb.', '.......bb.g.', '.....bb...g.', '....bb..g.g.', '...bb..ggggg', '..bb....g.g.', '.bb......og.', 'bb..........'], d6kaat: ['...bbbb.....', '..bb..bb....', '..b....b....', '.......b....', '.......b....', '.......b....', '.......b....', '.......b....', '.......b....'], d6kaars: ['.....o......', '....ooo.....', '.....d......', '....www.....', '....www.....', '....www.....', '....ggg.....', '....www.....', '..bbbbbbb...'], d6bonen: ['............', '...hhhhhh...', '..hbbbbbbh..', '..hbdbwbdh..', '..hdbbdbbh..', '..hbbdbbbh..', '.hhhhhhhhhh.', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);
  V.bekijk6 = (id, l, dan) => V.bekijk('d6' + id, l, () => { dan?.(); if (!E.ding('d6' + id)) E.noteer('d6' + id); /* een vondst kun je niet ongemerkt missen */ });

  // ---- de vragen
  const lees = l => () => l, rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[6] = { ...Object.fromEntries(['dot', 'ivo', 'nell', 'cora', 'vera', 'hank', 'lou', 'sjaan', 'riek', 'teun'].map(q => ['vraag' + q, 'avond'])), otis: 'avond', prul: '', sjaan: 'avond', lou: 'avond', mina6: 'avond' };
  V.BEKEND.avond = af; V.H[6] = {};
  V.RONDES[6] = id => { const q = V.vraag(6, id), K = L.knop, na = () => !!n().zag.smoezen, was = q('vraag' + id, { altijd: 1, t: K.vraag6, als: () => na() && !(genoeg() && /^(sjaan|lou)$/.test(id)), r: lees(L.zeg['vraag' + id]), dan: id === 'riek' ? () => { n().zie.riek = 1; } : null }), rij = {
      otis: [q('otis', { t: K.otis, blijft: 1, als: na, r: lees(G.otis.slice(1)), dan: () => { n().zie.otis = 1; } })], prul: [q('prul', { t: K.prul6, als: () => !!n().zag.bord })], mina: [q('mina6', { t: K.mina6, blijft: 1, als: na, r: lees(L.zeg.mina6) })],
      sjaan: [q('sjaan', { t: K.sjaan6, blijft: 1, als: genoeg, r: lees(G.sjaan.slice(1)), dan: () => V6.weet('vanavond', 'sjaan') }), was], lou: [q('lou', { t: K.lou6, blijft: 1, als: genoeg, dan: () => V6.weet('vanavond', 'lou') }), was] }[id]; return [rij || (L.zeg['vraag' + id] ? [was] : []), ...rest3(id)]; };
  // wat je tegen iemand zelf zegt over zijn plan voor vanavond kost geen vraag. Bun: alleen over Otis beginnen als je Otis sprak
  G.zegbekers = L.zegbekers;
  const zeg = (m, id) => () => E.metbuur(m, () => M.praat(id === 'bol' && !n().zie.otis ? G.zegbekers : G['zeg' + id], () => { n().zag['zeg' + id] = 1; }));
  V.extra6 = m => { if (!vrij()) return []; const id = m.id, q = n(); return [...(q.om[id] && !q.zag['zeg' + id] ? [['zeg', L.knop.zeg[id], zeg(m, id)]] : []), ...(id === 'riek' && q.zag.riekwerk && q.naalden < 3 ? [['naald', L.knop.naald, () => V6.naaldbegin()]] : [])]; };
  V.wil6 = () => vrij() && genoeg() && !n().weet.vanavond.sjaan && !n().weet.vanavond.lou ? ['sjaan'] : [];
  const VANZELF = { riek: ['riekwerkklaar'], teun: ['teunwerkklaar'], hank: ['d6hank'], dot: ['dotweet'] };
  V.gratis6 = id => { const e = vrij() && (VANZELF[id] || []).map(k => V6.LIJST[id].find(q => q[0] === k)).find(q => q && !n().zag[q[0]] && q[1]()); return e ? { k: e[0], d: 6, e, door: /^(dotweet|d6hank)$/.test(e[0]) } : null; };

  // ---- de twee klussen, allebei op de akkers
  Object.assign(V.KLUS, { draad: { wie: 'riek', dag: 6, zag: 'riekwerk', l: () => [['gloop', L.knop.draad], ...G.riekwerk], ja: () => V6.naaldbegin(), loopt: () => !!n().zag.riekwerk && n().naalden < 3, af: () => n().naalden >= 3, bord: () => ['Thread three needles', `For ${N.riek}, in the fields.`, V6.pijl('riek'), n().naalden + '/3'] },
    zak: { wie: 'teun', dag: 6, zag: 'teunwerk', l: () => [['gloop', L.knop.zak], ...G.teunwerk], ja: () => { n().zag.teunwerk = 1; }, loopt: () => !!n().zag.teunwerk && n().zakken < 3, af: () => n().zakken >= 3, bord: () => ['Move three sacks', 'From under the apple trees to the road.', V6.pijl('teun'), n().zakken + '/3'] } }); V.KLAAR.push('draad', 'zak');

  // ---- wat je overdag nakeek heb je 's avonds nodig: Mina helpt pas als je drie plannen kon weerleggen
  V.voorbank6 = () => !n().zag.smoezen || af() ? [] : [['gloop', L.open], ...(genoeg() ? [] : [['gloop', L.weinig]])];
  const terug = () => V.terug('v6vrij', () => { const q = n(); q.zag.nogl = 0; q.psst = 0; q.kom = 0; if (!q.zag.soep) { q.zag.drempel = 0; delete q.soep; } }, L.terug.dag);
  const namen = () => om().map(id => N[id]).join('. ');
  V.mina6 = begin => { if (S.vrij.inhaal) return begin(); /* de avond van dag 6 wordt later ingehaald: dan is er geen middag om naar terug te gaan */ if (genoeg()) return M.praat([L.mina.wie, ['gloop', namen() + '.'], om().length > 4 ? L.mina.alle : L.mina.goed], begin); let t = 0; M.praat([L.mina.wie, om().length ? L.mina.tekort(namen()) : L.mina.niets, L.mina.nee, ['gloop', L.mina.vraag, [[L.terug.knop, 1, null, () => { t = 1; }], [L.terug.slaap, 1, null]]]], () => { if (t) terug(); }); };
  V.terugvraag6 = () => { const q = n(); if (!dag6() || q.nacht || S.vrij.inhaal) return false; if (genoeg()) { if (q.zag.nogl) return false; q.zag.nogl = 1; S.ballon = []; roep(ik, L.nogl, 6); return true; } if (q.zag.nogl === 2) return false; let t = 0; S.ballon = []; M.praat([['gloop', L.terug.vraag, [[L.terug.knop, 1, null, () => { t = 1; }], [L.terug.slaap, 1, null]]]], () => { if (t) return terug(); q.zag.nogl = 2; D.hol.slaap(); }); return true; };

  // ---- hints: altijd iets wat je nu kunt doen
  const H = L.hint, boven = o => [o.x, o.y - (o.hoog || 40)], pijl = V6.pijl, bank = () => pijl('bank'), RIJ = new Set(Object.values(H));
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; };
  Object.assign(V.R6, { is: z => RIJ.has(z), klaar: () => vrij() && genoeg() && (af() || !!n().weet.vanavond.sjaan || !!n().weet.vanavond.lou), bank: () => af() ? H.bank : H.bankgenoeg,
    ochtend: () => n().heuvel ? [[H.wacht, wie.kaat.kamer === 'akkers' ? [wie.kaat.x, wie.kaat.y - 44] : null]] : [[H.kar, S.kamer && !S.oord ? deur() : V6.kar ? [V6.kar.x, V6.kar.y - 76] : null]],
    dag() { const q = n(); if (!q.zag.smoezen) return [[q.zag.bord ? H.vraag : H.bord, pijl('bord')]]; if (af()) return []; if (genoeg()) return !q.weet.vanavond.sjaan && !q.weet.vanavond.lou ? [[H.sjaan, pijl('sjaan')]] : [q.waar && q.waar !== 'herberg' ? [H.kijk, pijl(q.waar)] : [H.raam, pijl('herberg')]];
      const ver = id => { const p = pijl(id); return p ? Math.hypot(p[0] - ik.x, p[1] - ik.y) : 1e9; }; return ['bol', 'truus', 'fenna', 'joop', 'kaat'].filter(id => !q.om[id]).sort((a, b) => ver(a) - ver(b)).map(id => [H[id], pijl(id)]); },
    binnen: () => S.kamer === 'loods' && !n().om.joop && n().zag.smoezen ? [[H.joop, boven(PL.HENGEL)], [H.eruit, deur()]] : [[H.eruit, deur()]],
    avond: () => { const q = n(), Y = D.DAG23_EN.hint, bed = S.kamer === 'hol' ? [Y.bedhier, null] : [Y.bed, pijl('hol')]; return q.nacht ? [bed] : !q.zag.drempel ? [[H.klop, boven(PL.DEUR)]] : !q.zag.soep ? [q.kom ? [H.soep, [PL.KOM[0], PL.KOM[1] - 22]] : [H.zit, [PL.KOM[0], PL.KOM[1] - 22]]] : [S.kamer === 'hol' ? [H.mina, deur()] : [H.mina, [D.nacht3.TON.x, D.nacht3.TON.y - 52]], bed]; },
    nacht: () => [[L.n3[S.stap] || D.DAG23_EN.hint.bed, T[S.stap]?.doel((a, p) => ['', '', p])?.[2] || null]] });
  V.avondteken6 = () => { const q = n(); if (!dag6() || D.praatNu() || S.zwart || S.kamer || q.nacht) return []; return !q.zag.drempel ? [{ m: PL.DEUR, ver: 900 }] : q.zag.soep ? [{ m: wie.mina, ver: 900 }] : []; };

  // ---- wat Gloop zelf zegt en opschrijft
  const schrijf = (vlag, zin, l) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; let nieuw = 0; for (const [w, t, p] of l) if (p ? !E.ding(p) : !E.bladen().some(b => b.w === w && b.t.includes(t.slice(0, 18)))) { V.brief(6, w, t, p); nieuw = 1; } if (nieuw) { klank.schrijf?.(); M.meld(zin, 5); } };
  { const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.fase !== 'spel' || !dag6() || S.zwart || D.praatNu() || S.straks) return uit; const q = n();
      if (S.stap === 'v6ochtend' && !S.kamer && !S.oord && !q.zag.beginzin && S.sinds > 1) { q.zag.beginzin = 1; roep(ik, L.begin, 5); } if (S.stap === 'v6avond' && !S.kamer && !q.zag.avondzin && !q.zag.drempel && S.sinds > 1) { q.zag.avondzin = 1; roep(ik, L.avond, 4); }
      if (q.zag.kaathek) schrijf('b_kwart', L.brief.kwart, [['kaat', 'Quarter past eleven. And then the lights went out.']]); if (q.zag.drempel) schrijf('b_kaars', L.brief.kaars, [['gloop', '', 'd6kaars']]); if (q.zag.soep) q.weet.vanavond.opgelost ||= 9; /* ze liepen allemaal langs je heen naar binnen */
      if (q.nacht) schrijf('b_nacht', L.brief.nacht, [['gloop', '', 'd6bonen'], ['mina', D.GESPREK.n3.ruil[0][1]]]); return uit; }; }
  { const T1 = T.v6avond, oud = T1.kansen; T1.kansen = k => oud((o, r, soort, ...a) => k(o, o === P.hol && soort === 'naar binnen' ? 64 : r, soort, ...a)); }

  // ---- meteen op dag 6 beginnen
  { const oud = D.sprong.v6; D.sprong.v6 = () => { const vers = !S.vrij?.vijf; oud(); if (S.w1b) S.w1b.pin = null; if (!S.vrij.v) return; v().stuurt = null; v().hulp = 0; v().sprak = Object.fromEntries(Object.entries(v().sprak || {}).filter(([k]) => k[0] !== '6')); if (vers) for (const p of ['potten', 'dotlijst']) if (!E.ding(p)) V.brief(5, 'gloop', '', p); }; }
})();
