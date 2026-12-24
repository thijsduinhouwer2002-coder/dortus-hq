// Alle losse tekeningen: bomen, huizen, spullen. Schuin van boven, licht van linksboven.
const K = D.kleur, R = D.hash;
const GROEN = ['#1f4a4a', '#2a6350', '#3a7f50', '#569c4e', '#7dbb52', '#aad75e'].map(K);
const ROZE = ['#6d3563', '#96477a', '#c4638f', '#e487a4', '#f6b0bb', '#ffd9d3'].map(K);
const GOUD = ['#6b3a35', '#96532f', '#c47a30', '#e2a23c', '#f4c752', '#ffe58a'].map(K);
const DEN = ['#16383f', '#1d4b47', '#27614c', '#3a7a50', '#559550', '#7db35a'].map(K);
D.T = {};

D.T.boom = (seed, tint = GROEN) => {
  const p = new D.Doek(60, 74), cx = 30;
  for (let y = 46; y < 69; y++) { const b = 4 + (y > 64 ? y - 64 : 0) + (y < 50 ? 1 : 0); for (let x = -b; x <= b; x++) p.set(cx + x, y, x < -b + 2 ? '#a9744a' : x > b - 3 ? '#54313a' : R(x, y >> 2, seed) > .6 ? '#6b4038' : '#845440'); }
  const bol = [[30, 17, 14, 12], [17, 25, 13, 11], [43, 25, 13, 11], [30, 28, 16, 13], [13, 36, 11, 9], [47, 36, 11, 9], [23, 40, 13, 10], [38, 40, 13, 10]];
  bol.forEach((b, i) => p.schaduwbol(b[0] + (R(i, seed, 1) - .5) * 4, b[1] + (R(i, seed, 2) - .5) * 4, b[2], b[3], tint, seed * 9 + i, .28));
  for (let y = 50; y < 56; y++) for (let x = 22; x < 38; x++) if (p.get(x, y) && x > 24 && x < 36 && y > 50) p.set(x, y, '#4a2c38');
  return p.rand().klaar();
};
D.T.den = seed => {
  const p = new D.Doek(44, 78); p.rect(19, 62, 6, 12, '#6b4038').rect(19, 62, 2, 12, '#8f5e44');
  for (let l = 3; l >= 0; l--) { const top = 2 + l * 14, hh = 24, br = 9 + l * 3.4;
    for (let y = 0; y < hh; y++) { const w = br * (y / hh) + 1 + (y % 4 === 3 ? 1.5 : 0); for (let x = Math.ceil(-w); x <= w; x++) { const li = .75 - (x / br) * .5 - y / hh * .5 + (R(x, y >> 1, seed + l) - .5) * .4 + (y > hh - 4 ? -.2 : 0); p.set(22 + x, top + y, DEN[Math.max(0, Math.min(5, Math.floor(li * 5)))]); } } }
  return p.rand().klaar();
};
D.T.struik = (seed, tint = GROEN, bes) => {
  const p = new D.Doek(30, 22); [[9, 11, 7, 6], [20, 11, 7, 6], [15, 8, 8, 6], [15, 14, 9, 6]].forEach((b, i) => p.schaduwbol(b[0], b[1], b[2], b[3], tint, seed + i, .25));
  if (bes) for (let i = 0; i < 8; i++) { const x = 6 + R(i, seed, 3) * 18 | 0, y = 5 + R(i, seed, 4) * 11 | 0; if (p.get(x, y)) { p.rect(x, y, 2, 2, bes); p.set(x, y, '#ffe9e0'); } }
  return p.rand().klaar();
};
D.T.steen = seed => { const p = new D.Doek(22, 16); p.schaduwbol(10, 8, 8, 6, ['#454a68', '#5d6480', '#7e869b', '#a3abb5', '#c9d0cc'].map(K), seed, .2); return p.rand().klaar(); };

