// Omgevallen boom, schuin over een pad. De kluit ligt linksboven, de kruin rechtsonder. De stam rust op twee gevorkte stutten,
// en zijn schaduw ligt een stuk lager: zo zie je dat je eronderdoor kunt. Voet van de kruin op (64, 112)
D.T.valboom = () => doe(112, 118, p => { const L = [22, 30], E = [84, 78], lijn = (f, n = 90) => { for (let i = 0; i <= n; i++) f(i / n, L[0] + (E[0] - L[0]) * i / n, L[1] + (E[1] - L[1]) * i / n); };
  // de schaduw op de grond, los van de stam
  for (let y = 0; y < 118; y++) for (let x = 0; x < 112; x++) { const t = ((x - L[0]) * 62 + (y - 20 - L[1]) * 48) / (62 * 62 + 48 * 48); if (t < .12 || t > .86) continue; const d = Math.abs((x - L[0]) * 48 - (y - 20 - L[1]) * 62) / 78.4; if (d < 5.5 && (x + y) & 1) p.set(x, y, '#3a6a48'); }
  // de kluit: een ronde plak aarde met wortels die alle kanten op steken
  for (const [a, l] of [[-2.7, 21], [-2.1, 19], [-1.5, 20], [2.9, 20], [2.3, 19], [1.8, 17], [-.9, 15]]) for (let i = 8; i < l; i++) { const x = 18 + Math.cos(a + (i - 8) * .02) * i, y = 27 + Math.sin(a + (i - 8) * .02) * i; p.rect(x, y, i > l - 5 ? 1 : 3, i > l - 5 ? 1 : 3, i & 2 ? '#6b4038' : '#855340'); }
  p.schaduwbol(18, 27, 12, 14, ['#3a2230', '#4a2c38', '#6b4038', '#855340'].map(K), 5, .5);
  // de stutten
  for (const [x, y, h] of [[42, 48, 25], [66, 66, 22]]) { p.rect(x, y, 4, h, '#a86f4a').rect(x, y, 1, h, '#e0ac74').rect(x + 3, y, 1, h, '#6b4038').rect(x - 3, y - 3, 3, 6, '#a86f4a').rect(x + 4, y - 3, 3, 6, '#855340'); }
  // de stam, licht van boven
  lijn((u, x, y) => { const b = 8 - u * 3; for (let j = -b; j <= b; j++) { const q = j / b; p.set(x, y + j, q < -.55 ? '#c08a58' : q < .1 ? (R(u * 40 | 0, j | 0, 71) > .8 ? '#855340' : '#a86f4a') : q < .6 ? (R(u * 34 | 0, j | 0, 72) > .75 ? '#6b4038' : '#96644a') : '#6b4038'); p.set(x + 1, y + j, q < -.55 ? '#c08a58' : q < .3 ? '#a86f4a' : '#6b4038'); } }, 130);
  p.rect(48, 32, 3, 11, '#96644a').rect(46, 30, 3, 4, '#855340').rect(63, 45, 3, 9, '#96644a').rect(65, 43, 4, 3, '#855340');
  // de kruin ligt plat op de grond, met losse blaadjes ervoor
  p.schaduwbol(84, 76, 15, 13, GROEN, 3, .3).schaduwbol(98, 88, 13, 13, GROEN, 4, .3).schaduwbol(78, 94, 15, 12, GROEN, 6, .3).schaduwbol(91, 100, 15, 12, GROEN, 8, .3); for (let i = 0; i < 12; i++) p.rect(56 + R(i, 1, 73) * 50, 104 + R(i, 2, 73) * 11, 2, 1, i & 1 ? '#68b256' : '#4b9552'); });
// Slagboom van hout, met touw vastgebonden. Open staat hij recht omhoog.
D.T.slagboom = open => doe(92, open ? 86 : 44, p => { const v = open ? 42 : 0, paal = (x, h) => { p.rect(x, v + 42 - h, 7, h, '#855340').rect(x, v + 42 - h, 2, h, '#c08a58').rect(x + 6, v + 42 - h, 1, h, '#6b4038').rect(x - 1, v + 41 - h, 9, 3, '#e0ac74'); };
  paal(8, 28); paal(77, 24); if (open) { for (let y = 4; y < 70; y++) p.rect(16, y, 5, 1, ((y - 4) / 11 | 0) & 1 ? '#f3e6d4' : '#c8505c').rect(20, y, 1, 1, ((y - 4) / 11 | 0) & 1 ? '#cdb9a8' : '#96384e'); p.rect(14, 60, 9, 12, '#7e869b').rect(14, 60, 9, 2, '#b4bcc6').rect(20, 62, 3, 10, '#5d6480'); for (let i = 0; i < 9; i++) p.rect(76 + (i & 1), v + 24 + i, 2, 1, '#f3e6c8'); return; }
  for (let x = 4; x < 88; x++) p.rect(x, 18, 1, 5, ((x - 4) / 11 | 0) & 1 ? '#f3e6d4' : '#c8505c').rect(x, 18, 1, 1, ((x - 4) / 11 | 0) & 1 ? '#fffaf0' : '#e88088').rect(x, 22, 1, 1, ((x - 4) / 11 | 0) & 1 ? '#cdb9a8' : '#96384e');
  p.rect(2, 16, 8, 10, '#7e869b').rect(2, 16, 8, 2, '#b4bcc6'); [0, 3, 6].forEach(i => p.rect(75, 17 + i, 11, 2, '#f3e6c8').rect(75, 18 + i, 11, 1, '#c8b088')); p.rect(80, 25, 2, 9, '#f3e6c8').rect(83, 25, 2, 6, '#dcc9a0'); });
