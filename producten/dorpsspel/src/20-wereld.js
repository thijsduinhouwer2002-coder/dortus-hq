// Het dorp: grond, water, huizen en spullen op hun plek. Eén keer getekend, daarna alleen gekopieerd.
D.wereld = (() => {
  const W = D.WW, V = D.DORP, H = D.WH, T = D.T, n = D.fbm, R = D.hash, K = D.kleur;
  const paden = [
    [[560, 400], [560, 304]], [[560, 400], [470, 372], [378, 340]], [[560, 400], [655, 378], [740, 344]],
    [[385, 356], [300, 402], [205, 446]], [[745, 356], [840, 402], [930, 428]], [[560, 420], [572, 500], [545, 570], [560, 668]],
    [[560, 560], [450, 590], [300, 575], [205, 452]], [[570, 520], [650, 505], [700, 512]], [[930, 430], [1010, 470], [1112, 472]], [[1216, 472], [1320, 455], [1420, 400], [1500, 330], [1640, 290], [1745, 210]], [[1400, 415], [1470, 520], [1600, 600]], [[1470, 520], [1350, 620]], [[505, 575], [492, 690], [560, 742]]];
  const segd = (px, py, a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], t = Math.max(0, Math.min(1, ((px - a[0]) * dx + (py - a[1]) * dy) / (dx * dx + dy * dy))); return Math.hypot(px - a[0] - t * dx, py - a[1] - t * dy); };
  const padAf = (x, y) => { let m = 1e9; for (const p of paden) for (let i = 1; i < p.length; i++) { const d = segd(x, y, p[i - 1], p[i]); if (d < m) m = d; } return m; };
  const plein = (x, y) => Math.hypot((x - 560) / 96, (y - 402) / 56);
  const rivier = (x, y) => Math.abs(x - 1164 - Math.sin(y / 85) * 16) / 36 + (n(x / 30, y / 30, 33) - .5) * .3;
  const vijver = (x, y) => Math.min(x > 1060 ? rivier(x, y) : 9, x > 1300 ? Math.hypot((x - 1330) / 62, (y - 660) / 34) + (n(x / 30, y / 30, 34) - .5) * .3 : 9, x < 1000 ? plas(x, y) : 9);
  const plas = (x, y) => Math.hypot((x - 790) / 92, (y - 535) / 50) + (n(x / 40, y / 40, 31) - .5) * .34;
  const velden = [[318, 452, 128, 84], [840, 592, 112, 68]];
  const inVeld = (x, y) => velden.some(v => x >= v[0] && x < v[0] + v[2] && y >= v[1] && y < v[1] + v[3]);
  const dingen = [], bots = [], lampen = [], schaduw = D.mk(W, H), sg = schaduw.getContext('2d');
  const muurtje = (x, y, w, h) => bots.push([x, y, w, h]);

  // silhouet van een tekening plat op de grond leggen
  const werp = (c, x, y, ox, oy, laag = .42) => { const s = D.mk(c.width, c.height), g = s.getContext('2d'); g.drawImage(c, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = '#000'; g.fillRect(0, 0, s.width, s.height); sg.save(); sg.transform(1, 0, -.62, laag, x, y); sg.drawImage(s, -ox, -oy); sg.restore(); };
  const zet = (c, x, y, o = {}) => { const ox = o.ox ?? c.width >> 1, oy = o.oy ?? c.height - 2; const ding = { c, x: x - ox, y: y - oy, voet: o.voet ?? y, wieg: o.wieg || 0 }; dingen.push(ding); if (o.schaduw !== false) werp(c, x, y - 1, ox, oy, o.laag); if (o.b) muurtje(x - o.b[0] / 2, y - o.b[1], o.b[0], o.b[1]); return ding; };
  const daken = [], posters = [];
  // spullen die Gloop gesloopt heeft: beginnen als hoop, de smid maakt ze heel
  const kapot = [], sloop = (ding, naam, x, y, lamp) => { const heel = ding.c, stuk = lamp ? T.om(heel) : T.stuk(heel, kapot.length + 3), hx = ding.x, hy = ding.y; Object.assign(ding, lamp ? { c: stuk, x: x - 21, y: y - 13 } : { c: stuk, x: ding.x - 6 }); kapot.push({ naam, x, y, ding, heel, hx, hy, lamp, gemaakt: false }); };
  const huis = (x, y, o) => { const h = T.huis(o); dingen.push({ c: h.c, x: x - h.ox, y: y - h.oy, voet: y, huis: 1 });
    const d = o.dak + o.muur; sg.fillStyle = '#000'; sg.beginPath(); const r = x + h.w / 2; sg.moveTo(r - 4, y); sg.lineTo(r + 30, y - 12); sg.lineTo(r + 34, y - d * .62); sg.lineTo(r, y - d * .7); sg.fill(); sg.fillRect(x - h.w / 2, y, h.w - 2, 3);
    muurtje(x - h.w / 2, y - 40, h.w, 42); h.lichten.forEach(l => lampen.push({ x: x + l[0], y: y + l[1], r: 34, raam: 1 })); if (h.rook) D.rook.push([x + h.rook[0], y + h.rook[1]]); return h; };
  D.rook = [];

  const pB = { b: '#8f5a34', d: '#c07a3a', l: '#f0bd6a', w: '#fff0c0' };
  const brood = { p: pB, t: ['...........', '...bbbbb...', '..blllllb..', '.bdlwdlwdb.', '.bddddddddb', '..bbbbbbbb.'] };
  const pH = { g: '#5d6480', l: '#a3abb5', b: '#6b4038' };
  const hamer = { p: pH, t: ['..lllllll..', '..ggggggg..', '..ggggggg..', '.....b.....', '.....b.....', '.....b.....', '.....b.....'] };
  huis(560, 300, { w: 118, dak: 54, muur: 40, topgevel: 59, ramen: [12, 92], kap: ['#3f2f62', '#5a4585', '#7a62a6', '#a48cc6'], deur: '#a8434a', schoorsteen: 88, seed: 3, gevel: ['#cbb9a4', '#ead9bd', '#fbeed2'] });
  huis(385, 334, { w: 96, dak: 46, muur: 36, ramen: [9, 72], deurX: 40, schoorsteen: 14, seed: 5, bord: brood });
  huis(745, 338, { w: 102, dak: 44, muur: 36, steen: 1, ramen: [10, 78], deurX: 46, schoorsteen: 72, seed: 8, bord: hamer, kap: ['#2f3f5c', '#43587a', '#5f7a98', '#88a4b8'], gevel: ['#8f8d9c', '#aaa8b0', '#cdcac8'], deur: '#7d4c40' });
  huis(200, 430, { w: 82, dak: 44, muur: 34, ramen: [8, 60], deurX: 41, schoorsteen: 58, seed: 11, klimop: 1, kap: ['#2c5a55', '#3d7a68', '#5a9b7c', '#8cc096'], deur: '#c47a30' });
  huis(930, 412, { w: 84, dak: 46, muur: 34, topgevel: 42, ramen: [6, 64], seed: 14, klimop: -1, kap: ['#8a4a2c', '#b86a34', '#dc9244', '#f4bd68'], deur: '#4c6f9a' });
  huis(560, 652, { w: 90, dak: 44, muur: 34, ramen: [9, 67], deurX: 45, schoorsteen: 12, seed: 17, kap: ['#6d3563', '#96477a', '#bd648f', '#e08fa8'], deur: '#3f7d6a' });

  zet(T.put(), 560, 412, { oy: 50, b: [40, 20] });
  zet(T.kraam('#e2553f'), 468, 428, { b: [56, 16] }); sloop(zet(T.kraam('#4c8fb0'), 652, 432, { b: [56, 16] }), 'de kraam', 652, 432);
  [[505, 350], [616, 350], [502, 468], [620, 466], [300, 420], [838, 418], [470, 590], [590, 690]].forEach(([x, y], i) => { const d = zet(T.lantaarn(), x, y, { b: [6, 5] }), l = { x, y: y - 32, r: 62 }; lampen.push(l); if (i === 1 || i === 2) { l.uit = true; sloop(d, 'de lantaarn', x, y, l); } });
  const los = (f, l, b) => l.forEach(([x, y], i) => zet(f(i), x, y, { b }));
  los(() => T.ton(), [[328, 342], [343, 348], [803, 344], [330, 330], [984, 420]], [12, 7]);
  los(i => T.krat(i % 3), [[454, 344], [500, 432], [436, 434], [684, 436], [624, 306], [264, 470]], [14, 8]);
  los(() => T.bank(), [[520, 366]], [30, 8]); sloop(zet(T.bank(), 600, 366, { b: [30, 8] }), 'het bankje', 600, 366);
  zet(T.hol(), 560, 752, { b: [44, 16] }); zet(T.prikbord(), 520, 318, { b: [24, 6] }); zet(T.oven(), 428, 330, { b: [26, 10] }); zet(T.aambeeld(), 690, 356, { b: [18, 8] });
  zet(T.was(), 130, 470, { b: [58, 4] }); zet(T.was(), 648, 672, { b: [58, 4] }); los(() => T.brievenbus(), [[246, 440], [886, 420], [512, 660]], [6, 4]);
  los(() => T.hooi(), [[300, 520], [292, 536]], [22, 10]); los(() => T.stronk(), [[1000, 560], [90, 560], [430, 700]], [16, 8]);
  // akkers met hek
  velden.forEach((v, q) => { for (let y = 0; y < v[3] - 8; y += 15) for (let x = 0; x < v[2] - 8; x += 16) { const s = q ? 2 - (y / 15 | 0) % 3 : (y / 15 | 0) % 3; zet(T.gewas(s, x + y), v[0] + x + 11, v[1] + y + 15, { schaduw: true, wieg: 1 }).kool = s === 0 && q === 0; }
    for (let x = 0; x < v[2] + 12; x += 16) { zet(T.hek(), v[0] + x + 2, v[1] - 2, { b: [16, 5] }); if (x < 32 || x > 64) zet(T.hek(), v[0] + x + 2, v[1] + v[3] + 12, { b: [16, 5] }); } });

  // bos rondom en losse bomen
  const vrij = (x, y, r) => !(Math.abs(x - 560) < 78 && y > 690) && padAf(x, y) > r + 14 && plein(x, y) > 1.25 && vijver(x, y) > 1.35 && !velden.some(v => x > v[0] - 26 && x < v[0] + v[2] + 30 && y > v[1] - 14 && y < v[1] + v[3] + 62) && !bots.some(b => x > b[0] - 32 && x < b[0] + b[2] + 32 && y > b[1] - 2 && y < b[1] + b[3] + 72 && b[2] > 60) && !bots.some(b => Math.abs(x - b[0] - b[2] / 2) < 24 && Math.abs(y - b[1]) < 18);
  const bomen = [];
  for (let i = 0; i < 2600; i++) { const x = R(i, 1, 40) * V, y = 40 + R(i, 2, 40) * (H - 20), rnd = Math.min(x, V - x, (y - 30) * 1.1, H - y + 30); const kans = rnd < 95 ? 1 : n(x / 90, y / 90, 50) > .6 ? .5 : .035; if (R(i, 3, 40) > kans || !vrij(x, y, 12)) continue; const min = rnd < 95 ? 27 : 38; if (bomen.some(b => Math.hypot(b[0] - x, (b[1] - y) * 1.5) < min)) continue; bomen.push([x | 0, y | 0]); }
  // het Fluisterbos aan de overkant
  for (let i = 0; i < 1500; i++) { const x = 1215 + R(i, 1, 140) * (W - 1215), y = 40 + R(i, 2, 140) * (H - 20), rnd = Math.min(W - x, (y - 30) * 1.1, H - y + 30); if (R(i, 3, 140) > (rnd < 80 ? 1 : .55) || !vrij(x, y, 16) || Math.hypot(x - 1500, (y - 330) * 1.3) < 88 || Math.hypot(x - 1600, y - 590) < 74 || Math.hypot(x - 1745, y - 190) < 60) continue; if (bomen.some(b => Math.hypot(b[0] - x, (b[1] - y) * 1.5) < (rnd < 80 ? 27 : 34))) continue; bomen.push([x | 0, y | 0]); }
  const soort = [0, 1, 2, 3].map(i => T.boom(i + 1)), den = [0, 1, 2].map(i => T.den(i)), roze = [T.boom(7, D.ROZE), T.boom(8, D.ROZE)], goud = [T.boom(9, D.GOUD)];
  bomen.push([476, 342], [640, 332]); bomen.forEach(([x, y], i) => { const q = R(i, 5, 41), bn = i >= bomen.length - 2 || (q > .9 && x < 1200); const c = bn ? roze[i & 1] : q > .85 && x < 1200 ? goud[0] : (n(x / 120, y / 120, 60) > (x > 1200 ? .4 : .52) ? den[i % 3] : soort[i % 4]); zet(c, x, y, { oy: c.height - 5, b: [12, 8], wieg: 1, laag: .4 }); });
  for (let i = 0; i < 700; i++) { const x = R(i, 1, 42) * V | 0, y = R(i, 2, 42) * H | 0; if (!vrij(x, y, 2) || bomen.some(b => Math.hypot(b[0] - x, b[1] - y) < 20) || R(i, 3, 42) > .14) continue; const q = R(i, 4, 42); if (q > .72) zet(T.steen(i), x, y, { b: [14, 7] }); else zet(T.struik(i, D.GROEN, q > .5 ? '#e2553f' : q > .35 ? '#6a7fd0' : null), x, y, { b: [20, 8], wieg: 1 }); }
  [[330, 348], [690, 346], [806, 352], [622, 316]].forEach(([x, y], i) => zet(T.struik(i + 90, D.GROEN, i & 1 ? '#f27a86' : '#ffe08a'), x, y + 2, { b: [20, 7], wieg: 1 }));

  // sporen van de rampnacht: gaten in daken en posters
  [[347, 278, 335], [588, 236, 301], [778, 284, 339], [905, 360, 413]].forEach(([x, y, v], i) => { const d = { c: T.gat(i + 2), x: x - 17, y: y - 14, voet: v, wieg: 0 }; dingen.push(d); daken.push(d); });
  [[618, 312], [292, 424], [474, 566], [836, 384], [452, 372], [606, 770]].forEach(([x, y]) => { posters.push(zet(T.poster(), x, y, { b: [8, 5] })); });
  // spullen in het Fluisterbos
  [[1460, 300, 0], [1540, 296, 1], [1444, 366, 2], [1560, 360, 0], [1420, 330, 1]].forEach(([x, y, s]) => zet(T.zuil(s), x, y, { b: [16, 8] })); zet(T.beeld(), 1500, 322, { b: [38, 14] });
  [[1290, 420, 0], [1385, 470, 1], [1450, 600, 0], [1530, 540, 1], [1660, 340, 0], [1690, 250, 1], [1290, 590, 1], [1560, 420, 0], [1690, 640, 1], [1395, 345, 0]].forEach(([x, y, s]) => { zet(T.zwam(s), x, y, { b: [12, 6] }); lampen.push({ x, y: y - 28, r: 46, koel: s ? [230, 130, 230] : [110, 200, 230] }); });
  huis(1610, 590, { w: 80, dak: 44, muur: 34, ramen: [8, 58], deurX: 40, schoorsteen: 56, seed: 21, klimop: 1, kap: ['#4a2f4c', '#6d4468', '#966088', '#c48cae'], deur: '#5a9b7c', gevel: ['#a89a94', '#c4b6a4', '#e0d4bc'] });
  zet(T.hol(), 1745, 196, { b: [44, 16] });
  const brug = zet(T.brug(false), 1164, 494, { schaduw: false, voet: 1 }); brug.heel = T.brug(true);
  const vlieger = zet(T.vlieger(), 1358, 566, { schaduw: false, voet: 640 }); 
  // hout om op te rapen, elke dag opnieuw
  const hout = [[120, 400], [270, 380], [90, 500], [250, 540], [420, 640], [660, 580], [700, 420], [860, 460], [1020, 400], [1040, 530], [980, 640], [690, 730], [330, 700], [840, 330], [1250, 520], [1340, 400], [1420, 470], [1550, 470], [1640, 420], [1500, 640], [1720, 560]].map(([x, y], i) => ({ x, y, ding: zet(T.takken(i), x, y, { schaduw: false }) }));
  // zes koolplekken die platgetrapt zijn
  const kuilen = dingen.filter(d => d.kool).slice(1, 7); kuilen.forEach(d => { d.weg = true; });
  // grond
  const p = new D.Doek(W, H), gr = ['#4b9552', '#58a453', '#68b256', '#7dc05c'].map(K), zd = ['#b98a5c', '#cfa06a', '#dfb67c', '#eecb94'].map(K), aa = ['#59364a', '#6f4450', '#87555a'].map(K);
  const isWater = new Uint8Array(W * H);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const v = n(x / 46, y / 46, 1) + (R(x >> 1, y, 2) - .5) * .07; let c = gr[v > .62 ? 3 : v > .5 ? 2 : v > .36 ? 1 : 0];
    if (x > 1200) c = D.mix(c, [44, 108, 112], Math.min(.42, (x - 1200) / 260));
    if (R(x, y, 3) > .985) c = gr[0]; else if (R(x, y, 4) > .99) c = K('#9ad568');
    const ruis = (n(x / 9, y / 9, 11) - .5) * 9, pd = padAf(x, y) + ruis - 11, pl = (plein(x, y) - 1) * 60 + ruis * .5, w = vijver(x, y);
    if (pd < 0) { const z = n(x / 14, y / 14, 12); c = zd[z > .58 ? 3 : z > .38 ? 2 : 1]; if (pd > -2.2) c = zd[0]; if (R(x >> 1, y >> 1, 13) > .985) c = K('#a9785a'); } else if (pd < 1.4) c = gr[0];
    if (pl < 0) { const rij = Math.floor(y / 7), xx = x + (rij & 1) * 5 + Math.floor(R(0, rij, 15) * 4), col = Math.floor(xx / 11), u = xx - col * 11, t = y - rij * 7, q = R(col, rij, 16); const voeg = u === 0 || t === 6 || ((u === 1 || u === 10) && (t === 0 || t === 5)); c = voeg ? K('#8a7480') : K(t === 0 || u === 1 ? (q > .5 ? '#ddd3c6' : '#d2c4b8') : q > .75 ? '#c8bab2' : q > .3 ? '#b9aba9' : '#aa9ca2'); if (voeg && q > .82) c = gr[1]; if (pl > -3) c = K('#9c8790'); } else if (pl < 1.5) c = gr[0];
    if (inVeld(x, y)) { const r = (y - 452 + 1500) % 15; c = aa[r < 3 ? 0 : r < 5 ? 2 : R(x >> 1, y, 17) > .8 ? 2 : 1]; }
    if (w < 1.12 && w >= 1) c = K(w < 1.03 ? '#8a6a5a' : R(x >> 1, y >> 1, 18) > .8 ? '#e4c892' : '#d4b27c');
    if (w < 1) { isWater[y * W + x] = 1; const boven = vijver(x, y - 7) > 1; c = boven ? (vijver(x, y - 2) > 1 ? K('#6a4d54') : R(x >> 2, y >> 1, 19) > .5 ? K('#7e5e5c') : K('#8f6e64')) : K(w < .55 ? '#3b7fa8' : w < .8 ? '#4893b4' : '#5fb0c2'); if (boven) isWater[y * W + x] = 2; }
    p.set(x, y, c);
  }
  // plukken gras en bloemen
  const opGras = (x, y) => x > 2 && y > 2 && x < W - 6 && y < H - 5 && padAf(x, y) > 17 && plein(x, y) > 1.1 && vijver(x, y) > 1.16 && !inVeld(x, y);
  for (let i = 0; i < 8800; i++) { const x = R(i, 1, 70) * W | 0, y = R(i, 2, 70) * H | 0; if (!opGras(x, y)) continue; const d = R(i, 3, 70) > .5; [[0, 0], [1, 1], [2, 0], [3, 1], [1, 2], [2, 2]].forEach(([a, b]) => p.set(x + a, y + b, d ? '#3f8650' : '#94d066')); if (!d) p.set(x + 1, y + 3, '#4b9552'); }
  const bk = [['#fff4d8', '#f4b63c'], ['#f7a0b0', '#fff0c8'], ['#a9a4f0', '#fff0c8'], ['#ffd95e', '#d98a30'], ['#f4695c', '#ffe08a']];
  for (let i = 0; i < 3600; i++) { const x = R(i, 1, 71) * W | 0, y = R(i, 2, 71) * H | 0; if (!opGras(x, y) || n(x / 50, y / 50, 72) < .56) continue; const f = bk[Math.floor(n(x / 90, y / 90, 73) * 5 + R(i, 4, 71) * 1.4) % 5]; p.set(x, y + 2, '#3f8650'); p.set(x, y + 3, '#3f8650'); [[0, -1], [-1, 0], [1, 0], [0, 1]].forEach(([a, b]) => p.set(x + a, y + b, f[0])); p.set(x, y, f[1]); }
  const grond = p.klaar(), g = grond.getContext('2d'); g.globalAlpha = .3; const blauw = D.mk(W, H), bg = blauw.getContext('2d'); bg.drawImage(schaduw, 0, 0); bg.globalCompositeOperation = 'source-in'; bg.fillStyle = '#1b2a63'; bg.fillRect(0, 0, W, H); g.drawImage(blauw, 0, 0); g.globalAlpha = 1;

  // steiger, riet en lelies horen bij het water
  zet(doe(40, 58, q => { for (let y = 2; y < 46; y++) for (let x = 6; x < 34; x++) q.set(x, y, y % 7 === 6 ? '#5a3640' : x < 8 ? '#e0ac74' : R(x >> 2, y / 7 | 0, 80) > .5 ? '#b67e54' : '#a8724e'); q.rect(5, 38, 4, 18, '#7d4c40').rect(31, 38, 4, 18, '#6b4038').rect(5, 38, 4, 2, '#f3cc92').rect(31, 38, 4, 2, '#f3cc92'); }), 735, 548, { voet: 480, schaduw: false });
  const lelie = doe(18, 12, q => { q.schaduwbol(8, 6, 7, 4, ['#2f7a58', '#4fa35c', '#8ace6a'].map(K), 1, 0); q.rect(8, 5, 5, 1, '#3b7fa8').rect(5, 3, 3, 3, '#f7a0b0').rect(6, 3, 1, 1, '#fff'); });
  [[800, 520], [838, 548], [776, 560], [850, 522]].forEach(([x, y]) => zet(lelie, x, y, { voet: 400, schaduw: false }));
  const riet = doe(20, 28, q => { [3, 6, 9, 13, 16].forEach((x, i) => { const t = 4 + (i * 7) % 9; q.rect(x, t, 1, 26 - t, i & 1 ? '#3a7f50' : '#7dbb52'); if (i % 2 === 0) q.rect(x - 1, t - 2, 2, 5, '#845440'); }); });
  [[722, 575], [738, 582], [862, 560], [848, 572], [828, 496]].forEach(([x, y]) => zet(riet, x, y, { schaduw: false, wieg: 1 }));
  let brugHeel = false; const opBrug = (x, y) => x > 1100 && x < 1228 && y > 452 && y < 486;
  const vast = (x, y) => x < 14 || y < 40 || x > W - 14 || y > H - 8 || (vijver(x, y) < 1.04 && !(brugHeel && opBrug(x, y)) && !(x > 718 && x < 752 && y < 540)) || bots.some(b => x > b[0] && x < b[0] + b[2] && y > b[1] && y < b[1] + b[3]);
  dingen.sort((a, b) => a.voet - b.voet);
  // roze slierten van de rampnacht. Het schone dorp bewaren we voor de intro.
  const schoon = D.mk(W, H); schoon.getContext('2d').drawImage(grond, 0, 0);
  g.globalAlpha = .55; for (let i = 0; i < 34; i++) { const x = 500 + R(i, 1, 95) * 200 | 0, y = 350 + R(i, 2, 95) * 130 | 0; g.fillStyle = i % 3 ? '#e0509c' : '#ffbcd0'; const l = 3 + R(i, 3, 95) * 9 | 0; g.fillRect(x, y, l, 2); g.fillRect(x + 1, y + 2, l - 2, 1); g.fillRect(x + l / 2 | 0, y - 1, 2, 1); } for (const q of paden) for (let i = 1; i < q.length; i++) { const [a, b] = [q[i - 1], q[i]], n2 = Math.hypot(b[0] - a[0], b[1] - a[1]) / 13 | 0; for (let k = 0; k < n2; k++) { if (R(k, i, a[0]) > .5) continue; const x = a[0] + (b[0] - a[0]) * k / n2 + Math.sin(k * .9) * 4 | 0, y = a[1] + (b[1] - a[1]) * k / n2 | 0, l = 5 + R(k, i, 9) * 8 | 0; g.fillStyle = '#e0509c'; g.fillRect(x - (l >> 1), y, l, 3); g.fillRect(x - (l >> 1) + 1, y - 1, l - 2, 5); g.fillStyle = '#ffbcd0'; g.fillRect(x - (l >> 1) + 2, y, 2, 1); } } g.globalAlpha = 1;
  // looprooster van 8 bij 8, voor de bewoners
  const RB = W >> 3, RH = H >> 3, rooster = new Uint8Array(RB * RH), maakRooster = () => { for (let j = 0; j < RH; j++) for (let i = 0; i < RB; i++) { const x = i * 8 + 4, y = j * 8 + 4; rooster[j * RB + i] = vast(x, y - 1) || vast(x, y - 6) || vast(x - 6, y - 1) || vast(x + 6, y - 1) || vast(x - 6, y - 6) || vast(x + 6, y - 6) ? 1 : 0; } }; maakRooster(); const maakBrug = () => { brugHeel = true; Object.assign(brug, { c: brug.heel }); maakRooster(); };
  const pad = (x0, y0, x1, y1) => { const cel = (x, y) => { let b = -1, m = 1e9; const I = x >> 3, J = y >> 3; for (let j = J - 4; j <= J + 4; j++) for (let i = I - 4; i <= I + 4; i++) { if (i < 0 || j < 0 || i >= RB || j >= RH || rooster[j * RB + i]) continue; const d = (i * 8 + 4 - x) ** 2 + (j * 8 + 4 - y) ** 2; if (d < m) { m = d; b = j * RB + i; } } return b; }; const a = cel(x0, y0), z = cel(x1, y1); if (a < 0 || z < 0) return null; const van = new Int32Array(RB * RH).fill(-1), rij = [z]; van[z] = z; for (let k = 0; k < rij.length && van[a] < 0; k++) { const c = rij[k], i = c % RB; for (const d of [1, -1, RB, -RB]) { const q = c + d; if (q < 0 || q >= van.length || van[q] >= 0 || rooster[q] || (d === 1 && i === RB - 1) || (d === -1 && i === 0)) continue; van[q] = c; rij.push(q); } } if (van[a] < 0) return null; const punt = c => [c % RB * 8 + 4, (c / RB | 0) * 8 + 4], uit = [punt(a)]; let c = a, n2 = 0; while (c !== z && n2++ < 2000) { c = van[c]; uit.push(punt(c)); } return uit; };
  return { pad, schoon, posters, kapot, daken, brug, maakBrug, vlieger, hout, kuilen, grond, dingen, lampen, bots, isWater, vast, vijver };
})();