// Huis: voorgevel met een schuin dakvlak erboven.
D.T.huis = o => {
  const { w, muur = 34, dak = 46, kap = ['#7c2f3d', '#a8434a', '#cb5f4f', '#e58a5e'], gevel = ['#cdb08c', '#ead2a6', '#f8e7c0'], balk = '#7a4a3c', deur = '#3f6d78', topgevel, seed = 1, bord } = o;
  const M = 10, H = dak + muur + 26, p = new D.Doek(w + M * 2, H), y0 = 14, yM = y0 + dak, x0 = M;
  const k = kap.map(K), g = gevel.map(K);
  // muur
  for (let y = 0; y < muur; y++) for (let x = 0; x < w; x++) { let c = R((x + y) >> 2, y >> 1, seed) > .82 ? g[0] : g[1]; if (x < 2) c = g[2]; if (y < 7) c = D.mix(c, K('#6a4a6a'), y < 5 ? .55 : .3); p.set(x0 + x, yM + y, c); }
  const hout = (x, y, W, HH) => { p.rect(x, y, W, HH, balk); if (W > HH) p.rect(x, y, W, 1, D.mix(K(balk), K('#ffd9a0'), .3)); else p.rect(x, y, 1, HH, D.mix(K(balk), K('#ffd9a0'), .3)); };
  hout(x0, yM, 4, muur); hout(x0 + w - 4, yM, 4, muur); if (!o.steen) for (let x = 30; x < w - 24; x += 32) hout(x0 + x, yM, 3, muur);
  hout(x0, yM + 6, w, 2);
  // stenen voet
  for (let y = 0; y < 7; y++) for (let x = 0; x < w; x++) { const r = y >> 2, v = (x + r * 5) % 10, b = (x + r * 5) / 10 | 0; p.set(x0 + x, yM + muur - 7 + y, (v === 0 || y % 4 === 3) ? '#4d4a63' : R(b, r, seed) > .5 ? '#8d8ea0' : y % 4 === 0 ? '#b1b2b8' : '#777a90'); }
  const raam = (x, y, W = 14, HH = 13) => {
    p.rect(x - 2, y - 2, W + 4, HH + 4, balk); p.rect(x - 2, y - 2, W + 4, 1, '#b37a55');
    for (let j = 0; j < HH; j++) for (let i = 0; i < W; i++) p.set(x + i, y + j, (i + j) % 11 < 3 ? '#c8ecec' : j < 3 ? '#4d7c98' : '#76b4c4');
    p.rect(x + (W >> 1), y, 1, HH, balk); p.rect(x, y + (HH >> 1), W, 1, balk);
    p.rect(x - 3, y + HH + 1, W + 6, 4, '#8f5a42').rect(x - 3, y + HH + 1, W + 6, 1, '#c48a5c');
    for (let i = -3; i < W + 3; i++) { const q = R(i, x, seed); p.set(x + i, y + HH, q > .3 ? '#4f9a50' : '#2f6c4c'); if (q > .45) p.set(x + i, y + HH - 1, q > .8 ? '#ffe08a' : q > .62 ? '#f27a86' : '#6fb653'); }
  };
  const dx = o.deurX ?? (w >> 1), lichten = [];
  // deur met boog en stoep
  for (let y = -3; y < 26; y++) for (let x = -9; x <= 9; x++) { const bin = y > 5 ? Math.abs(x) <= 6 : Math.hypot(x, y - 6) <= 6.6, bui = y > 5 ? Math.abs(x) <= 8 : Math.hypot(x, y - 6) <= 8.8; const Y = yM + muur - 26 + y; if (Y < yM + 3) continue; if (bin) p.set(x0 + dx + x, Y, D.mix(K(deur), (x + 6) % 4 === 0 ? [20, 16, 40] : [255, 240, 200], (x + 6) % 4 === 0 ? .35 : x < -3 ? .2 : .04)); else if (bui) p.set(x0 + dx + x, Y, x < 0 ? '#b9b3ae' : '#8a8594'); }
  p.rect(x0 + dx + 3, yM + muur - 12, 2, 2, '#ffd66e'); p.rect(x0 + dx - 10, yM + muur - 1, 21, 4, '#a7a4ab').rect(x0 + dx - 10, yM + muur - 1, 21, 1, '#d6d2c8').rect(x0 + dx - 10, yM + muur + 2, 21, 1, '#6d6a82');
  (o.ramen || []).forEach(r => { raam(x0 + r, yM + 11); lichten.push([r + 7, -muur + 18]); });
  // dakvlak met rijen pannen
  const pan = (X, Y, wL, wR, hh, sd) => { for (let y = 0; y < hh; y++) { const t = y / hh, a = Math.round(wL(t)), b = Math.round(wR(t)), rij = y / 6 | 0, v = y % 6; for (let x = a; x < b; x++) { const u = x + (rij & 1) * 4 + 400, n = u / 8 | 0, z = u % 8, q = R(n, rij, sd); let c = q > .8 ? 3 : q > .25 ? 2 : 1; if (v === 5 || (v === 4 && (z === 0 || z === 7))) c = 0; else if (z === 0) c = Math.max(0, c - 1); else if (v === 0 && c < 3) c--; let kl = k[c]; kl = D.mix(kl, [255, 236, 180], .16 * (1 - t)); kl = D.mix(kl, [50, 30, 90], .2 * Math.max(0, (x - a) / (b - a) - .55)); p.set(X + x, Y + y, kl); } } };
  pan(x0, y0, t => 4 - t * 11, t => w - 4 + t * 11, dak + 5, seed);
  for (let x = 2; x < w - 2; x++) { p.set(x0 + x, y0 - 2, k[3]); p.set(x0 + x, y0 - 1, x % 9 === 0 ? k[0] : k[2]); p.set(x0 + x, y0, k[1]); p.set(x0 + x, y0 + 1, k[0]); }
  for (let x = -7; x < w + 7; x++) { p.set(x0 + x, yM + 5, k[1]); p.set(x0 + x, yM + 6, balk); }
  // topgevel naar voren
  if (topgevel) { const c = x0 + topgevel, b = 25, th = 34, ty = yM - 24;
    for (let y = 0; y < th; y++) { const hw = Math.min(b, y * .86); for (let x = -Math.floor(hw); x <= hw; x++) { let q = R((x + y) >> 2, y >> 1, 9) > .8 ? g[0] : g[1]; if (hw - Math.abs(x) < 5 && y < 31) q = D.mix(q, K('#6a4a6a'), .4); p.set(c + x, ty + y, q); } }
    for (let i = 0; i < 31; i++) for (let d = 0; d < 6; d++) { const X = Math.round(i * .88), Y = ty - 4 + i + d; [-1, 1].forEach(s => p.set(c + s * X, Y, d === 5 ? balk : k[d < 1 ? 3 : (i % 6 === 5 ? 0 : s < 0 ? 2 : 1)])); }
    hout(c - 22, ty + th - 2, 45, 3); raam(c - 6, ty + 13, 13, 13); lichten.push([topgevel, ty + 19 - (yM + muur)]); }
  // schoorsteen
  if (o.schoorsteen) { const c = x0 + o.schoorsteen; for (let y = 0; y < 24; y++) for (let x = 0; x < 11; x++) { const r = y >> 2; p.set(c + x, y + 2, y < 3 ? (y ? '#8a8594' : '#c9c4c0') : (y % 4 === 3 || (x + (r & 1) * 3) % 6 === 0) ? '#59384a' : x > 7 ? '#7d4850' : R(x / 6 | 0, r, 5) > .5 ? '#b36e60' : '#9c5a56'); } p.rect(c + 2, 2, 7, 1, '#2a2038'); }
  // uithangbord
  if (bord) { const bx = x0 + dx + 13, by = yM + 9; p.rect(bx, by - 2, 15, 1, '#3b2a3e').rect(bx + 2, by - 1, 1, 2, '#3b2a3e').rect(bx + 12, by - 1, 1, 2, '#3b2a3e').rect(bx, by + 1, 15, 12, '#6b4038').rect(bx + 1, by + 2, 13, 10, '#e6bd7c').rect(bx + 1, by + 2, 13, 1, '#ffdf9f'); p.tekst(bx + 2, by + 3, bord.t, bord.p); }
  // klimop
  if (o.klimop) for (let i = 0; i < 90; i++) { const a = R(i, seed, 6), b = R(i, seed, 7); const X = x0 + (o.klimop > 0 ? w - 3 - a * a * 20 : a * a * 20) | 0, Y = yM + 6 + b * (muur - 8) | 0; p.rect(X, Y, 3, 2, GROEN[1 + (a * 3 | 0)]); p.set(X, Y, GROEN[4]); }
  p.rand();
  return { c: p.klaar(), ox: x0 + (w >> 1), oy: yM + muur, w, lichten: lichten.map(l => [l[0] - (w >> 1), l[1]]), rook: o.schoorsteen ? [o.schoorsteen + 5 - (w >> 1), -(muur + dak + 12)] : null, deur: dx - (w >> 1) };
};

