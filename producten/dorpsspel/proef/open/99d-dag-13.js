// Versie D: dag 13 in dezelfde vorm als dag 2 tot en met 12. Zinnen: 39-zzzzzzzzzzzzzzzzzzzz-dag13-en.js
// De dag zelf (de briefjes, de zakken, de kar, het brood, de berichten) blijft in src/59-w13-dag.js, 59-glijbaan.js en 51-dag-12-beeld.js. Test: test/open13.js
// Niemand vraagt wie Kates hoed droeg, en niemand zegt wat het mandje is.
(() => {
  const E = D.boekje, V = D.vraag23, V13 = D.vrij13, L = D.DAG13_EN; if (!E || !V || !V13 || !L) return;
  const M = D.motor, { S, P, klank } = M, G = D.GESPREK.vrij13, H = L.hint, leeg = { zag: {}, weet: { vergeet: {}, onder: {} }, br: {}, weg: [], brood: [], mist: 0, fase: '' }, n = () => S.vrij?.dertien || leeg, z = () => n().zag, dag13 = () => E.vrij() && /^v13/.test(S.stap) && !!S.vrij.dertien, vrij = () => dag13() && S.stap === 'v13vrij', pijl = V13.pijl;

  Object.assign(E.PIX, { d13mouw: ['.bbbbb......', '.bgggbbb....', '.bggggggbb..', '.bggggggggb.', '..bbbggggggb', '.....bbgggwb', '.......bbwwb', '.........bb.', '............'], d13brief: ['.bbbbbb.....', '.bwwwwb.....', '.bwggwbbbbbb', '.bwwwwbwwwwb', '.bwggwbwggwb', '.bbbbbbwwwwb', '......bwggwb', '......bwwwwb', '......bbbbbb'], d13hond: ['bbbbbbbbbbbb', '.h.h.h.h.h..', '.h.h.h.h.h..', '............', '............', '.dd.....d...', 'dddddddd.d..', '..dddddd....', '..hddddd....'], d13mandje: ['............', '............', 'hhhhhhhhhhhh', '.bppbhbhbhb.', '.bpphbhpphb.', '.bhpbhbppbb.', '.bbhbhbhbhb.', '..bbbbbbbb..', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vraag van vandaag: iedereen vergeet iets
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[13] = Object.fromEntries(Object.keys(L.vergeet).map(k => ['vraag' + k, 'vergeet13'])); V.BEKEND.vergeet13 = () => false;
  V.RONDES[13] = id => [L.vergeet[id] ? [V.vraag(13, id)('vraag' + id, { altijd: 1, t: L.knop.vraag13, als: () => true, r: () => id === 'kaat' && (z().goed || !V13.heeft()) ? L.kaatna : L.vergeet[id] })] : [], ...rest3(id)];

  // wat er uit zichzelf komt
  const VANZELF = { riek: ['riek'], kaat: ['kaatsliep'], bol: ['bolwerkklaar'], vera: ['verawerkklaar'], otis: ['d13appel'] }, gratis = id => { if (!vrij()) return null; for (const k of VANZELF[id] || []) { const e = V13.LIJST[id].find(q => q[0] === k); if (e && !z()[k] && e[1]() && !(/klaar$/.test(k) && !z()[k.slice(0, -5)])) return { k, d: 13, e }; } return null; };
  const geproefd = () => n().brood.includes(2) && n().brood.includes(4), hangen = () => [0, 1, 2].filter(i => n().mist & 1 << i).length;
  Object.assign(V.KLUS, {
    zout: { wie: 'bol', dag: 13, zag: 'bolwerk', mag: () => true, l: () => [['gloop', L.knop.zout], ...G.bolwerk], ja: () => { z().bolwerk = 1; }, loopt: () => !!z().bolwerk && !geproefd(), af: geproefd, bord: () => [...L.bord.zout, pijl('brood'), `${n().brood.length}/5`] },
    bericht: { wie: 'vera', dag: 13, zag: 'verawerk', mag: () => true, l: () => [['gloop', L.knop.bericht], ...G.verawerk], ja: () => { z().verawerk = 1; }, loopt: () => !!z().verawerk && n().mist !== 7, af: () => n().mist === 7, bord: () => [...L.bord.bericht, pijl('mist'), `${hangen()}/3`] } }); V.KLAAR.push('zout', 'bericht');

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && n().fase === 'klaar' && V13.klaarbrief();
  const brieven = () => { if (V13.klaarbrief()) return []; const q = n(); if (q.hand) return [[H.geef, pijl('briefjes')]]; if (V13.gevonden()) return [[H.fout, null], [H.was, pijl('briefjes')]]; if (q.stap && q.br.stappen !== 2) return [[H.tel, pijl('briefjes')]]; return [[!Object.keys(q.br).length ? H.lees : V13.gezien() < 5 ? H.verder : H.zoek, pijl('briefjes')]]; };
  const LIJN = { hang: 'hang', truus: 'ijzer', kar: 'kar', teun: 'molen' }, molen = () => { const m = V13.lijn(); return m ? [[H[LIJN[m[0]]], pijl(m[0])]] : []; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [], dag: () => [...(S.oord === 'akkers' && !n().hand ? [...molen(), ...brieven()] : [...brieven(), ...molen()]), ...(gratis('riek') ? [[H.riek, pijl('riek')]] : []), ...(gratis('otis') && !klaar() ? [[H.otis, pijl('otis')]] : [])], binnen: () => { const b = brieven(), p = b.at(-1)?.[1]; return S.kamer === 'kaat' && b.length && !n().hand && !V13.gevonden() && !(n().stap && n().br.stappen !== 2) && p && Math.hypot(p[0] - deur()[0], p[1] - deur()[1]) > 2 ? b : [[H.eruit, deur()]]; },
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol'; return [...(V13.langs() ? [[H.hek, inhol ? deur() : pijl('hek')]] : []), ...(z().raam ? [] : [[H.raam, inhol ? deur() : pijl('raam')]]), inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; } };

  V.meld(13, { naam: 'dertien', api: V13, stappen: ['v13vrij', 'v13avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? ['riek', 'kaat', 'otis'].filter(gratis) : [],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, Object.values(q.br).join(), q.weg.length, q.hand, q.fase, q.brood.length, q.mist, q.stap ? 1 : 0]; }, voorbank: () => V13.klaarbrief() ? [] : [['gloop', L.open]], antwoord: () => !!z().goed && L.antwoord });

  // ---- wat Gloop zelf opschrijft. De mouw van vannacht staat er 's ochtends gewoon in, zonder melding
  const schrijf = (vlag, zin, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (E.ding(p)) return; V.brief(13, 'gloop', '', p); if (zin) { klank.schrijf?.(); M.meld(zin, 5); } };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !vrij() || S.zwart || D.praatNu() || S.straks || V13.bezig) return uit_; if (S.vrij.twaalf?.nacht) schrijf('b_mouw', '', 'd13mouw'); if (Object.values(n().br).includes(2)) schrijf('b_brief', L.brief.brief, 'd13brief'); if (z().goed) schrijf('b_hond', L.brief.hond, 'd13hond'); if (n().weet.onder.mandje) schrijf('b_mandje', L.brief.mandje, 'd13mandje'); return uit_; }; }

  // ---- meteen op dag 13 beginnen
  { const oud = D.sprong.v13; D.sprong.v13 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^13/.test(k))); }; }
})();
