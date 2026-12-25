// Het pad van de grot naar het plein: de rotspartij om de grot, een hek, een omgewaaide lantaarn, en wat er in het gras te vinden is.
// Alles hangt in D.wereld.dingen met een eigen, berekend 'weg'. Bewaarde spellen merken er dus niets van.
// De botsvlakken staan in 20-wereld.js (zie patch-pad.py), na de bomen: zo blijft het bos zoals het was en klopt het looprooster meteen.
// D.grotlicht = true: er brandt een kaars in de grot. De zwammen worden dan dof, zodat je maar een lichtje ziet. Aan en uit mag op elk moment.
// D.pad.levend: wat beweegt als je langsloopt, dat doet 63-pad.js.
D.grotlicht = false;
D.pad = (() => {
  const w = D.wereld, T = D.T, N = D.noise, S = () => D.S || {}, O = D.opknap;
  const ROTS = ['#37344c', '#4b4a62', '#62626f', '#7d7e88', '#9a9b9e', '#bcbcb4', '#d6d4c4'].map(K), MOS = ['#2f5f4a', '#3f7d50', '#5a9e50', '#7dbb52', '#a5d25c'].map(K), kies = (t, l) => t[Math.max(0, Math.min(t.length - 1, Math.floor(l)))];

  class Vel extends D.Doek { set(x, y, c, a) { super.set(x, y, c, a); return this; } }   // zelfde pixeldoek, maar set mag in een rijtje
  const doe = (b, h, f, rand = true) => { const p = new Vel(b, h); f(p); if (rand) p.rand(); return p.klaar(); };

  // ---- een brok rots: bovenvlak in het licht, voorkant, donkere rechterkant, en mos dat van bovenaf over de rand groeit
  const brok = (p, x0, x1, top, bot, s, mos = .5) => { const b = x1 - x0, h = bot - top, midden = (x0 + x1) / 2, knik = .68 + R(s, 1, 701) * .12, helt = (R(s, 2, 701) - .5) * .16;
    const boven = x => { const u = (x - midden) / (b / 2), a = Math.abs(u); return top + Math.pow(a, 4.5) * h * .24 + (u * helt + .08) * h * .5 + (N(x / 9 + s * 7, 1, 702) - .5) * 5 + (R(Math.floor((x + s * 5) / 11), s, 716) - .5) * 5; };
    const naad = (x, y) => { if (p.get(x, y)) p.set(x, y, '#2b2940'); };
    for (let x = x0; x <= x1; x++) { const u = (x - x0) / b, y0 = Math.round(boven(x)), lip = 3 + h * .13 + (N(x / 6, s, 703) - .5) * 5, in0 = Math.round((x - x0 < 3 ? 3 - (x - x0) : x1 - x < 3 ? 3 - (x1 - x) : 0) * 1.4), slier = R(x >> 1, s, 704) > .62 ? 2 + R(x >> 1, s + 9, 704) * 7 : 0;
      for (let y = y0 + in0; y <= bot; y++) { const v = y - y0, zij = u > knik + (N(y / 7, s, 705) - .5) * .13 + v / h * .05, diep = v / h; let l;
        if (v < lip) l = 6.5 - u * 1.2 - (v > lip - 1.6 ? -.5 : 0);                                              // bovenvlak
        else { l = zij ? 1.5 : 4.4 - diep * 1.1 - u * .5; const laag = Math.abs(N(x / 21 + s, y / 6, 706) - .5); if (laag < .035) l -= 1.4; else if (laag < .075) l += .5; if (v < lip + 1.6) l -= .8; if (x - x0 < 3) l += .7; }
        l += (N(x / 5, y / 4, 707 + s) - .5) * 1.5; let c = kies(ROTS, l);
        const m = N(x / 8 + s * 3, y / 6, 708); if (mos && (v < lip * .8 + slier * mos * 1.6 ? m > .8 - mos * .5 : m > .86 && !zij)) c = kies(MOS, (v < 2 ? 3.6 : v < lip ? 2.7 : 1.4) - (zij ? 1 : 0) - u * .7 + (R(x >> 1, y, 709) - .5) * 1.5);
        p.set(x, y, c); }
      // naad: elk brok staat los van wat erachter ligt
      naad(x, y0 + in0 - 1); } for (let y = Math.round(boven(x0)) + 4; y <= bot; y++) naad(x0 - 1, y); for (let y = Math.round(boven(x1)) + 4; y <= bot; y++) naad(x1 + 1, y); };
  const barst = (p, x, y, n, dx) => { for (let i = 0; i < n; i++) { p.set(x, y + i, '#2c2a40'); p.set(x + 1, y + i, i % 3 ? '#9a9b9e' : '#62626f'); if (R(i, x, 710) > .5) x += dx; if (R(i, x, 711) > .85) x -= dx; } };
  // opening 40 breed en 44 hoog, midden op 82. aan: er brandt een kaars achter de bocht
  T.grotrots = aan => { const B = 164, H = 108, V = 104, cx = 82; return doe(B, H, p => {
    brok(p, 20, 62, 30, V, 1, .8); brok(p, 88, 142, 20, V, 2, .6); brok(p, 42, 103, 5, V, 3, .75); barst(p, 67, 20, 17, 1); barst(p, 118, 40, 14, -1);
    brok(p, 6, 46, 53, V, 4, .55); brok(p, 116, 157, 50, V, 5, .7); brok(p, 48, 118, 35, 70, 6, .7);
    // de mond van de grot
    for (let y = -26; y <= 21; y++) for (let x = -23; x <= 23; x++) { const q = (y > 0 ? Math.abs(x) / 21 : Math.hypot(x / 21, y / 24)) + (N((x + 40) / 6, (y + 40) / 6, 712) - .5) * .14; if (q > 1) continue; const X = cx + x, Y = V - 20 + y; if (Y > V) continue; const vloer = y - 9 - Math.abs(x) * .12; let c;
      if (aan) { const d = Math.hypot((x + 5) / 22, (y - 4) / 21); c = D.mix([255, 190, 92], [74, 34, 44], Math.min(1, d * 1.05)); if (vloer > 0) c = D.mix(c, [214, 138, 84], .45); if (R(X >> 1, Y >> 1, 713) > .8) c = D.mix(c, [40, 20, 40], .25); }
      else c = vloer > 0 ? D.mix([44, 36, 64], [116, 98, 108], Math.min(1, vloer / 13 + (R(X >> 1, Y, 714) - .5) * .25)) : D.mix([20, 16, 38], [44, 38, 68], q > .84 ? (q - .84) * 5 : 0);
      if (q > .93) c = D.mix(c, [24, 18, 40], .6); p.set(X, Y, c); }
    if (aan) p.rect(cx - 8, V - 20, 3, 9, '#fff0cc').rect(cx - 6, V - 20, 1, 9, '#e8c890').rect(cx - 8, V - 24, 3, 4, '#ffd772').rect(cx - 7, V - 26, 1, 3, '#fff6cf').rect(cx - 12, V - 11, 11, 2, '#8a5648');
    // keien naast de opening, en een richel erboven
    brok(p, 40, 62, 70, V, 7, .5); brok(p, 101, 123, 72, V, 8, .5); brok(p, 57, 77, 47, 58, 9, .9); brok(p, 78, 104, 45, 58, 10, .8); brok(p, 25, 42, 85, V, 11, .6); brok(p, 124, 143, 87, V, 12, .4);
    // hangende slierten over de boog
    [[63, 55, 11], [69, 57, 15], [74, 58, 7], [83, 58, 9], [91, 57, 13], [98, 56, 16], [103, 55, 9]].forEach(([x, y, l], i) => { for (let j = 0; j < l; j++) { const X = x + Math.round(Math.sin(j / 4 + i) * 1.1); p.set(X, y + j, MOS[j < 4 ? 1 : 2]); if (j % 3 === 1) p.rect(X - 2, y + j, 2, 2, MOS[3]).rect(X + 1, y + j + 1, 2, 1, MOS[1]); } });
    // varens in de spleten, en gras langs de voet
    const blad = (x, y, r, z) => { for (let i = 0; i < r; i++) { const X = x + i * z, Y = Math.round(y - Math.sin(i / r * 2.5) * r * .55); p.set(X, Y, MOS[4]); if (i % 2) p.rect(X, Y - 2, 1, 2, MOS[3]).rect(X, Y + 1, 1, 2, MOS[1]); } };
    [[33, 52, 11], [112, 36, 10], [140, 52, 9], [52, 34, 9]].forEach(([x, y, r]) => { blad(x, y, r, -1); blad(x + 1, y, r, 1); blad(x, y - 1, r * .7 | 0, -1); blad(x + 1, y - 2, r * .6 | 0, 1); });
    for (let i = 0; i < 40; i++) { const x = 5 + R(i, 1, 715) * 152 | 0, h = 3 + R(i, 2, 715) * 5 | 0; if (Math.abs(x - cx) < 23) continue; p.rect(x, V - h + 1, 1, h, MOS[1 + i % 3]).set(x + (i & 1 ? 1 : -1), V - h, MOS[4]); }
    }); };
  // straaltje water uit een spleet, rechts in de rots, en het plasje eronder
  T.grotstraal = f => doe(26, 66, p => { p.rect(12, 1, 5, 2, '#26243a'); let x = 13; for (let y = 2; y < 58; y++) { if (y === 20 || y === 41) x += y === 20 ? 2 : -1; const v = (y - f * 3 + 60) % 12; p.rect(x, y, 3, 1, v < 3 ? '#e4fbf4' : v < 7 ? '#a8dfe8' : '#5fb0c2').set(x + 2, y, '#3b7fa8'); if (y === 20 || y === 41) p.rect(x - 2, y, 6, 1, '#e4fbf4'); }
    for (let y = -4; y <= 4; y++) for (let k = -11; k <= 11; k++) { const q = Math.hypot(k / 11, y / 4.4); if (q <= 1) p.set(13 + k, 60 + y, q > .8 ? '#6a6a72' : (Math.abs(q * 9 - f * 2 - 1) < .8) ? '#c8f0ec' : y < 0 ? '#3b7fa8' : '#4f9cbc'); } p.rect(11 + (f & 1) * 2, 56, 2, 2, '#ffffff').rect(16 - (f & 1), 55, 1, 2, '#e4fbf4'); }, false);

  // ---- iets bij het dorp zetten. als: wanneer het er staat
  const bij = (c, x, y, o = {}) => { const h = typeof c === 'function' ? c() : c, d = { naam: o.naam || 'pad', x: x - (o.ox ?? h.width >> 1), y: y - (o.oy ?? h.height - 2), voet: o.voet ?? y, wieg: o.wieg || 0 }; if (typeof c === 'function') Object.defineProperty(d, 'c', { get: c, enumerable: true }); else d.c = c;
    Object.defineProperty(d, 'weg', { get: o.als ? () => !o.als() : () => false, set: () => { }, enumerable: true, configurable: true }); w.dingen.push(d);
    if (o.slag) { const s = D.mk(h.width + 30, 24), q = s.getContext('2d'); q.setTransform(1, 0, -.62, .42, 18, 20); q.drawImage(h, -(o.ox ?? h.width >> 1), -(o.oy ?? h.height - 2)); q.setTransform(1, 0, 0, 1, 0, 0); q.globalCompositeOperation = 'source-in'; q.fillStyle = 'rgba(27,42,99,.3)'; q.fillRect(0, 0, s.width, s.height); bij(s, x, y, { ox: 18, oy: 20, voet: 2, als: o.als, naam: 'padslag' }); }
    return d; };

  // de rots komt in de plaats van het hol. De deur blijft op (1490, 280)
  { const oud = w.dingen.find(d => d.voet === 268 && d.x === 1462 && d.c.width === 56), dicht = T.grotrots(false); let licht = null; if (oud) w.dingen.splice(w.dingen.indexOf(oud), 1);
    // het oude ding telde mee in de nummers van bewaarde spellen: een leeg ding houdt die plek vrij
    if (oud) w.dingen.push({ c: D.mk(1, 1), x: oud.x, y: oud.y, voet: oud.voet, wieg: 0, naam: 'hol' });
    bij(() => D.grotlicht ? licht ||= T.grotrots(true) : dicht, 1490, 268, { ox: 82, oy: 104, naam: 'grotrots', voet: 268 });
    const nat = [0, 1, 2, 3].map(T.grotstraal); bij(() => nat[Math.floor((S().t || 0) * 7) % 4], 1549, 268, { ox: 13, oy: 60, voet: 268.2, naam: 'grotstraal' });
    // grond ervoor: schaduw onder de rots, en een kaal gelopen drempel die op het pad aansluit
    const zd = ['#b98a5c', '#cfa06a', '#dfb67c', '#eecb94']; for (const doek of [w.grond, w.schoon]) { const g = doek.getContext('2d');
      for (let y = 264; y < 288; y++) for (let x = 1468; x < 1514; x++) { const a = Math.abs(x - 1490.5) - 14 + (y > 276 ? (y - 276) * .22 : 0) + (N(x / 6, y / 5, 720) - .5) * 9; if (a > 0) continue; const z = N(x / 14, y / 14, 12); g.fillStyle = a > -2 ? zd[0] : z > .58 ? zd[3] : z > .38 ? zd[2] : zd[1]; g.fillRect(x, y, 1, 1); }
      g.fillStyle = 'rgba(27,42,99,.28)'; for (let x = 1412; x < 1570; x++) { const l = 3 + N(x / 7, 3, 721) * 5 | 0; g.fillRect(x, 266, 1, l); } } }
  { const va = [0, 1].map(T.varen); [[1422, 279, 0], [1518, 277, 1]].forEach(([x, y, v]) => bij(va[v], x, y, { naam: 'varen', wieg: 1 })); }
  // de zwammen geven geen licht zolang de kaars brandt: dan zie je vanaf het plein maar een lichtje
  for (const l of w.lampen) if (l.koel && l.y < 340 && l.x > 1440 && l.x < 1540) { let uit = false; Object.defineProperty(l, 'uit', { get: () => uit || D.grotlicht, set: v => { uit = !!v; }, enumerable: true, configurable: true }); }

  // ---- het hek: twee stukken langs het erf van de grot, met het pad ertussen
  const heel = () => O.stand('rand') >= 2, stuk = () => !heel(), roze = p => (x, y, l) => p.rect(x, y, l, 3, '#e0509c').rect(x + 1, y - 1, l - 2, 5, '#e0509c').rect(x + 1, y + 3, l - 2, 1, '#a8327c').rect(x + 2, y, Math.max(2, l >> 2), 1, '#ffbcd0');
  const plank = (p, x, y, l, kl) => { const n = Math.abs(l); for (let i = 0; i < n; i++) { const Y = Math.round(y + i * kl), X = x + i; p.rect(X, Y, 1, 3, '#b67e54').set(X, Y, '#e0ac74'); p.set(X, Y + 2, '#7d4c40'); } };
  const sectie = (p, x, y) => p.rect(x, y + 6, 16, 3, '#b67e54').rect(x, y + 6, 16, 1, '#e0ac74').rect(x, y + 11, 16, 3, '#9a6648').rect(x, y + 11, 16, 1, '#c98f5a').rect(x + 6, y + 3, 4, 14, '#b67e54').rect(x + 6, y + 3, 1, 14, '#e8b87e').rect(x + 9, y + 3, 1, 14, '#7d4c40').rect(x + 6, y + 2, 4, 1, '#f3cc92');
  const post = (p, x, y) => p.rect(x, y, 5, 18, '#b67e54').rect(x, y, 1, 18, '#e8b87e').rect(x + 4, y, 1, 18, '#7d4c40').rect(x, y - 1, 5, 2, '#f3cc92');
  T.hekpadlinks = ok => doe(44, 28, p => { post(p, 2, 7); sectie(p, 6, 6); if (ok) { sectie(p, 22, 6); post(p, 37, 7); return; }
    // het tweede stuk hangt: een geknakte lat, en de laatste paal staat scheef
    plank(p, 22, 12, 9, .5); plank(p, 22, 18, 5, .2); p.rect(30, 16, 2, 1, '#f3cc92').rect(31, 17, 2, 1, '#f3cc92').rect(27, 19, 2, 2, '#f3cc92'); for (let y = 0; y < 15; y++) p.rect(37 + (y - 14) * -.35 | 0, 9 + y, 4, 1, '#b67e54').set(37 + (y - 14) * -.35 | 0, 9 + y, '#e8b87e').set(40 + (y - 14) * -.35 | 0, 9 + y, '#7d4c40'); p.rect(41, 8, 4, 1, '#f3cc92'); });
  T.hekpadrechts = ok => doe(64, 28, p => { sectie(p, 26, 6); sectie(p, 42, 6); post(p, 57, 7); if (ok) { sectie(p, 10, 6); post(p, 5, 7); return; } plank(p, 18, 15, 9, -.35); p.rect(16, 14, 2, 2, '#f3cc92'); for (let y = 0; y < 9; y++) p.rect(6, 16 + y, 5, 1, '#b67e54').set(6, 16 + y, '#e8b87e').set(10, 16 + y, '#7d4c40'); p.rect(6, 15, 2, 1, '#f3cc92').rect(9, 14, 2, 2, '#f3cc92').rect(8, 16, 1, 1, '#f3cc92'); });
  // het hek is altijd heel: half afgemaakte hekken zijn afgekeurd. De roze strepen ertussen vertellen genoeg
  bij(T.hekpadlinks(true), 1450, 366, { slag: 1, naam: 'padhek' }); bij(T.hekpadrechts(true), 1530, 366, { slag: 1, naam: 'padhek' });
  // roze slijm, zolang het dorp nog vies is
  const vies = () => !S().schoon && stuk(); bij(doe(66, 40, p => { const s = roze(p); s(6, 20, 9); s(18, 25, 12); s(33, 17, 14); s(50, 23, 8); s(28, 32, 7); [[15, 14, 2], [46, 32, 2], [58, 16, 3], [40, 11, 2]].forEach(([x, y, b]) => p.rect(x, y, b, 2, '#e0509c').set(x, y, '#ffbcd0')); }, false), 1484, 372, { oy: 20, voet: 2, als: vies });
  bij(doe(16, 16, p => { p.rect(5, 2, 6, 3, '#e0509c').rect(4, 4, 3, 7, '#e0509c').rect(9, 4, 2, 5, '#e0509c').rect(4, 11, 2, 3, '#e0509c').rect(5, 2, 3, 1, '#ffbcd0').rect(4, 5, 1, 4, '#ffbcd0'); }, false), 1459, 365, { voet: 366.2, als: vies });

  // ---- een lantaarn die de storm omgooide. Hij hoort niet bij de acht van het dorp en niet bij een klus
  { const l = T.lantaarn(), om = T.om(l), c = doe(58, 26, p => { p.schaduwbol(8, 16, 7, 5, ['#4a2c38', '#6f4846', '#8f6452', '#a87c62'].map(K), 4, .4); const g = om.getContext('2d').getImageData(0, 0, om.width, om.height).data; for (let y = 0; y < om.height; y++) for (let x = 0; x < om.width; x++) { const i = (y * om.width + x) * 4; if (g[i + 3]) p.set(9 + x, 5 + y + Math.round(x * .08), [g[i], g[i + 1], g[i + 2]]); } [[50, 19], [46, 21], [53, 16], [41, 20]].forEach(([x, y], i) => p.rect(x, y, 2, i & 1 ? 1 : 2, '#c8ecec').set(x, y, '#ffffff')); }, false);
    bij(c, 928, 460, { oy: 18, voet: 571, als: stuk, naam: 'omlantaarn' }); bij(doe(18, 8, p => { for (let y = -3; y <= 3; y++) for (let x = -7; x <= 7; x++) { const q = Math.hypot(x / 7, y / 3); if (q <= 1) p.set(8 + x, 4 + y, q > .7 ? '#8f6452' : '#3a2438'); } }, false), 1285, 568, { oy: 4, voet: 2, als: stuk });
    bij(l, 906, 460, { als: heel, slag: 1, naam: 'padlantaarn' }); }

  // ---- in het gras: kleine dingen die iets vertellen. Negen, en niet een op het pad
  const kaars = (p, x, y, h, c, c2) => p.rect(x, y - h, 4, h, c).rect(x, y - h, 1, h, '#ffffff').rect(x + 3, y - h, 1, h, c2).rect(x + 1, y - h - 2, 1, 2, '#3a2438').rect(x - 1, y - 1, 6, 1, c);
  // 1. platte steen met drie stompjes en een krans van madeliefjes: hier speelt een kind
  bij(doe(36, 24, p => { p.schaduwbol(17, 15, 15, 7, ['#454a68', '#5d6480', '#7e869b', '#a3abb5', '#c9d0cc'].map(K), 9, .12); kaars(p, 8, 13, 5, '#fff0c8', '#d8b888'); kaars(p, 15, 12, 8, '#f7d0d8', '#c890a4'); kaars(p, 23, 14, 4, '#fff0c8', '#d8b888'); for (let i = 0; i < 9; i++) { const a = i * .7, x = 17 + Math.cos(a) * 10 | 0, y = 17 + Math.sin(a) * 3 | 0; p.rect(x, y, 2, 1, '#fffaf0').set(x + 1, y, '#f4b63c'); p.set(x + 2, y + 1, '#5a9e50'); } }), 1412, 316, { slag: 1, naam: 'stompjes' });
  // 2. kring van zwammetjes, met platgetrapt gras in het midden
  bij(doe(44, 26, p => { for (let y = -9; y <= 9; y++) for (let x = -17; x <= 17; x++) if (Math.hypot(x / 17, y / 9) < .85 && R(x >> 1, y, 730) > .45) p.set(21 + x, 14 + y, '#8fc85e'); for (let i = 0; i < 11; i++) { const a = i / 11 * 6.28, x = 21 + Math.cos(a) * 18 | 0, y = 14 + Math.sin(a) * 9 | 0, g = i % 3; p.rect(x, y, 2, 3, '#f0e2ea').rect(x - 1 - (g ? 1 : 0), y - 2, g ? 5 : 4, 2, '#e2553f').rect(x, y - 3, 2, 1, '#ff8a5c').set(x + 1, y - 2, '#fff8ec'); } }, false), 1519, 837, { oy: 14, voet: 2, naam: 'kring' });
  // 3. steenmannetje bij de rivier
  bij(doe(20, 26, p => { const t = ['#454a68', '#5d6480', '#7e869b', '#a3abb5', '#d6dcd8'].map(K); [[10, 21, 8, 3], [9, 16, 6, 3], [10, 11, 5, 2], [9, 8, 3, 2], [10, 5, 2, 2]].forEach(([x, y, a, b], i) => p.schaduwbol(x, y, a, b, t, i, .1)); p.rect(5, 22, 4, 1, '#5a9e50'); }), 1546, 322, { slag: 1, naam: 'steenman' });
  // 4. het hol van het konijn. Het konijn zelf staat in 63-pad.js
  bij(T.heuvelhol(), 1346, 609, { oy: 7, voet: 2, naam: 'konijnenhol' });
  // 5. bankje met uitzicht op de vijver. Iemand liet zijn boek open liggen, en een kop
  bij((() => { const b = T.bank(), c = D.mk(34, 22), g = c.getContext('2d'); g.drawImage(b, 0, 4); const v = (k, ...q) => { g.fillStyle = k; g.fillRect(...q); }; v('#4a2438', 8, 8, 12, 5); v('#fff8ec', 9, 8, 5, 4); v('#f0e0c4', 14, 8, 5, 4); v('#b8a08c', 10, 9, 3, 1); v('#b8a08c', 15, 10, 3, 1); v('#a8434a', 13, 7, 1, 6); v('#4a2438', 22, 6, 6, 6); v('#6aa7c8', 23, 7, 4, 4); v('#b4e0ec', 23, 7, 1, 4); v('#7d4c40', 24, 7, 3, 1); return c; })(), 1296, 790, { slag: 1, naam: 'leesbank' });
  // 6. een krukje aan de rivier, met een hengel die nog uitstaat
  bij(doe(44, 30, p => { p.rect(4, 17, 11, 3, '#c08a58').rect(4, 17, 11, 1, '#f3cc92').rect(5, 20, 2, 7, '#7d4c40').rect(12, 20, 2, 7, '#7d4c40').rect(18, 20, 8, 7, '#7e869b').rect(18, 20, 2, 7, '#c9d0cc').rect(18, 19, 8, 2, '#4893b4').rect(20, 17, 3, 3, '#8fb4c8'); for (let i = 0; i < 26; i++) p.rect(14 + i, 18 - (i * .58 | 0), 2, 1, i < 7 ? '#6b4038' : '#c98f5a'); for (let y = 4; y < 22; y++) p.set(41, y, '#e8e4da'); p.rect(40, 21, 3, 2, '#e2553f').rect(40, 23, 3, 1, '#fff8ec'); }), 1546, 630, { ox: 16, slag: 1, naam: 'visplek' });
  // 7. wegwijzer bij de splitsing: naar links de huizen, naar beneden de vis
  bij(doe(34, 38, p => { p.rect(15, 3, 4, 33, '#855340').rect(15, 3, 1, 33, '#c08a58').rect(18, 3, 1, 33, '#54313a').rect(15, 2, 4, 2, '#e0ac74');
    const bord = (y, li) => { for (let j = 0; j < 9; j++) { const z = 4 - Math.abs(j - 4), a = li ? 5 - z : 4, e = li ? 29 : 28 + z; for (let x = a; x <= e; x++) p.set(x, y + j, j === 0 ? '#f3cc92' : j === 8 ? '#a86f4a' : R(x >> 2, y + j, 733) > .8 ? '#d29c66' : '#e8bd84'); } }; bord(6, true); bord(18, false);
    p.tekst(10, 8, ['..rr...', '.rrrr..', 'rrrrrr.', '.wwww..', '.wkww..'], { r: '#a8434a', w: '#fff8ec', k: '#4a2c38' }).rect(21, 10, 5, 1, '#6b4038').rect(20, 10, 1, 1, '#6b4038'); p.tekst(9, 20, ['.bbbb..b', 'bkbbbbbb', 'bbbbbbbb', '.bbbb..b'], { b: '#3f6f98', k: '#fff8ec' });
    for (const [x, h] of [[12, 5], [14, 3], [20, 4], [22, 6]]) p.rect(x, 36 - h, 1, h, MOS[2]).set(x, 35 - h, MOS[4]); }), 1509, 626, { slag: 1, naam: 'wegwijzer' });
  // 8. een nest met drie eitjes op de stronk
  bij(doe(16, 11, p => { for (let y = -3; y <= 3; y++) for (let x = -6; x <= 6; x++) if (Math.hypot(x / 6.4, y / 3.4) <= 1) p.set(8 + x, 6 + y, (x * 3 + y * 5 + 40) % 7 < 2 ? '#e0ac74' : y < -1 ? '#6b4038' : '#a86f4a'); [[5, 4], [8, 3], [10, 5]].forEach(([x, y]) => p.rect(x, y, 2, 2, '#a8dfe8').set(x, y, '#ffffff')); }), 1450, 662, { voet: 670.1, naam: 'nest' });
  // 9. een bootje van schors op de vijver, met een blad als zeil
  { const d = bij(doe(20, 20, p => { p.rect(3, 12, 13, 3, '#855340').rect(3, 12, 13, 1, '#c98f5a').rect(5, 15, 9, 1, '#6b4038').rect(9, 3, 1, 9, '#6b4038'); for (let y = 0; y < 8; y++) p.rect(10, 3 + y, Math.round(Math.sin((y + 1) / 9 * 3.1) * 5), 1, y & 1 ? '#8ace6a' : '#5a9e50'); p.rect(2, 17, 5, 1, '#8fd4d8').rect(11, 17, 6, 1, '#8fd4d8'); }), 1246, 646, { voet: 580, naam: 'schorsboot' }); d.dobber = 1; }

  w.dingen.sort((a, b) => a.voet - b.voet);
  return { bij, heel, stuk };
})();
