// Dag 2: Kaat vertelt over de vijver, en even zie je het. Gloop dronk hem leeg en tilt Mina eruit. Eén beeld van een paar tellen, zonder tekst.
// D.vijverbeeld.open({ klaar }). Loopt vanzelf af, E of spatie gaat ook verder.
D.vijverbeeld = (() => {
  const W = 640, H = 360, N = D.noise, R = D.hash, K = D.kleur, mix = D.mix, klem = (v, a, b) => Math.max(a, Math.min(b, v)), glad = u => u * u * (3 - 2 * u), DUUR = 6.4;
  let t = 0, klaar = null, B = null, sein = 0; const uit = { aan: false };
  const trap = (l, u, x, y) => l[klem(Math.floor(u * l.length + ((x + y) & 1 ? .16 : -.16)), 0, l.length - 1)], ei = (p, x, y, rx, ry, k) => { for (let j = Math.ceil(-ry); j <= ry; j++) { const b = rx * Math.sqrt(Math.max(0, 1 - (j / ry) ** 2)); for (let i = Math.ceil(-b); i <= b; i++) { const q = typeof k === 'function' ? k(i, j) : k; if (q) p.set(x + i, y + j, q); } } };
  // een arm of been: een lijn met dikte, het licht komt van linksboven
  const tak = (p, l, k, licht, donker) => { for (let n = 0; n < l.length - 1; n++) { const [a, b, r] = l[n], [c, d, q] = l[n + 1], m = Math.ceil(Math.hypot(c - a, d - b) * 1.5); for (let i = 0; i <= m; i++) { const u = i / m, s = r + (q - r) * u; ei(p, Math.round(a + (c - a) * u), Math.round(b + (d - b) * u), s, s, (x, y) => x + y < -s * .7 ? licht : x + y > s * .8 ? donker : k); } } };
  const GRAS = ['#2f6b4c', '#3f8550', '#57a052', '#79ba58', '#a0d164'].map(K), MOD = ['#33202f', '#452b38', '#5b3a40', '#74503f', '#8f684c', '#ab8560'].map(K), WAT = ['#1f4f86', '#2d6ea6', '#4796c4', '#79c0dc', '#b6e6f0'].map(K);
  const BAK = { x: 322, y: 236, a: 276, b: 118 };   // de vijver zonder water

  const wr0 = (a, b) => Math.hypot(a, b) || 1, verf = () => { const p = new D.Doek(W, H);
    // lucht, bosrand en de overkant
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { let k;
      const bos = 40 + (N(x / 26, 3, 4) - .5) * 34 + (N(x / 7, 9, 4) - .5) * 9, wei = 74 + (N(x / 60, 1, 7) - .5) * 9;
      if (y < bos) k = trap(['#8fd0e6', '#a9dcea', '#c6e8e6', '#e4f0d4'].map(K), y / 62, x, y);
      else if (y < wei) { const n = N(x / 6, y / 5, 12), d = (y - bos) / 26; k = trap(['#7db489', '#5f9c7c', '#478270', '#366a66'].map(K), klem(d * .75 + (.5 - n) * .7, 0, .99), x, y); }
      else { const n = N(x / 11, y / 5, 21), d = (y - wei) / 270; k = trap(GRAS, klem(.72 - d * .5 + (n - .5) * .5, 0, .99), x >> 1, y >> 1); }
      p.set(x, y, k); }
    // de bak: een rand van aarde, dan modder in lagen naar beneden, met een laatste beetje water
    for (let y = 100; y < H; y++) for (let x = 0; x < W; x++) { const a = (x - BAK.x) / BAK.a, b = (y - BAK.y) / BAK.b, h = Math.atan2(b, a), r = Math.hypot(a, b) / (1 + (N(Math.cos(h) * 4 + 9, Math.sin(h) * 4 + 9, 6) - .5) * .13); if (r > 1) continue;
      const achter = b < 0, diep = 1 - r, n = N(x / 9, y / 3.4, 31), laag = (diep * 9 + n * .9) % 1;
      let k; if (diep < .035) k = trap(['#3a2433', '#5b3a40', '#8f684c', '#c8a070'].map(K), klem(.5 + b * .7, 0, .99), x, y); else { const licht = klem(.08 + diep * .95 * (1 - glad(klem(b * 1.3 + .3, 0, 1))) + glad(klem(b * 1.3 + .3, 0, 1)) * (.34 + diep * .12) + (n - .5) * .36 + (laag < .14 ? -.14 : 0), 0, .99); k = trap(MOD, licht, x, y); }
      const wx = (x - 322) / 214, wy = (y - 286) / 47, wr = Math.hypot(wx, wy) / (1 + (N(wx / (wr0(wx, wy)) * 3 + 9, wy / wr0(wx, wy) * 3 + 9, 5) - .5) * .22);
      if (wr < 1 && r < .95) { k = wr > .975 ? K('#2a1a2c') : wr > .955 ? K('#b6e6f0') : trap(WAT, klem(.34 + (N(x / 34, y / 3, 41) - .5) * 1.05 + wy * .1, 0, .99), x >> 1, y); }
      p.set(x, y, k); }
    // graspollen over de rand
    for (let i = 0; i < 150; i++) { const h = R(i, 1, 51) * 6.283, x = BAK.x + Math.cos(h) * BAK.a * 1.0, y = BAK.y + Math.sin(h) * BAK.b * 1.01; if (y > H + 4 || y < 100) continue; for (let j = 0; j < 5; j++) { const l = 4 + R(i, j, 52) * 6 | 0, u = R(i, j, 53) - .5; for (let q = 0; q < l; q++) p.set(x + j * 2 - 4 + u * q * .7, y + 2 - q, GRAS[klem(1 + (q / l * 3.4 | 0), 0, 4)]); } }
    for (let i = 0; i < 70; i++) { const x = R(i, 1, 61) * W, y = 86 + R(i, 2, 61) * 270, a = (x - BAK.x) / BAK.a, b = (y - BAK.y) / BAK.b; if (Math.hypot(a, b) < 1.1) continue; if (i % 3) { p.set(x, y - 1, GRAS[4]); p.set(x + 1, y, GRAS[1]); } else { const k = ['#fff4e0', '#ffd860', '#ff9cb8'][i % 9 / 3 | 0]; p.rect(x - 1, y, 3, 1, k); p.rect(x, y - 1, 1, 3, k); p.set(x, y, '#e8923c'); } }
    // de waslijn van Kaat. Er zijn elf knijpers, en één laken hangt nog maar half
    const paal = x => p.rect(x, 34, 4, 62, '#8a5a40').rect(x, 34, 1, 62, '#c48c5c').rect(x + 3, 34, 1, 62, '#543240').rect(x - 5, 38, 14, 3, '#8a5a40').rect(x - 5, 38, 14, 1, '#c48c5c'); paal(48); paal(250);
    const lijn = x => 41 + Math.round(Math.sin((x - 50) / 202 * Math.PI) * 5); for (let x = 50; x < 252; x++) p.set(x, lijn(x), '#efe2cc');
    const doek = (x, b, h, l) => { for (let i = 0; i < b; i++) { const s = Math.sin(i / 2.8), o = Math.round(Math.sin(i / b * 3) * 1.4); for (let j = 0; j < h + o; j++) p.set(x + i, lijn(x + i) + 1 + j, K(l[s > .45 ? 0 : s < -.55 || j > h + o - 2 ? 2 : 1])); } for (const i of [2, b - 4]) p.rect(x + i, lijn(x + i) - 2, 2, 5, '#e0a860'); };
    doek(60, 38, 31, ['#ffffff', '#f0ecf0', '#c4bcd4']); doek(104, 20, 22, ['#f8d488', '#f0bd6a', '#c48a50']); doek(130, 26, 26, ['#94c8b0', '#5a9b7c', '#3f7466']); doek(162, 14, 17, ['#ff9cac', '#d8606c', '#a8434a']);
    for (let i = 0; i < 27; i++) for (let j = 0; j < 30 - i * .4; j++) p.set(184 + i * .5 + j * .15, lijn(184) + 1 + j + i * .85, K(i % 7 < 2 ? '#c4bcd4' : i % 7 < 4 ? '#ffffff' : '#f0ecf0')); p.rect(186, lijn(186) - 2, 2, 5, '#e0a860');
    // de wasmand is omgevallen
    ei(p, 130, 104, 14, 7, (x, y) => (x + 40 >> 1) + (y + 20 >> 1) & 1 ? '#c98f5a' : '#a06a44'); ei(p, 142, 104, 5, 6, '#5a3a40'); p.rect(145, 105, 16, 4, '#f0ecf0').rect(147, 109, 17, 1, '#c4bcd4');
    // riet links, en leliebladen die op de modder zijn gezakt
    for (let i = 0; i < 11; i++) { const x = 56 + i * 7 + R(i, 1, 71) * 5, y = 262 + R(i, 2, 71) * 22 - i * 2, l = 60 + R(i, 3, 71) * 44, u = (R(i, 4, 71) - .4) * .3; for (let q = 0; q < l; q++) p.rect(x + u * q * q / l, y - q, 2, 1, q % 11 === 9 ? '#2f6b4c' : '#57a052').set(x + u * q * q / l, y - q, '#8cc860'); if (i % 3 === 1) { const a = x + u * l; p.rect(a - 1, y - l - 13, 5, 14, '#7a4a38').rect(a - 1, y - l - 13, 1, 14, '#b07850').rect(a + 1, y - l - 17, 1, 4, '#57a052'); } }
    const blad = (x, y, a, hang) => ei(p, x, y, a, a * .42, (i, j) => i > a * .1 && Math.abs(j) < i * .22 ? hang : i * -.4 - j > a * .24 ? '#9ad468' : j > a * .26 ? '#2f6b4c' : (i + 60) % 7 === 0 ? '#3f8550' : '#57a052'); blad(486, 214, 17, '#5b3a40'); blad(158, 214, 15, '#5b3a40'); blad(464, 296, 18, '#2d6ea6'); blad(178, 304, 21, '#2d6ea6'); blad(534, 236, 13, '#5b3a40');
    p.rect(182, 292, 6, 3, '#ffd0e0').rect(180, 294, 10, 3, '#ff9cc0').rect(184, 290, 2, 3, '#fff4f8').rect(184, 294, 2, 2, '#ffd860');
    return p.klaar(); };

  // Gloop, bol van het water. Je kijkt een beetje door hem heen: er zit een vis in, en een leliestengel
  const GX = 322, GY = 206, SL = ['#6a1862', '#8f2478', '#b8378c', '#e0509c', '#f56caa', '#ff8fc0', '#ffbcd6'].map(K), BL = ['#27407e', '#2d62a4', '#3d88c0', '#62b0d6', '#96d6e8', '#c8f0f4'].map(K);
  const bol = f => { const b = 236, h = 216, p = new D.Doek(b, h), cx = b / 2, cy = 116, rx = 104 + f * 1.5, ry = 92 - f * 1.5;
    for (let y = 0; y < h; y++) for (let x = 0; x < b; x++) { const a = (x - cx) / rx, q = (y - cy) / ry, on = q > 0 ? 1 + q * .1 : 1 + q * .05, r = Math.hypot(a / on, q > 0 ? q * 1.02 : q); if (r > 1) continue;
      const z = Math.sqrt(1 - r * r), l = klem((-a * .46 - q * .62 + z * .62 + .5) / 1.62, 0, .99), peil = cy - 26 + Math.sin(x / 17 + f * 2) * 2.4, water = y > peil && r < .93;
      let k; if (water) k = y < peil + 2 ? K('#e8fbfa') : trap(BL, klem(l * .96 - .02 + (N(x / 22, y / 9, 8) - .5) * .2, 0, .99), x, y); else k = trap(SL, l * (r > .93 ? .82 : 1), x, y);
      if (r > .985) k = SL[0]; else if (!water && r > .93 && y > peil) k = trap(SL, l * .8, x, y); p.set(x, y, k); }
    // in hem: een vis die verbaasd kijkt, een blad aan een steel, belletjes
    const vx = cx + 44, vy = cy + 40; ei(p, vx, vy, 15, 7, (i, j) => j < -3 ? '#ffc070' : j > 3 ? '#c85c3c' : '#f0904c'); for (let i = 0; i < 9; i++) p.rect(vx + 13 + i, vy - i * .8, 1, i * 1.6 + 1, i > 6 ? '#ffc070' : '#d86c40'); p.rect(vx - 9, vy - 3, 4, 4, '#fffdf0').rect(vx - 9, vy - 2, 2, 2, '#1c2440').rect(vx - 2, vy - 9, 7, 3, '#d86c40');
    for (let i = 0; i < 44; i++) p.rect(cx - 56 + Math.sin(i / 9) * 4, cy + 62 - i, 2, 1, '#2f7a5a'); ei(p, cx - 56, cy + 17, 13, 5, (i, j) => j < -1 ? '#8cc860' : '#3f8a58');
    for (const [x, y, s] of [[22, 12, 3], [27, 2, 2], [-22, 58, 3], [-16, 46, 2], [64, 22, 2], [4, 66, 2]]) { ei(p, cx + x, cy + y, s, s, '#c8f0f4'); p.set(cx + x - 1, cy + y - 1, '#ffffff'); }
    // glans
    ei(p, cx - 50, cy - 55, 15, 7, (i, j) => j + i * .4 < 5 ? '#ffe4ee' : '#ffbcd6'); ei(p, cx - 70, cy - 36, 4, 5, '#ffe4ee'); for (let i = 0; i < 40; i++) { const a = .5 + i / 40 * .9; p.rect(cx + Math.cos(a) * rx * .88, cy + Math.sin(a) * ry * .88, 2, 1, '#96d6e8'); }
    return p.klaar(); };
  // zijn gezicht: ogen omhoog, naar haar. Wangen vol
  const gezicht = (g, x, y, dicht) => { const v = (k, a, b, c, d) => { g.fillStyle = k; g.fillRect(x + a, y + b, c, d); };
    for (const s of [-1, 1]) { const a = s * 30 - 11; if (dicht) { v('#6a1862', a - 1, 12, 24, 3); v('#6a1862', a - 2, 10, 3, 3); v('#6a1862', a + 21, 10, 3, 3); continue; } v('#6a1862', a + 2, -5, 18, 31); v('#6a1862', a - 1, -2, 24, 25); v('#fffdf0', a + 3, -3, 16, 27); v('#fffdf0', a + 1, 0, 20, 21); v('#d8cce4', a + 3, 21, 16, 2); v('#1c2440', a + 5, -2, 12, 13); v('#1c2440', a + 4, 0, 14, 9); v('#ffffff', a + 6, 0, 4, 4); v('#4a5a94', a + 12, 6, 3, 3); }
    v('#ffbcd6', -56, 28, 13, 5); v('#ffbcd6', 44, 28, 13, 5); v('#6a1862', -7, 33, 14, 3); v('#6a1862', -10, 31, 4, 3); v('#6a1862', 6, 31, 4, 3); };
  // zijn twee armen van slijm, die haar vasthouden
  const arm = s => { const p = new D.Doek(70, 84), q = x => s < 0 ? x : 69 - x; tak(p, [[q(22), 74, 13], [q(16), 50, 10], [q(28), 34, 8], [q(46), 31, 8]], s < 0 ? '#ff8fc0' : '#f56caa', s < 0 ? '#ffbcd6' : '#ff8fc0', s < 0 ? '#f56caa' : '#e0509c'); ei(p, q(14), 45, 2, 6, '#ffbcd6'); ei(p, q(45), 27, 4, 1, '#ffbcd6'); const kaal = p.d.slice(); p.rand(.3); for (let y = 0; y < 84; y++) for (let x = 0; x < 70; x++) { const o = (y * 70 + x) * 4, d = Math.hypot(((s < 0 ? -78 : 8) + x) / 104, (y - 130) / 92); if (d > .96) continue; for (let n = 0; n < 4; n++) p.d[o + n] = kaal[o + n]; if (d < .8 + (((x >> 1) + (y >> 1)) & 1) * .06) p.d[o + 3] = 0; } return p.klaar(); };

  // Mina, vijf jaar, drijfnat. Haar strik is ze kwijt
  const mina = () => { const p = new D.Doek(96, 124), cx = 48, HAAR = ['#4a2348', '#6e3260', '#96477a', '#c06a96'], HUID = '#e2a07c', HL = '#f6c49c', HD = '#b87460';
    // natte slierten achter
    for (const [x, l, u] of [[-23, 40, -2], [-19, 47, -1], [-14, 43, 0], [23, 41, 2], [18, 48, 1], [13, 42, 0]]) tak(p, [[cx + x, 30, 5], [cx + x + u, 30 + l * .6, 4], [cx + x + u * 2, 30 + l, 1.5]], HAAR[1], HAAR[2], HAAR[0]);
    // benen in een natte broek, laarzen uit: blote voeten
    for (const s of [-1, 1]) { tak(p, [[cx + s * 9, 82, 8], [cx + s * 11, 94, 7], [cx + s * 11, 102, 6]], '#a8434a', '#cc6266', '#7c2f42'); tak(p, [[cx + s * 11, 104, 4], [cx + s * 12, 111, 4], [cx + s * 15, 113, 4]], HUID, HL, HD); }
    // trui, plakt aan haar lijf
    for (let y = 54; y < 86; y++) { const b = 15 + (y - 54) * .17 + Math.sin(y / 5) * .8; for (let x = Math.ceil(-b); x <= b; x++) { const pl = Math.sin(x / 3.4 + y / 9); p.set(cx + x, y, x < -b + 3 ? '#ffd890' : x > b - 4 || y > 82 ? '#b97a48' : pl > .82 ? '#cf9750' : '#e4ad5c'); } } p.rect(cx - 9, 54, 18, 2, '#ffd890');
    // armen wijd: ze houdt zich vast aan het slijm
    tak(p, [[cx - 15, 61, 6], [cx - 26, 70, 5.5], [cx - 32, 76, 5]], '#e4ad5c', '#ffd890', '#b97a48'); tak(p, [[cx + 15, 61, 6], [cx + 26, 70, 5.5], [cx + 32, 76, 5]], '#e4ad5c', '#ffd890', '#b97a48'); ei(p, cx - 36, 80, 5, 4, HUID); ei(p, cx + 36, 80, 5, 4, HUID); p.rect(cx - 39, 77, 4, 2, HL).rect(cx + 33, 77, 4, 2, HL);
    // hoofd
    p.rect(cx - 5, 48, 10, 8, HD); ei(p, cx, 31, 22, 21, (x, y) => x * .5 + y * .8 > 15 ? HD : x * .6 + y < -12 ? HL : HUID);
    for (const s of [-1, 1]) { const a = cx + s * 9; p.rect(a - 4, 27, 8, 11, '#fffdf0').rect(a - 3, 26, 6, 1, '#fffdf0').rect(a - 4, 25, 8, 1, '#4a2348').rect(a - 5, 26, 1, 3, '#4a2348').rect(a + 4, 26, 1, 3, '#4a2348').rect(a - 2, 29, 5, 8, '#3a2440').rect(a - 1, 29, 2, 3, '#ffffff').rect(a + 1, 34, 1, 2, '#8a5a90'); p.rect(cx + s * 15 - 3, 39, 6, 3, '#f08a80'); }
    p.rect(cx - 1, 38, 3, 2, HD).rect(cx - 4, 44, 9, 4, '#7c2f42').rect(cx - 3, 43, 7, 1, '#7c2f42').rect(cx - 3, 44, 7, 1, '#fff4e8').rect(cx - 2, 47, 5, 1, '#e0707c');
    // haar plat op haar voorhoofd, in punten, met een streep licht
    ei(p, cx, 20, 24, 16, (x, y) => y > -3 + Math.abs(x) * .22 && Math.abs(x) < 20 ? null : x * .5 + y < -11 ? HAAR[3] : x * .6 + y > 9 ? HAAR[1] : (x + 40) % 8 === 0 ? HAAR[1] : HAAR[2]);
    for (const [x, l] of [[-19, 15], [-14, 6], [-8, 3], [-3, 7], [3, 3], [9, 5], [14, 3], [19, 16]]) for (let j = 0; j < l; j++) { const b = Math.max(1, 6 - j * .55); p.rect(cx + x - b / 2, 16 + j, b, 1, HAAR[2]); p.set(cx + x + b / 2, 16 + j, HAAR[1]); }
    p.rect(cx - 14, 11, 9, 2, '#e4a0c0').rect(cx - 16, 13, 3, 2, '#e4a0c0');
    p.rand(.3); return p.klaar(); };

  const strik = () => { const p = new D.Doek(32, 18); p.tekst(2, 2, ['.rrr..........rrr..', 'rRRrrr......rrrRRr.', 'rRRRRrrkkkkrrRRRRr.', 'rrRRRRrkeekrRRRRrr.', '.rrrrrrkkkkrrrrrr..', '..rrrr.rrrr.rrrr...', '......rr..rr.......'], { r: '#c8404e', R: '#ff8a94', k: '#8e2c44', e: '#ffb4b8' }); p.rand(.3); return p.klaar(); };
  const visje = () => { const p = new D.Doek(34, 18); ei(p, 14, 9, 11, 5, (x, y) => y < -2 ? '#e4eef4' : y > 2 ? '#7c90b4' : '#acc4d8'); for (let i = 0; i < 7; i++) p.rect(24 + i, 9 - i * .7, 1, i * 1.4 + 1, '#7c90b4'); p.rect(6, 7, 3, 3, '#fffdf0').rect(6, 8, 2, 2, '#1c2440').rect(12, 4, 6, 1, '#7c90b4'); p.rand(.3); return p.klaar(); };
  const opzet = () => B ||= { grond: verf(), bol: [bol(0), bol(1)], arm: [arm(-1), arm(1)], mina: mina(), strik: strik(), vis: visje() };

  const dicht = () => { uit.aan = false; const f = klaar; klaar = null; f?.(); };
  return Object.assign(uit, { open: (o = {}) => { klaar = o.klaar || null; t = 0; sein = 0; uit.aan = true; opzet(); }, dicht: () => { uit.aan = false; klaar = null; }, staat: () => ({ t }), klaarNu: () => t > 1.2,
    stap: dt => { t += dt; for (const [n, wat] of [[.15, 'plons'], [1.6, 'klont'], [3.4, 'plons']]) if (t > n && sein < n) { sein = n; D.motor.klank[wat]?.(); } if (t > DUUR) dicht(); },
    toets: k => { if (t > 1.2 && (k === 'e' || k === ' ' || k === 'enter' || k === 'escape')) dicht(); }, muis: (x, y, s) => { if (s === 'neer' && t > 1.2) dicht(); },
    teken: g => { const b = opzet(), M = D.motor, f = Math.sin(t * 2.6) > 0 ? 1 : 0, op = Math.round(glad(klem(t / 1.8, 0, 1)) * 16 + Math.sin(t * 2.6) * 1.2); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.imageSmoothingEnabled = false; g.drawImage(b.grond, 0, 0);
      const v = (k, x, y, w, h) => { g.fillStyle = k; g.fillRect(Math.round(x), Math.round(y), w, h); };
      // Kaat komt aanrennen, langs haar was
      { const u = klem(t / 4.4, 0, 1), k = M.wie.kaat, l = (k.echt || k.beeld).rechts, c = l[Math.floor(u < 1 ? t * 9 : 0) % l.length], x = Math.round(176 + u * 74), y = 108 - (u < 1 ? Math.abs(Math.sin(t * 14)) * 2 | 0 : 0), h = D.hoeden[k.eigen]; v('rgba(27,42,70,.3)', x - 9, 107, 19, 3); g.drawImage(c, x - (c.width >> 1), y - c.height + 1); if (h) g.drawImage(h, x - (h.width >> 1), y - c.height - 5); }
      // het restje water rimpelt, en de strik drijft
      for (let i = 0; i < 3; i++) { const q = (t * .42 + i / 3) % 1, rx = 100 + q * 100, ry = 20 + q * 22; g.globalAlpha = .6 * (1 - q); g.fillStyle = '#d9f2ee'; for (let j = 0; j < 90; j++) { const a = j / 90 * 6.283; if (j % 9 > 5) continue; const x = 322 + Math.cos(a) * rx, y = 288 + Math.sin(a) * ry; if (y < 332) g.fillRect(x | 0, y | 0, 4, 1); } } g.globalAlpha = 1;
      const sy = 306 + Math.round(Math.sin(t * 1.9)); v('rgba(20,40,80,.4)', 394, sy + 15, 26, 3); g.drawImage(b.strik, 388 + Math.round(t * 1.4), sy);
      { const q = (t * .9) % 1.6, z = q < .5 ? Math.sin(q / .5 * Math.PI) * 12 : 0; v('rgba(27,16,38,.4)', 520, 262, 22, 3); g.save(); g.translate(531, 258 - Math.round(z)); if (q < .25) g.scale(1, -1); g.drawImage(b.vis, -17, -9); g.restore(); }
      // Gloop
      
      const gy = GY - 106 - (op >> 1), my = gy - 62; g.drawImage(b.bol[f], GX - 118, gy); g.drawImage(b.arm[0], GX - 78, my + 48); g.drawImage(b.mina, GX - 48, my); g.drawImage(b.arm[0], 28, 0, 42, 50, GX - 50, my + 48, 42, 50); g.drawImage(b.arm[1], GX + 8, my + 48);
      // het water staat tegen hem aan
      for (let x = -76; x <= 76; x += 2) { const y = Math.round(281 + Math.sqrt(1 - (x / 80) ** 2) * 11 - (op >> 1) * .4); g.drawImage(b.grond, GX + x, y, 2, 24, GX + x, y, 2, 24); v((x + 200 + t * 9 | 0) % 17 < 10 ? '#d9f2ee' : '#79c0dc', GX + x, y - 1, 2, 2); if ((x + 400 - t * 7 | 0) % 23 < 9 && Math.abs(x) < 64) v('#79c0dc', GX + x, y + 5, 2, 1); }
      gezicht(g, GX, GY - 26 - (op >> 1), t % 3.1 > 2.94);
      // het water loopt uit haar haar en haar trui, en langs zijn bol
      for (let i = 0; i < 16; i++) { const q = (t * (.8 + R(i, 1, 81) * .5) + R(i, 2, 81)) % 1, x = GX - 28 + R(i, 3, 81) * 56 + (i & 1 ? (i % 4 - 2) * 4 : 0), y0 = my + (i % 3 ? 88 : 104), y = y0 + q * q * 60; if (y > my + 80) v(q > .8 ? '#e8fbfa' : '#8fd4e8', x, y, 2, q > .5 ? 4 : 3); }
      const in_ = klem(1 - t / .45, 0, 1), uit_ = klem((t - DUUR + .4) / .4, 0, 1), z = Math.max(in_, uit_); if (z > 0) { g.globalAlpha = Math.ceil(z * 5) / 5; g.fillStyle = '#1c0d22'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; } } });
})();
if (!D.motor.SCHERMEN.includes('vijverbeeld')) D.motor.SCHERMEN.push('vijverbeeld');
