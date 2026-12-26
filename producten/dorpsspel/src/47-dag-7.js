// Dag 7: de molen staat stil, het vierde zeil, zes mensen leren door de kijker, het laken, en Teun moet waken.
// Zinnen: 39-nacht-04.js. De wiek: 57-wiek.js (D.wiek, mag ontbreken). De kijker: 56-kijker.js. Begin: D.sprong.d7(). Daarna gaat het vanzelf over in n4In (47-nacht-4.js).
// De molen staat stil met een kale wiek zolang S.dag >= 7 en S.keus.molen niet 'draait' is. Dag 8 zet hem dus aan met: S.keus.molen = 'draait'.
D.sprong = D.sprong || {};
(() => {
  const M = D.motor, { S, ik, hond, wie, w, G, RUST, naar, praat, eerst, roep, klank, afst, kijk } = M, T = D.dagen, N4 = G.n4, L = D.LOS.n4, X4 = D.DOEL.n4;
  const keus = () => S.keus = S.keus || {}, d7 = () => S.d7 = S.d7 || {}, buiten = () => S.kamer === 'akkers', binnen = () => S.kamer === 'molen', fx = (n, volume = 1) => { try { window.Geluid && Geluid.speel && Geluid.speel(n, { volume, ruimte: 'kamer' }); } catch (e) { /* geluid mag ontbreken */ } };
  const TEUN = [206, 338], KAAL = [188, 332], DEUR = [206, 296, 'akkers'], LADDER = { x: 272, y: 143, kamer: 'molen' }, NAAST = [300, 150], PUNT = { x: KAAL[0], y: KAAL[1], kamer: 'akkers' };
  const STAP = { d7: 600, d7zeil: 720, d7kijker: 840, d7wacht: 960, d7vrij: 1230, d7avond: 1315 };
  for (const s in STAP) { if (!M.STAPPEN.includes(s)) M.STAPPEN.push(s); M.UUR[s] = STAP[s]; M.DAGVAN[s] = 7; }
  RUST.d7vrij = ['d7avond', 50]; RUST.d7avond = ['n4In', 24]; if (!M.THUIS.includes('d7avond')) M.THUIS.push('d7avond');
  Object.assign(D.DOEL, { d7: ['Ga kijken bij de molen', 'Hij staat al de hele ochtend stil. Teun ook.'], d7zeil: X4.zeil, d7kijker: X4.kijker, d7wacht: ['Luister naar Teun', 'Er was net iemand op de trap.'], d7waak: ['Wacht bij Teun tot het donker is', 'Boven aan de trap in de molen kun je gaan zitten. Je mag eerst ook nog wat anders doen.'] });

  // ---- de molen met een kale wiek. De tekening van stand 0, met onderin de latten van een andere stand zonder doek ertussen
  const A = D.gebied.akkers, tikA = A.tik; let was = null, ding = null;
  const kaal = c => { const k = D.mk(c.width, c.height), g = k.getContext('2d'); g.drawImage(c, 0, 0); const x0 = 54, y0 = 79, b = 14, h = 47, uit = was[2].getContext('2d').getImageData(x0, y0, b, h).data, im = g.getImageData(x0, y0, b, h), d = im.data, doek = (a, i) => a[i] > 214 && a[i + 1] > 196 && a[i + 2] > 176; for (let i = 0; i < d.length; i += 4) if (doek(d, i)) for (let j = 0; j < 4; j++) d[i + j] = uit[i + j]; g.putImageData(im, x0, y0); return k; };
  const molen = () => { if (!ding || !A.dingen.includes(ding)) { ding = A.dingen.find(d => d.naam === 'molen' && d.beelden); if (!ding) return; was = ding.heel || (ding.heel = ding.beelden); } const stil = S.dag >= (S.vrij ? 8 : 7) && keus().molen !== 'draait'; if (stil !== !!ding.stil) { ding.stil = stil; ding.beelden = stil ? [ding.kaal || (ding.kaal = kaal(was[0]))] : was; } };
  A.tik = (dt, ...r) => { molen(); return tikA(dt, ...r); };

  // ---- Teun: buiten naast de kale wiek, of binnen bij de trap. Loopt elke tik na het gebied
  const teun = dt => { const m = wie.teun, q = d7(); if (!m) return; if (!m.gebied) m.binnen = true; if (!q.in) { if (buiten() && m.gebied) { m.wacht = 1; m.plek = 0; if (m.wijk) { m.wijk = null; m.spook = 1.4; } if (Math.hypot(m.x - TEUN[0], m.y - TEUN[1]) > 2) { [m.x, m.y] = TEUN; m.loopt = false; m.route = null; } } return; } // hij blijft bij de kale wiek: opzij gestapt stond hij te ver van de pijl, en dan opende E de deur
    if (q.in < 1) { q.in = Math.min(1, q.in + dt * 1.1); m.x = TEUN[0]; m.y = TEUN[1] - 14 * q.in; m.wacht = 1; m.loopt = q.in < 1; m.f += dt * 9; m.r = 'boven'; if (q.in < 1 && buiten()) return; q.in = 1; klank.deurdoor?.(); }
    if (m.gebied && (binnen() || buiten())) Object.assign(m, { kamer: 'molen', x: NAAST[0], y: NAAST[1], binnen: false, loopt: false, wacht: 1, wakker: true }); };
  const terug = () => { const m = wie.teun; if (m?.gebied) Object.assign(m, { kamer: 'akkers', x: 246, y: 352, plek: 0, wacht: 3, route: null }); }; // naast de deur, zodat de kale wiek vrij blijft

  // ---- 1. het vierde zeil
  T.d7 = { overal: true, tik: teun, doel: d => d('d7', [TEUN[0], TEUN[1] - 44, 'akkers']), voor: m => m.id === 'teun' && buiten(),
    kansen: k => { if (buiten()) k(PUNT, 26, 'bekijken', () => M.denk(['Hier hoort doek te zitten.', 'Alleen latten. Daar waait alles dwars doorheen.']), -4); },
    spreek: m => m.id === 'teun' && buiten() && (praat(eerst(m, N4.zeil), () => naar('d7zeil')), true) };
  const wiek = na => { const klaar = u => { d7().gevlogen = u?.gevlogen || 0; na(); }; if (!D.wiek) return na(); D.wiek.open({ onthoud: S.wiek = S.wiek || {}, klaar }); };
  T.d7zeil = { overal: true, tik: teun, doel: d => d('d7zeil', [KAAL[0], KAAL[1] - 42, 'akkers']),
    kansen: k => { if (buiten()) k(PUNT, 32, 'eraan hangen', () => wiek(() => { Object.assign(ik, { x: 176, y: 344, r: 'rechts', links: false }); const m = wie.teun; if (m) kijk(m, -1, 0); praat(N4.zakken, () => { d7().in = .01; naar('d7kijker'); }); }), 30); },
    spreek: m => m.id === 'teun' && (roep(m, 'Eronder gaan staan is genoeg. Hij pakt je vanzelf...', 3.5), true) };

  // ---- 2. de kijker, langs de trap
  T.d7kijker = { overal: true, tik: teun, doel: d => d('d7kijker', binnen() ? [LADDER.x, LADDER.y - 62] : S.kamer && S.kamer !== 'akkers' ? null : DEUR),
    kansen: k => { if (binnen()) k(LADDER, 30, 'omhoog', omhoog, 40); }, spreek: m => m.id === 'teun' && binnen() && (omhoog(), true) };
  const omhoog = () => { const door = () => D.kijker.leer({ onthoud: d7(), klaar: u => { d7().laken = u.goed ? 'goed' : 'mis'; prulkomt(); } }); if (d7().gezegd) return door(); praat(eerst(wie.teun, N4.kijker), () => { d7().gezegd = 1; door(); }); };

  // ---- 3. tik, sleep, tik. Prul was al half boven en staat nu hijgend onder aan de trap
  const trap = () => { [0, 420, 640, 1060, 1280].forEach((z, i) => setTimeout(() => { klank.stap?.('staphout'); fx(i % 3 === 1 ? 'deurkier' : 'klop', .35); }, z)); };
  const prulkomt = () => { naar('d7wacht'); trap(); M.overgang(() => { Object.assign(ik, { x: 322, y: 172, r: 'boven', links: false, loopt: false }); Object.assign(hond, { x: 344, y: 190, route: null, wacht: 4 }); zetprul(); }); };
  const zetprul = () => { d7().prul = 1; wie.bol.hoed = 'stro'; Object.assign(wie.prul, { kamer: 'molen', x: 268, y: 160, binnen: false, route: null, loopt: false, r: 'onder', links: false, wacht: 9 }); };
  T.d7wacht = { overal: true, doel: d => d('d7wacht', binnen() ? [NAAST[0], NAAST[1] - 44] : DEUR), voor: m => m.id === 'teun' || m.id === 'prul',
    tik: dt => { teun(dt); const q = d7(), p = wie.prul; if (S.zwart || D.praatNu()) return; if (!binnen()) return;
      if (q.prul !== 2 && q.prul !== 3 && (p.kamer !== 'molen' || !q.prul)) zetprul();
      if (q.prul === 1) { kijk(p, 1, 0); if ((q.adem = (q.adem || 0) + dt) < .8) return; q.prul = 2; return praat(N4.wacht, () => { q.prul = 3; q.weg = 0; }); }
      if (q.prul === 2) { q.prul = 3; q.weg = 0; }
      if (q.prul === 3) { if (p.x < 260) q.hoek = 1; if (p.y > 270) q.hoek = 2; const [X, Y] = !q.hoek ? [257, 182] : q.hoek < 2 ? [257, 276] : [320, 284], a = Math.hypot(X - p.x, Y - p.y); if (a > 3 && !q.uit) { const v = Math.min(a, dt * 62 * (.6 + .4 * Math.abs(Math.sin(S.t * 5)))); p.x += (X - p.x) / a * v; p.y += (Y - p.y) / a * v; p.loopt = true; p.f += dt * 8; kijk(p, X - p.x, Y - p.y); if (X === 320 && a < 12) { q.uit = 1; klank.deurdoor?.(); Object.assign(p, { kamer: null, binnen: true, loopt: false, x: p.huis[0], y: p.huis[1] }); } return; }
        if (!q.uit) { p.y += dt * 60; return; } if ((q.weg += dt) > .9 && !q.gebeld) { q.gebeld = 1; kijk(ik, wie.teun.x - ik.x, wie.teun.y - ik.y); praat(N4.gebeld, waken); } } },
    spreek: m => { if (m.id !== 'teun' || d7().prul !== 3 || !d7().uit) return m.id === 'prul'; d7().gebeld = 1; praat(N4.gebeld, waken); return true; } };
  const waken = () => { S.sinds = 0; naar('d7vrij'); };

  // ---- 4. vrije tijd, en de avond
  // geen verborgen klok: het doel zegt hoe lang het nog duurt, en in de molen mag het meteen
  const uren = () => { const r = Math.max(0, S.rustT || 0) + (S.stap === 'd7vrij' ? RUST.d7avond[1] : 0); return r > 45 ? 'nog twee uur' : r > 12 ? 'nog een uur' : 'bijna'; }, rust = d => d('d7waak', S.kamer === 'molen' ? [LADDER.x, LADDER.y - 62] : S.kamer && S.kamer !== S.oord ? null : DEUR, uren());
  const wacht = () => M.overgang(() => { S.mensen.forEach(m => { if (!m.gebied) Object.assign(m, { binnen: true, route: null }); }); if (wie.bol.hoed === 'stro') wie.bol.hoed = wie.bol.eigen; S.tijd = Math.max(S.tijd, 1315); naar('n4In'); if (binnen()) Object.assign(ik, { x: 278, y: 160, r: 'boven', links: false }); }), wachtkans = k => { if (binnen()) k(LADDER, 34, 'wachten', wacht, 30); };
  const blijft = dt => { if (d7().in && !binnen()) { d7().in = 0; terug(); } else if (d7().in) teun(dt); };
  const bol = dt => { blijft(dt); const m = wie.bol; if (S.tijd > 1080 && m.hoed === 'stro') m.hoed = m.eigen; if (S.tijd > 1080 && !d7().muts && !S.kamer && !m.binnen && afst(m, ik) < 90) { d7().muts = 1; kijk(m, ik.x - m.x, ik.y - m.y); m.wacht = 5; klank.praat('bol'); roep(m, L.muts, 4.5); } };
  T.d7vrij = { overal: true, doel: rust, tik: bol,
    // de wiek blijft speelgoed
    kansen: k => { wachtkans(k); if (buiten() && D.wiek) k(PUNT, 28, 'eraan hangen', () => D.wiek.open({ onthoud: S.wiek2 = {}, klaar: () => { S.wiek2 = null; Object.assign(ik, { x: 176, y: 344, r: 'rechts' }); } }), 6); } };
  T.d7avond = { overal: true, tik: dt => { bol(dt); }, doel: rust, kansen: wachtkans };
  const laat = T.laat; T.laat = () => { if (S.stap === 'd7avond' || S.stap === 'd7vrij' && S.tijd > 1080) return ['wachten', wacht]; return laat?.(); };

  // ---- alles klaar voor deze dag, waar je ook vandaan komt
  const schoon = () => { for (const q of M.SCHERMEN) { if (D[q]?.aan) D[q].dicht?.(); } D.verstop?.stop?.(); Object.assign(S, { zwart: 0, zwartF: null, straks: null, wachtOp: null, nacht: 0, betrapt: Math.min(S.betrapt || 0, 2), fx: [], ballon: [], vis: null, zit: 0, fase: 'spel', schoon: true, d7: {}, n4: null, wiek: null, wiek2: null }); S.dag = Math.max(7, S.dag); const k = keus(); for (const q of ['log_pand', 'log_ruil', 'log_sjaan_rivier', 'bel', 'molen']) delete k[q]; delete k.deken; ik.weg = false; hond.weg = false; ik.hoed = null; M.eruit('wekker'); D.manden?.opruimen?.(); w.zetKar?.(false); D.reis.open('akkers'); S.deur.molen = true; for (const id in wie) wie[id].hoed = wie[id].eigen;
    // Teun hoort op de akkers. Kwam hij nog niet voor, dan nu, met zijn eigen gezicht. In het dorp zie je hem vandaag niet
    if (!wie.teun) { const m = wie.teun = M.mens('teun', 'Molenaar Teun', { ...D.TEUN }, [1085, 468], [[1082, 470]], 0); S.mensen.push(m); } wie.teun.beeld.wie = wie.teun; wie.teun.wakker = true; };
  // zinnen van Teun en Bol die na deze dagen niet meer kloppen
  const gewoon = D.gewoon, OUD = { teun: [7, /^Ben jij Gloop\?|^Zonder brug geen meel/], bol: [8, /^Slaap jij een beetje/] }; D.gewoon = m => { const l = gewoon(m), q = OUD[m.id]; if (!q || M.vdag() < q[0]) return l; const u = l.filter(z => !q[1].test(z)); return u.length ? u : l; };
  M.d7klaar = schoon;
  D.sprong.d7 = () => { schoon(); M.wakker([['bol', 404, 358]], 560, 776); S.vdag = 7; naar('d7'); };
})();