const doe = (w, h, f, r = true) => { const p = new D.Doek(w, h); f(p); if (r) p.rand(); return p.klaar(); };
D.T.ton = () => doe(16, 20, p => { for (let y = 2; y < 18; y++) { const b = 5 + (y > 4 && y < 15 ? 1 : 0); for (let x = -b; x <= b; x++) p.set(8 + x, y, (y === 6 || y === 13) ? (x < 0 ? '#9a9db0' : '#5d6480') : x < -3 ? '#c98f5a' : x > 3 ? '#6b4038' : x % 3 === 0 ? '#855340' : '#a86f4a'); } for (let x = -4; x <= 4; x++) for (let y = -1; y <= 1; y++) p.set(8 + x, 3 + y, y < 0 ? '#e2b27a' : '#c08a58'); });
D.T.krat = v => doe(18, 18, p => { p.rect(2, 2, 14, 6, '#5a3640').rect(2, 8, 14, 8, '#a86f4a'); for (let x = 2; x < 16; x++) { p.set(x, 8, '#dba66c'); p.set(x, 12, '#6b4038'); p.set(x, 15, '#7d4c40'); } p.rect(2, 8, 2, 8, '#c98f5a').rect(14, 8, 2, 8, '#7d4c40'); const c = v === 0 ? ['#e2553f', '#ff8a5c'] : v === 1 ? ['#6fb653', '#b4e070'] : ['#f0a93c', '#ffd878']; for (let i = 0; i < 9; i++) { const x = 3 + (i % 5) * 2.6 + (i > 4 ? 1 : 0) | 0, y = 3 + (i > 4 ? 3 : 0); p.rect(x, y, 3, 3, c[0]); p.set(x, y, c[1]); } });
D.T.lantaarn = () => doe(16, 42, p => { p.rect(7, 14, 2, 25, '#4b4560').rect(7, 14, 1, 25, '#7f7b98').rect(5, 37, 6, 3, '#5d5875').rect(5, 37, 6, 1, '#9a97ae').rect(4, 4, 8, 10, '#3d3752').rect(5, 6, 6, 7, '#ffd772').rect(6, 7, 3, 4, '#fff6cf').rect(5, 2, 6, 2, '#5d5875').rect(7, 1, 2, 1, '#9a97ae'); });
D.T.hek = () => doe(18, 18, p => { p.rect(0, 6, 18, 3, '#b67e54').rect(0, 6, 18, 1, '#e0ac74').rect(0, 11, 18, 3, '#9a6648').rect(0, 11, 18, 1, '#c98f5a').rect(7, 3, 4, 14, '#b67e54').rect(7, 3, 1, 14, '#e8b87e').rect(10, 3, 1, 14, '#7d4c40').rect(7, 2, 4, 1, '#f3cc92'); });
D.T.put = () => doe(48, 54, p => {
  for (let y = -11; y <= 20; y++) for (let x = -19; x <= 19; x++) { const t = Math.hypot(x / 19, y / 9), onder = y > 0 && y - 11 <= Math.sqrt(Math.max(0, 1 - (x / 19) ** 2)) * 9 && Math.abs(x) <= 19; if (onder) { const r = (y + 1) / 5 | 0, a = Math.asin(x / 19.5) * 9 + r * 2 + 40; p.set(24 + x, 30 + y, (y % 5 === 4 || a % 4 < .6) ? '#4d4a63' : x < -9 ? '#b1b2b8' : x > 9 ? '#6c6e86' : '#9294a4'); } if (t <= 1) p.set(24 + x, 30 + y, t > .72 ? (y < 0 ? '#c9cac8' : '#dedcd2') : y < -2 ? '#2b3a5c' : R(x >> 2, y, 3) > .7 ? '#a8e4e4' : '#4f9cb8'); }
  p.rect(5, 6, 3, 26, '#855340').rect(5, 6, 1, 26, '#c08a58').rect(40, 6, 3, 26, '#6b4038').rect(6, 14, 36, 2, '#a86f4a').rect(23, 16, 1, 9, '#e8d4a8').rect(20, 24, 8, 6, '#a86f4a').rect(20, 24, 8, 1, '#e0ac74');
  for (let y = 0; y < 11; y++) for (let x = -(14 + y); x <= 14 + y; x++) if (Math.abs(x) < 24) p.set(24 + x, 1 + y, (y % 4 === 3) ? '#3c4f7a' : ((x + 40 + (y >> 2) * 3) % 6 === 0) ? '#4a6594' : y < 3 ? '#8fb2d0' : '#6488b4'); });
