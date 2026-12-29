// Versie D: dag 7 in dezelfde vorm als dag 2 tot en met 6. Zinnen: 39-zzzzzzzzzzzzzz-dag7-en.js
// De dag zelf (de deur, verstoppertje, het krijtspoor, de grot, de twee kaarsen) blijft in src/58-v7-*.js en 57-*.js. Test: test/open7.js
(() => {
  const E = D.boekje, V = D.vraag23, V7 = D.vrij7, L = D.DAG7_EN; if (!E || !V || !V7 || !L) return;
  const M = D.motor, { S, ik, wie, P, klank, roep } = M, T = D.dagen, G = D.GESPREK.vrij7, H = L.hint, PL = V7.plek, v = () => S.vrij.v, leeg = { zag: {}, vond: {}, grot: {}, steen: [], sp: [0, 0], weet: { tijd: {}, kaars: {} } }, n = () => S.vrij?.zeven || leeg, dag7 = () => E.vrij() && /^v7/.test(S.stap) && !!S.vrij.zeven, vrij = () => dag7() && S.stap === 'v7vrij', gez = k => !!n().grot.gezien?.[k], zoek = () => gez('vet') && gez('streep'), gevonden = () => Object.keys(n().vond).length, schoon = () => n().steen.filter(s => s === 2).length; /* n() en niet V7.staat(): die maakt dag 7 aan, ook als het nog dag 6 is */

  Object.assign(E.PIX, { d7vet: ['............', '....dddd....', '...dwwwwd...', '...wwwwwwd..', '...wwwwwwwd.', '...wwwwwwww.', '...dwwwwwww.', '..bbbbbbbbbb', '............'], d7streep: ['.....o......', '....ooo.....', '.....d......', '....www.....', '....www.....', '....ggg.....', '....www.....', '..bbbbbbb...', '............'] });
  for (const id of ['d7vet', 'd7streep']) E.DING.unshift([/^(?!)/, id, [id], L.ding[id]]);

  // ---- de vragen
  const lees = l => () => l, rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.ONDERWERP[7] = Object.fromEntries(Object.keys(L.zeg).map(k => [k, 'grot'])); V.BEKEND.grot = () => false;
  V.RONDES[7] = id => { const q = V.vraag(7, id); return [L.zeg['vraag' + id] ? [q('vraag' + id, { altijd: 1, t: L.knop.vraag7, als: () => !!n().zag.ingrot, r: lees(L.zeg['vraag' + id]) })] : [], ...rest3(id)]; };

  // laten zien wat je vond, en Kate over Mina: dat kost geen vraag
  const rij = (m, k, t) => { const q = V7.LIJST[m.id]?.find(r => r[0] === k); return q && q[1]() && (!n().zag[k] || k === 'vetkaat') ? [[k, t, () => V7.zegen(m, q)]] : []; };
  const extra = m => { if (!vrij()) return []; const id = m.id; return [...rij(m, 'vet' + id, L.knop.vet), ...(id === 'kaat' ? rij(m, 'kaatspeel', L.knop.kaatspeel) : []), ...(id === 'sjaan' ? rij(m, 'sjaandag', L.knop.sjaandag) : [])]; };
  const gratis = id => { const e = vrij() && id === 'nell' && V7.LIJST.nell.find(q => q[0] === 'nellstenenklaar' && !n().zag[q[0]] && q[1]()); return e ? { k: e[0], d: 7, e } : null; };
  Object.assign(V.KLUS, { stenen: { wie: 'nell', dag: 7, zag: 'nellstenen', l: () => [['gloop', L.knop.stenen], ...G.nellstenen], ja: () => { n().zag.nellstenen = 1; }, loopt: () => !!n().zag.nellstenen && schoon() < 5, af: () => schoon() >= 5, bord: () => ['Roll over five old stones', 'At the graveyard. Gently.', V7.pijl('nellwerk'), schoon() + '/5'] } }); V.KLAAR.push('stenen');

  // ---- hints: altijd iets wat je nu kunt doen
  const deur = () => { const r = M.kiesHier(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, RIJ = new Set(Object.values(H)), pijl = V7.pijl, klaar = () => zoek() && V7.uitgelegd() && (!!n().zag.vetkaat || !V7.heeft());
  const spel = () => n().spel === 0 ? [[H.mina, pijl('mina')]] : n().spel === 1 ? gevonden() === 3 ? [[H.orch, pijl('mina')]] : ['otis', 'bol', 'mina'].filter(id => !n().vond[id]).map(id => [H[id === 'mina' ? 'zmina' : id], pijl('z' + id)]) : n().spel === 2 ? [[H.orch, pijl('mina')]] : [];
  const R = { is: z => RIJ.has(z), klaar: () => vrij() && klaar(), bank: () => H.bank, ochtend: () => [[H.ochtend, null]],
    alleen: () => vrij() && !n().zag.ingrot && (!!n().spoor || n().spel === 1 || n().spel === 2), /* midden in het spel of op het spoor: geen klusjes ertussen */
    dag() { const q = n(), l = [], vs = D.verstop.staat(); if (vs) return S.oord !== 'akkers' ? [[H.orch, pijl('mina')]] : vs.fase === 'hek' ? [[H.hek, D.verstop.doelplek()?.slice(0, 2)]] : vs.plek ? [[H.stilzit, null]] : [[H.appel, [PL.APPEL.x, PL.APPEL.y - 34]]]; if (q.zag.ingrot) { if (!zoek()) l.push([H.grot, pijl('grot')]); else if (!V7.uitgelegd()) l.push([H.kaarsen, pijl('grot')]); if (!V7.salkaars()) l.push([H.sal, pijl('sjaan')]); if (V7.heeft() && V7.uitgelegd()) { if (!q.zag.vetkaat) l.push([H.kaat, pijl('kaat')]); else if (!q.zag.vetvera) l.push([H.vera, pijl('vera')]); } } else if (q.spoor) l.push([H.spoor, pijl('spoor')]); else l.push(...spel()); if (q.zag.ingrot && !q.zag.ivodakklaar) l.push([H.ivo, pijl('ivo')]); return l; },
    binnen: () => S.kamer === 'grot' && n().metmina && !n().zag.grot ? [[H.minagrot, [wie.mina.x, wie.mina.y - 50]]] : S.kamer === 'grot' && !(zoek() && V7.uitgelegd()) ? [[H.grot, [PL.KOM.x, PL.KOM.y - 24]]] : [[H.eruit, deur()]],
    avond: () => { const Y = D.DAG23_EN.hint, bed = S.kamer === 'hol' ? [Y.bedhier, null] : [Y.bed, pijl('hol')]; return !n().zag.kier && S.vrij.zes?.nacht && !S.kamer ? [[H.klop, [PL.SDEUR.x, PL.SDEUR.y - 46]], bed] : [bed]; } };
  V.avondteken7 = () => !dag7() || D.praatNu() || S.zwart || S.kamer || S.straks || n().zag.kier || !S.vrij.zes?.nacht ? [] : [{ m: PL.SDEUR, ver: 900 }];

  // ---- wie de grot nooit in ging mist het bewijs: dan mag hij terug naar de middag
  const naarmiddag = () => V.terug('v7vrij', () => { const q = n(); q.zag.nogl = q.zag.kier = q.soep = 0; if (!q.spoor) V7.spoor(); }, L.terug.dag);
  V.terugvraag7 = () => { const q = n(); if (!dag7() || gez('streep') || q.zag.nogl === 2) return false; let t = 0; S.ballon = []; M.praat([['gloop', L.terug.vraag, [[L.terug.knop, 1, null, () => { t = 1; }], [L.terug.slaap, 1, null]]]], () => { if (t) return naarmiddag(); q.zag.nogl = 2; D.hol.slaap(); }); return true; };
  V.meld(7, { naam: 'zeven', api: V7, stappen: ['v7ochtend', 'v7vrij', 'v7avond'], R, extra, gratis, wil: () => vrij() && V7.heeft() && V7.uitgelegd() && !n().zag.vetkaat ? ['kaat'] : [],
    stand: () => { const q = n(), tel = o => Object.keys(o || {}).length; return [tel(q.zag), q.spel, tel(q.vond), q.spoor, tel(q.grot.gezien), q.steen, S.keus?.tijd?.keus]; },
    praat: L.praat, voorbank: () => klaar() ? [] : [['gloop', L.open], ...(n().zag.ingrot ? [] : [['gloop', n().spoor ? L.spoor : L.spelen]])], antwoord: () => V7.uitgelegd() && L.antwoord[S.keus.tijd.keus] /* jouw eigen antwoord, goed of fout */ });

  // ---- wat Gloop zelf opschrijft, en na een antwoord dat Kate niet kan rijmen mag je meteen opnieuw kijken
  const schrijf = (vlag, zin, l) => { const q = n(); if (q.zag[vlag]) return; q.zag[vlag] = 1; let nieuw = 0; for (const [w, t, p] of l) if (p ? !E.ding(p) : !E.bladen().some(b => b.w === w && b.t.includes(t.slice(0, 18)))) { V.brief(7, w, t, p); nieuw = 1; } if (nieuw) { klank.schrijf?.(); M.meld(zin, 5); } };
  { const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.fase !== 'spel' || !dag7() || S.zwart || D.praatNu() || S.straks || V7.bezig) return uit; const q = n();
      if (S.stap === 'v7avond' && !S.kamer && S.vrij.zes?.nacht && !q.zag.avondzin && !q.zag.kier && S.sinds > 1) { q.zag.avondzin = 1; roep(ik, L.avond, 4); }
      if (gez('vet')) schrijf('b_vet', L.brief.grot, [['gloop', '', 'd7vet']]); if (gez('streep')) schrijf('b_streep', L.brief.grot, [['gloop', '', 'd7streep']]); if (q.zag.vetvera) schrijf('b_vera', L.brief.vera, [['vera', G.vetvera[0][1]]]); if (q.zag.sjaankaars) schrijf('b_sal', L.brief.sal, [['sjaan', 'One of mine? Are you sure?']]);
      if (vrij() && q.zag.vetkaat && q.kaatzag !== 'goed' && q.zag.kaatvroeg !== JSON.stringify(S.keus.tijd) && S.sinds > .3) { q.zag.kaatvroeg = JSON.stringify(S.keus.tijd); let ja = 0; M.praat([['gloop', L.nogeens.vraag, [[L.nogeens.ja, 1, null, () => { ja = 1; }], [L.nogeens.nee, 1, null]]]], () => { if (ja) M.straks(.2, () => V7.kaarsen()); }); } return uit; }; }
  // bij het verstoppen valt je oog op de appels, en onderweg langs het krijt is er af en toe iets te zien
  { const oud = D.stap; let was = '', al = 0; D.stap = dt => { const uit = oud(dt); if (S.fase !== 'spel' || !vrij() || D.praatNu() || S.zwart) return uit; const q = n(), vs = D.verstop.staat(), nu = vs ? vs.fase : ''; if (nu !== was) { if (nu === 'telt') M.straks(1.4, () => { if (D.verstop.staat()?.fase === 'telt' && !D.verstop.staat().plek) roep(ik, L.roze[Math.min(1, vs.verloren || 0)], 4); }); was = nu; }
      const k = q.sp[0] + q.sp[1]; if (q.spoor && !q.zag.ingrot && L.krijt[k] && !q.zag['k_' + k] && !S.ballon.length && k !== al) { al = k; q.zag['k_' + k] = 1; roep(ik, L.krijt[k], 3.4); } return uit; }; }
  { const T1 = T.v7avond, oud = T1.kansen; T1.kansen = k => oud((o, r, soort, ...a) => k(o, o === P.hol && soort === 'naar binnen' ? 64 : r, soort, ...a)); }

  // ---- losse zinnen op dag 7, en meteen op dag 7 beginnen
  { const oud = D.sprong.v7; D.sprong.v7 = () => { const vers = !S.vrij?.zes; oud(); if (S.w1b) S.w1b.pin = null; if (!S.vrij.v) return; v().stuurt = null; v().hulp = 0; v().sprak = Object.fromEntries(Object.entries(v().sprak || {}).filter(([k]) => k[0] !== '7')); if (vers) for (const p of ['d6kaars', 'd6bonen']) if (!E.ding(p)) V.brief(6, 'gloop', '', p); }; }
})();