// RUIMER: gemaakt met ruimer.py
// Het dorp: grond, water, huizen en spullen op hun plek. Eén keer getekend, daarna alleen gekopieerd.
D.wereld = (() => {
  const W = D.WW, V = D.DORP, H = D.WH, T = D.T, n = D.fbm, R = D.hash, K = D.kleur;
  const paden = [
    [[810, 510], [810, 304]], [[810, 510], [720, 482], [498, 340]], [[810, 510], [905, 488], [1120, 344]],
    [[505, 356], [300, 512], [205, 556]], [[1125, 356], [1220, 512], [1310, 538]], [[810, 530], [822, 610], [795, 790], [810, 888]],
    [[810, 664], [744, 667], [708, 807], [300, 795], [205, 562]], [[820, 630], [900, 615], [1080, 622]], [[1310, 540], [1460, 580], [1562, 582]], [[1460, 580], [1484, 490], [1490, 292]], [[1666, 582], [1770, 565], [1870, 510]], [[716, 804], [722, 870], [730, 918], [798, 964]], [[810, 880], [805, 908], [778, 923], [732, 920]],
    [[262, 286], [270, 340], [289, 516]], [[1276, 268], [1248, 306], [1236, 350], [1230, 514]], [[494, 802], [494, 660]]];
  const segd = (px, py, a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], t = Math.max(0, Math.min(1, ((px - a[0]) * dx + (py - a[1]) * dy) / (dx * dx + dy * dy))); return Math.hypot(px - a[0] - t * dx, py - a[1] - t * dy); };
  // Per tegel van 32 alleen de stukken pad die dichterbij dan 60 kunnen zijn. Verder weg telt overal als ver, dus dan is 1e9 goed.
  const stukken = paden.flatMap(p => p.slice(1).map((q, i) => [p[i], q])), tegels = new Map(), tegel = (i, j) => { const k = i * 4096 + j; let l = tegels.get(k); if (!l) tegels.set(k, l = stukken.filter(([a, b]) => segd(i * 32 + 16, j * 32 + 16, a, b) < 84)); return l; };
  const padAf = (x, y) => { let m = 1e9; const l = tegel(Math.floor(x / 32), Math.floor(y / 32)); for (let i = 0; i < l.length; i++) { const d = segd(x, y, l[i][0], l[i][1]); if (d < m) m = d; } return m; };
  // de twee paden het dorp uit. Apart van de andere paden, zodat het bos en het slijm blijven zoals ze waren
  const UIT = [[[300, 797], [232, 800], [168, 797], [124, 809], [98, 829], [54, 840], [-20, 842]], [[1460, 578], [1482, 630], [1488, 810], [1476, 890], [1486, 960], [1490, 1040]], [[806, 912], [846, 937], [890, 940], [912, 960], [914, 992], [914, 1040]]];
  const uitAf = (x, y) => { const l = x < 330 && y > 760 && y < 880 ? UIT[0] : x > 1410 && x < 1540 && y > 550 ? UIT[1] : x > 770 && x < 1060 && y > 880 ? UIT[2] : null; let m = 1e9; if (l) for (let i = 1; i < l.length; i++) m = Math.min(m, segd(x, y, l[i - 1], l[i])); return m; };
  const opUit = (x, y) => { if (y !== 322 && (y < 215 && x > 838 && x < 950 || y < 545 && x > 846 && x < 916)) return true; if (x > 1412 && x < 1560 && y > 908 && y < 1032) return true; for (let a = -22; a <= 22; a += 11) for (let b = 0; b <= 66; b += 11) if (uitAf(x + a, y - b) < 15) return true; return false; };
  const plein = (x, y) => Math.hypot((x - 810) / 114, (y - 512) / 62);
  // ver van de oever (meer dan 2, alle grenzen liggen onder 1,4) hoeft de ruis er niet bij
  const oever = (d, x, y, k, z, sterk) => d > 2 ? d : d + (n(x / k, y / k, z) - .5) * sterk;
  const rivier = (x, y) => oever(Math.abs(x - 1614 - Math.sin(y / 85) * 16) / 36, x, y, 30, 33, .3);
  const vijver = (x, y) => Math.min(x > 1510 ? rivier(x, y) : 9, x > 1750 ? oever(Math.hypot((x - 1780) / 62, (y - 880) / 34), x, y, 30, 34, .3) : 9, x < 1450 ? plas(x, y) : 9);
  const plas = (x, y) => oever(Math.hypot((x - 1170) / 92, (y - 645) / 50), x, y, 40, 31, .34);
  const velden = [[438, 566, 112, 84], [1230, 830, 112, 68]];
  const inVeld = (x, y) => velden.some(v => x >= v[0] && x < v[0] + v[2] && y >= v[1] && y < v[1] + v[3]);
  const dingen = [], bots = [], lampen = [], schaduw = D.mk(W, H), sg = schaduw.getContext('2d');
  const muurtje = (x, y, w, h) => bots.push([x, y, w, h]);

  // silhouet van een tekening plat op de grond leggen
  const werp = (c, x, y, ox, oy, laag = .42) => { const s = D.mk(c.width, c.height), g = s.getContext('2d'); g.drawImage(c, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = '#000'; g.fillRect(0, 0, s.width, s.height); sg.save(); sg.transform(1, 0, -.62, laag, x, y); sg.drawImage(s, -ox, -oy); sg.restore(); };
  const zet = (c, x, y, o = {}) => { const ox = o.ox ?? c.width >> 1, oy = o.oy ?? c.height - 2; const ding = { c, x: x - ox, y: y - oy, voet: o.voet ?? y, wieg: o.wieg || 0 }; dingen.push(ding); if (o.schaduw !== false) werp(c, x, y - 1, ox, oy, o.laag); if (o.b) muurtje(x - o.b[0] / 2, y - o.b[1], o.b[0], o.b[1]); return ding; };
  const daken = [], posters = [], posters0 = [[886, 338], [444, 532], [550, 844], [1184, 534], [534, 502], [856, 990]];
  // spullen die Gloop gesloopt heeft: beginnen als hoop, de smid maakt ze heel
  const kapot = [], sloop = (ding, naam, x, y, lamp) => { const heel = ding.c, stuk = lamp ? T.om(heel) : T.stuk(heel, kapot.length + 3), hx = ding.x, hy = ding.y; Object.assign(ding, lamp ? { c: stuk, x: x - 21, y: y - 13 } : { c: stuk, x: ding.x - 6 }); kapot.push({ naam, x, y, ding, heel, hx, hy, lamp, gemaakt: false }); };
  const huis = (x, y, o) => { const h = T.huis(o); dingen.push({ c: h.c, x: x - h.ox, y: y - h.oy, voet: y, huis: 1 });
    const d = o.dak + o.muur; sg.fillStyle = '#000'; sg.beginPath(); const r = x + h.w / 2; sg.moveTo(r - 4, y); sg.lineTo(r + 30, y - 12); sg.lineTo(r + 34, y - d * .62); sg.lineTo(r, y - d * .7); sg.fill(); sg.fillRect(x - h.w / 2, y, h.w - 2, 3);
    muurtje(x - h.w / 2, y - d + 8, h.w, d - 6); h.lichten.forEach(l => lampen.push({ x: x + l[0], y: y + l[1], r: 34, raam: 1 })); if (h.rook) D.rook.push([x + h.rook[0], y + h.rook[1]]); return h; };
  D.rook = [];

  const pB = { b: '#8f5a34', d: '#c07a3a', l: '#f0bd6a', w: '#fff0c0' };
  const brood = { p: pB, t: ['...........', '...bbbbb...', '..blllllb..', '.bdlwdlwdb.', '.bddddddddb', '..bbbbbbbb.'] };
  const pH = { g: '#5d6480', l: '#a3abb5', b: '#6b4038' };
  const hamer = { p: pH, t: ['..lllllll..', '..ggggggg..', '..ggggggg..', '.....b.....', '.....b.....', '.....b.....', '.....b.....'] };
  const pK = { w: '#fff8ec', o: '#e2a23c', d: '#8a5a34' };
  const kroes = { p: pK, t: ['..wwwwww...', '.wwwwwwww..', '..oooooodd.', '..oooooo.d.', '..oooooodd.', '..oooooo...', '..dddddd...'] };
  huis(810, 300, { w: 118, dak: 54, muur: 40, topgevel: 59, ramen: [12, 92], kap: ['#3f2f62', '#5a4585', '#7a62a6', '#a48cc6'], deur: '#a8434a', schoorsteen: 88, seed: 3, gevel: ['#cbb9a4', '#ead9bd', '#fbeed2'] });
  huis(505, 334, { w: 96, dak: 46, muur: 36, ramen: [9, 72], deurX: 40, schoorsteen: 14, seed: 5, bord: brood });
  huis(1125, 338, { w: 102, dak: 44, muur: 36, steen: 1, ramen: [10, 78], deurX: 46, schoorsteen: 72, seed: 8, bord: hamer, kap: ['#2f3f5c', '#43587a', '#5f7a98', '#88a4b8'], gevel: ['#8f8d9c', '#aaa8b0', '#cdcac8'], deur: '#7d4c40' });
  huis(200, 540, { w: 82, dak: 44, muur: 34, ramen: [8, 60], deurX: 41, schoorsteen: 58, seed: 11, klimop: 1, kap: ['#2c5a55', '#3d7a68', '#5a9b7c', '#8cc096'], deur: '#c47a30' });
  huis(1310, 522, { w: 92, dak: 46, muur: 36, topgevel: 46, ramen: [6, 72], seed: 14, klimop: -1, leeg: 1, kap: ['#8a4a2c', '#b86a34', '#dc9244', '#f4bd68'], deur: '#4c6f9a' });
  huis(810, 872, { w: 128, dak: 50, muur: 38, ramen: [10, 34, 80, 104], deurX: 64, schoorsteen: 16, seed: 17, bord: kroes, kap: ['#6d3563', '#96477a', '#bd648f', '#e08fa8'], deur: '#3f7d6a' });

  // nog twee lege panden aan het pad, met hun eigen bordje. Aan geen van de drie zie je wat er zat
  huis(262, 276, { w: 78, dak: 42, muur: 35, ramen: [8, 56], deurX: 39, schoorsteen: 56, seed: 23, klimop: 1, leeg: 1, kap: ['#4a4860', '#66657e', '#83829a', '#a5a4b6'], gevel: ['#a89f98', '#c6bcae', '#ddd4c2'], deur: '#5d6a62' });
  huis(1276, 258, { w: 76, dak: 40, muur: 35, ramen: [7, 55], deurX: 38, seed: 26, leeg: 1, kap: ['#4d3338', '#6d4c48', '#8c685a', '#ab8872'], gevel: ['#b3a083', '#cdbb98', '#e2d3b0'], deur: '#6a5570' });
  dingen.push({ c: T.bordomstandig(), x: 252, y: 255, voet: 277 }, { c: T.bordmaandag(), x: 1267, y: 235, voet: 259 }); zet(T.bordaltijd(), 1351, 536, { b: [38, 5] }).naam = 'bordaltijd';
  zet(T.put(), 810, 522, { oy: 50, b: [40, 20] });
  // in het spel staat hij los van het winkeldak, zodat je ertussendoor kunt. In de film staat hij recht tegenover de blauwe (45-film.js)
  zet(T.kraam('#e2553f'), 726, 510, { b: [56, 16] }).naam = 'rodekraam'; sloop(zet(T.kraam('#4c8fb0'), 902, 542, { b: [56, 16] }), 'de kraam', 652, 432);
  [[755, 350], [866, 350], [752, 578], [856, 580], [300, 530], [1218, 528], [750, 651], [702, 902]].forEach(([x, y], i) => { const d = zet(T.lantaarn(), x, y, { b: [14, 20] }), l = { x, y: y - 32, r: 62 }; lampen.push(l); if (i === 1 || i === 2) { l.uit = true; sloop(d, 'de lantaarn', x, y, l); } });
  const los = (f, l, b) => l.forEach(([x, y], i) => zet(f(i), x, y, { b }));
  los(() => T.ton(), [[448, 342], [463, 348], [450, 330], [1456, 530]], [12, 7]);
  // de regenton van Truus kan weg, dus zijn schaduw zit niet in de grond
  const ton = zet(T.ton(), 1180, 344, { b: [12, 7], schaduw: false }), tonvak = bots[bots.length - 1];
  los(i => T.krat(i % 3), [[458, 357], [540, 540]], [14, 8]);
  { const d = zet(T.bank(), 770, 366); muurtje(755, 358, 30, 3); muurtje(840, 333, 23, 6); muurtje(760, 333, 23, 6); void d; } sloop(zet(T.bank(), 850, 366, { b: [30, 8] }), 'het bankje', 600, 366);
  // hek rondom, met een poortje onderaan. x, y, w, h is de binnenkant
  const RENHEK = { voor: T.ren, zij: T.renzij, paal: T.renpaal, tussen: T.renpaal, poort: T.renpoort }, AKKERHEK = { voor: T.hek, zij: T.hekzij2, paal: T.hekpaal, tussen: T.hekpaal, poort: T.poort };
  const omheining = (x, y, w, h, s = AKKERHEK, open) => { const n = Math.ceil(w / 16), b = n * 16, x0 = Math.round(x + w / 2 - b / 2), y1 = y + h, m = Math.floor(n / 2) * 16 + x0; for (let i = 0; i < n; i++) { const X = x0 + i * 16 + 8; zet(s.voor(), X, y, { b: [16, 5] }); if (X < m - 14 || X > m + 14) zet(s.voor(), X, y1, { b: [16, 5] }); }
    if (open) zet(T.poortopen(), m - 32, y1 + 4, { b: [24, 4] }); else zet(s.poort(), m, y1, { b: [30, 5] });
    const st = Math.round((h - 1) / 26) * 2, dy = (h - 1) / st; for (let i = 1; i <= st; i++) for (const X of [x0 - 3, x0 + b + 3]) { const Y = Math.round(y + 1 + i * dy); { const c = s.zij(i > 1 && i & 1); zet(c, X, Y, { ox: s === RENHEK ? 4 : 2, oy: c.height + (s === RENHEK ? 9 : 5), b: [6, 18], schaduw: false }); } if (i < st && !(i & 1)) zet(s.tussen(), X, Y, { b: [6, 6] }); }
    for (const [X, Y] of [[x0 - 3, y + 1], [x0 + b + 3, y + 1], [x0 - 3, y1 + 1], [x0 + b + 3, y1 + 1]]) zet(s.paal(), X, Y, { b: [6, 6] }); if (s === AKKERHEK) for (const X of [m - 15, m + 15]) zet(T.hekpaal(), X, y1 + 1, { b: [5, 5] }); return [m, y1]; };
  const hok = [88, 594, 112, 70], hokpoort = omheining(...hok, RENHEK); zet(T.scharrel(108, 66), 144, 663, { voet: 510, schaduw: false }); zet(T.nachthok(), 118, 644, { b: [44, 14] }); zet(T.voerbak(), 180, 616, { schaduw: false }); zet(T.waterbak(), 186, 650, { schaduw: false });
  zet(T.hol(), 1490, 268, { b: [44, 16] }); [[1450, 278, 0], [1530, 282, 1], [1516, 344, 0], [1454, 356, 1]].forEach(([x, y, q]) => { zet(T.zwam(q), x, y, { b: [12, 6] }); lampen.push({ x, y: y - 28, r: 46, koel: q ? [230, 130, 230] : [110, 200, 230] }); });
  zet(T.hol(true), 810, 972, { b: [44, 16] }); zet(T.prikbord(), 770, 318, { b: [24, 6] }); zet(T.oven(), 572, 338, { b: [26, 10] }); muurtje(582, 330, 10, 13); // tussen de oven en de houtstapel paste Gloop net niet
  zet(T.aambeeld(), 1070, 356, { b: [18, 8] });
  zet(T.was(), 128, 566, { b: [58, 4] }); zet(T.ton(), 756, 884, { b: [12, 7] }); zet(T.ton(), 882, 884, { b: [12, 7] }); zet(T.bank(), 854, 890, { b: [30, 8] }); los(() => T.brievenbus(), [[264, 558], [1246, 506], [740, 896]], [6, 4]);
  los(() => T.hooi(), [[62, 808], [84, 818]], [22, 10]); los(() => T.stronk(), [[1450, 670], [696, 936], [1258, 168], [1186, 176]], [16, 8]);
  // akkers met hek
  // hoge gewassen achteraan, zodat je elke rij ziet
  const rijen = [[2, 1, 0, 1], [2, 2, 0]];
  velden.forEach((v, q) => { rijen[q].forEach((s, j) => { for (let x = 0; x < v[2] - 16; x += 16) if (!q && j === 2 && (x === 48 || x === 64)) continue; else if (q || j > 1 || Math.abs(x - 48) > (j ? 8 : 16)) zet(T.gewas(s, x + j * 15), v[0] + x + 16, v[1] + j * 20 + 20, { wieg: 1 }); }); if (!q) zet(T.koolbreed(), v[0] + 72, v[1] + 61, { oy: 19 }); if (!q) zet(T.verschrikker(), v[0] + 64, v[1] + 42); omheining(v[0] - 8, v[1] - 8, v[2] + 16, v[3] + 26, AKKERHEK, !q); });

  // wat er bij de mensen hoort: [tekening, x, y, botsvlak]
  const erbij = [
    [T.meelzak(), 532, 346, [22, 7]], [T.broodmand(), 554, 352, [16, 6]], [T.brandhout(), 604, 342, [30, 8]],
    [T.slijpsteen(), 1051, 348, [20, 7]], [T.kolenbak(), 1161, 348, [20, 7]], [T.ijzerrek(), 1204, 349, [24, 6]], [T.wiel(), 208, 866, [16, 5]],
    [T.bijenkorf(), 122, 520, [16, 6]], [T.bijenkorf(), 144, 524, [16, 6]], [T.melkbus(), 174, 552, [20, 6]], [T.kruiwagen(), 262, 632, [24, 6]], [T.hooivork(), 108, 814, [6, 5]],
    [T.buxus(), 788, 319, [10, 6]], [T.buxus(), 832, 319, [10, 6]], [T.stembus(), 858, 312, [18, 6]],
    [T.flessen(), 776, 884, [16, 6]], [T.krijtbord(), 792, 890, [12, 5]], [T.terras(), 862, 926, [48, 9]],
    [T.dorpot(), 1277, 531, [10, 5]], [T.dorpot(), 1290, 533, [10, 5]], [T.dorpot(), 1298, 265, [10, 5]],
    [T.bloempot(), 776, 976, [10, 5]], [T.emmer(), 1086, 600, [12, 5]],
    [T.stammen(), 1216, 152, [44, 14]], [T.hakblok(), 1260, 146, [16, 7]], [T.brandhout(), 1226, 178, [30, 8]],
    [T.graf(0), 790, 150, [12, 5]], [T.graf(1), 816, 152, [12, 5]], [T.graf(2), 842, 150, [12, 5]], [T.graf(1), 804, 178, [12, 5]], [T.bloempot(), 786, 178, [10, 5]],
    [T.schoof(), 346, 130, [12, 6]], [T.schoof(), 368, 142, [12, 6]], [T.schoof(), 346, 162, [12, 6]],
    [T.hooiwagen(), 166, 860, [54, 12]], [T.ladder(), 464, 884, [10, 5]], [T.appelmand(), 292, 878, [12, 6]], [T.omstam(), 1310, 640, [48, 10]], [T.omstam(), 1152, 842, [48, 10]]];
  erbij.forEach(([c, x, y, b]) => zet(c, x, y, { b }));
  for (let j = 0; j < 4; j++) for (let i = 0; i < 6; i++) zet(T.graan(i * 5 + j), 246 + i * 14 + (j & 1) * 4, 128 + j * 13, { wieg: 1, schaduw: j === 3 });
  [[262, 882], [446, 880], [504, 882], [294, 938], [474, 940], [532, 938]].forEach(([x, y], i) => zet(T.fruitboom(i + 1), x, y, { oy: 55, b: [10, 7], wieg: 1, boom: 1 }));
  // de lei van Truus, en de drie vellen van Prul op de gevel van het raadhuis: die hangen er pas als hij je betrapt
  zet(T.lei(), 1141, 341, { b: [14, 3] });
  const vellen = [[791, 272], [829, 271], [839, 275]].map(([x, y], i) => { const d = { c: T.vel(i), x: x - 5, y, voet: 301, wieg: 0, weg: true }; dingen.push(d); return d; });
  // plekken die open moeten blijven: niets erover en niets ervoor. x, y, breedte, hoogte
  const open = [[1460, 222, 60, 64], [1556, 550, 122, 62], [236, 96, 144, 76], [772, 122, 88, 64], [1188, 118, 92, 68], [300, 830, 130, 110], ...posters0.map(([x, y]) => [x - 10, y - 31, 20, 33]), [1094, 600, 44, 62], [70, 790, 52, 50],
    ...[[790, 556], [860, 508], [758, 508], [830, 572], [890, 566], [838, 630], [918, 508], [1252, 556], [726, 832], [300, 860], [1460, 630], [250, 510], [890, 936], [1200, 650], [1200, 556], [280, 590], [770, 940], [776, 826], [1070, 670], [1340, 580], [896, 820], [276, 530], [720, 630], [1240, 610], [252, 550], [252, 802]].map(([x, y]) => [x - 14, y - 12, 28, 18])];
  const raakt = (a, b) => a[0] < b[0] + b[2] && b[0] < a[0] + a[2] && a[1] < b[1] + b[3] && b[1] < a[1] + a[3];
  const kader = d => [d.x + 1, d.y + 2, d.c.width - 2, d.c.height - 4], spullen = dingen.map(d => [kader(d), d.voet]);
  // een kroon mag niets bedekken wat een speler wil zien: pad, plein, vijver, huis of ding
  const kroonVrij = (x, y) => { const k = [x - 27, y - 67, 54, 54]; if (open.some(o => raakt(k, o)) || spullen.some(([q, voet]) => voet < y + 6 && raakt(k, q))) return false; for (let a = -20; a <= 20; a += 10) for (let b = 18; b <= 64; b += 9) if (padAf(x + a, y - b) < 11 || plein(x + a, y - b) < 1.05 || (x < 1450 && plas(x + a, y - b) < 1.08)) return false; return true; };
  const laagVrij = (x, y) => { const k = [x - 15, y - 20, 30, 24]; return padAf(x, y - 16) > 17 && padAf(x - 12, y - 8) > 15 && padAf(x + 12, y - 8) > 15 && !open.some(o => raakt(k, o)) && !spullen.some(([q]) => raakt(k, q)) && !bomen.some(b => (b[1] > y ? raakt(k, [b[0] - 27, b[1] - 69, 54, 72]) : raakt(k, [b[0] - 8, b[1] - 16, 16, 18]))); };
  // bos rondom en losse bomen
  const vrij = (x, y, r) => !(Math.abs(x - 810) < 78 && y > 910) && padAf(x, y) > r + 14 && plein(x, y) > 1.25 && vijver(x, y) > 1.35 && !(x > hok[0] - 26 && x < hok[0] + hok[2] + 34 && y > hok[1] - 14 && y < hok[1] + hok[3] + 76) && !velden.some(v => x > v[0] - 26 && x < v[0] + v[2] + 30 && y > v[1] - 14 && y < v[1] + v[3] + 62) && !bots.some(b => x > b[0] - 32 && x < b[0] + b[2] + 32 && y > b[1] - 2 && y < b[1] + b[3] + 72 && b[2] > 60) && !bots.some(b => Math.abs(x - b[0] - b[2] / 2) < 24 && Math.abs(y - b[1]) < 18);
  const bomen = [];
  for (let i = 0; i < 4400; i++) { const x = R(i, 1, 40) * V, y = 40 + R(i, 2, 40) * (H - 20), rnd = Math.min(x, V - x, (y - 30) * 1.1, H - y + 30); const kans = rnd < 95 ? 1 : n(x / 90, y / 90, 50) > .6 ? .5 : .035; if (R(i, 3, 40) > kans || !vrij(x, y, 12) || !kroonVrij(x, y)) continue; const min = rnd < 95 ? 27 : 38; if (bomen.some(b => Math.hypot(b[0] - x, (b[1] - y) * 1.5) < min)) continue; bomen.push([x | 0, y | 0]); }
  // de overkant van de rivier: alleen de rand van het bos, daar kom je later pas
  for (let i = 0; i < 260; i++) { const x = 1665 + R(i, 1, 140) * (W - 1665), y = 40 + R(i, 2, 140) * (H - 20); if (!vrij(x, y, 10) || !kroonVrij(x, y) || bomen.some(b => Math.hypot(b[0] - x, (b[1] - y) * 1.5) < 27)) continue; bomen.push([x | 0, y | 0]); }
  const soort = [0, 1, 2, 3].map(i => T.boom(i + 1)), den = [0, 1, 2].map(i => T.den(i)), roze = [T.boom(7, D.ROZE), T.boom(8, D.ROZE)], goud = [T.boom(9, D.GOUD)];
  bomen.push([584, 322], [909, 322]); bomen.forEach(([x, y], i) => { if (opUit(x, y)) return; const q = R(i, 5, 41), bn = i >= bomen.length - 2 || (q > .9 && x < 1650); const c = bn ? roze[i & 1] : q > .85 && x < 1650 ? goud[0] : (n(x / 120, y / 120, 60) > (x > 1650 ? .4 : .52) ? den[i % 3] : soort[i % 4]); zet(c, x, y, { oy: c.height - 5, b: [12, 8], wieg: 1, laag: .4 }); });
  const struiken = []; for (let i = 0; i < 1600; i++) { const x = R(i, 1, 42) * V | 0, y = R(i, 2, 42) * H | 0; if (!vrij(x, y, 2) || bomen.some(b => Math.hypot(b[0] - x, b[1] - y) < 20) || R(i, 3, 42) > .2 || !laagVrij(x, y) || struiken.some(b => Math.hypot(b[0] - x, b[1] - y) < 34)) continue; struiken.push([x, y]); if (uitAf(x, y - 6) < 26) continue; const q = R(i, 4, 42); if (q > .72) zet(T.steen(i), x, y, { b: [14, 7] }); else zet(T.struik(i, D.GROEN, q > .5 ? '#e2553f' : q > .35 ? '#6a7fd0' : null), x, y, { b: [20, 8], wieg: 1 }); }

  // sporen van de rampnacht: gaten in daken en posters
  [[467, 278, 335], [838, 236, 301], [1158, 284, 339], [1285, 470, 523]].forEach(([x, y, v], i) => { const d = { c: T.gat(i + 2), x: x - 17, y: y - 14, voet: v, wieg: 0 }; dingen.push(d); daken.push(d); });
  posters0.forEach(([x, y], i) => { x += [20, 9][i] || 0; y -= i ? 0 : 8; posters.push(zet(T.poster(), x, y, { b: [8, 5] })); });
  // hier bleef je haken: tussen lantaarn, bankje en muurtje, en achter de slijpsteen
  bots.push([835, 333, 38, 33], [902, 322, 42, 34]);
  const brug = zet(T.brug(false), 1614, 604, { schaduw: false, voet: 1 }); brug.heel = T.brug(true);
  // het pad van de grot (23-pad.js): rots links en rechts van de deur en erachter, twee stukken hek, lantaarn, steen met stompjes, steenmannetje, bankje, kruk, wegwijzer. Na de bomen, zodat het bos blijft zoals het was
  bots.push([1416, 212, 148, 40], [1416, 252, 54, 16], [1510, 252, 54, 16], [1430, 361, 41, 5], [1503, 361, 56, 5], [1280, 563, 12, 6], [1398, 306, 28, 10], [1538, 315, 16, 7], [1282, 672, 28, 8], [1534, 623, 22, 7], [1504, 620, 10, 6]);
  // dag 3 bij Truus en Bol. Pas na de bomen, zodat het bos blijft zoals het was. plek = waar Gloop staat
  const slag = c => { const s = D.mk(c.width + 26, 20), q = s.getContext('2d'); q.setTransform(1, 0, -.62, .42, 16, 18); q.drawImage(c, -(c.width >> 1), 2 - c.height); q.setTransform(1, 0, 0, 1, 0, 0); q.globalCompositeOperation = 'source-in'; q.fillStyle = 'rgba(27,42,99,.3)'; q.fillRect(0, 0, s.width, s.height); return s; };
  Object.assign(ton, { c: T.regenton(), x: 1170, y: 321, plek: { x: 1180, y: 352 } }); const tonslag = { c: slag(ton.c), x: 1164, y: 325, voet: 2, wieg: 0 }; dingen.push(tonslag);
  const hoepel = zet(T.hoepel(), 1187, 340, { voet: 340, schaduw: false }), zak = zet(T.zakover(), 1181, 342, { voet: 341, b: [10, 5], schaduw: false }); hoepel.plek = { x: 1181, y: 350 }; zak.half = zak.c; zak.over = T.zakover(true);
  for (const x of [1100, 1114]) zet(T.tang(), x, 324, { voet: 339, schaduw: false }); const hoepelmuur = zet(T.hoepelmuur(), 1107, 324, { voet: 339, schaduw: false }); hoepelmuur.weg = true;
  const broodje = zet(T.broodje(), 477, 324, { voet: 335, schaduw: false }); Object.assign(broodje, { weg: true, plek: { x: 482, y: 346 } });
  const GOOT = Object.fromEntries(['heel', 'los', 'links', 'vast'].map(s => [s, T.goot(s)])), goot = { x: 1172, y: 356, ding: { c: GOOT.los, x: 1063, y: 292, voet: 339, wieg: 0 }, stand: 'los' }; dingen.push(goot.ding);
  const zetGoot = s => { goot.stand = s; goot.ding.c = GOOT[s]; };
  // de uitgangen: dicht zolang er iets op het pad ligt. [ding, botsvlak, alleen als hij open is]
  const uitgang = { akkers: { x: 74, y: 838, wat: [] }, haven: { x: 1480, y: 902, wat: [] }, jaagpad: { x: 914, y: 984, wat: [] } }, hoort = (id, c, x, y, b, open = false) => { const d = zet(c, x, y, { schaduw: false }); d.weg = open; d.huis = 1; const s = { c: slag(c), x: x - (c.width >> 1) - 13, y: y - 18, voet: 2, wieg: 0, weg: open }; dingen.push(s); const vak = b && [x - b[0] / 2, y - b[1], b[0], b[1]]; uitgang[id].wat.push({ d, s, vak, open }); if (vak && !open) bots.push(vak); };
  hoort('akkers', T.valboom(), 32, 904, [30, 104]); hoort('akkers', T.stammen(), 88, 850, [48, 16]); hoort('haven', T.slagboom(), 1480, 918, [86, 8]); for (const x of [898, 914, 930]) hoort('jaagpad', T.hek(), x, 990, [16, 5]); hoort('haven', T.slagboom(true), 1480, 918, null, true); for (let x = 1532; x < 1590; x += 16) zet(T.hek(), x, 917, { b: [16, 5] }); for (let i = 1; i < 9; i++) { const c = T.hekzij2(i > 1 && i & 1); zet(c, 1429, 917 + i * 13, { ox: 2, oy: c.height + 5, b: [6, 18], schaduw: false }); if (!(i & 1)) zet(T.hekpaal(), 1429, 917 + i * 13, { b: [6, 6] }); }
  const zetUit = (id, open) => { const u = uitgang[id]; if (!!u.open === open) return; u.open = open; for (const q of u.wat) { q.d.weg = q.s.weg = q.open !== open; if (!q.vak) continue; const i = bots.indexOf(q.vak), moet = q.open === open; if (moet && i < 0) bots.push(q.vak); if (!moet && i >= 0) bots.splice(i, 1); } maakDicht(); maakRooster(); };
  // grond
  const p = new D.Doek(W, H), gr = ['#4b9552', '#58a453', '#68b256', '#7dc05c'].map(K), zd = ['#b98a5c', '#cfa06a', '#dfb67c', '#eecb94'].map(K), aa = ['#59364a', '#6f4450', '#87555a'].map(K);
  const isWater = new Uint8Array(W * H), bijVeld = (x, y) => velden.some(v => x > v[0] - 9 && x < v[0] + v[2] + 9 && y > v[1] - 9 && y < v[1] + v[3] + 9);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const v = n(x / 46, y / 46, 1) + (R(x >> 1, y, 2) - .5) * .07; let c = gr[v > .62 ? 3 : v > .5 ? 2 : v > .36 ? 1 : 0];
    if (x > 1650) c = D.mix(c, [44, 108, 112], Math.min(.42, (x - 1650) / 260));
    if (R(x, y, 3) > .985) c = gr[0]; else if (R(x, y, 4) > .99) c = K('#9ad568');
    const ruis = (n(x / 9, y / 9, 11) - .5) * 9, pd = Math.min(padAf(x, y), uitAf(x, y)) + ruis - 11, pl = (plein(x, y) - 1) * 60 + ruis * .5, w = vijver(x, y);
    if (pd < 0) { const z = n(x / 14, y / 14, 12); c = zd[z > .58 ? 3 : z > .38 ? 2 : 1]; if (pd > -2.2) c = zd[0]; if (R(x >> 1, y >> 1, 13) > .985) c = K('#a9785a'); } else if (pd < 1.4) c = gr[0];
    if (pl < 0) { const rij = Math.floor(y / 7), xx = x + (rij & 1) * 5 + Math.floor(R(0, rij, 15) * 4), col = Math.floor(xx / 11), u = xx - col * 11, t = y - rij * 7, q = R(col, rij, 16); const voeg = u === 0 || t === 6 || ((u === 1 || u === 10) && (t === 0 || t === 5)); c = voeg ? K('#8a7480') : K(t === 0 || u === 1 ? (q > .5 ? '#ddd3c6' : '#d2c4b8') : q > .75 ? '#c8bab2' : q > .3 ? '#b9aba9' : '#aa9ca2'); if (voeg && q > .82) c = gr[1]; if (pl > -3) c = K('#9c8790'); } else if (pl < 1.5) c = gr[0];
    if (bijVeld(x, y) && inVeld(x + (n(x / 5, y / 5, 35) - .5) * 7, y + (n(x / 5, y / 5, 36) - .5) * 7)) { const r = (y < 720 ? y - 569 + 2000 : y - 833 + 2000) % 20; c = aa[r < 3 ? 0 : r < 5 ? 2 : R(x >> 1, y, 17) > .8 ? 2 : 1]; }
    if (w < 1.12 && w >= 1) c = K(w < 1.03 ? '#8a6a5a' : R(x >> 1, y >> 1, 18) > .8 ? '#e4c892' : '#d4b27c');
    if (w < 1) { isWater[y * W + x] = 1; const boven = vijver(x, y - 7) > 1; c = boven ? (vijver(x, y - 2) > 1 ? K('#6a4d54') : R(x >> 2, y >> 1, 19) > .5 ? K('#7e5e5c') : K('#8f6e64')) : K(w < .55 ? '#3b7fa8' : w < .8 ? '#4893b4' : '#5fb0c2'); if (boven) isWater[y * W + x] = 2; }
    p.set(x, y, c);
  }
  // plukken gras en bloemen
  const opGras = (x, y) => x > 2 && y > 2 && x < W - 6 && y < H - 5 && padAf(x, y) > 17 && uitAf(x, y) > 17 && plein(x, y) > 1.1 && vijver(x, y) > 1.16 && !inVeld(x, y);
  for (let i = 0; i < 15000; i++) { const x = R(i, 1, 70) * W | 0, y = R(i, 2, 70) * H | 0; if (!opGras(x, y)) continue; const d = R(i, 3, 70) > .5; [[0, 0], [1, 1], [2, 0], [3, 1], [1, 2], [2, 2]].forEach(([a, b]) => p.set(x + a, y + b, d ? '#3f8650' : '#94d066')); if (!d) p.set(x + 1, y + 3, '#4b9552'); }
  const bk = [['#fff4d8', '#f4b63c'], ['#f7a0b0', '#fff0c8'], ['#a9a4f0', '#fff0c8'], ['#ffd95e', '#d98a30'], ['#f4695c', '#ffe08a']];
  for (let i = 0; i < 6200; i++) { const x = R(i, 1, 71) * W | 0, y = R(i, 2, 71) * H | 0; if (!opGras(x, y) || n(x / 50, y / 50, 72) < .56) continue; const f = bk[Math.floor(n(x / 90, y / 90, 73) * 5 + R(i, 4, 71) * 1.4) % 5]; p.set(x, y + 2, '#3f8650'); p.set(x, y + 3, '#3f8650'); [[0, -1], [-1, 0], [1, 0], [0, 1]].forEach(([a, b]) => p.set(x + a, y + b, f[0])); p.set(x, y, f[1]); }
  const grond = p.klaar(), g = grond.getContext('2d'); g.globalAlpha = .3; const blauw = D.mk(W, H), bg = blauw.getContext('2d'); bg.drawImage(schaduw, 0, 0); bg.globalCompositeOperation = 'source-in'; bg.fillStyle = '#1b2a63'; bg.fillRect(0, 0, W, H); g.drawImage(blauw, 0, 0); g.globalAlpha = 1;

  // steiger, riet en lelies horen bij het water
  zet(doe(40, 58, q => { for (let y = 2; y < 46; y++) for (let x = 6; x < 34; x++) q.set(x, y, y % 7 === 6 ? '#5a3640' : x < 8 ? '#e0ac74' : R(x >> 2, y / 7 | 0, 80) > .5 ? '#b67e54' : '#a8724e'); q.rect(5, 38, 4, 18, '#7d4c40').rect(31, 38, 4, 18, '#6b4038').rect(5, 38, 4, 2, '#f3cc92').rect(31, 38, 4, 2, '#f3cc92'); }), 1115, 658, { voet: 480, schaduw: false });
  const lelie = doe(18, 12, q => { q.schaduwbol(8, 6, 7, 4, ['#2f7a58', '#4fa35c', '#8ace6a'].map(K), 1, 0); q.rect(8, 5, 5, 1, '#3b7fa8').rect(5, 3, 3, 3, '#f7a0b0').rect(6, 3, 1, 1, '#fff'); });
  [[1180, 630], [1218, 658], [1156, 670], [1230, 632]].forEach(([x, y]) => zet(lelie, x, y, { voet: 400, schaduw: false }));
  const riet = doe(20, 28, q => { [3, 6, 9, 13, 16].forEach((x, i) => { const t = 4 + (i * 7) % 9; q.rect(x, t, 1, 26 - t, i & 1 ? '#3a7f50' : '#7dbb52'); if (i % 2 === 0) q.rect(x - 1, t - 2, 2, 5, '#845440'); }); });
  [[1102, 685], [1118, 692], [1242, 670], [1228, 682], [1208, 606], [1322, 658], [1352, 656]].forEach(([x, y]) => zet(riet, x, y, { schaduw: false, wieg: 1 }));
  let brugHeel = false; const opBrug = (x, y) => x > 1550 && x < 1678 && y > 562 && y < 596;
  const inBots = (x, y) => { for (let i = 0; i < bots.length; i++) { const b = bots[i]; if (x > b[0] && x < b[0] + b[2] && y > b[1] && y < b[1] + b[3]) return true; } return false; };
  const los1 = (x, y) => x < 14 || y < 40 || x > W - 14 || y > H - 8 || x > 1562 || (vijver(x, y) < 1.04 && !(brugHeel && opBrug(x, y)) && !(x > 1098 && x < 1132 && y < 650)), los0 = (x, y) => los1(x, y) || inBots(x, y);
  // Een gat waar Gloop net niet of net wel in past, is een val. Alles waar geen vak van 17 bij 10 in kan is dicht,
  // dag 4: de meelkar van Teun, stil voor de kapotte brug
  const kar = T.kar ? zet(T.kar(), 1460, 618, { schaduw: false }) : { weg: true }, karvak = [1434, 605, 52, 12]; kar.weg = true;
  // en ook wat je vanaf het plein niet kunt bereiken. Het kippenhok telt niet mee: daar lopen alleen de kippen.
  const BW = 17, BH = 10; let dicht = null;
  const vast = (x, y) => (dicht !== null && x > 0 && y > 0 && x < W && y < H && dicht[(y | 0) * W + (x | 0)] === 1) || los0(x, y);
  // alle botsvlakken op een kaart, gemeten op (x + m, y + m): veel sneller dan ze per punt een voor een langsgaan
  const botkaart = m => { const u = new Uint8Array(W * H); for (const [bx, by, bb, bh] of bots) for (let y = Math.max(0, Math.floor(by - m)); y < H && y + m < by + bh; y++) if (y + m > by) for (let x = Math.max(0, Math.floor(bx - m)); x < W && x + m < bx + bb; x++) if (x + m > bx) u[y * W + x] = 1; return u; };
  const maakDicht = () => { dicht = null; const som = new Int32Array((W + 1) * (H + 1)), bot = botkaart(.5); for (let y = 0; y < H; y++) { let q = 0; for (let x = 0; x < W; x++) { q += bot[y * W + x] || los1(x + .5, y + .5) ? 1 : 0; som[(y + 1) * (W + 1) + x + 1] = som[y * (W + 1) + x + 1] + q; } }
    const past = new Uint8Array(W * H), S = (x, y) => som[y * (W + 1) + x]; for (let y = 0; y <= H - BH; y++) for (let x = 0; x <= W - BW; x++) if (S(x + BW, y + BH) - S(x, y + BH) - S(x + BW, y) + S(x, y) === 0) past[y * W + x] = 1;
    const rij = new Int32Array(W * H), b = 590 * W + 802; let n2 = 1; rij[0] = b; past[b] = 2; for (let k = 0; k < n2; k++) for (const d of [1, -1, W, -W]) { const q = rij[k] + d; if (past[q] === 1) { past[q] = 2; rij[n2++] = q; } }
    const uit = new Uint8Array(W * H).fill(1); for (let k = 0; k < n2; k++) for (let j = 0; j < BH; j++) { const o = rij[k] + j * W; if (j && j < BH - 1) { uit[o] = 0; uit[o + BW - 1] = 0; if (past[rij[k] - 1] !== 2) uit.fill(0, o, o + BW); } else uit.fill(0, o, o + BW); }
    for (let y = hok[1] - 2; y <= hok[1] + hok[3] + 2; y++) for (let x = hok[0] - 2; x <= hok[0] + hok[2] + 2; x++) uit[y * W + x] = 0; dicht = uit; }; maakDicht();
  dingen.sort((a, b) => a.voet - b.voet);
  // roze slierten van de rampnacht. Het schone dorp bewaren we voor de intro.
  const schoon = D.mk(W, H); schoon.getContext('2d').drawImage(grond, 0, 0);
  g.globalAlpha = .55; for (let i = 0; i < 34; i++) { const x = 750 + R(i, 1, 95) * 200 | 0, y = 460 + R(i, 2, 95) * 130 | 0; g.fillStyle = i % 3 ? '#e0509c' : '#ffbcd0'; const l = 3 + R(i, 3, 95) * 9 | 0; g.fillRect(x, y, l, 2); g.fillRect(x + 1, y + 2, l - 2, 1); g.fillRect(x + l / 2 | 0, y - 1, 2, 1); } for (const q of paden) for (let i = 1; i < q.length; i++) { const [a, b] = [q[i - 1], q[i]], n2 = Math.hypot(b[0] - a[0], b[1] - a[1]) / 13 | 0; for (let k = 0; k < n2; k++) { if (R(k, i, a[0]) > .5) continue; const x = a[0] + (b[0] - a[0]) * k / n2 + Math.sin(k * .9) * 4 | 0, y = a[1] + (b[1] - a[1]) * k / n2 | 0, l = 5 + R(k, i, 9) * 8 | 0; g.fillStyle = '#e0509c'; g.fillRect(x - (l >> 1), y, l, 3); g.fillRect(x - (l >> 1) + 1, y - 1, l - 2, 5); g.fillStyle = '#ffbcd0'; g.fillRect(x - (l >> 1) + 2, y, 2, 1); } } g.globalAlpha = 1;
  // looprooster van 8 bij 8, voor de bewoners. Elke 3 pixels een proefpunt, anders gaat een route dwars door een lantaarnpaal
  const RB = W >> 3, RH = H >> 3, rooster = new Uint8Array(RB * RH), maakRooster = () => { const bot = botkaart(0), vol = (x, y) => los1(x, y) || dicht[y * W + x] === 1 || bot[y * W + x] === 1; for (let j = 0; j < RH; j++) for (let i = 0; i < RB; i++) { const x = i * 8 + 4, y = j * 8 + 4; let q = 0; for (let a = -9; a <= 9 && !q; a += 3) for (const b of [1, 3, 6]) if (vol(x + a, y - b)) { q = 1; break; } rooster[j * RB + i] = q; } const b = 74 * RB + 101, rij = [b], af = new Uint8Array(RB * RH).fill(1); af[b] = 0; for (let k = 0; k < rij.length; k++) for (const d of [1, -1, RB, -RB]) { const c = rij[k] + d; if (c < 0 || c >= af.length || !af[c] || rooster[c]) continue; af[c] = 0; rij.push(c); } rooster.set(af); }; maakRooster(); const maakBrug = () => { brugHeel = true; Object.assign(brug, { c: brug.heel }); maakDicht(); maakRooster(); };
  const zetTon = waar => { const i = bots.indexOf(tonvak); ton.weg = tonslag.weg = !waar; if (waar === i >= 0) return; if (waar) bots.push(tonvak); else bots.splice(i, 1); maakDicht(); maakRooster(); };
  const pad = (x0, y0, x1, y1) => { const cel = (x, y) => { let b = -1, m = 1e9; const I = x >> 3, J = y >> 3; for (let j = J - 4; j <= J + 4; j++) for (let i = I - 4; i <= I + 4; i++) { if (i < 0 || j < 0 || i >= RB || j >= RH || rooster[j * RB + i]) continue; const d = (i * 8 + 4 - x) ** 2 + (j * 8 + 4 - y) ** 2; if (d < m) { m = d; b = j * RB + i; } } return b; }; const a = cel(x0, y0), z = cel(x1, y1); if (a < 0 || z < 0) return null; const van = new Int32Array(RB * RH).fill(-1), rij = [z]; van[z] = z; for (let k = 0; k < rij.length && van[a] < 0; k++) { const c = rij[k], i = c % RB; for (const d of [1, -1, RB, -RB]) { const q = c + d; if (q < 0 || q >= van.length || van[q] >= 0 || rooster[q] || (d === 1 && i === RB - 1) || (d === -1 && i === 0)) continue; van[q] = c; rij.push(q); } } if (van[a] < 0) return null; const punt = c => [c % RB * 8 + 4, (c / RB | 0) * 8 + 4], uit = [punt(a)]; let c = a, n2 = 0; while (c !== z && n2++ < 2000) { c = van[c]; uit.push(punt(c)); } return uit; };
  // plekken voor het verhaal: steeds waar je staat, behalve bakdak (de nok) en kool (tussen de kolen)
  const zetKar = waar => { const i = bots.indexOf(karvak); kar.weg = !waar; if (waar === i >= 0) return; if (waar) bots.push(karvak); else bots.splice(i, 1); maakDicht(); maakRooster(); };
  const plekken = { dicht: [{ x: 1310, y: 534, id: 'altijd' }, { x: 262, y: 288, id: 'omstandig' }, { x: 1276, y: 270, id: 'maandag' }], vellen, lei: { x: 1141, y: 352 }, bakdak: { x: 528, y: 251 }, bakdakvoet: { x: 528, y: 362 }, kool: { x: 511, y: 618 }, bank: { x: 770, y: 367 }, put: { x: 810, y: 530 }, prikbord: { x: 770, y: 328 }, brood: { x: 512, y: 345 }, vis: { x: 1115, y: 643 }, goot, zetGoot, ton, zetTon, hoepel, zak, broodje, hoepelmuur, kar, zetKar };
  return { W, H, ...plekken, uitgang, zetUit, pad, schoon, posters, kapot, daken, brug, maakBrug, hok, hokpoort, grond, dingen, lampen, bots, isWater, vast, vijver };
})();