D.T.bank = () => doe(34, 18, p => { p.rect(3, 2, 28, 4, '#c08a58').rect(3, 2, 28, 1, '#ecc088').rect(2, 8, 30, 4, '#a86f4a').rect(2, 8, 30, 1, '#e0ac74').rect(4, 12, 3, 4, '#4b4560').rect(27, 12, 3, 4, '#4b4560').rect(5, 6, 2, 2, '#4b4560').rect(27, 6, 2, 2, '#4b4560'); });
D.T.kraam = (a, b) => doe(66, 56, p => { p.rect(6, 14, 3, 38, '#855340').rect(57, 14, 3, 38, '#6b4038').rect(5, 32, 56, 8, '#c08a58').rect(5, 32, 56, 1, '#f3cc92').rect(5, 40, 56, 12, '#8f5a42'); for (let x = 5; x < 61; x += 7) p.rect(x, 40, 1, 12, '#6b4038'); p.rect(9, 22, 48, 10, '#4a3350');
  const f = [['#e2553f', '#ff9a6c'], ['#f0a93c', '#ffe08a'], ['#6fb653', '#c4ea80'], ['#8f5ab0', '#cf9ae0']]; for (let q = 0; q < 4; q++) for (let i = 0; i < 9; i++) { const x = 9 + q * 13 + (i % 4) * 3 + (i > 3 ? 1 : 0), y = 33 - (i > 3 ? 4 : 0) + (i > 7 ? -3 : 0); if (x < 58) { p.rect(x, y, 3, 3, f[q][0]); p.set(x, y, f[q][1]); } }
  for (let y = 0; y < 22; y++) { const b = 26 + y * .3; for (let x = Math.ceil(-b); x <= b; x++) { const s = Math.floor((x + 80) / 8) & 1; if (y > 17 && (((x + 80) % 8) < (y - 17) || ((x + 80) % 8) > 8 - (y - 17))) continue; p.set(33 + x, 2 + y, D.mix(K(s ? a : b2(b, y)), y < 3 ? [255, 255, 230] : y > 14 ? [60, 30, 90] : [0, 0, 0], y < 3 ? .35 : y > 14 ? .25 : 0)); } }
  function b2() { return '#f7ecd4'; } void b; });
