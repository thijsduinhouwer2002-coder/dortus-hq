// Nacht 4: de wacht in de molen. Bijna alles gebeurt in het kijkerscherm (56-kijker.js), dit brengt je erheen en onthoudt wat je opschreef.
// Begin: D.sprong.n4(), of vanzelf na dag 7. Daarna D.sprong.d8, en als die er niet is het einde.
// Onthoudt in S.keus: log_pand (prul, leeg of een naam), log_ruil (ja, nee), log_sjaan_rivier (ja, nee), bel (lijst van deuren), deken ('bobbel').
D.sprong = D.sprong || {};
(() => {
  const M = D.motor, { S, ik, hond, wie, naar, noteer, P } = M, T = D.dagen, B4 = D.BOEK.n4, LADDER = { x: 272, y: 143, kamer: 'molen' };
  if (!M.STAPPEN.includes('n4In')) M.STAPPEN.push('n4In'); M.UUR.n4In = 1345; M.DAGVAN.n4In = 7;
  Object.assign(D.DOEL, { n4In: D.DOEL.n4.n4Pet }); for (const q of ['rustig', 'pand', 'deken']) D.BOEK['n4_' + q] = B4[q];
  const n4 = () => S.n4 = S.n4 || {}, open = () => D.kijker.open({ onthoud: n4(), klaar });
  T.n4In = { overal: true, doel: d => d('n4In', S.kamer === 'molen' ? [LADDER.x, LADDER.y - 62] : S.kamer && S.kamer !== 'akkers' ? null : [206, 296, 'akkers']),
    // Teun zit boven, dus beneden is niemand. De deur is nooit op slot
    tik: () => { S.deur.molen = true; const m = wie.teun; if (m) m.binnen = true; },
    kansen: k => { if (S.kamer === 'molen') k(LADDER, 30, 'omhoog', open, 40); } };
  const klaar = u => { const k = S.keus = S.keus || {}; Object.assign(k, { log_pand: u.pand || 'leeg', log_ruil: u.ruil, log_sjaan_rivier: u.rivier, bel: [...u.bel], deken: 'bobbel' }); n4().klaar = 1; noteer('n4_rustig'); if (n4().kijker?.gezien?.pand2) noteer('n4_pand'); if (u.deken) noteer('n4_deken'); S.nacht = 0; ik.hoed = null;
    if (D.sprong.d8) D.sprong.d8(); else M.overgang(M.einde); };
  D.sprong.n4 = () => { M.d7klaar(); M.wakker([], P.hol.x, P.hol.y + 14); S.vdag = 7; S.d7 = { gezegd: 1 }; S.tijd = 1330; S.mensen.forEach(m => { if (!m.gebied) Object.assign(m, { binnen: true, route: null }); }); Object.assign(hond, { x: ik.x + 22, y: ik.y, route: null }); naar('n4In'); };
})();
