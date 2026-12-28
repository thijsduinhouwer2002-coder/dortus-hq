// Dag 1: dorpelingen die nog geen rol hebben. Ze staan of lopen al in het dorp, elk op een eigen plek, en groeten alleen terug.
// Geen uitroepteken, niets in het boekje, geen gesprek: wie groet, gaat door met waar hij mee bezig was.
// Ze staan niet in S.mensen, want latere dagen zetten dezelfde mensen daar zelf neer. 40-spel.js tekent ze en laat Gloop eromheen lopen via D.buren.nu().
//   D.BUREN[id] = { x, y, r, links } vaste plek, of { ronde: [[x, y], ...] } een vaste wandeling. zegt: [ochtend, na de kring]
(() => {
  const M = D.motor, { S, ik, wie, w, roep, klank, zoekVrij } = M;
  D.BUREN = {
    riek: { x: 398, y: 876, r: 'onder', zegt: ['Ik hoorde het gras al. Dat moest jij zijn.', 'De halve boomgaard ligt op de grond. Dat scheelt klimmen.'] },
    joop: { x: 1536, y: 632, r: 'rechts', zegt: ['Zachtjes. De vissen slapen nog.', 'Nog niks gevangen. Ik klaag niet.', 'Eentje. Hij keek zo zielig dat ik hem teruggooide.'] },
    fenna: { x: 1420, y: 904, r: 'onder', zegt: ['Niet aan het hek leunen. Het staat er maar net weer.', 'De pont is heel. Nu de steiger nog.', 'Kom je helpen of kom je kijken? Kijken mag ook.'] },
    ada: { x: 588, y: 516, r: 'onder', zegt: ['Geen school vandaag. Het lekt op het bord.', 'Drie taalfouten op één affiche. Prul had haast.', 'Morgen weer school. Het bord is bijna droog.'] },
    wim: { ronde: [[706, 936], [724, 806], [306, 800], [214, 568], [300, 522], [508, 350], [716, 480], [908, 494], [1112, 372], [1216, 524], [1064, 622], [828, 624]], zegt: ['Ik kan niet blijven staan. Ik moet nog vijf deuren langs.', 'Iedereen sliep slecht. Echt iedereen.', 'Goed geslapen? Mooi. Dan ben je de eerste.'] }
  };
  const lijst = {}, PAS = 30, RUST = 7;
  const maak = (id, b) => { const [x, y] = zoekVrij(...(b.ronde ? b.ronde[0] : [b.x, b.y])), m = M.mens(id, D.NAAM2[id], D.UIT[id](), [x, y], [[x, y]], 0); Object.assign(m, { x, y, r: b.r || 'onder', links: !!b.links, buur: b, bocht: 0, rust: 2 }); m.beeld.wie = m; return m; };
  const hier = () => S.nieuwbegin && S.fase === 'spel' && !S.kamer && !S.oord && /^(w1(rond|kring|vrij)|v\d+vrij|v3avond)$/.test(S.stap);
  const nu = () => { if (S.kamer === 'wagenschuur' && S.vrij?.drie?.binnen) return [lijst.ivo ||= maak('ivo', D.BUREN.ivo)]; /* op dag 4 staat Hank op de kade */ if (S.kamer === 'haven' && S.stap === 'v4vrij') return [lijst.hank ||= maak('hank', D.BUREN.hank)]; /* 's avonds is alleen Lou nog buiten */ if (S.stap === 'v3avond') return hier() ? [lijst.lou ||= maak('lou', D.BUREN.lou)] : []; if (!hier()) return []; for (const id in D.BUREN) if (D.BUREN[id].zegt[deel()]) lijst[id] ||= maak(id, D.BUREN[id]); return Object.values(lijst).filter(m => m.buur.zegt[deel()]); };
  const deel = () => S.stap === 'v4vrij' ? 4 : S.stap === 'v3vrij' ? 3 : S.stap === 'v2vrij' ? 2 : S.stap === 'w1vrij' ? 1 : 0, gegroet = () => S.w1b.buren ||= {};
  const vrijeweg = m => ((ik.x - m.x) / 22) ** 2 + ((ik.y - m.y) / 14) ** 2 >= 1;
  // de dokter loopt zijn ronde en staat bij elke deur even stil. Staat Gloop in de weg, dan wacht hij
  const wandel = (m, dt) => {
    if (m.rust > 0) { m.rust -= dt; m.loopt = false; return; }
    if (D.vrijer) { const a = Math.hypot(m.x - ik.x, m.y - ik.y); if (a > 90) m.sta = 0; else if (a < 46 && !ik.loopt && (m.sta = (m.sta || 0) + dt) < 9) { m.loopt = false; M.kijk(m, ik.x - m.x, ik.y - m.y); return; } } /* sta je naast hem, dan blijft hij even staan: anders loopt hij weg voor je iets kunt zeggen */
    if (!vrijeweg(m) && (m.wachtik = (m.wachtik || 0) + dt) < 1.2) { m.loopt = false; return; } /* duurt het te lang, dan loopt hij langs je heen. Zonder dit schoof hij Gloop voor zich uit over het plein */ m.spook = vrijeweg(m) ? 0 : .5; if (vrijeweg(m)) m.wachtik = 0;
    if (!m.route) { m.bocht = (m.bocht + 1) % m.buur.ronde.length; const doel = zoekVrij(...m.buur.ronde[m.bocht]); m.route = [...(w.pad(m.x, m.y, ...doel) || []), doel]; }
    while (m.route.length && Math.hypot(m.route[0][0] - m.x, m.route[0][1] - m.y) < 2) m.route.shift();
    if (!m.route.length) { m.route = null; m.loopt = false; m.rust = m.bocht % 2 ? .1 : RUST; m.wachtik = 0; return; }
    const [X, Y] = m.route[0], a = X - m.x, b = Y - m.y, l = Math.hypot(a, b), s = Math.min(l, PAS * dt); m.x += a / l * s; m.y += b / l * s; M.kijk(m, a, b); m.loopt = true; m.f += dt * PAS / 5;
  };
  const groet = m => { const g = gegroet(), d = deel(), id = m.id; g[id] = d + 1; M.kijk(ik, m.x - ik.x, m.y - ik.y); klank.spuug?.(); roep(ik, 'Goedemorgen.', 1.1); m.zegt = { t: 1.15, tekst: m.buur.zegt[d] }; };
  // wie een eigen gesprek heeft (D.BUUR), voert dat een keer per dag. Daarna alleen nog een losse zin. Op dag 1 wenst niemand hem goedemorgen terug: daar begint Sjaan later over
  const dag = () => S.stap === 'v2vrij' ? 2 : 1, klets = m => { const id = m.id, g = S.w1b.klets ||= {}; if (g[id] !== dag()) { m.zegt = null; const was = wie[id]; wie[id] = m; M.kijk(m, ik.x - m.x, ik.y - m.y); M.praat(D.BUUR[id]['dag' + dag()], () => { g[id] = dag(); if (was) wie[id] = was; else delete wie[id]; }); return; }
    const l = dag() === 1 ? [D.GROET1[id]] : D.PRAAT[id]; m.vz = ((m.vz ?? -1) + 1) % l.length; klank.praat(id); roep(m, l[m.vz], 4); };
  const kansen = k => { for (const m of nu()) if (D.BUUR?.[m.id]) k(m, 40, 'praten', () => klets(m), 0, 'praten'); else if ((gegroet()[m.id] || 0) <= deel() && !m.zegt) k(m, 40, 'groeten', () => groet(m), 0, S.tijd < 720 ? 'goedemorgen zeggen' : 'groeten'); };
  const tik = dt => { for (const m of nu()) { if (D.praatNu() || S.zwart) { m.loopt = false; continue; } if (m.buur.ronde && !D.vrij10?.staatstil(m.id) && !D.laterdag?.()?.vastgezet?.(m.id)) wandel(m, dt); if (m.zegt && (m.zegt.t -= dt) <= 0) { klank.praat(m.id); S.ballon = S.ballon.filter(b => b.o !== ik); roep(m, m.zegt.tekst, 4); m.zegt = null; } } };
  for (const st of ['w1rond', 'w1vrij', 'v2vrij'].filter(st => D.dagen[st])) { const T = D.dagen[st], oud = T.kansen; T.kansen = k => { oud(k); if (hier() && !D.w1rond.bezig() && !S.zwart) kansen(k); }; }
  { const oud = D.stap; D.stap = dt => { const uit = oud(dt); if (hier()) tik(dt); return uit; }; }
  D.buren = { nu, lijst, maak: id => lijst[id] ||= maak(id, D.BUREN[id]) };
  // loopt er net iemand door Gloop heen als het gesprek begint, dan schuift Gloop opzij. Anders zie je hem niet meer
  { const oud = D.stap; let was = false; D.stap = dt => { oud(dt); const nu = !!D.praatNu(); if (nu && !was && S.nieuwbegin && S.fase === 'spel' && !S.kamer && /^(w1(rond|vrij)|v\d+vrij)$/.test(S.stap) && !D.w1rond.bezig()) { const m = S.mensen.find(q => !q.binnen && !q.kamer && Math.abs(q.x - ik.x) < 17 && Math.abs(q.y - ik.y) < 15); if (m) { const k = ik.x < m.x ? -1 : 1; [ik.x, ik.y] = M.zoekVrij(m.x + k * 24, m.y + 6); M.kijk(ik, m.x - ik.x, m.y - ik.y); } } was = nu; }; }
  // in de smidse staat het bord onderaan: bovenin hangt het precies over het vuur waar je naar moet kijken
  { const oud = D.stap; D.stap = dt => { oud(dt); const e = document.getElementById('linksboven'); if (S.kamer !== 'smidse') return e.classList.remove('laag');
    // in de smidse hangt het bord laag, zodat je het vuur ziet. Ligt het daar over Gloop (in een klein venster, bij de blaasbalg), dan gaat het naar boven
    const v = document.getElementById('v'), q = D.ikvak, was = e.classList.contains('laag'), u = parseFloat(v.style.getPropertyValue('--u')) || 2, H = v.clientHeight, top = (H - 42 * u - e.offsetHeight) / H, erop = q && e.offsetHeight && q[0] * v.clientWidth < e.offsetWidth + 10 * u && q[3] + (was ? .03 : .08) > top && q[1] < top + e.offsetHeight / H; e.classList.toggle('laag', !erop); }; }
})();