D.T.gewas = (s, v) => doe(16, 18, p => {
  if (s === 0) { p.schaduwbol(8, 12, 6, 4.5, ['#2a6350', '#3f8f5a', '#6fbf66', '#a7e07a'].map(K), v, .2); p.rect(6, 10, 4, 3, '#cdf09a').rect(7, 11, 2, 1, '#8fd06f'); }
  else if (s === 1) { [[8, 4], [5, 6], [11, 6], [6, 9], [10, 9]].forEach(([x, y]) => p.rect(x - 1, y, 2, 15 - y - 1, '#3f8f5a').rect(x - 1, y, 1, 4, '#8fd06f')); p.rect(6, 13, 4, 3, '#f0823c').rect(6, 13, 1, 2, '#ffb468'); }
  else { p.rect(7, 7, 2, 10, '#3f8f5a').rect(4, 11, 3, 2, '#5cae58').rect(9, 9, 3, 2, '#5cae58'); for (let y = -4; y <= 4; y++) for (let x = -4; x <= 4; x++) { const r = Math.hypot(x, y); if (r < 4.6) p.set(8 + x, 6 + y, r < 2.2 ? '#7d4636' : (x + y) & 1 ? '#f4b63c' : '#ffdc66'); } } });
D.T.was = () => doe(64, 34, p => { p.rect(3, 4, 3, 28, '#855340').rect(58, 4, 3, 28, '#6b4038'); for (let x = 5; x < 59; x++) p.set(x, 6 + Math.round(Math.sin((x - 5) / 54 * Math.PI) * 3), '#f3e6c8'); [[10, 10, 12, '#e4707c'], [25, 9, 14, '#f7ecd4'], [42, 11, 13, '#6aa7c8']].forEach(([x, b, h, c]) => { for (let j = 0; j < h; j++) for (let i = 0; i < b; i++) p.set(x + i, 9 + j, D.mix(K(c), i % 5 === 4 ? [60, 40, 110] : [255, 255, 255], i % 5 === 4 ? .25 : j < 2 ? .3 : 0)); }); });
D.T.hooi = () => doe(28, 24, p => { p.schaduwbol(14, 13, 11, 8, ['#8f5a34', '#b98036', '#dca544', '#f4cd62', '#ffe99a'].map(K), 3, .15); for (let i = 0; i < 26; i++) { const x = 5 + R(i, 1, 1) * 17 | 0, y = 7 + R(i, 2, 1) * 11 | 0; if (p.get(x, y)) p.rect(x, y, 3, 1, i & 1 ? '#fff0a8' : '#a8702f'); } });
D.T.stronk = () => doe(22, 18, p => { p.rect(4, 7, 14, 8, '#6b4038').rect(4, 7, 3, 8, '#a86f4a').rect(3, 13, 2, 3, '#6b4038').rect(17, 13, 2, 3, '#54313a'); for (let y = -4; y <= 4; y++) for (let x = -7; x <= 7; x++) { const r = Math.hypot(x / 7.2, y / 4.2); if (r <= 1) p.set(11 + x, 7 + y, r > .8 ? '#a86f4a' : (r * 5 | 0) & 1 ? '#d9a86c' : '#f0cb92'); } });
D.T.brievenbus = () => doe(14, 24, p => { p.rect(6, 10, 2, 12, '#6b4038').rect(2, 4, 10, 8, '#5f8fb8').rect(2, 4, 10, 2, '#9cc8dc').rect(4, 8, 6, 1, '#2b3a5c').rect(12, 3, 1, 4, '#e2553f'); });
D.T.aambeeld = () => doe(26, 24, p => { p.rect(7, 13, 11, 8, '#6b4038').rect(7, 13, 3, 8, '#a86f4a').rect(4, 5, 18, 4, '#6c728c').rect(4, 5, 18, 1, '#c3cad2').rect(9, 9, 8, 4, '#4b4f68').rect(2, 6, 3, 2, '#8a90a6'); });
D.T.hol = () => doe(56, 44, p => { p.schaduwbol(28, 22, 24, 17, ['#3a3350', '#5a4a58', '#7a6460', '#96806c', '#b8a07c'].map(K), 4, .18); for (let i = 0; i < 260; i++) { const x = R(i, 1, 8) * 56 | 0, y = R(i, 2, 8) * 16 | 0; if (p.get(x, y)) p.rect(x, y, 3, 2, GROEN[2 + (R(i, 3, 8) * 3 | 0)]); } for (let y = -11; y <= 12; y++) for (let x = -10; x <= 10; x++) if (y > 0 || Math.hypot(x / 10, y / 11) < 1) p.set(28 + x, 27 + y, Math.abs(x) > 8 ? '#3a2438' : y > 9 ? '#4a3448' : '#1a1430'); p.rect(24, 24, 2, 2, '#ffbcd0').rect(31, 24, 2, 2, '#ffbcd0'); });
D.T.prikbord = () => doe(30, 30, p => { p.rect(5, 6, 3, 23, '#855340').rect(22, 6, 3, 23, '#6b4038').rect(2, 4, 26, 16, '#a86f4a').rect(2, 4, 26, 1, '#e0ac74').rect(5, 7, 8, 10, '#fff4d8').rect(15, 6, 9, 7, '#ffe08a').rect(16, 14, 7, 4, '#fff4d8').rect(6, 9, 6, 1, '#8a7480').rect(6, 11, 5, 1, '#8a7480').rect(6, 13, 6, 1, '#8a7480').rect(17, 8, 5, 1, '#8a7480').rect(8, 6, 2, 2, '#e2553f').rect(19, 5, 2, 2, '#4c8fb0'); });
D.T.oven = () => doe(30, 34, p => { p.schaduwbol(15, 17, 13, 13, ['#7d4850', '#9c5a56', '#b36e60', '#cf8c70', '#e8ae88'].map(K), 2, .05); p.rect(3, 20, 24, 12, '#8a8594').rect(3, 20, 24, 1, '#c9c4c0').rect(12, 1, 6, 6, '#7d4850'); for (let y = 0; y < 9; y++) for (let x = -6; x <= 6; x++) if (y > 4 || Math.hypot(x, y - 5) < 6.3) p.set(15 + x, 15 + y, y > 6 ? '#ffd772' : y > 4 ? '#f0823c' : '#2a1a30'); });
D.T.gat = s => doe(34, 28, p => { for (let y = 0; y < 28; y++) for (let x = 0; x < 34; x++) { const r = Math.hypot((x - 17) / 13, (y - 14) / 9.5) + (D.noise(x / 3, y / 3, s) - .5) * .6; if (r < 1) p.set(x, y, r > .82 ? '#8f5a42' : y < 10 ? '#1a1430' : '#2a2038'); } p.rect(9, 9, 2, 12, '#6b4038').rect(21, 8, 2, 13, '#6b4038').rect(5, 14, 24, 2, '#855340'); for (let i = 0; i < 5; i++) { const x = 7 + i * 5, l = 4 + R(i, s) * 7 | 0; p.rect(x, 20, 2, l, '#e0509c'); p.set(x, 20, '#ffbcd0'); } }, false);
D.T.poster = () => doe(18, 30, p => { p.rect(8, 16, 3, 13, '#6b4038').rect(8, 16, 1, 13, '#a86f4a').rect(1, 1, 16, 19, '#f7e6bc').rect(1, 18, 16, 2, '#d9b98a').rect(3, 3, 12, 2, '#a8434a').rect(5, 15, 8, 1, '#8a7480').rect(6, 17, 6, 1, '#8a7480'); p.schaduwbol(9, 10, 4.5, 4, ['#ad2f86', '#e0509c', '#ff80b4'].map(K), 1, 0); p.rect(6, 9, 2, 2, '#ffffff').rect(10, 9, 2, 2, '#ffffff').rect(4, 11, 10, 3, '#e0509c'); p.set(7, 10, '#1c2440'); p.set(11, 10, '#1c2440'); });
D.T.takken = s => doe(22, 14, p => { for (let i = 0; i < 6; i++) { const y = 4 + i * 1.4 | 0, x = 2 + R(i, s) * 5 | 0; for (let k = 0; k < 13; k++) p.set(x + k, y + (k * (R(i, s, 2) - .5) * .5 | 0), i % 2 ? '#c98f5a' : '#8f5e44'); p.set(x, y, '#f0cb92'); } p.rect(10, 3, 2, 9, '#6b4038'); });
D.T.zwam = s => doe(36, 42, p => { const c = [['#26406e', '#3a66a0', '#58a0d0', '#8ee0ec', '#d6fff6'], ['#5a2a70', '#8a3f98', '#c065c0', '#eb9ade', '#ffd8f4']][s & 1].map(K); p.rect(14, 18, 8, 21, '#cdb8c8').rect(14, 18, 3, 21, '#f0e2ea').rect(20, 18, 2, 21, '#9a86a4').rect(12, 36, 12, 3, '#b8a2b8'); p.schaduwbol(18, 13, 15, 11, c, s, .05); p.rect(5, 19, 26, 2, '#7a6a92'); [[10, 9], [20, 6], [25, 13], [14, 15]].forEach(([x, y]) => p.rect(x, y, 4, 3, c[4])); });
D.T.zuil = s => { const h = [46, 28, 18][s % 3]; return doe(22, h + 8, p => { p.rect(4, 4, 14, h, '#8d8ea0').rect(4, 4, 4, h, '#b9bac0').rect(14, 4, 4, h, '#64667c').rect(2, h, 18, 5, '#9a9bac').rect(2, h, 18, 1, '#cfd0d2'); for (let y = 8; y < h; y += 8) p.rect(4, y, 14, 1, '#5a5870'); for (let i = 0; i < 14; i++) p.rect(3 + R(i, s) * 14 | 0, 3 + R(i, s, 2) * h | 0, 3, 2, D.GROEN[1 + i % 3]); for (let x = 4; x < 18; x++) if (R(x, s, 5) > .5) p.set(x, 4, '#5a5870'); }); };
D.T.beeld = () => doe(48, 60, p => { p.rect(6, 42, 36, 14, '#777a90').rect(6, 42, 36, 2, '#c3c6ca').rect(6, 42, 5, 14, '#9b9eae').rect(14, 47, 20, 5, '#5a5870'); for (let y = 0; y <= 26; y++) { const u = y / 26, b = u < .55 ? Math.sqrt(1 - (1 - u / .55) ** 2) * 13 : 13 + (u - .55) * 8; for (let x = -Math.round(b); x <= b; x++) p.set(24 + x, 16 + y, x < -b * .35 ? '#b9bac0' : x > b * .4 ? '#6c6e86' : '#9294a4'); } p.rect(16, 24, 6, 7, '#4d4a63').rect(26, 24, 6, 7, '#4d4a63').rect(20, 34, 8, 1, '#4d4a63').rect(17, 11, 14, 6, '#9294a4').rect(17, 11, 5, 6, '#b9bac0').rect(23, 6, 2, 5, '#6c6e86').rect(14, 5, 20, 2, '#b9bac0'); for (let i = 0; i < 30; i++) { const x = 8 + R(i, 4) * 32 | 0, y = 18 + R(i, 5) * 34 | 0; if (p.get(x, y)) p.rect(x, y, 3, 2, D.GROEN[1 + i % 3]); } });
D.T.brug = heel => doe(120, 50, p => { for (let x = 4; x < 116; x++) { const midden = x > 40 && x < 82, i = x / 7 | 0; if (!heel && midden && R(i, 3) > .12) continue; const zak = heel ? 0 : midden ? 9 : 0; for (let y = 10; y < 42; y++) p.set(x, y + zak, x % 7 === 6 ? '#5a3640' : y === 10 ? '#ecc088' : R(i, 1) > .5 ? '#b67e54' : '#a06a4a'); } [4, 36, 80, 112].forEach(x => p.rect(x, 2, 4, 12, '#7d4c40').rect(x, 2, 4, 2, '#f3cc92').rect(x, 36, 4, 12, '#7d4c40').rect(x, 36, 4, 2, '#f3cc92')); if (heel) p.rect(6, 5, 108, 2, '#e0ac74').rect(6, 39, 108, 2, '#e0ac74'); });
D.T.vlieger = () => doe(22, 34, p => { for (let y = 0; y < 18; y++) { const b = y < 7 ? y : (18 - y) * .64; for (let x = -Math.floor(b); x <= b; x++) p.set(11 + x, 1 + y, (x < 0) === (y < 7) ? '#f4c752' : '#e2553f'); } [[11, 20], [13, 23], [11, 26], [9, 29]].forEach(([x, y], i) => p.rect(x, y, 3, 2, i & 1 ? '#6aa7c8' : '#f27a86')); });
D.T.om = c => { const o = D.mk(c.height, c.width), g = o.getContext('2d'); g.translate(c.height, 0); g.rotate(Math.PI / 2); g.drawImage(c, 0, 0); return o; };   // omgevallen
// Een kapotte versie: dezelfde stukjes, maar dan op een hoop.
D.T.stuk = (c, seed) => { const g = c.getContext('2d').getImageData(0, 0, c.width, c.height), p = new D.Doek(c.width + 12, c.height), B = 5; for (let y = 0; y < c.height; y += B) for (let x = 0; x < c.width; x += B) { if (R(x, y, seed) > .72) continue; const X = 6 + x + (R(x, y, seed + 1) - .5) * 14 | 0, Y = c.height - 5 - (c.height - y) * .34 + (R(x, y, seed + 2) - .5) * 5 | 0; for (let j = 0; j < B; j++) for (let i = 0; i < B + 2; i++) { const q = ((y + j) * c.width + Math.min(c.width - 1, x + i)) * 4; if (y + j < c.height && g.data[q + 3]) p.set(X + i, Y + j, [g.data[q] * .82 + 14, g.data[q + 1] * .8 + 14, g.data[q + 2] * .88 + 18]); } } return p.rand().klaar(); };
Object.assign(D, { GROEN, ROZE, GOUD });
