// Versie D: dag 31 in dezelfde vorm als dag 2 tot en met 30. Zinnen: 39-(38 z's)-dag31-en.js. De dag zelf blijft in src/59-w31-dag.js, het feest in src/59-w31-0feest.js. Test: test/open31.js
(() => {
  const E = D.boekje, V = D.vraag23, V31 = D.vrij31, L = D.DAG31_EN; if (!E || !V || !V31 || !L) return;
  const M = D.motor, { S } = M, H = L.hint, n = () => S.vrij?.eenendertig || { zag: {}, weet: {} }, dag31 = () => E.vrij() && /^v31/.test(S.stap) && !!S.vrij.eenendertig;
  E.PIX.d31stoel = ['............', '.bb.....bb..', '.bhhhhhhhb..', '.bb.....bb..', '.bhhhhhhhb..', '.pppppppppp.', '.bbbbbbbbb..', '.bb.....bb..', '.bb.....bb..']; for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);
  V.ONDERWERP[31] = {}; V.RONDES[31] = () => [[]];
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H));
  const lijn = () => { const q = D.feest.staat(); if (!V31.bezet()) return [[H.rond, V31.pijl('stoel31')]]; if (q?.speelt === 'buik') return [[H.buik, null], ...q.heb.length > 1 ? [[H.wissel, null]] : [], [H.klaar, null]]; if (q?.speelt === 'wie') return [[q.steen ? H.zeg : H.wie, null]]; if (q?.speelt === 'loop') return [[q.m.some(z => z.zit) ? H.loop : H.moss, null]]; return []; };
  const R = { is: q => RIJ.has(q), klaar: () => false, bank: () => H.rond, ochtend: () => [[H.buiten, deur()]], dag: lijn, binnen: () => [[H.buiten, deur()]], avond: lijn };
  V.meld(31, { naam: 'eenendertig', api: V31, stappen: ['v31vrij', 'v31avond'], R, extra: () => [], gratis: () => null, praat: L.los, wil: () => [], stand: () => { const q = D.feest.staat(); return [V31.bezet(), S.stap, q?.speelt, n().feest?.deel, n().feest?.ligt?.length, !!q?.steen]; }, voorbank: () => [], antwoord: () => false });
  { const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.fase === 'spel' && dag31() && !S.zwart && !D.praatNu() && !S.kamer && !n().zag.b_stoel) { n().zag.b_stoel = 1; if (!E.ding('d31stoel')) V.brief(31, 'gloop', '', 'd31stoel'); } return uit; }; }
  { const oud = D.sprong.v31; D.sprong.v31 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^31/.test(k))); }; }
})();
