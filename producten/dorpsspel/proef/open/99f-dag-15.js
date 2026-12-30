// Versie D: dag 15 in dezelfde vorm als dag 2 tot en met 14. Zinnen: 39-zzzzzzzzzzzzzzzzzzzzzz-dag15-en.js
// De dag zelf (de bel, de kade, Joe en Fenna, de pont, het bankje) blijft in src/59-w15-dag.js, nacht 7 in src/53-nacht-7.js en 58-mist.js, ketsen in 59-ketsen.js. Test: test/open15.js
// Vandaag hoeft er niets: geen klusjes, en de hints zeggen alleen waar iets te doen is. Wie doorslaapt, hoort morgen om vijf uur weer de bel.
(() => {
  const E = D.boekje, V = D.vraag23, V15 = D.vrij15, L = D.DAG15_EN; if (!E || !V || !V15?.ketsmag || !L) return;
  const M = D.motor, { S, klank } = M, H = L.hint, leeg = { zag: {}, weet: { bel: {} }, fase: '', mist: {} }, n = () => S.vrij?.vijftien || leeg, z = () => n().zag, dag15 = () => E.vrij() && /^v15/.test(S.stap) && !!S.vrij.vijftien, vrij = () => dag15() && S.stap === 'v15vrij', pijl = V15.pijl, was = () => !!n().mist?.klaar;

  Object.assign(E.PIX, { d15boot: ['............', 'dd.dd..dd.dd', '............', '.bb......bb.', '.bhhhhhhhhb.', '..bhhhhhhb..', '...bbbbbb...', 'gg..gg..gg..', '..gg..gg..gg', '............'], d15kaart: ['............', 'bbbbbbbbbbb.', 'bhhhhhhbhhhb', 'bhdddhbhbhhb', 'bhhhhhhbhhb.', 'bhddhbhbhbhb', 'bhhhhhbbbhhb', '.bbbbbbbbbbb', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[15] = Object.fromEntries([...Object.keys(L.bel).map(k => ['vraag' + k, 'bel15']), ...Object.keys(L.roeiboot).map(k => ['boot' + k, 'boot15'])]); V.BEKEND.bel15 = V.BEKEND.boot15 = () => false;
  V.RONDES[15] = id => { const q = V.vraag(15, id), l = [];
    if (id === 'joop' && V15.ketsmag()) l.push(q('kets' + (n().ketst || 0) /* nog een keer mag altijd */, { altijd: 1, blijft: 1, t: L.knop.kets, als: () => true, r: () => [['joop', L.kets]], dan: () => { n().ketst = (n().ketst || 0) + 1; V15.ketsen(); } }));
    if (id === 'fenna' && V15.pontmag()) l.push(q('vaar', { altijd: 1, blijft: 1, t: L.knop.vaar, als: () => true, r: () => D.GESPREK.vrij15.pont.slice(0, 1), dan: () => V15.pontstart() }));
    if (id === 'joop' && was() && z().gekets) l.push(q('joopthuis', { altijd: 1, blijft: 1, t: L.knop.thuis, als: () => true, r: () => D.GESPREK.vrij15.joopthuis.slice(1) }));
    if (L.bel[id]) l.push(q('vraag' + id, { altijd: 1, t: L.knop.vraag15, als: () => true, r: () => L.bel[id] })); if (was() && L.roeiboot[id]) l.push(q('boot' + id, { altijd: 1, blijft: 1, t: L.knop.boot, als: () => true, r: () => L.roeiboot[id] }));
    return [l, ...rest3(id)]; };

  // wat er uit zichzelf komt
  const NIET = new Set(['joopthuis', 'nietjoop']), gratis = id => { if (!vrij()) return null; const e = (V15.LIJST[id] || []).find(q => !NIET.has(q[0]) && !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 15, e } : null; };

  // ---- hints
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V15.klaar(), doel = () => { let p = null; try { p = D.dagen[S.stap].wijst?.((_, q) => ['', '', q])?.[2]; } catch (e) { /* deze stap wijst niets aan */ } return p || null; };
  const N7 = () => D.n7.staat(), bijjoop = () => S.kamer === 'joop', ergens = () => S.kamer && S.kamer !== S.oord && !bijjoop();
  const NACHT = V.nacht7 = { n7Pet: () => [[ergens() ? H.eruit : !bijjoop() ? H.kier : N7().kaart === 1 ? H.kaartje : H.plafond, ergens() ? deur() : doel()]], n7Boot: () => [[bijjoop() ? H.buiten : H.boot, bijjoop() ? deur() : doel()]], n7Terug: () => [[!bijjoop() ? H.terug : N7().pet === 2 ? H.beker : H.terugleg, doel()]], n7Kaartje: () => [[H.kaart, null]], n7Uit: () => [[H.weg, bijjoop() ? deur() : null]], v15bel: () => [] };
  const kies = () => { const u = V15.uitkomst(), l = []; if (n().fase === 'haven') return [[H.haven, pijl('kade')]]; if (n().fase === 'niet') return [[H.niet, pijl('fenna')]]; const g = gratis('fenna')?.k; if (g) l.push([H[g], pijl('fenna')]); else if (V15.schip() && u === 'gebeld' && !n().hek) l.push([H.durft, null]);
    if (!z().gekets && V15.ketsmag()) l.push([H.kets, pijl('joop')]); if (V15.pontmag()) l.push([H.pont, pijl('fenna')]); if (gratis('teun')) l.push([H.klep, pijl('teun')]); if (gratis('prul')) l.push([H.stemming, pijl('prul')]); return l; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [], dag: kies, binnen: () => [[H.eruit, deur()]], nacht: () => NACHT[S.stap]?.() || [],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol'; return [...(S.oord === 'haven' && !z().bankje ? [[H.bankje, pijl('bol')]] : []), inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]]; } };

  V.meld(15, { naam: 'vijftien', api: V15, stappen: ['v15vrij', 'v15avond', ...Object.keys(NACHT)], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V15.LIJST).filter(gratis) : [],
    stand: () => { const q = n(), s = S.n7 || {}; return [Object.keys(q.zag).length, q.fase, q.hek, q.pont, q.thuis, q.samen, S.stap, s.pet, s.kaart, s.beker]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf opschrijft, pas de ochtend na de mist
  const schrijf = (vlag, zin, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (E.ding(p)) return; V.brief(15, 'gloop', '', p); klank.schrijf?.(); M.meld(zin, 5); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !vrij() || !was() || S.sinds < 2 || S.zwart || D.praatNu() || S.straks || V15.bezig) return uit_; schrijf('b_boot', L.brief.boot, 'd15boot'); if (S.sinds > 4) schrijf('b_kaart', L.brief.kaart, 'd15kaart'); return uit_; }; }

  // ---- meteen op dag 15 beginnen
  { const oud = D.sprong.v15; D.sprong.v15 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^15/.test(k))); }; }
})();
