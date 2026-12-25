// Dag 4 in beeld: Bol en de koek, de goot van Truus, het gebogen ijzer, en 's avonds licht in de smidse. Zinnen: G.w4 in 39-werkdagen.js.
// Begin: D.sprong.w4() (vanaf elke toestand, ook na nacht 1). Eindigt met slapen, dan D.dagen.dag4(): de dag met de manden.
// Alles wat bezig is staat in S.w4 = { f: waar we zijn in deze stap, t: tellen, p: hoe ver (0 tot 1) }. Geen functies: laden halverwege loopt gewoon door.
D.sprong = D.sprong || {};
(() => {
  const M = D.motor, { S, ik, wie, w, P, naar, praat, eerst, roep, klank, afst, kijk, noteer, tel, erin, eruit, krijg, leg, zoekVrij, hartje, STAPPEN, UUR, DAGVAN, NASLAAP } = M, T = D.dagen, G = D.GESPREK, L = D.LOS, DD = D.DOEL.w4;
  const Q = () => S.w4 ||= { f: '', t: 0, p: 0 }, fase = (f, t = 0) => { S.w4 = { f, t, p: 0 }; S.sinds = 0; };
  [['w4bol', 540], ['w4koek', 620], ['w4goot', 800], ['w4ijzer', 940], ['w4rust', 1235], ['w4schaduw', 1270], ['w4avond', 1290], ['w4slaap', 1330]].forEach(([st, u]) => { if (!STAPPEN.includes(st)) STAPPEN.push(st); UUR[st] = u; DAGVAN[st] = 3; });
  M.THUIS.push('w4avond', 'w4slaap'); M.SLAAP.push('w4slaap');

  // ---- plekken
  const VOOR = zoekVrij(738, 364), NAAST = zoekVrij(752, 372), WERK = { x: 798, y: 352 }, OPZIJ = zoekVrij(858, 380), SMRAAM = { x: 710, y: 310 }, KIJK = (([x, y]) => ({ x, y, hoog: 40 }))(zoekVrij(712, 356)), DEUR = { x: 560, y: 664 };
  // ---- vasthouden: E of spatie ingedrukt. En opzij duwen
  const neer = {}; addEventListener('keydown', e => { neer[e.key.toLowerCase()] = 1; }, true); addEventListener('keyup', e => { delete neer[e.key.toLowerCase()]; }, true); addEventListener('blur', () => { for (const k in neer) delete neer[k]; });
  const houdt = () => !!(neer[' '] || neer.e), duw = () => (neer.d || neer.arrowright ? 1 : 0) - (neer.a || neer.arrowleft ? 1 : 0), bij = (o, r) => !S.kamer && afst(o, ik) < r;
  const stof = o => S.fx.push({ stof: 1, x: o.x, y: o.y, t: 0 }), plons = (x, y) => S.fx.push({ plons: 1, x, y, t: 0 }), timmer = () => [0, 170, 340].forEach(z => setTimeout(() => klank.klop(), z));
  const bord = (l, p, n) => [l[0], l[1], p, n, S.stap], hoofd = (m, h = 44) => [m.x, m.y - h], losplank = () => M.dichtst(S.los.filter(d => (d.id === 'plank' || d.id === 'plakplank') && !d.kamer && !d.vl)), hout = () => tel('plakplank') ? 'plakplank' : tel('plank') ? 'plank' : null;
  const zorgplank = () => { if (!hout() && !S.los.some(d => (d.id === 'plank' || d.id === 'plakplank') && !d.kamer)) leg('plank', ...zoekVrij(700, 400), { kamer: null }); };
  // de losse goot tikt. Je hoort hem al voor iemand er iets van zegt
  const tikt = dt => { if (w.goot.stand !== 'los' || S.kamer || (S.tikT = (S.tikT || 0) - dt) > 0) return; S.tikT = 1.7; if (afst(w.goot, ik) < 230) { klank.praat(); roep({ x: w.goot.x + 14, y: w.goot.y - 10 }, L.tik, .5); } };
  const recht = () => { w.goot.ding.x = 683; };

  // ---- Bol, met de koek
  T.w4bol = { doel: () => S.w4?.f === 'wacht' ? D.LEEG : bord(DD.bol, hoofd(wie.bol)),
    tik: dt => { const q = Q(); if (q.f === 'wacht') { if ((q.t -= dt) <= 0) ochtend(); return; } if (q.f === 'erna') return erna(); if (S.riep !== 'w4bol' && S.riep !== 'w4groet' && bij(wie.bol, 150)) { S.riep = 'w4bol'; klank.praat('bol'); roep(wie.bol, 'Gloop?', 3); kijk(wie.bol, ik.x - wie.bol.x, ik.y - wie.bol.y); } },
    voor: m => m.id === 'bol',
    spreek: m => m.id === 'bol' && (m.dg = S.dag, praat(S.riep === 'w4groet' ? [['gloop', 'Heb je geslapen, Bol?'], ...G.w4.bol.slice(1)] : G.w4.bol, () => { krijg('koek'); naar('w4koek'); fase('loop'); naarhuis(); }), true) };
  // ging nacht 1 mis, dan eerst wat ze daarvan vinden. De drie staan al bij elkaar
  const zeg = () => S.w4mis === 'laat' ? G.ochtendLaat : S.w4mis === 'mis' ? G.ochtendMis : G.ochtendZorg;
  const ochtend = () => praat([['gloop', M.groet() + '.'], ...zeg()], erna);
  const erna = () => { fase(''); S.w4mis = 0; S.riep = 'w4groet'; D.zet('bol', ...BOL); D.zet('truus', ...VOOR); D.zet('sjaan', null); S.mensen.forEach(m => { m.wacht = 1; }); };
  const BOL = zoekVrij(404, 360);
  // Sjaan loopt langs bij Truus, om haar iets te vragen over vier glazen melk
  const naarhuis = () => { if (S.zei.nacht === 'goed') D.zet('sjaan', ...zoekVrij(716, 378), 'rechts', false, 60); };

  // ---- Truus voor haar deur
  const geef = () => { if (tel('koek')) eruit('koek'); S.fx.push({ toon: 'koek', x: ik.x, y: ik.y, t: 0 }); if (S.zei.nacht === 'goed' && afst(wie.sjaan, wie.truus) > 90) { const [x, y] = zoekVrij(716, 378); Object.assign(wie.sjaan, { x, y, binnen: false, kamer: null, route: null }); D.zet('sjaan', x, y, 'rechts'); }
    praat(eerst(wie.truus, G.w4.koek).filter((r, i, l) => !(i === 0 && r[0] === 'gloop' && l[1]?.[1]?.startsWith('Goedemorgen.'))), () => { hartje(wie.truus); D.zet('sjaan', ...zoekVrij(588, 684), 'onder', false, 60); D.zet('truus', ...VOOR, 'rechts'); naar('w4goot'); fase('eet', 7); }); };
  T.w4koek = { doel: () => bord(DD.koek, hoofd(wie.truus)), voor: m => m.id === 'truus', tik: dt => { tikt(dt); if (S.w4?.f !== 'loop') naarhuis(), fase('loop'); }, spreek: m => m.id === 'truus' && (geef(), true) };

  // ---- de goot: ton weg, plank erheen, drie keer vasthouden, laten drogen
  const HOUD = { houd1: 6, houd2: 7, houd3: 8 }, STUK = { ton: 1, water: 1, plank: 2, zet: 2, houd1: 3, houd2: 3, houd3: 3 };
  const vast = dt => { // één keer vasthouden. Los laten mag: dan zakt hij, en je bent maar een klein stukje kwijt
    const q = Q(), hier = bij(WERK, 30), aan = hier && houdt(), scheef = q.f === 'houd3' && Math.abs(q.s || 0) > .62;
    if (aan) { Object.assign(ik, { x: WERK.x, y: WERK.y, r: 'boven', links: false, loopt: false }); if (w.goot.stand !== 'vast') { w.zetGoot('vast'); klank.klop(); } q.los = 0; }
    else { q.los = (q.los || 0) + dt; q.p = Math.max(0, q.p - dt * .06); if (q.los > .35 && w.goot.stand === 'vast') { w.zetGoot('los'); klank.gil(); stof(w.goot); } }
    if (q.f === 'houd2' && aan && (q.d = (q.d ?? .8) - dt) <= 0) { q.d = 1.15; ik.bol = 1; plons(ik.x, ik.y - 14); klank.praat(); roep({ x: ik.x + 16, y: ik.y - 26 }, L.tik, .5); }
    if (q.f === 'houd3' && aan) { q.v = (q.v || 0) + (Math.sin(S.t * 1.1) * .9 - duw() * -2.6) * dt; q.v *= 1 - dt * 1.6; q.s = Math.max(-1, Math.min(1, (q.s || 0) + q.v * dt)); if (scheef && (q.k = (q.k || 0) - dt) <= 0) { q.k = .7; klank.tok(); } }
    w.goot.ding.x = 683 + Math.round((q.s || 0) * 5); if (aan && !scheef) q.p = Math.min(1, q.p + dt / HOUD[q.f]);
    if (q.p < 1) return; recht(); klank.klop(); for (const k in neer) delete neer[k]; w.zetGoot('vast');
    if (q.f === 'houd1') { q.p = .999; return praat(G.w4.ernaast, () => fase('houd2')); }
    if (q.f === 'houd2') { q.p = .999; return praat(G.w4.snel, () => fase('houd3')); }
    timmer(); stof(w.goot); fase('droog', 8); D.zet('truus', ...NAAST, 'rechts'); };
  T.w4goot = { voor: m => m.id === 'truus' && S.w4?.f === 'vraag',
    doel: () => { const q = Q(), n = STUK[q.f] && `${STUK[q.f]} van 3`, tip = (k, i = 1) => [DD.goot[0], D.DOEL[k][i]]; if (q.f === 'vraag') return bord(D.DOEL.gootvraag, hoofd(wie.truus)); if (!n) return D.LEEG;
      if (q.f === 'ton' || q.f === 'water') return bord(tip('ton'), q.f === 'water' || bij(w.ton.plek, 28) ? null : [w.ton.plek.x, w.ton.plek.y - 26], n); if (q.f === 'plank') { const l = losplank(); return bord([DD.goot[0], 'Er ligt vast nog ergens een plank.'], l && [l.x, l.y - 18], n); }
      return bord(q.f === 'zet' ? DD.goot : q.f === 'houd3' ? [DD.goot[0], 'Schuift hij opzij? A of D duwt hem terug.'] : [DD.goot[0], 'Vasthouden tot het droog is.'], bij(WERK, 30) ? null : [w.goot.x, w.goot.y - 26], n); },
    tik: dt => { const q = Q(); tikt(dt);
      if (q.f === 'eet') { if ((q.t -= dt) <= 0) fase('vraag'); return; }
      if (q.f === 'vraag') { if (q.riep) return; q.riep = 1; kijk(wie.truus, 1, 0); klank.praat('truus'); roep(wie.truus, 'Gloop.', 3); return; }
      if (q.f === 'ton') { const aan = bij(w.ton.plek, 28) && houdt(); if (!aan) return; ik.loopt = false; ik.r = 'boven'; q.p += dt / 4; if ((q.d = (q.d || 0) - dt) <= 0) { q.d = .5; ik.bol = 1; klank.slok(); S.fx.push({ slok: 'slijm', x: w.ton.plek.x, y: w.ton.plek.y - 18, t: .1 }); }
        if (q.p < 1) return; klank.spuug(); w.zetTon(false); Object.assign(leg('ton', ...OPZIJ, { kamer: null }), { rol: 1, vanx: w.ton.plek.x, vany: w.ton.plek.y }); fase('water', 2.4); return; }
      // wat hij gedronken heeft, moet er ook weer uit. De ton is leeg, en rolt opzij
      if (q.f === 'water') { const o = S.los.find(d => d.id === 'ton' && d.rol); if (o) { const u = Math.min(1, (2.4 - q.t) / 1.5), z = u * u * (3 - 2 * u); o.x = o.vanx + (OPZIJ[0] - o.vanx) * z; o.y = o.vany + (OPZIJ[1] - o.vany) * Math.min(1, z * 2); o.hoog = Math.abs(Math.sin(u * 14)) * 4 * (1 - u) | 0; if (u >= 1) { delete o.rol; delete o.hoog; klank.klop(); stof(o); } } if (Math.floor(q.t / .5) !== Math.floor((q.t - dt) / .5)) { ik.bol = 1; klank.plons(); plons(ik.x + 16 + (q.t * 10 | 0) % 14, ik.y + 12); } if ((q.t -= dt) <= 0) { D.zet('truus', ...NAAST, 'rechts'); fase(hout() ? 'zet' : 'plank'); } return; }
      if (q.f === 'plank') { zorgplank(); if (hout()) fase('zet'); return; }
      if (q.f === 'zet') { if (!hout()) fase('plank'); return; }
      if (HOUD[q.f]) return vast(dt);
      if (q.f === 'droog') { recht(); if (w.goot.stand !== 'vast') w.zetGoot('vast'); if ((q.t -= dt) > 0) return; if (q.t < -20 || bij(wie.truus, 90)) return praat(G.w4.gootklaar, () => { klank.hersteld(); hartje(wie.truus); S.gootvraag = 1; wie.truus.hoed = wie.truus.eigen; naar('w4ijzer'); fase('even', 8); }); if (!q.riep) { q.riep = 1; roep(wie.truus, 'Gloop.', 3); } return; }
      fase(w.goot.stand === 'vast' ? 'droog' : w.ton.weg ? 'plank' : 'vraag'); }, // iets onbekends na het laden
    spreek: m => m.id === 'truus' && S.w4?.f === 'vraag' && (praat(G.w4.goot, () => { S.gootvraag = 1; D.zet('truus', ...NAAST, 'rechts'); fase(w.ton.weg ? hout() ? 'zet' : 'plank' : 'ton'); }), true),
    kansen: k => { const f = S.w4?.f; if (f === 'ton') k(w.ton.plek, 28, 'vasthouden', () => {}, 70, 'vasthouden: ton leegdrinken'); if (f === 'zet' && hout()) k(w.goot, 40, 'plakken', () => { eruit(hout()); Object.assign(ik, { x: WERK.x, y: WERK.y, r: 'boven' }); w.zetGoot('vast'); timmer(); stof(w.goot); fase('houd1'); }, 70, 'plank vastplakken'); if (HOUD[f]) k(WERK, 30, 'vasthouden', () => {}, 70, f === 'houd3' ? 'vasthouden, A of D: terugduwen' : 'vasthouden'); } };

  // ---- het ijzer dat achter de ton lag
  T.w4ijzer = { doel: () => S.w4?.f !== 'kijk' ? D.LEEG : bord(DD.ijzer, [w.hoepel.plek.x + 4, w.hoepel.plek.y - 24]),
    tik: dt => { const q = Q(); if (q.f === 'even') { if ((q.t -= dt) <= 0) fase('kijk'); return; } if (q.f === 'pak') { if ((q.t -= dt) <= 0) praat(G.w4.ijzer, () => { noteer('hoepel'); if (tel('hoepel')) eruit('hoepel'); S.hoepel = 'truus'; S.fx.push({ slok: 'hoepel', x: wie.truus.x, y: wie.truus.y - 16, t: 0 }); D.zet('truus', 742, 350, 'boven'); naar('w4rust'); fase('rust', 16); }); return; } if (q.f !== 'kijk') fase('kijk'); },
    kansen: k => { if (S.w4?.f === 'kijk') k(w.hoepel.plek, 34, 'oppakken', () => { w.hoepel.weg = true; w.zak.c = w.zak.half; klank.pak(); erin('hoepel'); S.fx.push({ toon: 'hoepel', x: ik.x, y: ik.y, t: 0 }); const [x, y] = zoekVrij(ik.x - 30, ik.y + 6); D.zet('truus', x, y, 'rechts', false, 70); kijk(ik, -1, 0); fase('pak', 1.1); }, 70, 'ijzer oppakken'); } };

  // ---- het wordt avond. Truus gaat naar binnen, en even later gaat daar het licht aan
  const inhuis = () => { delete S.staat?.truus; Object.assign(wie.truus, { binnen: true, route: null, loopt: false }); };
  T.w4rust = { doel: () => D.LEEG, tik: dt => { const q = Q(); if (q.f !== 'rust') return fase('rust', 6); q.t -= dt; if (wie.truus.staatniet || Math.hypot(wie.truus.x - 742, wie.truus.y - 350) < 6) { if (!wie.truus.binnen) { klank.klop(); inhuis(); } } if (S.tijd < 1200) S.tijd += dt * 20; if (q.t <= 0 && S.tijd > 1190) { inhuis(); D.zetLos(); naar('w4schaduw'); } } };
  T.w4schaduw = { doel: () => bord(DD.schaduw, [SMRAAM.x, SMRAAM.y - 16]), tik: dt => { if (!wie.truus.binnen) inhuis(); if ((S.tikT = (S.tikT || 0) - dt) <= 0) { S.tikT = 2.6; if (bij(KIJK, 170)) klank.klop(); } },
    kansen: k => k(KIJK, 34, 'kijken', () => D.raamsmid.open({ klaar: () => { S.schaduw = 1; naar('w4avond'); fase('stil', 5); } }), 60, 'door het raam kijken') };

  // ---- de deur van Sjaan, en slapen
  const open3 = () => { klank.klop(); S.klopdag = 3; for (const m of [wie.bol, wie.sjaan]) Object.assign(m, { binnen: true, route: null, loopt: false }); praat(G.dicht3, () => naar('w4slaap')); };
  T.w4avond = { doel: () => S.w4?.f === 'stil' ? D.LEEG : bord(D.DOEL.w2.sjaan, [DEUR.x, DEUR.y - 40]), tik: dt => { const q = Q(); if (q.f === 'stil' && (q.t -= dt) <= 0) fase(''); if (S.klopdag === 3) naar('w4slaap'); }, kansen: k => k(DEUR, 36, 'aankloppen', open3, 60) };
  // de manden. S.dag loopt hier niet door: hij is in het nieuwe begin al een dag verder dan het verhaal in de bestanden
  const manden = () => { const d = S.dag; S.hoepel ||= 'truus'; w.hoepelmuur.weg = S.hoepel !== 'truus'; if (tel('koek')) eruit('koek'); S.los = S.los.filter(q => q.id !== 'ton'); while (tel('ton')) eruit('ton'); if (w.ton.weg) w.zetTon(true); if (w.goot.stand !== 'vast') w.zetGoot('vast'); recht(); D.zetLos(); S.w4 = null; T.dag4(); S.dag = Math.min(d, 4); S.mensen.forEach(m => { m.dg = 0; }); };
  D.nadag4 = manden; NASLAAP.w4slaap = manden;
  const slaap = () => D.hol?.in ? D.hol.in(manden) : M.overgang(manden);
  T.w4slaap = { doel: () => bord(D.DOEL.w2.slaap, S.kamer === 'hol' && D.hol ? [D.hol.BED.x, D.hol.BED.y - 34] : [P.hol.x, P.hol.y - 34]), kansen: k => !S.kamer && k(P.hol, 36, 'slapen', slaap, 60) };

  // ---- beginnen
  const GEWOON = { smidse: 'wie', kraam: 'nooit', sjaan: 'wacht', bol: 'waarom', put: 'vraag', oven: 'om', prul: 'zoek', spijkers: 'gezegd', weg: 'nee' };
  // wat er na drie dagen en nacht 1 heel is. Doet niets als het al zo is
  const klaar = () => { w.kapot.slice(0, 3).forEach(k => { k.gemaakt = true; k.ding.weg = false; Object.assign(k.ding, { c: k.heel, x: k.hx, y: k.hy }); if (k.lamp) k.lamp.uit = false; }); D.voorbewaar.PLAS.forEach(p => { p.weg = true; });
    Object.assign(S, { nieuwbegin: 1, hoofd: 1, lamp: 2, slijm: 5, schoon: true, dekenweg: 1, klopte: 1, klopdag: 0, zakt: 0, kraam: S.kraam.length ? S.kraam : ['plakplank', 'plakplank'], w4: null, w4mis: 0, tikT: 0, riep: '' }); ['weet', 'tien', 'avond', ...['rug', 'kaarsjes'].filter(k => D.BOEK[k])].forEach(k => { S.boek[k] ||= 1; });
    // wat nog rondslingert van het oude begin. De kippen van Kaat lopen in hun eigen ren op de akkers
    S.los = S.los.filter(d => d.id !== 'lantaarn' && !(d.id === 'kip' && !d.kamer)); for (const id of ['lantaarn', 'kip', 'koek', 'ei', 'beslag', 'mandje', 'hoepel', 'ton']) for (let n = tel(id); n > 0; n--) eruit(id);
    w.hoepel.weg = false; w.hoepelmuur.weg = true; w.zak.c = w.zak.half; S.hoepel = null; if (w.ton.weg) w.zetTon(true); w.zetGoot('los'); recht(); w.broodje.weg = true; };
  D.w4klaar = klaar;
  D.sprong.w4 = () => { const gespeeld = S.nieuwbegin && /^(n|w4)/.test(S.stap), al = /^w4/.test(S.stap) ? S.w4mis : 0; for (const n of M.SCHERMEN) if (D[n]?.aan) { D[n].dicht?.(); D[n].aan = false; }
    // hoe nacht 1 afliep. Zei iemand het al (S.zei.nacht), dan geldt dat
    const zei = S.zei ||= {}, mis = !gespeeld ? 0 : al || (S.laat ? 'laat' : S.mislukt ? 'mis' : S.oog ? 'zorg' : zei.nacht && zei.nacht !== 'goed' && S.stap[0] === 'n' ? 'zorg' : 0); if (!gespeeld) zei.nacht = 'goed'; else if (S.stap[0] === 'n') zei.nacht = mis ? 'mis' : 'goed'; if (!gespeeld) for (const k in GEWOON) zei[k] ||= GEWOON[k]; if (mis) { delete zei.spijkers; delete zei.weg; }
    Object.assign(S, { zwart: 0, zwartF: null, straks: null, wachtOp: null, vis: null, hand: null, zit: 0, nacht: 0, laat: 0, mislukt: 0, oog: 0, argwaan: 0, betrapt: Math.min(S.betrapt || 0, 2), fx: [], ballon: [], rustig: 0 }); S.fase = 'spel'; klaar(); D.zetLos();
    M.wakker(mis ? [['bol', 534, 716], ['truus', 560, 708], ['sjaan', 592, 716]] : [['bol', ...BOL], ['truus', ...VOOR]], P.hol.x, P.hol.y + 12); S.dag = 4; S.mensen.forEach(m => { m.dg = 0; if (!m.gebied) m.hoed = m.eigen; }); wie.truus.hoed = null; ik.r = 'boven'; ik.weg = false; S.w4mis = mis; naar('w4bol'); S.tijd = 480;
    if (mis) { for (const id of ['bol', 'truus', 'sjaan']) D.zet(id, wie[id].x, wie[id].y, 'onder'); fase('wacht', 1); } else { D.zet('bol', ...BOL); D.zet('truus', ...VOOR); fase(''); } };

  // ---- aan het spel: het ijzer en het vissen storen niet zolang er iets anders is, en je ziet hoe ver je bent
  const alt = T.altijd, { kansen, teken } = alt; alt.kansen = k => { if (!/^w\d/.test(S.stap)) return kansen(k); const h = w.hoepel.weg; w.hoepel.weg = true; try { kansen(k); } finally { w.hoepel.weg = h; } };
  const balk = (g, x, y, p) => { x |= 0; y |= 0; g.fillStyle = '#1c0d22'; g.fillRect(x - 19, y - 1, 38, 6); g.fillStyle = '#5a3a4a'; g.fillRect(x - 18, y, 36, 4); g.fillStyle = '#ffd860'; g.fillRect(x - 18, y, Math.round(36 * p), 4); g.fillStyle = '#fff4b0'; g.fillRect(x - 18, y, Math.round(36 * p), 1); };
  alt.teken = (g, cx, cy) => { teken(g, cx, cy); const q = S.w4; if (!q || S.kamer || S.fase !== 'spel' || D.praatNu()) return;
    // de doek van Truus hangt nog nat naast de deur
    if (wie.truus.hoed === null && /^w4(bol|koek|goot)/.test(S.stap)) { const x = 731 - cx, y = 318 - cy, z = Math.round(Math.sin(S.t * 1.3)); g.fillStyle = '#1c0d22'; g.fillRect(x - 1, y - 1, 10, 3); g.fillRect(x + z - 1, y + 2, 10, 10); g.fillStyle = '#b03a3a'; g.fillRect(x, y, 8, 2); g.fillRect(x + z, y + 2, 8, 8); g.fillStyle = '#d8605a'; g.fillRect(x, y, 3, 2); g.fillRect(x + z, y + 2, 3, 8); g.fillStyle = '#f4d8c0'; g.fillRect(x + z + 5, y + 4, 1, 1); g.fillRect(x + z + 2, y + 7, 1, 1); const d = (S.t * .7) % 1; g.fillStyle = '#9fe0f0'; g.fillRect(x + z + 4, y + 12 + d * d * 14 | 0, 1, 2); }
    if (S.stap === 'w4goot' && (q.f === 'ton' && q.p > 0 || HOUD[q.f] && bij(WERK, 60))) balk(g, ik.x - cx, ik.y - 44 - cy, HOUD[q.f] ? (+q.f[4] - 1 + q.p) / 3 : q.p);
    if (S.stap === 'w4goot' && HOUD[q.f] && q.f !== 'houd2') { const x = 796 + (q.s || 0) * 5 - cx, y = 318 - cy; g.fillStyle = '#e0509c'; for (let i = 0; i < 3; i++) g.fillRect(x - 6 + i * 6 | 0, y + 4, 2, 3 + Math.round((Math.sin(S.t * 2 + i) + 1) * 1.5)); }
    // iets rechts van de deur blinkt
    if (S.stap === 'w4ijzer' && q.f === 'kijk' && Math.sin(S.t * 3) > .2) { const x = w.hoepel.plek.x + 6 - cx | 0, y = w.hoepel.plek.y - 16 - cy | 0; g.fillStyle = '#fff8dc'; g.fillRect(x, y - 2, 1, 5); g.fillRect(x - 2, y, 5, 1); } };
})();

