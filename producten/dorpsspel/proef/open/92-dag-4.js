// Versie D: dag 4 in dezelfde vorm als dag 2 en 3: een vraag per gesprek, briefjes, betrappen, hints als je erom vraagt, klussen in het dagboek. Zinnen: 39-zzzzzzzzzz-dag4-en.js
// De dag zelf (de ochtend, het deeg, de zakken, het luik) blijft in src/50-v4-dag.js. Test: test/dag4.js
(() => {
  const E = D.boekje, V = D.vraag23, V4 = D.vrij4, L = D.DAG4_EN; if (!E || !V || !V4 || !L) return;
  const M = D.motor, { S, ik, wie, P, klank, roep, praat, kijk, afst } = M, T = D.dagen, Y = D.DAG23_EN, G = D.GESPREK.vrij4, N = D.NAMEN_EN, PL = V4.plek, v = () => S.vrij.v, n = () => S.vrij?.vier || { weet: { bol: {}, plein: {} }, zag: {} } /* V4.nu() maakt dag 4 aan, en dan denkt het spel op dag 2 dat het al dag 4 is */, W = () => n().weet.bol, af4 = () => !!W().opgelost, dag4 = () => E.vrij() && /^v4/.test(S.stap) && !!S.vrij.vier, vrij = () => dag4() && S.stap === 'v4vrij';

  // ---- dingen om te bekijken en op te schrijven
  Object.assign(E.PIX, { wekker: ['..gg....gg..', '..ggg..ggg..', '....gggg....', '...gwwwwg...', '..gwwdwwwg..', '..gwwdddwg..', '..gwwwwwwg..', '...gwwwwg...', '....gggg....', '...g....g...'], luik: ['bbbbbbbbbb..', 'bhhhhhhhhb..', 'bhddddddhb..', 'bhddddddhb..', 'bhhhhhhhhb..', 'bbbbbbbbbb..', '......oooo..', '.....gggggg.'], prulkorst: ['............', '...hhhhh....', '..hoooooh...', '..hoooooh...', '.wwwwwwwwww.', '.wggwwggww..', '.wwwwwwwwww.'], kaatoven: ['.gggggggggg.', '.gddddddddg.', '.gd.rr...dg.', '.gdwww...dg.', '.godwwwwwdg.', '.gdwwwwwwdg.', '.gddddddddg.', '.gggggggggg.'], teunzak: ['..hhhhhh....', '..h.h.hh....', '..hhhhhh....', '..hhhhhh....', '..hhhhhh.b..', '..hhhhhh....', '........b.b.'], kalender: ['.rrrrrrrrrr.', '.wwwwwwwwww.', '.wgwgwgwgww.', '.wwwwrrrwww.', '.wgwgrgrgww.', '.wwwwrrrwww.', '.wgwgwgwgww.', '.wwwwwwwwww.'], hand: ['....o.o.....', '...oo.oo....', '...oo.ooo...', '.o.ooooooo..', '.ooooooooo..', '..oooooooo..', '...oooooo...', '...gggggg...'] });
  const KENM = { prulkorst: ['korst', 'papierzak'], kaatoven: ['oven', 'papierzak'], teunzak: ['zakteun', 'papierzak'], kalender: ['kalender'], wekker: ['wekker', 'vier'], luik: ['luik'], hand: ['hand'] }; for (const id in L.ding) E.DING.unshift([/^(?!)/, id, KENM[id], L.ding[id]]);
  const bij = { prul: [[/yesterday's bread/, 'prul.oud'], [/At four in the morning, we/, 'vier']], kaat: [[/We bake our own/, 'kaat.bakt']], teun: [[/never sleep on the job/, 'teun.wakker']], bol: [[/Everybody has a basket/, 'bol.mand']], hank: [[/ordered paper bags|one more than usual/, 'papierzak']], otis: [[/footsteps near the bakery/, 'vier']], truus: [[/Ordinary day/, 'truus.gewoon']] }; for (const id in bij) (E.KENMERK[id] ||= []).push(...bij[id]);
  // het kastje is bij Kate op twee plekken te zien: het raam met de oven, en de tafel met de zak. Een keer kijken is genoeg voor allebei
  const PLEK = { wekker: ['wekker', () => PL.RAAMB, 32], prul: ['prulkorst', () => PL.LES, 34], kaat: ['kaatoven', () => PL.KRAAM, 34], tafel: ['kaatoven', () => ({ ...PL.TAFEL, x: PL.TAFEL.x + 8 }), 34], teun: ['teunzak', () => wie.teun && { x: wie.teun.x + 18, y: wie.teun.y + 4, kamer: 'akkers', hoog: 26 }, 34], luik: ['luik', () => PL.LUIK, 36], kalender: ['kalender', () => PL.KAL, 30] }, VAN = { prul: 'prul', kaat: 'kaat', tafel: 'kaat', teun: 'teun', wekker: 'bol', kalender: 'truus' }, veld = () => S.oord === 'akkers' || S.kamer === 'akkers';
  const vondsten4 = k => { if (S.kamer && !veld()) return; for (const id in PLEK) { const [d, plek, r] = PLEK[id], o = plek(), w = id === 'tafel' ? 'kaat' : id, al = id === 'kalender' ? n().zag.kalender : W()[w]; if (!o || (id === 'teun') !== !!veld() || al && E.ding(d) || V4.klaar() && id !== 'kalender' /* dan is het raadsel rond */ || id === 'luik' && !V4.stil() || id === 'kalender' && !n().zag.truus) continue;
    const m = VAN[id] && wie[VAN[id]], dichter = m && !m.binnen && !m.kamer && afst(m, ik) < afst(o, ik); k(o, r, 'bekijken', () => V.bekijk(d, L.zie[w], () => { if (id === 'kalender') { n().zag.kalender = 1; return; } if (w === 'kaat') n().zag.oven = 1; V4.weet('bol', w); }), al ? -14 : dichter && !(id === 'teun' && (n().zag.vraagteun || n().zag.teunslaapt)) /* je sprak hem al: dan mag de zak voorgaan, anders vind je hem alleen vanaf een plek */ ? -20 : 45, L.kijk[id]); } };

  V.vondsten4 = vondsten4;

  // ---- de vragen. Wat je nodig hebt blijft staan, ook als je eerst iets anders vroeg
  Object.assign(V.ONDERWERP, { 4: { ...Object.fromEntries(['kaat', 'mina', 'prul', 'truus', 'sjaan', 'otis', 'hank', 'dot', 'ivo', 'nell', 'cora', 'lou', 'vera', 'teun', 'riek'].map(q => ['vraag' + q, 'moe'])), bol: 'moe', bolzak: 'moe', bolvroeg4: 'moe', otis: 'otis', otisfeest: '', hank: 'hank', prulontbijt: 'moe', kaatbol: 'moe', sjaanoven: 'moe', teunslaapt: 'moe', truus: '', mina4: '' } });
  Object.assign(V.BEKEND, { moe: af4, otis: () => af4() || !!W().otis, hank: () => af4() || !!W().hank });
  const zakgezien = () => ['hank', 'prul', 'kaat', 'teun'].some(q => W()[q]), lees = l => () => l, rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.RONDES[4] = id => { const q = V.vraag(4, id), K = L.knop, zeg = (k, naam, o) => q(naam, { t: K[naam], r: lees(L.zeg[k]), ...o }), was = q('vraag' + id, { altijd: 1, t: K.vraag4, r: lees(L.zeg['vraag' + id]), dan: id === 'prul' ? () => V4.weet('bol', 'prulvier') : null }), rij = { bol: [q('bol', { t: K.bol, r: lees(G.bol) }), q('bolzak', { t: K.bolzak, als: zakgezien, r: lees(D.RAAR.zakken.na.bol) }), zeg('bolvroeg', 'bolvroeg4', { dan: () => V4.weet('bol', 'bolvier') })],
      otis: [q('otis', { t: K.otis, blijft: 1 }), q('otisfeest', { t: K.otisfeest }), was], hank: [q('hank', { t: K.hank, blijft: 1 }), was], prul: [zeg('prulontbijt', 'prulontbijt'), was], kaat: [zeg('kaatbol', 'kaatbol'), was], sjaan: [zeg('sjaanoven', 'sjaanoven', { als: () => !n().zag.h_rook && !W().kaat }), was], teun: [zeg('teunslaapt', 'teunslaapt'), was], truus: [q('truus', { t: K.truus }), was], mina: [zeg('', 'mina4', { r: lees(G.mina) }), was] }[id]; return [rij || (L.zeg['vraag' + id] ? [was] : []), ...rest3(id)]; };
  V.H[4] = { prul: ['prulontbijt'], kaat: ['kaatbol'], teun: ['teunslaapt'] };
  // "Tell me that again" ook voor wat Bun 's ochtends zei en wat Tilda over vandaag zei
  { const oud = E.opnieuw; E.opnieuw = id => { const l = oud(id); if (!vrij()) return l; const bijl = id === 'bol' && !V4.klaar() && !v().betr?.bolmand ? [['bol', Y.opnieuw.bolmand]] : id === 'truus' && n().zag.truus && !v().betr?.truusdag ? [['truus', Y.opnieuw.truusdag]] : []; return bijl.length ? Object.assign([...(l || []), ...bijl], { knop: l?.knop || Y.knop.weer3 }) : l; }; }

  // ---- betrappen: iemand zegt iets, en jij zag iets anders
  { const oud = V.antwoord; V.antwoord = (z, b, tags, tussen, afbreken) => { if (vrij()) { const k = b.k || [], roept = D.VRIJ1_EN.gloop.roep, op = (t, met, naam, l, dan) => { if (!tags.includes(t) || !k.includes(met)) return false; klank.feit?.(); (v().betr ||= {})[naam] = 1; tussen([roept, ...l]); dan?.(); return true; };
      if (op('prul.oud', 'korst', 'prulontbijt', L.betrapt.prul) || op('kaat.bakt', 'oven', 'kaatbol', L.betrapt.kaat) || op('teun.wakker', 'zakteun', 'teunslaapt', L.betrapt.teun) || op('bol.mand', 'papierzak', 'bolmand', L.betrapt.bol) || op('truus.gewoon', 'kalender', 'truusdag', [...L.betrapt.truus, ...L.zeg.truuskalender])) return true; } return oud(z, b, tags, tussen, afbreken); }; }

  // ---- Bun vertellen wat je denkt. Staat bovenaan zodra je genoeg weet, en kost geen vraag
  // zat je ernaast, dan is Bun weer in slaap: eerst iets nieuws horen of zien, of even wachten. Anders is het raden
  let mist = 0; V.mis4 = () => { n().misop = E.ontwikkeling('bol'); mist = 0; }; const mag = () => V4.kan() && (!n().misop || n().misop !== E.ontwikkeling('bol') || mist > 75);
  V.extra4 = m => (vrij() && m.id === 'bol' && mag() ? ['denk', L.knop.denk, () => V4.leguit()] : null);

  // ---- de twee klussen
  const tel = id => M.tel(id), deegstap = () => { const q = n(); return !q.zag.bolwerk || q.zag.bolwerkklaar ? '' : q.meel === 1 ? 'meel' : q.trog === 1 && q.kneed < V4.KNEE ? 'trog' : ''; }, haven = () => S.oord === 'haven' || S.kamer === 'haven' || D.oord0 === 'haven';
  Object.assign(V.KLUS, {
    deeg: { wie: 'bol', dag: 4, zag: 'bolwerk', l: () => G.bolwerk, ja: () => { n().zag.bolwerk = 1; V4.klusstap('bolwerk'); }, loopt: () => !!deegstap(), af: () => !!n().zag.bolwerk && !deegstap(), bord: () => V4.klusbord(deegstap()) },
    papier: { wie: 'hank', dag: 4, zag: 'hankwerk', mag: haven, l: () => G.hankwerk, ja: () => { n().zag.hankwerk = 1; V4.klusstap('hankwerk'); }, loopt: () => !!n().zag.hankwerk && !n().papier, af: () => !!n().papier, bord: () => V4.klusbord(n().nat ? 'hank' : 'papier') } }); V.KLAAR.push('deeg', 'papier');

  // ---- hints
  const H = L.hint, boven = o => [o.x, o.y - (o.hoog || 40)], deur = () => { const r = M.kiesHier?.(); return r?.deur ? [r.deur.x, r.deur.y - 14] : null; }, bijbol = () => [wie.bol.x, wie.bol.y - 44], bijkaat = () => boven(PL.KRAAM);
  Object.assign(V.R4, {
    ochtend: () => { const t = tel('broodje'); if (S.kamer) return [[H.ruik, deur()]]; if (!n().zag.ochtend) return [[H.wek, bijbol()]]; if (t >= V4.ROL.length) return [[H.geef, bijbol()]]; const d = S.los.filter(q => q.id === 'broodje' && !q.kamer).sort((a, b) => afst(a, ik) - afst(b, ik))[0]; return [[H.rapen, d && [d.x, d.y - 14]]]; },
    dag: () => { const l = [], w = W(); if (V4.klaar()) return l; if (mag()) return [[H.zeg, bijbol()]]; const over = ['kaat', 'prul', 'teun'].filter(q => !w[q]), waar = { kaat: bijkaat, prul: () => boven(PL.LES), teun: () => V.bijwie('teun') };
      if (V4.kan()) return [[H.verder, over.length ? waar[over[0]]() : boven(PL.LUIK)]];
      if (!V4.vier()) { l.push([H.vier, boven(PL.RAAMB)]); if (V.wien('otis')) l.push([H.otis, V.bijwie('otis')]); } if (!V4.stil()) l.push(...over.map(q => [H.stil[q], waar[q]()]).sort((a, b) => Math.hypot(a[1][0] - ik.x, a[1][1] - ik.y) - Math.hypot(b[1][0] - ik.x, b[1][1] - ik.y))); return l; },
    binnen: () => [[H.binnenuit, deur()]],
    avond: () => { const q = n(), bed = S.kamer === 'hol' ? [Y.hint.bedhier, null] : [Y.hint.bed, [P.hol.x, P.hol.y - 34]]; if (S.kamer === 'bakkerij') return [q.nacht ? q.muts ? [H.hang, boven(PL.HAAK)] : q.klok ? [H.zet, boven(PL.KLOK)] : [H.eruit, deur()] : !q.klok ? [H.klok, boven(PL.KLOK)] : !q.muts ? [H.muts, boven(PL.HAAK)] : [H.gat, boven(PL.GAT)]]; return q.nacht || S.kamer ? [bed] : [q.zag.raam ? [H.deur, boven(PL.DEUR)] : [H.raam, boven(PL.RAAMB)], bed]; } });
  // 's avonds is er een uitroepteken bij wat er te doen valt: eerst het raam, dan de deur, en binnen de volgende stap
  V.avondteken4 = () => { if (!dag4() || D.praatNu() || S.zwart || D.luik?.aan) return []; const q = n(); if (S.kamer === 'bakkerij') return [{ m: q.nacht ? q.muts ? PL.HAAK : q.klok ? PL.KLOK : null : !q.klok ? PL.KLOK : !q.muts ? PL.HAAK : PL.GAT, ver: 400 }].filter(t => t.m); return S.kamer || q.nacht ? [] : [{ m: q.zag.raam ? PL.DEUR : PL.RAAMB, ver: 900 }]; };

  // ---- de avond: Gloop ziet het licht, legt een keer uit wat de muts doet, en schrijft zelf op wat de hand zei
  let was = '', muts = 0; { const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.fase !== 'spel' || !dag4()) { was = ''; return uit; } const q = n(); if (S.stap === 'v4avond' && !S.zwart && !S.kamer && !D.praatNu() && !q.zag.avondzin && S.sinds > 1) { q.zag.avondzin = 1; roep(ik, L.avond, 4); }
      if (q.muts && !muts && !q.zag.om && S.kamer === 'bakkerij') { q.zag.om = 1; M.meld(L.om, 8); } muts = q.muts; if (S.stap === 'v4vrij' && q.misop && !D.praatNu()) mist += dt; if (q.nacht && !q.zag.handbrief && !D.luik.aan) { q.zag.handbrief = 1; V4.weet('bol', 'opgelost'); /* je stond er zelf */ if (!E.ding('hand')) { E.noteer('hand'); M.meld(L.hand, 5); } } return uit; }; }
  { const T1 = T.v4avond, oud = T1.kansen; T1.kansen = k => oud((o, r, soort, ...a) => k(o, o === P.hol && soort === 'naar binnen' ? 64 : r, soort, ...a)); }
  { const ok = T.v4vrij.kansen; T.v4vrij.kansen = k => { ok(k); if (aan4()) V.vondsten(k); }; } function aan4() { return vrij() && !S.zwart && !V4.kneed && !V4.krijt; }

  // voor Bun zijn broodjes terug heeft, heeft niemand anders iets te zeggen. Gloop zegt dan zelf wat er eerst moet
  { const T1 = T.v4ochtend, zw = T1.zwijgt; T1.zwijgt = m => E.vrij() && m.id !== 'bol' && !n().zag.gegeven ? false : zw(m); const os = T1.spreek; T1.spreek = m => { if (!E.vrij() || m.id === 'bol') return os(m); if (!S.ballon.length) roep(ik, L.ochtend, 4); return true; }; }

  // ---- meteen op dag 4 beginnen, en de sprong van dag 3
  { const oud = D.sprong.v4; D.sprong.v4 = () => { const vers = !S.vrij?.drie; oud(); if (S.w1b) S.w1b.pin = null; if (!S.vrij.v) return; v().stuurt = null; v().hulp = 0; if (vers) { D.vrij2.weet('deken', 'opgelost'); D.vrij2.weet('plek', 'teun'); v().teun = 9; V.kent(['ivo', 'cora', 'nell']); if (!E.ding('schuur')) { V.brief(3, 'gloop', '', 'schuur'); } } }; }
})();
