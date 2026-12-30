// Versie D: dag 19 in dezelfde vorm als dag 2 tot en met 18. Zinnen: 39-zzzzzzzzzzzzzzzzzzzzzzzzzz-dag19-en.js
// Een rustdag zonder klein raadsel. De dag zelf (deurstopper, sleuteltje, derde bewijs, palen, boot, het raam) blijft in src/59-w19-dag.js, het vliegeren in 59-vlieger.js, Wim die wakker wordt in 57-dag-18.js. Test: test/open19.js
(() => {
  const E = D.boekje, V = D.vraag23, V19 = D.vrij19, X = D.d18, L = D.DAG19_EN; if (!E || !V || !V19?.LIJST || !L) return;
  const M = D.motor, { S, klank } = M, H = L.hint, leeg = { zag: {}, weet: {} }, n = () => S.vrij?.negentien || leeg, z = () => n().zag, dag19 = () => E.vrij() && /^v19/.test(S.stap) && !!S.vrij.negentien, vrij = () => dag19() && S.stap === 'v19vrij', pijl = V19.pijl, KE = () => S.keus ||= {}, nacht = V19.nacht;

  Object.assign(E.PIX, { d19sleutel: ['............', '.ooo........', 'oo.oo.......', 'o...ooooooo.', 'oo.oo..o.o..', '.ooo...o.o..', '............', '............', '............'], d19enkels: ['bbbbbbbbbbbb', 'bwwwwwwwwwwb', 'bwrrrrwwwwwb', 'bwwwwwwwwwwb', 'bwggggggggwb', 'bwggggggwwwb', 'bwggggggggwb', 'bwwwwwwwwwwb', 'bbbbbbbbbbbb'], d19tafel: ['bbbbbbbbbbbb', 'b....bb....b', 'b..w.bb.w..b', 'b.w..bb..w.b', 'bbbbbbbbbbbb', '...wwwwww...', 'd...wwww...d', 'bbbbbbbbbbbb', '.bb......bb.'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[19] = Object.fromEntries([...Object.keys(L.stil).map(k => ['stil' + k, 'stil19']), ...Object.keys(L.ziek).map(k => ['ziek' + k, 'ziek19'])]); V.BEKEND.stil19 = V.BEKEND.ziek19 = () => false;
  V.RONDES[19] = id => { const q = V.vraag(19, id), l = []; for (const k of ['stil', 'ziek']) if (L[k][id]) l.push(q(k + id, { altijd: 1, blijft: 1, t: L.knop[k + '19'], als: () => true, r: () => L[k][id] })); return [l, ...rest3(id)]; };

  // wat er uit zichzelf komt. Het touw van Riek is een klusje: daar mag je nee op zeggen
  const gratis = id => { if (!vrij()) return null; const e = (V19.LIJST[id] || []).find(q => q[0] !== 'kaattouw' && !z()[q[0]] && q[1]()); return e ? { k: e[0].replace(/^(teun|fenna)klaar$/, '$1slaap') /* geen klusje: anders zegt de hint dat iets af is */, d: 19, e } : null; };
  V.KLUS.palen19 = { wie: 'kaat', dag: 19, zag: 'kaattouw', mag: () => V19.touwfase() && !V19.bewijs(), l: () => [['gloop', L.knop.palen19], ...V19.kaattekst()], ja: () => { z().kaattouw = 1; klank.pak(); }, loopt: () => !!z().kaattouw && !KE().palen, af: () => !!KE().palen, bord: () => X.staan() ? [...L.bord.knopen, pijl('riek')] : [...L.bord.palen, pijl('touw19'), `${S.d18?.paal0 || S.d18?.paal1 ? 1 : 0}/2`] }; V.KLAAR.push('palen19');

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V19.klaar(), heuvel = () => S.oord === 'heuvel';
  const lijn = () => { const l = []; if (heuvel() && nacht() && !z().vel && !n().vlieger) l.push([H.ssst, pijl('deur19')]); if (V19.klasbuiten()) l.push([n().gepraat ? H.vlieg : !heuvel() ? H.klasver : nacht() ? H.klas : H.klashard, pijl('mina')]); if (nacht() && !n().sleutel && !n().vlieger && z().vel) l.push([H.sleutel, pijl('deur19')]); if (V19.bewijs()) l.push([heuvel() ? H.bewijs : H.bewijsver, pijl('kaat')]);
    if (nacht()) { if (V19.touwfase() && !V19.bewijs() && !z().kaattouw) l.push([V19.kaathier() ? H.kaathier : H.kaat, pijl('kaat')]); if (!z().teunklaar) l.push([H.teun, pijl('teun')]); if (X.drijft()) l.push([S.oord === 'haven' ? H.boot : H.fenna, pijl('pont19')]); else if (KE().n9_fenna === 'goed' && !z().fennaklaar) l.push([H.fenna, pijl('fenna')]); } return l; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [[H.eruit, deur()]], dag: lijn, binnen: () => [[H.eruit, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol'; return [...(z().raam ? [] : [inhol ? [H.eruit, deur()] : [H.raam, pijl('raam19')]]), inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; } };

  V.meld(19, { naam: 'negentien', api: V19, stappen: ['v19vrij', 'v19avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V19.LIJST).filter(gratis) : [],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, q.gepraat, q.vlieger, q.sleutel, KE().palen, S.stap]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf opschrijft. Over wat er door het hoge gras loopt zegt het boekje niets: dat moet je zelf zien
  const schrijf = (vlag, zin, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (E.ding(p)) return; V.brief(19, 'gloop', '', p); if (!zin) return; klank.schrijf?.(); M.meld(zin, 5); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !dag19() || S.zwart || D.praatNu() || S.straks || V19.bezig) return uit_; if (z().wakker) schrijf('b_sleutel', L.brief.sleutel, 'd19sleutel'); if ((KE().kast_laden || []).includes('enkels')) schrijf('b_enkels', L.brief.enkels, 'd19enkels'); if (z().raam) schrijf('b_tafel', L.brief.tafel, 'd19tafel'); return uit_; }; }

  // ---- meteen op dag 19 beginnen
  { const oud = D.sprong.v19; D.sprong.v19 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^19/.test(k))); }; }
})();
