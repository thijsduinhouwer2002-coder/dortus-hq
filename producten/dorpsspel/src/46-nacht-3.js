// Nacht 3: er is geen vergadering. De strik, de hoed onder tafel (54-tafels.js), aan de hand van Kaat, betalen bij Mina, slapen.
// Zinnen: 39-nacht-03.js. Rechtstreeks beginnen: D.sprong.n3(). Eindigt na het slapen in D.sprong.d6().
D.sprong = D.sprong || {};
(() => {
  const M = D.motor, { S, ik, hond, wie, w, G, P, praat, roep, naar, noteer, klank, kijk } = M, T = D.dagen, N = G.n3, L = D.LOS.n3;
  // zinnen die nog niet in 39-nacht-03.js staan
  const EIGEN = { luik: ['Er zit een kattenluik in. Het is iets kleiner dan ik.'], psst: 'Psst. Hier. Bij het raam.', slaap: ['Naar je hol', 'Het is laat. En stil.'], hoed: 'De hoed, zoals ik hem het laatst zag', ...D.N3EIGEN };
  const STAP = { n3Strik: 1258, n3Hoed: 1262, n3Loop: 1410, n3Bonen: 1425, n3Slaap: 1500 };
  for (const [st, u] of Object.entries(STAP)) { M.STAPPEN.push(st); M.UUR[st] = u; Object.defineProperty(M.DAGVAN, st, { enumerable: true, configurable: true, get: () => S.vrij ? 6 : 5 }); M.NODIG[st] = 'kaat'; if (D.DOEL.n3[st]) D.DOEL[st] = D.DOEL.n3[st]; } M.NODIG.n3Strik = 'mina';
  D.bewaar.mag('n3Hoed', 'n3Loop', 'n3Bonen'); // na de hoed verder bij de wandeling, na de wandeling bij het raam: de stand staat in S.n3 en S.keus
  D.DOEL.n3Slaap = EIGEN.slaap; D.DOEL.n3Hand = D.DOEL.n3.n3Hand || ['Pak de hand van Kaat', 'Ze wacht op je. Loop naar haar toe.']; D.BOEK.n3bonen = D.BOEK.n3.bonen; // wie de helft van de bonen niet meer weet, krijgt de halve aanwijzing
  const STOEL = mis => mis >= 3 ? '"Haar stoel was leeg."  Mina, over Truus' : D.BOEK.n3.stoel; Object.defineProperty(D.BOEK, 'n3stoel', { configurable: true, enumerable: true, get: () => STOEL(D.S.keus?.bonen_mis) });
  const keus = () => S.keus = S.keus || {}, st3 = () => S.n3 = S.n3 || {}, ver = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);

  // ---- het schuurtje achter de herberg, met het luik en een ton. Staat er altijd.
  const HOK = { x: 900, y: 808 }, TON = { x: 928, y: 810 }, LUIK = { x: 900, y: 814 };
  const hokbeeld = doe(34, 40, p => {
    p.rect(2, 12, 30, 27, '#3a2030').rect(3, 12, 28, 26, '#8a5a44');
    for (let x = 3; x < 31; x += 5) { p.rect(x, 12, 1, 26, '#6b4038').rect(x + 1, 12, 1, 26, '#a8724e'); }
    p.rect(3, 12, 28, 2, '#54303a').rect(3, 36, 28, 2, '#6b4038');
    for (let y = 0; y < 11; y++) { const k = y / 11, a = Math.round(3 - 3 * k); p.rect(a, y + 1, 34 - a * 2, 1, y % 4 === 3 ? '#7c2440' : y % 4 === 0 ? '#d4607a' : '#b8445e'); }
    for (let y = 1; y < 11; y += 4) for (let x = 3 + (y >> 2) % 2 * 3; x < 32; x += 6) p.rect(x, y, 1, 3, '#7c2440');
    p.rect(0, 11, 34, 1, '#54182e');
    // het luikje: hangt aan een balkje, eronder een streep licht uit de gelagkamer
    p.rect(9, 21, 16, 17, '#3a2030').rect(10, 22, 14, 14, '#c98a58').rect(10, 22, 14, 1, '#e8b47c').rect(10, 35, 14, 1, '#8a5a44').rect(16, 23, 1, 12, '#a86c48').rect(10, 36, 14, 2, '#ffc060');
    p.rect(15, 27, 4, 1, '#5a3640').rect(14, 26, 1, 1, '#5a3640').rect(19, 26, 1, 1, '#5a3640');
  });
  const bij = d => { const i = w.dingen.findIndex(q => q.voet > d.voet); w.dingen.splice(i < 0 ? w.dingen.length : i, 0, d); return d; };
  bij({ c: hokbeeld, x: HOK.x - 17, y: HOK.y - 39, voet: HOK.y, wieg: 0, huis: 1 }); const tonbeeld = D.T.ton(); bij({ c: tonbeeld, x: TON.x - 8, y: TON.y - 18, voet: TON.y - 14, wieg: 0 });
  w.bots.push([HOK.x - 16, HOK.y - 14, 32, 14], [TON.x - 8, TON.y - 9, 16, 9]); { const was = !w.kar.weg; w.zetKar(!was); w.zetKar(was); }

  // ---- 1. Mina op de ton
  const minaop = () => { const m = wie.mina; Object.assign(m, { x: TON.x, y: TON.y - 13, kamer: null, binnen: false, loopt: false, route: null }); if (!S.zwart && ver(m, ik) < 150) kijk(m, ik.x - m.x, (ik.y - m.y) * .6); else m.r = 'onder'; m.links = ik.x < m.x && m.r === 'rechts'; };
  const bobbelwacht = () => { if (ver(hond, LUIK) < 60) hond.wacht = 1; };
  T.n3Strik = {
    doel: d => d('n3Strik', [TON.x, TON.y - 52]), tik: () => { minaop(); wie.mina.hoed = wie.mina.eigen; },
    kansen: k => { k({ x: TON.x, y: TON.y + 4, beeld: 1 }, 42, 'praten', () => praat(N.strik.slice(0, -2), () => { wie.mina.hoed = null; ik.hoed = 'strik'; S.handschoen = 1; ik.bol = 1; klank.pak(); praat(N.strik.slice(-2), () => { M.hartje(wie.mina); naar('n3Hoed'); }); }), 30); k(LUIK, 26, 'bekijken', () => M.denk(EIGEN.luik), 4); } };
  // ---- 2. door het luik: de hoed onder de tafels
  const onderdoor = () => { klank.plop?.(); klank.spuug(); S.zwart = 0; const h = st3(); h.tafels = h.tafels || {}; D.tafels.open({ onthoud: h.tafels, kort: !!S.vrij, klaar: u => {
    Object.assign(keus(), { hoed: u.hoed.slice(), n3ogen: u.ogen || 0, n3betrapt: u.betrapt ? 1 : 0 }); if (!S.vrij) noteer('n3bonen', 1); S.sinds = 0; S.zwartF = buitenhand; S.zwart = .5; } }); };
  T.n3Hoed = { doel: d => d('n3Hoed', [LUIK.x, LUIK.y - 44]), tik: () => { minaop(); bobbelwacht(); }, kansen: k => { k(LUIK, 34, 'door het luik', onderdoor, 40); k({ x: TON.x, y: TON.y + 4, beeld: 1 }, 34, 'praten', () => { klank.praat('mina'); roep(wie.mina, N.strik[5][1], 3); }, 4); } };

  // ---- 3. aan de hand
  const DORPSTAPPEN = 53, ALLES = 112, VAART = 34, RAAM = { x: 417, y: 666, kamer: 'akkers' };
  // haar weg: over het pad, met ruimte voor jou ernaast. Nagelopen op 0, 8 en 14 pixels eronder.
  const WEG = { dorp: [[902, 816], [903, 895], [840, 915], [745, 920], [722, 860], [718, 805], [500, 800], [300, 797], [176, 802], [130, 828], [62, 838]], akkers: [[1130, 356], [980, 354], [800, 350], [620, 352], [480, 380], [400, 415], [345, 470], [322, 540], [322, 660], [352, 668], [440, 668]] };
  const vanaf = (r, x, y) => { let m = 1e9, b = 1; for (let i = 1; i < r.length; i++) { const [p, q] = r[i - 1], [s, t] = r[i], l = (s - p) ** 2 + (t - q) ** 2, u = Math.max(0, Math.min(1, ((x - p) * (s - p) + (y - q) * (t - q)) / l)), d = Math.hypot(p + (s - p) * u - x, q + (t - q) * u - y); if (d < m) { m = d; b = i; } } return r.slice(b); };
  const lang = (r, x, y) => { let l = 0; for (const q of r) { l += Math.hypot(q[0] - x, q[1] - y); [x, y] = q; } return l; };
  let W3 = null; // de wandeling zoals hij nu loopt; wat bewaard moet worden staat in S.n3
  const been = oord => { const h = st3(), m = wie.kaat; h.n = h.n || 0; if (oord && oord !== 'akkers') return W3 = { oord };
    if (oord && h.n < DORPSTAPPEN) h.n = DORPSTAPPEN;
    // na het reizen, of als de stand van schijf komt: Kaat staat naast je
    const [x, y] = W3 && W3.oord === oord ? [m.x, m.y] : M.zoekVrij(ik.x + (oord ? -4 : 2), ik.y - 11); Object.assign(m, { x, y, kamer: oord || null, binnen: false, route: null, loopt: false });
    const heel = oord || !D.naad?.aan() ? WEG[oord || 'dorp'] : [...WEG.dorp, [-16, 842]], r = vanaf(heel, x, y); m.mee = 1; // samen over de streep, zonder zwart beeld
    W3 = { oord: oord || null, r, tot: lang(heel, ...heel[0]), van: oord ? DORPSTAPPEN : 0, naar: oord ? ALLES : DORPSTAPPEN, hx: -1, hy: 0, vast: true, x: ik.x, y: ik.y, knijp: 0, stil: 0, reik: 0, fout: 0, voet: 0, t: 0 }; };
  { const oud = D.reis.aan; D.reis.aan = (id, van) => { oud(id, van); if (S.stap === 'n3Loop' && st3().begonnen) { W3 = null; been(id); } }; }
  const boontjes = () => [0, .16, .27, .45, .6].forEach((t, i) => setTimeout(() => { if (S.stap === 'n3Loop') window.Geluid?.speel?.('kies', { volume: .35, toon: .7 + i * .05 }); }, t * 1000));
  const buitenhand = () => { Object.assign(ik, { x: LUIK.x, y: LUIK.y + 2, r: 'onder', links: false, hoed: 'strik', bol: 1 }); S.handschoen = 1; S.n3 = { tafels: S.n3?.tafels, n: 0 }; W3 = null; naar('n3Loop'); S.tijd = 1395; wie.mina.binnen = true; const m = wie.kaat; Object.assign(m, { x: LUIK.x + 18, y: LUIK.y + 3, kamer: null, binnen: false, r: 'rechts', links: true, loopt: false, hoed: null });
    W3 = { oord: null }; been(null); W3.wacht = 1; S.straks = null; D.bewaar.vast?.(); /* sluit je nu, dan hoeft de hoed niet over */ M.straks(1.1, () => { boontjes(); M.straks(1.5, () => { klank.pak(); praat(N.hand, () => { st3().begonnen = 1; st3().zin = 0; W3.t = 0; }); }); }); };
  // de zinnen, op het getal dat ze telt. De vierde is de vraag.
  const [Z1, Z2, VRAAG, Z4, Z5] = N.wandeling, ZINNEN = [[6, Z1], [20, Z2], [54, VRAAG], [76, Z4], [92, Z5]];
  const zeg = (t, d = 4.6) => { klank.praat('kaat'); roep(wie.kaat, t, d); };
  const antwoord = i => { const h = st3(); h.vraag = 0; keus().knijp = i ? 0 : 1; W3.na = [i ? .5 : 1.1, VRAAG[2][i][2]]; };
  const knijp = () => { if (!W3?.vast) return; W3.knijp = 1; st3().knepen = (st3().knepen || 0) + 1; klank.kies?.(); if (st3().vraag) antwoord(0); else if (!W3.terug) W3.terug = .55; };
  const deurscene = (h, W, dt) => { const m = wie.kaat, voor = W.dt; W.dt += dt; const op = t => voor < t && W.dt >= t; m.loopt = false; ik.loopt = false; [ik.x, ik.y] = [W.x, W.y];
    if (W.dt < 1) { const u = Math.min(1, dt * 5), X = m.x + 15, Y = m.y + 3; if (D.vrijNu(X, Y)) { ik.x += (X - ik.x) * u; ik.y += (Y - ik.y) * u; W.x = ik.x; W.y = ik.y; } }
    ik.r = W.dt < 5.4 ? 'onder' : ik.r; if (W.dt < 5.2) kijk(m, ik.x - m.x, 0);
    if (op(.9)) zeg(N.deur[0][1], 3.4); if (op(4.3)) { W.kus = 1; } W.buig = W.dt > 4 && W.dt < 5.2 ? Math.sin((W.dt - 4) / 1.2 * Math.PI) : 0; W.bx = W.bx ?? m.x; W.by = W.by ?? m.y; m.x = W.bx + W.buig * 5; m.y = W.by + W.buig * 3; if (op(4.7)) { S.fx.push({ hart: 1, x: ik.x, y: ik.y - 34, t: 0 }); klank.pak(); ik.bol = 1; }
    if (op(5.6)) { W.vast = false; W.nat = 1; } if (W.dt > 5.6 && W.dt < 8.4) { m.r = 'onder'; m.links = false; } if (op(8.9)) { h.klaar = 1; m.mee = 0; W3 = null; S.sinds = 0; S.n3.weg = 1; m.route = null; naar('n3Bonen'); } };
  const loop = dt => { const h = st3(), m = wie.kaat; if (!W3 || W3.oord !== (S.oord || null)) been(S.oord); const W = W3; if (!W.r) return; m.binnen = false; m.kamer = S.oord || null; m.hoed = null; wie.mina.binnen = true; W.t += dt; W.knijp = Math.max(0, W.knijp - dt * 2.4);
    if (W.terug && (W.terug -= dt) <= 0) { W.terug = 0; W.haar = 1; } W.haar = Math.max(0, (W.haar || 0) - dt * 2.4);
    if (!h.begonnen) { if (!S.straks && !W.straks && W.t > 4) { h.begonnen = 1; h.zin = h.zin || 0; } ik.loopt = false; [ik.x, ik.y] = [W.x, W.y]; kijk(ik, m.x - ik.x, 0); return; } W.wacht = 0;
    if (W.dt !== undefined) return deurscene(h, W, dt);
    // aan de hand loop je zo snel als een hand je laat lopen
    if (W.vast) { const dx = ik.x - W.x, dy = ik.y - W.y; if (Math.hypot(dx, dy) < 12) { ik.x = W.x + dx * .56; ik.y = W.y + dy * .56; ik.f -= ik.loopt ? dt * 3.2 : 0; }
      // blijf je achter een paal haken, dan trekt haar hand je eromheen
      W.klem = ik.loopt && Math.hypot(ik.x - W.x, ik.y - W.y) < dt * 12 && ver(ik, m) > 17 ? (W.klem || 0) + dt : W.sleep ? W.klem : 0; if (W.klem > .2) W.sleep = 1; if (W.sleep) { const X = m.x - ik.x, Y = m.y + 7 - ik.y, l = Math.hypot(X, Y); if (l < 11) { W.sleep = 0; W.klem = 0; } else { ik.x = W.x + X / l * 62 * dt; ik.y = W.y + Y / l * 62 * dt; } } }
    if (!W.vast && W.sleep) { W.sleep = 0; [ik.x, ik.y] = M.zoekVrij(ik.x, ik.y); }
    const rx = ik.x - m.x, ry = ik.y - m.y, a = Math.hypot(rx, ry), voor = rx * W.hx + ry * W.hy;
    if (W.schrik) { W.schrik = Math.max(0, W.schrik - dt); m.loopt = false; if (W.schrik > .9) { [ik.x, ik.y] = [W.x, W.y]; ik.loopt = false; } if (!W.schrik) { W.vast = true; W.fout = 0; klank.pak(); } W.x = ik.x; W.y = ik.y; if (!W.schrik && a > 34) W.vast = false; return; }
    if (W.vast && voor > 27) { h.vooruit = (h.vooruit || 0) + 1; W.vast = false; W.schrik = 2.3; klank.schrik?.(); zeg(L.vooruit, 1.7); const [X, Y] = [m.x + rx * .55, m.y + ry * .55 + 5]; Object.assign(hond, { x: X, y: Y, route: null, wacht: 2.4, r: 'rechts', links: rx < 0 }); hond.hop = 0; S.straksblaf = 1; setTimeout(() => klank.woef(), 350); W.x = ik.x; W.y = ik.y; return; }
    if (W.vast && a > 58) { W.vast = false; W.los = 0; h.loskeer = (h.loskeer || 0) + 1; klank.fout(); zeg(L.handlos, 3.5); }
    if (!W.vast) { W.los = (W.los || 0) + dt; W.x = ik.x; W.y = ik.y; m.loopt = false;
      // na een paar tellen komt ze je zelf halen, en ze pakt je hand weer
      if (W.los > 3 && a > 24 && D.loop(m, ik.x, ik.y - 2, 52, dt)) m.route = null; else if (W.los <= 3 || a <= 24) { m.route = null; kijk(m, rx, ry * .6); } if (W.los > 3.4 && a <= 24 || W.los > 8 && a < 57) weerhand(); return; }
    // de vraag: ze gaat langzamer lopen en wacht af
    if (h.vraag) { h.vraag += dt; if (h.vraag > 8) antwoord(1); } if (W.na && (W.na[0] -= dt) <= 0) { zeg(W.na[1], 4.2); W.na = null; }
    let v = VAART * (D.vraag23 ? 1.3 : 1) * (h.vraag ? .55 : 1) * (.92 + .08 * Math.sin(W.t * 5.2)) * Math.min(1, W.t * 1.5); if (voor < -16) v *= .72; if (a > 34) v *= .55; if (a > 46) v *= .5; let over = v * dt;
    while (over > 0 && W.r.length) { const [X, Y] = W.r[0], dx = X - m.x, dy = Y - m.y, l = Math.hypot(dx, dy); if (l <= over) { m.x = X; m.y = Y; over -= l; W.r.shift(); continue; } m.x += dx / l * over; m.y += dy / l * over; const u = Math.min(1, dt * 6); W.hx += (dx / l - W.hx) * u; W.hy += (dy / l - W.hy) * u; over = 0; }
    m.loopt = true; m.f += dt * v / 5; kijk(m, W.hx * 1.2, W.hy); const n = !W.r.length ? W.naar : Math.min(W.naar, Math.floor(W.van + (W.naar - W.van) * (1 - lang(W.r, m.x, m.y) / W.tot) + 1e-6)); if (n > h.n) { h.n = n; W.tel = 1; } W.tel = Math.max(0, (W.tel || 0) - dt * 1.3);
    const z = ZINNEN[h.zin || 0]; if (z && h.n >= z[0] && !W.na && !h.vraag) { h.zin = (h.zin || 0) + 1; zeg(z[1][1], z[1] === VRAAG ? 7 : 5.2); if (z[1] === VRAAG) h.vraag = .01; }
    W.x = ik.x; W.y = ik.y;
    if (!W.r.length) { if (!S.oord) { if (D.naad?.aan() && (W.streep = (W.streep || 0) + dt) < 7) { m.loopt = false; return; } W.vast = true; return D.reis.naar('akkers'); } if (h.vraag || W.na) { m.loopt = false; return; } h.n = ALLES; W.dt = 0; } };
  // van waar ze nu staat weer terug naar haar weg
  const weerhand = () => { const W = W3, m = wie.kaat; if (!W?.r) return; if (W.r.length) { const p = M.kiesHier().pad(m.x, m.y, ...W.r[0]); if (p?.length) W.r = [...p, ...W.r]; } m.route = null; W.vast = true; W.schrik = 0; W.los = 0; W.knijp = 1; klank.pak(); };
  T.n3Loop = { overal: true, doel: d => S.oord && S.oord !== 'akkers' ? d('n3Loop', [60, 820]) : d(W3?.vast === false && !W3.schrik ? 'n3Hand' : 'n3Loop', W3?.vast === false && !W3.schrik ? [wie.kaat.x, wie.kaat.y - 44, ...(wie.kaat.kamer ? [wie.kaat.kamer] : [])] : null), tik: loop,
    kansen: k => { const W = W3; if (!W?.r || S.kamer && S.kamer !== S.oord) return; if (W.schrik || W.dt !== undefined || !st3().begonnen) return k(hond, 1e5, null, () => {}, 1e4); if (W.vast) return k(hond, 1e5, (st3().knepen || 0) < 2 || st3().vraag ? 'knijpen' : null, knijp, 1e4); k(wie.kaat, 52, 'hand pakken', weerhand, 1e4); k(hond, 1e5, null, () => {}, 5e3); },
    spuug: () => W3?.vast ? { id: 'klont', t: null, f: () => {} } : null };

  // ---- 4. betalen bij Mina. Kaat loopt eerst naar huis, zonder iemand om te tellen voor.
  let ziel = null; const kaatweg = dt => { const h = st3(), m = wie.kaat; if (!h.weg) return; if (S.oord !== 'akkers') { h.weg = 0; m.binnen = true; m.kamer = null; ziel = null; return; } m.binnen = false; m.kamer = 'akkers'; m.hoed = null; if (!ziel) ziel = { r: WEG.akkers.slice().reverse().slice(1), t: 0 }; ziel.t += dt;
    if (ziel.t > 1.6 && ziel.t < 2.6) { m.loopt = false; m.r = 'onder'; return; } // ze kijkt een keer om
    let over = 44 * dt; while (over > 0 && ziel.r.length) { const [X, Y] = ziel.r[0], dx = X - m.x, dy = Y - m.y, l = Math.hypot(dx, dy); if (l <= over) { m.x = X; m.y = Y; over -= l; ziel.r.shift(); continue; } m.x += dx / l * over; m.y += dy / l * over; kijk(m, dx, dy); over = 0; } m.loopt = true; m.f += dt * 9;
    if (!h.psst && ver(m, RAAM) > 150) { h.psst = 1; klank.praat('mina'); roep(raamplek, EIGEN.psst, 4.5); } if (!ziel.r.length || ver(m, ik) > 420) { h.weg = 0; m.binnen = true; m.kamer = null; m.loopt = false; ziel = null; } };
  const raamplek = { x: 417, y: 634, kamer: 'akkers' };
  const betaal = () => { klank.pak(); D.tafels.open({ deel: 'bank', onthoud: st3().bank = st3().bank || {}, klaar: u => { Object.assign(keus(), { bonen: u.zwart, bonen_per: u.bonen, kaat_boon: u.kaat_boon }); keus().bonen_mis = u.mis; if (!S.vrij) noteer('n3stoel', 1); S.zwartF = () => { S.ballon = []; ik.hoed = null; S.handschoen = 0; wie.mina.hoed = wie.mina.eigen; if (S.vrij) return D.vrij6.nachtklaar(); naar('n3Slaap'); M.meld(D.MELD.boek, 2.5); }; S.zwart = .5; } }); };
  T.n3Bonen = { overal: true, doel: d => d('n3Bonen', st3().psst || !st3().weg ? [RAAM.x, RAAM.y - 40, 'akkers'] : null), tik: dt => { kaatweg(dt); wie.mina.binnen = true; if (S.oord === 'akkers' && !st3().weg && !st3().psst) st3().psst = 1; }, kansen: k => { if (S.kamer === 'akkers' && (st3().psst || !st3().weg)) k(RAAM, 34, 'bij het raam', betaal, 60); } };

  // ---- 5. alleen naar je hol
  T.n3Slaap = { overal: true, doel: d => d('n3Slaap', [810, 936]), kansen: k => { if (!S.kamer) k(P.hol, 34, 'slapen', M.slapen, 60); } };
  M.NASLAAP.n3Slaap = M.NASLAAP.nacht3 = () => { wie.mina.hoed = wie.mina.eigen; wie.kaat.hoed = wie.kaat.eigen; Object.assign(wie.kaat, { kamer: null }); S.n3 = null; S.handschoen = 0; W3 = null; S.nacht = 0; if (D.sprong.d6) D.sprong.d6(); else M.overgang(M.einde); };

  // ---- tekenen: het getal dat ze telt, de armen, de handschoen. Kleuren zijn die van de nacht.
  const RIJ = [[7, 5, 5, 5, 7], [2, 6, 2, 2, 7], [7, 1, 7, 4, 7], [7, 1, 3, 1, 7], [5, 5, 7, 1, 1], [7, 4, 7, 1, 7], [7, 4, 7, 5, 7], [7, 1, 1, 2, 2], [7, 5, 7, 5, 7], [7, 5, 7, 1, 7]];
  const getal = (g, n, x, y, a) => { const s = String(n); x = Math.round(x - s.length * 2); for (const [o, k] of [[1, '#1c0d22'], [0, '#fff0cc']]) { g.fillStyle = k; g.globalAlpha = a * (o ? .7 : 1); [...s].forEach((c, i) => RIJ[c].forEach((b, r) => { for (let q = 0; q < 3; q++) if (b >> 2 - q & 1) g.fillRect(x + i * 4 + q + o, y + r + o, 1, 1); })); } g.globalAlpha = 1; };
  const arm = (g, x0, y0, x1, y1, zak, k0, k1, d = 2) => { const n = Math.max(3, Math.ceil(Math.hypot(x1 - x0, y1 - y0))); for (const [kl, e] of [[k1, 1], [k0, 0]]) { g.fillStyle = kl; for (let i = 0; i <= n; i++) { const u = i / n; g.fillRect(Math.round(x0 + (x1 - x0) * u) - e, Math.round(y0 + (y1 - y0) * u + Math.sin(u * Math.PI) * zak) - e, d + e * 2, d + e * 2); } } };
  const hand = (g, x, y, k, r = 2) => { x = Math.round(x); y = Math.round(y); g.fillStyle = '#241428'; g.fillRect(x - r, y - r + 1, r * 2 + 1, r * 2); g.fillRect(x - r + 1, y - r, r * 2 - 1, r * 2 + 2); g.fillStyle = k; g.fillRect(x - r + 1, y - r + 1, r * 2 - 1, r * 2); };
  const HUID = '#a08088', MOUW = '#3b6a68', MOUWR = '#1f2f40', LEER = [K('#241428'), K('#5f6b48'), K('#7e8a58'), K('#a3ad74'), K('#8a5a58')], ROZE = '#b04a88', ROZER = '#5c2450';
  // de tuinhandschoen van oma: manchet boven, vier vingers samen, duim opzij. Dicht is om een andere hand heen.
  const want = [['..00000..', '..04440..', '..04440..', '.0333220.', '03222220.', '022222110', '022222110', '.02121010', '..0000.0.'], ['.000000.', '03332210', '02222210', '02112110', '.000000.']].map(l => doe(l[0].length, l.length, p => l.forEach((r, y) => [...r].forEach((c, x) => { if (c !== '.') p.set(x, y, LEER[+c]); }))));
  const wantje = (g, x, y, soort, z = 1) => { const c = want[soort]; g.save(); g.translate(Math.round(x), Math.round(y)); if (z < 0) g.scale(-1, 1); g.drawImage(c, -(c.width >> 1), -(c.height >> 1)); g.restore(); };
  const armen = (g, cx, cy) => { const W = W3, m = wie.kaat; if (S.stap !== 'n3Loop' || !W?.r || m.binnen) return false; const kx = m.x - cx, ky = m.y - cy, ix = ik.x - cx, iy = ik.y - cy, z = Math.sign(ix - kx) || 1, p = W.knijp > 0 || W.haar > 0 ? Math.sin(Math.max(W.knijp, W.haar) * Math.PI) : 0;
    if (W.vast) { const hx = kx + z * 6, hy = ky - 14 + (W.buig || 0) * 3, gx = ix - z * 7, gy = iy - 8, mx = hx + (gx - hx) * .5, my = Math.max(hy, gy) + 1 + (m.loopt ? Math.sin(m.f * .8) * 1 : 0); arm(g, hx, hy, mx, my, 1, MOUW, MOUWR); arm(g, gx, gy, mx, my, 1, ROZE, ROZER); wantje(g, mx, my + 1, 1, z); g.fillStyle = '#241428'; g.fillRect(Math.round(mx) - 3, Math.round(my) - 3 + (p > .3 ? 1 : 0), 6, 4); g.fillStyle = HUID; g.fillRect(Math.round(mx) - 2, Math.round(my) - 2 + (p > .3 ? 1 : 0), 4, 2); }
    else { const nat = W.nat && W.dt < 8.4, veeg = nat && W.dt > 6.8; if (nat) { const hx = kx + 7, hy = ky - 10 + (veeg ? Math.sin(W.dt * 13) * 3 : -2); arm(g, kx + 6, ky - 15, hx, hy, 1, MOUW, MOUWR); hand(g, hx, hy, HUID); if (!veeg) { const u = (W.dt * 1.7) % 1; g.fillStyle = '#f0a8d0'; g.globalAlpha = 1 - u; g.fillRect(Math.round(hx), Math.round(hy + 3 + u * 9), 1, 2); g.globalAlpha = 1; } } else if (W.dt === undefined) { const l = Math.hypot(ix - kx, iy - ky) || 1, r = W.schrik ? 9 : 13 + Math.sin(S.t * 2.4), hx = kx + (ix - kx) / l * r, hy = ky - 11 + (iy - ky) / l * r * .5; arm(g, kx + z * 5, ky - 15, hx, hy, 1, MOUW, MOUWR); hand(g, hx, hy, HUID); g.fillStyle = HUID; g.fillRect(Math.round(hx + z * 2), Math.round(hy) - 1, 2, 1); g.fillRect(Math.round(hx + z * 2), Math.round(hy) + 1, 2, 1); } handschoen(g, ix, iy, W.schrik ? Math.min(1, W.schrik) * 6 : 0); }
    if (S.stap === 'n3Loop' && st3().begonnen && !W.dt && !S.ballon.some(b => b.o === m)) getal(g, st3().n || 0, kx, ky - 42 - (W.tel || 0) * 2, .35 + .65 * Math.min(1, W.tel || 0)); return true; };
  const handschoen = (g, ix, iy, weg = 0) => { const z = ik.links ? -1 : 1, x = ix + z * (8 + weg), y = iy - 6 + Math.round(Math.sin(ik.f * 1.05)); arm(g, ix + z * 6, iy - 8, x, y - 3, 0, ROZE, ROZER, 1); wantje(g, x, y + 1, 0, z); };
  { const A = T.altijd, oud = A.teken; A.teken = (g, cx, cy) => { oud(g, cx, cy); if (S.fase !== 'spel' || S.stap.slice(0, 2) !== 'n3') return; if (!armen(g, cx, cy) && S.handschoen && !ik.weg) handschoen(g, ik.x - cx, ik.y - cy);
      // een kaars achter het raam van Mina
      if (S.kamer === 'akkers' && (S.stap === 'n3Bonen' && st3().psst || S.stap === 'n3Slaap')) { const f = .85 + .15 * Math.sin(S.t * 8) * Math.sin(S.t * 5.3), x = 417 - cx, y = 620 - cy; g.globalAlpha = .82 * f; g.fillStyle = '#ffb860'; for (const [a, b] of [[-7, -6], [1, -6], [-7, 1], [1, 1]]) g.fillRect(x + a, y + b, 6, 5);
        if (S.stap === 'n3Bonen') { g.globalAlpha = .9; g.fillStyle = '#4a2038'; g.fillRect(x - 3, y - 2, 7, 6); g.fillRect(x - 2, y - 3, 5, 1); g.fillRect(x - 5, y, 2, 5); g.fillRect(x + 4, y, 2, 5); g.fillRect(x - 3, y + 4, 7, 2); }
        g.globalCompositeOperation = 'lighter'; g.fillStyle = '#ffb060'; for (const [r, a] of [[34, .05], [24, .07], [14, .09]]) { g.globalAlpha = a * f; g.beginPath(); g.ellipse(x, y + 3, r, r * .8, 0, 0, 7); g.fill(); } g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; } };
    const boek = A.boekje; A.boekje = l => { boek(l); const b = S.keus?.hoed; if (!S.boek.n3bonen || !b) return; const li = document.createElement('li'), c = D.tafels.hoedbeeld(b, 1); li.className = 'handen'; c.style.width = `calc(var(--p)*${c.width >> 1})`; const s = document.createElement('span'); s.append(c, EIGEN.hoed); li.append(s); l.append(li); }; }

  // ---- in het vrije dorp begint de nacht gewoon waar je staat: achter de herberg, met Mina op de ton
  D.nacht3 = { TON, LUIK, minaop, begin: () => { Object.assign(S, { n3: {}, handschoen: 0, ballon: [], fx: [], zit: 0 }); W3 = ziel = null; for (const q of ['hoed', 'bonen', 'bonen_per', 'bonen_mis', 'kaat_boon', 'knijp', 'n3ogen', 'n3betrapt']) delete keus()[q]; ik.hoed = null; S.mensen.forEach(m => { if (!m.gebied) Object.assign(m, { binnen: true, kamer: null, route: null, loopt: false, hoed: m.eigen }); D.zet?.(m.id, null); }); S.tijd = Math.max(S.tijd, 1258); D.reis.open('akkers', false); naar('n3Strik'); minaop(); }, op: () => { S.n3 = null; S.handschoen = 0; ik.hoed = null; W3 = ziel = null; } };

  // ---- begin: alles goed, waar je ook vandaan komt
  D.sprong.n3 = () => {
    for (const q of M.SCHERMEN) if (D[q]?.aan) D[q].dicht?.(); if (S.fase !== 'spel' || S.dag < 3) { document.getElementById('begin').hidden = true; D.verder(); }
    for (let n = 0; D.praatNu() && n < 200; n++) { const p = D.praatNu(); p.keus = null; p.klaar = null; p.n = 999; D.doeE(); }
    Object.assign(S, { zwart: 0, zwartF: null, straks: null, wachtOp: null, nacht: 3, betrapt: 0, argwaan: 0, fx: [], ballon: [], vis: null, zit: 0, fase: 'spel', schoon: true, n3: {}, handschoen: 0, dag: Math.max(5, S.dag), boos: 0 }); W3 = ziel = null;
    for (const q of ['hoed', 'bonen', 'bonen_per', 'kaat_boon', 'knijp', 'n3ogen', 'n3betrapt']) delete keus()[q]; delete S.boek.n3bonen; delete S.boek.n3stoel;
    if (S.manden) D.manden.opruimen?.(); D.reis.ochtend(); D.reis.los(); M.naarBuiten(810, 910); ik.weg = false; Object.assign(ik, { hoed: null, r: 'boven', hop: 0 }); D.reis.open('akkers'); w.zetKar(false);
    S.mensen.forEach(m => { if (!m.gebied) Object.assign(m, { binnen: true, kamer: null, route: null, loopt: false, hoed: m.eigen, boos: 0 }); }); Object.assign(hond, { x: 834, y: 914, route: null, haal: null, bek: 0, weg: false, wacht: 1 }); S.tijd = 1255; naar('n3Strik'); minaop(); };
})();
