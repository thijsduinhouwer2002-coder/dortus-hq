// Meubels voor binnen. Zelfde blik als buiten: licht bovenvlak, voorvlak, donkere rechterkant.
D.M = {};
{
  const M = D.M;
  const L = (c, t = .3) => D.mix(typeof c === 'string' ? K(c) : c, [255, 240, 200], t), S = (c, t = .3) => D.mix(typeof c === 'string' ? K(c) : c, [50, 30, 90], t);
  // houtsoorten: licht, bovenvlak, voorvlak, donkere kant, naad
  const EIK = { l: '#f3cc92', t: '#e0ac74', v: '#c08a58', d: '#855340', n: '#6b4038' };
  const NOOT = { l: '#e0ac74', t: '#c08a58', v: '#a86f4a', d: '#6b4038', n: '#5a3228' };
  const PALIS = { l: '#c08a58', t: '#a86f4a', v: '#855340', d: '#54313a', n: '#4a2826' };
  const STEEN = { l: '#c9c8c6', t: '#b1b2b8', v: '#9294a4', d: '#777a90', n: '#4d4a63' };
  const IJZER = { l: '#c9d0cc', t: '#7e869b', v: '#5d6480', d: '#3d3752', n: '#2a2440' };
  const DIEP = '#3b2432';

  // vlak hout met een paar nerven
  const vlak = (p, x, y, w, h, c, s = 1) => { p.rect(x, y, w, h, c); const a = S(c, .16), b = L(c, .16); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const q = R((x + i) / 5 | 0, y + j, s); if (q > .86) p.set(x + i, y + j, a); else if (q < .08) p.set(x + i, y + j, b); } };
  // doos: t rijen bovenvlak, h rijen voorkant, rechts 2 donker
  const doos = (p, x, y, w, t, h, k = NOOT, kant = 2) => {
    if (t) { vlak(p, x, y, w, t, k.t, 3); p.rect(x, y, w, 1, k.l); }
    vlak(p, x, y + t, w, h, k.v, 5); p.rect(x, y + t, w, 1, k.l).rect(x, y + t + 1, 1, h - 1, L(k.v, .22)).rect(x, y + t + h - 1, w, 1, k.n);
    if (kant) p.rect(x + w - kant, y + t + 1, kant, h - 1, k.d);
  };
  const poot = (p, x, y, w, h, k = NOOT) => p.rect(x, y, w, h, k.v).rect(x, y, 1, h, k.l).rect(x + w - 1, y, 1, h, k.n);
  // paneel: verdiept vak in een deur of lade
  const paneel = (p, x, y, w, h, k = NOOT) => p.rect(x, y, w, h, k.n).rect(x + 1, y + 1, w - 1, h - 1, k.l).rect(x + 1, y + 1, w - 2, h - 2, k.v);
  const ovaal = (p, cx, cy, rx, ry, c) => { if (rx === (rx | 0)) rx += .35; if (ry === (ry | 0)) ry += .35; for (let y = Math.ceil(-ry); y <= ry; y++) for (let x = Math.ceil(-rx); x <= rx; x++) { const r = Math.hypot(x / rx, y / ry); if (r <= 1) { const q = typeof c === 'function' ? c(x, y, r) : c; if (q) p.set(cx + x, cy + y, q); } } };
  const lijn = (p, x0, y0, x1, y1, c, d = 1) => { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1); for (let i = 0; i <= n; i++) p.rect(Math.round(x0 + (x1 - x0) * i / n), Math.round(y0 + (y1 - y0) * i / n), d, d, c); };
  const knop = (p, x, y) => { p.rect(x, y, 2, 2, '#c47a30'); p.set(x, y, '#ffe58a'); };
  // spullen in het klein
  const kaars = (p, x, y, h = 6, aan = true) => { p.rect(x, y - h, 3, h, '#fff4e0').rect(x + 2, y - h + 1, 1, h - 1, '#d9b8a0'); if (!aan) { p.set(x + 1, y - h - 1, '#6b4038'); return; } p.rect(x, y - h - 4, 3, 3, '#f0823c').rect(x + 1, y - h - 5, 1, 4, '#ffd772'); p.set(x + 1, y - h - 2, '#fff6cf'); p.set(x + 1, y - h - 1, '#6b4038'); };
  const mok = (p, x, y, b = 1) => { p.rect(x, y, 6, 7, '#a86f4a').rect(x, y, 1, 7, '#e0ac74').rect(x + 5, y, 1, 7, '#6b4038').rect(x, y + 5, 6, 1, '#777a90').rect(x + 6, y + 2, 2, 1, '#855340').rect(x + 7, y + 2, 1, 4, '#855340').rect(x + 6, y + 5, 1, 1, '#855340'); if (b) p.rect(x, y - 2, 6, 2, '#fff8ec').rect(x + 1, y - 3, 3, 1, '#fff8ec').rect(x + 1, y, 1, 1, '#fff8ec'); };
  const potje = (p, x, y, c, w = 6, h = 8, dop = '#f7ecd4') => { p.rect(x, y + 3, w, h - 3, c).rect(x + 1, y + 2, w - 2, 1, S(c, .3)).rect(x + w - 1, y + 3, 1, h - 3, S(c, .4)).rect(x, y + 3, 1, h - 4, L(c, .55)).rect(x + 1, y, w - 2, 2, dop).rect(x + 1, y + 1, w - 2, 1, S(dop, .22)).rect(x + 2, y + 5, w - 4, 2, '#fff8ec').rect(x + 1, y + h - 1, w - 1, 1, S(c, .25)); };
  const JAM = '#e0568f';
  const fles = (p, x, y, c, h = 12) => { p.rect(x, y + 5, 5, h - 5, c).rect(x + 1, y + 1, 3, 4, c).rect(x + 1, y, 3, 1, '#e0ac74').rect(x + 4, y + 5, 1, h - 5, S(c, .4)).rect(x, y + 6, 1, h - 8, L(c, .55)); p.rect(x + 1, y + h - 4, 3, 2, '#f7ecd4'); };
  const brood = (p, x, y, w = 12, h = 7) => { ovaal(p, x + w / 2, y + h / 2, w / 2, h / 2, (a, b) => { const t = -a / w - b / h * 1.6; return t > .55 ? '#f4c97c' : t > .05 ? '#dc9a4e' : t > -.45 ? '#c47a30' : '#96532f'; }); for (let i = 1; i < w / 4; i++) lijn(p, x + i * 4 - 1, y + 2, x + i * 4 - 2, y + 4, '#ffe2a4'); };
  const bord = (p, x, y) => ovaal(p, x, y, 5, 3, (a, b, r) => r > .72 ? (a + b < 0 ? '#fff8ec' : '#d8cbd6') : '#ece0dc');
  const vuur = (p, x, y, w, h, s = 1) => { const T = [[.5, .3, 1], [.24, .22, .68], [.77, .22, .76], [.08, .12, .38], [.93, .1, .4]]; [['#c8432f', 1], ['#f0823c', .8], ['#ffc04c', .56], ['#fff0a8', .28]].forEach(([c, q]) => T.forEach(([a, b, t], n) => { const hh = h * t * (q * .85 + .15); for (let j = 0; j < hh; j++) { const u = j / hh, W = w * b * q * Math.sqrt(1 - u) * (u < .2 ? .85 + u : 1.05), k = Math.sin(j * .55 + n * 2 + s) * u * 1.6; for (let i = Math.ceil(-W); i <= W; i++) { const X = Math.round(x + w * a + i + k); if (X >= x && X < x + w) p.set(X, y - 1 - j, c); } } })); };
  // uitgebrand vuur: een laag hoopje donkerrood gloeiende kolen
  const kolen = (p, x, y, w, h = 5, s = 1) => { for (let i = 0; i < w; i++) { const t = Math.round(h * Math.sqrt(Math.max(0, 1 - ((i - w / 2 + .5) / (w / 2 + .5)) ** 2)) + R(i >> 1, 2, s) * 1.6 - .8); for (let j = 0; j < t; j++) { const rij = j / 3 | 0, u = i + rij * 2, q = R(u / 4 | 0, rij, s + 3), v = j % 3; p.set(x + i, y - 1 - j, u % 4 === 3 || v === 0 && u % 4 !== 1 ? '#3a1c2c' : q > .6 ? (v === 2 ? '#c8432f' : '#a8343a') : q > .25 ? (v === 2 ? '#8a2f3a' : '#6e2a38') : v === 2 ? '#6b4454' : '#4a2a3c'); } } };
  const blok = (p, x, y, w) => { p.rect(x, y, w, 4, '#6b4038').rect(x, y, w, 1, '#a86f4a').rect(x, y, 3, 4, '#e0ac74').rect(x + 1, y + 1, 1, 2, '#a86f4a'); };
  const stenen = (p, x, y, w, h, s, k = ['#777a90', '#9294a4', '#b1b2b8'], v = '#4d4a63') => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const r = j / 6 | 0, u = i + (r & 1) * 5, n = u / 10 | 0, q = R(n, r, s); p.set(x + i, y + j, j % 6 === 5 || u % 10 === 9 ? v : j % 6 === 0 || u % 10 === 0 ? L(k[q > .6 ? 2 : 1], .16) : i > w - 4 ? k[0] : k[q > .7 ? 2 : q > .22 ? 1 : 0]); } };
  const boeken = (p, x, y, w, h, s) => { const C = ['#a8434a', '#4c8fb0', '#4f9a50', '#e2a23c', '#6b5a94', '#c4638f', '#3f6d78']; let i = 0, n = 0; while (i < w - 2) { const b = 3 + (R(n * 37 + 5, s * 53, 8) * 2 | 0), hh = h - (R(n * 29 + 3, s * 41, 9) * 4 | 0), c = C[R(n * 91 + 17, s * 67, 10) * 7 | 0]; if (i + b > w) break; if (R(n * 13, s * 31, 11) > .9 && i) { i += 3; n++; continue; } p.rect(x + i, y + h - hh, b, hh, c).rect(x + i, y + h - hh, 1, hh, L(c, .4)).rect(x + i + b - 1, y + h - hh, 1, hh, S(c, .4)); if (n % 3 !== 1) p.rect(x + i + 1, y + h - hh + 1 + n % 3, b - 2, 1 + (n & 1), '#ffe58a'); i += b; n++; } };
  // open kast: kroon boven, planken, donkere binnenkant, pootjes; geeft de y van elke plank
  const kast = (p, x, y, w, h, vakken, k = NOOT) => { doos(p, x, y, w, 5, h - 7, k, 3); p.rect(x + 1, y + h - 2, 5, 2, k.n).rect(x + w - 6, y + h - 2, 5, 2, k.n); const y0 = y + 8, H = h - 13, u = H / vakken, uit = []; p.rect(x + 3, y0, w - 7, H, DIEP).rect(x + 3, y0, w - 7, 2, '#2a1a2c'); for (let i = 1; i <= vakken; i++) { const Y = Math.round(y0 + u * i) - 2; p.rect(x + 3, Y, w - 7, 2, k.v).rect(x + 3, Y, w - 7, 1, k.l); uit.push(Y); } return uit; };

  // ---- slapen ----
  M.bed = (kleur = '#4c8fb0', ruit = true) => doe(46, 62, p => {
    const a = K(kleur), w = K('#fff4e0');
    doos(p, 3, 2, 40, 3, 15, NOOT); paneel(p, 7, 7, 14, 8); paneel(p, 24, 7, 14, 8); p.rect(2, 2, 3, 17, '#c08a58').rect(2, 2, 1, 17, '#f3cc92').rect(41, 2, 3, 17, '#6b4038').rect(2, 2, 3, 2, '#f3cc92').rect(41, 2, 3, 2, '#c08a58');
    p.rect(3, 16, 40, 38, '#6b4038').rect(4, 15, 38, 38, '#fff4e0').rect(39, 15, 3, 38, S(w, .2));
    for (let y = 14; y < 26; y++) for (let x = 8; x < 38; x++) { const e = Math.min(x - 8, 37 - x, y - 14, 25 - y); if (e === 0 && (x < 10 || x > 35)) continue; p.set(x, y, y > 23 || x > 35 ? '#dcc4cc' : y < 16 ? '#fffdf4' : (x - 19) ** 2 / 60 + (y - 20) ** 2 / 9 < 1 ? '#f4e2da' : '#fff8ec'); }
    for (let y = 27; y < 55; y++) for (let x = 3; x < 43; x++) { const g = ((x - 3) >> 2) & 1, h = ((y - 32) >> 2) & 1; let c = y < 32 ? (y === 27 ? '#fffdf4' : y === 31 ? '#dcc4cc' : '#fff4e0') : ruit ? (g && h ? S(a, .22) : g || h ? a : L(a, .55)) : a; if (y >= 32) { if (!ruit && ((x + y * 2) % 23 === 0 || (x - y + 60) % 19 === 0)) c = S(a, .1); if (y === 32) c = S(c, .25); if (x < 5) c = L(c, .25); if (x > 39) c = S(c, .35); if ((x === 14 || x === 31) && y > 44) c = S(c, .18); } p.set(x, y, c); }
    doos(p, 2, 51, 42, 3, 6, NOOT); poot(p, 2, 50, 4, 10); poot(p, 40, 50, 4, 10); p.rect(2, 50, 4, 2, '#f3cc92').rect(40, 50, 4, 2, '#e0ac74');
  });
  M.nachtkastje = (aan = true) => doe(20, 36, p => { poot(p, 3, 29, 3, 5); poot(p, 14, 29, 3, 5); doos(p, 2, 13, 16, 6, 12); paneel(p, 4, 21, 11, 7); knop(p, 9, 24); ovaal(p, 9, 16, 4, 2, (a, b) => b > 0 ? '#c47a30' : '#f4c752'); kaars(p, 8, 16, 7, aan); });
  M.kledingkast = () => doe(46, 60, p => {
    doos(p, 2, 2, 38, 5, 4, NOOT); doos(p, 3, 9, 36, 0, 46, NOOT, 3); p.rect(3, 9, 36, 1, '#5a3228').rect(4, 55, 5, 3, '#5a3228').rect(33, 55, 5, 3, '#5a3228');
    paneel(p, 6, 13, 13, 17); paneel(p, 6, 33, 13, 17); knop(p, 18, 30);
    p.rect(21, 12, 15, 40, DIEP).rect(21, 15, 15, 1, '#a3abb5').rect(21, 48, 15, 4, '#6b4038').rect(21, 48, 15, 1, '#c08a58');
    [['#e2553f', 26], ['#f4c752', 21], ['#4c8fb0', 28]].forEach(([c, h], i) => { const x = 21 + i * 5; p.rect(x + 1, 16, 1, 2, '#a3abb5').rect(x, 18, 5, h - 1, c).rect(x, 18, 1, h - 1, L(c, .35)).rect(x + 4, 18, 1, h - 1, S(c, .4)).rect(x + 2, 24, 1, h - 7, S(c, .18)); });
    p.rect(23, 45, 5, 3, '#54313a').rect(30, 45, 5, 3, '#54313a').rect(23, 45, 3, 1, '#a86f4a').rect(30, 45, 3, 1, '#a86f4a');
    for (let x = 0; x < 6; x++) p.rect(38 + x, 11 + (x >> 1), 1, 43, x === 0 ? '#5a3228' : x === 5 ? '#e0ac74' : '#855340'); p.rect(40, 17, 2, 13, '#6b4038').rect(40, 35, 2, 13, '#6b4038');
  });
  M.kapstok = () => doe(30, 54, p => {
    lijn(p, 14, 43, 5, 50, '#855340', 2); lijn(p, 14, 43, 24, 50, '#6b4038', 2); p.rect(14, 5, 3, 47, '#a86f4a').rect(14, 5, 1, 47, '#e0ac74').rect(16, 6, 1, 46, '#6b4038').rect(13, 2, 5, 4, '#c08a58').rect(13, 2, 3, 2, '#f3cc92');
    const h = (s, y, c) => { p.rect(s < 0 ? 7 : 17, y + 4, 7, 2, c).rect(s < 0 ? 5 : 24, y, 2, 5, c).rect(s < 0 ? 5 : 24, y, 2, 2, '#f3cc92'); }; h(-1, 6, '#c08a58'); h(1, 6, '#855340'); h(-1, 17, '#c08a58'); h(1, 17, '#855340');
    const rood = '#e2553f'; p.rect(4, 19, 7, 4, L(rood, .25)); for (let y = 22; y < 44; y++) for (let x = 0; x < 7; x++) { if (x === 3 && y > 26) continue; if (x > 3 && y > 38) continue; p.set(4 + x, y, y % 6 < 2 ? '#fff4d8' : x === 2 || x === 6 ? S(rood, .3) : rood); } p.rect(4, 44, 1, 2, '#fff4d8').rect(6, 44, 1, 2, '#fff4d8').rect(8, 39, 1, 2, '#fff4d8').rect(10, 39, 1, 2, '#fff4d8');
  });
  // De hoed hangt met zijn bol over de haakpunt: zet de hoedtekening (24 bij 16) op (2, 8) van dit canvas.
  M.hoedenhaak = () => doe(24, 22, p => {
    doos(p, 2, 2, 20, 2, 7, NOOT, 1); [3, 18].forEach(x => p.rect(x, 6, 2, 2, '#5d6480').set(x, 6, '#c9d0cc'));
    p.rect(7, 4, 5, 6, '#c47a30').rect(7, 4, 5, 1, '#ffe58a').rect(7, 4, 1, 6, '#f4c752');
    p.rect(8, 9, 2, 8, '#e2a23c').rect(8, 9, 1, 8, '#ffe58a').rect(9, 17, 2, 2, '#e2a23c').rect(10, 18, 4, 2, '#c47a30').rect(10, 18, 3, 1, '#f4c752').rect(14, 16, 2, 3, '#c47a30').rect(15, 13, 2, 4, '#c47a30').rect(15, 13, 1, 4, '#f4c752').rect(14, 11, 4, 3, '#e2a23c').rect(14, 11, 3, 1, '#ffe58a').rect(17, 12, 1, 2, '#96532f');
  });

  // ---- zitten en eten ----
  M.tafel = (b = 64, kleed = '#e2553f') => doe(b, 40, p => {
    poot(p, 5, 22, 4, 16); poot(p, b - 9, 22, 4, 16); p.rect(9, 25, b - 18, 6, '#54313a');
    doos(p, 2, 3, b - 4, 18, 5, EIK);
    const x0 = 10, w = b - 20; for (let y = 3; y < 30; y++) for (let x = 0; x < w; x++) { if (y > 27 && (x % 6 < y - 27 || x % 6 > 6 - (y - 27))) continue; const e = Math.min(x, w - 1 - x, y - 3), voor = y > 20; let c = e === 2 || y === 26 ? K(kleed) : ((x >> 2) + (y >> 2)) & 1 && e > 3 && !voor ? K('#f4e2cc') : K('#fff8ec'); if (voor) c = S(c, y === 21 ? .08 : .2); if (x > w - 3) c = S(c, .12); p.set(x0 + x, y, c); }
  });
  M.rondetafel = (kleed = '#4c8fb0') => doe(46, 42, p => {
    p.rect(20, 24, 6, 12, '#855340').rect(20, 24, 2, 12, '#c08a58').rect(25, 24, 1, 12, '#5a3228'); lijn(p, 20, 34, 11, 38, '#a86f4a', 2); lijn(p, 24, 34, 33, 38, '#6b4038', 2); p.rect(21, 34, 4, 6, '#a86f4a').rect(24, 34, 1, 6, '#5a3228');
    for (let d = 5; d >= 1; d--) ovaal(p, 23, 13 + d, 20, 10.5, (x, y) => y < 0 ? null : d === 5 ? '#6b4038' : x < -8 ? '#c08a58' : x > 9 ? '#855340' : '#a86f4a');
    ovaal(p, 23, 13, 20, 10.5, (x, y, r) => r > .93 ? '#f3cc92' : R((x + 40) / 6 | 0, y, 4) > .85 ? '#c98f5a' : '#e0ac74');
    ovaal(p, 23, 13, 14, 7, (x, y, r) => r > .88 ? ((Math.atan2(y, x) * 9 + 40 | 0) & 1 ? '#fff8ec' : null) : r > .7 && r < .8 ? kleed : '#fff8ec');
  });
  M.stoel = (ri = 'onder') => doe(ri === 'rechts' ? 23 : 20, 36, p => {
    const zit = (x, y, w = 16) => { doos(p, x, y, w, 8, 4, EIK); p.rect(x + 2, y + 1, w - 4, 6, '#e2553f').rect(x + 2, y + 1, w - 4, 1, '#ff9a7c').rect(x + w - 3, y + 2, 1, 5, '#a8434a').rect(x + 2, y + 6, w - 4, 1, '#a8434a'); };
    const leun = (y, k) => { poot(p, 2, y, 3, 16, k); poot(p, 15, y, 3, 16, k); p.rect(2, y - 1, 3, 1, '#f3cc92').rect(15, y - 1, 3, 1, '#e0ac74'); doos(p, 5, y + 1, 10, 1, 4, k, 0); [6, 9, 12].forEach(x => p.rect(x, y + 6, 2, 9, k.v).rect(x, y + 6, 1, 9, k.l)); };
    if (ri === 'boven') { zit(2, 11); p.rect(2, 23, 16, 1, '#6b4038'); poot(p, 2, 23, 3, 11); poot(p, 15, 23, 3, 11); p.rect(5, 27, 10, 2, '#855340'); leun(5, NOOT); doos(p, 2, 20, 16, 0, 5, NOOT); }
    else if (ri === 'rechts') { p.rect(7, 28, 2, 3, '#54313a').rect(15, 28, 2, 3, '#54313a'); poot(p, 3, 28, 3, 6); poot(p, 18, 28, 3, 6); zit(3, 17, 18); p.rect(3, 3, 3, 19, '#a86f4a').rect(3, 3, 1, 19, '#f3cc92').rect(6, 3, 2, 14, '#855340').rect(3, 2, 5, 2, '#f3cc92').rect(6, 7, 2, 3, '#5a3228').rect(6, 12, 2, 2, '#5a3228'); }
    else { leun(3, NOOT); zit(2, 17); poot(p, 2, 29, 3, 5); poot(p, 15, 29, 3, 5); }
  });
  M.kruk = () => doe(18, 20, p => { p.rect(3, 9, 2, 9, '#a86f4a').rect(13, 9, 2, 9, '#6b4038').rect(8, 10, 2, 8, '#855340'); ovaal(p, 8.5, 7.5, 6.5, 3.6, '#855340'); ovaal(p, 8.5, 5.6, 6.5, 3.6, (x, y, r) => r > .8 ? '#f3cc92' : r > .4 && r < .55 ? '#c08a58' : '#e0ac74'); });
  M.bank2 = (kleur = '#4c8fb0') => doe(64, 40, p => {
    const a = K(kleur), l = L(a, .32), d = S(a, .3), dd = S(a, .55); p.rect(6, 35, 4, 3, '#6b4038').rect(54, 35, 4, 3, '#54313a');
    for (let y = 2; y < 22; y++) for (let x = 5; x < 59; x++) { if (y < 4 && (x < 5 + (4 - y) * 2 || x > 58 - (4 - y) * 2)) continue; p.set(x, y, y < 5 ? l : x === 31 || x === 32 ? d : y > 19 ? d : a); }
    p.rect(8, 27, 48, 8, d).rect(8, 34, 48, 1, dd); [[9, 23], [32, 23]].forEach(([x, w]) => { p.rect(x, 18, w, 9, l).rect(x, 18, w, 1, L(a, .55)).rect(x, 27, w, 4, a).rect(x + w - 1, 19, 1, 12, d).rect(x, 30, w, 1, dd); p.set(x, 18, d); p.set(x + w - 1, 18, d); });
    [[2, a], [54, d]].forEach(([x, c], i) => { p.rect(x + 1, 13, 7, 1, l).rect(x, 14, 8, 7, l).rect(x, 21, 8, 14, c).rect(x, 21, 1, 14, i ? a : l).rect(x + 7, 21, 1, 14, dd).rect(x, 34, 8, 1, dd).rect(x + 2, 23, 4, 4, S(c, .15)).rect(x + 3, 24, 2, 2, l); });
    for (let y = -6; y <= 6; y++) for (let x = -6; x <= 6; x++) if (Math.abs(x) + Math.abs(y) < 8) p.set(17 + x, 17 + y, Math.abs(x) + Math.abs(y) > 6 ? '#c47a30' : (x + y) % 4 === 0 ? '#fff4d8' : x + y < 0 ? '#ffe58a' : '#f4c752');
  });
  M.schommelstoel = () => doe(38, 42, p => {
    const boog = (dy, c, l) => { for (let x = -16; x <= 16; x++) { const y = 39 + dy - Math.round(x * x / 46); p.rect(18 + x, y - 1, 1, 2, c); p.set(18 + x, y - 1, l); } }; boog(-4, '#54313a', '#6b4038');
    lijn(p, 12, 24, 10, 34, '#6b4038', 2); lijn(p, 27, 24, 28, 33, '#6b4038', 2); lijn(p, 9, 26, 8, 36, '#a86f4a', 2); lijn(p, 25, 27, 26, 36, '#a86f4a', 2);
    for (let i = 0; i < 24; i++) { const x = 4 + (i / 3.2 | 0), y = 3 + i; p.rect(x, y, 9, 1, i < 3 ? '#e0ac74' : i % 7 < 2 ? '#c08a58' : '#54313a').rect(x, y, 2, 1, '#e0ac74').rect(x + 7, y, 2, 1, '#855340'); }
    doos(p, 9, 21, 21, 6, 3, EIK); p.rect(12, 20, 16, 6, '#4f9a50').rect(12, 20, 16, 2, '#aad75e').rect(26, 21, 2, 5, '#2a6350');
    p.rect(12, 14, 18, 2, '#e0ac74').rect(12, 16, 18, 1, '#855340').rect(27, 16, 2, 9, '#a86f4a').rect(28, 14, 3, 3, '#f3cc92'); boog(0, '#855340', '#e0ac74');
  });
  M.eten = (v = 0, aan = true) => doe(31, 20, p => {
    if (v === 1) { ovaal(p, 13, 14, 10.5, 3.6, (x, y) => y > 1 ? '#c08a58' : '#e0ac74'); for (let y = 0; y < 8; y++) { const b = 8 - (y * y / 9 | 0); p.rect(13 - b, 7 + y, b * 2, 1, '#4c8fb0').rect(13 - b, 7 + y, 2, 1, '#8fd0e0').rect(11 + b, 7 + y, 2, 1, '#3a5f8a'); } ovaal(p, 12.5, 7, 8, 3, (x, y, r) => r > .78 ? '#fff8ec' : '#f0823c'); p.rect(9, 6, 2, 1, '#aad75e').rect(14, 7, 2, 1, '#aad75e').rect(12, 5, 2, 1, '#ffd772').rect(16, 6, 1, 1, '#ffd772'); lijn(p, 18, 6, 25, 2, '#c9d0cc', 1); lijn(p, 18, 7, 25, 3, '#7e869b', 1); p.rect(24, 14, 4, 3, '#dc9a4e').rect(24, 14, 3, 1, '#f4c97c'); }
    else if (v === 2) { ovaal(p, 14, 14, 12, 3.6, (x, y) => y > 1.5 ? '#d8cbd6' : '#fff8ec'); for (let d = 8; d >= 0; d--) ovaal(p, 14, 6 + d, 9, 3, (x, y) => d === 0 ? (x + y < -4 ? '#ffe9e0' : '#f6b0bb') : y < 0 ? null : d < 3 ? (x > 5 ? '#e487a4' : '#f6b0bb') : d === 5 ? '#e0568f' : x > 5 ? '#c08a58' : x < -5 ? '#ffe2b0' : '#f0cb92'); [-8, -4, 0, 4, 8].forEach((x, q) => p.rect(14 + x, 7 + [0, 2, 2, 2, 0][q], 1, 2, '#f6b0bb')); [[8, 5], [13, 3], [19, 5], [13, 7]].forEach(([x, y]) => p.rect(x, y - 1, 3, 2, '#e2553f').rect(x, y - 1, 1, 1, '#ffb0a0')); }
    else if (v === 3) { // vier handjes kaarten, een stapeltje en wat munten
      const hand = (x, y, k) => k.forEach((c, i) => { const Y = y + (i === 1 ? 0 : 1), X = x + i * 3; p.rect(X, Y, 4, 5, '#fff8ec').rect(X, Y, 1, 5, i ? '#a89ab0' : '#fff8ec').rect(X, Y + 4, 4, 1, '#c8b4c0').rect(X + 2, Y + 1, 1, 2, c); }), z = '#4a2c38', o = '#e2553f';
      hand(2, 2, [o, z, o]); hand(19, 2, [z, o, z]); hand(2, 12, [z, z, o]); hand(19, 12, [o, z, o]);
      p.rect(14, 7, 4, 6, '#d8cbd6').rect(14, 7, 4, 5, '#4c8fb0').rect(15, 8, 2, 3, '#fff8ec'); p.rect(21, 10, 3, 1, '#ffe58a').rect(21, 11, 3, 1, '#c47a30').rect(8, 9, 3, 1, '#ffe58a').rect(8, 10, 3, 1, '#c47a30').rect(15, 15, 2, 1, '#ffe58a').rect(15, 16, 2, 1, '#c47a30'); }
    else if (v === 4) { // kaars in kandelaar, vlam op (14, 4)
      p.rect(20, 12, 5, 5, '#c47a30').rect(20, 12, 5, 1, '#ffe58a').rect(21, 13, 2, 2, '#6b4038'); ovaal(p, 14, 16, 8, 2, '#96532f'); ovaal(p, 14, 15, 8, 2, (x, y, q) => q > .8 ? (y > 0 ? '#c47a30' : '#ffe58a') : '#e2a23c'); p.rect(12, 12, 5, 3, '#e2a23c').rect(12, 12, 5, 1, '#ffe58a').rect(16, 13, 1, 2, '#96532f'); kaars(p, 13, 13, 6, aan); }
    else if (v === 5) { // olielamp, vlam op (14, 7)
      p.rect(10, 16, 9, 2, '#c47a30').rect(10, 16, 9, 1, '#f4c752'); p.rect(13, 15, 3, 1, '#96532f'); ovaal(p, 14, 13, 5, 2, (x, y) => x + y < -3 ? '#ffe58a' : x > 2 || y > 1 ? '#c47a30' : '#e2a23c'); p.rect(12, 10, 5, 1, '#f4c752').rect(19, 12, 2, 2, '#96532f').rect(20, 11, 2, 2, '#f4c752');
      const g = aan ? '#ffd772' : '#9cc4cc'; p.rect(12, 2, 5, 3, g).rect(11, 5, 7, 4, g).rect(12, 9, 5, 1, g).rect(12, 2, 1, 3, '#fff8ec').rect(11, 5, 1, 4, '#fff8ec').rect(16, 2, 1, 3, aan ? '#e2a23c' : '#6f98a8').rect(17, 5, 1, 4, aan ? '#e2a23c' : '#6f98a8'); if (aan) p.rect(13, 6, 3, 3, '#f0823c').rect(14, 4, 1, 5, '#f0823c').rect(14, 6, 1, 3, '#fff6cf'); else p.rect(14, 8, 1, 2, '#6b4038'); }
    else { ovaal(p, 14, 12.5, 12.5, 5, (x, y, r) => y > 2.5 ? '#855340' : r > .85 ? '#e0ac74' : '#c08a58'); brood(p, 3, 4, 14, 9); p.rect(17, 9, 9, 5, '#f4c752').rect(17, 13, 9, 1, '#c47a30'); for (let i = 0; i < 4; i++) p.rect(18 + i * 2, 8 - i, 8 - i * 2, 1, '#ffe58a'); p.rect(19, 10, 2, 2, '#c47a30').rect(23, 11, 1, 1, '#c47a30'); }
  });

  // ---- koken ----
  const pan = (p, x, y, w, h, c) => { p.rect(x, y, w, h, c).rect(x, y, 2, h, L(c, .4)).rect(x + w - 2, y, 2, h, S(c, .4)).rect(x - 1, y, w + 2, 1, L(c, .55)).rect(x - 2, y + 2, 2, 1, '#3d3752').rect(x + w, y + 2, 2, 1, '#3d3752'); };
  M.fornuis = (aan = true) => doe(46, 68, p => {
    p.rect(30, 2, 7, 26, '#5d6480').rect(30, 2, 2, 26, '#a3abb5').rect(35, 2, 2, 26, '#3d3752').rect(29, 12, 9, 2, '#7e869b').rect(29, 24, 9, 3, '#7e869b');
    p.rect(5, 61, 5, 5, '#3d3752').rect(36, 61, 5, 5, '#2a2440'); doos(p, 2, 24, 42, 13, 25, IJZER, 3); p.rect(30, 24, 7, 3, '#3d3752');
    ovaal(p, 12, 31, 7, 3, '#3d3752'); ovaal(p, 33, 32, 7, 3, '#3d3752'); pan(p, 6, 20, 13, 11, '#c47a30'); ovaal(p, 12, 20, 6, 2, '#e2a23c'); p.rect(11, 16, 3, 3, '#6b4038').rect(11, 16, 2, 1, '#c08a58'); pan(p, 27, 26, 12, 6, '#a8434a'); ovaal(p, 32.5, 26, 5.5, 1.8, '#f4c752'); p.rect(29, 25, 2, 1, '#fff0a8').rect(33, 26, 2, 1, '#e2553f');
    p.rect(2, 40, 42, 1, '#f4c752').rect(2, 41, 42, 1, '#c47a30'); p.rect(6, 45, 21, 14, '#3d3752').rect(6, 45, 21, 1, '#a3abb5').rect(8, 47, 17, 10, '#2a1a30'); if (aan) vuur(p, 9, 57, 15, 10, 2); else kolen(p, 9, 57, 15, 4, 2); for (let x = 11; x < 24; x += 4) p.rect(x, 47, 1, 10, '#3d3752');
    p.rect(30, 45, 10, 6, '#7e869b').rect(30, 45, 10, 1, '#c9d0cc').rect(33, 48, 4, 1, '#f4c752').rect(30, 53, 10, 6, '#7e869b').rect(30, 53, 10, 1, '#c9d0cc').rect(33, 56, 4, 1, '#f4c752');
  });
  M.aanrecht = (b = 72) => doe(b, 48, p => {
    p.rect(4, 44, b - 8, 2, '#4a2826'); doos(p, 3, 22, b - 6, 0, 22, NOOT, 3); p.rect(2, 7, b - 4, 14, '#b1b2b8').rect(2, 7, b - 4, 1, '#dedcd2').rect(2, 20, b - 4, 1, '#dedcd2').rect(2, 21, b - 4, 2, '#777a90').rect(3, 23, b - 6, 1, '#5a3228');
    for (let i = 0, n = Math.max(2, (b - 8) / 16 | 0), w = (b - 9) / n; i < n; i++) { const x = Math.round(4 + i * w), W = Math.floor(w) - 2; paneel(p, x + 1, 26, W, 16); knop(p, i & 1 ? x + 3 : x + W - 3, 32); }
    p.rect(9, 9, 26, 10, '#777a90').rect(10, 9, 24, 9, '#4d4a63').rect(10, 12, 24, 6, '#4c8fb0').rect(10, 12, 24, 1, '#3a5f8a').rect(13, 14, 7, 1, '#a8e4e4').rect(24, 16, 6, 1, '#a8e4e4');
    p.rect(20, 2, 3, 8, '#c47a30').rect(20, 2, 1, 8, '#ffe58a').rect(20, 2, 7, 2, '#f4c752').rect(25, 3, 2, 4, '#c47a30').rect(25, 7, 1, 6, '#c9ecf0').rect(17, 4, 3, 2, '#e2553f');
    if (b > 56) { for (let i = 0; i < 4; i++) { ovaal(p, 45, 16 - i * 2, 7, 2.6, '#a89ab0'); ovaal(p, 45, 15 - i * 2, 7, 2.6, (x, y, r) => i === 3 && r > .55 && r < .75 ? '#4c8fb0' : i === 3 && r < .55 ? '#ece0dc' : '#fff8ec'); }; } if (b > 68) { potje(p, b - 13, 8, '#f7ecd4', 7, 10, '#a86f4a'); [-3, 0, 3].forEach((q, i) => lijn(p, b - 10 + q / 3, 8, b - 10 + q, 3, i & 1 ? '#a3abb5' : '#e0ac74', 1)); }
  });
  M.voorraadkast = (potten = 11) => doe(50, 66, p => {
    const Y = kast(p, 2, 2, 46, 62, 4), G = '#f4c752', C = [[JAM, JAM, JAM, JAM, JAM], [JAM, G, JAM, '#8fb84e', JAM], [JAM, JAM, JAM]]; let nr = 0;
    // wat geen jam is: meel, kruiden, augurken of een leeg glas
    const anders = (x, y, s) => { if (s === 0) { potje(p, x, y, '#ecdcc0', 6, 9, '#c08a58'); p.rect(x + 2, y + 5, 2, 2, '#c8a070'); }
      else if (s === 1) { potje(p, x, y, '#5a7a48', 6, 9, '#c08a58'); p.rect(x + 1, y + 4, 4, 4, '#5a7a48').rect(x + 1, y + 4, 1, 1, '#aad75e').rect(x + 3, y + 5, 1, 1, '#aad75e').rect(x + 2, y + 7, 1, 1, '#aad75e').rect(x + 4, y + 7, 1, 1, '#35503c'); }
      else if (s === 2) { potje(p, x, y, '#b8cc7c', 6, 9, '#a3abb5'); p.rect(x + 1, y + 4, 4, 4, '#b8cc7c').rect(x + 1, y + 4, 1, 4, '#4f8a42').rect(x + 3, y + 3, 1, 5, '#4f8a42').rect(x + 4, y + 4, 1, 4, '#35674a'); }
      else p.rect(x, y + 3, 6, 6, '#5f7488').rect(x, y + 3, 1, 6, '#c9ecf0').rect(x + 5, y + 3, 1, 6, '#8fb4c4').rect(x, y + 8, 6, 1, '#a8ccd4').rect(x + 1, y + 1, 4, 2, '#a8ccd4').rect(x + 1, y + 1, 4, 1, '#e4f6f4').rect(x + 2, y + 4, 1, 2, '#c9ecf0'); };
    C.forEach((r, j) => r.forEach((c, i) => { const x = 6 + i * 7 + (j === 1 ? 1 : 0), y = Y[j] - 9; if (c === JAM && nr++ >= potten) anders(x, y, (i + j * 2) % 4); else potje(p, x, y, c, 6, 9, ['#fff8ec', '#e2553f', '#fff8ec'][(i + j) % 3]); }));
    brood(p, 28, Y[2] - 7, 13, 7); const y = Y[3]; p.rect(7, y - 8, 14, 8, '#c08a58').rect(7, y - 8, 14, 1, '#f3cc92').rect(7, y - 5, 14, 1, '#855340'); [8, 12, 16].forEach(x => p.rect(x, y - 10, 4, 3, '#e2553f').rect(x, y - 10, 1, 1, '#ff9a6c')); ovaal(p, 32, y - 4, 7, 4, (a, b) => a + b < -2 ? '#fff4d8' : a > 3 ? '#c8a888' : '#e8d4b0'); p.rect(30, y - 10, 5, 3, '#e8d4b0').rect(30, y - 8, 5, 1, '#a86f4a');
  });
  // Standaard een sierbord op de schouw; klok = true zet er een klokje.
  M.vuurplaats = (aan = true, klok = false) => doe(66, 68, p => {
    stenen(p, 12, 2, 42, 20, 4); p.rect(51, 2, 3, 20, '#6c6e86'); stenen(p, 5, 26, 56, 36, 7); p.rect(58, 26, 3, 36, '#6c6e86');
    for (let y = 0; y < 26; y++) for (let x = -16; x <= 16; x++) { const o = y < 9 ? Math.sqrt(Math.max(0, 1 - ((9 - y) / 9.5) ** 2)) * 13 : 13; if (Math.abs(x) <= o + 2.5) p.set(32 + x, 35 + y, Math.abs(x) <= o ? (y < 12 ? '#2a1a30' : '#3a2032') : x < 0 ? '#c9c8c6' : '#777a90'); }
    if (aan) { vuur(p, 21, 57, 23, 21, 1); blok(p, 21, 55, 12); blok(p, 31, 56, 13); } else kolen(p, 21, 59, 24, 6, 1);
    p.rect(2, 59, 62, 3, '#c9c8c6').rect(2, 59, 62, 1, '#dedcd2').rect(2, 62, 62, 4, '#9294a4').rect(2, 65, 62, 1, '#4d4a63').rect(61, 62, 3, 4, '#6c6e86'); p.rect(20, 59, 25, 1, aan ? '#ffb468' : '#a8625c');
    doos(p, 2, 19, 62, 5, 5, NOOT, 3); kaars(p, 8, 22, 5, aan); kaars(p, 54, 22, 5, aan);
    if (klok) { ovaal(p, 32, 13, 6, 6.4, (x, y, r) => r > .8 ? '#c47a30' : '#fff8ec'); p.rect(32, 9, 1, 5, '#4a2c38').rect(32, 13, 3, 1, '#4a2c38').rect(28, 19, 9, 2, '#c47a30'); }
    else { ovaal(p, 27, 13, 6.4, 6.4, (x, y, r) => r > .86 ? (x + y < 0 ? '#fff8ec' : '#c8b4c0') : r > .6 ? '#4c8fb0' : '#fff8ec'); p.rect(27, 11, 1, 5, '#569c4e').rect(26, 10, 3, 2, '#e2553f').rect(25, 13, 2, 1, '#569c4e').rect(28, 14, 2, 1, '#569c4e').rect(23, 19, 9, 2, '#a86f4a').rect(23, 19, 9, 1, '#e0ac74'); } potje(p, 43, 13, '#4c8fb0', 6, 8, '#a86f4a'); 
  });

  // ---- herberg ----
  M.toog = (b = 160) => doe(b, 48, p => {
    doos(p, 4, 22, b - 8, 0, 24, PALIS, 3); const n = Math.max(2, Math.round((b - 12) / 22)), w = (b - 12) / n; for (let i = 0; i < n; i++) { const x = Math.round(5 + i * w), W = Math.round(5 + (i + 1) * w) - x - 2; p.rect(x + 1, 27, W, 13, '#54313a').rect(x + 2, 28, W - 1, 12, '#c08a58').rect(x + 2, 28, W - 2, 11, '#a86f4a').rect(x + 2, 28, 1, 11, '#c08a58'); }
    p.rect(3, 42, b - 6, 2, '#f4c752').rect(3, 43, b - 6, 1, '#c47a30'); for (let i = 0; i <= n; i += 2) p.rect(Math.min(b - 8, Math.round(5 + i * w)), 41, 3, 5, '#c47a30');
    vlak(p, 2, 10, b - 4, 10, '#e0ac74', 3); p.rect(2, 10, b - 4, 1, '#f3cc92').rect(2, 20, b - 4, 1, '#ffe0a8').rect(2, 21, b - 4, 3, '#a86f4a').rect(2, 24, b - 4, 1, '#4a2826').rect(b - 4, 20, 2, 4, '#6b4038');
    const m = b >> 1; p.rect(m - 14, 6, 28, 5, '#c47a30').rect(m - 14, 6, 28, 1, '#ffe58a').rect(m - 14, 7, 28, 2, '#f4c752').rect(m - 11, 10, 3, 6, '#c47a30').rect(m + 8, 10, 3, 6, '#c47a30').rect(m - 11, 10, 1, 6, '#ffe58a').rect(m + 8, 10, 1, 6, '#ffe58a'); [-8, 0, 8].forEach((q, i) => p.rect(m + q - 1, 2, 3, 5, ['#e2553f', '#fff8ec', '#4c8fb0'][i]).rect(m + q - 1, 11, 2, 3, '#a3abb5')); mok(p, m - 2, 14, 0); p.rect(m - 1, 14, 4, 1, '#f4c752');
    for (let x = 12, i = 0; x < b - 18; x += 24, i++) if (Math.abs(x + 4 - m) > 24) { if (i % 3 === 2) { bord(p, x + 4, 15); p.rect(x + 1, 13, 3, 2, '#c47a30').rect(x + 4, 13, 3, 2, '#dc9a4e').rect(x + 2, 12, 3, 1, '#f4c97c'); } else { mok(p, x, 11, 1); if (i % 3 === 1) mok(p, x + 9, 12, 0); } }
  });
  M.vatenrek = () => doe(80, 46, p => {
    [[14], [40], [66]].forEach(([x], i) => { p.rect(x - 11, 14, 22, 12, '#6b4038'); for (let d = 7; d >= 0; d--) ovaal(p, x, 21 - d, 11.4, 11.4, d ? (a, b) => d === 3 || d === 4 ? '#777a90' : a < -4 ? '#c08a58' : a > 5 ? '#6b4038' : '#a86f4a' : (a, b, r) => r > .88 ? (a + b < 0 ? '#a3abb5' : '#5d6480') : r > .8 ? '#6b4038' : (a + 40) % 5 === 0 ? '#a86f4a' : a > 5 ? '#c08a58' : '#e0ac74'); p.rect(x - 2, 15, 5, 3, ['#e2553f', '#f4c752', '#4c8fb0'][i]).rect(x - 1, 25, 3, 4, '#c47a30').rect(x - 1, 25, 1, 4, '#ffe58a').rect(x - 2, 24, 5, 1, '#f4c752'); });
    doos(p, 2, 31, 76, 0, 5, NOOT, 3); [[27], [53]].forEach(([x]) => { for (let y = 0; y < 5; y++) p.rect(x - 2 - y, 27 + y, 4 + y * 2, 1, y ? '#c08a58' : '#f3cc92'); }); for (let y = 0; y < 6; y++) { p.rect(2, 26 + y, 1 + y, 1, '#c08a58'); p.rect(77 - y, 26 + y, 1 + y, 1, '#855340'); }
    p.rect(6, 36, 68, 8, '#4a2c38'); poot(p, 3, 36, 5, 8); poot(p, 37, 36, 5, 8); poot(p, 72, 36, 5, 8); p.rect(8, 40, 64, 2, '#855340');
  });
  M.flessenkast = () => doe(52, 62, p => { const Y = kast(p, 2, 2, 48, 58, 3, PALIS), C = ['#4f9a50', '#c47a30', '#a8434a', '#4c8fb0', '#8f5ab0', '#7dbb52', '#e2a23c']; Y.forEach((y, j) => { if (j < 2) for (let i = 0; i < 6; i++) fles(p, 6 + i * 6 + (i > 2 ? 2 : 0), y - (10 + (R(i, j, 5) * 4 | 0)), C[(i * 3 + j * 2) % 7], 10 + (R(i, j, 5) * 4 | 0)); else { [7, 17, 27, 37].forEach((x, i) => i < 2 ? mok(p, x, y - 7, 0) : p.rect(x, y - 9, 6, 4, '#c9ecf0').rect(x + 1, y - 5, 4, 1, '#8fc4d0').rect(x + 2, y - 4, 2, 3, '#c9ecf0').rect(x + 1, y - 1, 4, 1, '#c9ecf0')); } }); });
  M.piano = (aan = true) => doe(60, 54, p => {
    doos(p, 3, 9, 54, 6, 37, PALIS, 3); p.rect(4, 52, 6, 0, '#4a2826'); paneel(p, 6, 18, 14, 10, PALIS); paneel(p, 39, 18, 14, 10, PALIS); p.rect(6, 40, 48, 9, '#54313a').rect(7, 41, 46, 7, '#6b4038').rect(27, 48, 2, 4, '#f4c752').rect(32, 48, 2, 4, '#f4c752');
    p.rect(20, 16, 20, 13, '#fff8ec').rect(30, 16, 1, 13, '#c8b4c0').rect(20, 28, 20, 1, '#c08a58'); [18, 21, 24].forEach(y => p.rect(22, y, 7, 1, '#a89ab0').rect(32, y, 7, 1, '#a89ab0')); p.rect(24, 19, 2, 2, '#4a2c38').rect(35, 22, 2, 2, '#4a2c38').rect(27, 23, 1, 2, '#4a2c38');
    p.rect(2, 30, 56, 9, '#855340').rect(2, 30, 56, 1, '#c08a58').rect(5, 31, 50, 6, '#fff8ec').rect(5, 36, 50, 1, '#d8c4cc'); for (let x = 5, i = 0; x < 55; x += 3, i++) { p.rect(x + 2, 32, 1, 5, '#c8b4c0'); if (![2, 6].includes(i % 7)) p.rect(x + 2, 31, 2, 3, '#2a2038'); } p.rect(2, 37, 56, 3, '#6b4038').rect(2, 37, 56, 1, '#c08a58'); poot(p, 3, 40, 4, 12, PALIS); poot(p, 53, 40, 4, 12, PALIS); p.rect(8, 50, 44, 2, '#4a2826');
    kaars(p, 8, 13, 5, aan); kaars(p, 49, 13, 5, aan); p.rect(7, 13, 5, 1, '#f4c752').rect(48, 13, 5, 1, '#f4c752'); 
  });
  M.trap = () => doe(54, 74, p => {
    p.rect(6, 2, 42, 24, '#6b4038').rect(6, 2, 42, 1, '#e0ac74').rect(6, 2, 2, 24, '#c08a58').rect(9, 5, 36, 20, '#1e1428'); 
    for (let i = 0; i < 9; i++) { const y = 10 + i * 6.9 | 0, w = 32 + (i * .8 | 0), x = 27 - (w >> 1), t = Math.max(0, .62 - i * .16); p.rect(x, y, w, 3, S('#e0ac74', t)).rect(x, y, w, 1, S('#c08a58', t)).rect(x, y + 2, w, 1, S('#f3cc92', t)).rect(x, y + 3, w, 4, S('#855340', t)).rect(x, y + 3, w, 1, S('#54313a', t)); if (i) p.rect(x + 7, y, w - 14, 3, S('#cb5f4f', t)).rect(x + 7, y + 3, w - 14, 4, S('#a8434a', t)).rect(x + 7, y, 1, 7, S('#f0bd6a', t)).rect(x + w - 8, y, 1, 7, S('#f0bd6a', t)); }
    [[4, '#a86f4a', '#e0ac74'], [45, '#855340', '#c08a58']].forEach(([x, c, l]) => { p.rect(x, 24, 5, 48, '#54313a'); for (let y = 28; y < 66; y += 6) p.rect(x, y, 5, 3, c).rect(x, y, 5, 1, l); p.rect(x + 1, 20, 3, 46, c).rect(x + 1, 20, 1, 46, l); p.rect(x - 1, 56, 7, 16, c).rect(x - 1, 56, 2, 16, l).rect(x + 5, 56, 1, 16, '#54313a').rect(x - 2, 53, 9, 4, l).rect(x - 2, 56, 9, 1, '#6b4038').rect(x, 50, 5, 3, l).rect(x, 50, 3, 1, '#f3cc92'); });
  });
  M.dartbord = () => doe(30, 30, p => { ovaal(p, 14.5, 14.5, 12.4, 12.4, (x, y, r) => { const a = (Math.atan2(y, x) / Math.PI * 5 + 10.5 | 0) & 1; return r > .88 ? (x + y < 0 ? '#6b4038' : '#4a2c38') : r > .74 ? (a ? '#e2553f' : '#4f9a50') : r < .2 ? '#e2553f' : r < .32 ? '#4f9a50' : a ? '#3d3752' : '#f7ecd4'; }); lijn(p, 16, 13, 20, 9, '#c9d0cc', 1); p.rect(20, 6, 4, 4, '#f4c752').rect(20, 6, 2, 2, '#fff0a8'); });

  // ---- muur en vloer ----
  // gordijn is een kleur, of false: dan een kaal raampje met open luikjes.
  M.raam = (nacht = false, gordijn = '#e2553f') => doe(32, 32, p => {
    p.rect(4, 5, 24, 22, '#855340').rect(4, 5, 1, 22, '#c08a58').rect(6, 7, 20, 18, nacht ? '#2b3a6c' : '#76b4c4');
    if (nacht) { p.rect(6, 18, 20, 7, '#3c4a80'); [[13, 9], [19, 18], [11, 12], [13, 20], [22, 20]].forEach(([x, y]) => p.set(x, y, '#fff6cf')); ovaal(p, 20, 11, 2.6, 3, (x, y) => Math.hypot(x + 2, y + 1) < 1.9 ? null : '#fff0a8'); } else { p.rect(6, 7, 20, 5, '#9cd4dc').rect(6, 20, 20, 5, '#7dbb52').rect(6, 21, 20, 4, '#569c4e').rect(9, 19, 7, 2, '#7dbb52').rect(18, 11, 6, 2, '#f4fbf4').rect(10, 14, 4, 1, '#f4fbf4'); lijn(p, 19, 22, 24, 17, '#c8ecec', 1); }
    p.rect(15, 7, 2, 18, '#a86f4a').rect(6, 15, 20, 2, '#a86f4a').rect(15, 7, 1, 18, '#e0ac74').rect(6, 15, 20, 1, '#e0ac74');
    if (!gordijn) { const d = q => nacht ? S(q, .3) : K(q); [2, 24].forEach(x => { p.rect(x, 5, 6, 21, d('#855340')).rect(x, 5, 6, 1, d('#e0ac74')).rect(x, 5, 1, 21, d('#e0ac74')).rect(x + 5, 6, 1, 20, d('#6b4038')); [7, 16].forEach(y => { for (let j = 0; j < 8; j++) p.rect(x + 1, y + j, 4, 1, d(j & 1 ? '#6b4038' : '#c08a58')); }); p.rect(x + 1, 15, 4, 1, d('#a86f4a')); }); p.rect(8, 5, 1, 21, '#c08a58').rect(23, 5, 1, 21, '#6b4038').rect(8, 5, 16, 2, '#a86f4a').rect(7, 3, 18, 2, '#c08a58').rect(7, 3, 18, 1, '#f3cc92').rect(2, 26, 28, 2, '#e0ac74').rect(2, 26, 28, 1, '#f3cc92').rect(3, 28, 26, 2, '#855340'); return; }
    const g = typeof gordijn === 'string' ? K(gordijn) : gordijn, T = nacht ? .3 : 0; for (let y = 5; y < 25; y++) { const w = y < 7 ? 12 : y < 17 ? 6.5 - (y - 7) * .35 : 3 + (y - 17) * .4; for (let i = 0; i < w; i++) { const c = y === 17 ? S(g, .5) : S(i % 3 === 2 ? S(g, .25) : i % 3 ? g : L(g, .3), T); p.set(4 + i, y, c); p.set(27 - i, y, c); } }
    p.rect(2, 3, 28, 2, '#c47a30').rect(2, 3, 28, 1, '#ffe58a').rect(2, 2, 2, 4, '#f4c752').rect(28, 2, 2, 4, '#c47a30'); p.rect(2, 26, 28, 2, '#e0ac74').rect(2, 26, 28, 1, '#f3cc92').rect(3, 28, 26, 2, '#855340');
  });
  M.schilderij = (v = 0) => doe(v === 2 ? 26 : 34, v === 2 ? 32 : 26, p => {
    const w = v === 2 ? 22 : 30, h = v === 2 ? 28 : 22, X = 5, Y = 5, W = w - 6, H = h - 6; p.rect(2, 2, w, h, '#e2a23c').rect(2, 2, w, 1, '#ffe58a').rect(2, 2, 1, h, '#ffe58a').rect(2, h + 1, w, 1, '#96532f').rect(w + 1, 2, 1, h, '#96532f').rect(4, 4, w - 4, h - 4, '#96532f');
    const cel = f => { for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) p.set(X + x, Y + y, f(x, y)); };
    if (v === 0) { cel((x, y) => y < 8 ? (y < 4 ? '#8fd0e0' : '#ffe0b0') : (x + y * 3) % 9 < 3 ? '#8fd0e0' : y > 12 ? '#3a5f8a' : '#4c8fb0'); for (let i = 0; i < 8; i++) { p.rect(16 - (i * .7 | 0), 6 + i, 1 + (i * .7 | 0), 1, '#fff8ec'); p.rect(18, 6 + i, 1 + (i * .6 | 0), 1, '#f7ecd4'); } p.rect(17, 5, 1, 10, '#6b4038').rect(11, 15, 13, 1, '#a8434a').rect(12, 16, 11, 2, '#7c2f3d'); }
    else if (v === 1) { cel((x, y) => { const a = 8 - Math.sin(x / 5) * 3, b = 11 - Math.cos(x / 6) * 2; return y > b ? (Math.abs(x - 9 - (y - 10) * .8) < 1 ? '#f0cb92' : '#7dbb52') : y > a ? '#3a7f50' : y > 5 ? '#ffd9a0' : '#f6b0bb'; }); ovaal(p, 21, 9, 2.6, 2.6, '#fff0a8'); for (let y = 9; y < 14; y++) p.rect(8, y, 5, 1, y < 11 ? '#a8434a' : '#f8e7c0'); p.rect(7, 10, 7, 1, '#cb5f4f').rect(10, 12, 1, 2, '#6b4038').rect(23, 14, 1, 4, '#6b4038').rect(22, 11, 4, 4, '#e487a4').rect(22, 11, 2, 2, '#ffd9d3'); }
    else if (v === 2) { cel((x, y) => x + y < 14 ? '#6b7f94' : '#4d5a78'); for (let y = 0; y < 8; y++) p.rect(8 - (y >> 2) - (y > 1 ? 1 : 0), 19 + y, 10 + (y >> 2) * 2 + (y > 1 ? 2 : 0), 1, '#7c4a8f'); p.rect(11, 18, 4, 2, '#fff8ec').rect(9, 10, 8, 8, '#f0bd94').rect(8, 9, 10, 3, '#d8d4dc').rect(7, 10, 2, 8, '#d8d4dc').rect(17, 10, 2, 8, '#b4aebc').rect(10, 6, 6, 3, '#d8d4dc').rect(10, 13, 1, 2, '#4a2c38').rect(15, 13, 1, 2, '#4a2c38').rect(12, 16, 3, 1, '#a8434a').rect(12, 14, 2, 1, '#d89a78').rect(12, 21, 2, 2, '#f4c752'); }
    else { cel((x, y) => y > 10 ? ((x * 3 + y) % 7 ? '#7dbb52' : '#aad75e') : '#9cd4dc'); p.rect(12, 16, 2, 4, '#4a3350').rect(19, 16, 2, 4, '#4a3350'); [[12, 12, 4], [16, 10, 4], [20, 12, 4], [16, 13, 5]].forEach(([x, y, r]) => ovaal(p, x, y, r, r - .6, (a, b) => a + b > 2 ? '#dcd2dc' : '#fff8ec')); p.rect(7, 8, 5, 6, '#4a3350').rect(8, 7, 3, 1, '#fff8ec').rect(5, 9, 2, 2, '#4a3350').rect(8, 10, 1, 1, '#fff8ec'); }
  });
  M.plank = (v = 0) => doe(40, 24, p => {
    p.rect(6, 18, 3, 4, '#855340').rect(31, 18, 3, 4, '#6b4038').rect(2, 14, 36, 3, '#e0ac74').rect(2, 14, 36, 1, '#f3cc92').rect(2, 17, 36, 2, '#a86f4a').rect(2, 18, 36, 1, '#6b4038');
    if (v === 1) { [JAM, '#f4c752', JAM, '#8fb84e'].forEach((c, i) => potje(p, 4 + i * 8, 6, c, 7, 9, i & 1 ? '#e2553f' : '#fff8ec')); }
    else if (v === 2) { boeken(p, 4, 4, 18, 11, 3); p.rect(26, 9, 8, 6, '#cb5f4f').rect(25, 8, 10, 2, '#e58a5e').rect(32, 10, 2, 5, '#a8434a'); [[27, 5], [30, 3], [33, 5]].forEach(([x, y]) => p.rect(x - 1, y, 3, 4, '#569c4e').rect(x - 1, y, 1, 3, '#aad75e')); }
    else { [8, 19].forEach(x => { ovaal(p, x, 9, 5, 5.4, (a, b, r) => r > .8 ? (a + b < 0 ? '#fff8ec' : '#d8cbd6') : r > .55 && r < .75 ? '#4c8fb0' : '#f7ecd4'); }); p.rect(27, 7, 8, 8, '#e2a23c').rect(27, 7, 2, 8, '#ffe58a').rect(33, 7, 2, 8, '#96532f').rect(27, 6, 9, 1, '#ffe58a').rect(35, 9, 2, 1, '#c47a30').rect(36, 9, 1, 4, '#c47a30').rect(35, 12, 2, 1, '#c47a30'); }
  });
  M.kleedje = (b = 64, h = 36, kleur = '#a8434a', ruit = true) => doe(b, h, p => {
    const a = K(kleur), l = L(a, .45), W = b - 10, H = h - 4, mx = (W - 1) / 2, my = (H - 1) / 2; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const e = Math.min(x, y, W - 1 - x, H - 1 - y); let c = a; const u = Math.abs(x - mx), v = Math.abs(y - my), q = u / (mx * .62) + v / (my * .68); if (e < 1) c = S(a, .35); else if (e === 3 || e === 4) c = (x + y) % 6 < 3 && e === 4 ? K('#f4c752') : K('#f7ecd4'); else if (e > 5 && !ruit) c = e === 8 ? S(a, .28) : (x + y) % 8 === 0 && (x - y + 80) % 8 === 0 && e > 10 ? l : a; else if (e > 5) c = q < .35 ? K('#f4c752') : q < .52 ? S(a, .35) : q < .82 ? K('#f7ecd4') : q < .95 ? K('#f4c752') : ((x + y) % 8 === 0 && (x - y + 80) % 8 === 0) ? l : a; if (R(x, y >> 1, 7) > .88) c = S(c, .1); p.set(5 + x, 2 + y, c); }
    for (let y = 0; y < H; y += 2) p.rect(2, 2 + y, 3, 1, '#f7ecd4').rect(b - 5, 2 + y, 3, 1, '#dcc8b4').rect(4, 3 + y, 1, y + 1 < H ? 1 : 0, '#c8a888').rect(b - 5, 3 + y, 1, y + 1 < H ? 1 : 0, '#c8a888'); p.rect(5, h - 2, W, 1, S(a, .6));
  }, false);
  const bloempot = (p, cx, y, w, c) => { for (let j = 0; j < 9; j++) { const b = w / 2 - (j > 2 ? (j - 2) * .35 : 0) | 0; p.rect(cx - b, y + j, b * 2, 1, j < 3 ? L(c, .15) : c).rect(cx - b, y + j, 2, 1, L(c, .4)).rect(cx + b - 2, y + j, 2, 1, S(c, .35)); } p.rect(cx - (w / 2 | 0) + 1, y, w - 3, 1, '#4a2c38').rect(cx - (w / 2 | 0), y + 3, w - 1, 1, S(c, .35)); };
  M.plant = (v = 0) => doe(30, 42, p => {
    if (v === 1) { bloempot(p, 15, 31, 14, '#4c8fb0'); p.schaduwbol(15, 24, 9, 7, GROEN, 3, .25); [[9, 18], [16, 14], [22, 19], [13, 24], [20, 26]].forEach(([x, y]) => p.rect(x - 1, y - 2, 3, 5, '#e487a4').rect(x - 2, y - 1, 5, 3, '#e487a4').rect(x - 1, y - 2, 2, 2, '#ffd9d3').rect(x, y, 1, 1, '#f4c752')); }
    else if (v === 2) { bloempot(p, 15, 31, 14, '#f7ecd4'); [[10, 7, 24], [15, 4, 27], [20, 9, 22]].forEach(([x, y, h], i) => { for (let j = 0; j < h; j++) { const b = j < h * .4 ? 1 + j / (h * .4) * 2 : 3 - (j - h * .4) / h * 3, X = x + (i - 1) * (1 - j / h) * 3; for (let q = -b; q <= b; q++) p.set(Math.round(X + q), y + j, Math.abs(q) < .6 ? '#aad75e' : q < 0 ? '#569c4e' : '#2a6350'); } }); }
    else { bloempot(p, 15, 31, 16, '#cb5f4f'); [[-11, 13], [11, 13], [-12, 20], [12, 21], [-6, 5], [6, 4], [0, 3], [-10, 27], [10, 28]].forEach(([dx, y], i) => { const n = 22; for (let j = 0; j <= n; j++) { const t = j / n, x = 15 + dx * t, Y = 31 + (y - 31) * Math.sin(t * Math.PI / 2 * (Math.abs(dx) > 8 ? 1.25 : 1)), b = Math.sin(Math.max(0, t - .25) / .75 * Math.PI) * 2.4; for (let q = -b; q <= b; q++) { const s = Math.abs(dx) > 8; p.set(Math.round(x + (s ? 0 : q)), Math.round(Y + (s ? q : 0)), Math.abs(q) < .5 ? '#aad75e' : q < 0 ? '#569c4e' : '#2a6350'); } p.set(Math.round(x), Math.round(Y), '#7dbb52'); } }); }
  });
  M.boekenkast = () => doe(52, 64, p => { const Y = kast(p, 2, 2, 48, 60, 4); boeken(p, 6, Y[0] - 9, 39, 9, 1); boeken(p, 6, Y[1] - 9, 22, 9, 2); ovaal(p, 36, Y[1] - 6, 4.4, 4.4, (a, b) => R(a >> 1, b >> 1, 3) > .5 ? '#7dbb52' : a + b < -2 ? '#a8e4e4' : '#4c8fb0'); p.rect(33, Y[1] - 1, 7, 1, '#c47a30'); boeken(p, 13, Y[2] - 9, 32, 9, 5); p.rect(5, Y[2] - 3, 8, 3, '#a8434a').rect(6, Y[2] - 6, 7, 3, '#4c8fb0').rect(5, Y[2] - 2, 7, 1, '#fff4d8').rect(6, Y[2] - 5, 6, 1, '#fff4d8'); boeken(p, 6, Y[3] - 9, 39, 9, 7); });
  M.klok = () => doe(24, 64, p => {
    for (let i = 0; i < 6; i++) p.rect(12 - 2 - i * 1.6, 3 + i, 4 + i * 3.2, 1, i ? '#c08a58' : '#f3cc92'); p.rect(10, 2, 4, 2, '#f4c752'); doos(p, 2, 8, 20, 0, 19, NOOT); doos(p, 4, 27, 16, 0, 24, NOOT); doos(p, 2, 50, 20, 2, 9, NOOT); p.rect(2, 60, 20, 2, '#5a3228');
    ovaal(p, 11.5, 17, 7.5, 7.5, (x, y, r) => r > .84 ? (x + y < 0 ? '#ffe58a' : '#c47a30') : '#fff8ec'); [[0, -5], [5, 0], [0, 5], [-5, 0]].forEach(([x, y]) => p.set(11.5 + x, 17 + y, '#4a2c38')); lijn(p, 11, 17, 11, 13, '#4a2c38'); lijn(p, 11, 17, 14, 19, '#4a2c38'); p.set(11, 17, '#e2553f');
    p.rect(7, 30, 10, 18, '#2a1a2c').rect(7, 30, 10, 1, '#5a3228').rect(11, 30, 1, 11, '#f4c752'); ovaal(p, 11.5, 42, 3, 3, (x, y) => x + y < 0 ? '#ffe58a' : '#c47a30'); p.rect(8, 31, 1, 12, '#6d5f7c'); paneel(p, 5, 54, 13, 5);
  });
  // Muurplaat links, arm met krul, lantaarn hangt eraan. Vlam op (12, 17).
  M.wandlamp = (aan = true) => doe(20, 28, p => {
    p.rect(2, 2, 4, 20, '#5d6480').rect(2, 2, 1, 20, '#a3abb5').rect(2, 2, 4, 1, '#c9d0cc').rect(5, 3, 1, 19, '#3d3752'); [4, 18].forEach(y => p.rect(3, y, 2, 2, '#c9d0cc').set(4, y + 1, '#3d3752'));
    p.rect(6, 4, 9, 2, '#5d6480').rect(6, 4, 9, 1, '#a3abb5').rect(15, 3, 2, 2, '#7e869b'); lijn(p, 6, 10, 9, 6, '#5d6480', 1); p.rect(6, 10, 1, 2, '#5d6480');
    p.rect(12, 6, 1, 2, '#a3abb5').rect(10, 8, 5, 2, '#5d6480').rect(10, 8, 4, 1, '#c9d0cc').rect(8, 10, 9, 2, '#5d6480').rect(8, 10, 9, 1, '#a3abb5');
    p.rect(8, 12, 9, 11, '#3d3752').rect(8, 12, 1, 11, '#7e869b').rect(9, 12, 7, 11, aan ? '#ffd772' : '#6f8a98').rect(9, 12, 2, 8, aan ? '#fff0a8' : '#a8c4cc');
    if (aan) p.rect(11, 15, 3, 5, '#f0823c').rect(12, 13, 1, 7, '#f0823c').rect(12, 16, 1, 4, '#fff6cf'); else p.rect(12, 18, 1, 2, '#3d3752'); p.rect(11, 20, 3, 3, '#fff4e0').rect(13, 20, 1, 3, '#d9b8a0');
    p.rect(8, 23, 9, 2, '#5d6480').rect(8, 23, 9, 1, '#a3abb5').rect(11, 25, 3, 1, '#3d3752');
  });
  M.kroonluchter = () => doe(54, 41, p => {
    for (let y = 2; y < 18; y += 3) p.rect(26, y, 2, 2, '#7e869b').rect(26, y, 1, 1, '#c9d0cc'); lijn(p, 26, 16, 7, 26, '#5d6480'); lijn(p, 27, 16, 46, 26, '#5d6480');
    ovaal(p, 26.5, 28, 22, 6.5, (x, y, r) => r > .8 && y < 0 ? '#6b4038' : null); [[14, 23], [38, 23]].forEach(([x, y]) => kaars(p, x, y, 6)); for (let d = 3; d >= 0; d--) ovaal(p, 26.5, 29 + d, 22, 6.5, (x, y, r) => r > .8 && y >= 0 ? (d === 3 ? '#54313a' : d === 0 ? '#e0ac74' : x > 9 ? '#855340' : '#a86f4a') : null); [[4, 28], [15, 33], [25, 35], [35, 33], [46, 28]].forEach(([x, y]) => { p.rect(x - 1, y - 1, 5, 2, '#5d6480').rect(x - 1, y - 1, 5, 1, '#a3abb5'); kaars(p, x, y - 1, 6); });
  });

  // ---- beroepen ----
  M.broodoven = (aan = true) => doe(76, 76, p => {
    const BK = ['#9c5a56', '#b36e60', '#cb8268'], V = '#6d3f4c'; stenen(p, 30, 0, 16, 26, 3, BK, V);
    for (let y = 0; y < 44; y++) for (let x = -34; x <= 34; x++) { const o = y < 34 ? Math.sqrt(1 - ((34 - y) / 35) ** 2) * 34 : 34; if (Math.abs(x) > o) continue; const r = y / 6 | 0, u = x + 40 + (r & 1) * 5, q = R(u / 10 | 0, r, 6), rr = Math.hypot(x / 34, (y - 34) / 35); let c = K(y % 6 === 5 || u % 10 === 9 ? V : BK[q > .7 ? 2 : q > .25 ? 1 : 0]); if (y < 34) { c = L(c, Math.max(0, .34 - (x + 24) / 80 - y / 60)); } if (x > 18) c = S(c, Math.min(.35, (x - 18) / 34)); void rr; p.set(38 + x, 14 + y, c); }
    stenen(p, 2, 58, 72, 16, 8); p.rect(2, 55, 72, 3, '#dedcd2').rect(2, 57, 72, 1, '#b1b2b8'); p.rect(26, 62, 24, 12, '#3b2432').rect(26, 62, 24, 1, '#4d4a63'); [28, 35, 42].forEach(x => { ovaal(p, x + 2, 70, 3.4, 3.4, (a, b, r) => r > .8 ? '#6b4038' : r > .4 ? '#e0ac74' : '#c08a58'); }); [32, 39].forEach(x => ovaal(p, x + 2, 65, 3, 2.6, (a, b, r) => r > .75 ? '#6b4038' : '#e0ac74'));
    for (let y = 0; y < 24; y++) for (let x = -20; x <= 20; x++) { const f = q => y < 14 ? Math.sqrt(Math.max(0, 1 - ((14 - y) / q) ** 2)) : 1, i = Math.abs(x) <= f(14.5) * 16, o = Math.abs(x) <= 20 && (y < 14 ? Math.hypot(x / 20, (14 - y) / 14.8) <= 1 : 1); if (i) p.set(38 + x, 32 + y, y < 10 ? '#2a1a30' : '#4a2030'); else if (o) p.set(38 + x, 32 + y, (Math.round(Math.atan2(14 - y, x) * 7) & 1) ? '#c9c8c6' : '#a4a5b2'); }
    if (aan) { vuur(p, 24, 48, 28, 13, 3); p.rect(23, 48, 31, 7, '#7d3a3c').rect(23, 48, 31, 1, '#ffb468'); brood(p, 23, 47, 15, 9); brood(p, 39, 47, 15, 9); } else kolen(p, 24, 55, 29, 6, 3);
  });
  M.deegtafel = () => doe(64, 46, p => {
    poot(p, 4, 26, 5, 18, EIK); poot(p, 55, 26, 5, 18, EIK); p.rect(9, 30, 46, 6, '#54313a'); doos(p, 6, 36, 52, 3, 3, NOOT); doos(p, 2, 8, 60, 16, 6, EIK, 3);
    ovaal(p, 27, 17, 17, 5.5, (x, y, r) => R(x, y, 5) > r * .9 ? '#fff8ec' : null); ovaal(p, 26, 16, 10, 5, (a, b) => b > 2 || a > 6 ? '#d8b48c' : a + b * 2 < -6 ? '#fff8e4' : '#f7e4c0'); p.rect(22, 14, 3, 1, '#e0c49c').rect(28, 16, 4, 1, '#e0c49c');
    lijn(p, 34, 21, 54, 13, '#a8434a', 2); for (let x = 38; x < 51; x++) { const y = 17 - Math.round((x - 38) * .42); p.rect(x, y, 1, 6, '#e8b87e').rect(x, y, 1, 2, '#fff0d0').rect(x, y + 4, 1, 2, '#a86f4a'); }
    for (let y = 0; y < 8; y++) { const b = 6 - (y * y / 14 | 0); p.rect(10 - b, 6 + y, b * 2, 1, '#4c8fb0').rect(10 - b, 6 + y, 2, 1, '#8fd0e0').rect(8 + b, 6 + y, 2, 1, '#3a5f8a'); } ovaal(p, 9.5, 6, 6, 2.4, (x, y, r) => r > .75 ? '#fff8ec' : '#f7e4c0'); p.rect(53, 6, 5, 7, '#fff4e0').rect(57, 7, 1, 6, '#d8b8a8').rect(53, 6, 3, 1, '#fffdf4');
    ovaal(p, 16, 33, 5, 4, (a, b) => a + b < -2 ? '#fff4d8' : '#dcc09c'); p.rect(14, 28, 5, 2, '#dcc09c'); p.rect(36, 30, 14, 6, '#777a90').rect(36, 30, 14, 1, '#c9d0cc').rect(49, 31, 1, 5, '#4d4a63');
  });
  M.broodrek = () => doe(52, 62, p => {
    poot(p, 3, 4, 4, 56); poot(p, 45, 4, 4, 56); p.rect(7, 8, 38, 46, '#4a2c38'); doos(p, 2, 2, 48, 4, 4, EIK); [19, 32, 52].forEach((y, j) => { p.rect(6, y, 40, 3, '#e0ac74').rect(6, y, 40, 1, '#f3cc92').rect(6, y + 3, 40, 2, '#855340'); if (j === 0) for (let i = 0; i < 3; i++) brood(p, 7 + i * 13, y - 7, 12, 9); else if (j === 1) { for (let i = 0; i < 4; i++) { ovaal(p, 12 + i * 9.4 | 0, y - 2, 4.4, 4, (a, b) => a + b < -3 ? '#f4c97c' : a + b < 2 ? '#dc9a4e' : '#96532f'); p.rect(11 + i * 9.4, y - 4, 2, 1, '#fff4d8'); } } });
[[9, 4], [13, 2], [17, 3], [20, 5]].forEach(([x, d]) => p.rect(x, 37 + d, 3, 9, '#dc9a4e').rect(x, 37 + d, 1, 9, '#f4c97c').rect(x + 2, 37 + d, 1, 9, '#96532f').rect(x + 1, 39 + d, 1, 1, '#ffe2a4').rect(x + 1, 42 + d, 1, 1, '#ffe2a4'));
    for (let y = 45; y < 52; y++) for (let x = 8; x < 24; x++) p.set(x, y, y === 45 ? '#f3cc92' : ((x >> 1) + (y >> 1)) & 1 ? '#855340' : '#c08a58'); brood(p, 26, 42, 18, 10);
  });
  M.smidse = (aan = true) => doe(78, 72, p => {
    for (let y = 0; y < 22; y++) { const b = 8 + Math.max(0, y - 6) * 1.1 | 0; p.rect(26 - b, 2 + y, b * 2, 1, y % 7 === 6 ? '#3d3752' : '#5d6480').rect(26 - b, 2 + y, 3, 1, '#a3abb5').rect(26 + b - 4, 2 + y, 4, 1, '#3d3752'); } p.rect(1 + 2, 24, 47, 3, '#7e869b').rect(3, 24, 47, 1, '#c9d0cc'); stenen(p, 5, 27, 43, 12, 2, ['#5a4a5e', '#6d5f74', '#7c7088'], '#3b2a40');
    stenen(p, 2, 47, 50, 23, 5); p.rect(48, 47, 4, 23, '#6c6e86'); p.rect(2, 37, 50, 10, '#b1b2b8').rect(2, 37, 50, 1, '#dedcd2').rect(2, 46, 50, 1, '#dedcd2'); ovaal(p, 26, 41, 18, 4.6, (x, y, r) => r > .85 ? '#4d4a63' : !aan ? '#3a2032' : R(x >> 1, y >> 1, 9) > .5 ? '#f0823c' : R(x >> 1, y, 8) > .5 ? '#c8432f' : '#3a2032'); if (aan) { vuur(p, 12, 43, 28, 17, 4); p.rect(14, 42, 25, 2, '#ffc04c'); } else kolen(p, 12, 45, 29, 7, 4); lijn(p, 33, 41, 46, 44, '#3d3752', 2); if (aan) p.rect(31, 40, 4, 2, '#fff0a8');
    p.rect(18, 56, 16, 14, '#2a1a30').rect(18, 56, 16, 1, '#4d4a63').rect(20, 66, 12, 3, '#3d3752').rect(21, 65, 3, 1, '#5d6480').rect(27, 65, 4, 1, '#5d6480');
    // blaasbalg op een blok, tuit in het vuur
    p.rect(58, 56, 4, 14, '#855340').rect(58, 56, 1, 14, '#c08a58').rect(70, 56, 4, 14, '#6b4038').rect(58, 62, 16, 2, '#6b4038'); p.rect(49, 48, 8, 3, '#7e869b').rect(49, 48, 8, 1, '#c9d0cc'); for (let x = 0; x < 20; x++) { const h = 4 + x * .6 | 0; for (let y = -h; y <= h / 2; y++) p.set(56 + x, 51 + y, y === -h || y === -h + 1 ? '#e0ac74' : y > h / 2 - 2 ? '#855340' : (y + 30) % 3 === 0 ? '#5a2c34' : x > 16 ? '#7c2f3d' : '#a8434a'); } p.rect(70, 30, 2, 8, '#855340').rect(66, 29, 9, 3, '#c08a58').rect(66, 29, 9, 1, '#f3cc92');
  });
  M.gereedschapswand = () => doe(60, 40, p => {
    p.rect(2, 2, 56, 36, '#855340'); for (let y = 2; y < 38; y += 9) p.rect(2, y, 56, 1, '#c08a58').rect(2, y + 8, 56, 1, '#6b4038'); p.rect(2, 2, 1, 36, '#c08a58').rect(56, 2, 2, 36, '#5a3228');
    p.rect(11, 12, 3, 22, '#e0ac74').rect(13, 12, 1, 22, '#a86f4a').rect(6, 6, 13, 7, '#a3abb5').rect(6, 6, 13, 2, '#e4e8e0').rect(16, 8, 3, 5, '#5d6480');
    lijn(p, 25, 8, 31, 22, '#c9d0cc', 2); lijn(p, 32, 8, 26, 22, '#7e869b', 2); lijn(p, 26, 22, 24, 34, '#c9d0cc', 2); lijn(p, 31, 22, 33, 34, '#7e869b', 2); p.rect(28, 19, 3, 3, '#3d3752');
    for (let i = 0; i < 20; i++) { p.rect(39, 6 + i, 8 - (i * .28 | 0), 1, i & 1 ? '#c9d0cc' : '#a3abb5'); if (i & 1) p.set(38, 6 + i, '#c9d0cc'); } p.rect(38, 25, 9, 9, '#e2553f').rect(38, 25, 9, 1, '#ff9a7c').rect(41, 28, 3, 4, '#855340');
    ovaal(p, 53, 9, 3, 3.4, (x, y) => Math.abs(x) < 1 && y < 0 ? null : '#a3abb5'); p.rect(52, 12, 3, 18, '#7e869b').rect(52, 12, 1, 18, '#e4e8e0'); ovaal(p, 53, 31, 3, 3, (x, y, r) => r < .4 ? null : '#a3abb5'); [[12, 4], [28, 5], [42, 4], [53, 4]].forEach(([x, y]) => p.rect(x, y, 2, 2, '#3d3752'));
  });
  M.meelzakken = () => doe(49, 42, p => {
    const zak = (cx, y, open) => { for (let j = 0; j < 22; j++) { const b = j < 3 ? 6 + j : j > 18 ? 11 - (j - 18) * .6 : 9 + Math.sin((j - 3) / 15 * Math.PI) * 2.4; for (let i = Math.ceil(-b); i <= b; i++) p.set(cx + i, y + j, i < -b + 3 ? '#fff4d8' : i > b - 4 ? '#b08c78' : R((i + 30) / 3 | 0, j, 4) > .85 ? '#d0b490' : '#e8d4b0'); } if (open) { ovaal(p, cx, y + 1, 8, 3.6, (a, b, r) => r > .78 ? '#fff4d8' : '#fffdf4'); p.rect(cx - 3, y - 2, 6, 2, '#fffdf4').rect(cx + 2, y, 3, 1, '#dcd2dc'); } else { p.rect(cx - 3, y - 1, 7, 2, '#a86f4a').rect(cx - 5, y - 5, 4, 4, '#e8d4b0').rect(cx + 1, y - 5, 4, 4, '#c8a888').rect(cx - 2, y - 4, 4, 3, '#d0b490').rect(cx - 5, y - 5, 2, 1, '#fff4d8'); }
      p.rect(cx, y + 9, 1, 9, '#c47a30'); [10, 13].forEach(q => { p.rect(cx - 3, y + q, 2, 2, '#c47a30').rect(cx + 2, y + q, 2, 2, '#c47a30').rect(cx - 1, y + q + 1, 3, 1, '#c47a30'); }); p.rect(cx - 1, y + 7, 3, 2, '#c47a30'); };
    zak(24, 8, false); for (let y = 18; y < 38; y++) p.rect(23, y, 3, 1, '#8f6e64'); zak(13, 18, false); zak(35, 18, true);
  });
  const veer = (p, x, y) => { lijn(p, x, y, x + 5, y - 9, '#fff8ec', 2); lijn(p, x + 2, y - 3, x + 6, y - 9, '#c8d4e4', 1); };
  M.bureau = () => doe(62, 48, p => {
    p.rect(20, 30, 22, 14, '#3b2432'); doos(p, 3, 27, 18, 0, 19, NOOT); doos(p, 41, 27, 18, 0, 19, NOOT); [30, 37].forEach(y => [6, 44].forEach(x => { paneel(p, x, y, 12, 6); knop(p, x + 5, y + 2); })); doos(p, 2, 8, 58, 15, 5, EIK, 3); p.rect(19, 10, 24, 12, '#4f7a5a').rect(19, 10, 24, 1, '#7dbb72');
    p.rect(23, 11, 14, 10, '#fff8ec').rect(36, 12, 1, 9, '#d8cbd6'); [13, 15, 17].forEach((y, i) => p.rect(25, y, 9 - i * 2, 1, '#8a7ea0')); p.rect(32, 18, 3, 2, '#e2553f');
    for (let i = 0; i < 4; i++) p.rect(5 + (i & 1), 17 - i * 2, 11, 2, i & 1 ? '#e8d4b8' : '#fff4e0'); p.rect(5, 10, 11, 1, '#fff8ec'); p.rect(47, 15, 9, 4, '#6b4038').rect(47, 15, 9, 1, '#a86f4a').rect(47, 18, 9, 1, '#e2553f').rect(50, 10, 3, 5, '#a86f4a').rect(49, 7, 5, 4, '#c08a58').rect(49, 7, 3, 1, '#f3cc92'); p.rect(38, 13, 5, 5, '#3a5f8a').rect(38, 13, 5, 1, '#8fd0e0'); veer(p, 40, 12);
  });
  M.archiefkast = () => doe(42, 64, p => {
    doos(p, 2, 9, 38, 6, 45, NOOT, 3); p.rect(4, 60, 6, 2, '#5a3228').rect(32, 60, 6, 2, '#5a3228'); for (let j = 0; j < 4; j++) for (let i = 0; i < 2; i++) { const x = 4 + i * 16, y = 17 + j * 10; if (j === 1 && i === 1) continue; paneel(p, x, y, 15, 9); p.rect(x + 4, y + 2, 7, 3, '#fff8ec').rect(x + 5, y + 3, 4, 1, '#8a7ea0').rect(x + 5, y + 6, 5, 1, '#f4c752'); }
    p.rect(20, 26, 15, 4, '#3b2432'); for (let i = 0; i < 6; i++) p.rect(21 + i * 2, 23 + (i & 1), 2, 6, i & 1 ? '#e8d4b8' : '#fff8ec'); p.rect(27, 22, 3, 2, '#e2553f'); p.rect(19, 29, 17, 9, '#c08a58').rect(19, 29, 17, 1, '#f3cc92').rect(34, 30, 2, 8, '#6b4038').rect(24, 31, 7, 3, '#fff8ec').rect(25, 35, 5, 1, '#f4c752').rect(19, 38, 17, 2, '#5a3228');
    [[6, '#fff4e0'], [13, '#f7e4c0']].forEach(([x, c]) => { p.rect(x, 8, 12, 4, c).rect(x, 11, 12, 1, '#c8a888').rect(x + 10, 8, 2, 4, '#c8a888').rect(x + 5, 8, 2, 4, '#e2553f'); }); p.rect(10, 4, 12, 4, '#fff8ec').rect(10, 7, 12, 1, '#c8a888').rect(15, 4, 2, 4, '#e2553f'); p.rect(28, 4, 8, 9, '#a8434a').rect(28, 4, 8, 1, '#ff9a7c').rect(35, 5, 1, 8, '#7c2f3d').rect(30, 6, 4, 3, '#fff8ec');
  });
  M.visnetwand = () => doe(64, 44, p => {
    p.rect(2, 3, 60, 3, '#a86f4a').rect(2, 3, 60, 1, '#e0ac74').rect(2, 5, 60, 1, '#6b4038'); const o = x => 24 + Math.sin(x / 56 * Math.PI) * 13 + Math.sin(x / 5) * .8;
    for (let x = 0; x < 56; x++) for (let y = 6; y < o(x); y++) { const u = y - Math.sin(x / 56 * Math.PI) * (y - 6) * .25; if ((x + Math.round(u)) % 6 === 0 || (x - Math.round(u) + 120) % 6 === 0) p.set(4 + x, y, x % 9 < 2 ? '#fff0d0' : '#e8d4a8'); } for (let x = 0; x < 56; x++) p.rect(4 + x, Math.round(o(x)), 1, 2, '#c8a070');
    [2, 13, 25, 38, 50].forEach((x, i) => { const y = Math.round(o(x + 2)); ovaal(p, 6 + x, y + 1, 3, 3, (a, b) => a + b < -1 ? '#ffb0a0' : i & 1 ? '#f4c752' : '#e2553f'); });
    const vis = (x, y, c) => { ovaal(p, x, y, 7, 3.6, (a, b) => b < -1 ? L(c, .1) : b > 1 ? '#f7ecd4' : L(c, .45)); for (let i = 0; i < 5; i++) p.rect(x + 6 + i, y - i, 1, i * 2 + 1, c); p.rect(x - 4, y - 1, 1, 1, '#2a2038').rect(x - 1, y - 4, 4, 1, c); }; vis(20, 17, '#4c8fb0'); vis(41, 24, '#cb5f4f'); 
    [8, 31, 54].forEach(x => p.rect(x, 4, 2, 4, '#5d6480').rect(x, 4, 1, 2, '#c9d0cc'));
  });
  M.hengelrek = () => doe(48, 66, p => {
    doos(p, 3, 48, 42, 6, 10, NOOT, 3); p.rect(4, 62, 5, 2, '#5a3228').rect(39, 62, 5, 2, '#5a3228'); poot(p, 3, 26, 3, 24); poot(p, 42, 26, 3, 24); p.rect(3, 30, 42, 3, '#a86f4a').rect(3, 30, 42, 1, '#e0ac74').rect(3, 32, 42, 1, '#5a3228');
    [[9, 5, '#c08a58', '#e2553f'], [19, 2, '#e0ac74', '#4c8fb0'], [29, 4, '#c08a58', '#4f9a50'], [38, 7, '#e0ac74', '#f4c752']].forEach(([x, y, c, d]) => { for (let j = y; j < 42; j++) { const q = j < y + 12 ? ((y + 12 - j) / 5) ** 2 / 2 | 0 : 0; p.set(x - q, j, j < y + 2 ? d : c); p.set(x - q + 1, j, j < y + 2 ? d : '#6b4038'); if ((j - y) % 10 === 5) p.rect(x - q + 2, j, 1, 2, '#e4e8e0'); } p.rect(x, 41, 3, 10, '#4a2c38').rect(x, 41, 1, 10, '#a86f4a').rect(x, 51, 3, 1, '#855340'); ovaal(p, x + 2, 38, 2.6, 2.6, (a, b, r) => r < .4 ? d : a + b < 0 ? '#e4e8e0' : '#7e869b'); p.rect(x + 5, 38, 1, 3, '#5d6480'); });
  });
  M.kaarttafel = () => doe(68, 48, p => {
    poot(p, 4, 28, 5, 18); poot(p, 59, 28, 5, 18); p.rect(9, 32, 50, 4, '#54313a'); doos(p, 2, 6, 64, 21, 6, NOOT, 3);
    const inh = (x, y) => { const r = 9 + Math.sin(x / 7) * 4 + x / 14, d = Math.abs(y - r); return d < 1.6 ? '#4c8fb0' : d < 2.4 ? '#8fd0e0' : Math.abs(y - 3 - x / 9) < .5 && x % 4 < 2 && x < 32 ? '#e2553f' : R(x, y, 6) > .95 ? '#d0a878' : '#f8e7c0'; };
    for (let y = 0; y < 18; y++) for (let x = 0; x < 50; x++) p.set(9 + x, 8 + y, inh(x, y)); p.rect(9, 25, 50, 1, '#c8a070'); [[6, 4], [10, 3], [8, 7]].forEach(([x, y]) => p.rect(9 + x, 7 + y, 3, 3, '#569c4e').rect(10 + x, 10 + y, 1, 1, '#6b4038')); p.rect(39, 9, 5, 2, '#a8434a').rect(40, 11, 4, 2, '#fff8ec').rect(46, 11, 4, 2, '#a8434a').rect(47, 13, 3, 2, '#fff8ec'); lijn(p, 36, 18, 40, 22, '#e2553f', 1); lijn(p, 40, 18, 36, 22, '#e2553f', 1);
    p.rect(6, 7, 3, 20, '#fff4d8').rect(8, 7, 1, 20, '#c8a070').rect(58, 7, 3, 20, '#e8d0a0').rect(60, 7, 1, 20, '#a87c58'); ovaal(p, 51, 20, 5, 4.6, (x, y, r) => r > .75 ? (x + y < 0 ? '#ffe58a' : '#c47a30') : '#fff8ec'); lijn(p, 51, 20, 53, 18, '#e2553f'); lijn(p, 50, 21, 49, 22, '#3a5f8a');
  });
  M.spinnewiel = () => doe(52, 50, p => {
    p.rect(9, 33, 3, 15, '#855340').rect(9, 33, 1, 15, '#c08a58'); p.rect(38, 36, 3, 12, '#6b4038').rect(24, 36, 3, 12, '#855340').rect(24, 36, 1, 12, '#c08a58'); for (let x = 0; x < 42; x++) p.rect(4 + x, 32 + (x / 12 | 0), 1, 2, '#e0ac74').rect(4 + x, 34 + (x / 12 | 0), 1, 3, '#a86f4a');
    p.rect(32, 18, 3, 18, '#855340').rect(32, 18, 1, 18, '#e0ac74'); ovaal(p, 33, 18, 15.5, 15.5, (x, y, r) => r > .93 ? (x + y < 0 ? '#f3cc92' : '#855340') : r > .8 ? (x + y < 0 ? '#c08a58' : '#6b4038') : null); for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2 + .2; lijn(p, 33, 18, Math.round(33 + Math.cos(a) * 12), Math.round(18 + Math.sin(a) * 12), i & 1 ? '#c08a58' : '#a86f4a'); } ovaal(p, 33, 18, 3, 3, (x, y) => x + y < 0 ? '#f3cc92' : '#a86f4a');
    p.rect(8, 13, 2, 20, '#a86f4a').rect(8, 13, 1, 20, '#e0ac74'); p.schaduwbol(9, 9, 6, 6.5, ['#c8a0b8', '#f6b0bb', '#ffd9d3', '#fff4e8'].map(K), 2, .2); p.rect(5, 26, 9, 5, '#e487a4').rect(5, 26, 9, 1, '#ffd9d3').rect(4, 25, 1, 7, '#c08a58').rect(14, 25, 1, 7, '#855340').rect(7, 27, 1, 4, '#c4638f').rect(11, 27, 1, 4, '#c4638f'); lijn(p, 14, 25, 23, 6, '#ffe8e0'); lijn(p, 14, 30, 24, 31, '#ffe8e0'); lijn(p, 11, 15, 12, 25, '#ffd9d3');
    p.rect(27, 46, 14, 2, '#a86f4a').rect(27, 46, 14, 1, '#e0ac74');
  });
  M.hoedenblok = (v = 0) => doe(30, 50, p => {
    ovaal(p, 14.5, 44, 9, 3.6, '#6b4038'); ovaal(p, 14.5, 42.4, 9, 3.4, (x, y, r) => r > .82 ? '#f3cc92' : '#c08a58'); p.rect(13, 34, 4, 9, '#a86f4a').rect(13, 34, 1, 9, '#e0ac74').rect(16, 34, 1, 9, '#6b4038');
    p.rect(11, 25, 7, 8, '#c08a58').rect(11, 25, 2, 8, '#e0ac74').rect(16, 25, 2, 8, '#855340').rect(11, 27, 7, 2, '#a86f4a').rect(9, 32, 11, 3, '#855340').rect(9, 32, 11, 1, '#e0ac74');
    for (let y = 0; y < 21; y++) { const b = y < 10 ? Math.sqrt(1 - ((10 - y) / 10.6) ** 2) * 8.6 : y < 15 ? 8.6 - (y - 10) * .25 : 7.2 - (y - 15) ** 1.6 * .32; for (let x = Math.ceil(-b); x <= b; x++) { const t = -x / 8.6 - (y - 8) / 15; p.set(14.5 + x, 7 + y, t > .75 ? '#ffe0a8' : (x === 2 && y > 2 && y < 16) || (x === -4 && y > 5 && y < 14) ? '#d9a06c' : t > -.1 ? '#f0c088' : t > -.75 ? '#d9a06c' : '#a86f4a'); } }
    if (v) { const V = K('#8f6ab0'), rand = d => ovaal(p, 14, 15 + d, 12, 4, (x, y, r) => d ? S(V, .5) : r > .85 ? L(V, .45) : x > 6 ? S(V, .2) : L(V, .1)); rand(1); rand(0);
      for (let x = -7; x <= 7; x++) { const zak = Math.round((1 - (x / 7.5) ** 2) * 2), t = Math.abs(x) > 5 ? 4 : Math.abs(x) > 3 ? 3 : 2; for (let y = t; y < 14 + zak; y++) { const lint = y > 9 + zak; p.set(14 + x, y, lint ? (x < -4 ? '#ffe58a' : x > 4 ? '#c47a30' : '#f4c752') : y === 13 + zak ? S(V, .4) : x < -3 ? L(V, .35) : x > 3 ? S(V, .35) : V); } }
      p.rect(18, 10, 3, 4, '#ffe58a').rect(22, 10, 3, 4, '#e2a23c').rect(21, 11, 1, 2, '#96532f').rect(19, 14, 1, 2, '#e2a23c').rect(22, 14, 1, 2, '#c47a30'); }
  });
  M.stofrollen = (roze = true) => doe(58, 58, p => {
    poot(p, 3, 6, 4, 50); poot(p, 51, 6, 4, 50); p.rect(7, 8, 44, 42, '#4a2c38'); doos(p, 2, 3, 54, 4, 4, EIK);
    const rol = (y, c, s) => { for (let x = 9; x < 46; x++) for (let j = 0; j < 9; j++) p.set(x, y + j, s === 1 && x % 6 < 2 ? S('#fff8ec', j / 24) : j < 2 ? L(c, .45) : j < 5 ? c : S(c, j > 6 ? .4 : .2)); if (s === 2) for (let x = 12; x < 44; x += 6) p.rect(x, y + 3, 2, 2, '#fff8ec'); ovaal(p, 46, y + 4, 3.6, 4.6, (a, b, r) => r < .35 ? '#6b4038' : r > .45 && r < .7 ? S(c, .25) : L(c, .4)); };
    [[10, '#4c8fb0', 1], [23, roze ? '#f27aa8' : '#5a9b6c', 0], [36, '#f4c752', 2]].forEach(([y, c, s]) => { rol(y, c, s); p.rect(6, y + 9, 46, 2, '#e0ac74').rect(6, y + 10, 46, 1, '#855340'); });
    if (roze) for (let y = 0; y < 8; y++) for (let x = 0; x < 14; x++) if (y < 7 || x & 1) p.set(13 + x, 28 + y, y > 4 ? '#ffd9d3' : x % 5 === 4 ? '#c4638f' : x % 5 === 0 ? '#ffb4c8' : '#f27aa8');
    doos(p, 6, 49, 46, 2, 3, NOOT);
  });
}