// Door het raam van de smidse, 's avonds. Alleen haar schaduw: ze hangt het ijzer op en kijkt er lang naar. Niemand zegt iets. De pop komt uit 55-schaduwen.js.
D.raamsmid = (() => {
  const M = D.motor, W = D.W, H = D.H, R = D.hash, B = 220, HH = 168, X0 = (W - B) >> 1, Y0 = 74; let t = 0, klaar = null, muur = null, kl = null, sein = 0; const uit = { aan: false };
  const verf = () => { const p = new D.Doek(W, H); // de gevel van dichtbij: grote stenen, en het kozijn
    const st = ['#23264a', '#2b2f56', '#333861', '#3b416c']; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const r = y / 34 | 0, xx = x + (r % 2 ? 31 : 0), k = xx / 62 | 0, u = xx % 62, v = y % 34, n = R(k, r, 5); p.set(x, y, u < 2 || v < 2 ? '#171a38' : u < 4 || v < 4 ? st[3] : v > 31 || u > 59 ? '#1e2144' : D.noise(x / 5, y / 4, 8) > .72 ? st[(n * 3 | 0) + 1] : st[n * 3 | 0]); }
    const x1 = X0 - 16, y1 = Y0 - 16, b = B + 32, h = HH + 32; for (let y = 0; y < h; y++) for (let x = 0; x < b; x++) { if (x > 15 && x < b - 16 && y > 15 && y < h - 16) continue; const rand = Math.min(x, y, b - 1 - x, h - 1 - y), n = D.noise((y < 16 || y > h - 17 ? x : y) / 22, (y < 16 || y > h - 17 ? y : x) / 2.4, 3); p.set(x1 + x, y1 + y, rand < 1 ? '#1c0d22' : rand < 3 ? '#7a5548' : rand > 13 ? '#2a1626' : n > .66 ? '#4c3038' : '#5a3a40'); }
    p.rect(x1 - 10, y1 + h, b + 20, 12, '#5a3a40').rect(x1 - 10, y1 + h, b + 20, 2, '#8a6354').rect(x1 - 10, y1 + h + 11, b + 20, 1, '#1c0d22'); muur = p.klaar();
    // de kleuren achter het glas: licht, rand, lijf, meubel, naad
    const rij = f => { const a = new Uint32Array(B * HH); for (let y = 0; y < HH; y++) for (let x = 0; x < B; x++) { const [r, g, b] = f(x, y); a[y * B + x] = 0xff000000 | (b << 16) | (g << 8) | r; } return a; }, gl = (x, y) => { const q = Math.max(0, 1 - Math.hypot((x - 34) / 210, (y - 130) / 170)), s = Math.floor((q + ((x + y) & 1) * .03) * 9) / 9; return D.mix([150, 74, 48], [255, 206, 118], s); };
    kl = [rij(gl), rij((x, y) => D.mix(gl(x, y), [70, 34, 48], .5)), rij((x, y) => D.mix([44, 22, 44], gl(x, y), .1)), rij((x, y) => D.mix([92, 48, 52], gl(x, y), .22)), rij((x, y) => D.mix([44, 22, 44], gl(x, y), .34))]; };
  const HAAK = [152, 56], ring = (x, y, plat = 1) => { const { staaf } = D.schaduw.los; for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283, b = (i + 1) / 14 * 6.283; staaf(x + Math.cos(a) * 15 * plat, y + Math.sin(a) * 17, 2.2, x + Math.cos(b) * 15 * plat, y + Math.sin(b) * 17, 2.2); } };
  const poppen = () => { const Z = D.schaduw, { tussen: u, lerp: l } = Z, { blok, staaf } = Z.los; Z.M.fill(0);
    // de werkplaats: een plank met tangen, en het aambeeld
    blok(8, 34, 74, 4); for (const [x, h] of [[18, 22], [34, 28], [50, 18], [66, 25]]) { staaf(x - 2, 38, 1.4, x + 1, 38 + h, 1.6, 3); staaf(x + 3, 38, 1.4, x, 38 + h, 1.6, 3); } blok(182, 128, 30, 9); blok(190, 137, 14, 40); blok(174, 128, 10, 5); staaf(HAAK[0], 30, 2, HAAK[0], 38, 1.8, 3); staaf(HAAK[0], 38, 1.8, HAAK[0] + 5, 41, 1.6, 3);
    const in1 = u(t, 1.4, 4.4), x = l(-46, 92, in1), loopt = in1 > 0 && in1 < 1, om = u(t, 5.2, 6.8), los = u(t, 7.3, 8.4), aai = u(t, 11.4, 12.4) - u(t, 14.6, 15.8), f = x / 9.5, hangt = t > 7.2, zw = hangt ? Math.sin((t - 7.2) * 3.4) * Math.exp(-(t - 7.2) * .28) * (t > 12.2 ? 0 : 1) * 7 : 0;
    if (hangt) ring(HAAK[0] + zw, HAAK[1] + 1); if (in1 <= 0) return;
    const rust = [16, -72], op = [(HAAK[0] - x) / .93 - 2, (HAAK[1] + 10 - 200) / .93], draag = [27, -96 + (loopt ? Math.sin(f * 2) * 2 : 0)], raak = [op[0] - 8, op[1] + 16];
    let h = [l(draag[0], op[0], om), l(draag[1], op[1], om)]; if (hangt) { h = [l(op[0], rust[0], los), l(op[1], rust[1], los)]; h = [l(h[0], raak[0], aai), l(h[1], raak[1], aai)]; }
    Z.pop('truus', { x, y: 200 + (loopt ? Math.abs(Math.sin(f)) * 2 : Math.sin(t * 1.4) * .6), s: .93, d: 1, hoed: 'doek', leun: loopt ? .05 : .02 + om * .06 * (1 - los), knik: hangt ? -.1 - .06 * u(t, 8.4, 10) : 0, loop: loopt ? f : null, wapper: Math.sin(t * 2) * .8, ha2: [-8, -72], ha: h, na: P => { if (!hangt) { const [a, b] = P.T(h[0] + 4, h[1] + 6); ring(a, b, .92); } } }); };
  const dicht = () => { uit.aan = false; const f = klaar; klaar = null; f?.(); };
  return Object.assign(uit, { open: (o = {}) => { klaar = o.klaar || null; t = 0; sein = 0; uit.aan = true; if (!muur) verf(); }, dicht: () => { uit.aan = false; klaar = null; }, staat: () => ({ t }), klaarNu: () => t > 5,
    stap: dt => { t += dt; for (const [n, wat] of [[7.2, 'pak'], [12.3, 'tok']]) if (t > n && sein < n) { sein = n; M.klank[wat]?.(); } if (t > 19.5) dicht(); },
    toets: k => { if (t > 5 && (k === 'e' || k === ' ' || k === 'enter' || k === 'escape')) dicht(); }, muis: (x, y, s) => { if (s === 'neer' && t > 5) dicht(); },
    teken: g => { g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.drawImage(muur, 0, 0); poppen(); g.drawImage(D.schaduw.naar(kl), X0, Y0);
      const vuur = .1 + .05 * Math.sin(t * 7) + .04 * Math.sin(t * 11.3 + 1); g.globalAlpha = vuur; g.fillStyle = '#ffcf70'; g.fillRect(X0, Y0, B, HH); const doof = Math.max(0, Math.min(1, (t - 17) / 1.6)); g.globalAlpha = doof * .85; g.fillStyle = '#1a1433'; g.fillRect(X0, Y0, B, HH); g.globalAlpha = 1;
      // de spijlen, en de gloed op het kozijn
      g.fillStyle = '#4a2c38'; g.fillRect(X0 + (B >> 1) - 3, Y0, 6, HH); g.fillRect(X0, Y0 + (HH >> 1) - 26, B, 5); g.fillStyle = '#c07a50'; g.globalAlpha = 1 - doof; g.fillRect(X0 + (B >> 1) - 3, Y0, 1, HH); g.fillRect(X0, Y0 + (HH >> 1) - 26, B, 1); g.fillRect(X0 - 2, Y0, 2, HH); g.fillRect(X0, Y0 + HH, B, 2); g.globalAlpha = 1;
      // Gloop staat eronder en kijkt mee: alleen zijn bol komt boven de vensterbank uit
      const cx = X0 + 62, by = Y0 + HH + 34, a = Math.sin(t * 1.6) * 1.2; for (let y = 0; y < 110; y++) { const b = Math.round(y < 46 ? Math.sqrt(Math.max(0, 1 - ((46 - y) / 47) ** 2)) * 46 : 46 + (y - 46) * .14), Y = Math.round(by - 24 + y - a); if (Y >= H) break; g.fillStyle = '#4a1030'; g.fillRect(cx - b - 2, Y, b * 2 + 4, 1); g.fillStyle = y < 5 ? '#ffb8a0' : y < 14 ? '#e0609c' : y < 60 ? '#c04a86' : '#a03878'; g.fillRect(cx - b, Y, b * 2, 1); if (y >= 14 && y < 60) { g.fillStyle = '#d4589a'; g.fillRect(cx - b, Y, 5, 1); g.fillStyle = '#a03878'; g.fillRect(cx + b - 9, Y, 9, 1); } } } });
})();
D.motor.SCHERMEN.includes('raamsmid') || D.motor.SCHERMEN.push('raamsmid');
