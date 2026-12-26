// Dag 5: het karrenpad. Bol, de stammen en de kar (44-duwen.js), Kaat op de akkers, vrije tijd, het briefje, de drempel van Sjaan.
// Begint uit rust12 (42-dagen.js) en gaat aan het eind naar D.sprong.n3. Rechtstreeks beginnen: D.sprong.d5().
D.sprong = D.sprong || {};
(() => {
  const M = D.motor, { S, ik, hond, wie, w, G, P, NODIG, naar, praat, eerst, denk, roep, noteer, afst, klank, boven, zoekVrij, tel } = M, N = G.n3, T = D.dagen, A = () => D.gebied.akkers;
  const DEUR = { x: 560, y: 664 }, KOM = [582, 684], KAR = [330, 418], MOLEN = [424, 424], RIEK = [446, 684], BORD = [1010, 338];
  // ---- teksten die nog niet in 39-nacht-03.js staan
  const Z = {
    meel: [['bol', 'Gloop, nog iets. Ik heb meel voor twee dagen.'], ['gloop', 'Brengt Teun dat niet?'], ['bol', 'Hij staat al boven aan het karrenpad. Ik durfde hem niet wakker te maken.']],
    wit: [['kaat', 'Je bent wit.'], ['gloop', 'Meel.'], ['kaat', 'Dat zie ik. Het staat je niet gek.']],
    kool42: [['kaat', 'Zes kolen minder. Ik heb ze nageteld.'], ['gloop', 'Sorry.'], ['kaat', 'Ze waren toch te klein. Twee ervan dan.']],
    kool48: [['kaat', 'Achtenveertig. Ik heb ze nageteld.'], ['gloop', 'Dacht je dat er een weg was?'], ['kaat', 'Ik tel altijd na.']],
    laat: [['kaat', 'De klok sloeg zes keer. Ga jij nog naar het dorp?'], ['gloop', 'Ja. Moet ik iets meenemen?'], ['kaat', 'Lees het prikbord maar. Prul heeft weer wat opgehangen.']],
    laatdorp: [['kaat', 'De klok sloeg zes keer. En jij bent al in het dorp, zie ik.'], ['gloop', 'Moet ik iets meenemen?'], ['kaat', 'Lees het prikbord maar. Prul heeft weer wat opgehangen.']],
    bord: [['gloop', 'Er is GEEN vergadering. Met een streep eronder.'], ['gloop', 'Maar om negen uur moet iedereen er zijn.']],
    riekna: ['Ik hoorde het hekje. Netjes dicht.', 'Kom maar zitten. Ik kijk toch niet.', 'Nu loopt hij de andere kant op scheef.'],
    teun: ['Zijn we er nog?', 'Ik rust uit van het uitrusten...'],
    kaat: ['Eenentwintig appels aan die ene boom.', 'De geit telt voor twee. Die eet ook voor twee.'],
    langs: { bol: 'O. Dag, Gloop. Ik ben hier niet.', truus: 'Avond.', prul: 'Wij komen hier toevallig langs. Om negen uur.', kaat: 'Eet door. Hij wordt koud.' },
    hap: ['Heet.', 'Prei. En iets lekkers.', 'Er zat een worteltje onderin.', 'Leeg.'],
  };
  // ---- stappen
  const E = { d5: [650, 640], d5pad: [720], d5hek: [840], d5vrij: [840], d5bord: [1190], d5drempel: [1240], d5soep: [1249] };
  for (const k in E) { M.STAPPEN.includes(k) || M.STAPPEN.push(k); M.UUR[k] = E[k][0]; M.DAGVAN[k] = 5; }
  M.RUST.rust12 = ['d5', 8]; M.THUIS.push('d5drempel'); NODIG.d5 = 'bol'; NODIG.d5pad = 'teun';
  Object.assign(D.DOEL, { d5: ['Praat met Bol', 'Er staan kringen op zijn plank, en hij kijkt bezorgd.'], d5pad: ['Ga naar het karrenpad', 'Voorbij het huis van Kaat, aan de westkant. Daar staat Teun met het meel.'], d5terug: D.DOEL.n3.stammen, d5kar: D.DOEL.n3.kar, d5hek: ['Wacht op Kaat', 'Ze komt naar je toe.'],
    d5riek: ['Zeg Riek gedag', 'Ze zit voor haar huis te naaien. Doe hier drie dingen, wat je maar wilt.'], d5appel: ['Schud een appelboom', 'Loop er hard tegenaan. Riek lust er vast een. Iets anders doen mag ook.'], d5raap: ['Raap een appel op voor Riek', 'Hij ligt in het gras. Iets anders doen mag ook.'], d5geef: ['Breng Riek een appel', 'Ze zit voor haar huis. De geit lust er ook wel een.'], d5bloem: ['Pluk een zonnebloem', 'In het bloemenveld bij de korven, bovenaan. De bijen zijn er dol op.'], d5bij: ['Breng de bijen naar hun korf', 'Ze zitten bij de boot vol bloemen. Haal ze op met de zonnebloem en loop dan rustig naar de korven.'], d5pop: ['Kleed de vogelverschrikker aan', 'Geef hem iets uit je buik.'], d5vrij: ['Kijk rond op de akkers', 'De bomen, de vogelverschrikker, de dieren. Klaar? Loop terug naar het dorp.'], d5laat: ['Praat met Kaat', 'Ze komt naar je toe. Het wordt laat.'], d5bord: ['Lees het prikbord', 'Het hangt naast het raadhuis, in het dorp.'], d5drempel: D.DOEL.n3.drempel, d5soep: ['Eet je soep op', 'Hij is heet. Hap voor hap, met E.'], d5op: ['Blijf nog even zitten', 'Er komen mensen langs.'] });
  Object.assign(D.BOEK, { kwart: D.BOEK.n3.kwart, kaars: D.BOEK.n3.kaars, weg: D.BOEK.n3.weg });
  const zinnen = (m, l) => { m.d5n = (m.d5n ?? -1) + 1; klank.praat(m.id); roep(m, l[m.d5n % l.length], 3.6); m.wacht = 4; return true; };

  // ---- ochtend: de kar is al weg, Teun ligt boven aan het pad
  const oud5 = T.dag5; T.dag5 = () => { oud5(); w.zetKar(false); if (wie.teun) wie.teun.binnen = true; Object.assign(S, { vrijT: 0, wit: 0, d5: {} }); };
  T.d5 = { doel: d => d('d5', boven(wie.bol, 44)), tik: () => { if (wie.bol.binnen) wie.bol.binnen = false; if (S.riep !== 'd5' && !S.zwart) { S.riep = 'd5'; klank.praat('bol'); roep(wie.bol, 'Gloop? Heb je even?', 4); wie.bol.wacht = 5; } },
    spreek: m => { if (m.id !== 'bol') return false; const l = S.kringen ? Z.meel : [...G.kringen, ...Z.meel]; S.kringen = 1; praat(eerst(m, l), () => naar('d5pad')); return true; } };
  // ---- naar het pad, en het scherm van 44-duwen.js
  const inwest = () => w.uitgang.akkers;
  T.d5pad = { doel: d => d(S.duwen?.bezig ? 'd5terug' : 'd5pad', [inwest().x + 6, inwest().y - 24]),
    tik: () => { if (wie.teun) wie.teun.binnen = true; if ((S.d5.vt = (S.d5.vt || 0) + 1) % 3 === 0) A().alvast(1); },
    kansen: k => { if (!S.kamer) k(inwest(), 54, 'het karrenpad op', () => { S.duwen = S.duwen || {}; klank.pak(); S.wachtOp = () => { D.duwen.klaarzetten?.(); return true; }; M.overgang(() => D.duwen.open({ onthoud: S.duwen, klaar: beneden })); }, 40); } };
  const beneden = u => { S.keus = S.keus || {}; S.keus.kolen = u.kolen; S.keus.meel = u.meel; S.keus.teunwakker = u.wakker; S.wit = u.meel ? 1 : 0; D.reis.open('akkers'); naar('d5hek'); S.d5 = { klaar: {} }; S.fx = [];
    S.wachtOp = () => A().alvast(14); M.overgang(() => aankomst()); };
  // wat er op de akkers bij komt: de kar van Teun en het bordje van Kaat. Eén keer.
  const plaatsdingen = () => { const g = A(), P5 = D.KARRENPAD, n = 3 - Math.min(3, S.keus?.meel || 0), oud = g.dingen.filter(d => d.naam === 'd5kar' || d.naam === 'd5bord'); oud.forEach(d => g.dingen.splice(g.dingen.indexOf(d), 1));
    const c = D.mk(82, 108), q = c.getContext('2d'); q.drawImage(P5.kar(true, 0, n), 0, 0); q.drawImage(P5.wiel(0), 10, 47); const b = D.duwbord(S.keus?.kolen || 48); let y1 = 0; { const px = q.getImageData(0, 0, 82, 108).data; for (let i = 3; i < px.length; i += 4) if (px[i]) y1 = (i >> 2) / 82 | 0; }
    for (const [naam, c1, x, y, h] of [['d5kar', c, KAR[0], KAR[1], y1], ['d5bord', b, BORD[0], BORD[1], b.height - 1]]) { const d = { c: c1, x: x - (naam === 'd5kar' ? 25 : c1.width >> 1), y: y - h, voet: y, wieg: 0, dobber: 0, naam }; let i = g.dingen.findIndex(o => o.voet > y); if (i < 0) i = g.dingen.length; g.dingen.splice(i, 0, d); }
    if (!g.d5bots) { g.d5bots = 1; g.bots.push([KAR[0] - 20, KAR[1] - 9, 56, 9], [BORD[0] - 3, BORD[1] - 4, 6, 4]); g.herken?.(); } };
  const KB = { id: 'kaat', naam: 'Boerin Kaat', x: 590, y: 392, plekken: [[590, 392]], nacht: true };
  const kaatlos = () => { const l = A().bewoners, i = l.indexOf(KB); if (i >= 0) l.splice(i, 1); };
  const aankomst = () => { kaatlos(); A().bewoners.push(KB); w.zetKar(false); D.reis.aan('akkers'); plaatsdingen(); const [x, y] = zoekVrij(...MOLEN); Object.assign(ik, { x, y, r: 'rechts', links: true }); Object.assign(hond, { x: x + 4, y: y + 22 });
    const t = wie.teun, [a, b] = zoekVrij(KAR[0] + 62, KAR[1] + 4); if (t) Object.assign(t, { binnen: false, x: a, y: b, r: 'rechts', links: false, wacht: 14, wakker: true, route: null }); const [e, f] = zoekVrij(KB.x, KB.y); Object.assign(wie.kaat, { x: e, y: f, wacht: 99, route: null });
    if (wie.riek) Object.assign(wie.riek, { x: RIEK[0], y: RIEK[1], route: null, wacht: 9 }); M.straks(.7, () => praat(N.karbeneden, () => { if (t) { t.wakker = false; t.wacht = 40; } })); };

  // ---- Kaat komt zelf. Ook als je intussen terug naar het dorp loopt
  let her = 0; const kaatkomt = (dt, l, erna) => { const k = wie.kaat; if (S.zwart || S.kamer !== S.oord && S.kamer) return; if (S.oord && k.gebied !== S.oord) { if (S.oord !== 'akkers') return; // na het laden van schijf kan ze nog in het dorp staan
      const [x, y] = zoekVrij(KB.x, KB.y); Object.assign(k, { geleend: k.geleend || [k.x, k.y], gebied: 'akkers', kamer: 'akkers', x, y, route: null }); } k.binnen = false; k.wacht = 3; S.sinds = 0; S.d5.zoek = (S.d5.zoek || 0) + dt;
    if ((her -= dt) <= 0) { her = .45; k.route = null; } if (afst(k, ik) > 30) { D.loop(k, ik.x + (k.x > ik.x ? 20 : -20), ik.y + 2, 88, dt); if (afst(k, ik) > 34 && S.d5.zoek < 25) return; }
    k.loopt = false; k.route = null; S.d5.zoek = 0; if (ik.weg) ik.weg = false; M.kijk(k, ik.x - k.x, ik.y - k.y); praat(l, erna); };
  const bijkaat = () => [wie.kaat.x, wie.kaat.y - 44, ...(wie.kaat.gebied ? [wie.kaat.gebied] : [])];
  const riekblijft = () => { const r = wie.riek; if (r?.gebied === 'akkers' && (!S.riekpraat || S.stap === 'd5vrij' && !S.d5?.gedaan?.geef)) r.wacht = 5; };
  const spreek = m => { if (m.id === 'riek') { if (S.riekpraat) return zinnen(m, Z.riekna); S.riekpraat = 1; praat(eerst(m, N.riek), () => { m.wacht = 9; }); return true; } if (m.id === 'teun') return zinnen(m, Z.teun); if (m.id === 'kaat' && m.gebied) return zinnen(m, Z.kaat); return false; };
  T.d5hek = { overal: true, spreek, doel: d => d('d5hek', bijkaat()), tik: dt => { riekblijft(); S.d5.wacht = (S.d5.wacht || 0) + dt; if (S.d5.wacht < 2.2) return; if (!S.d5.riep) { S.d5.riep = 1; klank.praat('kaat'); roep(wie.kaat, 'Gloop! Blijf eens staan.', 3); }
    kaatkomt(dt, eerst(wie.kaat, [...(S.keus?.meel ? Z.wit : []), ...(S.keus?.kolen === 42 ? Z.kool42 : Z.kool48), ...N.kaathek]), () => { noteer('kwart'); S.vrijT = 0; naar('d5vrij'); }); } };

  // ---- vrije tijd: drie dingen, wat je maar wilt. Het doel noemt er steeds een met een plek. Geen klok: na drie dingen komt Kaat, of zodra je zelf teruggaat naar het dorp
  const ST = () => S.gebied?.akkers || {}, dichtbij = l => l.reduce((a, b) => !a || Math.hypot(b[0] - ik.x, b[1] - ik.y) < Math.hypot(a[0] - ik.x, a[1] - ik.y) ? b : a, null);
  const DING = { riek: () => S.riekpraat, appel: a => (a.boom || []).some(n => n < 8), pop: a => a.pop, bloem: a => (a.geplukt || []).length, honing: a => a.honing, geef: a => a.deeg || a.taart, geit: a => a.mee, mol: a => (a.mol || []).length, schil: a => a.schil };
  const gedaan = () => { const a = ST(), q = S.d5.gedaan = S.d5.gedaan || {}; for (const k in DING) if (DING[k](a)) q[k] = 1; return Object.keys(q).length; };
  const BOMEN = Array.from({ length: 9 }, (q, n) => [96 + n % 3 * 72 - (n / 3 & 1) * 10, 520 + (n / 3 | 0) * 84]);
  const tip5 = () => { const q = S.d5.gedaan || {}, op = (x, y) => [x, y, 'akkers'], r = wie.riek, bijriek = r && op(r.gebied ? r.x : RIEK[0], (r.gebied ? r.y : RIEK[1]) - 44);
    if (r && !q.riek) return ['d5riek', bijriek]; if (r && !q.geef) { if (tel('appel')) return ['d5geef', bijriek]; const l = dichtbij(S.los.filter(o => o.id === 'appel' && o.kamer === 'akkers' && !o.vl).map(o => [o.x, o.y])); if (l) return ['d5raap', op(l[0], l[1] - 18)]; const b = dichtbij(BOMEN.filter((o, n) => ((ST().boom || [])[n] ?? 8) > 0)); if (b) return ['d5appel', op(b[0], b[1] - 40)]; }
    if (!q.honing) return tel('zonnebloem') ? ['d5bij', S.d5.bij ? op(996, 150) : op(470, 464)] : ['d5bloem', op(818, 164)]; if (!q.pop && S.buik.length) return ['d5pop', op(762, 540)]; return ['d5vrij', op(1120, 338)]; };
  const KLAAR3 = ['Dat was één ding. Nog twee.', 'Twee. Nog één.', 'Drie dingen gedaan. Daar komt Kaat.'];
  T.d5vrij = { overal: true, spreek, doel: d => { if (S.d5.laat) return d('d5laat', bijkaat()); const [k, p] = tip5(); return (S.d5.n || 0) >= 3 ? d('d5hek', null) : d(k, p, `${S.d5.n || 0}/3`); },
    tik: dt => { riekblijft(); if (!tel('zonnebloem') || S.d5.bij && Math.hypot(ik.x - 996, ik.y - 182) < 30) S.d5.bij = 0; else if (Math.hypot(ik.x - 470, ik.y - 498) < 44) S.d5.bij = 1; const n = gedaan(), was = S.d5.n || 0; S.vrijT += dt; if (n > was && !D.praatNu() && !S.zwart) { S.d5.n = n; S.d5.net = 3.2; if (n <= 3) { klank.feit(); M.meld(KLAAR3[n - 1], 3); S.fx.push({ hart: 1, x: ik.x, y: ik.y - 24, t: 0 }); } }
      const u = Math.min(3, S.d5.n || 0) / 3; M.UUR.d5vrij = Math.max(S.tijd, 860 + 300 * u); if (S.d5.net > 0) S.d5.net -= dt; if (S.oord) S.d5.was = 1;
      if (!S.d5.laat && !(S.d5.net > 0) && ((S.d5.n || 0) >= 3 || S.d5.was && !S.oord && !S.kamer && !S.zwart)) S.d5.laat = 1;
      if (S.d5.laat && !S.vis) kaatkomt(dt, S.oord ? Z.laat : Z.laatdorp, () => { S.tijd = Math.max(S.tijd, 1150); kaatlos(); naar('d5bord'); }); else if (!S.d5.laat && wie.kaat.gebied && S.vrijT < 1) wie.kaat.wacht = 1; } };

  // ---- avond: het briefje
  T.d5bord = { overal: true, spreek, doel: d => d('d5bord', [P.prikbord.x, P.prikbord.y - 34]), kansen: k => { if (!S.kamer) k(P.prikbord, 34, 'lezen', () => { klank.schrijf(); S.d5.papier = .001; praat(Z.bord, () => { S.d5.papier = 0; naar('d5drempel'); }); }, 60); } };
  // ---- de drempel. Sjaan staat in de deur
  const sjaandeur = () => Object.assign(wie.sjaan, { binnen: false, x: DEUR.x, y: DEUR.y + 4, r: 'onder', links: false, route: null, loopt: false, wacht: 99 });
  T.d5drempel = { overal: true, doel: d => d('d5drempel', [DEUR.x, DEUR.y - 40]), kansen: k => { if (!S.kamer) k(DEUR, 40, 'aankloppen', () => { klank.klop(); M.overgang(() => { S.tijd = Math.max(S.tijd, 1240); S.mensen.forEach(m => { if (!m.gebied) m.binnen = true; }); sjaandeur(); const [x, y] = zoekVrij(556, 692); Object.assign(ik, { x, y, r: 'boven', links: false }); Object.assign(hond, { x: x - 30, y: y + 4, route: null }); S.d5.kom = 5;
    praat([['gloop', M.groet() + '.'], ...N.drempel], () => { S.d5.kaars = 0; noteer('kaars'); noteer('weg', 1); Object.assign(S.d5, { hap: 0, soepT: 0, gast: 0 }); naar('d5soep'); }); }); }, 60); } };
  // ---- soep, en wie er intussen allemaal toevallig langskomt
  const GAST = [['bol', 470, 716, 1.2], ['truus', 650, 716, 9], ['kaat', 480, 708, 15], ['prul', 640, 704, 21]];
  const eten = () => { if (S.d5.slok > 0 || S.d5.kom <= 0) return; const n = S.d5.hap++; S.d5.slok = 1.1; S.d5.kom--; klank.slok(); ik.bol = 1; roep(ik, Z.hap[Math.min(n, 3)] === 'Leeg.' && S.d5.kom ? 'Nog een hap.' : Z.hap[Math.min(n, 3)], 1.6);
    if (S.d5.hap === 2) M.straks(1.4, () => praat(N.wegwezen, () => { S.d5.gezegd = 1; })); if (S.d5.kom <= 0) M.straks(1.8, naarnacht); };
  const naarnacht = () => { S.d5.op = 1; };
  const verder = () => { S.d5.weg = 1; M.overgang(() => { S.wit = 0; S.d5.kom = 0; S.mensen.forEach(m => { if (!m.gebied) m.binnen = true; m.d5loop = 0; }); if (D.sprong.n3) D.sprong.n3(); else M.einde(); }); };
  T.d5soep = { doel: d => S.d5.op ? d('d5op', null) : d('d5soep', [KOM[0], KOM[1] - 22], `${S.d5.hap}/5`), voor: () => false,
    kansen: k => { if (!S.kamer && !S.d5.op && !(S.d5.slok > 0)) k({ x: KOM[0], y: KOM[1] }, 60, 'eten', eten, 95); },
    tik: dt => { const q = S.d5; q.soepT += dt; q.slok = Math.max(0, (q.slok || 0) - dt); S.mensen.forEach(m => { if (m.gebied) return; m.wacht = 9; if (m.id === 'mina' || m.id === 'teun' || !q[m.id] && m.id !== 'sjaan') m.binnen = true; }); if (q.op && !wie.sjaan.binnen) wie.sjaan.binnen = true; else if (!q.op) sjaandeur();
      for (const [id, x, y, t] of GAST) { const m = wie[id]; if (q[id] === 2) { m.binnen = true; continue; } if (!q[id] && q.soepT > t) { q[id] = 1; const [a, b] = zoekVrij(x, y); Object.assign(m, { binnen: false, x: a, y: b, route: null }); q[id + 'T'] = 0; } if (q[id] !== 1) continue; m.binnen = false; m.wacht = 9; const v = q[id + 'T'] += dt; if (v > 1 && !q[id + 'z']) { q[id + 'z'] = 1; klank.praat(id); roep(m, id === 'kaat' && q.op ? 'Alles op? Goed zo.' : Z.langs[id], 3.4); } if (v > 2 && v < 3.6) { m.loopt = false; M.kijk(m, ik.x - m.x, ik.y - m.y); m.route = null; continue; } if (D.loop(m, DEUR.x, DEUR.y + 6, 48, dt) || v > 12) { q[id] = 2; m.binnen = true; klank.deurdoor?.(); } }
      // pas weg als de soep op is en iedereen binnen
      if (q.op && !q.weg && !S.zwart && (GAST.every(g => q[g[0]] === 2) || q.soepT > 45)) { if (!S.d5.gezegd) { S.d5.gezegd = 1; praat(N.wegwezen); return; } verder(); } } };

  // ---- wit van het meel, tot de dag om is
  { const nu = D.gloop.nu, wit = new WeakMap(); D.gloop.nu = (r, f) => { const c = nu(r, f); if (!S.wit || D.duwen.aan || S.fase === 'film') return c; let u = wit.get(c); if (!u) { u = D.mk(c.width, c.height); const g = u.getContext('2d', { willReadFrequently: true }); g.drawImage(c, 0, 0); const b = g.getImageData(0, 0, u.width, u.height), p = b.data; for (let y = 0; y < u.height; y++) for (let x = 0; x < u.width; x++) { const i = (y * u.width + x) * 4; if (p[i + 3] < 200) continue; const l = (p[i] + p[i + 1] + p[i + 2]) / 3, roze = p[i] > p[i + 1] + 40, v = D.hash(x >> 1, y >> 1, 4); if (!roze || l < 70) continue; const m = y < u.height * .5 ? .82 : v > .45 ? .74 : .34, k = l > 170 ? [255, 252, 244] : l > 120 ? [244, 232, 218] : [214, 192, 188]; for (let j = 0; j < 3; j++) p[i + j] += (k[j] - p[i + j]) * m; } g.putImageData(b, 0, 0); wit.set(c, u); } return u; }; }

  // ---- groot in beeld: het briefje, de kaars. En de kom op de drempel
  const R = (g, k, x, y, a, b) => { g.fillStyle = k; g.fillRect(x, y, a, b); };
  let papierc = null; const papier = () => { if (papierc) return papierc; const W1 = 336, H1 = 150, c = D.mk(W1, H1), g = c.getContext('2d'); for (let y = 0; y < H1; y++) for (let x = 0; x < W1; x += 2) { const v = D.hash(x >> 2, y >> 1, 8); R(g, v > .78 ? '#b9794a' : v < .2 ? '#94583a' : '#a86a44', x, y, 2, 1); } for (const [k, i] of [['#4a2c28', 0], ['#7d4c34', 1], ['#d99a5c', 4], ['#6b3d2c', 5]]) { g.strokeStyle = k; g.lineWidth = i === 1 ? 3 : 1; g.strokeRect(i + .5, i + .5, W1 - 1 - i * 2, H1 - 1 - i * 2); }
    R(g, 'rgba(40,16,24,.35)', 27, 23, 286, 112); R(g, '#f7ecd0', 24, 18, 286, 112); R(g, '#fffaf0', 24, 18, 286, 2); R(g, '#dcc59a', 24, 128, 286, 2); R(g, '#dcc59a', 308, 18, 2, 112); for (let i = 0; i < 10; i++) { R(g, '#e4d2aa', 300 + i, 130 - i, 10 - i, 1); R(g, '#a86a44', 310 - i, 129 - 9 + i, i, 1); }
    R(g, '#8e2440', 164, 12, 8, 8); R(g, '#e2553f', 165, 11, 6, 7); R(g, '#ff9a7c', 166, 12, 2, 2); const s = D.duwen.schrijf, b = D.duwen.breed, I = '#3c3060', t = D.LOS.n3.bord, NEE = t.includes('GEEN') ? 'GEEN' : 'NO', delen = t.split(NEE), W2 = b(delen[0] + ' ') + b(NEE) + b(delen[1]); let x = 24 + (286 - W2 >> 1); s(g, delen[0], x, 50, I); x += b(delen[0]); const gx = x; s(g, NEE, x, 50, '#a8303f'); s(g, NEE, x + 1, 50, '#a8303f'); x += b(NEE) + 1; s(g, delen[1], x, 50, I); R(g, '#a8303f', gx - 1, 65, b(NEE) + 3, 2); R(g, '#a8303f', gx + 2, 68, b(NEE) - 2, 1);
    const [a1, a2] = D.LOS.n3.bord2.split('. '); s(g, a1 + '.', 24 + (286 - b(a1 + '.') >> 1), 82, I); s(g, a2, 292 - b(a2), 106, '#7a5a86'); R(g, '#7a5a86', 292 - b(a2), 120, b(a2) - 4, 1); return papierc = c; };
  const vuur = (g, x, y, t) => { const s = Math.round(Math.sin(t * 7) * 1.2 + Math.sin(t * 17) * .7), h = 17 + Math.round(Math.sin(t * 11) * 1.6); for (let i = 0; i < h; i++) { const u = i / h, b = Math.round(Math.sin(Math.min(1, u * 1.35 + .16) * Math.PI) * 5 * (1 - u * .35)) + (u < .85 ? 1 : 0), dx = Math.round(s * u * u); R(g, '#f0883c', x - b + dx, y - i, b * 2, 1); if (b > 2 && u < .8) R(g, '#ffd24a', x - b + 2 + dx, y - i, b * 2 - 4, 1); if (b > 3 && u < .5) R(g, '#fffbe0', x - 1 + dx, y - i, 2, 1); } R(g, '#4c8fd0', x - 2, y, 4, 2); };
  let raamc = null; const RW = 232, RH = 172, raam = () => { if (raamc) return raamc; const c = D.mk(RW, RH), g = c.getContext('2d'); R(g, '#2a1622', 0, 0, RW, RH); R(g, '#a86a40', 1, 1, RW - 2, RH - 2); R(g, '#d99a5c', 1, 1, RW - 2, 1); R(g, '#6b3d2c', 4, 4, RW - 8, RH - 8); R(g, '#2a1622', 7, 7, RW - 14, RH - 14);
    // buiten is het nacht: vier ruiten, sterren, het dak van de bakker
    for (let y = 8; y < 126; y++) R(g, y < 40 ? '#1c2450' : y < 74 ? '#26305f' : y < 100 ? '#33396d' : '#463f74', 8, y, RW - 16, 1); for (let i = 0; i < 26; i++) R(g, i % 4 ? '#8f9ad0' : '#fff0cc', 14 + D.hash(i, 3, 1) * 204 | 0, 12 + D.hash(i, 4, 1) * 66 | 0, 1, 1); for (let i = 0; i < 60; i++) R(g, '#241f46', 150 + i, 92 - Math.min(i, 59 - i) * .7 | 0, 1, 60); R(g, '#ffd98a', 176, 106, 7, 8); R(g, '#241f46', 179, 106, 1, 8); for (let i = 0; i < 40; i++) R(g, '#2a2650', 14 + i, 108 - Math.round(Math.sin(i / 40 * Math.PI) * 14), 1, 40);
    R(g, '#6b3d2c', 112, 8, 9, 118); R(g, '#a86a40', 113, 8, 5, 118); R(g, '#d99a5c', 113, 8, 1, 118); R(g, '#6b3d2c', 8, 50, RW - 16, 8); R(g, '#a86a40', 8, 51, RW - 16, 4); R(g, '#d99a5c', 8, 51, RW - 16, 1);
    // gordijntjes en de vensterbank
    for (const z of [0, 1]) for (let i = 0; i < 30; i++) { const x = z ? RW - 9 - i : 8 + i, h = 112 - (i * i >> 4); R(g, i % 7 < 2 ? '#8e3450' : i % 7 < 5 ? '#b8485c' : '#d86a72', x, 8, 1, h); if (i % 2) R(g, '#f3dcc0', x, 8 + h - 3, 1, 3); } R(g, '#3f2230', 8, 126, RW - 16, 38); R(g, '#c98052', 8, 126, RW - 16, 24); R(g, '#f0b870', 8, 126, RW - 16, 2); for (let i = 0; i < 16; i++) R(g, '#a8643f', 12 + D.hash(i, 6) * 170 | 0, 131 + i % 5 * 4, 22 + D.hash(i, 7) * 22 | 0, 1); R(g, '#7d4630', 8, 150, RW - 16, 14); return raamc = c; };
  // t telt vanaf de eerste keer dat hij in beeld komt: eerst zie je de kaars, dan draait ze hem, en dan zit de streep vooraan
  const kaars = (g, t) => { const u = 1 - (1 - Math.min(1, t / .4)) ** 3, X = D.zicht.x + (D.zicht.w - RW) / 2 | 0, Y = Math.round(D.zicht.y + 12 - (1 - u) * 190), cx = X + 96, top = Y + 30, voet = Y + 134, dr = Math.max(0, Math.min(1, (t - 1) / 1.8)), hoek = dr * 5.2, wip = dr > 0 && dr < 1 ? Math.round(Math.sin(t * 16)) : 0; g.drawImage(raam(), X, Y); g.save(); g.beginPath(); g.rect(X + 8, Y + 8, RW - 16, RH - 16); g.clip();
    // warm licht in trapjes
    for (const [r, a] of [[86, .07], [62, .09], [40, .13], [22, .2]]) { g.globalAlpha = a * (1 + Math.sin(t * 9) * .1); g.fillStyle = '#ffc45a'; g.beginPath(); g.arc(cx, top - 14, r, 0, 7); g.fill(); } g.globalAlpha = 1;
    const x = cx - 9 + wip, h = voet - top; R(g, '#54304a', x - 1, top + 1, 20, h); for (let i = 0; i < 18; i++) R(g, ['#fff6dc', '#fffdf0', '#fff6dc', '#f7e4bc', '#e8c894', '#cf9f74'][Math.min(5, i / 3 | 0)], x + i, top + (i < 2 || i > 15 ? 2 : 0), 1, h);
    // het vet dat langs de kaars loopt, draait mee
    for (const [a, l] of [[.4, 26], [2.1, 15], [3.4, 34], [5, 20]]) { const q = a + hoek, z = Math.sin(q); if (Math.cos(q) < -.1) continue; const px = cx + wip + Math.round(z * 8); R(g, z > .4 ? '#dcb484' : '#fffaf0', px - 1, top, 3, l); R(g, '#c9986c', px - 1, top + l, 3, 1); }
    // de blauwe streep zit maar aan een kant, laag, waar de hand eerst voor zat
    for (let i = 0; i < 18; i++) { const q = Math.asin((i - 8.5) / 9) - hoek + 5.2; if (Math.cos((q % 6.283) / 2) < .1) continue; if (dr < .55 && i > (dr / .55) * 18) continue; R(g, i > 13 ? '#27508c' : i < 5 ? '#6fb0e8' : '#3f7fc8', x + i, voet - 23, 1, 8); R(g, i > 13 ? '#1f3f74' : '#2f66a8', x + i, voet - 16, 1, 1); }
    R(g, '#3a2030', cx - 1 + wip, top - 5, 2, 6); vuur(g, cx + wip, top - 5, t);
    // koperen kandelaar met een oor
    R(g, '#4a2a28', cx - 27, voet - 5, 54, 14); R(g, '#d9973c', cx - 26, voet - 4, 52, 10); R(g, '#ffe07a', cx - 24, voet - 4, 40, 2); R(g, '#a8643c', cx - 22, voet + 4, 46, 3); R(g, '#4a2a28', cx - 13, voet - 11, 26, 8); R(g, '#f0b23c', cx - 12, voet - 10, 24, 6); R(g, '#ffe9a0', cx - 10, voet - 10, 8, 2); for (const [a, b, c, d] of [[26, -6, 12, 3], [35, -6, 3, 12], [26, 4, 12, 3]]) { R(g, '#4a2a28', cx + a, voet + b - 1, c + 1, d + 2); R(g, '#d9973c', cx + a, voet + b, c, d); }
    // de hand van Sjaan: duim en vingers om de voet van de kaars
    const af = Math.max(0, (t - 3) * 60), hx = cx + 7 + wip + Math.round(Math.sin(hoek * 3) * 2) + Math.round(af), hy = voet - 30; if (af < 150) { const H1 = '#d99a74', H2 = '#f0bc94', H0 = '#6b3a3c', H3 = '#b8745a'; R(g, H0, hx + 21, hy - 3, 130, 27); R(g, '#96477a', hx + 42, hy - 5, 110, 31); R(g, '#b8629a', hx + 42, hy - 5, 110, 4); R(g, '#6e3060', hx + 42, hy + 21, 110, 5); R(g, '#f3e6d4', hx + 38, hy - 6, 6, 33); R(g, '#cdb79c', hx + 42, hy - 6, 2, 33); R(g, H1, hx + 16, hy - 2, 22, 25); R(g, H2, hx + 16, hy - 2, 22, 5); R(g, H3, hx + 16, hy + 19, 22, 4); for (let i = 0; i < 4; i++) { const a = [2, 0, 1, 4][i]; R(g, H0, hx - 15 + a, hy + i * 6 - 1, 34, 7); R(g, H1, hx - 14 + a, hy + i * 6, 33, 5); R(g, H2, hx - 13 + a, hy + i * 6, 30, 2); R(g, '#ffdcc0', hx - 13 + a, hy + i * 6 + 1, 4, 3); } }
    g.restore(); };
  // de kom: soep zakt per hap, damp zolang er iets in zit
  const kom = (g, cx, cy, X = KOM[0], Y = KOM[1], n = S.d5.kom) => { const x = X - cx | 0, y = Y - cy | 0, V = Math.round(n / 5 * 3); R(g, 'rgba(30,20,60,.35)', x - 9, y + 1, 20, 3); R(g, '#4a2a38', x - 9, y - 8, 18, 5); R(g, '#4a2a38', x - 8, y - 3, 16, 3); R(g, '#4a2a38', x - 5, y, 10, 2); R(g, '#e8dcc8', x - 8, y - 7, 16, 4); R(g, '#c98a74', x - 7, y - 4, 14, 3); R(g, '#a8604c', x + 2, y - 4, 5, 3); R(g, '#c98a74', x - 4, y - 1, 8, 2); R(g, '#7d4a40', x - 6, y - 7, 12, 3); if (V) { R(g, '#e8963c', x - 6, y - 4 - V, 12, V); R(g, '#ffd07a', x - 5, y - 4 - V, 5, 1); R(g, '#7dbb52', x + 2, y - 4 - V, 2, 1); } R(g, '#b0bcd0', x + 6, y - 12, 1, 6); R(g, '#e8f0ff', x + 6, y - 13, 2, 2);
    if (n) for (let i = 0; i < 5; i++) { const u = (S.t * .45 + i / 5) % 1; g.globalAlpha = .5 * (1 - u); R(g, '#fff6e8', x - 3 + Math.round(Math.sin(u * 7 + i * 2) * 3) + i % 3, y - 10 - Math.round(u * 22), 2, 2); } g.globalAlpha = 1; };
  const over = T.altijd.teken; let vorige = 0; T.altijd.teken = (g, cx, cy) => { over(g, cx, cy); if (S.fase !== 'spel' || !S.d5) return; const t = S.t, dt = Math.min(.05, Math.max(0, t - vorige)); vorige = t; const q = D.praatNu?.(); if (S.d5.kom >= 0 && ['d5drempel', 'd5soep'].includes(S.stap) && !S.kamer && !wie.sjaan.binnen) kom(g, cx, cy);
    if (S.stap === 'd5drempel' && q) { const i = q.regels.findIndex(r => r[1].startsWith('Drie glazen')); if (i >= 0 && q.i >= i) S.d5.kaars = (S.d5.kaars || 0) + dt; } if (S.d5.kaars && q && S.stap === 'd5drempel') kaars(g, S.d5.kaars);
    if (S.d5.papier) { if (!q) { S.d5.papier = 0; return; } S.d5.papier += dt; const u = 1 - (1 - Math.min(1, S.d5.papier / .35)) ** 3, c = papier(); g.drawImage(c, D.zicht.x + (D.zicht.w - c.width) / 2 | 0, Math.round(D.zicht.y + 14 - (1 - u) * 180)); } };

  D.d5 = { plaatsdingen, papier, kaars, kom, KAR, MOLEN, RIEK };
  // ---- meteen naar dag 5: alles zoals het is als je de eerste vier dagen gewoon gespeeld hebt
  D.sprong.d5 = () => { if (D.duwen.aan) D.duwen.dicht(); document.getElementById('begin').hidden = true; if (S.fase !== 'spel' || S.dag < 3) D.verder(); for (let n = 0; D.praatNu() && n < 200; n++) { D.praatNu().keus = null; D.praatNu().n = 999; D.praatNu().klaar = null; D.doeE(); }
    Object.assign(S, { dag: 5, vdag: 5, nacht: 0, betrapt: 0, argwaan: 0, zwart: 0, zwartF: null, wachtOp: null, straks: null, vis: null, buik: [], kringen: 0, duwen: null, riekpraat: 0, riep: '', keus: { ...(S.keus || {}) }, ballon: [], fx: [], gootvraag: 1, gootlos: 0, zakfout: S.zakfout || [], wit: 0 }); w.zetGoot('vast'); w.zetTon(false); S.gebied.akkers && (S.gebied.akkers.dag = -1);
    if (!wie.teun) { const t = wie.teun = M.mens('teun', 'Molenaar Teun', { ...D.TEUN }, [1085, 468], [[1082, 470]], 0); t.beeld.wie = t; S.mensen.push(t); } S.manden = Object.assign({ truus: 1, prul: 1, kaat: 1, sjaan: 1, mina: 1, teun: 1 }, S.manden); ['brief', 'weet', 'deken', 'spijkers', 'tien', 'avond', 'luik', 'gisteren', 'potten'].forEach(k => { if (D.BOEK[k]) S.boek[k] = 1; }); ['kwart', 'kaars', 'weg'].forEach(k => { delete S.boek[k]; }); ik.hoed = null; D.reis.open('akkers', false); T.dag5(); };
})();
