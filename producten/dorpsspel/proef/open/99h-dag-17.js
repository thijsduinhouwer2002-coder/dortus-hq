// Versie D: dag 17 in dezelfde vorm als dag 2 tot en met 16. Zinnen: 39-zzzzzzzzzzzzzzzzzzzzzzzz-dag17-en.js
// De dag zelf (wie de schuld kreeg, de trap, het haakje, Ivo, het randje van Nell, het raam) blijft in src/59-w17-dag.js, de stenen in 59-trapstenen.js, het raam in 55-dag-16.js. Test: test/open17.js
(() => {
  const E = D.boekje, V = D.vraag23, V17 = D.vrij17, L = D.DAG17_EN; if (!E || !V || !V17?.wie8 || !L) return;
  const M = D.motor, { S, klank } = M, G = D.GESPREK.vrij17, H = L.hint, KE = () => S.keus ||= {}, leeg = { zag: {}, weet: { brief: {} }, rand: [0, 0, 0, 0, 0, 0] }, n = () => S.vrij?.zeventien || leeg, z = () => n().zag, dag17 = () => E.vrij() && /^v17/.test(S.stap) && !!S.vrij.zeventien, vrij = () => dag17() && S.stap === 'v17vrij', pijl = V17.pijl, { nacht, wie8, naklaar, gelegd, over } = V17;

  const bordje = ['.bbbbbbbbbb.', '.bwwwwwwwwb.', '.bwwbbbbwwb.', '.bwbwbbwbwb.', '.bwwbbbbwwb.', '.bbbbbbbbbb.', '.....bb.....', '.....bb.....', '....gggg....']; for (const k of ['bol', 'joop', 'otter']) E.PIX['d17' + k] = bordje;
  Object.assign(E.PIX, { d17bel: ['.....bb.....', '....gwwg....', '...gwwggg...', '...gwgggg...', '..ggwggggg..', '..gggggggg..', '.gggggggggg.', '.....bb.....', '............'], d17brief: ['............', '.bbbbbbbbbb.', '.bwwwwwwwwb.', '.bwbbbbbwwb.', '.bbbbbbbbbb.', '.bwbbwwwwwb.', '.bwwwwwwwwb.', '.bbbbbbbbbb.', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[17] = Object.fromEntries([...Object.keys(L.geloof).map(k => ['vraag' + k, 'geloof17']), ...Object.keys(L.heuvel).map(k => ['heuvel' + k, 'heuvel17'])]); V.BEKEND.geloof17 = V.BEKEND.heuvel17 = () => false;
  V.RONDES[17] = id => { const q = V.vraag(17, id), l = [];
    if (id === 'kaat' && z().b_brief && !n().weet.brief?.lees) l.push(q('kaatbrief', { altijd: 1, blijft: 1, t: L.knop.brief, als: () => true, r: () => G.kaatlees.slice(1), dan: () => { V17.weet('brief', 'lees'); z().kaatlees = 1; } }));
    if (nacht() && L.geloof[id]) l.push(q('vraag' + id, { altijd: 1, blijft: 1, t: L.knop.vraag17, als: () => true, r: () => L.geloof[id] })); if (L.heuvel[id]) l.push(q('heuvel' + id, { altijd: 1, blijft: 1, t: L.knop.heuvel, als: () => true, r: () => L.heuvel[id] }));
    return [l, ...rest3(id)]; };

  // wat er uit zichzelf komt
  const NIET = new Set(['ivowerk', 'nellwerk', 'kaatlees']), gratis = id => { if (!vrij()) return null; const e = (V17.LIJST[id] || []).find(q => !NIET.has(q[0]) && !z()[q[0]] && (!/^nell/.test(q[0]) || z().nellwerk) && q[1]()); return e ? { k: e[0], d: 17, e } : null; };
  Object.assign(V.KLUS, {
    tillen: { wie: 'ivo', dag: 17, zag: 'ivowerk', mag: () => true, l: () => [['gloop', L.knop.tillen], ...G.ivowerk], ja: () => { z().ivowerk = 1; }, loopt: () => !!z().ivowerk && !z().ivowerkklaar, af: () => !!z().ivowerkklaar, bord: () => [...L.bord.tillen, pijl('ivo')] },
    rand: { wie: 'nell', dag: 17, zag: 'nellwerk', mag: gelegd, l: () => [['gloop', L.knop.rand], ...G.nellwerk], ja: () => { z().nellwerk = 1; }, loopt: () => !!z().nellwerk && !z().nellwerkklaar, af: () => !!z().nellwerkklaar, bord: () => !n().stapel ? [...L.bord.stapel, pijl('stapel17')] : over() > 2 ? [...L.bord.leg, pijl('bloem17'), `${6 - over()}/6`] : [...L.bord.nell, pijl('nell'), `${6 - over()}/6`] } }); V.KLAAR.push('tillen', 'rand');

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V17.klaar(), NAP = { bol: 'bol', joop: 'joop', otter: 'bord17', bel: 'prul' };
  const lijn = () => { const f = V17.fasenu(); return NAP[f] ? [[H[f], pijl(NAP[f])]] : f === 'trap' ? [[H.trap, pijl('trap17')]] : f === 'haak' ? [[H.haak, pijl('kaat')]] : z().b_brief && !n().weet.brief?.lees ? [[H.brief, pijl('kaat')]] : []; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [[H.buiten, deur()]], alleen: () => V17.fasenu() !== 'vrij' && !['tillen', 'rand'].some(k => V.KLUS[k].loopt()), dag: lijn, binnen: () => [[naklaar() && gelegd() ? H.eruit : H.buiten, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol'; return [...(z().raam ? [] : [[inhol ? H.eruit : H.raam, inhol ? deur() : pijl('raam17')]]), inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; } };

  V.meld(17, { naam: 'zeventien', api: V17, stappen: ['v17vrij', 'v17avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V17.LIJST).filter(gratis) : [],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, V17.fasenu(), q.gelegd, q.trap?.l?.length, q.stapel, q.rand.filter(Boolean).length, S.stap]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf opschrijft
  const schrijf = (vlag, zin, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (E.ding(p)) return; V.brief(17, 'gloop', '', p); klank.schrijf?.(); M.meld(zin, 5); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !vrij() || S.kamer === 'hol' || S.zwart || D.praatNu() || S.straks || V17.bezig || !nacht()) return uit_; if (S.sinds > 2) schrijf('b_brief', L.brief.brief, 'd17brief'); if (z().papier || naklaar()) schrijf('b_zaak', L.brief.zaak, 'd17' + wie8()); return uit_; }; }

  // ---- meteen op dag 17 beginnen
  { const oud = D.sprong.v17; D.sprong.v17 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^17/.test(k))); }; }
})();
