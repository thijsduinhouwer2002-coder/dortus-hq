// Dag 20: de klok, het propje, Ada die het leest, drie affiches en drie stroken, en nacht 10 (inhoud/bouwklaar/VRIJE-DAG-20.md). Zinnen: 39-werkdagen9t-en.js. Basis: 59-w14-0basis.js.
// De klok en het propje: 59-bel.js. De affiches en Ada's natte briefje: 58-dag-19.js. De hoed, de toren en de lichte plek: 58-nacht-10.js. Het dictee, de twee g's en het licht: 59-dictee.js.
// Stand in S.vrij.twintig: fase 'klok' > 'omloop' > 'lees' > 'strook' > 'vrij', plak (3 keer 0 of 1: hangt er een strook), bel (wat D.bel onthoudt), nacht.
// Jij beslist: is er een affiche vrij, dan gaat het dictee door. Alles dicht? Dan wacht de nacht tot je er een lostrekt, ook op latere dagen.
// Blijft: S.keus.klok_brand (0, 1, 2), n10_dag, n10_gewezen, n10_misschien, n10_ham, n10_lamp, n10_mis, n10_gezeten, n10_bord.
(() => {
  if (!D.vrij19 || !D.GESPREK.vrij20 || !D.d19?.affbeeld || !D.n10?.begin || !D.bel || !D.dictee) return;
  const M = D.motor, { S, ik, wie, w, afst, klank, roep, zoekVrij, tel } = M, R = D.reis, V = D.GESPREK.vrij20, BB = D.BOEK.vrij20, DO = D.DOEL.n10_EN, KN = D.KNOP20, L = D.LOS.n10_EN, HE = 'heuvel', AFF = [[606, 176], D.d19.AFF[1], [446, 742]] /* eigen plekken: de eerste stond achter een dak, de derde in de bomen */;
  if (D.TAAL !== 'nl') { Object.assign(D.DICTEE, D.DICTEE_EN); Object.assign(D.LOS.d19, D.BEL_EN); Object.assign(D.DOEL, { n10Hoed: DO.n10Hoed, n10Boven: DO.n10Hoed, n10Binnen: DO.n10Binnen, n10Verder: DO.n10Verder, n10Terug: DO.n10Terug, n10Plek: DO.n10Plek, n10Slaap: DO.n10Slaap }); }

  const PV = !!D.PROEFVERSIE /* versie D: vragen, hints en boekje staan in proef/open/99k-dag-20.js */, FASE = ['klok', 'omloop', 'lees', 'strook', 'vrij'], dag = () => S.stap === 'v20vrij', f = () => nu().fase, na = q => FASE.indexOf(f()) >= FASE.indexOf(q), fase = q => { nu().fase = q; S.vrij.wijs = null; S.sinds = 0; D.bewaar.vast?.(); };
  const TOREN = [850, 270], VOET = { x: 850, y: 300, kamer: HE }, KLAS = [376, 196], BIJBORD = [338, 172], open = () => nu().plak.some(q => !q), geschermd = () => D.bel.aan || D.dictee.aan || D.n10bord.aan, wt = (v, k) => PV ? void ((nu().weet[v] ||= {})[k] = 1) : h.weet(v, k);
  let papier = 0, veeg = 0, leest = 0, bij = null, kijkt = 0; // alleen beeld, gaat niet mee in de bewaring

  // ---- wie waar staat. Piffle en Bun staan bij een affiche die nog vrij is, en verhuizen pas als jij niet in de buurt bent
  const affbij = () => { const p = nu().plak, i = p[2] && open() ? p.indexOf(0) : 2; if (bij == null || Math.hypot(AFF[bij][0] - ik.x, AFF[bij][1] - ik.y) > 330 || S.oord) bij = i; return AFF[bij]; };
  const plek = (id, av) => { if (av) return undefined; if (id === 'ada') return veeg ? [...BIJBORD, 'boven', 0, 'klas'] : [...KLAS, 'onder', 0, 'klas']; if (id === 'joop') return [522, 392, 'onder', 0, 'haven']; if (id === 'fenna') return [666, 691, 'onder', 0, 'haven']; if (!na('strook')) return undefined; const [x, y] = affbij(); if (id === 'prul') return [x - 26, y + 8, 'rechts', 0, null]; if (id === 'bol') return [x + 28, y + 8, 'rechts', 1, null]; };

  const LIJST = { prul: [['ham', () => f() === 'vrij' && open(), () => V.ham], ['geenham', () => f() === 'vrij' && !open() && !nu().zag.ham, () => V.geenham]], kaat: [['brand', () => !!KE().klok_brand, () => [['kaat', KE().klok_brand > 1 ? L.brand2 : L.brand1]]]] };
  LIJST.bol = LIJST.prul;

  // ---- de klok. Terwijl je hangt is Ada er ook, anders staat er niemand onder de toren
  const metada = aan => { if (aan) wie.ada = h.buur('ada'); else delete wie.ada; };
  const luiden = () => { if (S.zwart || D.bel.aan) return; const k = D.kamers.toren; if (k.alvast && !k.alvast(14)) return; S.ballon = []; metada(1); D.bel.open({ begin: 'touw', onthoud: nu().bel, vooraf: V.klok.map(q => q[2] ? [q[0], q[1]] : q).flatMap((q, i) => i === 2 ? [q, ['gloop', 'No.'], ['ada', V.klok[2][2][0][2]]] : [q]), klaar: u => { metada(0); KE().klok_brand = u.brand; D.reis.kamer('toren'); Object.assign(ik, { x: 494, y: 290, r: 'boven', links: false, loopt: false }); S.cam = null; kijkt = 0; fase('omloop'); S.zwart = .49; S.zwartF = null; } }); };
  const spugen = () => { if (D.bel.aan) return; klank.spuug(); ik.bol = 1; D.bel.open({ begin: 'propje', klaar: () => { KE().briefje = 1; wt('hand', 'briefje'); if (!tel('propje')) { M.ruimte('propje'); M.erin('propje'); } fase('lees'); S.zwart = .49; S.zwartF = null; } }); };

  // ---- Ada leest het. Ze geeft het te snel terug, en veegt een bord schoon dat al schoon was
  const lezen = () => { if (leest || S.zwart) return; leest = 1; h.vast(1); const B = V.briefje; h.allen(B.slice(0, 3), () => { klank.spuug(); ik.bol = 1; papier = 1; h.vast(1); M.straks(1.8, () => { h.speel('blader', .6); h.allen(B.slice(3, 7), () => { papier = 0; veeg = 2.6; h.vast(1); h.speel('hark', .25, { toon: 1.5 }); M.straks(2.3, () => { veeg = 60; h.allen(B.slice(7), () => { veeg = leest = 0; h.vast(0); wt('hand', 'zeker'); h.speel('blader', .8); S.fx.push({ slok: 'strook', x: KLAS[0], y: KLAS[1], t: 0 }); klank.slok(); fase('strook'); }); }); }); }); }); };

  // ---- de affiches. De eerste keer gaat het eerst je buik in, daarna plakken en lostrekken zo vaak je wilt
  const over = () => 3 - nu().plak.filter(Boolean).length;
  const plak = i => { const p = nu().plak; p[i] = p[i] ? 0 : 1; if (p[i]) { klank.spuug(); h.speel('plak', .9); S.fx.push({ stof: 1, x: AFF[i][0], y: AFF[i][1] - 12, t: 0 }); } else { klank.slok(); S.fx.push({ slok: 'strook', x: AFF[i][0], y: AFF[i][1] - 16, t: 0 }); } ik.bol = 1; S.vrij.wijs = null; D.bewaar.vast?.(); };
  const oefen = () => h.allen([['gloop', `"${L.affiche1} ${L.affiche2} ${L.affiche3}"`], ...V.vast], () => { h.vast(1); S.wachtOp = () => { D.dictee.klaarzetten(); return true; }; M.overgang(() => { h.vast(0); S.ballon = []; D.dictee.open({ begin: 'strook', onthoud: {}, klaar: () => { wt('hand', 'dicht'); fase('vrij'); S.zwart = .49; S.zwartF = null; } }); S.zwart = 0; }); });
  const affkans = k => AFF.forEach(([x, y], i) => { if (S.kamer) return; const e = f() === 'strook'; if (!na('strook') || nu().nacht) { if (na('lees')) k({ x, y: y + 6 }, 30, 'lezen', () => roep(ik, `"${nu().plak[i] ? L.strook : L.affiche2}"`, 3), 8, KN.lees2); return; } k({ x, y: y + 6 }, e ? 44 : 34, nu().plak[i] ? 'strook eraf halen' : 'strook opplakken', e ? oefen : () => plak(i), e ? 70 : 34, nu().plak[i] ? KN.haal : KN.plak); });
  const dichtst = dicht => AFF.map((q, i) => [q, i]).filter(([, i]) => dicht == null || !!nu().plak[i] === dicht).map(([q]) => [q[0], q[1] - 44]).sort((a, b) => Math.hypot(a[0] - ik.x, a[1] - ik.y) - Math.hypot(b[0] - ik.x, b[1] - ik.y))[0] || null;

  const spreek = m => { if (!dag()) return false; if (m.id === 'ada' && f() === 'lees') { lezen(); return true; } return false; };
  const zin = q => q[0].replace(/[.]?$/, '. ') + q[1], regels = () => { const l = []; if (f() === 'omloop') l.push(['', zin(DO.propje)]); if (f() === 'lees') l.push(['ada', zin(DO.lezen)]); if (f() === 'strook') l.push(['aff20', zin(DO.strook)]); if (f() === 'vrij' && !nu().zag.ham) l.push(open() ? ['prul', zin(DO.avond)] : ['dicht20', zin(DO.dicht)]); return l; };

  const mod = D.dagbasis({
    dag: 20, naam: 'twintig', vorige: D.vrij19, V, BB, DO: { ...DO, bed: DO.n10Slaap }, vragen: ['hand'], wis: ['klok_brand', 'briefje', 'n10_dag'], LIJST, plek, spreek, regels, klaar: () => f() === 'vrij',
    leeg: () => ({ fase: 'klok', plak: [0, 0, 0], bel: {} }), eerst: () => V.eerst, uur: n => ({ klok: 20, omloop: 40, lees: 60, strook: 180, vrij: 300 })[n.fase] || 0, na: k => { if (k === 'ham') wt('hand', 'iedereen'); },
    stil: geschermd, binnenpraat: () => S.kamer === 'klas' /* Ada staat in het lokaal */, bezig: () => (dag() && f() === 'klok') || !!leest || geschermd(),
    waar: id => id === 'aff20' ? h.inn(null, dichtst()) : id === 'dicht20' ? h.inn(null, dichtst(true)) : id === 'toren20' ? h.inn(HE, [TOREN[0], TOREN[1] - 6]) : undefined, knop: id => dag() && id === 'ada' && f() === 'lees' ? KN.lees : '', nieuws: id => dag() && id === 'ada' && f() === 'lees',
    doel: () => { if (f() === 'omloop') return S.kamer === 'toren' && kijkt < 2.4 ? null : h.bord(DO.propje, null); if (f() === 'lees') return h.bord(DO.lezen, h.waar('ada')); if (f() === 'strook') return h.bord(DO.strook, h.waar('aff20')); if (f() === 'vrij') return open() ? h.bord(DO.avond, null, `${3 - over()}/3`) : h.bord(DO.dicht, h.waar('dicht20')); return null; },
    avregels: () => nu().nacht ? [] : [open() ? ['toren20', zin(DO.n10Hoed)] : ['dicht20', zin(DO.dicht)]], avdoel: () => nu().nacht ? h.bord(DO.n10Slaap, h.waar('hol')) : open() ? h.bord(DO.n10Hoed, S.oord !== HE && !h.binnen() ? [...TOREN, HE] /* zo zet 99z-avondloop.js je er vlakbij neer */ : h.waar('toren20')) : h.bord(DO.dicht, h.waar('dicht20')),
    slapen: () => nu().nacht ? null : V.slapenniet, slot: () => nu().nacht ? D.SLOT20 : D.SLOT20_NIET,
    vorig: () => { D.sprong.v19(); const q = D.vrij19.staat(), k = KE(); Object.assign(q, { vlieger: 1, sleutel: 'wim', gepraat: 1 }); Object.assign(q.zag, { wakker: 1, vel: 1, raam: 1, kaattouw: 1, riekklaar: 1, teunklaar: 1, fennaklaar: 1 }); Object.assign(k, { palen: 1, n8_af: 1 }); },
    begin: () => { papier = veeg = leest = kijkt = 0; bij = null; while (tel('propje')) M.eruit('propje'); S.los = S.los.filter(d => d.id !== 'propje'); R.open(HE); R.aan(HE, null); [ik.x, ik.y] = zoekVrij(846, 352); ik.r = 'boven'; ik.loopt = false; S.cam = null; },
    af: () => { if (papier || veeg) D.d19.zet(papier = 0, veeg = 0); leest = 0; if (S.gebied?.heuvel && S.gebied.heuvel.les20) { delete S.gebied.heuvel.les20; S.gebied.heuvel.pauze = 0; } }, voorav: () => { while (tel('propje')) M.eruit('propje'); },
    bouw: () => { const o = (S.gebied ||= {}).heuvel ||= {}, k = S.gebied.klas ||= {}; o.pauze = 0; o.stil = 0; o.vel = 0; o.kap = 'recht'; o.les20 = 1; k.stoelenbuiten = 0; k.rook = 0; S.deur ||= {}; R.deur('klas', dag()); R.deur('toren', true); R.deur('wacht', true); for (let i = S.mensen.length; i--;) if (S.mensen[i].gebied === HE && ['ada', 'wim'].includes(S.mensen[i].id)) S.mensen.splice(i, 1); dingen(); },
    kansen: k => { if (f() === 'omloop' && S.kamer === 'toren' && kijkt >= 2.4) return k({ get x() { return ik.x; }, get y() { return ik.y; }, kamer: 'toren' }, 9, 'uitspugen', spugen, 90, KN.spuug); affkans(k); },
    avkansen: k => { if (nu().nacht) return; if (S.kamer === HE && open()) k(VOET, 46, 'toren beklimmen', klim, 60, KN.toren); affkans(k); },
    tik: dt => { if (D.bel.aan) return; D.d19.zet(papier && D.praatNu()?.regels[D.praatNu().i]?.[1] === V.briefje[4][1] ? 2 : papier, veeg); if (veeg > 0) veeg = Math.max(0, veeg - dt); if (!dag()) return; if (leest && !S.straks && !D.praatNu() && !S.zwart) { if ((leest += dt) > 2) papier = veeg = leest = 0; } else if (leest) leest = 1;
      if (f() === 'klok' && !S.zwart && !D.praatNu() && !S.straks && S.sinds > .3) luiden(); if (f() === 'omloop') { if (S.kamer === "toren") kijkt += dt; }
      if (na('lees') && !tel('propje') && !S.los.some(d => d.id === 'propje')) { M.ruimte('propje'); M.erin('propje'); } }
  });
  const h = mod.h, { nu, KE } = h;

  // Q: het briefje laat je aan niemand zien, behalve aan Ada
  for (const st of ['v20vrij', 'v20avond']) D.dagen[st].spuug = (b, x) => { if (x !== 'propje') return null; const a = S.kamer === 'klas' && f() === 'lees' && afst(h.buur('ada'), ik) < 60; if (f() === 'omloop' && S.kamer === 'toren') return { id: x, t: null, f: spugen }; return { id: x, t: null, zwijg: 1, f: () => { if (a) return lezen(); const n = nu(), l = [...S.mensen, ...D.buren.nu()].some(m => !m.binnen && (m.kamer || null) === (S.kamer || null) && afst(m, ik) < 60); klank.fout?.(); roep(ik, (l ? n.tegen ? V.tegen.nog : V.tegen.een : V.houvast.ja)[0][1], 2.8); if (l) n.tegen = 1; } }; };

  // ---- nacht 10
  const klim = () => { if (S.zwart) return; klank.pak(); S.ballon = []; h.vast(1); const k = D.kamers.toren; S.wachtOp = () => !k.alvast || k.alvast(14); M.overgang(() => { h.vast(0); if (S.vdag !== 20) S.vrij.inhaal ||= S.vdag; D.n10.begin(); D.bewaar.vast?.(); }); };
  D.NACHTLIJST.push({ dag: 20, open: () => !!S.vrij.twintig && !S.vrij.twintig.nacht, tekst: () => 'To the dictation. The posters all say tonight, nine o\'clock.', ga: () => { S.vrij.twintig.plak = [0, 0, 0]; M.naar('v20avond'); S.tijd = 1262; } });
  Object.assign(mod, { gedaan: () => { const n = nu(); n.nacht = 1; KE().n10_dag = S.vdag; if (!PV) h.weet('hand', 'niemand'); S.vrij.wijs = null; }, nachtregels: () => { const q = { n10Hoed: DO.n10Hoed, n10Binnen: D.S.n10?.deel ? DO.n10Verder : DO.n10Binnen, n10Terug: DO.n10Terug, n10Slaap: DO.n10Slaap }[S.stap]; return q ? [['', zin(q)]] : []; },
    klas: () => (papier || veeg) && mod.aan() && S.kamer === 'klas' ? h.buur('ada') : null, fasenu: f, open, luiden, spugen, lezen, oefen, plak, klim, dichtst, kijkt: () => kijkt, AFF, VOET, over });

  // ---- drie affiches in het dorp, van vandaag tot het dictee geweest is
  let gezet = 0; const dingen = () => { if (gezet) return; gezet = 1; const er = () => mod.aan(); AFF.forEach(([x, y], i) => D.dagbasis.erbij(w.dingen, 'v20aff' + i, x - 17, y - 42, y, () => D.d19.affbeeld()[nu().plak[i] ? 1 : 0], er)); };
})();
