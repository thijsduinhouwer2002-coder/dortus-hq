// Dag 3 tot en met nacht 2. Per stap wat er anders is: doel, spreek, kansen, spuug en tik. Het spel zelf (40-spel.js) roept dit aan.
(() => {
  const M = D.motor, { S, ik, hond, wie, w, G, P, RUST, naar, praat, eerst, denk, meld, roep, noteer, tel, erin, eruit, ruimte, krijg, leg, afst, klank, boven, dichtst } = M, L = D.LOS, B = D.kamers.bakkerij.nacht2;
  const ZES = ['truus', 'prul', 'kaat', 'sjaan', 'mina', 'teun'], bij = (m, r = 38) => !m.binnen && !S.kamer && afst(m, ik) < r, losse = id => S.los.filter(d => d.id === id && !d.kamer && !d.vl);
  // iets dat je nodig hebt, is er altijd: ligt het nergens meer, dan komt er een bij
  const zorg = (id, x, y, ook = []) => { if ([id, ...ook].some(q => tel(q) || S.los.some(d => d.id === q))) return; leg(id, ...M.zoekVrij(x, y)); };
  const stof = o => S.fx.push({ stof: 1, x: o.x, y: o.y, t: 0 }), timmer = () => [0, 160, 320].forEach(z => setTimeout(() => klank.klop(), z));
  Object.assign(M.NODIG, { bol3: 'bol', beslag: 'bol', goot: 'truus', bol4: 'bol' }); M.THUIS.push('avond3', 'avond4'); Object.assign(M.STA, { goot: M.zoekVrij(764, 374) });
  Object.assign(M.RECEPT, { 'ei+honing': 'beslag', 'ei+slijm': 'behang', 'bloem+ei': 'behang', 'brood+ei': 'behang', 'brood+honing': 'behang' });
  const EI = [w.hok[0] + w.hok[2] + 16, w.hok[1] + w.hok[3] + 14], HONING = [252, 440];

  const T = D.dagen = {};
  const rusttekst = () => S.tijd > 1080 && [...D.DOEL.rustlaat, null, undefined, 'rust'];
  T.rust9 = { doel: rusttekst }; T.rust11 = { doel: rusttekst }; T.avond4 = { doel: rusttekst };
  // wie 's avonds geen zin heeft om te wachten, kruipt vast in het hol
  T.laat = () => { if (S.stap === 'rust9' && S.tijd > 1080) return ['slapen', () => { naar('avond3'); M.slapen(); }]; if (S.stap === 'avond4' || S.stap === 'rust11' && S.tijd > 1080) return ['wachten', () => M.overgang(() => { naar('avond4'); S.mensen.forEach(m => { m.binnen = true; m.route = null; }); S.tijd = 1500; naar('n2In'); })]; };
  const roept = () => { if (S.riep !== S.stap && !wie.bol.binnen) { S.riep = S.stap; klank.praat('bol'); roep(wie.bol, 'Gloop?', 4); M.kijk(wie.bol, ik.x - wie.bol.x, ik.y - wie.bol.y); wie.bol.wacht = 5; } };
  const tikt = dt => { if (w.goot.stand !== 'los' || (S.tikT = (S.tikT || 0) - dt) > 0) return; S.tikT = 1.6; if (afst(w.goot, ik) < 260) { klank.praat(); roep({ x: w.goot.x + 14, y: w.goot.y - 10 }, L.tik, .5); } };
  // ---- dag 3
  T.bol3 = { tik: roept, doel: d => d('bol3', boven(wie.bol, 44)), spreek: m => m.id === 'bol' && (praat(eerst(m, G.bol3), () => naar('beslag')), true) };
  T.beslag = {
    doel: d => tel('beslag') ? d('beslag', boven(wie.bol, 44)) : !tel('ei') ? d('ei', boven(dichtst(losse('ei')), 18)) : !tel('honing') ? d('honing', boven(dichtst(losse('honing')), 18)) : d('beslagmeng', null),
    tik: () => { if (!tel('beslag') && !losse('beslag').length) { zorg('ei', ...EI); zorg('honing', ...HONING); } if (tel('ei') && !S.eigeteld) { S.eigeteld = 1; if (bij(wie.kaat, 110)) roep(wie.kaat, L.geteld, 4); } },
    spuug: b => b('beslag') && bij(wie.bol) && { id: 'beslag', t: 'geven', f: () => { eruit('beslag'); M.hartje(wie.bol); w.broodje.weg = false; praat(eerst(wie.bol, G.beslag), () => naar('rust8')); } } };
  // een keer aan de verkeerde kant is genoeg: daarna past de plank links niet meer
  const kant = () => !S.gootfout || ik.x >= w.goot.x - 20;
  T.goot = {
    doel: d => !S.gootvraag ? d('gootvraag', boven(wie.truus, 44)) : w.goot.stand === 'links' ? d('gootkrom', [w.goot.x - 30, w.goot.y - 26]) : !w.ton.weg ? d('ton', [w.ton.plek.x, w.ton.plek.y - 26]) : tel('plakplank') ? d('goot', [w.goot.x, w.goot.y - 26]) : tel('plank') ? d('gootplank', null) : d('gootplank', boven(dichtst([...losse('plank'), ...losse('plakplank')]), 18)),
    spreek: m => m.id === 'truus' && !S.gootvraag && (praat(eerst(m, G.goot), () => { S.gootvraag = 1; S.sinds = 0; }), true),
    tik: dt => { zorg('plank', 700, 400, ['plakplank']); tikt(dt);
      if (S.gootlos && (S.gootlos -= dt) <= 0) { S.gootlos = 0; w.zetGoot('los'); klank.gil(); stof(w.goot); leg('plank', ...M.zoekVrij(w.goot.x - 6, w.goot.y + 14)); roep(wie.truus, L.harder, 3); } },
    kansen: k => { const p = tel('plakplank') || tel('plank'); if (!w.ton.weg) { k(w.ton.plek, 26, 'opslokken', T.ton, 26); if (p) k(w.goot, 20, 'bekijken', () => denk(D.DENK.ton), 10); return; } if (w.goot.stand === 'links') return k({ x: w.goot.x - 30, y: w.goot.y }, 40, 'losmaken', () => { w.zetGoot('los'); klank.pak(); krijg('plakplank'); }, 26); if (p && !S.gootlos && kant()) k(w.goot, 44, 'herstellen', T.gootvast, 26); },
    spuug: b => w.ton.weg && w.goot.stand === 'los' && !S.gootlos && (b('plakplank') || b('plank')) && kant() && afst(w.goot, ik) < 44 && { id: 'plakplank', t: 'herstellen', f: T.gootvast } };
  T.rust8 = { tik: tikt };
  T.ton = () => { if (!ruimte('ton')) { klank.fout(); return meld(D.MELD.vol); } S.fx.push({ slok: 'ton', x: w.ton.plek.x, y: w.ton.plek.y - 10, t: 0 }); klank.slok(); erin('ton'); w.zetTon(false); };
  T.gootvast = () => { const id = tel('plakplank') ? 'plakplank' : 'plank'; eruit(id); timmer(); stof(w.goot); S.gootvraag = 1; if (id === 'plank') { w.zetGoot('vast'); S.gootlos = 5; return; } if (ik.x < w.goot.x - 20) { S.gootfout = 1; w.zetGoot('links'); return roep(ik, D.DENK.krom[0], 3); }
    w.zetGoot('vast'); klank.hersteld(); M.straks(.7, () => { M.hartje(wie.truus); praat(eerst(wie.truus, G.gootklaar), () => naar('rust9')); }); };
  // de hoepel achter de ton: niemand vraagt erom
  const hoepelpraat = m => { const kies = (wat, f) => () => { S.hoepel = wat; f(); }; noteer('hoepel'); praat(eerst(m, [...G.hoepel, ['truus', G.hoepelvraag, [[G.hoepelgeef, 1, G.hoepelja, kies('truus', () => { eruit('hoepel'); w.hoepelmuur.weg = false; })], [G.hoepelhou, 1, G.hoepelnee, kies('zelf', () => {})]]]])); };
  // ---- vissen, zo vaak je wilt
  const dobber = { x: w.vis.x + 30, y: w.vis.y + 16 };
  T.haal = () => { const v = S.vis; S.vis = null; if (!v.beet) { klank.fout(); S.vismis = (S.vismis || 0) + 1; return meld(D.MELD.gemist, 2); } klank.plons(); S.fx.push({ plons: 1, x: dobber.x, y: dobber.y, t: 0 }); S.vismis = 0; S.visn = (S.visn || 0) + 1; krijg('vis'); };
  const vissen = dt => { const v = S.vis; if (!v) return; if (ik.loopt || S.kamer) { S.vis = null; return; } v.t -= dt; if (v.beet) { if (v.t > 0) return; S.vis = null; S.vismis = (S.vismis || 0) + 1; klank.plons(); if (S.vismis >= 5) { S.vismis = 0; klank.woef(); Object.assign(hond, { wacht: 4 }); return meld(D.MELD.bobbel, 4); } if (S.vismis % 2) return krijg('laars'); return meld(D.MELD.gemist, 2); } if (v.t <= 0) { v.beet = 1; v.t = 1.1; klank.plons(); roep(ik, L.beet, 1); } };
  // ---- dag 4
  const leeg = () => { S.betrapt = Math.min(S.betrapt, 2); w.broodje.weg = true; wie.truus.hoed = wie.truus.eigen; };
  T.dag4 = () => { if (!wie.teun) { const t = wie.teun = M.mens('teun', 'Molenaar Teun', { ...D.TEUN }, [1085, 468], [[1082, 470]], 0); t.beeld.wie = t; S.mensen.push(t); } leeg(); w.zetKar(true); M.wakker([['bol', 404, 358]], 560, 776); wie.teun.wakker = false; naar('rust10'); };
  T.bol4 = { tik: roept, doel: d => d('bol4', boven(wie.bol, 44)), spreek: m => m.id === 'bol' && (praat(eerst(m, G.bol4), () => { S.manden = {}; S.mandn = 0; naar('manden'); }), true) };
  const geefmand = () => { while (tel('mand')) { eruit('mand'); S.mandn++; } klank.spuug(); S.sinds = 0; if (S.mandn < 6) return roep(wie.bol, `${S.mandn}.`, 2.5); M.hartje(wie.bol); praat(eerst(wie.bol, G.manden), () => { noteer('luik'); naar('rust11'); }); };
  T.manden = {
    voor: m => m.id === 'bol' ? tel('mand') > 0 : ZES.includes(m.id) && !S.manden[m.id],
    doel: d => { const n = `${S.mandn}/6`, op = `${Object.keys(S.manden).length}/6`, nog = ZES.filter(id => !S.manden[id]).map(id => wie[id]).filter(m => !m.binnen); if (tel('mand') && (!nog.length || !M.past('mand'))) return d('mandterug', boven(wie.bol, 44), n); const l = losse('mand'); if (!nog.length && l.length) return d('manden', boven(dichtst(l), 18), op); return d('manden', boven(dichtst(nog), 44), op); },
    spreek: m => { if (m.id === 'bol' && tel('mand')) { geefmand(); return true; } if (!ZES.includes(m.id) || S.manden[m.id]) return; m.wacht = 3;
      if (m.id === 'teun' && !m.wakker) { m.getikt = (m.getikt || 0) + 1; klank.klop(); if (m.getikt < 3) { roep(m, m.getikt < 2 ? L.snurk : L.teun, 2); return true; } m.wakker = true; }
      S.manden[m.id] = 1; S.hand = { id: m.id, t: 0 }; if (m.id === 'prul') noteer('gisteren', 1); praat(eerst(m, G.mand[m.id]), () => { if (m.id === 'prul' || m.id === 'kaat') M.hartje(m); S.hand = null; krijg('mand'); klank.pak(); S.sinds = 0; }); return true; },
    spuug: b => b('mand') && bij(wie.bol) && { id: 'mand', t: 'geven', f: geefmand } };
  // ---- nacht 2: de wekker, de muts, het luik
  const op = (x, y) => ({ x: B.x0 + x, y: B.y0 + y }), KLOK = op(142, 108), HAAK = op(287, 14), LUIK = op(256, 14), thuisdoel = (d, st, p) => S.kamer === 'bakkerij' ? d(st, p) : S.kamer ? null : d(st, [384, 322]);
  Object.assign(B.luik, { plek: LUIK }); B.muts.c = D.hoeden.bakker;
  const inkamer = f => k => { if (S.kamer !== 'bakkerij') return; f(k); if (S.stap !== 'n2Luik') k(LUIK, 24, 'lezen', () => denk(D.DENK.luik), -8); };
  // de wekker spuug je niet zomaar uit: dan wordt Bol wakker, en zonder wekker kan de nacht niet af
  const houvast = (b, x) => x === 'wekker' && { id: 'wekker', t: 'uitspugen', f: () => { klank.fout(); denk(D.DENK.wekker); } };
  T.n2In = { doel: d => d('n2In', [384, 322]), binnen: id => { if (id !== 'bakkerij') return; S.wek = 24; naar('n2Wekker'); } };
  T.n2Wekker = { doel: d => thuisdoel(d, 'n2Wekker', [KLOK.x, KLOK.y - 40]),
    tik: dt => { if (S.kamer !== 'bakkerij') return naar('n2In'); const was = S.wek; S.wek -= dt; if (Math.ceil(was) !== Math.ceil(S.wek) && (S.wek < 6 || Math.ceil(S.wek) % 2)) { klank.praat(); roep({ x: KLOK.x, y: KLOK.y - 12 }, L.tik, .4); } if (S.wek <= 0) { klank.bel(); praat(G.wekker, () => M.overgang(() => { M.naarBuiten(384, 364); naar('n2In'); meld(D.MELD.halfvier, 4); })); } },
    kansen: inkamer(k => k(KLOK, 32, 'opslokken', () => { if (!ruimte('wekker')) { klank.fout(); return meld(D.MELD.vol); } S.fx.push({ slok: 'wekker', x: KLOK.x, y: KLOK.y - 10, t: 0 }); klank.slok(); erin('wekker'); B.wekker.weg = true; S.rinkel = 6; naar('n2Muts'); }, 20)) };
  T.n2Muts = { spuug: houvast, doel: d => thuisdoel(d, 'n2Muts', [HAAK.x, HAAK.y - 40]), kansen: inkamer(k => { k(HAAK, 26, B.muts.weg ? 'wanten lenen' : 'muts lenen', () => { klank.pak(); if (!B.muts.weg) { B.muts.weg = true; ik.hoed = 'bakker'; return; } B.wanten.weg = true; naar('n2Luik'); }, 20); k(LUIK, 22, 'openen', () => denk(D.DENK.geenhanden), 6); }) };
  T.n2Luik = { spuug: houvast, doel: d => thuisdoel(d, 'n2Luik', [LUIK.x, LUIK.y - 44]), kansen: inkamer(k => k(LUIK, 34, 'openen', () => { S.luik = S.luik || {}; S.zwart = 0; D.luik.open({ onthoud: S.luik, klaar: u => { Object.assign(S, { zakfout: u.fout, kaarsje: u.kaarsje, prul_boek: u.prul_boek }); noteer('potten', 1); S.rinkel = 5; naar('n2Terug'); } }); }, 30)) };
  T.n2Terug = { spuug: houvast, doel: d => S.kamer === 'bakkerij' ? B.muts.weg ? d('n2Terug', [HAAK.x, HAAK.y - 40]) : d('n2Klok', [KLOK.x, KLOK.y - 40]) : S.kamer ? null : d('n2Terug', [384, 322]),
    kansen: inkamer(k => { if (B.muts.weg) k(HAAK, 26, 'terughangen', () => { klank.pak(); ik.hoed = null; B.muts.weg = B.wanten.weg = false; }, 20); if (tel('wekker')) k(KLOK, 32, 'terugzetten', () => { if (B.muts.weg) return denk(D.DENK.krom); const vroeg = S.rinkel < 4; eruit('wekker'); klank.spuug(); B.wekker.weg = false; const klaar = () => { S.nacht = 2; naar('nSlaap'); }; if (!vroeg) return klaar(); klank.bel(); praat(G.achterom, klaar); }, 20); }) };
  // ---- de ochtend erna
  T.dag5 = () => { leeg(); S.nacht = 0; M.wakker([['bol', 392, 362], ['truus', 420, 380], ['prul', 446, 384], ['kaat', 470, 392], ['sjaan', 366, 386]], 420, 412); ik.r = 'boven'; S.stap = 'slot2'; S.wachtslot = 1; const fout = (S.zakfout || []).map(id => [id, G.fout[id]]); praat([['gloop', 'Goedemorgen.'], ...G.dag5, ...fout, ...(S.kaarsje ? G.kaars : [])], () => { S.wachtslot = 0; S.mensen.forEach(m => { m.wacht = 1; }); naar('rust12'); }); };
  T.rust12 = { spreek: m => m.id === 'bol' && !S.kringen && (S.kringen = 1, praat(G.kringen), true) };
  T.slot2 = { tik: () => { if (!S.wachtslot && !S.zwart) M.overgang(M.einde); } };

  // ---- wat op elke dag vanaf dag 3 geldt
  T.altijd = {
    kansen: k => { if (S.dag < 3 || S.kamer || S.stap[0] === 'n' || RUST[S.stap]?.[0] === 'n2In') return; if (w.vis) k(w.vis, 24, 'vissen', () => { ik.r = 'rechts'; ik.links = false; S.vis = { t: 2 + Math.random() * 4 }; klank.spuug(); }, 2); if (w.ton.weg && !w.hoepel.weg) k(w.hoepel.plek, 24, 'oppakken', () => { if (!ruimte('hoepel')) { klank.fout(); return meld(D.MELD.vol); } w.hoepel.weg = true; w.zak.c = w.zak.half; klank.slok(); erin('hoepel'); }, 8); if (!w.broodje.weg) k(w.broodje.plek, 22, 'oppakken', () => { w.broodje.weg = true; klank.slok(); krijg('brood'); }, 4); },
    toon: (m, id) => { if (id === 'hoepel' && m.id === 'truus') { hoepelpraat(m); return true; } if (id === 'hoepel' && m.id === 'mina') S.hoepel = 'mina'; if (S.stap === 'beslag' && m.id === 'bol' && (id === 'ei' || id === 'honing' || id === 'behang')) { klank.praat('bol'); if (id === 'behang') eruit('behang'); roep(m, id === 'behang' ? L.behang : L.ei, 4); return true; } },
    tik: dt => { vissen(dt); if (S.hand) S.hand.t += dt;
      // laat je de hoepel liggen, dan verdwijnt hij onder een zak
      if (S.stap === 'rust9' && !S.hoepel && !w.hoepel.weg && w.ton.weg && afst(w.hoepel.plek, ik) > 110) { S.hoepel = 'laten'; w.hoepel.weg = true; w.zak.c = w.zak.over; meld(D.MELD.zak, 3); }
      if (tel('wekker') && S.kamer === 'bakkerij' && (S.rinkel -= dt) <= 0) { S.rinkel = 14; ik.bol = 1; klank.bel(); roep(ik, L.tril, 1.4); } },
    teken: (g, cx, cy) => { if (S.hand && S.fase === 'spel') { S.hand.t += 1 / 60; D.toonHand(g, S.hand.id, S.hand.t); } if (!S.vis || S.kamer) return; const x = dobber.x - cx, y = dobber.y - cy + (S.vis.beet ? 3 + Math.round(Math.sin(S.t * 30)) : Math.round(Math.sin(S.t * 2.4))), a = ik.x - cx + 4, b = ik.y - cy - 5; g.fillStyle = '#c8508c'; for (let i = 0; i <= 24; i++) { const u = i / 24; g.fillRect(a + (x - a) * u | 0, b + (y - b) * u - Math.sin(u * Math.PI) * 5 | 0, 2, 1); } g.fillStyle = '#4a1030'; g.fillRect(x - 3, y - 2, 7, 5); g.fillStyle = '#ff80b4'; g.fillRect(x - 2, y - 2, 5, 3); },
    boekje: l => { if (!S.manden) return; const li = document.createElement('li'); li.className = 'handen'; ZES.filter(id => S.manden[id]).forEach(id => { const b = document.createElement('span'), s = D.HANDEN[id].schets, c = D.mk(s.width, s.height); c.getContext('2d').drawImage(s, 0, 0); c.style.width = `calc(var(--p)*${s.width})`; b.append(c, wie[id].naam.split(' ').find(q => q.toLowerCase() === id) || wie[id].naam); li.append(b); }); l.append(li); }
  };
})();
