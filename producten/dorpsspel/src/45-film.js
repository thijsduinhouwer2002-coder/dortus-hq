// De intro van een halve minuut: Gloop hoort bij het dorp, wordt weggelokt, een namaak-Gloop sloopt alles, en Gloop krijgt de schuld.
(() => {
  const S = D.S, w = D.wereld, { ik, hond, wie, loopNaar, kijk, roep, toon, klank, ruis } = D.spel, $ = id => document.getElementById(id), W = D.W, H = D.H, R = D.hash;
  let t = 0, na = null, stappen = [], donker = 1, doof = 0, schud = 0, zoom = 1, vlekken = null, feest = false, los = [], muziekT = 0, noot = 0, tocht = [], cam = null, dans = false;
  const tekst = (s, midden) => { $('filmtekst').textContent = s || ''; $('filmtekst').className = midden ? 'midden' : ''; };

  // het dorp heel of kapot zetten, steeds dezelfde dingen
  const breek = (k, stuk) => { k.ding.weg = false; Object.assign(k.ding, stuk ? k.puin : { c: k.heel, x: k.hx, y: k.hy }); if (k.lamp) k.lamp.uit = stuk; };
  const dorp = stuk => { w.kapot.forEach(k => { k.puin = k.puin || { c: k.ding.c, x: k.ding.x, y: k.ding.y }; breek(k, stuk); }); w.daken.forEach(d => { d.weg = !stuk; }); w.posters.forEach(d => { d.weg = true; }); };
  const lampen = uit => w.lampen.forEach(l => { if (!w.kapot.some(k => k.lamp === l) || feest) l.uit = uit; });

  // slingers met lampjes boven het plein
  const bol = [], lijn = (a, b, n, hang) => { for (let i = 0; i <= n; i++) { const u = i / n; bol.push([a[0] + (b[0] - a[0]) * u | 0, a[1] + (b[1] - a[1]) * u + Math.sin(u * Math.PI) * hang | 0]); } };
  lijn([505, 318], [616, 318], 14, 16); lijn([505, 318], [502, 436], 12, 0); lijn([616, 318], [620, 434], 12, 0); lijn([502, 436], [620, 434], 14, 14);
  const feestlicht = [[530, 350], [590, 350], [508, 400], [614, 400], [560, 446]].map(([x, y]) => ({ x, y, r: 74 }));
  const stof = (x, y, n, kl) => { for (let i = 0; i < n; i++) los.push({ kl: kl[i % kl.length], x, y: y - 6, vx: (R(i, x, t) - .5) * 150, vy: -40 - R(i, y, t) * 110, g: 260, t: 0, s: 2 + (i & 1), leef: .9 }); };
  const PUIN = ['#8a5a3c', '#c88a52', '#e0509c', '#ffbcd0'];

  // de namaak-Gloop: groter, donkerder, met een naad op zijn buik en twee laarzen eronder
  const pak = (() => { const maak = r => { const c = D.mk(57, 58), g = c.getContext('2d'); g.imageSmoothingEnabled = false; g.drawImage(D.gloop[r][0], 0, 0, 57, 51); g.globalCompositeOperation = 'source-atop'; g.fillStyle = 'rgba(60,0,70,.34)'; g.fillRect(0, 0, 57, 58); g.fillStyle = '#4a1050'; for (let y = 32; y < 46; y += 4) { g.fillRect(27, y, 5, 1); g.fillRect(29, y, 1, 4); } g.fillStyle = '#ff4a4a'; if (r === 'onder') { g.fillRect(20, 25, 4, 4); g.fillRect(34, 25, 4, 4); } g.globalCompositeOperation = 'source-over'; return c; }; return { onder: maak('onder'), boven: maak('boven'), rechts: maak('rechts') }; })();
  const nep = (g, cx, cy) => { const n = S.nep, X = Math.round(n.x) - cx, Y = Math.round(n.y) - cy, h = Math.round(n.hop || 0), p = Math.floor(n.f || 0) & 1; g.fillStyle = 'rgba(27,20,60,.4)'; g.fillRect(X - 22, Y - 3, 44, 5); g.save(); g.translate(X, 0); if (n.links) g.scale(-1, 1); g.drawImage(pak[n.r], -28, Y - 58 - h); g.restore(); for (const [x, q] of [[-11, p], [4, 1 - p]]) { g.fillStyle = '#1c0d22'; g.fillRect(X + x - 1, Y - 9 - h - q * 2, 10, 10); g.fillStyle = '#6a4632'; g.fillRect(X + x, Y - 8 - h - q * 2, 7, 7); g.fillStyle = '#a87450'; g.fillRect(X + x, Y - 8 - h - q * 2, 2, 5); } };

  const start = klaar => { na = klaar; t = 0; donker = 1; doof = 0; zoom = 1; schud = 0; los = []; tocht = []; noot = 0; muziekT = 0; feest = true; dans = true; vlekken = []; S.nep = null; S.fase = 'film'; S.ballon = []; S.rook = []; S.tijd = 1212; dorp(false); w.lampen.push(...feestlicht); w.lampen.forEach(l => { l.uit = false; });
    Object.assign(ik, { weg: false, hop: 0, hoed: null, links: false, r: 'onder', x: 560, y: 444, route: null }); Object.assign(hond, { weg: false, x: 588, y: 452, links: true, hop: 0, route: null, loopt: false });
    const zet = (id, x, y, r, links) => Object.assign(wie[id], { x, y, r, links: !!links, binnen: false, loopt: false, route: null, hop: 0, rent: false, hoed: wie[id].eigen });
    zet('bol', 520, 434, 'rechts'); zet('truus', 604, 436, 'rechts', 1); zet('kaat', 532, 462, 'rechts'); zet('mina', 584, 470, 'boven'); zet('prul', 636, 410, 'rechts', 1); zet('sjaan', 494, 456, 'rechts');
    cam = [560, 416, 560, 406, 6]; tekst(''); $('briefje').hidden = true; $('film').hidden = false; stappen = [...PLAN]; };

  const schrik = () => { for (const [id, s] of [['bol', 'GLOOP?!'], ['kaat', 'Aaaah!'], ['mina', 'Rennen!']]) roep(wie[id], s, 1.6); S.mensen.forEach(m => { m.rent = true; m.route = null; }); klank.gil(); setTimeout(() => S.fase === 'film' && klank.gil(), 260); };
  const klap = (k, x, y) => { if (k !== null) breek(w.kapot[k], true); stof(x, y, 16, PUIN); schud = .4; klank.klop(); ruis(.3, .16, 500, 90); };
  // waar het monster langs stampt, en wat het raakt
  const ROUTE = [[610, 372, () => klap(1, 616, 350)], [640, 420, () => klap(0, 652, 420)], [560, 470, null], [512, 462, () => klap(2, 502, 460)], [548, 372, () => { w.daken[1].weg = false; stof(588, 240, 18, PUIN); klap(3, 600, 360); }], [440, 372, () => { w.daken[0].weg = false; klap(null, 347, 282); }], [520, 440, null], [690, 384, () => { w.daken[2].weg = false; w.daken[3].weg = false; klap(null, 778, 288); }], [560, 500, null]];
  const zonderFeest = () => { feest = false; w.lampen.splice(0, w.lampen.length, ...w.lampen.filter(l => !feestlicht.includes(l))); };

  const PLAN = [
    [.5, () => tekst(D.INTRO.thuis)], [1.2, () => roep(wie.mina, '♥', 1.8)], [2.4, () => roep(wie.bol, 'Taart, Gloop?', 2)],
    [3.4, () => tekst(D.INTRO.leuk)], [3.9, () => roep(wie.kaat, '♥', 1.6)], [4.6, () => roep(wie.truus, '♥', 1.4)],
    // het briefje
    [6, () => { tekst(D.INTRO.brief); dans = false; ik.hop = 0; S.mensen.forEach(m => { m.hop = 0; }); klank.pak(); $('briefje').textContent = D.INTRO.briefje; $('briefje').hidden = false; }],
    [9.6, () => { $('briefje').hidden = true; tekst(D.INTRO.weg); ik.route = hond.route = null; S.weg = true; roep(ik, 'Blub! Een verrassing!', 1.6); }],
    // het licht gaat uit
    [12.8, () => { S.weg = false; ik.weg = hond.weg = true; tekst(D.INTRO.wind); ruis(2.4, .3, 260, 1100); }],
    [14, () => lampen(true)], [14.3, () => { donker = .82; }],
    // de namaak-Gloop
    [15.4, () => { S.tijd = 1150; S.nep = { x: 560, y: 452, r: 'onder', f: 0, hop: 0 }; [['bol', 500, 446], ['kaat', 512, 474], ['truus', 622, 444], ['mina', 612, 474]].forEach(([id, x, y]) => Object.assign(wie[id], { x, y })); tekst(D.INTRO.nep); zoom = 2; cam = [560, 430, 560, 430, 1]; lampen(false); donker = 0; schud = .5; toon(90, 1.3, .14, 'sawtooth', 0, 50); S.mensen.forEach(m => kijk(m, 560 - m.x, 446 - m.y)); }],
    [17.7, () => { zoom = 1; cam = [560, 396, 560, 396, 1]; schrik(); }], [18.1, () => { zonderFeest(); tocht = ROUTE.map(q => [...q]); }],
    [22.6, () => { doof = 1; }],
    // de volgende ochtend komt de echte terug
    [23.4, () => { donker = 1; doof = 0; S.nep = null; tocht = []; tekst(D.INTRO.later, 1); toon(262, 1.6, .05, 'sine'); toon(392, 1.6, .04, 'sine', .3); }],
    [25, () => { tekst(D.INTRO.terug); vlekken = null; dorp(true); lampen(false); S.tijd = 540; doof = -1; cam = [600, 430, 580, 430, 3]; S.mensen.forEach(m => { Object.assign(m, { binnen: false, rent: false, route: null, loopt: false }); }); [['prul', 560, 444], ['bol', 530, 448], ['kaat', 508, 462], ['truus', 592, 440], ['mina', 616, 440], ['sjaan', 484, 448]].forEach(([id, x, y], i) => { Object.assign(wie[id], { x, y, r: i & 1 ? 'onder' : 'boven' }); }); Object.assign(ik, { weg: false, x: 740, y: 470, route: null, bloem: true }); Object.assign(hond, { weg: false, x: 764, y: 474, route: null }); S.heen = true; }],
    [27.6, () => { S.heen = false; ik.hop = 0; ik.loopt = hond.loopt = false; tekst(D.INTRO.jij); klank.fout(); S.mensen.forEach(m => kijk(m, ik.x - m.x, ik.y - m.y)); roep(wie.prul, 'JIJ!', 2); roep(wie.kaat, '!', 1.6); roep(wie.bol, '!', 1.8); ik.r = 'rechts'; ik.links = true; }],
    [29.8, () => { ik.r = 'onder'; ik.links = false; zoom = 2; cam = [ik.x, ik.y - 14, ik.x, ik.y - 14, 1]; ik.bloem = false; tekst(D.INTRO.niet); S.ballon = []; klank.feit(); }],
    [32.2, () => klaar()]];

  const deun = dt => { if ((muziekT -= dt) > 0) return; muziekT = .19; const l = [0, 4, 7, 4, 9, 7, 4, 7, 5, 9, 12, 9, 11, 7, 5, 2], b = 392; toon(b * 2 ** (l[noot % 16] / 12), .16, .045, 'triangle'); if (noot % 4 === 0) toon(b / 4 * 2 ** ([0, 0, 5, 7][(noot >> 2) % 4] / 12), .2, .07, 'triangle'); if (noot % 4 === 2) toon(b / 2, .06, .03, 'square'); noot++; };
  const stap = dt => { t += dt; ik.f += dt * 3; hond.f += dt * 6; while (stappen.length && t >= stappen[0][0]) { stappen.shift()[1](); if (S.fase !== 'film') return; }
    if (cam) { cam[5] = Math.min(1, (cam[5] || 0) + dt / cam[4]); const u = cam[5], q = u * u * (3 - 2 * u); S.cam = [cam[0] + (cam[2] - cam[0]) * q, cam[1] + (cam[3] - cam[1]) * q]; }
    schud = Math.max(0, schud - dt); if (schud) S.cam = [S.cam[0] + Math.sin(t * 70) * schud * 8, S.cam[1] + Math.cos(t * 83) * schud * 6];
    if (t < 12.4) { deun(dt); donker = Math.max(0, 1 - t / .9); if (R(t * 50 | 0, 1) < .5) los.push({ kl: ['#ffd860', '#ff80b4', '#8fd4d8', '#a4dc78'][t * 50 % 4 | 0], x: 480 + R(t * 50 | 0, 2) * 160, y: 330, vx: 6, vy: 34, t: 0, s: 2, leef: 3 }); }
    if (dans) { S.mensen.forEach((m, i) => { m.hop = m.id === 'prul' ? 0 : Math.abs(Math.sin(t * 4.1 + i)) * (m.id === 'mina' ? 7 : 3); }); ik.hop = Math.abs(Math.sin(t * 4.1)) * 9; hond.hop = Math.abs(Math.sin(t * 6)) * 4; ik.r = 'onder'; }
    if (t > 13.2 && t < 14) lampen(R(t * 14 | 0, 6) > .5);
    if (doof) donker = Math.max(0, Math.min(1, donker + doof * dt / .8));
    if (S.weg) { loopNaar(ik, 900, 440, 118, dt); ik.hop = Math.abs(Math.sin(t * 9)) * 5; loopNaar(hond, 880, 444, 108, dt); }
    if (S.heen) { loopNaar(ik, 648, 466, 64, dt); ik.hop = ik.loopt ? Math.abs(Math.sin(t * 8)) * 4 : 0; loopNaar(hond, 672, 472, 60, dt); }
    S.mensen.forEach(m => { if (m.rent && !m.binnen && loopNaar(m, m.huis[0], m.huis[1], 96, dt)) m.binnen = true; });
    if (tocht.length && S.nep) { const n = S.nep, [x, y, f] = tocht[0], a = x - n.x, b = y - n.y, l = Math.hypot(a, b), s = 235 * dt; n.f += dt * 14; n.hop = Math.abs(Math.sin(t * 8.5)) * 12; if (l <= s) { n.x = x; n.y = y; if (f) f(); tocht.shift(); } else { n.x += a / l * s; n.y += b / l * s; kijk(n, a, b); } vlekken.push([n.x | 0, n.y | 0]); }
    los = los.filter(q => { q.t += dt; q.x += q.vx * dt; q.y += q.vy * dt; if (q.g) q.vy += q.g * dt; return q.t < (q.leef || 3.5); }); };
  // het schone dorp, met smurrie waar het monster geweest is
  const grond = (g, cx, cy) => { if (!vlekken) return g.drawImage(w.grond, -cx, -cy); g.drawImage(w.schoon, -cx, -cy); for (const [x, y] of vlekken) g.drawImage(w.grond, x - 22, y - 14, 44, 24, x - 22 - cx, y - 14 - cy, 44, 24); };
  const teken = (g, cx, cy) => {
    if (feest) bol.forEach(([x, y], i) => { const X = x - cx, Y = y - cy; g.fillStyle = '#4a2c38'; g.fillRect(X - 4, Y - 1, 9, 1); g.fillStyle = ['#ffd860', '#ff80b4', '#8fd4d8', '#a4dc78'][i % 4]; if (i % 2) { g.fillRect(X - 2, Y, 5, 2); g.fillRect(X - 1, Y + 2, 3, 2); g.fillRect(X, Y + 4, 1, 1); } else { g.fillRect(X - 1, Y, 3, 4); g.fillStyle = '#fff6d8'; g.fillRect(X, Y + 1, 1, 1); } });
    if (ik.bloem && !ik.weg) [-9, 5].forEach(x => g.drawImage(D.SPUL.bloem.c, Math.round(ik.x) + x - cx, Math.round(ik.y - 34 - ik.hop) - cy));
    for (const q of los) { g.fillStyle = q.kl; g.fillRect(q.x - cx | 0, q.y - cy | 0, q.s, q.s); } };
  // inzoomen en donker worden, over het hele beeld
  const slot = (g, cv) => { if (zoom === 2) g.drawImage(cv, W / 4, H / 4, W / 2, H / 2, 0, 0, W, H); if (donker > 0) { g.globalAlpha = donker; g.fillStyle = '#0d0814'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; } };
  const klaar = () => { if (S.fase !== 'film') return; stappen = []; dans = false; dorp(true); zonderFeest(); lampen(false); S.nep = null; S.weg = S.heen = false; ik.bloem = false; S.mensen.forEach(m => Object.assign(m, { hop: 0, rent: false, route: null })); hond.hop = 0; hond.route = ik.route = null; S.ballon = []; S.cam = null; $('film').hidden = true; $('briefje').hidden = true; na(); };
  $('film').onclick = klaar;
  D.film = { start, stap, grond, teken, slot, nep, klaar, get t() { return t; } };
})();
