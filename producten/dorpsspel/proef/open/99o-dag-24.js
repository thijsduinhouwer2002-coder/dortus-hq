// Versie D: dag 24 in dezelfde vorm als dag 2 tot en met 23. Zinnen: 39-(31 z's)-dag24-en.js
// De dag en de kaarsen zelf blijven in src/59-w24-dag.js en src/59-w23-kaarsen.js. Test: test/open24.js
(() => {
  const E = D.boekje, V = D.vraag23, V24 = D.vrij24, L = D.DAG24_EN; if (!E || !V || !V24?.LIJST || !L) return;
  const M = D.motor, { S } = M, G = D.GESPREK.vrij24, H = L.hint, leeg = { zag: {}, weet: {} }, n = () => S.vrij?.vierentwintig || leeg, z = () => n().zag, dag24 = () => E.vrij() && /^v24/.test(S.stap) && !!S.vrij.vierentwintig, vrij = () => dag24() && S.stap === 'v24vrij', pijl = V24.pijl, KS = D.dompelen;

  Object.assign(E.PIX, { d24pot: ['............', '...hhhhhh...', '..hhhhhhhh..', '...rrrrrr...', '...rrrrrr...', '...rrrrrr...', '...rrrrrr...', '...rrrrrr...', '............'], d24acht: ['hhhhhhhhhhhh', 'h.h.h.h.h.h.', 'o.o.o.o.o.o.', 'o.o.o.o.o.o.', 'b.b.b.b.b.b.', '............', '...ooooobpb.', '..hhhhhhhhhh', '............'] });
  E.PIX.d24hij = ['............', '.hhhhhhhhhh.', '.h........h.', '.h.dd.dd..h.', '.h........h.', '.hhhhhhhhhh.', '...hh.......', '..hh........', '............'];
  for (const id in L.ding) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen. Iedereen heeft een antwoord, en niemand zegt iets
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  const WIE = { ...G.over, ...G.wie }, BOEK = Object.keys(D.RAAR.warm.b); delete WIE.fennapont;
  V.ONDERWERP[24] = { ...Object.fromEntries([...Object.keys(WIE), 'sjaan'].map(id => ['over24' + id, 'overkant24'])), pont24: 'pont24' }; for (const k of ['overkant24', 'pont24']) V.BEKEND[k] = () => false;
  V.RONDES[24] = id => { const q = V.vraag(24, id), l = [], o = (k, t, r) => l.push(q(k, { altijd: 1, blijft: 1, t: L.knop[t], als: () => true, r })), hoor = k => { V24.weet('overkant', 'zelf'); if (BOEK.includes(k)) V24.weet('overkant', k); };
    if (V24.nacht() && z().pot) { if (id === 'sjaan') o('over24sjaan', 'sal24', () => { hoor('sjaan'); return G.sjaan; }); else if (WIE[id]) o('over24' + id, id === 'ada' ? 'ada24' : 'overkant24', () => { hoor(id); return WIE[id]; }); if (id === 'fenna' && n().weet.overkant?.fenna && S.vrij.vijftien?.pont) o('pont24', 'pont24', () => { hoor('fennapont'); return G.wie.fennapont; }); }
    return [l, ...rest3(id)]; };
  const gratis = id => { if (!vrij()) return null; const e = (V24.LIJST[id] || []).find(q => !z()[q[0]] && q[1]()); return e ? { k: e[0], d: 24, e } : null; };

  // ---- hints: altijd iets wat je nu kunt doen. Ze zeggen nooit wiens antwoord scheef zit
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), klaar = () => vrij() && V24.klaar(), tel = () => V24.gehoord().length;
  const lijn = () => { const N = n(), l = []; if (N.fase === 'pot') return [[H.pot, pijl('bol')]]; if (N.fase === 'slik') return [[H.slik, null]]; if (N.fase === 'ruik') return [[H.ruik, null]]; if (V24.nacht() && !N.warm) { if (V24.kan() && tel() > 2) l.push([H.denk, V24.waar('brug24')]); else { l.push([tel() ? H.vraagnog : H.vraag, null]); if (!N.weet.overkant?.fenna && !N.weet.overkant?.joop) l.push([H.haven, pijl('fenna')]); if (V24.kan()) l.push([H.denk, V24.waar('brug24')]); } } if (!z().brug && !z().brugrecht) l.push([H.brug, pijl('truus')]); return l.length ? l : [[H.niets, null]]; };
  const R = { is: q => RIJ.has(q), klaar, bank: () => H.bank, ochtend: () => [[H.pot, deur()]], dag: lijn, binnen: () => [[H.buiten, deur()]],
    avond: () => { const Yh = D.DAG23_EN.hint, inhol = S.kamer === 'hol', bed = inhol ? [Yh.bedhier, null] : [Yh.bed, pijl('hol')], q = V24.bezet() && KS.staat(); if (q) return q.fase === 'blauw' ? [[H.blauw, null]] : q.fase !== 'dip' ? [[H.kijk, null]] : q.druip > 0 ? [[H.druipt, null]] : [[H.neer, null], [H.lang, null], [H.druipt, null]]; if (!V24.nacht() || n().kaars) return [bed]; return inhol ? [[H.buiten, deur()], bed] : [[H.stoel, V24.waar('stoel24')], bed]; } };

  V.meld(24, { naam: 'vierentwintig', api: V24, stappen: ['v24vrij', 'v24avond'], R, extra: () => [], gratis, praat: L.los, wil: () => vrij() ? Object.keys(V24.LIJST).filter(gratis) : [],
    stand: () => { const q = n(), k = KS.staat(); return [Object.keys(q.zag).length, q.fase, q.kaars, q.warm, Object.keys(q.weet.overkant || {}).length, k?.fase, k?.laag, S.stap]; }, voorbank: () => [], antwoord: () => false });

  // ---- wat Gloop zelf tekent. Zonder melding, en zonder vraag bij de achtste kaars
  const schrijf = (vlag, p) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; if (!E.ding(p)) V.brief(24, 'gloop', '', p); };
  { const oud = D.stap; D.stap = dt => { const uit_ = oud(dt); if (S.fase !== 'spel' || !dag24() || S.zwart || D.praatNu() || S.straks || V24.bezig) return uit_; if (z().pot) schrijf('b_pot', 'd24pot'); if (n().warm) schrijf('b_hij', 'd24hij'); if (n().kaars) schrijf('b_acht', 'd24acht'); return uit_; }; }

  // ---- meteen op dag 24 beginnen
  { const oud = D.sprong.v24; D.sprong.v24 = () => { oud(); if (S.w1b) S.w1b.pin = null; const v = S.vrij.v; if (!v) return; v.stuurt = null; v.hulp = 0; v.sprak = Object.fromEntries(Object.entries(v.sprak || {}).filter(([k]) => !/^24/.test(k))); }; }
})();
