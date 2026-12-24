// De intro van een halve minuut: feest, wind, monster, puin, een maand later. Speelt in het echte dorp.
(() => {
  const S = D.S, w = D.wereld, { ik, loopNaar, kijk, roep, toon, klank, ruis } = D.spel, $ = id => document.getElementById(id), W = D.W, H = D.H, R = D.hash;
  const wie = Object.fromEntries(S.mensen.map(m => [m.id, m]));
  let t = 0, na = null, stappen = [], donker = 1, schud = 0, zoom = 1, vlekken = null, feest = false, ogen = false, los = [], hoogZichtbaar = false, muziekT = 0, noot = 0, tocht = [], cam = null;
  const tekst = (s, midden) => { $('filmtekst').textContent = s || ''; $('filmtekst').className = midden ? 'midden' : ''; };

  // het dorp heel of kapot zetten, steeds dezelfde dingen
  const breek = (k, stuk) => { Object.assign(k.ding, stuk ? k.puin : { c: k.heel, x: k.hx, y: k.hy }); if (k.lamp) k.lamp.uit = stuk; };
  const dorp = stuk => { w.kapot.forEach(k => { k.puin = k.puin || { c: k.ding.c, x: k.ding.x, y: k.ding.y }; breek(k, stuk); }); w.daken.forEach(d => { d.weg = !stuk; }); w.posters.forEach(d => { d.weg = !stuk; }); w.kuilen.forEach(d => { d.weg = stuk; }); };
  const lampen = uit => w.lampen.forEach(l => { if (!w.kapot.some(k => k.lamp === l)) l.uit = uit; else if (feest) l.uit = uit; });

  // slingers met lampjes boven het plein
  const palen = [[505, 316], [560, 352], [616, 316]], bol = [];
  const lijn = (a, b, n, hang) => { for (let i = 0; i <= n; i++) { const u = i / n; bol.push([a[0] + (b[0] - a[0]) * u | 0, a[1] + (b[1] - a[1]) * u + Math.sin(u * Math.PI) * hang | 0]); } };
  lijn([505, 318], [616, 318], 14, 16); lijn([505, 318], [502, 436], 12, 0); lijn([616, 318], [620, 434], 12, 0); lijn([502, 436], [620, 434], 14, 14);
  const feestlicht = [[530, 350], [590, 350], [508, 400], [614, 400], [560, 446]].map(([x, y]) => ({ x, y, r: 74 }));

  const vlieg = (c, x, y, vx, vy) => los.push({ c, x, y, vx, vy, t: 0 });
  const stof = (x, y, n, kl) => { for (let i = 0; i < n; i++) los.push({ kl: kl[i % kl.length], x, y: y - 6, vx: (R(i, x, t) - .5) * 150, vy: -40 - R(i, y, t) * 110, g: 260, t: 0, s: 2 + (i & 1), leef: .9 }); };
  const PUIN = ['#8a5a3c', '#c88a52', '#e0509c', '#ffbcd0'];

  const start = klaar => { na = klaar; t = 0; donker = 1; zoom = 1; schud = 0; los = []; ogen = false; tocht = []; noot = 0; muziekT = 0; feest = true; vlekken = []; hoogZichtbaar = true; S.fase = 'film'; S.ballon = []; S.rook = []; S.tijd = 1212; S.pauzeDag = S.dag; dorp(false); w.lampen.push(...feestlicht); w.lampen.forEach(l => { if (!l.koel) l.uit = false; });
    Object.assign(ik, { weg: true, hop: 0, hoed: null, links: false, r: 'onder', x: 560, y: 436 });
    // de burgemeester staat achter de mensen: je ziet alleen zijn hoed. Prul staat zonder hoed aan de kant.
    const zet = (id, x, y, r, links) => Object.assign(wie[id], { x, y, r, links: !!links, binnen: false, loopt: false, route: null, hop: 0, hoed: wie[id].eigen });
    zet('bol', 551, 452, 'boven'); zet('truus', 569, 453, 'boven'); zet('kaat', 532, 442, 'rechts'); zet('mina', 594, 446, 'rechts', 1); zet('prul', 636, 408, 'rechts', 1); wie.prul.hoed = null; wie.moes.binnen = true;
    cam = [560, 420, 560, 396, 7]; tekst(''); $('film').hidden = false; stappen = [...PLAN]; };

  const schrik = () => { for (const [id, s] of [['bol', 'MONSTER!'], ['kaat', 'Aaaah!'], ['mina', 'Oh!']]) roep(wie[id], s, 1.6); S.mensen.forEach(m => { m.rent = m.id !== 'moes'; m.route = null; }); klank.gil(); setTimeout(() => S.fase === 'film' && klank.gil(), 260); };
  const klap = (k, x, y) => { if (k !== null) breek(w.kapot[k], true); stof(x, y, 16, PUIN); schud = .4; klank.klop(); ruis(.3, .16, 500, 90); };
  // waar het monster langs stuitert, en wat het raakt
  const ROUTE = [[610, 372, () => klap(1, 616, 350)], [640, 420, () => klap(0, 652, 420)], [560, 470, null], [512, 462, () => klap(2, 502, 460)], [548, 372, () => { w.daken[1].weg = false; stof(588, 240, 18, PUIN); klap(3, 600, 360); }], [440, 372, () => { w.daken[0].weg = false; klap(null, 347, 282); }], [520, 440, null], [690, 384, () => { w.daken[2].weg = false; w.daken[3].weg = false; klap(null, 778, 288); }], [560, 480, null], [560, 590, null]];

  const PLAN = [
    [.4, () => tekst(D.INTRO.feest)],
    [1.6, () => roep(wie.mina, '♥', 1.6)], [3.2, () => roep(wie.bol, 'Taart!', 1.8)], [5, () => roep(wie.kaat, '♥', 1.4)],
    // wind
    [6.6, () => { tekst(D.INTRO.wind); ruis(3.4, .3, 260, 1100); }],
    [7.6, () => { S.mensen.forEach((m, i) => { if (m.hoed && !m.binnen) { vlieg(D.hoeden[m.hoed], m.x, m.y - 32, 120 + i * 22, -70 - i * 9); m.hoed = null; } }); }],
    [7.9, () => { vlieg(D.hoeden.hoog, 560, 402, 150, -84); hoogZichtbaar = false; }],
    [8.5, () => lampen(true)], [8.9, () => { donker = .82; }],
    // monster
    [9.9, () => { ik.weg = false; ik.r = 'onder'; tekst(D.INTRO.monster); zoom = 2; cam = [560, 424, 560, 424, 1]; lampen(false); donker = 0; schud = .5; toon(90, 1.1, .14, 'sawtooth', 0, 50); S.mensen.forEach(m => { if (!m.binnen) kijk(m, 560 - m.x, 436 - m.y); }); }],
    [11.5, () => { zoom = 1; cam = [560, 396, 560, 396, 1]; schrik(); }],
    [12, () => { feest = false; w.lampen.splice(0, w.lampen.length, ...w.lampen.filter(l => !feestlicht.includes(l))); tocht = ROUTE.map(q => [...q]); }],
    // stil
    [17.6, () => { tekst(D.INTRO.stil); vlekken = null; dorp(true); ik.weg = true; S.mensen.forEach(m => { m.binnen = true; m.rent = false; }); cam = [560, 396, 600, 384, 3.4]; S.tijd = 1330; }],
    [20.2, () => { donker = 0; doof = 1; }],
    [21, () => { donker = 1; doof = 0; tekst(D.INTRO.later, 1); toon(262, 1.6, .05, 'sine'); toon(392, 1.6, .04, 'sine', .3); }],
    // een maand later
    [22.9, () => { tekst(''); S.tijd = 540; zoom = 2; cam = [560, 700, 560, 700, 1]; doof = -1; ogen = true; Object.assign(ik, { x: 560, y: 758, r: 'onder', hop: 0 }); }],
    [24.4, () => { ogen = false; ik.weg = false; ik.spring = 0; klank.pak(); tekst(D.INTRO.wakker); }],
    [25.4, () => { ik.r = 'rechts'; }], [26.2, () => { ik.r = 'onder'; }],
    [27.6, () => { zoom = 1; tekst(D.INTRO.doel); cam = [560, 560, 560, 392, 3]; klank.feit(); }],
    [29.7, () => tekst(D.INTRO.raadsel)],
    [31.6, () => { doof = 1; }], [32.4, () => klaar()]];
  let doof = 0;

  const deun = dt => { if ((muziekT -= dt) > 0) return; muziekT = .19; const l = [0, 4, 7, 4, 9, 7, 4, 7, 5, 9, 12, 9, 11, 7, 5, 2], b = 392; toon(b * 2 ** (l[noot % 16] / 12), .16, .045, 'triangle'); if (noot % 4 === 0) toon(b / 4 * 2 ** ([0, 0, 5, 7][(noot >> 2) % 4] / 12), .2, .07, 'triangle'); if (noot % 4 === 2) toon(b / 2, .06, .03, 'square'); noot++; };
  const stap = dt => { t += dt; while (stappen.length && t >= stappen[0][0]) { stappen.shift()[1](); if (S.fase !== 'film') return; }
    if (cam) { cam[5] = Math.min(1, (cam[5] || 0) + dt / cam[4]); const u = cam[5], q = u * u * (3 - 2 * u); S.cam = [cam[0] + (cam[2] - cam[0]) * q, cam[1] + (cam[3] - cam[1]) * q]; }
    schud = Math.max(0, schud - dt); if (schud) S.cam = [S.cam[0] + Math.sin(t * 70) * schud * 8, S.cam[1] + Math.cos(t * 83) * schud * 6];
    if (t < 6.6) { deun(dt); donker = Math.max(0, 1 - t / .9); S.mensen.forEach((m, i) => { m.hop = m.id === 'prul' ? 0 : Math.abs(Math.sin(t * 4.1 + i)) * (m.id === 'mina' ? 7 : 3); }); if (R(t * 50 | 0, 1) < .5) los.push({ kl: ['#ffd860', '#ff80b4', '#8fd4d8', '#a4dc78'][t * 50 % 4 | 0], x: 480 + R(t * 50 | 0, 2) * 160, y: 330, vx: 6, vy: 34, t: 0, s: 2, leef: 3 }); } else if (t < 9.9) { S.mensen.forEach(m => { m.hop = 0; }); if (R(t * 60 | 0, 3) < .8) los.push({ kl: R(t * 60 | 0, 4) > .5 ? '#a4dc78' : '#ffb8d2', x: 330, y: 260 + R(t * 60 | 0, 5) * 260, vx: 330, vy: 10, t: 0, s: 2, leef: 1.8 }); if (t > 8 && t < 8.9) lampen(R(t * 14 | 0, 6) > .5); }
    if (doof) donker = Math.max(0, Math.min(1, donker + doof * dt / .8));
    S.mensen.forEach(m => { if (m.rent && !m.binnen && loopNaar(m, m.huis[0], m.huis[1], 96, dt)) m.binnen = true; });
    if (tocht.length) { const [x, y, f] = tocht[0], a = x - ik.x, b = y - ik.y, l = Math.hypot(a, b), s = 235 * dt; ik.f += dt * 14; ik.hop = Math.abs(Math.sin(t * 8.5)) * 15; if (l <= s) { ik.x = x; ik.y = y; if (f) f(); tocht.shift(); if (!tocht.length) { ik.weg = true; ik.hop = 0; } } else { ik.x += a / l * s; ik.y += b / l * s; kijk(ik, a, b); } vlekken.push([ik.x | 0, ik.y | 0]); }
    if (ik.spring !== undefined) { ik.spring += dt; ik.y = 758 + Math.min(1, ik.spring / .5) * 12; ik.hop = ik.spring < .5 ? Math.sin(ik.spring / .5 * Math.PI) * 12 : 0; }
    los = los.filter(q => { q.t += dt; q.x += q.vx * dt; q.y += q.vy * dt; if (q.g) q.vy += q.g * dt; return q.t < (q.leef || 3.5); }); };
  // het schone dorp, met slijm waar het monster geweest is
  const grond = (g, cx, cy) => { if (!vlekken) return g.drawImage(w.grond, -cx, -cy); g.drawImage(w.schoon, -cx, -cy); for (const [x, y] of vlekken) g.drawImage(w.grond, x - 22, y - 14, 44, 24, x - 22 - cx, y - 14 - cy, 44, 24); };
  const teken = (g, cx, cy) => {
    if (hoogZichtbaar) { const c = D.hoeden.hoog, x = 548 - cx, y = 401 - cy - Math.round(Math.abs(Math.sin(t * 2)) * 1.5); g.drawImage(c, x, y); }
    if (feest) { const wind = t > 6.6 ? Math.sin(t * 16) * Math.min(5, (t - 6.6) * 4) : 0; bol.forEach(([x, y], i) => { const X = x - cx + Math.round(wind * Math.sin(i)), Y = y - cy; g.fillStyle = '#4a2c38'; g.fillRect(X - 4, Y - 1, 9, 1); g.fillStyle = ['#ffd860', '#ff80b4', '#8fd4d8', '#a4dc78'][i % 4]; if (i % 2) { g.fillRect(X - 2, Y, 5, 2); g.fillRect(X - 1, Y + 2, 3, 2); g.fillRect(X, Y + 4, 1, 1); } else { g.fillRect(X - 1, Y, 3, 4); g.fillStyle = '#fff6d8'; g.fillRect(X, Y + 1, 1, 1); } }); }
    for (const q of los) { const X = q.x - cx, Y = q.y - cy; if (q.c) { g.save(); g.translate(X | 0, Y | 0); g.rotate((q.t * 5 | 0) * Math.PI / 2); g.drawImage(q.c, -12, -8); g.restore(); } else { g.fillStyle = q.kl; g.fillRect(X | 0, Y | 0, q.s, q.s); } }
    if (ogen && (t < 23.5 || t > 23.7)) { const o = Math.min(5, Math.max(1, (t - 23.1) * 8)) | 0; g.fillStyle = '#fffdf0'; g.fillRect(551 - cx, 742 - cy - (o >> 1), 6, o); g.fillRect(562 - cx, 742 - cy - (o >> 1), 6, o); if (o > 3) { g.fillStyle = '#1c2440'; g.fillRect(553 - cx, 741 - cy, 3, 3); g.fillRect(564 - cx, 741 - cy, 3, 3); } } };
  // inzoomen en donker worden, over het hele beeld
  const slot = (g, cv) => { if (zoom === 2) { const mx = W / 4, my = zoom && S.tijd === 540 ? H / 2 : H / 4; g.drawImage(cv, mx, my, W / 2, H / 2, 0, 0, W, H); } if (donker > 0) { g.globalAlpha = donker; g.fillStyle = '#0d0814'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; } };
  const klaar = () => { if (S.fase !== 'film') return; stappen = []; feest = false; hoogZichtbaar = false; dorp(true); w.lampen.splice(0, w.lampen.length, ...w.lampen.filter(l => !feestlicht.includes(l))); lampen(false); S.mensen.forEach(m => { Object.assign(m, { hop: 0, rent: false, route: null, binnen: false, hoed: m.eigen, x: m.huis[0], y: m.huis[1] }); }); delete ik.spring; Object.assign(ik, { weg: false, hop: 0 }); S.ballon = []; S.cam = null; $('film').hidden = true; na(); };
  $('film').onclick = klaar;
  D.film = { start, stap, grond, teken, slot, klaar, get t() { return t; } };
})();
