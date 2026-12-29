// Versie D: dag 8 in dezelfde vorm als dag 2 tot en met 7. Zinnen: 39-zzzzzzzzzzzzzzz-dag8-en.js
// De dag zelf (de rij, de wiek, de kijker, de nacht in de molen) blijft in src/59-v8-dag.js en 56-*.js. Test: test/open8.js
(() => {
  const E = D.boekje, V = D.vraag23, V8 = D.vrij8, L = D.DAG8_EN; if (!E || !V || !V8 || !L) return;
  const M = D.motor, { S, P, klank, roep, ik } = M, T = D.dagen, N = D.NAMEN_EN, G = D.GESPREK.vrij8, H = L.hint, PL = V8.plek, v = () => S.vrij.v, leeg = { zag: {}, kd: {}, n4: {}, zak: {}, weet: {}, sok: 0, naai: 0 }, n = () => S.vrij?.acht || leeg, z = () => n().zag, dag8 = () => E.vrij() && /^v8/.test(S.stap) && !!S.vrij.acht, vrij = () => dag8() && S.stap === 'v8vrij';

  Object.assign(E.PIX, { d8bol: ['............', '....oooo....', '..oooooooo..', '....bbbb....', '...bbbb.....', '..bbbbbb....', '.bb.bbbb....', '....bbbb....', '....b..b....'], d8boek: ['............', '.bbbbbbbbbb.', '.bwwwwbwwwb.', '.bwddwbwdwb.', '.bwwwwbwwwb.', '.bwddwbwdwb.', '.bwwwwbwwwb.', '.bbbbbbbbbb.', '............'], d8pand: ['............', '.bbbbbbbbbb.', '.boobbooobb.', '.bbbbbbbbbb.', '.boobbobobb.', '.bbbbbbbbbb.', '.boobbooobb.', '.bbbbbbbbbb.', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[8] = Object.fromEntries(Object.keys(L.zeg).map(k => [k, 'nacht8'])); V.BEKEND.nacht8 = () => false;
  V.RONDES[8] = id => { const q = V.vraag(8, id), k = 'vraag' + id; return [L.zeg[k] ? [q(k, { altijd: 1, t: L.knop.vraag8, als: () => true, r: () => L.zeg[k] })] : [], ...rest3(id)]; };

  // wat iemand uit zichzelf vertelt, en de drie klussen
  const VANZELF = { teun: ['zeil'], vera: ['verawerkklaar'], riek: ['riekwerkklaar'], cora: ['corawerkklaar'] };
  const gratis = id => { const e = vrij() && (VANZELF[id] || []).map(k => V8.LIJST[id].find(q => q[0] === k)).find(q => q && !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 8, e } : null; };
  const extra = m => vrij() && m.id === 'riek' && z().riekwerk && n().naai < V8.STEKEN ? [['naai', L.knop.naai, V8.naaistart]] : [];
  const klus = (wie, k, tel, van, titel, tekst, p, ja) => ({ wie, dag: 8, zag: wie + 'werk', mag: () => wie === 'riek' || !!z().zakken, l: () => [['gloop', L.knop[k]], ...G[wie + 'werk']], ja: () => { n().zag[wie + 'werk'] = 1; ja?.(); }, loopt: () => !!z()[wie + 'werk'] && tel() < van, af: () => tel() >= van, bord: () => [titel, tekst, V8.pijl(p), `${tel()}/${van}`] });
  Object.assign(V.KLUS, { sok: klus('vera', 'sok', () => n().sok, 3, 'Spit up at the windsock', 'The wind blows to the left. Stand a little to the right.', 'sok'), lap: klus('riek', 'lap', () => n().naai, V8.STEKEN, `Hold the sack for ${N.riek}`, 'Hold E while the needle is in. Let go when it\'s out.', 'riek', () => V8.naaistart()), kar: klus('cora', 'kar', () => n().zak.kar || 0, V8.ZAKKEN, 'Load the cart', 'The goat only comes when you walk away.', 'zakken') }); V.KLAAR.push('sok', 'lap', 'kar');

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), pijl = V8.pijl, inmolen = () => S.kamer === 'molen';
  const R = { is: q => RIJ.has(q), klaar: () => vrij() && !!z().gebeld, bank: () => H.bank, ochtend: () => S.kamer ? [[H.ochtend, deur()]] : [[H.rij, pijl('rij')]],
    dag: () => { const g = z(); if (!g.zeil) return [[H.teun, pijl('teun')]]; if (!g.zakken) return [[H.wiek, pijl('zeil')]]; if (!g.gebeld) return [[H.molen, pijl('kijker')]]; return g.goed ? [] : [[H.schaduw, pijl('kijker')]]; },
    binnen: () => !inmolen() ? [[H.eruit, deur()]] : !z().zakken ? [[H.eruit, deur()]] : !z().kijker ? [[H.ladder, pijl('kijker')]] : !z().gebeld ? [[H.luister, null]] : [...(z().goed ? [] : [[H.schaduw, pijl('kijker')]]), [H.wacht, pijl('kijker')], [H.eruit, deur()]],
    avond: () => { const Y = D.DAG23_EN.hint, bed = S.kamer === 'hol' ? [Y.bedhier, null] : [Y.bed, pijl('hol')]; return n().nacht ? [bed] : inmolen() ? [[H.ladder, pijl('wacht')]] : [[H.waak, S.kamer === 'hol' ? deur() : pijl('wacht')], bed]; } };
  V.avondteken8 = () => [];

  // ---- naar bed zonder te waken: één keer een herinnering
  V.terugvraag8 = () => { const q = n(); if (!dag8() || q.nacht || q.zag.nogl) return false; q.zag.nogl = 1; S.ballon = []; roep(ik, L.nogl, 6); return true; };
  V.meld(8, { naam: 'acht', api: V8, stappen: ['v8ochtend', 'v8vrij', 'v8avond'], R, extra, gratis, praat: L.praat, wil: () => vrij() && !z().zeil ? ['teun'] : [],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, q.sok, q.naai, q.zak.kar, q.nacht]; },
    voorbank: () => !z().zakken ? [['gloop', L.open]] : !z().kijker ? [['gloop', L.kijker]] : [], antwoord: () => n().nacht ? N[S.keus?.log_pand] || false : z().goed && !z().gebeld && N.bol });

  // ---- wat Gloop zelf zegt en opschrijft
  const schrijf = (vlag, zin, l) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; let nieuw = 0; for (const [w, t, p] of l) if (p ? !E.ding(p) : !E.bladen().some(b => b.w === w && b.t.includes(t.slice(0, 18)))) { V.brief(8, w, t, p); nieuw = 1; } if (nieuw) { klank.schrijf?.(); M.meld(zin, 5); } };
  { const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.fase !== 'spel' || !dag8() || S.zwart || D.praatNu() || S.straks || V8.bezig) return uit; const q = n(), g = q.zag;
      if (S.stap === 'v8ochtend' && !S.kamer && !g.beginzin && S.sinds > 1) { g.beginzin = 1; roep(ik, L.beginzin, 5); } if (S.stap === 'v8avond' && S.kamer === (S.oord || null) && !g.avondzin && !q.nacht && S.sinds > 1) { g.avondzin = 1; roep(ik, L.avond, 4); }
      if (g.goed) schrijf('b_bol', L.brief.bol, [['gloop', '', 'd8bol']]); if (g.wacht) schrijf('b_wacht', L.brief.wacht, [['prul', 'The empty houses you may skip. Nobody goes in there.']]); if (g.gebeld) schrijf('b_bel', L.brief.bel, [['teun', 'I rang the bell that night. I assume.']]);
      if (q.nacht) schrijf('b_nacht', L.brief.nacht, [...(q.weet.wacht?.boek ? [['gloop', '', 'd8boek']] : []), ...(g.pand ? [['gloop', '', 'd8pand']] : [])]); return uit; }; }
  { const T1 = T.v8avond, oud = T1.kansen; T1.kansen = k => oud((o, r, soort, ...a) => k(o, o === P.hol && soort === 'naar binnen' ? 64 : r, soort, ...a)); }

  // ---- meteen op dag 8 beginnen
  { const oud = D.sprong.v8; D.sprong.v8 = () => { const vers = !S.vrij?.zeven; oud(); if (S.w1b) S.w1b.pin = null; if (!S.vrij.v) return; v().stuurt = null; v().hulp = 0; v().sprak = Object.fromEntries(Object.entries(v().sprak || {}).filter(([k]) => k[0] !== '8')); if (vers) for (const p of ['d7vet', 'd7streep']) if (!E.ding(p)) V.brief(7, 'gloop', '', p); }; }
})();