// Extra meubels per huis: molen, hoedenwinkel, pakhuis, smid, Kaat, kleding, Fenna en Joop, Moes. Zelfde blik als 50-meubels.js.
{
  const M = D.M, k0 = c => typeof c === 'string' ? K(c) : c;
  const L = (c, t = .3) => D.mix(k0(c), [255, 240, 200], t), S = (c, t = .3) => D.mix(k0(c), [50, 30, 90], t);
  const EIK = { l: '#f3cc92', t: '#e0ac74', v: '#c08a58', d: '#855340', n: '#6b4038' };
  const NOOT = { l: '#e0ac74', t: '#c08a58', v: '#a86f4a', d: '#6b4038', n: '#5a3228' };
  const PALIS = { l: '#c08a58', t: '#a86f4a', v: '#855340', d: '#54313a', n: '#4a2826' };
  const IJZER = { l: '#c9d0cc', t: '#7e869b', v: '#5d6480', d: '#3d3752', n: '#2a2440' };
  const BLAUW = { l: '#d8f0ec', t: '#a8d4dc', v: '#86b8cc', d: '#54809e', n: '#43688a' };
  const GROENIG = { l: '#c4dca0', t: '#86b086', v: '#5f9078', d: '#3a6460', n: '#2f5256' };
  const DIEP = '#3b2432';

  // ---- hulpjes, gelijk aan die van de andere meubels ----
  const vlak = (p, x, y, w, h, c, s = 1) => { p.rect(x, y, w, h, c); const a = S(c, .16), b = L(c, .16); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const q = R((x + i) / 5 | 0, y + j, s); if (q > .86) p.set(x + i, y + j, a); else if (q < .08) p.set(x + i, y + j, b); } };
  const doos = (p, x, y, w, t, h, k = NOOT, kant = 2) => {
    if (t) { vlak(p, x, y, w, t, k.t, 3); p.rect(x, y, w, 1, k.l); }
    vlak(p, x, y + t, w, h, k.v, 5); p.rect(x, y + t, w, 1, k.l).rect(x, y + t + 1, 1, h - 1, L(k.v, .22)).rect(x, y + t + h - 1, w, 1, k.n);
    if (kant) p.rect(x + w - kant, y + t + 1, kant, h - 1, k.d);
  };
  const poot = (p, x, y, w, h, k = NOOT) => p.rect(x, y, w, h, k.v).rect(x, y, 1, h, k.l).rect(x + w - 1, y, 1, h, k.n);
  const paneel = (p, x, y, w, h, k = NOOT) => p.rect(x, y, w, h, k.n).rect(x + 1, y + 1, w - 1, h - 1, k.l).rect(x + 1, y + 1, w - 2, h - 2, k.v);
  const ovaal = (p, cx, cy, rx, ry, c) => { if (rx === (rx | 0)) rx += .35; if (ry === (ry | 0)) ry += .35; for (let y = Math.ceil(-ry); y <= ry; y++) for (let x = Math.ceil(-rx); x <= rx; x++) { const r = Math.hypot(x / rx, y / ry); if (r <= 1) { const q = typeof c === 'function' ? c(x, y, r) : c; if (q) p.set(cx + x, cy + y, q); } } };
  const lijn = (p, x0, y0, x1, y1, c, d = 1) => { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1); for (let i = 0; i <= n; i++) p.rect(Math.round(x0 + (x1 - x0) * i / n), Math.round(y0 + (y1 - y0) * i / n), d, d, c); };
  const knop = (p, x, y) => { p.rect(x, y, 2, 2, '#c47a30'); p.set(x, y, '#ffe58a'); };
  const kast = (p, x, y, w, h, vakken, k = NOOT) => { doos(p, x, y, w, 5, h - 7, k, 3); p.rect(x + 1, y + h - 2, 5, 2, k.n).rect(x + w - 6, y + h - 2, 5, 2, k.n); const y0 = y + 8, H = h - 13, u = H / vakken, uit = []; p.rect(x + 3, y0, w - 7, H, DIEP).rect(x + 3, y0, w - 7, 2, '#2a1a2c'); for (let i = 1; i <= vakken; i++) { const Y = Math.round(y0 + u * i) - 2; p.rect(x + 3, Y, w - 7, 2, k.v).rect(x + 3, Y, w - 7, 1, k.l); uit.push(Y); } return uit; };
  // los ding met eigen donkere rand in een grotere tekening plakken
  const apart = (p, f) => { const q = new D.Doek(p.w, p.h); f(q); q.rand(); for (let y = 0; y < p.h; y++) for (let x = 0; x < p.w; x++) { const c = q.get(x, y); if (c && y < p.h - 2) p.set(x, y, c); } };
  // rond ding: h lagen zijkant, daarboven een ovaal bovenvlak
  const rond = (p, cx, cy, rx, ry, h, zij, top) => { for (let d = h; d > 0; d--) ovaal(p, cx, cy + d, rx, ry, (x, y) => y < 0 ? null : zij(x / rx, d, x)); ovaal(p, cx, cy, rx, ry, top); };
  // drie tinten langs een ronde zijkant
  const bol3 = c => u => u < -.72 ? L(c, .22) : u < -.4 ? L(c, .4) : u > .72 ? S(c, .48) : u > .35 ? S(c, .26) : c;
  // linnen zak; vul is de kleur van wat erin zit als hij open is
  const zak = (p, cx, y, h = 22, b0 = 9, vul = null, aar = true) => {
    for (let j = 0; j < h; j++) { const u = j / (h - 1), b = u < .14 ? b0 * .72 + u * b0 * 2 : u > .86 ? b0 * 1.18 - (u - .86) * b0 : b0 + Math.sin((u - .14) / .72 * Math.PI) * b0 * .25; for (let i = Math.ceil(-b); i <= b; i++) p.set(cx + i, y + j, i < -b + 3 ? '#fff4d8' : i > b - 4 ? '#b08c78' : R((i + 30) / 3 | 0, j, 4) > .85 ? '#d0b490' : '#e8d4b0'); }
    if (vul) { ovaal(p, cx, y + 1, b0 - 1, 3.6, (a, b, r) => r > .8 ? (b > 0 ? '#fff4d8' : '#c8a888') : R(a + 9, b + 9, 3) > .72 ? S(vul, .22) : R(a + 9, b + 9, 7) > .7 ? L(vul, .45) : vul); }
    else p.rect(cx - 3, y - 1, 7, 2, '#a86f4a').rect(cx - 5, y - 5, 4, 4, '#e8d4b0').rect(cx + 1, y - 5, 4, 4, '#c8a888').rect(cx - 2, y - 4, 4, 3, '#d0b490').rect(cx - 5, y - 5, 2, 1, '#fff4d8');
    if (aar) { const t = y + (h >> 1) - 3; p.rect(cx, t, 1, 9, '#c47a30').rect(cx - 1, t - 1, 3, 2, '#c47a30'); [1, 4].forEach(q => p.rect(cx - 3, t + q, 2, 2, '#c47a30').rect(cx + 2, t + q, 2, 2, '#c47a30').rect(cx - 1, t + q + 1, 3, 1, '#c47a30')); }
  };
  const hoefijzer = (p, x, y) => p.tekst(x, y, ['.lll.', 'lm.md', 'l...d', 'l...d', 'm...d', 'mm.dd'], { l: '#c9d0cc', m: '#7e869b', d: '#5d6480' });
  // dichte kist: bovenvlak 5, voorkant met lijst en schuine lat
  const kist = (p, x, y, w, h, k = NOOT, v = 0) => { doos(p, x, y, w, 5, h, k, 2); for (let i = 1; i * 6 < w; i++) p.rect(x + i * 6, y + 1, 1, 4, k.v); const Y = y + 5; for (let j = 6; j < h - 2; j += 5) p.rect(x + 1, Y + j, w - 3, 1, k.d);
    if (v === 1) { lijn(p, x + 3, Y + h - 5, x + w - 6, Y + 3, k.n, 3); lijn(p, x + 3, Y + h - 6, x + w - 6, Y + 2, k.t, 2); }
    if (v === 2) { const a = x + (w >> 1) - 1, b = Y + (h >> 1); p.rect(a, b - 3, 2, 7, '#4a2826').rect(a - 1, b - 2, 4, 1, '#4a2826').rect(a - 2, b - 1, 6, 1, '#4a2826'); }
    if (v === 3) { const a = x + (w >> 1) - 5, b = Y + (h >> 1) - 3; p.rect(a, b, 9, 6, '#fff4e0').rect(a + 1, b + 1, 6, 1, '#8a7ea0').rect(a + 1, b + 3, 4, 1, '#8a7ea0').rect(a + 6, b + 3, 2, 2, '#e2553f'); }
    p.rect(x, Y, 3, h, k.t).rect(x, Y, 1, h, k.l).rect(x + 3, Y + 1, 1, h - 2, k.n).rect(x + w - 4, Y + 1, 4, h - 1, k.d).rect(x + w - 5, Y + 1, 1, h - 2, k.n).rect(x, Y, w, 2, k.t).rect(x, Y, w, 1, k.l).rect(x, Y + h - 2, w - 2, 1, k.t).rect(x, Y + h - 1, w, 1, k.n); [[x + 1, Y + 1], [x + w - 3, Y + 1], [x + 1, Y + h - 3], [x + w - 3, Y + h - 3]].forEach(([a, b]) => p.set(a, b, '#4a2826')); };
  const touwbos = (p, cx, y, r = 7) => { for (let i = 3; i >= 0; i--) ovaal(p, cx, y - i * 2 - 2, r - (i === 3 ? .6 : 0), 2.6, (a, b, q) => i === 3 && q < .45 ? '#6b4038' : (a + b + i * 2 + 30) % 4 === 0 ? '#a87c58' : b > 0 ? '#d0a878' : '#f0d8a8'); };
  const spin = (p, x, y, r, n, sx = 1, sy = 1, c = '#d8d0e4') => { const pt = (i, q) => { const a = i / (n - 1) * Math.PI / 2; return [x + sx * Math.cos(a) * q, y + sy * Math.sin(a) * q]; }; const lang = [1, .9, 1, .86, 1, .9]; for (let i = 0; i < n; i++) { const e = pt(i, r * lang[i % 6]); lijn(p, x, y, Math.round(e[0]), Math.round(e[1]), c); } [.4, .64, .86].forEach(q => { for (let i = 0; i < n - 1; i++) { const a = pt(i, r * q), b = pt(i + 1, r * q), m = pt(i + .5, r * q * .84); lijn(p, Math.round(a[0]), Math.round(a[1]), Math.round(m[0]), Math.round(m[1]), c); lijn(p, Math.round(m[0]), Math.round(m[1]), Math.round(b[0]), Math.round(b[1]), c); } }); };

  // ---- molen ----
  M.maalwerk = () => doe(90, 96, p => {
    const as = (y0, y1, w = 9) => { for (let y = y0; y < y1; y++) for (let i = 0; i < w; i++) p.set(41 + i, y, i === 0 ? '#c08a58' : i < 3 ? '#e0ac74' : i < 5 ? '#c08a58' : i < 7 ? '#a86f4a' : '#6b4038'); };
    // onderstel
    p.rect(14, 76, 62, 9, '#4a2c38'); [16, 68].forEach(x => poot(p, x, 72, 5, 16, PALIS)); [10, 73].forEach(x => poot(p, x, 72, 7, 22)); p.rect(17, 86, 56, 3, '#855340').rect(17, 86, 56, 1, '#c08a58'); doos(p, 6, 62, 78, 9, 7, NOOT, 3);
    // ligger en loper
    const st = (u, x, d) => u < -.8 ? '#9294a4' : u < -.45 ? '#c9c8c6' : u > .75 ? '#5f5e76' : u > .35 ? '#777a90' : (R(x + 50, d, 3) > .82 ? '#777a90' : '#a4a5b0');
    rond(p, 45, 61, 32, 8.4, 5, (u, d, x) => d === 5 ? '#4d4a63' : st(u, x, d), '#777a90'); ovaal(p, 45, 61, 32, 8.4, (x, y, r) => y > 2 && r > .9 ? '#fff8ec' : null);
    rond(p, 45, 50, 29, 8.4, 9, (u, d, x) => d === 9 ? '#4d4a63' : d === 4 || d === 5 ? (u < -.4 ? '#7e869b' : u > .5 ? '#3d3752' : '#5d6480') : st(u, x, d), (x, y, r) => { if (r > .92) return y < 0 || x < -8 ? '#dedcd2' : '#c9c8c6'; const a = (Math.atan2(y * 3.4, x) + Math.PI) / Math.PI * 7; return r < .3 ? '#4d4a63' : a - (a | 0) < .16 ? '#8a8b9c' : '#b1b2b8'; });
    // trechter op een bokje, los van de as
    [[19, 44], [32, 44]].forEach(([x, y]) => poot(p, x, y, 3, 7)); apart(p, q => { for (let j = 0; j < 17; j++) { const b = 13 - j * .62; for (let i = Math.ceil(-b); i <= b; i++) q.set(25 + i, 30 + j, i < -b + 2 ? '#f3cc92' : i > b * .45 ? '#a86f4a' : (j % 6 === 5) ? '#a86f4a' : '#d9a06c'); } ovaal(q, 25, 30, 13, 3.6, (a, b, r) => r > .82 ? (b > 0 ? '#f3cc92' : '#c08a58') : R(a + 20, b + 9, 2) > .6 ? '#e2a23c' : '#f4c752'); q.rect(16, 42, 19, 3, '#a86f4a').rect(16, 42, 19, 1, '#e0ac74'); });
    // as met klauw, tandwiel erboven
    as(14, 50); p.rect(38, 47, 15, 4, '#5d6480').rect(38, 47, 15, 1, '#c9d0cc').rect(49, 48, 4, 3, '#3d3752'); p.rect(41, 34, 9, 2, '#5d6480').rect(41, 34, 4, 1, '#a3abb5');
    apart(p, q => { rond(q, 45, 10, 37, 7.4, 6, (u, d) => d === 1 ? L('#a86f4a', .3) : d > 5 ? '#54313a' : bol3('#a86f4a')(u), (x, y, r) => r > .95 ? '#f3cc92' : r > .72 ? '#d9a06c' : r > .66 ? '#855340' : null); });
    ovaal(p, 45, 10, 24.5, 4.9, (x, y) => y < -2 ? '#6b4038' : '#4a2c38'); lijn(p, 20, 10, 70, 10, '#c08a58', 2); lijn(p, 20, 12, 70, 12, '#6b4038'); p.rect(43, 6, 5, 10, '#c08a58').rect(48, 6, 1, 10, '#6b4038');
    // houten kammen rondom
    for (let i = 0; i < 21; i++) { const a = Math.PI * (i + .5) / 21, x = Math.round(45 + Math.cos(a) * 36.5), y = Math.round(13 + Math.sin(a) * 7.4); p.rect(x - 1, y, 3, 6, '#54313a').rect(x - 1, y, 2, 5, i > 14 ? '#f3cc92' : i < 6 ? '#a86f4a' : '#e0ac74'); }
    as(0, 10); p.rect(39, 7, 13, 4, '#855340').rect(39, 7, 13, 1, '#e0ac74');
    // meelgoot en zak
    apart(p, q => { zak(q, 58, 79, 15, 7.5, '#fffdf4', false); }); for (let j = 0; j < 15; j++) { const x = 54 + (j >> 2); p.rect(x - 2, 65 + j, 11, 1, '#fffdf4').rect(x - 2, 65 + j, 2, 1, '#e0ac74').rect(x + 7, 65 + j, 2, 1, '#855340').rect(x - 3, 65 + j, 1, 1, '#5a3228').rect(x + 9, 65 + j, 1, 1, '#4a2826'); if (j % 4 === 1) p.rect(x + 2, 65 + j, 2, 1, '#dcd2dc'); }
    [[36, 92], [40, 93], [44, 92], [69, 93], [72, 92]].forEach(([x, y]) => p.rect(x, y, 2, 1, '#fff4e0'));
  });
  M.ladder = () => doe(34, 74, p => {
    p.rect(2, 2, 30, 23, '#855340').rect(2, 2, 30, 1, '#e0ac74').rect(2, 2, 2, 23, '#c08a58').rect(30, 3, 2, 22, '#54313a').rect(5, 5, 24, 17, '#1e1428').rect(5, 5, 24, 3, '#150d20').rect(2, 22, 30, 3, '#a86f4a').rect(2, 22, 30, 1, '#e0ac74').rect(2, 24, 30, 1, '#5a3228');
    const r = y => (y - 6) / 65 * 4; for (let y = 6; y < 72; y++) { const t = Math.max(0, .55 - (y - 6) * .035), a = Math.round(9 - r(y)), b = Math.round(22 + r(y)); if (y > 9 && (y - 10) % 7 < 3 && y < 69) p.rect(a + 2, y, b - a - 2, 1, S(['#f3cc92', '#c08a58', '#6b4038'][(y - 10) % 7], t)); p.rect(a, y, 1, 1, S('#f3cc92', t)).rect(a + 1, y, 1, 1, S('#d9a06c', t)).rect(a + 2, y, 1, 1, S('#855340', t)).rect(b, y, 1, 1, S('#e0ac74', t)).rect(b + 1, y, 1, 1, S('#a86f4a', t)).rect(b + 2, y, 1, 1, S('#6b4038', t)); }
  });
  M.meelzak1 = () => doe(28, 32, p => zak(p, 13, 8, 22, 9));
  M.meelbak = () => doe(46, 30, p => {
    poot(p, 5, 20, 4, 8); poot(p, 36, 20, 4, 8); for (let j = 0; j < 13; j++) { const b = 20 - (j >> 2); p.rect(23 - b, 12 + j, b * 2, 1, j === 0 ? '#e0ac74' : j === 6 ? '#855340' : j === 12 ? '#5a3228' : '#a86f4a').rect(23 - b, 12 + j, 1, 1, '#e0ac74').rect(20 + b, 12 + j, 3, 1, '#6b4038'); }
    p.rect(2, 5, 42, 8, '#c08a58').rect(2, 5, 42, 1, '#f3cc92').rect(2, 12, 42, 1, '#f3cc92').rect(42, 6, 2, 7, '#855340').rect(5, 7, 36, 4, '#855340'); ovaal(p, 22, 8, 17, 4.4, (x, y, r) => y > 2 ? null : x + y * 3 < -8 ? '#fffdf4' : x > 9 ? '#dcd2dc' : '#f7efe8');
    lijn(p, 30, 7, 37, 2, '#855340', 2); lijn(p, 30, 6, 36, 2, '#e0ac74', 1); p.rect(25, 6, 7, 3, '#c08a58').rect(25, 6, 7, 1, '#f3cc92');
  });

  // ---- hoedenwinkel, vijf jaar dicht ----
  // verschoten: kleur naar stoffig lila
  const vaal = (c, t = .22) => D.mix(k0(c), [206, 192, 200], t);
  const hdoos = (p, cx, y, r, h, c, d, m, strik) => apart(p, q => { const C = vaal(c), B = vaal(d);
    rond(q, cx, y, r - 1, r * .3, h, (u, n, x) => { const b = bol3(C)(u), m2 = m === 1 ? (x + 60) % 6 < 2 : m === 2 ? (x + 60) % 6 < 2 && (n + (x + 60 >> 3) * 3) % 6 < 2 : m === 3 ? n % 5 < 2 : 0; const lint = Math.abs(x) < 2; return n === h ? S(b, .35) : lint ? (u > .1 ? S(B, .1) : B) : m2 ? (u > .35 ? S(L(C, .6), .25) : L(C, .6)) : b; }, null);
    rond(q, cx, y, r, r * .32, 4, (u, n, x) => n === 4 ? S(C, .45) : Math.abs(x) < 2 ? B : u < -.4 ? L(C, .5) : u > .4 ? S(C, .2) : L(C, .2), (x, yy, rr) => Math.abs(x) < 2 || (Math.abs(yy) < 1 && rr < .95) ? B : rr > .9 ? L(C, .6) : R(x + 40, yy + 9, 6) > .93 ? '#e4dce4' : L(C, .32));
    if (strik) q.tekst(cx - 5, y - 4, ['.ll...ll.', 'l.ml.lm.d', 'lmmlllmmd', '.mdlmdmd.', '...lm....'].map(s => ' ' + s), { l: L(d, .35), m: k0(d), d: S(d, .35) }); });
  M.hoedendozen = (v = 0) => v ? doe(48, 32, p => { hdoos(p, 14, 14, 11, 11, '#e2553f', '#fff4d8', 1); hdoos(p, 13, 6, 9, 6, '#f4c752', '#4c8fb0', 0, 1); hdoos(p, 35, 15, 10, 11, '#4aa08a', '#f7ecd4', 2, 1); })
    : doe(36, 60, p => { hdoos(p, 17, 43, 15, 10, '#4c8fb0', '#fff4d8', 1); hdoos(p, 19, 32, 13, 9, '#e0568f', '#f4c752', 2); hdoos(p, 16, 22, 12, 8, '#f4c752', '#e2553f', 0); hdoos(p, 19, 14, 10, 6, '#5aa870', '#fff4d8', 3); hdoos(p, 17, 7, 8, 5, '#8f6ab0', '#f6b0bb', 0, 1); });
  M.spiegel = () => doe(34, 60, p => {
    poot(p, 3, 14, 3, 40, NOOT); poot(p, 28, 14, 3, 40, NOOT); [4, 29].forEach(x => ovaal(p, x, 12, 1.6, 1.6, '#f3cc92')); lijn(p, 4, 53, 2, 56, '#a86f4a', 2); lijn(p, 29, 53, 30, 56, '#6b4038', 2); p.rect(5, 50, 24, 3, '#a86f4a').rect(5, 50, 24, 1, '#e0ac74').rect(5, 52, 24, 1, '#5a3228');
    ovaal(p, 16.5, 25, 11.4, 22.4, (x, y, r) => { if (r > .84) return x + y * .5 < -4 ? '#ffe58a' : x + y * .5 > 5 ? '#96532f' : '#d69a3c'; if (r > .78) return '#5a3228'; const s = x + y * .8; let c = s > -7 && s < -3 || s > 0 && s < 1.6 ? '#d4ecec' : y < -4 ? '#9cc8d4' : '#7fb0c4'; if (y > 4 && R(x + 20, y + 30, 5) < (y - 2) / 22) c = y > 11 ? '#c8bccc' : '#b0b4c4'; return c; });
    p.rect(3, 24, 4, 3, '#f4c752').rect(26, 24, 4, 3, '#96532f'); const b = '#3f4a6c'; lijn(p, 24, 12, 19, 20, b); lijn(p, 19, 20, 21, 25, b); lijn(p, 21, 25, 15, 33, b); lijn(p, 19, 20, 11, 22, b); lijn(p, 21, 25, 24, 28, b); lijn(p, 15, 33, 16, 38, b); lijn(p, 23, 12, 18, 20, '#f4fbf4'); lijn(p, 20, 26, 14, 33, '#f4fbf4'); p.rect(15, 2, 4, 2, '#ffe58a');
  });
  // laken: c geeft per hoogte links, rechts; plooien lopen naar beneden uit
  const plooi = (x, y, w, s) => { const u = Math.sin(x * .55 + s) + Math.sin(x * .23 + s * 2) * .7; return u > .95 ? '#fffdf6' : u > -.35 ? '#ece4ea' : u > -1 ? '#cfc4d6' : '#b0a4c0'; };
  M.lakenstoel = () => doe(34, 44, p => {
    [[6, 36], [25, 36]].forEach(([x, y]) => poot(p, x, y, 3, 6)); 
    for (let y = 3; y < 24; y++) { const b = y < 6 ? 7 + (y - 3) : 9.5 + (y - 6) * .1; for (let x = Math.ceil(-b); x <= b; x++) p.set(16 + x, y, y < 5 ? '#fffdf6' : x < -b + 2 ? '#fffdf6' : x > b - 3 ? '#b0a4c0' : y > 19 ? '#b0a4c0' : y > 8 && (x === 3 - (y >> 3) || x === -5) ? '#cfc4d6' : x > 3 ? '#dcd2e0' : '#f4eef0'); }
    for (let y = 21; y < 28; y++) { const b = 11 + (y - 21) * .35; for (let x = Math.ceil(-b); x <= b; x++) p.set(16 + x, y, y > 25 && x > -4 ? '#fffdf6' : x > 7 ? '#dcd2e0' : (x + y * 2) % 17 === 0 ? '#dcd2e0' : '#fffaf0'); }
    for (let x = -14; x <= 14; x++) { const o = 38 + Math.round(Math.sin(x * .9) * 1.3); for (let y = 28; y < o; y++) { const b = 13 + (y - 28) * .16; if (Math.abs(x) <= b) p.set(16 + x, y, y === o - 1 ? '#9a8cb0' : y === 28 ? '#fffdf6' : x < -b + 2 ? '#fffdf6' : x > b - 3 ? '#a89ab8' : plooi(x + (x * (y - 28) * -.012), y, 0, 2)); } }
  });
  M.lakenkast = () => doe(50, 62, p => {
    [[6, 54], [38, 54]].forEach(([x, y]) => p.rect(x, y, 6, 6, '#855340').rect(x, y, 1, 6, '#c08a58').rect(x + 5, y, 1, 6, '#5a3228'));
    for (let y = 2; y < 12; y++) { const b = 20 + Math.min(2, (y - 2) * .5); for (let x = Math.ceil(-b); x <= b; x++) p.set(24 + x, y, y === 2 || y === 11 ? '#fffdf6' : (x + y * 3 + 60) % 23 < 2 ? '#dcd2e0' : x > 14 ? '#ece4ea' : '#fffaf0'); }
    for (let x = -23; x <= 23; x++) { const o = 57 + Math.round(Math.sin(x * .62 + 1) * 1.6 - (x > 6 && x < 15 ? 3 - Math.abs(x - 10) * .5 : 0)); for (let y = 12; y < o; y++) { const b = 21.5 + (y - 12) * .035; if (Math.abs(x) > b) continue; const t = (y - 12) / 45; let c = plooi(x * (1 - t * .1), y, 0, 1); if (t < .22 && c === '#b0a4c0') c = '#cfc4d6'; if (t < .1) c = c === '#fffdf6' ? c : '#ece4ea'; if (x < -b + 2) c = '#fffdf6'; if (x > b - 4) c = '#a89ab8'; if (y === o - 1) c = '#9a8cb0'; p.set(24 + x, y, c); } }
    lijn(p, 8, 14, 14, 20, '#cfc4d6'); lijn(p, 40, 14, 33, 22, '#b0a4c0'); lijn(p, 39, 14, 32, 22, '#fffdf6'); [[10, 5], [22, 4], [32, 7], [17, 8]].forEach(([x, y]) => p.rect(x, y, 4, 1, '#c8bccc'));
  });
  // hoort met de punt linksboven in de hoek van muur en plafond, geen rand
  M.spinnenweb = () => doe(32, 28, p => { spin(p, 0, 0, 27, 5, 1.12, 1); lijn(p, 21, 12, 21, 19, '#d8d0e4'); p.rect(20, 20, 3, 4, '#3b2a48').rect(20, 20, 2, 1, '#7a6a90'); [[18, 19], [24, 19], [18, 21], [24, 21], [19, 24], [23, 24]].forEach(([x, y]) => p.set(x, y, '#3b2a48')); [19, 23].forEach(x => p.rect(x, 21, 1, 1, '#3b2a48')); }, false);
  M.hoedenrek = () => doe(60, 58, p => {
    const Y = kast(p, 2, 10, 56, 46, 2, PALIS); Y[1] = 49; p.rect(5, 18, 49, 31, DIEP).rect(5, 18, 49, 2, '#2a1a2c'); p.rect(5, 32, 49, 3, '#855340').rect(5, 32, 49, 1, '#c08a58').rect(5, 49, 49, 1, '#c08a58').rect(5, 50, 49, 1, '#855340'); 
    const st = (x, y) => { p.rect(x + 3, y - 4, 2, 3, '#c08a58').rect(x + 4, y - 4, 1, 3, '#6b4038').rect(x + 1, y - 1, 6, 1, '#e0ac74'); ovaal(p, x + 3.5, y - 7, 3.6, 3.4, (a, b) => a + b < -2 ? '#ffe0a8' : a + b > 2 ? '#a86f4a' : '#e0b078'); };
    [8, 25, 43].forEach(x => st(x, 32)); [8, 43].forEach(x => st(x, 49)); p.rect(23, 45, 3, 4, '#e0ac74').rect(26, 43, 8, 6, '#c08a58').rect(26, 43, 8, 1, '#ffe0a8').rect(27, 48, 7, 1, '#855340').rect(24, 48, 3, 1, '#855340');
    [[12, 14], [30, 9], [44, 6]].forEach(([x, w]) => p.rect(x, 12, w, 1, '#d8cbd6')); lijn(p, 53, 20, 46, 20, '#a89ab8'); lijn(p, 53, 20, 53, 27, '#a89ab8'); lijn(p, 53, 20, 48, 25, '#a89ab8'); lijn(p, 49, 20, 53, 24, '#a89ab8');
    // bordje met een hoed, op twee haken
    p.rect(14, 2, 32, 11, '#6b4038').rect(15, 3, 30, 9, '#f7e4c0').rect(15, 11, 30, 1, '#c8a888').rect(14, 2, 32, 1, '#c08a58'); p.rect(26, 4, 8, 5, '#7a5a96').rect(26, 4, 2, 5, '#a888c0').rect(26, 7, 8, 1, '#f4c752').rect(22, 9, 16, 1, '#7a5a96'); [18, 41].forEach(x => p.rect(x, 6, 2, 2, '#c8a888'));
  });
  M.stofpluis = () => doe(22, 12, p => { const T = ['#8d8299', '#aaa0b4', '#c6bccb', '#e0d8e0'].map(K); p.schaduwbol(15, 7.5, 3.4, 2.4, T, 5, .3); p.schaduwbol(8, 6.4, 5.4, 3.6, T, 3, .3); lijn(p, 5, 6, 8, 5, '#8d8299'); lijn(p, 9, 7, 11, 6, '#8d8299'); p.rect(6, 4, 2, 1, '#f4eef0'); p.set(19, 9, '#aaa0b4'); for (let x = 0; x < 22; x++) for (let y = 10; y < 12; y++) p.set(x, y, '#000000', 0); });

  // ---- pakhuis ----
  M.stelling = (v = 0) => doe(68, 66, p => {
    p.rect(6, 6, 56, 54, '#40293a'); lijn(p, 7, 58, 59, 8, '#5a3a40', 2); lijn(p, 7, 8, 59, 58, '#5a3a40', 2);
    const Y = [22, 41, 58], plank = y => p.rect(4, y, 60, 2, '#c08a58').rect(4, y, 60, 1, '#f3cc92').rect(4, y + 2, 60, 2, '#855340').rect(4, y + 3, 60, 1, '#5a3228'); Y.forEach(plank);
    const a = f => { const q = new D.Doek(p.w, p.h); f(q); q.rand(); for (let y = 0; y < p.h; y++) for (let x = 0; x < p.w; x++) { const c = q.get(x, y); if (c && !Y.includes(y)) p.set(x, y, c); } };
    const mand = (q, cx, y, w, h, vul) => { ovaal(q, cx, y - h, w, 2.6, '#54313a'); if (vul) for (let i = 0; i < 6; i++) { const x = cx - w + 3 + i * (w * 2 - 7) / 5 | 0, t = y - h - 1 - (i % 2) * 2; q.rect(x, t, 4, 4, vul).rect(x, t, 2, 1, L(vul, .5)); } for (let j = 0; j < h; j++) { const b = w - j * .28; for (let i = Math.ceil(-b); i <= b; i++) q.set(cx + i, y - h + j, j < 2 ? '#e0b078' : ((i + 40 >> 1) + (j >> 1)) & 1 ? (i > b * .4 ? '#a86f4a' : '#d9a06c') : (i > b * .4 ? '#6b4038' : '#a86f4a')); } };
    const fl = (q, x, y, c, h) => { q.rect(x, y - h + 5, 5, h - 5, c).rect(x + 1, y - h, 3, 5, c).rect(x + 1, y - h, 3, 1, '#e0ac74').rect(x + 4, y - h + 5, 1, h - 5, S(c, .4)).rect(x, y - h + 6, 1, h - 8, L(c, .55)).rect(x + 1, y - 5, 3, 2, '#f7ecd4'); };
    if (!v) { a(q => kist(q, 8, 7, 20, 10, NOOT, 0)); a(q => touwbos(q, 37, 21, 7)); a(q => kist(q, 46, 10, 14, 7, EIK, 0)); a(q => touwbos(q, 16, 40, 7)); a(q => kist(q, 26, 28, 16, 8, EIK, 3)); a(q => kist(q, 44, 26, 16, 10, NOOT, 0)); a(q => kist(q, 8, 45, 24, 8, NOOT, 3)); a(q => kist(q, 34, 46, 13, 7, EIK, 0)); a(q => touwbos(q, 54, 57, 5)); }
    else { a(q => mand(q, 17, 22, 9, 9, '#e2553f')); [['#4f9a50', 13], ['#c47a30', 11], ['#4c8fb0', 14], ['#a8434a', 11], ['#4f9a50', 12]].forEach(([c, h], i) => a(q => fl(q, 30 + i * 6, 22, c, h)));
      // net over de middelste plank, met kurken
      a(q => { for (let x = 0; x < 32; x++) { const t = 30 - Math.round(Math.sin(x / 31 * Math.PI) * 3 + Math.sin(x / 3) * .8), o = 41; for (let y = t; y < o; y++) q.set(8 + x, y, (x + y) % 6 === 0 || (x - y + 102) % 6 === 0 ? '#f0dcb0' : y < 32 ? '#6f7a86' : '#4d4a63'); } });
      [[14, 32], [24, 30], [33, 33], [18, 37]].forEach(([x, y], i) => ovaal(p, x, y, 2, 2, (s, t) => s + t < -1 ? '#ffb0a0' : i & 1 ? '#f4c752' : '#e2553f')); a(q => mand(q, 51, 41, 8, 10)); a(q => mand(q, 16, 58, 8, 8, '#7dbb52')); a(q => mand(q, 51, 58, 8, 9, '#f0a93c')); [['#c47a30', 9], ['#4c8fb0', 9], ['#4f9a50', 9]].forEach(([c, h], i) => a(q => fl(q, 26 + i * 6, 58, c, h))); }
    [[3, NOOT], [61, PALIS]].forEach(([x, k]) => { poot(p, x, 3, 4, 61, k); p.rect(x, 2, 4, 1, k.l); Y.forEach(y => p.set(x + 1, y + 1, '#4a2826')); });
  });
  M.kistenberg = (v = 0) => doe(52, 58, p => {
    const a = (...r) => apart(p, q => kist(q, ...r));
    if (!v) { a(2, 34, 24, 17, NOOT, 1); a(26, 34, 24, 17, NOOT, 3); a(5, 18, 21, 15, EIK, 2); a(27, 20, 19, 13, NOOT, 1); a(14, 3, 22, 14, NOOT, 1); }
    else { a(2, 31, 30, 20, NOOT, 1); a(33, 39, 17, 12, EIK, 0); a(32, 26, 16, 11, NOOT, 2); a(4, 16, 25, 14, EIK, 3); a(8, 3, 17, 11, NOOT, 1); touwbosje(p); }
  });
  const touwbosje = p => apart(p, q => touwbos(q, 40, 24, 6));
  M.ankerbinnen = () => doe(44, 42, p => {
    doos(p, 3, 12, 38, 8, 20, NOOT, 3); p.rect(3, 29, 38, 1, '#6b4038'); [[6, 24], [35, 24], [6, 34], [35, 34]].forEach(([x, y]) => p.rect(x, y, 2, 2, '#4a2826'));
    const q = new D.Doek(44, 42), s = Math.sin(.16), c = Math.cos(.16); for (let y = 0; y < 42; y++) for (let x = 0; x < 44; x++) { const dx = x - 21, dy = y - 21, u = dx * c + dy * s, w = -dx * s + dy * c, r = Math.hypot(u, w - 3), ring = Math.hypot(u, w + 15.5), au = Math.abs(u);
      const steel = au < 2.1 && w > -12.5 && w < 16, stok = Math.abs(w + 9) < 1.6 && au < 8.5, boog = w > 4 && r < 14 && r > 10.3, punt = w > -1 && w < 7 && Math.abs(au - 12) < (w + 1) * .75 && au < 15.5;
      if (y > 39) continue; if (ring < 4 && ring > 2) q.set(x, y, u + w < -16 ? '#c9d0cc' : '#7e869b'); else if (steel || stok || boog || punt) q.set(x, y, R(x >> 1, y >> 1, 6) > .86 ? '#a8604a' : (steel && w < 14 ? u < -.7 : stok ? w < -9.4 : boog ? r < 11.6 : u < -12 || u > 0 && u < 12) ? '#a3abb5' : '#5d6480'); }
    q.rand(.2); for (let y = 0; y < 40; y++) for (let x = 0; x < 44; x++) { const k = q.get(x, y); if (k) p.set(x, y, k); }
  });
  M.pallet = () => doe(54, 40, p => {
    p.rect(4, 32, 46, 5, '#4a2826'); [3, 24, 46].forEach(x => poot(p, x, 32, 5, 6)); vlak(p, 2, 24, 50, 6, '#c08a58', 3); for (let x = 2; x < 52; x += 7) p.rect(x, 24, 1, 6, '#855340'); p.rect(2, 24, 50, 1, '#e0ac74').rect(2, 30, 50, 3, '#a86f4a').rect(2, 30, 50, 1, '#f3cc92').rect(2, 32, 50, 1, '#5a3228');
    const lig = (x, y, w, s) => apart(p, q => { for (let j = 0; j < 11; j++) { const b = w / 2 - (j < 2 ? 2 - j : j > 8 ? j - 8 : 0) - (j > 3 && j < 7 ? .8 : 0); for (let i = Math.ceil(-b); i <= b; i++) q.set(x + w / 2 + i, y + j, j < 2 ? '#fff4d8' : j < 5 ? (i > b - 3 ? '#d0b490' : '#f0dfbc') : j > 8 ? '#a87f6c' : i > b - 4 ? '#b08c78' : i < -b + 2 ? '#fff4d8' : R((i + 30) / 3 | 0, j, s) > .8 ? '#d0b490' : '#e8d4b0'); } q.rect(x + 2, y + 2, 1, 7, '#a86f4a').rect(x + w - 2, y + 2, 1, 7, '#855340'); const m = x + (w >> 1); q.rect(m - 3, y + 5, 7, 1, s & 1 ? '#4c8fb0' : '#cb5f4f').rect(m - 2, y + 7, 5, 1, s & 1 ? '#4c8fb0' : '#cb5f4f'); });
    lig(4, 17, 23, 1); lig(28, 17, 22, 2); lig(6, 9, 21, 2); lig(27, 9, 20, 3); lig(15, 2, 22, 1);
  });

  // ---- smid ----
  const kool = (p, x, y, s) => { const n = R(x, y, s) > .5 ? 5 : 4; p.rect(x, y, n, 4, '#2f2944').rect(x + 1, y - 1, n - 2, 1, '#5d6480').rect(x, y, 2, 1, '#7e869b').rect(x + n - 1, y + 1, 1, 3, '#1e1830'); if (R(x, y, 9) > .7) p.set(x + 1, y, '#c9d0cc'); };
  M.kolenbak = () => doe(46, 40, p => {
    p.rect(4, 17, 38, 8, '#2a2440'); for (let r = 0; r < 5; r++) for (let i = 0; i < 9; i++) { const b = 6 + r * 3.4, x = 22 - b + i * 4 + (r & 1) * 2; if (x < 22 + b - 2) kool(p, Math.round(x), 9 + r * 3, r); }
    apart(p, q => { lijn(q, 26, 17, 37, 4, '#a86f4a', 3); lijn(q, 26, 16, 36, 4, '#e0ac74', 1); q.rect(34, 2, 7, 3, '#c08a58').rect(34, 2, 7, 1, '#f3cc92'); for (let j = 0; j < 7; j++) q.rect(20 - (j >> 1), 14 + j, 9 - (j >> 2), 1, j < 2 ? '#c9d0cc' : j > 5 ? '#5d6480' : '#7e869b'); }); [[12, 20], [18, 21], [24, 21], [29, 20], [35, 21], [7, 21]].forEach(([x, y]) => kool(p, x, y, 4));
    doos(p, 2, 24, 42, 0, 14, NOOT, 3); p.rect(2, 30, 42, 1, '#6b4038').rect(2, 24, 42, 1, '#f3cc92'); [6, 34].forEach(x => { p.rect(x, 24, 4, 14, '#5d6480').rect(x, 24, 1, 14, '#a3abb5').rect(x + 3, 24, 1, 14, '#3d3752'); p.set(x + 1, 27, '#c9d0cc'); p.set(x + 1, 34, '#c9d0cc'); });
  });
  M.waterbak = () => doe(42, 32, p => {
    rond(p, 20, 10, 18, 7, 12, (u, d, x) => d === 4 || d === 5 || d === 10 ? (u < -.5 ? '#c9d0cc' : u > .4 ? '#3d3752' : '#7e869b') : (x + 60) % 5 === 0 ? '#6b4038' : bol3('#a86f4a')(u), (x, y, r) => { if (r > .86) return y < 0 || x < -6 ? '#f3cc92' : '#e0ac74'; if (r > .78) return '#54313a'; return y < -4 ? '#3a5f8a' : (y === -1 && x > -9 && x < -1) || (y === 2 && x > 2 && x < 9) || (y === 1 && x < -6 && x > -10) ? '#c9f0ee' : y < 0 ? '#4c8fb0' : '#5fa6c0'; });
    // houten schep die drijft, steel op de rand
    apart(p, q => { lijn(q, 26, 10, 35, 4, '#a86f4a', 2); lijn(q, 26, 9, 35, 3, '#f3cc92'); ovaal(q, 23, 11, 4, 2.4, (x, y, r) => r > .7 ? '#e0ac74' : '#6b4038'); });
  });
  M.ijzerrek = () => doe(46, 54, p => {
    p.rect(5, 8, 36, 40, '#4a2c38'); doos(p, 3, 41, 40, 5, 6, NOOT, 3); p.rect(6, 42, 34, 3, '#4a2826');
    [[8, 14, '#7e869b', 2], [12, 9, '#a3abb5', 3], [17, 17, '#7e869b', 2], [21, 12, '#5d6480', 3], [26, 7, '#a3abb5', 2]].forEach(([x, y, c, w], i) => { p.rect(x, y, w, 46 - y, c).rect(x, y, 1, 46 - y, L(c, .45)).rect(x + w, y, 1, 46 - y, '#2a2440'); if (i === 3) p.rect(x, y, w, 7, '#f0823c').rect(x, y, w, 3, '#ffd772'); });
    p.rect(5, 26, 36, 4, '#a86f4a').rect(5, 26, 36, 1, '#e0ac74').rect(5, 29, 36, 1, '#5a3228'); p.rect(5, 6, 36, 4, '#a86f4a').rect(5, 6, 36, 1, '#f3cc92').rect(5, 9, 36, 1, '#5a3228');
    [13, 33].forEach(y => { p.rect(33, y - 2, 2, 3, '#c9d0cc'); hoefijzer(p, 32, y); }); hoefijzer(p, 32, 20); [[3, NOOT], [39, PALIS]].forEach(([x, k]) => { poot(p, x, 3, 4, 49, k); p.rect(x, 2, 4, 1, k.l); }); p.rect(2, 50, 7, 2, '#6b4038').rect(37, 50, 7, 2, '#54313a');
  });
  M.werkbank = () => doe(62, 48, p => {
    p.rect(8, 28, 46, 14, '#40293a'); p.rect(6, 38, 50, 3, '#855340').rect(6, 38, 50, 1, '#c08a58'); poot(p, 4, 24, 6, 22); poot(p, 52, 24, 6, 22, PALIS); doos(p, 2, 13, 58, 9, 5, EIK, 3); doos(p, 13, 27, 20, 0, 8, NOOT, 1); p.rect(21, 30, 4, 2, '#5d6480').rect(21, 30, 4, 1, '#c9d0cc');
    p.rect(40, 33, 9, 5, '#5d6480').rect(40, 33, 9, 1, '#a3abb5').rect(43, 31, 3, 2, '#3d3752');
    // bankschroef op de linkerhoek
    apart(p, q => { q.rect(9, 14, 13, 4, '#3d3752').rect(9, 14, 13, 1, '#7e869b').rect(11, 9, 6, 6, '#5d6480').rect(9, 4, 7, 7, '#7e869b').rect(9, 4, 7, 1, '#e4e8e0').rect(9, 4, 1, 7, '#c9d0cc').rect(14, 5, 2, 6, '#5d6480').rect(16, 7, 3, 2, '#a3abb5').rect(19, 4, 5, 8, '#7e869b').rect(19, 4, 5, 1, '#e4e8e0').rect(22, 5, 2, 7, '#3d3752').rect(24, 7, 5, 2, '#a3abb5').rect(29, 3, 2, 10, '#c9d0cc').rect(30, 4, 1, 9, '#5d6480').rect(28, 2, 4, 2, '#a3abb5').rect(28, 12, 4, 2, '#5d6480'); });
    apart(p, q => { q.rect(39, 17, 11, 3, '#c0634a').rect(39, 17, 11, 1, '#f0a078'); q.rect(48, 11, 5, 9, '#7e869b').rect(48, 11, 5, 1, '#e4e8e0').rect(48, 11, 1, 9, '#c9d0cc').rect(52, 12, 1, 8, '#3d3752'); }); apart(p, q => hoefijzer(q, 32, 14));
  });

  // ---- Kaat ----
  const ei = (p, x, y, c = '#fff4e0') => p.rect(x + 1, y, 2, 1, c).rect(x, y + 1, 4, 3, c).rect(x + 1, y + 4, 2, 1, S(c, .25)).rect(x + 3, y + 2, 1, 2, S(c, .25)).rect(x + 1, y + 1, 1, 1, '#fffdf6');
  const EI = ['#fff4e0', '#e8b48c', '#f7dcc0', '#d99c74'];
  M.eierkast = () => doe(52, 62, p => {
    const Y = kast(p, 2, 2, 48, 58, 3), [a, b, c] = Y;
    // melk
    [7, 20, 33].forEach((x, i) => { const y = a - 11; if (i === 1) { p.rect(x + 1, y + 1, 9, 2, '#a3abb5').rect(x + 3, y + 3, 5, 2, '#7e869b').rect(x, y + 5, 11, 6, '#a3abb5').rect(x, y + 5, 2, 6, '#e4e8e0').rect(x + 8, y + 5, 3, 6, '#5d6480').rect(x + 2, y + 1, 4, 1, '#e4e8e0'); } else { p.rect(x + 1, y + 1, 8, 10, '#f7ecd4').rect(x, y + 4, 10, 6, '#f7ecd4').rect(x, y + 4, 1, 6, '#fffdf6').rect(x + 8, y + 2, 2, 9, '#c8b4c0').rect(x + 1, y + 1, 8, 2, '#fffdf6').rect(x + 2, y + 2, 6, 1, '#dce8ee').rect(x + 1, y + 6, 8, 2, '#4c8fb0').rect(x + 10, y + 4, 2, 1, '#f7ecd4').rect(x + 11, y + 4, 1, 4, '#c8b4c0').rect(x + 10, y + 7, 1, 1, '#c8b4c0'); } });
    // kaas: heel wiel, stuk uit wiel, rood bolletje
    const wiel = (x, y, w, h, k, l, d) => p.rect(x + 1, y - h, w - 2, h, k).rect(x, y - h + 2, w, h - 3, k).rect(x + 1, y - h, w - 2, 2, l).rect(x + w - 3, y - h + 2, 3, h - 3, d).rect(x + 1, y - 1, w - 2, 1, d); wiel(7, b, 15, 6, '#f4c752', '#fff0a8', '#c47a30'); wiel(8, b - 6, 13, 5, '#e2a23c', '#ffd772', '#a8623a');
    p.rect(24, b - 7, 12, 7, '#f4c752').rect(24, b - 1, 12, 1, '#c47a30'); for (let i = 0; i < 4; i++) p.rect(24 + i * 3, b - 8 - i, 12 - i * 3, 1, '#fff0a8'); p.rect(26, b - 5, 2, 2, '#c47a30').rect(31, b - 4, 3, 2, '#c47a30').rect(29, b - 6, 1, 1, '#c47a30'); ovaal(p, 41, b - 4, 3.6, 3.6, (x, y) => x + y < -2 ? '#ff9a7c' : x + y > 2 ? '#a8434a' : '#e2553f');
    // eieren in twee bakjes stro
    [7, 26].forEach((x, n) => { for (let i = 0; i < 3; i++) { const X = x + 1 + i * 5, k = EI[(i + n * 2) % 4]; p.rect(X + 1, c - 10, 2, 1, k).rect(X, c - 9, 4, 6, k).rect(X + 3, c - 8, 1, 5, S(k, .3)).rect(X + 1, c - 8, 1, 2, '#fffdf6'); } p.rect(x - 1, c - 4, 18, 4, '#c08a58').rect(x - 1, c - 4, 18, 1, '#f3cc92').rect(x + 15, c - 3, 2, 3, '#855340'); for (let i = 1; i < 16; i += 4) p.rect(x + i, c - 5, 2, 1, '#f4c752'); });
  });
  M.laarzen = () => doe(36, 30, p => {
    p.rect(3, 19, 30, 9, '#8f7a4c').rect(3, 19, 30, 1, '#c4ac70'); for (let y = 20; y < 27; y++) for (let x = 4; x < 32; x++) if ((x + y) % 3 === 0) p.set(x, y, '#a8905c'); p.rect(3, 27, 30, 1, '#5f4c40'); for (let y = 19; y < 28; y += 2) { p.set(2, y, '#c4ac70'); p.set(33, y, '#6b5a40'); }
    const l = (x, y) => apart(p, q => { q.rect(x, y, 8, 15, '#4f8a56').rect(x, y, 2, 15, '#8fc47c').rect(x + 6, y + 2, 2, 13, '#2f5e50').rect(x, y, 8, 2, '#a4d08c').rect(x + 2, y + 1, 5, 1, '#2a3a40').rect(x, y + 11, 13, 6, '#4f8a56').rect(x + 8, y + 11, 4, 1, '#8fc47c').rect(x + 11, y + 12, 2, 5, '#2f5e50').rect(x, y + 17, 13, 1, '#3b2432').rect(x, y + 4, 8, 1, '#f4c752'); for (let i = 0; i < 13; i++) { const h = 2 + (R(i, x, 4) * 4 | 0); q.rect(x + i, y + 17 - h, 1, h, i % 4 ? '#8a5a40' : '#a87450'); } q.rect(x + 3, y + 8, 2, 2, '#8a5a40'); q.set(x + 5, y + 6, '#8a5a40'); }); l(4, 5); l(18, 7);
    p.rect(8, 25, 4, 1, '#8a5a40').rect(28, 26, 3, 1, '#8a5a40');
  });
  M.voerzak = () => doe(30, 32, p => {
    apart(p, q => { zak(q, 14, 9, 21, 9.5, '#f0b840', false); ovaal(q, 14, 7, 6, 3, (x, y) => R(x + 9, y + 9, 3) > .7 ? '#c47a30' : R(x + 9, y + 9, 7) > .65 ? '#ffe58a' : '#f0b840'); });
    const kip = ['..rr....', '.www....', 'oww....w', '.rwwwwww', '..wwwww.', '...ww...', '...o....'], c = { w: '#c8604a', r: '#c8604a', o: '#c8604a' }; p.tekst(10, 17, kip, c); lijn(p, 17, 6, 23, 2, '#855340', 2); lijn(p, 17, 5, 23, 1, '#e0ac74'); [[4, 29], [24, 29], [26, 28], [23, 27]].forEach(([x, y]) => p.rect(x, y, 2, 1, '#f4c752'));
  });
  M.eiermand = () => doe(30, 28, p => {
    for (let i = 0; i <= 40; i++) { const a = Math.PI * i / 40; p.rect(Math.round(14 - Math.cos(a) * 11), Math.round(14 - Math.sin(a) * 11.5), 2, 2, i < 18 ? '#e0ac74' : '#a86f4a'); }
    ovaal(p, 14, 14, 11.5, 3.6, '#6b4038'); [[8, 8], [13, 7], [18, 9], [5, 11], [10, 11], [15, 11], [20, 12]].forEach(([x, y], i) => apart(p, q => ei(q, x, y, EI[i % 4])));
    for (let j = 0; j < 11; j++) { const b = 12 - j * .32; for (let i = Math.ceil(-b); i <= b; i++) p.set(14.5 + i, 15 + j, j < 2 ? (i > 5 ? '#c08a58' : '#f3cc92') : j === 10 ? '#5a3228' : ((i + 40 >> 1) + (j >> 1)) & 1 ? (i > b * .45 ? '#a86f4a' : '#dba66c') : (i > b * .45 ? '#6b4038' : '#a86f4a')); }
  });

  // ---- kleding ----
  M.kast2 = (v = 0) => doe(46, 60, p => {
    const k = [PALIS, GROENIG, BLAUW, EIK][v], t = v === 0 ? 13 : v === 3 ? 4 : 6, x = 4, w = 38; 
    doos(p, x, t + 6, w, 0, 47 - t, k, 3); p.rect(x + 1, 53, 6, 5, k.n).rect(x + w - 7, 53, 6, 5, k.n).rect(x + 1, 53, 1, 5, k.t); doos(p, x - 2, t, w + 4, 5, 3, k, 3); p.rect(x, t + 8, w, 1, k.n);
    const Y = t + 11, H = 50 - Y;
    if (v === 3) { for (let i = 0; i < 5; i++) { const X = x + 2 + i * 7; vlak(p, X, Y - 1, 6, H + 2, i & 1 ? '#c08a58' : '#cf9a64', i + 2); p.rect(X, Y - 1, 1, H + 2, '#e0ac74').rect(X + 6, Y - 1, 1, H + 2, i === 2 ? '#4a2826' : '#855340'); } [Y + 3, Y + H - 7].forEach(y => p.rect(x + 2, y, 33, 4, '#a86f4a').rect(x + 2, y, 33, 1, '#f3cc92').rect(x + 2, y + 3, 33, 1, '#5a3228').rect(x + 22, y, 1, 4, '#4a2826')); [[8, 6], [19, 7], [29, 6], [36, 6], [8, H - 5], [19, H - 5], [29, H - 5], [36, H - 5]].forEach(([a, b]) => p.set(a, Y + b - 2, '#3d3752')); ovaal(p, 12, Y + 15, 1.4, 2, '#6b4038'); ovaal(p, 33, Y + 18, 1.4, 2, '#6b4038'); p.rect(18, Y + 15, 9, 3, '#6b4038').rect(18, Y + 15, 9, 2, '#e0ac74'); }
    else { [x + 2, x + 19].forEach((X, i) => { const W = i ? 15 : 16; paneel(p, X, Y, W, v === 1 ? H : H * .6 | 0, k); if (v !== 1) paneel(p, X, Y + (H * .6 | 0) + 1, W, H - (H * .6 | 0) - 1, k); if (v === 2) { p.rect(X + 2, Y + 2, W - 4, 1, '#f4fbf4').rect(X + 2, Y + 2, 1, (H * .6 | 0) - 4, '#f4fbf4'); [2, 3, 4].forEach(q => p.rect(X + 3, Y + 1 + q * 3, W - 6, 1, k.d)); } }); p.rect(x + 18, Y - 1, 1, H + 2, k.n); knop(p, x + 15, Y + 17); knop(p, x + 20, Y + 17); }
    if (v === 0) { doos(p, 11, 3, 22, 4, 8, EIK, 2); p.rect(15, 7, 2, 8, '#a8434a').rect(27, 7, 2, 8, '#a8434a').rect(15, 3, 2, 4, '#cb5f4f').rect(27, 3, 2, 4, '#cb5f4f').rect(20, 9, 4, 3, '#f4c752').rect(20, 11, 4, 1, '#c47a30'); }
    if (v === 1) { const bl = (a, b, c, h) => { p.rect(a - 1, b - 3, 3, 7, c).rect(a - 3, b - 1, 7, 3, c).rect(a - 2, b - 2, 2, 2, L(c, .4)).rect(a + 1, b + 1, 2, 2, S(c, .2)).rect(a, b, 1, 1, '#ffe58a'); if (h) p.rect(a - 1, b, 3, 1, '#ffe58a').rect(a, b - 1, 1, 3, '#ffe58a'); }; [x + 9, x + 26].forEach((X, i) => { p.rect(X, Y + 7, 1, 23, '#c4dca0'); [[-1, 12], [1, 16], [-1, 22], [1, 25]].forEach(([s, y]) => p.rect(X + (s < 0 ? -4 : 2), Y + y, 3, 2, '#c4dca0').rect(X + (s < 0 ? -2 : 1), Y + y + 1, 2, 1, '#c4dca0')); bl(X, Y + 6, i ? '#f4c752' : '#e2553f', 1); bl(X + (i ? 1 : 2), Y + 20 - i, i ? '#f27aa8' : '#fff8ec'); }); [10, 18, 26, 34].forEach((a, i) => p.rect(a, t + 5, 3, 3, i & 1 ? '#f4c752' : '#f27aa8').rect(a + 1, t + 6, 1, 1, '#fff8ec')); }
    if (v === 2) { p.rect(x + 1, t + 6, w - 4, 1, '#f4fbf4'); }
  });
  M.kastje = () => doe(40, 38, p => {
    p.rect(5, 33, 5, 3, '#5a3228').rect(29, 33, 5, 3, '#5a3228'); doos(p, 3, 14, 34, 0, 19, NOOT, 3); [16, 24].forEach(y => { paneel(p, 5, y, 28, 8); knop(p, 11, y + 3); knop(p, 25, y + 3); }); doos(p, 2, 7, 36, 6, 2, EIK, 2);
    p.rect(6, 10, 14, 2, '#fff8ec').rect(6, 12, 14, 1, '#d8cbd6').rect(7, 7, 12, 3, '#4c8fb0').rect(7, 7, 12, 1, '#8fd0e0').rect(7, 5, 12, 2, '#fff4e0').rect(17, 6, 2, 4, '#3a5f8a'); p.rect(26, 6, 6, 6, '#cb5f4f').rect(26, 6, 1, 6, '#ff9a7c').rect(31, 6, 1, 6, '#a8434a'); [[27, 2, '#f4c752'], [30, 3, '#fff8ec'], [25, 4, '#f27aa8']].forEach(([x, y, c]) => p.rect(x, y, 3, 3, c).rect(x + 1, y + 1, 1, 1, '#c47a30'));
  });

  // ---- Fenna en Joop ----
  M.roeispanen = () => doe(32, 58, p => {
    const r = (x0, x1, c) => apart(p, q => { for (let y = 2; y < 56; y++) { const X = Math.round(x0 + (x1 - x0) * (y - 2) / 53), b = y < 22 ? (y === 2 ? 1 : y === 3 ? 2 : y > 19 ? 22 - y : 3) : 0; if (b) for (let i = -b; i <= b + 1; i++) q.set(X + i, y, y < 9 ? (i > b - 1 ? S(c, .3) : i === -b ? L(c, .4) : c) : y < 11 ? '#fff8ec' : i === 0 ? '#f3cc92' : i === 1 ? '#855340' : i > b - 1 ? '#a86f4a' : i === -b ? '#f3cc92' : '#d9a06c'); else { const g = y > 49, m = y > 31 && y < 36; q.rect(X, y, 1, 1, m ? '#855340' : '#f3cc92').rect(X + 1, y, 1, 1, m ? '#54313a' : '#a86f4a'); if (g) q.set(X + 2, y, '#855340'); } } });
    r(25, 6, '#4c8fb0'); r(5, 24, '#e2553f');
  });
  M.boeimuur = () => doe(28, 30, p => {
    p.rect(13, 2, 2, 4, '#c9d0cc').rect(14, 2, 1, 4, '#5d6480'); ovaal(p, 13.5, 16.5, 11.4, 11.4, (x, y, r) => { if (r < .5) return null; const a = (Math.atan2(y, x) / Math.PI * 4 + 8.5) % 2 < .95, c = K(a ? '#e2553f' : '#fff8ec'); return r > .9 && x + y > 2 ? S(c, .34) : x + y > 9 || (r < .62 && x + y < 0) ? S(c, .22) : r > .66 && r < .82 && x + y < -4 ? L(c, .4) : c; });
    [[6, 9], [21, 9], [6, 24], [21, 24]].forEach(([x, y]) => p.rect(x - 1, y - 1, 3, 3, '#c8a070').rect(x - 1, y - 1, 2, 1, '#f0d8a8')); 
  });
  M.scheepslantaarn = (aan = true) => doe(28, 46, p => {
    kist(p, 3, 26, 22, 13, NOOT, 0); apart(p, q => { for (let i = 0; i <= 24; i++) { const a = Math.PI * i / 24; q.rect(Math.round(13 - Math.cos(a) * 6), Math.round(9 - Math.sin(a) * 6), 1, 1, i < 12 ? '#ffe58a' : '#c47a30'); }
      q.rect(11, 7, 5, 2, '#e2a23c').rect(9, 9, 9, 3, '#e2a23c').rect(9, 9, 3, 3, '#ffe58a').rect(16, 9, 2, 3, '#96532f').rect(7, 12, 13, 2, '#f4c752').rect(17, 12, 3, 2, '#96532f'); q.rect(8, 14, 11, 10, aan ? '#ffd772' : '#4b5a78').rect(10, 15, 7, 8, aan ? '#fff0a8' : '#6a7c98').rect(12, 17, 3, 5, aan ? '#fffdf0' : '#8a9cb4').rect(13, 19, 1, 3, aan ? '#f0823c' : '#3a3448').rect(8, 18, 11, 1, '#c47a30').rect(8, 14, 1, 10, '#e2a23c').rect(18, 14, 1, 10, '#96532f'); q.rect(7, 24, 13, 4, '#e2a23c').rect(7, 24, 13, 1, '#ffe58a').rect(17, 25, 3, 3, '#96532f').rect(7, 27, 13, 1, '#96532f'); }); if (aan) p.rect(6, 29, 15, 1, '#ffd772');
  });
  M.touwlos = () => doe(44, 22, p => {
    // platte rol: ringen om een donker gat, los eind naar rechts
    for (let d = 5; d > 0; d--) ovaal(p, 14, 8 + d, 12, 6, (x, y) => y < 0 ? null : d === 3 ? '#855340' : (x + 30 + d) % 5 === 0 ? '#a87c58' : x > 5 ? '#b88c60' : '#d8b484');
    ovaal(p, 14, 8, 12, 6, (x, y, r) => { const n = r * 4.2, f = n - (n | 0); if (r < .3) return '#54313a'; if (f < .24) return '#96684a'; const a = Math.atan2(y * 2, x) * (n | 0) * 3 + 60; return (a | 0) % 4 === 0 ? '#d0a878' : x + y * 2 < 2 ? '#fbe8c0' : '#ecd0a0'; });
    apart(p, q => { let l; for (let i = 0; i <= 70; i++) { const u = i / 70, x = 20 + u * 18, y = 15 + Math.sin(u * 6) * 2.4; q.rect(Math.round(x), Math.round(y), 2, 2, (i / 5 | 0) & 1 ? '#c8a070' : '#fbe8c0'); l = Math.round(y); } q.rect(36, l - 1, 2, 4, '#e2553f'); lijn(q, 38, l - 1, 41, l - 3, '#fbe8c0'); lijn(q, 38, l, 41, l, '#e8cc98'); lijn(q, 38, l + 1, 41, l + 3, '#fbe8c0'); });
  });

  // ---- Moes ----
  M.hoedenstapel = () => doe(34, 60, p => {
    const rnd = (cx, y, r, c) => apart(p, q => rond(q, cx, y, r, r * .27, 2, u => S(bol3(c)(u), .25), (x, yy, rr) => rr > .88 ? L(c, .35) : x > r * .45 ? S(c, .15) : c));
    const bol = (cx, y, rb, h, c, lint, boven = .8) => apart(p, q => { for (let j = 0; j < h; j++) { const u = j / (h - 1), b = rb * (boven >= 1 ? 1 + (boven - 1) * (1 - u) : Math.sqrt(1 - (1 - u) ** 2 * (1 - boven * boven)) ); for (let i = Math.ceil(-b); i <= b; i++) q.set(cx + i, y + j, lint && j > h - 5 && j < h - 1 ? bol3(lint)(i / b) : j < 2 && Math.abs(i) < b - 1 ? L(c, .35) : bol3(c)(i / b)); } });
    // van onder naar boven: hoge hoed, strohoed, vilthoed met veer, muts, bolhoedje
    rnd(16, 53, 13, '#5a4585'); bol(16, 39, 8, 15, '#5a4585', '#e2553f', 1.08);
    rnd(14, 38, 12, '#f4c752'); bol(14, 28, 8, 11, '#f4c752', '#4c8fb0', .7);
    rnd(18, 28, 10, '#4f9a50'); bol(18, 19, 7, 10, '#4f9a50', '#3a2a40', .6); 
    bol(15, 11, 7, 9, '#e2553f', null, .6); apart(p, q => { q.rect(8, 18, 15, 3, '#fff8ec').rect(19, 18, 4, 3, '#d8cbd6'); for (let x = 9; x < 22; x += 3) q.rect(x, 18, 1, 3, '#d8c4d0'); });
    rnd(17, 10, 7, '#4c8fb0'); bol(17, 3, 5, 8, '#4c8fb0', '#fff4d8', .55); apart(p, q => { lijn(q, 25, 26, 29, 17, '#fff8ec', 2); lijn(q, 26, 26, 30, 18, '#e2a23c', 1); });
  });
  M.lappenmand = () => doe(38, 32, p => {
    const lap = (x, y, w, h, c, s) => apart(p, q => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { if (j === 0 && (i < 2 || i > w - 3) || j === 1 && (i < 1 || i > w - 2)) continue; q.set(x + i, y + j, s === 1 && i % 4 < 1 ? '#fff8ec' : s === 2 && i % 4 < 2 && j % 4 < 2 ? '#fff8ec' : j < 2 ? L(c, .4) : i > w - 3 ? S(c, .35) : (i + (j >> 1)) % 6 === 5 ? S(c, .2) : c); } });
    lap(8, 5, 11, 12, '#4c8fb0', 2); lap(18, 4, 12, 13, '#f4c752', 0); lap(3, 10, 10, 9, '#8f6ab0', 0); lap(26, 9, 8, 9, '#5aa870', 1); lap(12, 9, 13, 9, '#e2553f', 2);
    for (let j = 0; j < 14; j++) { const b = 15 - j * .3; for (let i = Math.ceil(-b); i <= b; i++) p.set(18.5 + i, 16 + j, j < 3 ? (j === 2 ? '#855340' : i > 7 ? '#c08a58' : '#f3cc92') : j === 13 ? '#5a3228' : ((i + 40) / 3 + (j / 2 | 0) | 0) & 1 ? (i > b * .5 ? '#a86f4a' : '#dba66c') : (i > b * .5 ? '#6b4038' : '#a86f4a')); }
    // lap die over de rand hangt
    apart(p, q => { for (let j = 0; j < 12; j++) for (let i = 0; i < 9; i++) if (j < 11 - Math.abs(i - 4) * .7) q.set(20 + i, 14 + j, i % 4 === 3 || j % 4 === 3 ? '#fff8ec' : i > 6 ? '#c4638f' : j < 2 ? '#ffb4c8' : '#f27aa8'); });
  });
  M.takkenbos = () => doe(48, 28, p => {
    const C = ['#8a5a44', '#6f4640', '#a8745a', '#7c5a58'];
    // elke tak loopt smal door het midden en waaiert aan de einden uit
    [0, 6, 1, 7, 2, 8, 3, 9, 4, 5].forEach(n => { const q = n / 9 - .5, m = 15 + q * 11, a = 14.5 + q * 17 + (R(n, 1, 3) - .5) * 3, b = 14 + q * 17 + (R(n, 2, 3) - .5) * 4, x0 = 4 + (R(n, 4, 3) * 5 | 0), x1 = 38 + (R(n, 5, 3) * 6 | 0), c = C[n % 4]; apart(p, d => { for (let x = x0; x <= x1; x++) { const u = x < 22 ? (22 - x) / 18 : (x - 22) / 20, Y = Math.min(23, Math.round(m + ((x < 22 ? a : b) - m) * u ** 1.3)); d.rect(x, Y, 1, 2, x < x0 + 2 ? '#f3cc92' : c); d.set(x, Y, x < x0 + 2 ? '#ffe0a8' : L(c, .34)); } }); });
    lijn(p, 34, 8, 38, 3, '#8a5a44', 2); p.rect(37, 2, 4, 2, '#7dbb52').rect(43, 11, 3, 2, '#569c4e');
    for (let y = 7; y < 25; y++) { const o = Math.round(Math.sin((y - 7) / 17 * Math.PI) * 2); p.rect(20 + o, y, 4, 1, (y % 3) === 0 ? '#a87c58' : '#f0d8a8').rect(24 + o, y, 1, 1, '#54313a'); } apart(p, q => q.tekst(18, 11, ['.ll...ll.', 'l..lml..l', '.lllmlll.', '..l...l..', '.l.....l.'], { l: '#f0d8a8', m: '#a87c58' }));
  });
  M.pianokruk = () => doe(24, 28, p => {
    lijn(p, 11, 20, 4, 24, '#a86f4a', 2); lijn(p, 12, 20, 19, 24, '#6b4038', 2); p.rect(11, 20, 2, 6, '#855340').rect(11, 20, 1, 6, '#c08a58'); p.rect(10, 12, 4, 10, '#a86f4a').rect(10, 12, 1, 10, '#e0ac74').rect(13, 12, 1, 10, '#5a3228').rect(9, 16, 6, 3, '#c08a58').rect(9, 16, 6, 1, '#f3cc92').rect(13, 17, 2, 2, '#6b4038'); 
    rond(p, 11.5, 9, 9, 3.6, 3, bol3('#855340'), null); rond(p, 11.5, 6, 9.4, 3.8, 3, (u, d) => d === 3 ? '#f4c752' : bol3('#a8434a')(u), (x, y, r) => r > .85 ? (y < 0 || x < -3 ? '#ff9a7c' : '#e2553f') : r < .15 ? '#f4c752' : x + y * 2 < -5 ? '#ee7058' : '#cb4f48');
  });
}
