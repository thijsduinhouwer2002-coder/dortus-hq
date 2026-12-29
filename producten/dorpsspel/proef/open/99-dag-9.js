// Versie D: dag 9 in dezelfde vorm als dag 2 tot en met 8. Zinnen: 39-zzzzzzzzzzzzzzzz-dag9-en.js
// De dag zelf (de planken, de bank van Tilda, het smeden, het raam) blijft in src/59-v9-*.js, 59-smeden.js en 48-dag-8.js. Test: test/open9.js
(() => {
  const E = D.boekje, V = D.vraag23, V9 = D.vrij9, L = D.DAG9_EN; if (!E || !V || !V9 || !L) return;
  const M = D.motor, { S, P, klank } = M, N = D.NAMEN_EN, G = D.GESPREK.vrij9, H = L.hint, T = D.dagen, leeg = { zag: {}, weet: { hoepels: {} }, heb: {}, bank: {}, klaar: {}, weer: {}, kids: [], fase: '' }, n = () => S.vrij?.negen || leeg, z = () => n().zag, dag9 = () => E.vrij() && /^v9/.test(S.stap) && !!S.vrij.negen, vrij = () => dag9() && S.stap === 'v9vrij', pijl = V9.pijl;

  Object.assign(E.PIX, { d9briefje: ['............', '..wwwwwwww..', '..wddddddw..', '..wwwwwwww..', '..wdddddww..', '..wwwwwwww..', '..wdddwwww..', '..wwwwwwww..', '............'], d9hamer: ['............', '..dddddd....', '..dddddd....', '..dddddd....', '....bb......', '....bb......', '....bb......', '....bb......', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[9] = Object.fromEntries(Object.keys(L.zeg).map(k => [k, 'stuk9'])); V.BEKEND.stuk9 = () => false;
  V.RONDES[9] = id => { const q = V.vraag(9, id), k = 'vraag' + id; return [L.zeg[k] ? [q(k, { altijd: 1, t: L.knop.vraag9, als: () => true, r: () => L.zeg[k] })] : [], ...rest3(id)]; };

  // wat iemand uit zichzelf vertelt: alles uit de lijst van de dag, behalve de klussen
  const gratis = id => { const e = vrij() && (id === 'ivo' && !z().teun ? [] /* eerst Teds vraag, dan pas zijn antwoord */ : V9.LIJST[id] || []).find(q => !/werk$/.test(q[0]) && !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 9, e } : null; };
  const extra = m => !vrij() ? [] : m.id === 'truus' && V9.smidse() && V9.kanivo() ? [['ivohelpt', G.ivowerk[0][1], V9.ivohelpt]] : m.id === 'otis' && z().otiswerk && !n().dam ? [['zet', L.knop.zet, V9.dammen]] : [];
  const alle7 = () => n().kids.length + (n().mina ? 1 : 0);
  Object.assign(V.KLUS, {
    bel: { wie: 'ada', dag: 9, zag: 'adawerk', mag: () => !!z().terugada, l: () => [['gloop', L.knop.bel], ...G.adawerk], ja: () => { n().zag.adawerk = 1; }, loopt: () => !!z().adawerk && alle7() < 7, af: () => alle7() >= 7, bord: () => ['Ring the bell', 'Walk up to a kid and ring it. Loudly.', pijl('kids'), `${alle7()}/7`] },
    dam: { wie: 'otis', dag: 9, zag: 'otiswerk', mag: () => !!z().terugotis || !!z().stukotis && !!z().opgelost, l: () => [['gloop', L.knop.dam], ...G.otiswerk], ja: () => { n().zag.otiswerk = 1; V9.dammen(); }, loopt: () => !!z().otiswerk && !n().dam, af: () => !!n().dam, bord: () => [`Make a move for ${N.otis}`, 'For the side that\'s losing.', pijl('otis')] } }); V.KLAAR.push('bel', 'dam');

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H));
  const draad = () => { const q = n(), g = q.zag, al = Object.keys(q.bank).length; if (!g.teun) return ['teun', 'teun']; if (!g.rij) return ['rij', 'rij']; if (/jij|draait/.test(q.fase)) return null; if (q.fase === 'beugel') return ['molen', 'molen']; if (/smeed|na/.test(q.fase)) return ['smeed', 'tilda']; if (q.fase === 'hamer') return M.tel('hamer') ? ['geef', 'tilda'] : ['hamer', 'hamer'];
    if (g.opgelost) return ['blijf', 'tilda']; if (V9.raadsel() && (al > 3 || (q.vroeg || 0) < al)) return ['denk', 'tilda']; if (V9.mee().length) return ['bankt', 'bankt']; return V9.raadsel() || al > 1 && q.bank.ijzer ? ['nogeen', 'rij'] : ['neem', 'rij']; };
  const nu1 = () => { const d = draad(), leeg1 = d?.[0] === 'bankt' && Object.keys(n().heb).length < 2; /* alleen Teds ijzer: neem eerst iets van een ander mee */ return !d ? [] : [...(leeg1 ? [[H.neem, pijl('rij')]] : []), [H[d[0]], pijl(d[1])]]; }, terug = () => [['cora', n().klaar.emmer && !n().weer.emmer], ['ada', n().klaar.belletje && !z().terugada], ['otis', n().klaar.dopje && !z().terugotis]].filter(q => q[1]).map(([id]) => [H[id], pijl(id)]);
  const bijna = () => /hamer|smeed|na|beugel/.test(n().fase); /* midden in het verhaal: dan geen klusjes ertussen */
  const klaar = () => vrij() && /jij|draait/.test(n().fase), R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => S.kamer ? [[H.ochtend, deur()]] : [[V9.nacht4() ? H.pand : H.poster, pijl('pand')]],
    dag: () => [...nu1(), ...(bijna() ? [] : terug())], alleen: () => bijna(), binnen: () => { const l = V9.smidse() ? nu1() : []; return l.length ? l : [[H.eruit, deur()]]; },
    avond: () => { const Y = D.DAG23_EN.hint, bed = S.kamer === 'hol' ? [Y.bedhier, null] : [Y.bed, pijl('hol')]; return z().raam ? [bed] : [[H.raam, S.kamer === 'hol' ? deur() : pijl('raam')], bed]; } };

  V.meld(9, { naam: 'negen', api: V9, stappen: ['v9ochtend', 'v9vrij', 'v9avond'], R, extra, gratis, praat: L.praat,
    wil: () => !vrij() ? [] : !z().teun ? ['teun'] : !z().rij ? ['otis'] : ['cora', 'ada', 'otis'].filter(id => /^terug|klaar$/.test(gratis(id)?.k || '')),
    stand: () => { const q = n(); return [Object.keys(q.zag).length, Object.keys(q.bank).length, Object.keys(q.heb).length, q.fase, q.kids.length, q.mina, q.dam]; },
    voorbank: () => !z().teun ? [['gloop', L.open]] : klaar() ? [] : [['gloop', L.beugel]], antwoord: () => !!z().opgelost && !n().weet.hoepels.briefje && L.antwoord });

  // ---- wat Gloop zelf opschrijft
  const schrijf = (vlag, zin, l) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; let nieuw = 0; for (const [w, t, p] of l) if (p ? !E.ding(p) : !E.bladen().some(b => b.w === w && b.t.includes(t.slice(0, 18)))) { V.brief(9, w, t, p); nieuw = 1; } if (nieuw) { klank.schrijf?.(); M.meld(zin, 5); } };
  { const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.fase !== 'spel' || !dag9() || S.zwart || D.praatNu() || S.straks || V9.bezig) return uit; const g = z();
      if (g.opgelost) schrijf('b_hamer', L.brief.hamer, [['gloop', '', 'd9hamer']]);
      if (g.glas) schrijf('b_glas', L.brief.glas, [['truus', 'The night of the party, I was outside. I couldn\'t hold my glass still.'], ...(n().fase === 'jij' ? [] : [['truus', 'There was a light by the cave. I should have said something.'], ['truus', 'No name. Money, though. I thought it was for the party. Cider.']]), ['gloop', '', 'd9briefje']]);
      if (g.ton) schrijf('b_ton', L.brief.ton, [['sjaan', 'This? Came by boat. Why?']]); return uit; }; }
  { const T1 = T.v9avond, oud = T1.kansen; T1.kansen = k => oud((o, r, soort, ...a) => k(o, o === P.hol && soort === 'naar binnen' ? 64 : r, soort, ...a)); }

  // ---- meteen op dag 9 beginnen
  { const oud = D.sprong.v9; D.sprong.v9 = () => { const vers = !S.vrij?.acht; oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => k[0] !== '9')); if (vers) for (const p of ['d8bol', 'd8boek', 'd8pand']) if (!E.ding(p)) V.brief(8, 'gloop', '', p); }; }
})();
