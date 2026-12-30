// Versie D: dag 27 in dezelfde vorm als dag 2 tot en met 26. Zinnen: 39-(34 z's)-dag27-en.js
// De dag zelf blijft in src/59-w27-dag.js, de schermen in src/59-w26-stembus.js. Test: test/open27.js
(() => {
  const E = D.boekje, V = D.vraag23, V27 = D.vrij27, L = D.DAG27_EN; if (!E || !V || !V27?.LIJST || !L) return;
  const M = D.motor, { S } = M, G = D.GESPREK.vrij27, H = L.hint, leeg = { zag: {}, weet: {} }, n = () => S.vrij?.zevenentwintig || leeg, z = () => n().zag, dag27 = () => E.vrij() && /^v27/.test(S.stap) && !!S.vrij.zevenentwintig, vrij = () => dag27() && S.stap === 'v27vrij', pijl = V27.pijl;
  Object.assign(E.PIX, { d27boon: ['............', '...hhhhhh...', '..hhhhhhrr..', '.hhhhhhrrrr.', '.hhbbhhrrrr.', '.hhbbhhhrrh.', '..hhhhhhhh..', '...hhhhhh...', '............'], d27bord: ['bbbbbbbbbbbb', 'bhhhbbbbhhhb', 'bhbhbhbbhbhb', 'bhhhbbbbhhhb', 'bbbhbhbbbbhb', 'bhhhbbbbhhhb', 'bbbbbbbbbbbb', '..b......b..', '..b......b..'], d27noot: ['............', '....pppppp..', '....p....p..', '....p....p..', '....p....p..', '..ppp..ppp..', '..ppp..ppp..', '............', '............'] });
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen: is deze boon van jou? En daarna: wat deed jij erin? Niemand verraadt het
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t))), wie = ['mina', ...Object.keys(G.over)];
  if (!wie.includes('kaat')) wie.push('kaat'); if (!wie.includes('cora')) wie.push('cora');
  V.ONDERWERP[27] = Object.fromEntries(wie.flatMap(id => [['leg27' + id, 'leg27'], ['stem27' + id, 'stem27']])); V.BEKEND.leg27 = V.BEKEND.stem27 = () => false;
  V.RONDES[27] = id => { const q = V.vraag(27, id), l = []; if (n().fase === 'wie' && wie.includes(id)) l.push(q('leg27' + id, { altijd: 1, blijft: 1, t: L.knop.leg27, als: () => true, r: () => { const r = V27.leg(id); if (id === 'mina') M.straks(.05, V27.mina); return r; } })); if (z().bus && G.over[id]) l.push(q('stem27' + id, { altijd: 1, blijft: 1, t: L.knop.stem27, als: () => true, r: () => G.over[id] })); return [l, ...rest3(id)]; };
  const gratis = id => { if (!vrij()) return null; const e = (V27.LIJST[id] || []).find(q => !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 27, e } : null; };

  // ---- hints
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V27.klaar();
  const lijn = () => { const N = n(), f = N.fase; if (f === 'bus') return [[H.bus, null]]; if (f === 'boon') return [[H.kijk, null], [H.stof, null]]; if (f === 'wie') return [[H.rond, null], [H.spoor, null], [H.laag, null], [H.vlak, V27.waar('mina')]]; if (f === 'prijs') return [[H.kaat, pijl('kaat')]]; if (f === 'cora') return [[H.cora, V27.waar('kar27')]]; const l = []; if (!z().riek) l.push(z().uien ? [H.uien, pijl('riek')] : [H.riek, pijl('riek')]); if (!z().ivo) l.push([H.ivo, pijl('ivo')]); return l.length ? l : [[H.niets, null]]; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [[H.bus, deur()]], dag: lijn, binnen: () => [[H.buiten, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol', bed = inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')]; if (V27.bezet()) return [[H.maat, null]]; if (!V27.open()) return n().lied && !n().steen && !inhol ? [[H.stoep, pijl('mina')], bed] : [bed]; return inhol ? [[H.buiten, deur()], bed] : [[H.herberg, V27.waar('inn27')], bed]; } };

  V.meld(27, { naam: 'zevenentwintig', api: V27, stappen: ['v27vrij', 'v27avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V27.LIJST).filter(gratis) : [],
    stand: () => { const q = n(); return [Object.keys(q.zag).length, q.fase, q.kar | 0, q.ui, q.lied, q.steen, V27.bezet(), S.stap]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf opschrijft. Zonder melding
  const schrijf = (vlag, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (!E.ding(p)) V.brief(27, 'gloop', '', p); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !dag27() || S.zwart || D.praatNu() || S.straks || V27.bezet()) return uit_; if (V27.na('wie')) schrijf('b_boon', 'd27boon'); if (V27.na('cora') && S.keus.d27_prijs !== 'niets') schrijf('b_bord', 'd27bord'); if (n().lied) schrijf('b_noot', 'd27noot'); return uit_; }; }

  // ---- meteen op dag 27 beginnen
  { const oud = D.sprong.v27; D.sprong.v27 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^27/.test(k))); }; }
})();
