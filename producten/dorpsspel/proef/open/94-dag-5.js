// Versie D: dag 5 in dezelfde vorm als dag 2 tot en met 4. Zinnen: 39-zzzzzzzzzzz-dag5-en.js
// De dag zelf (de pont, het tellen, de val, wachten en volgen) blijft in src/50-v5-dag.js en 50-v5-volg.js. Test: test/open5.js
(() => {
  const E = D.boekje, V = D.vraag23, V5 = D.vrij5, L = D.DAG5_EN; if (!E || !V || !V5 || !L) return;
  const M = D.motor, { S, ik, wie, P, klank, roep, afst } = M, T = D.dagen, Y = D.DAG23_EN, G = D.GESPREK.vrij5, w = D.wereld, PL = V5.plek, LES = { ...D.vrij4.plek.LES }, v = () => S.vrij.v, leeg = { zag: {}, weet: { pakhuis: {}, potten: {} }, val: {}, geteld: [] }, n = () => S.vrij?.vijf || leeg /* V5.nu() maakt dag 5 aan */, dag5 = () => E.vrij() && /^v5/.test(S.stap) && !!S.vrij.vijf, vrij = () => dag5() && S.stap === 'v5vrij';

  // ---- dingen om te bekijken en op te schrijven
  Object.assign(E.PIX, { lijst: ['..wwwwwwww..', '..wggggggw..', '..wwwwwwww..', '..wggggww...', '..wwwwwwww..', '..wbbwrrww..', '..wbbwrwww..', '..wwwwrrww..', '..wwwwwwww..'], twaalf: ['.hhhh.hhhh..', '.hbbh.hbbh..', '.hhhh.hhhh..', '............', '.hhhh.hhhh..', '.hbbh.hbbh..', '.hhhh.hhhh..', '............', '.w.w.w.w.w..'], verhuur: ['..wwwwwwww..', '..wrrrrrrw..', '..wwwwwwww..', '..wggggggw..', '..wwwwwwww..', '..wgggggww..', '..wwwwwrrw..', '..wwwwwrrw..'], potten: ['............', '..bbb..bbb..', '..gwg..gwg..', '.gwwwggwwwg.', '.gwwwggwwwg.', '.gwwwggwwwg.', '.gwwwggwwwg.', '..ggg..ggg..'], dotlijst: ['....ggg.....', '...g...g....', '..ggggggg...', '..gowwwog...', '..gowwwog...', '..gowwwog...', '..ggggggg...', '..wwwwwww...'] });
  const KENM = { lijst: ['lijst'], twaalf: ['twaalf'], verhuur: ['verhuur'], potten: ['potten'], dotlijst: ['dotlijst'] }; for (const id in L.ding) E.DING.unshift([/^(?!)/, id, KENM[id], L.ding[id]]);
  const bij = { prul: [[/There is no such plan/, 'prul.plan']], bol: [[/The cake\. And the rolls/, 'bol.taart']], hank: [[/list says twelve/, 'hank.elf'], [/any more crates/, 'hank.elf']] }; for (const id in bij) (E.KENMERK[id] ||= []).push(...bij[id]);
  V.bekijk5 = (id, l, dan) => V.bekijk(id, l, dan); V.boek5 = eerst => { if (eerst || !E.ding('potten')) M.straks(.1, () => V.bekijk('potten', L.zie.potten)); };

  // de lessenaar van Piffle staat er vandaag ook, met een ander papier erop
  { const c0 = D.v4beeld.lessenaar, c = D.mk(c0.width, c0.height), g = c.getContext('2d'); g.drawImage(c0, 0, 0); g.clearRect(18, 0, 22, 16); g.fillStyle = '#2a1420'; g.fillRect(19, 6, 14, 10); g.fillStyle = '#fffaf0'; g.fillRect(20, 7, 12, 8); g.fillStyle = '#b0483c'; g.fillRect(21, 8, 9, 1); g.fillStyle = '#8a7a92'; g.fillRect(21, 10, 10, 1); g.fillRect(21, 12, 6, 1);
    const d = { c, x: LES.x - 20, y: LES.y - 32, voet: LES.y, wieg: 0, huis: 1, naam: 'v5' }; Object.defineProperty(d, 'weg', { get: () => !vrij(), set: () => {}, enumerable: true, configurable: true }); w.dingen.push(d); w.dingen.sort((a, b) => a.voet - b.voet); }
  { const ok = T.v5vrij.kansen; T.v5vrij.kansen = k => { ok(k); if (!vrij() || S.zwart || V5.bezig || S.kamer || S.oord) return; const al = n().zag.bureau; if (al && E.ding('verhuur')) return; const m = wie.prul; k(LES, 34, 'bekijken', () => V.bekijk('verhuur', L.zie.verhuur, () => { n().zag.bureau = 1; }), al ? -14 : m && !m.binnen && afst(m, ik) < afst(LES, ik) ? -20 : 45, L.kijk.verhuur); }; }

  // ---- de vragen
  const IEDER = ['kaat', 'mina', 'prul', 'truus', 'sjaan', 'bol', 'otis', 'dot', 'ivo', 'nell', 'cora', 'lou', 'vera', 'teun', 'riek', 'fenna', 'joop'], lees = l => () => l, af = () => V5.klaar();
  V.ONDERWERP[5] = { ...Object.fromEntries(IEDER.map(q => ['vraag' + q, 'kisten'])), hankdief: 'kisten', hankkist: '', prulplan: 'plan', bolfeest5: 'taart', bolvraag: '', dotwinkel: '' };
  Object.assign(V.BEKEND, { kisten: af, plan: () => !!v().betr?.prulplan, taart: () => !!n().zag.bolvraag });
  const rest3 = id => D.vrij3.klaar() ? [] : V.RONDES[3](id).map(r => r.filter(q => !S.vrij.drie.zag[q.k] && !/last night/i.test(q.t)));
  V.RONDES[5] = id => { const q = V.vraag(5, id), K = L.knop, zeg = (k, o) => q(k, { t: K[k], r: lees(L.zeg[k]), ...o }), hank = () => !!n().zag.hank, was = q('vraag' + id, { altijd: 1, t: K.vraag5, als: hank, r: () => L.zeg['vraag' + id + (id === 'ivo' && D.vrij3.klaar() ? 'weet' : id === 'bol' ? S.vrij.vier?.nacht ? 'sliep' : D.vrij4.klaar() ? 'weet' : '' : '')] }), rij = { hank: [zeg('hankdief'), zeg('hankkist')], prul: [zeg('prulplan', { als: hank, blijft: 1 }), was], bol: [q('bolvraag', { t: K.bolvraag, als: () => !!n().weet.potten.boek, r: () => G.bolvraag, dan: () => { (v().betr ||= {}).bolpotten = 1; } }), zeg('bolfeest5', { blijft: 1 }), was], dot: [zeg('dotwinkel'), was] }[id]; return [rij || (L.zeg['vraag' + id] ? [was] : []), ...rest3(id)]; };
  V.H[5] = { prul: ['prulplan'], bol: ['bolfeest5'] };
  { const oud = E.opnieuw; E.opnieuw = id => { const l = oud(id); return vrij() && id === 'hank' && n().zag.hank && !n().zag.hankval ? Object.assign([...(l || []), ['hank', Y.opnieuw.hankelf]], { knop: l?.knop || Y.knop.weer3 }) : l; }; }

  // wat je zelf komt vertellen of vragen: staat bovenaan, en kost geen vraag
  const begin = () => (S.vrij.wijs = null, 1), val = () => V5.val(), zonder = (m, k) => () => { begin(); V5.zegen(m, V5.LIJST[m.id].find(q => q[0] === k)); };
  V.extra5 = m => { if (!vrij()) return []; const id = m.id, q = n(); return id === 'hank' && V5.geteld() && !val() ? [['vertel', L.knop.vertel, () => { begin(); V5.hankvertel(); }]] : id === 'bol' && val() && !q.hadmeel && !M.tel('meelbak') && !q.val.meel ? [['meel', L.knop.meel, zonder(m, 'bol')]] : id === 'fenna' && val() && q.vang < 3 ? [['bel', L.knop.bel, zonder(m, 'fenna')]] : []; };
  V.wil5 = () => vrij() ? [...(V5.geteld() && !val() ? ['hank'] : []), ...(val() && n().vang < 3 && !n().zag.belgezien ? ['fenna'] : [])] : [];

  // ---- betrappen
  { const oud = V.antwoord; V.antwoord = (z, b, tags, tussen, afbreken, ...rest) => { if (vrij()) { const k = b.k || [], roept = D.VRIJ1_EN.gloop.roep, op = (t, met, naam, l) => { if (!tags.includes(t) || !k.includes(met)) return false; klank.feit?.(); if (naam) (v().betr ||= {})[naam] = 1; tussen([roept, ...l]); return true; };
      if (op('prul.plan', 'verhuur', 'prulplan', L.betrapt.prul) || op('bol.taart', 'potten', 'bolpotten', L.betrapt.bol)) { if (z.w === 'bol') n().zag.bolvraag = 1; return true; }
      if (tags.includes('hank.elf') && k.includes('twaalf') && !val()) { klank.feit?.(); afbreken([roept, ...L.betrapt.hank], () => V5.hankvertel(1)); return true; } if (op('hank.elf', 'lijst', '', L.betrapt.hanklijst)) return true; } return oud(z, b, tags, tussen, afbreken, ...rest); }; }

  // ---- wat je overdag hoorde, heb je 's avonds nodig. Aan Dot denk je als je haar iets naar links zag schuiven, of als je weet dat Kate het niet was
  const links = () => !!n().zag.vraagdot, kaatweg = () => !!n().zag.vraagmina, genoeg = () => links() || kaatweg();
  V.voorbank5 = () => !n().zag.hank ? [['gloop', L.nietgekeken]] : af() ? [] : [['gloop', L.open], ...(!val() ? [['gloop', L.zeghank]] : !genoeg() ? [['gloop', L.zegrond]] : [])];
  const terug5 = () => V.terug('v5vrij', () => { const q = n(); q.zag.nogl = q.zag.opgegeven = 0; q.hadmeel = q.val.meel ? 1 : 0; q.vang = q.val.bel ? 3 : 0; q.hadkrijt = q.val.krijt ? 1 : 0; if (q.val.kist) q.val.kist = 1; }, L.terug.dag), keusterug = vraag => { let t = 0; M.praat([['gloop', vraag, [[L.terug.knop, 1, null, () => { t = 1; }], [L.terug.slaap, 1, null, () => { S.vrij.wijs = 'hol'; }]]]], () => { if (t) terug5(); else if (S.kamer === 'hol') { n().zag.nogl = 2; D.hol.slaap(); } }); };
  V.wieisdat5 = () => { const W = D.WIEISDAT, K = L.wie, mis = [], vraag = eerst => { let id = ''; M.praat([...(eerst ? [['gloop', K.donker]] : []), ['gloop', K.vraag, ['dot', 'fenna', 'sjaan', 'kaat'].filter(q => !mis.includes(q)).map(q => [W.knop[q], 1, null, () => { id = q; }])]], () => {
      const zeg = (t, dan) => M.praat([['gloop', t]], dan); if (id === 'fenna' || id === 'sjaan') { mis.push(id); return zeg(W.zeg[id], () => vraag()); }
      if (!genoeg()) return zeg(K.gok[id] || K.gok.dot, () => { V5.stopvolg(); keusterug(K.kwijt); }); if (id === 'kaat') { mis.push(id); return zeg(kaatweg() ? K.kaatniet : K.kaatnee, () => vraag()); }
      n().wie = 'dot'; roep(ik, links() ? D.volg.staat?.dichtbij.pot || n().zag.vraagotis ? K.dotpot : K.dotlinks : K.dotover, 4.5); }); }; vraag(1); };
  // bij het bed: wie te weinig hoorde om er vanavond nog uit te komen, mag terug naar de middag
  V.terugvraag5 = () => { if (!dag5() || n().zag.nogl === 2 || val() && genoeg()) return false; S.ballon = []; keusterug(L.terug.vraag); return true; };

  // ---- hints
  const H = L.hint, boven = o => [o.x, o.y - (o.hoog || 40)], pijl = V5.pijl, RIJ = () => new Set(Object.values(H)), thuis = o => pijl('bank') && S.oord ? pijl('bank') : boven(o);
  Object.assign(V.R5, { is: z => RIJ().has(z), klaar: () => vrij() && n().zag.hank && val() && genoeg() && !['meelbak', 'bel', 'krijt'].some(M.tel), /* de val mag, maar hoeft niet */
    ochtend: () => { const bed = S.kamer && S.kamer !== 'haven'; return [[!S.oord ? H.bel : n().zag.pontpraat ? H.paal : H.pont, bed ? V5.deur() : S.oord ? n().zag.pontpraat ? [PL.PAAL[0], PL.PAAL[1] - 24] : [PL.HAVEN.fenna[0], PL.HAVEN.fenna[1] - 44] : [1490, 976]]]; },
    dag() { const q = n(), l = []; if (!q.zag.hank) return [[H.hank, pijl('hank')]]; if (!V5.geteld()) l.push([H.tel, pijl('tel')]); else if (!val()) l.push([H.vertel, pijl('hank')]); else { if (['meelbak', 'bel', 'krijt'].some(M.tel)) l.push([H.val, pijl('val')]); if (!genoeg()) { const m = id => { if (S.oord) return pijl('bank'); /* eerst terug naar het dorp */ const o = V.wien(id); return o && !o.binnen ? boven({ x: o.x, y: o.y, hoog: 44 }) : null; }; for (const id of ['otis', 'dot', 'mina']) if (!q.zag['vraag' + id] && m(id)) l.push([id === 'otis' ? H.otis : H['vraag' + id], m(id)]); } else if (this.klaar()) l.push([Y.hint.bank, S.oord ? pijl('bank') : [P.bank.x, P.bank.y - 26]]); if (!q.hadmeel) l.push([H.meel, pijl('bol')]); if (q.vang < 3) l.push([H.belletje, pijl('fenna')]); if (!q.val.kist && !l.some(r => r[0] === H.val)) l.push([H.val, pijl('val')]); }
      if (!val()) return l; /* eerst dit: al het andere leidt af */ if (!q.zag.prulplan) l.splice(1, 0, [H.prul, thuis({ x: wie.prul.x, y: wie.prul.y, hoog: 44 })]); else if (!q.zag.bureau) l.splice(1, 0, [H.bureau, thuis(LES)]); return l; },
    binnen: () => { const q = n(), uit = V5.deur(); if (S.kamer === 'bakkerij') return [...(!q.hadmeel && val() ? [[H.schep, boven(PL.VAT)]] : []), ...(!q.weet.potten.boek ? [[H.boek, boven(PL.SCHR)]] : []), [H.eruit, uit]];
      if (S.kamer !== 'loods') return [[H.eruit, uit]]; if (!q.zag.hank) return [[H.hank, null]]; if (!V5.geteld()) { const over = PL.KIST.map((o, i) => [o, i]).filter(([, i]) => !q.geteld[i]).sort((a, b) => Math.hypot(a[0].x - ik.x, a[0].y - ik.y) - Math.hypot(b[0].x - ik.x, b[0].y - ik.y)), los = over.find(([, i]) => i < 7 || i === 8); return [los ? [H.loop, boven({ ...los[0], hoog: 30 })] : !q.geteld[9] ? [H.zeil, boven(PL.ZEIL)] : [H.bovenop, boven({ ...PL.KIST[7], hoog: 50 })]]; }
      if (!val()) return [[H.vertel, uit]]; if (M.tel('meelbak') || M.tel('bel')) return [[H.plek, null]]; if (!q.val.kist) return [[H.kist, boven({ ...PL.KIST[2], hoog: 30 })], [H.eruit, uit]]; return [[H.eruit, uit]]; },
    avond: () => { if (D.volg.aan) return [[H.lamp, D.volg.waar()]]; const bed = S.kamer === 'hol' ? [Y.hint.bedhier, null] : [Y.hint.bed, S.oord ? pijl('bank') : [P.hol.x, P.hol.y - 34]]; if (S.kamer === 'loods') return [...(M.tel('meelbak') || M.tel('bel') ? [[H.plek, null]] : []), [H.kruip, boven(PL.LEEG)]]; return af() || !n().zag.hank || !val() ? [bed] : S.kamer === 'hol' ? [[H.wacht, V5.deur()], bed] : [[H.wacht, S.oord ? boven(PL.DEURL) : [1490, 976]], bed]; } });
  // 's avonds: een teken bij de deur van het pakhuis, en binnen bij de lege kist
  V.avondteken5 = () => { if (!dag5() || D.praatNu() || S.zwart || af() || !n().zag.hank || !val() || n().zag.gevolgd) return []; return S.kamer === 'loods' ? [{ m: PL.LEEG, ver: 400 }] : S.oord === 'haven' ? [{ m: PL.DEURL, ver: 900 }] : []; };

  // ---- de bel in de ochtend hoor je, en Gloop zegt waar hij vandaan komt. Na het raam schrijft hij zelf op wat hij zag
  let bel = 0; const luid = () => { try { klank.bel(); } catch (e) { /* dan stil */ } };
  { const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (S.fase !== 'spel' || !dag5()) { bel = 0; return uit; } const q = n(), stil = S.zwart || D.praatNu();
      if (S.stap === 'v5ochtend' && !stil && !q.zag.pontpraat && (bel -= dt) <= 0) { bel = 9; luid(); } if (S.stap === 'v5ochtend' && !stil && !S.kamer && !S.oord && !q.zag.beginzin && S.sinds > 1) { q.zag.beginzin = 1; roep(ik, L.begin, 5); }
      if (q.zag.raam && !q.zag.dotbrief && !stil) { q.zag.dotbrief = 1; if (!E.ding('dotlijst')) { E.noteer('dotlijst'); M.meld(L.brief, 5); } } return uit; }; }
  // onderweg naar de bel heeft niemand iets te zeggen, en Gloop heeft haast
  { const T1 = T.v5ochtend, os = T1.spreek; T1.spreek = m => { if (!E.vrij() || S.oord || S.kamer === 'haven') return os(m); if (!S.ballon.length) roep(ik, L.ochtend, 4); return true; }; }
  { const T1 = T.v5avond, oud = T1.kansen; T1.kansen = k => oud((o, r, soort, ...a) => k(o, o === P.hol && soort === 'naar binnen' ? 64 : r, soort, ...a)); }

  // ---- meteen op dag 5 beginnen, en de sprong van dag 4
  { const oud = D.sprong.v5; D.sprong.v5 = () => { const vers = !S.vrij?.vier; oud(); if (S.w1b) S.w1b.pin = null; if (!S.vrij.v) return; v().stuurt = null; v().hulp = 0; v().sprak = Object.fromEntries(Object.entries(v().sprak || {}).filter(([k]) => k[0] !== '5')); if (vers) V.brief(4, 'gloop', '', 'hand'); }; }
})();
