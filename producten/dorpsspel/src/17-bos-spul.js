// Spullen voor het bos: donker, blauwgroen en een beetje betoverd. Licht van linksboven.
{
  const BOS = ['#15323f', '#1a4549', '#225a52', '#2e735a', '#458c60', '#6aab6c'].map(K);
  const BOSD = ['#132a3a', '#163742', '#1a4549', '#225a52', '#2d7058', '#458c60'].map(K);   // onderste, donkere laag
  const MOS = ['#24584a', '#35774f', '#529653', '#7dbb52'].map(K);
  const BAST = ['#3f2a3c', '#54313a', '#6b4038', '#855340', '#a06a4a', '#bd875c'].map(K);
  const DOOD = ['#40344c', '#574658', '#735e68', '#94797a', '#b79c90', '#d6bfa8'].map(K);
  const STEEN = ['#3f3c56', '#54526c', '#6a6b82', '#82859a', '#9c9eac', '#bbbcc0'].map(K);
  const BLAUW = ['#26406e', '#3a66a0', '#58a0d0', '#8ee0ec', '#d6fff6'].map(K), PAARS = ['#5a2a70', '#8a3f98', '#c065c0', '#eb9ade', '#ffd8f4'].map(K), ROOD = ['#8a2f42', '#b83f42', '#e2553f', '#ff8a5c'].map(K);
  const kies = (t, l) => t[Math.max(0, Math.min(t.length - 1, Math.floor(l)))];

  // Tak of wortel langs een kromme (a, knik, b), dik w0 naar w1, met ronde schaduw en nerven.
  const tak = (p, a, k, b, w0, w1, tint, s = 0) => {
    const n = Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) * 2.5) + 8;
    for (let i = 0; i <= n; i++) { const t = i / n, q = 1 - t, x = q * q * a[0] + 2 * q * t * k[0] + t * t * b[0], y = q * q * a[1] + 2 * q * t * k[1] + t * t * b[1], w = w0 + (w1 - w0) * t;
      let dx = 2 * q * (k[0] - a[0]) + 2 * t * (b[0] - k[0]), dy = 2 * q * (k[1] - a[1]) + 2 * t * (b[1] - k[1]); const L = Math.hypot(dx, dy) || 1; dx /= L; dy /= L;
      for (let j = -w; j <= w; j += .5) { const nx = -dy, ny = dx, u = j / (w + .3), licht = -(nx * .8 + ny * .6) * u; p.set(Math.round(x + nx * j), Math.round(y + ny * j), kies(tint, 2.7 + licht * 2.3 + (R(Math.round(j), i / 9 | 0, s) - .5) * 1.3)); } }
  };
  // Stam met knoesten: midden en halve breedte per hoogte, nerven lopen mee.
  const stam = (p, y0, y1, mid, half, tint, s, kap = 1.5) => { for (let y = y0; y <= y1; y++) { const m = mid(y), h = half(y); for (let x = Math.ceil(-h); x <= h; x++) { const u = x / h, nerf = D.noise(u * 5 + 9, y / 13, s), groef = Math.abs(nerf - .5) < .045; p.set(Math.round(m + x), y, kies(tint, 3.3 - u * 1.9 + (nerf - .5) * 1.6 - (groef ? 1.5 : 0) - (y - y0 < 7 ? kap : 0))); } } };
  // Mos dat van bovenaf over iets heen groeit.
  const mos = (p, test, s) => { for (let y = 0; y < p.h; y++) for (let x = 0; x < p.w; x++) if (p.get(x, y)) { const v = D.fbm(x / 7, y / 5, s) - test(x, y); if (v > 0) p.set(x, y, kies(MOS, .6 + v * 9 + R(x >> 1, y, s) * 1.3)); } };
  const vlak = (p, pt, kl) => { const ys = pt.map(q => q[1]); for (let y = Math.min(...ys); y <= Math.max(...ys); y++) { const s = []; pt.forEach((a, i) => { const b = pt[(i + 1) % pt.length]; if ((a[1] <= y + .01) !== (b[1] <= y + .01)) s.push(a[0] + (y + .01 - a[1]) / (b[1] - a[1]) * (b[0] - a[0])); }); s.sort((a, b) => a - b); for (let i = 0; i + 1 < s.length; i += 2) for (let x = Math.round(s[i]); x <= Math.round(s[i + 1]); x++) p.set(x, y, typeof kl === 'function' ? kl(x, y) : kl); } };
  // Kleine paddenstoel, voet op (x, y).
  const paddo = (p, x, y, r, h, t, stip) => { p.rect(x - 1, y - h, 3, h + 1, '#e6d6dc').rect(x + 1, y - h, 1, h + 1, '#a894b0'); const ry = Math.max(2, r * .8); for (let j = -Math.round(ry); j <= 1; j++) for (let i = -r; i <= r; i++) if (j > 0 ? Math.abs(i) < r : Math.hypot(i / (r + .3), j / (ry + .3)) <= 1) p.set(x + i, y - h + j, j > 0 ? t[0] : kies(t, t.length * .5 - i / r * 1.2 - j / ry * 1.6 - .3)); if (stip) stip.forEach(([i, j, b]) => p.rect(x + i, y - h + j, b || 1, 1, '#fff8ec')); };

  // zaad verandert alleen de stenen in het midden, de zijkanten blijven gelijk.
  // Gestapelde rots als patroon. Bij beide zijkanten altijd dezelfde stenen, dus stukken sluiten aan.
  const rots = (b, s = 0, zaad = 0) => {
    const cw = 21, ch = 15, n = Math.max(2, Math.round(b / cw)), px = i => { const m = ((i % n) + n) % n, o = Math.round((i - m) / n) * b, id = m < n / 2 ? m : m - n; return [o + (m < n / 2 ? m * cw : b + (m - n) * cw), id]; };
    // de stenen liggen vast, dus elke steen wordt een keer uitgerekend: [midden x, midden y, tint]
    const stenen = new Map(), steen = (i, r) => { const s2 = i * 1000 + r; let q = stenen.get(s2); if (!q) { const [X, k] = px(i), z = s + (k < -2 || k > 1 ? zaad * 10 : 0); stenen.set(s2, q = [X + 5 + (r & 1) * 10 + (R(k, r, z + 21) - .5) * 14, (r + .5) * ch + (R(k, r, z + 22) - .5) * 11, R(k, r, z + 23)]); } return q; }; const buurt = new Map(); let bij = [], vakG = NaN, vakR = NaN;
    return (x, y) => { const rij = Math.floor(y / ch), g = x / b * n | 0; let d1 = 99, d2 = 99, bx = 0, by = 0, id = 0;
      if (g !== vakG || rij !== vakR) { vakG = g; vakR = rij; bij = buurt.get(g * 1000 + rij); if (!bij) { bij = []; for (let r = rij - 2; r <= rij + 2; r++) for (let i = g - 3; i <= g + 3; i++) bij.push(steen(i, r)); const mx = (g + .5) * b / n, my = (rij + .5) * ch, af = q => Math.hypot(q[0] - mx, q[1] - my); bij.sort((p, q) => af(p) - af(q)); buurt.set(g * 1000 + rij, bij); } }
      for (let j = 0; j < 35; j++) { const q = bij[j], dx = x - q[0], dy = y - q[1], m = Math.max(Math.abs(dx) * .78, Math.abs(dy)); if (m > d2 + 1e-6) continue; const d = m * .62 + Math.hypot(dx * .78, dy) * .38; if (d < d1) { d2 = d1; d1 = d; bx = dx; by = dy; id = q[2]; } else if (d < d2) d2 = d; }
      if (d2 - d1 < 1.1) return 0; return 2.35 + id * 1.1 - bx * .075 - by * .14 + (d2 - d1 < 2.6 ? (bx + by * 1.3 < 0 ? .8 : -.8) : 0); };
  };
  const GRAS = ['#245648', '#2f6b52', '#3b7f58', '#4c9460', '#6db36e'].map(K);

  // Steile rotswand: b breed, boven gras. einde: 1 links, 2 rechts, 3 allebei; daar loopt hij over 40 pixels in treden af naar de grond. zaad: ander stenenpatroon.
  const TREDE = [[[0, 7, 4], [7, 17, 7], [15, 41, 9], [30, 68, 10]], [[0, 10, 5], [9, 31, 9], [21, 48, 8], [31, 68, 9]]];   // links en rechts: [afstand tot het einde, hoogte, breedte van de helling]
  D.G.rustig('rotswand', function* (b, einde = 0, zaad = 0) { const p = new D.Doek(b, 74);
    const f = rots(b, 0, zaad), meng = x => zaad ? Math.max(0, Math.min(1, (Math.min(x, b - 1 - x) - 14) / 16)) : 0;
    const nz = (x, q, y, s, o) => { const t = Math.max(0, Math.min(1, (x - b / 2) / 16 + .5)), m = meng(x), v = t === 0 ? D.noise(x / q + o, y, s) : t === 1 ? D.noise((x - b) / q + o, y, s) : D.noise(x / q + o, y, s) * (1 - t) + D.noise((x - b) / q + o, y, s) * t; return m ? v * (1 - m) + D.noise(x / q + o, y, s + zaad * 100) * m : v; };
    for (let x = 0; x < b; x++) { if (x % 16 === 15) yield; const e = x < b / 2 ? x : x - b, L = einde & 1 ? x : 999, Q = einde & 2 ? b - 1 - x : 999, m = Math.min(L, Q); if (m < 2) continue;
      let hoog = 68, u = 1; if (m < 45) { u = Math.min(1, m / 42); hoog = 0; let vorig = 0; for (const [a, h, br] of TREDE[L < Q ? 0 : 1]) { if (m < a) break; const t = Math.min(1, (m - a + 1) / br); hoog = vorig + (h - vorig) * (Math.sin(t * Math.PI / 2) * .5 + t * t * (3 - 2 * t) * .5); vorig = h; } if (m < 6) hoog = Math.min(hoog, 2 + m); }
      const sz = 32 + (meng(x) > .5 ? zaad * 10 : 0), top = Math.round(71 - hoog + nz(x, 9, 1, 31, 50) * 3 * u), dik = Math.round((17 + nz(x, 5, 1, 31, 50) * 5 - 2) * (.36 + u * .64)), lip = top + dik, slier = R(e >> 1, 4, sz) > .62 ? 2 + R(e >> 1, 5, sz) * 5 * u | 0 : 0, eind = m < 5 ? 70 : 71;
      for (let y = top; y <= eind; y++) { if (y < lip + slier) { const n = D.noise(e / 6 + 70, y / 3, 33); p.set(x, y, kies(GRAS, y < top + 2 ? 4.2 : y >= lip - 1 ? (y < lip + 1 ? 2 : 1) : 2 + n * 1.7 + (R(e, y, 34) > .93 ? 1 : 0))); }
        else { let l = f(x, y - 18) - (y < lip + slier + 3 ? 1.6 : 0) - Math.max(0, y - 54) * .07 - (Q < 40 ? (40 - Q) * .022 : 0); p.set(x, y, kies(STEEN, l)); if (y > 34 && nz(x, 5, y / 4, 35, 40) > .76) p.set(x, y, kies(MOS, l * .7)); } } }
    yield; p.rand(); return p.klaar(); });

  // Grot: dezelfde rots, ruim genoeg voor Gloop en een mens (opening 50 breed, 52 hoog).
  D.G.rustig('grot', function* () { const p = new D.Doek(134, 100);
    const f = rots(134, 3), cx = 67, onder = 97;
    for (let x = 2; x < 132; x++) { if (x % 24 === 0) yield; const u = Math.abs(x - cx) / 65, top = Math.round(4 + (D.noise(x / 11, 3, 41) - .3) * 6 + 20 * Math.max(0, (u - .42) / .58) ** 1.3 + (u > .9 ? 14 * ((u - .9) / .1) ** 2 : 0)), lip = top + 15 + Math.round(D.noise(x / 5, 9, 42) * 5 - (u > .9 ? (u - .9) * 60 : 0)), slier = R(x >> 1, 4, 43) > .6 && u < .9 ? 2 + R(x >> 1, 5, 43) * 6 | 0 : 0, eind = onder - (u > .93 ? Math.round((u - .93) * 50) : 0);
      for (let y = top; y <= eind; y++) if (y < lip + slier) { const n = D.noise(x / 6, y / 3, 44); p.set(x, y, kies(GRAS, y < top + 2 ? 4.2 : y >= lip - 1 ? (y < lip + 1 ? 2 : 1) : 2 + n * 1.7 + (R(x, y, 45) > .93 ? 1 : 0))); }
        else { const l = f(x, y) - (y < lip + slier + 3 ? 1.6 : 0) - Math.max(0, y - 78) * .06 - Math.max(0, x - 108) * .07; p.set(x, y, kies(STEEN, l)); if (D.noise(x / 5, y / 4, 46) > .74) p.set(x, y, kies(MOS, l * .7)); } }
    // grillige mond tussen losse keien, met hangende punten, en binnen het donker met een lichtere vloer vooraan
    const r = (x, y) => (y > 68 ? Math.abs(x - cx) / 27 : Math.hypot((x - cx) / 27, (y - 68) / 27)) + (D.noise(x / 9, y / 8, 47) - .5) * .13;
    yield; const keiT = STEEN.slice(0, 5), keiD = STEEN.slice(0, 4);
    [[52, 43, 11, 7], [68, 38, 13, 7], [84, 43, 10, 8], [41, 55, 8, 9], [95, 56, 8, 10], [37, 72, 8, 10], [98, 75, 8, 11], [34, 88, 11, 9], [101, 88, 10, 9]].forEach((b, i) => { p.schaduwbol(b[0] + 1, b[1] + 1, b[2] + 1, b[3] + 1, [STEEN[0]], 90 + i, .3); p.schaduwbol(b[0], b[1], b[2], b[3], b[0] > cx + 5 ? keiD : keiT, 90 + i, .12); });
    yield; for (let y = 36; y <= onder; y++) for (let x = 36; x < 99; x++) { const q = r(x, y); if (q > 1) continue; const v = y - 84 - Math.abs(x - cx) * .1;
      p.set(x, y, v > 0 ? D.mix([38, 28, 58], [104, 84, 98], Math.min(1, (v / 11 + (R(x >> 1, y, 49) - .5) * .25) * .9)) : D.mix([20, 16, 42], [58, 50, 86], q > .86 ? Math.min(1, (q - .86) * 6) : 0)); }
    [[50, 47, 7, 3], [58, 43, 11, 3], [66, 42, 6, 2], [76, 43, 9, 3], [84, 46, 6, 2]].forEach(([x, y, l, b]) => { for (let j = -3; j < l; j++) { const w = b * (1 - Math.max(0, j) / l); for (let i = Math.ceil(-w); i <= w; i++) p.set(x + i, y + j, kies(STEEN, 2.2 - i / b * 1.3 - j / l)); } });
    // hangplanten vanaf de bovenlip over de boog
    [[33, 26, 24], [40, 24, 16], [47, 22, 28], [62, 21, 14], [72, 21, 17], [89, 22, 30], [96, 24, 19], [103, 27, 26]].forEach(([x, y, l], i) => { for (let j = 0; j < l; j++) { const X = x + Math.round(Math.sin(j / 5 + i) * 1.2); p.set(X, y + j, MOS[j < 5 ? 1 : 2]); if (j % 3 === 0) { p.rect(X - 2, y + j, 2, 2, MOS[3]); p.rect(X + 1, y + j + 1, 2, 2, MOS[1]); } } });
    paddo(p, 18, 95, 5, 7, BLAUW); paddo(p, 10, 96, 3, 4, BLAUW); paddo(p, 117, 95, 5, 6, PAARS);
    yield; p.rand(); return p.klaar(); });

  // Oude eik. v 0: brede ronde kruin en een gat in de stam. v 1: stam in tweeen, scheve kruin met hangend mos.
  D.T.oudeboom = v => doe(118, 136, p => {
    const cx = 59, voet = 126;
    const wortel = [[-9, 116, -20, 122, -34, 131, 5], [9, 116, 20, 121, 33, 130, 5], [-5, 118, -11, 127, -15, 133, 5], [5, 118, 12, 126, 17, 133, 5], [0, 116, 1, 126, 0, 132, 6]];
    wortel.forEach(([a, b, c, d, e, f, w], i) => tak(p, [cx + a, b], [cx + c, d], [cx + e, f], w, 1, BAST, i));
    if (v & 1) { stam(p, 92, voet - 3, y => cx, y => 15 + Math.max(0, y - 112) * .35 + D.noise(1, y / 6, 3) * 2, BAST, 5); tak(p, [cx - 6, 102], [cx - 9, 82], [cx - 27, 52], 9, 6, BAST, 7); tak(p, [cx + 7, 102], [cx + 10, 86], [cx + 23, 60], 8, 5, BAST, 8); }
    else { stam(p, 66, voet - 3, y => cx + Math.sin(y / 14) * 1.5, y => 14 + Math.max(0, y - 108) * .4 + Math.max(0, 80 - y) * .25 + D.noise(1, y / 6, 2) * 3, BAST, 4); tak(p, [cx - 8, 88], [cx - 20, 80], [cx - 32, 66], 6, 4, BAST, 1); tak(p, [cx + 8, 90], [cx + 22, 84], [cx + 34, 68], 6, 4, BAST, 2);
      for (let y = -8; y <= 8; y++) for (let x = -6; x <= 6; x++) { const q = Math.hypot(x / 5.6, y / 7.6); if (q < 1) p.set(cx + 1 + x, 103 + y, q > .72 ? (x + y < 0 ? BAST[1] : BAST[5]) : y > 3 ? '#3a2438' : '#1f1734'); } }
    mos(p, (x, y) => .46 + (x - cx + 14) * .012 + (y < 122 ? .06 : -.02) + (!(v & 1) && Math.hypot(x - 60, y - 103) < 11 ? 1 : 0), 11);
    const bol = v & 1 ? [[28, 58, 19, 13, 0], [88, 64, 19, 12, 0], [60, 56, 20, 13, 0], [16, 46, 13, 12, 0], [101, 54, 14, 12, 0], [62, 18, 22, 15, 1], [38, 26, 23, 17, 1], [84, 34, 22, 16, 1], [24, 42, 20, 14, 1], [58, 40, 22, 15, 1], [95, 48, 18, 12, 1], [76, 52, 18, 11, 1], [42, 53, 18, 11, 1]]
      : [[24, 64, 20, 13, 0], [94, 64, 20, 13, 0], [59, 66, 24, 13, 0], [14, 50, 11, 12, 0], [104, 50, 11, 12, 0], [59, 18, 24, 15, 1], [35, 25, 21, 16, 1], [83, 25, 21, 16, 1], [20, 42, 17, 15, 1], [98, 42, 17, 15, 1], [59, 36, 25, 17, 1], [38, 50, 21, 14, 1], [80, 50, 21, 14, 1], [59, 57, 20, 12, 1]];
    // schaduw van de kruin op stam en takken
    for (let y = 60; y < (v & 1 ? 80 : 84); y++) for (let x = 0; x < 118; x++) { const c = p.get(x, y); if (c) p.set(x, y, D.mix(c, [44, 26, 62], .45)); }
    bol.forEach((b, i) => p.schaduwbol(b[0], b[1], b[2], b[3], b[4] ? BOS : BOSD, 20 + i + v * 40, .26));
    if (v & 1) { [[14, 57, 13], [22, 69, 14], [34, 68, 10], [93, 73, 14], [103, 64, 12], [80, 74, 8]].forEach(([x, y, l], i) => { for (let j = -4; j < l; j++) { p.set(x + (j / 5 & 1), y + j, BOS[3]); if (j % 3 < 2) p.set(x + 1 + (j / 5 & 1), y + j, BOS[(j + 6) % 3 + 1]); } });
      [[47, 104, 5], [53, 112, 4], [71, 107, 5]].forEach(([x, y, r]) => { for (let j = 0; j <= r; j++) for (let i = -r; i <= r; i++) if (Math.hypot(i / (r + .4), (r - 1 - j) / r) <= 1.05) p.set(x + i, y + j, j === r ? '#d6c2dc' : kies(BLAUW, 3.4 - i / r - (j / r) * 1.2)); p.rect(x - r + 1, y + r + 1, r * 2 - 1, 1, BAST[0]); }); }
  });

  // Gewone bosboom. v 2 is hoger en smaller.
  D.T.boskroon = v => { const h = v % 3 === 2; return doe(h ? 46 : 60, h ? 92 : 74, p => { const cx = h ? 23 : 30, o = p.h - 3;
    stam(p, o - 26, o - 1, () => cx, y => (h ? 3.6 : 4.4) + Math.max(0, y - o + 5) * .9, BAST, v);
    mos(p, (x, y) => .5 + (x - cx) * .03, 12 + v);
    for (let y = o - 26; y < o - (h ? 15 : 14); y++) for (let x = cx - 8; x < cx + 8; x++) { const c = p.get(x, y); if (c) p.set(x, y, '#3f2a3c'); }
    [[[13, 37, 10, 9, 0], [47, 37, 10, 9, 0], [30, 43, 15, 10, 0], [30, 14, 14, 11, 1], [17, 24, 14, 11, 1], [43, 24, 14, 11, 1], [30, 30, 16, 12, 1], [20, 39, 12, 9, 1], [40, 39, 12, 9, 1]],
     [[12, 40, 9, 8, 0], [46, 40, 11, 8, 0], [29, 45, 14, 8, 0], [36, 14, 13, 11, 1], [21, 19, 14, 12, 1], [45, 27, 12, 11, 1], [14, 32, 11, 10, 1], [31, 32, 16, 12, 1], [24, 42, 13, 8, 1], [42, 40, 11, 8, 1]],
     [[23, 65, 13, 8, 0], [11, 56, 8, 8, 0], [35, 56, 8, 8, 0], [23, 12, 9, 9, 1], [18, 25, 12, 11, 1], [29, 30, 12, 11, 1], [16, 42, 12, 11, 1], [30, 46, 13, 11, 1], [20, 58, 14, 9, 1]]][v % 3].forEach((b, i) => p.schaduwbol(b[0], b[1], b[2], b[3], b[4] ? BOS : BOSD, 60 + v * 12 + i, .27)); }); };

  // Kale kromme boom met een uil in de holte.
  D.T.dodeboom = () => doe(64, 84, p => {
    tak(p, [26, 74], [18, 77], [9, 81], 4, 1, DOOD, 1); tak(p, [36, 74], [44, 77], [54, 80], 4, 1, DOOD, 2); tak(p, [31, 74], [30, 79], [27, 81], 5, 1, DOOD, 3);
    tak(p, [30, 40], [31, 24], [16, 20], 7, 2.5, DOOD, 5); tak(p, [18, 21], [10, 18], [6, 7], 2.5, .6, DOOD, 6); tak(p, [22, 22], [20, 12], [23, 4], 2, .5, DOOD, 7); tak(p, [12, 18], [6, 18], [3, 21], 1.4, .5, DOOD, 7);
    tak(p, [36, 42], [40, 28], [52, 24], 5, 1.8, DOOD, 8); tak(p, [50, 25], [57, 21], [57, 10], 1.8, .5, DOOD, 9); tak(p, [43, 28], [42, 18], [37, 10], 1.8, .5, DOOD, 10); tak(p, [54, 22], [59, 23], [61, 28], 1.2, .5, DOOD, 11);
    stam(p, 34, 77, y => 32 + Math.sin((y - 34) / 12) * 3.5, y => 8.5 + Math.max(0, 5 - Math.abs(y - 51) * .3) + Math.max(0, y - 68) * .5, DOOD, 6, 0);
    // holte met lichte rand
    for (let y = -10; y <= 10; y++) for (let x = -9; x <= 9; x++) { const q = Math.hypot(x / 8.6, y / 9.6); if (q <= 1) p.set(34 + x, 51 + y, q > .82 ? (x + y < 0 ? DOOD[1] : DOOD[5]) : '#1f1734'); }
    p.tekst(29, 45, ['.b.......b.', '.bb.....bb.', '.bccbbbccb.', '.cgggcgggc.', '.cgkgcgkgc.', '.cgggogggc.', '.bcccocccb.', '.blclclclb.', '.bclclclcb.', '..blclclb..', '..bblblbb..'], { b: '#855340', c: '#c08a58', g: '#f4c752', k: '#1f1734', o: '#e2773f', l: '#f3cc92' });
    mos(p, (x, y) => (y > 70 ? .5 : 2), 14);
  });

  // Omgevallen stam: links het zaagvlak, bovenop mos en twee lichtgevende zwammen.
  D.T.omgevallen = () => doe(88, 36, p => {
    tak(p, [58, 20], [62, 14], [67, 10], 3, 2, BAST, 2); p.rect(65, 8, 4, 2, '#e0ac74');
    for (let x = 12; x < 86; x++) { const r = 9 - (x - 12) * .022; for (let y = -Math.ceil(r); y <= r; y++) { if (Math.abs(y) > r) continue; if (x > 77 + R(y >> 1, 3, 51) * 8) continue; const nerf = D.noise(x / 14, y * .8 + 9, 52); p.set(x, 24 + y, kies(BAST, 2.8 - y / r * 2 + (nerf - .5) * 2.4 - (Math.abs(nerf - .5) < .04 ? 1.2 : 0))); } }
    for (let x = 12; x < 82; x++) for (let y = 14; y < 27; y++) if (p.get(x, y) && y < 17 + D.noise(x / 6, 2, 53) * 8 - (x < 17 ? 2 : 0)) p.set(x, y, kies(MOS, 3.6 - (y - 15) * .35 + (R(x >> 1, y, 54) - .5) * 1.6));
    for (let y = -9; y <= 9; y++) for (let x = -7; x <= 7; x++) { const q = Math.hypot(x / 7, y / 9.3); if (q <= 1) p.set(11 + x, 24 + y, q > .86 ? BAST[2] : q > .74 ? '#a86f4a' : (q * 6.5 | 0) & 1 ? '#e0ac74' : '#f3cc92'); }
    p.rect(11, 24, 5, 1, '#a86f4a');
    paddo(p, 34, 17, 6, 6, BLAUW, [[-3, -3, 2], [1, -4, 2], [3, -1]]); paddo(p, 46, 17, 4, 4, PAARS, [[-1, -2, 2], [2, -1]]);
  });

  // Varen: gebogen bladen vanuit een punt, met losse blaadjes aan de nerf.
  D.T.varen = v => doe(30, 24, p => { const t = v & 1 ? ['#1a4549', '#225a52', '#2e735a', '#4f9c68', '#86c47a'] : ['#24584a', '#2f6d4c', '#458c4c', '#6fb653', '#aad75e'];
    // knik x en y, punt x en y, diepte (0 achter, 1 voor)
    (v & 1 ? [[11, 0, 5, 4, 0], [20, 1, 26, 6, 0], [15, 6, 17, 2, 0], [7, 5, 2, 13, 1], [23, 6, 27, 15, 1], [9, 12, 5, 20, 1], [20, 12, 24, 20, 1]] : [[13, 1, 10, 2, 0], [18, 1, 21, 3, 0], [8, 1, 2, 9, 1], [22, 1, 27, 10, 1], [8, 9, 3, 17, 1], [22, 9, 27, 18, 1]]).forEach(([kx, ky, ex, ey, d]) => { const z = ex < 15 ? 1 : 0; for (let i = 0; i <= 40; i++) { const u = i / 40, q = 1 - u, x = Math.round(q * q * 15 + 2 * q * u * kx + u * u * ex), y = Math.round(q * q * 21 + 2 * q * u * ky + u * u * ey), l = u < .2 ? 0 : Math.round(3 * (1 - u) + .7);
      if ((x + y) % 2 === 0) for (let j = 1; j <= l; j++) { p.set(x - (z ? 1 : -1) * (j >> 1), y - j, t[d + 2 + z]); p.set(x + (z ? -1 : 1) * (j >> 1), y + j, t[d + 1]); } p.set(x, y, t[d + 1 + z]); } }); });

  D.T.zwammetjes = v => doe(24, 20, p => { const t = v & 1 ? BLAUW : ROOD;
    paddo(p, 13, 15, 5, 8, t, v & 1 ? [[-2, -3, 2], [2, -1, 1]] : [[-3, -1, 2], [0, -3, 2], [2, 0, 2]]); paddo(p, 5, 16, 3, 4, t, v & 1 ? [[-1, -1]] : [[-1, -1], [1, 0]]); paddo(p, 20, 17, 2, 3, t);
  });

  // Rots met bovenvlak, voorvlak en donkere rechterkant.
  const kei = (p, top, voor, zij, s) => { const n = (x, y) => (D.noise(x / 4, y / 3, s) - .5) * 1.5; vlak(p, zij, (x, y) => kies(STEEN, 1.4 + n(x, y))); vlak(p, voor, (x, y) => kies(STEEN, 3 + n(x, y))); vlak(p, top, (x, y) => kies(STEEN, 4.9 + n(x, y))); };
  D.T.rotsblok = v => doe(50, 42, p => {
    if (v & 1) { kei(p, [[27, 19], [35, 15], [43, 18], [45, 23], [36, 26], [28, 24]], [[27, 22], [36, 25], [37, 39], [25, 39]], [[36, 25], [45, 22], [47, 33], [44, 38], [37, 39]], 72); kei(p, [[6, 13], [15, 3], [25, 4], [32, 11], [22, 17], [10, 17]], [[6, 13], [10, 17], [22, 16], [24, 39], [6, 39], [3, 30]], [[22, 16], [32, 11], [35, 26], [33, 39], [24, 39]], 71); }
    else { kei(p, [[8, 16], [17, 5], [31, 3], [42, 12], [31, 19], [14, 20]], [[8, 16], [14, 20], [31, 18], [33, 39], [7, 39], [3, 32], [4, 23]], [[31, 18], [42, 11], [46, 25], [46, 34], [42, 39], [33, 39]], 73); tak(p, [20, 20], [17, 26], [21, 33], .6, .3, [STEEN[1], STEEN[1]]); tak(p, [19, 26], [14, 28], [12, 32], .5, .3, [STEEN[1], STEEN[1]]); }
    mos(p, (x, y) => .34 + (y / 42) * .75 - (y > 36 ? .45 : 0) + (x > 34 ? .08 : 0) - (x > 14 && x < 34 ? .05 : 0), 74 + v);
  });

  // Strokorf van gevlochten ringen op een bankje met vier poten.
  D.T.boskorf = () => doe(32, 38, p => {
    p.rect(6, 28, 3, 6, '#54313a').rect(23, 28, 3, 6, '#54313a');
    p.rect(3, 24, 26, 4, '#c08a58').rect(3, 24, 26, 1, '#f3cc92').rect(3, 28, 26, 3, '#855340').rect(25, 28, 4, 3, '#6b4038');
    p.rect(4, 31, 3, 5, '#a86f4a').rect(4, 31, 1, 5, '#e0ac74').rect(25, 31, 3, 5, '#6b4038');
    const g = ['#8f5a34', '#b98036', '#dca544', '#f4cd62', '#ffe99a'].map(K);
    for (let y = 3; y <= 26; y++) { const u = (y - 3) / 23, b = Math.round(Math.sqrt(1 - (1 - Math.min(1, u * 1.15 + .04)) ** 2) * 10.5); for (let x = -b; x <= b; x++) { const z = (y - 3) % 4; p.set(16 + x, y, kies(g, 2.7 - x / 10 * 1.5 + (z === 0 ? .9 : z === 3 ? -1.8 : 0) - ((x + (y >> 2) * 2 + 40) % 4 === 0 ? .8 : 0))); } }
    for (let y = -5; y <= 0; y++) for (let x = -3; x <= 3; x++) if (y > -3 || Math.abs(x) < 3 + (y + 3)) p.set(16 + x, 26 + y, '#2f1c36');
    [[8, 14], [21, 10], [22, 20]].forEach(([x, y]) => p.rect(x, y, 4, 2, '#3a2438').rect(x + 1, y, 1, 2, '#f4c752').rect(x + 1, y - 1, 2, 1, '#fff8ec'));
  });

  // Scheef bord: uitroepteken en een oog.
  D.T.bosbord = () => doe(32, 36, p => {
    p.rect(14, 18, 4, 16, '#855340').rect(14, 18, 1, 16, '#c08a58').rect(17, 18, 1, 16, '#54313a').rect(12, 32, 8, 2, MOS[1]).rect(12, 32, 3, 1, MOS[3]);
    const S = x => Math.round((x - 16) * .17);
    for (let x = 3; x < 29; x++) { const a = x === 3 || x === 28 ? 1 : 0; for (let y = 5 + a; y < 23 - a; y++) p.set(x, y + S(x), y === 5 + a ? '#f3cc92' : y === 13 ? '#c08a58' : y === 14 ? '#f3cc92' : y > 21 ? '#855340' : x > 26 ? '#a86f4a' : R(x >> 2, y, 81) > .8 ? '#e0ac74' : '#ecc088'); }
    const z = (x, y, w, h, c) => { for (let i = 0; i < w; i++) for (let j = 0; j < h; j++) p.set(x + i, y + j + S(x + i), c); };
    p.rect(7, 6, 5, 5, '#b83f42').rect(8, 11, 3, 3, '#b83f42').rect(8, 16, 3, 3, '#b83f42').rect(7, 6, 1, 5, '#e2553f').rect(8, 11, 1, 3, '#e2553f').rect(8, 16, 1, 3, '#e2553f');
    ['...kkkkk...', '..kwwwwwk..', '.kwwgkgwwk.', 'kwwwgkgwwwk', '.kwwgkgwwk.', '..kwwwwwk..', '...kkkkk...'].forEach((r, j) => [...r].forEach((c, i) => { if (c !== '.') z(14 + i, 10 + j, 1, 1, { k: '#3a2438', w: '#fff8ec', g: '#f4c752' }[c]); }));
  });

  // Wegbord met drie pijlen: schuin omhoog naar de grot, links naar de brug, rechts naar het huis.
  D.T.wegbord = () => doe(42, 58, p => {
    p.rect(18, 5, 5, 51, '#855340').rect(18, 5, 1, 51, '#c08a58').rect(22, 5, 1, 51, '#54313a').rect(18, 4, 5, 2, '#e0ac74'); p.rect(14, 53, 13, 3, MOS[1]).rect(15, 52, 5, 1, MOS[3]).rect(14, 53, 4, 1, MOS[2]);
    // y0 is de bovenkant links, op: 1 loopt omhoog naar rechts
    const pijl = (y0, li, op, d) => { for (let y = 0; y < 10; y++) { const punt = 5 - Math.round(Math.abs(y - 4.5)), a = li ? 7 - punt : 4, z = li ? 37 : 34 + punt; for (let x = a; x <= z; x++) p.set(x, y0 + y - Math.round((x - 4) * op), y === 0 ? '#f3cc92' : y === 9 ? '#855340' : x > z - 1 ? '#a86f4a' : R(x >> 2, y, 83) > .82 ? L2[d] : L1[d]); } }, L1 = ['#ecc088', '#e0ac74'], L2 = ['#e0ac74', '#d29c66'];
    pijl(11, false, .26, 0); pijl(23, true, 0, 1); pijl(35, false, 0, 0);
    p.tekst(13, 8, ['....sss....', '..sssssss..', '.ssskkksst.', 'ssskkkkksst', 'sskkkkkkktt', 'sskkkkkkktt', 'sskkkkkkktt'], { s: '#82859a', t: '#54526c', k: '#1f1734' });
    p.tekst(13, 24, ['....rrrrrrr....', '..rrbrbrbrbrr..', '.rbbbbbbbbbbbr.', 'bbbbbkkkkkbbbbb', 'bbbkkwwwwwkkbbb', 'bbkwwwwwwwwwkbb', 'wwwwwwllwwwwwww'], { r: '#a8434a', b: '#7d4c40', k: '#3a5f8a', w: '#4c8fb0', l: '#a8e4e4' });
    p.tekst(14, 35, ['....rr..n.', '...rrrr.n.', '..rrrrrrn.', '.rrrrrrrr.', 'rrrrrrrrrr', '.wwwwwwww.', '.wgwwkkww.', '.wgwwkkww.', '.wwwwkkww.'], { r: '#b83f42', n: '#54526c', w: '#fff8ec', g: '#4c8fb0', k: '#6b4038' });
  });

  // Hert van opzij, kijkt naar links.
  D.T.hertje = () => doe(44, 44, p => {
    const H = ['#6b4038', '#855340', '#a86f4a', '#c98f5a', '#e0ac74', '#f3cc92'].map(K), poot = (x, c, l) => { p.rect(x, 28, 3, 12, c).rect(x, 28, 1, 12, l).rect(x, 39, 3, 3, '#3a2438'); };
    poot(21, '#6b4038', '#855340'); poot(28, '#6b4038', '#855340');
    p.schaduwbol(27, 25, 11, 6.5, H, 1, 0); p.schaduwbol(33, 26, 6, 6, H, 2, 0); tak(p, [20, 25], [16, 21], [14, 14], 4.6, 2.8, H, 0);
    poot(16, '#a86f4a', '#e0ac74'); poot(34, '#a86f4a', '#e0ac74');
    p.rect(19, 30, 12, 1, '#f3cc92'); p.rect(38, 20, 3, 4, '#fff8ec');
    vlak(p, [[8, 13], [12, 10], [17, 11], [17, 16], [11, 18], [6, 18], [5, 16]], (x, y) => kies(H, y < 13 ? 4 : y > 16 ? 5 : 3)); p.rect(5, 15, 2, 2, '#3a2438').rect(10, 13, 2, 2, '#1f1734').set(10, 13, '#ffffff');
    p.rect(17, 10, 5, 3, '#a86f4a').rect(18, 11, 3, 1, '#f0b8a0');
    const g = '#e8d4a8', d = '#b08c6c'; [[[11, 10], [9, 6], [6, 3]], [[10, 7], [11, 5], [11, 2]], [[8, 5], [5, 6], [3, 6]]].forEach(q => tak(p, ...q, .5, .4, [K(g), K(g)])); [[[15, 10], [16, 6], [20, 3]], [[16, 7], [15, 5], [15, 2]], [[18, 5], [21, 6], [23, 6]]].forEach(q => tak(p, ...q, .5, .4, [K(d), K(d)]));
    [[23, 21], [27, 20], [31, 21], [25, 24], [29, 24], [34, 23]].forEach(([x, y]) => p.rect(x, y, 2, 1, '#fff4d8'));
  });
}

// Bij Moes in het bos: huisje, waslijn, werkbank, vogelschrik, moestuin, regenton, kampvuur en brughout.
{
  const KAP = ['#6d3563', '#96477a', '#bd648f', '#e08fa8'], BALK = '#6b4038';
  const HOUT = ['#6b4038', '#855340', '#a86f4a', '#c08a58', '#e0ac74', '#f3cc92'], MOS = ['#2a6350', '#3a7f50', '#569c4e', '#7dbb52'];
  const kl = c => typeof c === 'string' ? K(c) : c, paars = (c, t) => D.mix(kl(c), K('#4a3468'), t), warm = (c, t) => D.mix(kl(c), [255, 236, 180], t);
  const lijn = (p, x0, y0, x1, y1, c, b = 1, h = 1) => { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1); for (let i = 0; i <= n; i++) p.rect(Math.round(x0 + (x1 - x0) * i / n), Math.round(y0 + (y1 - y0) * i / n), b, h, c); };
  // staande paal met licht links en donker rechts
  const paal = (p, x, y, b, h) => p.rect(x, y, b, h, HOUT[2]).rect(x, y, 1, h, HOUT[4]).rect(x + b - 1, y, 1, h, HOUT[0]).rect(x, y, b, 1, HOUT[5]);
  // kop van een boomstam
  const kop = (p, cx, cy, r) => { for (let y = -r; y <= r; y++) for (let x = -r; x <= r; x++) { const d = Math.hypot(x, y); if (d <= r + .3) p.set(cx + x, cy + y, d > r - .8 ? HOUT[x + y > 0 ? 0 : 2] : d < 1 ? HOUT[2] : HOUT[x + y > 1 ? 3 : 4]); } };

  D.G.rustig('moeshuis', function* () {
    const w = 96, muur = 40, M = 15, yM = 78, yB = yM + muur, c = M + w / 2, p = new D.Doek(w + M * 2, yB + 7), dx = M + 41, k = KAP.map(K), lichten = [];
    // muur van liggende stammen, koppen steken om en om uit op de hoek
    for (let y = 0; y < muur; y++) for (let x = 0; x < w; x++) { const n = y / 6 | 0, v = y % 6; let q = K(HOUT[[4, 3, 3, 2, 1, 0][v]]); if (v < 5 && v > 0 && R((x + n * 13) / 7 | 0, y, 31) > .8) q = K(HOUT[v < 3 ? 2 : 1]); if (y < 18) q = paars(q, y < 14 ? .5 : .28); if (x > w - 12) q = paars(q, .22); p.set(M + x, yM + y, q); }
    for (let n = 2; n < 6; n++) { const u = n & 1 ? 0 : 2; kop(p, M - u, yM + 2 + n * 6, 3); kop(p, M + w - 1 + u, yM + 2 + n * 6, 3); }
    for (let y = 0; y < 6; y++) for (let x = -2; x < w + 2; x++) { const v = (x + 2 + (y > 2 ? 5 : 0)) % 11, b = (x + 2 + (y > 2 ? 5 : 0)) / 11 | 0; p.set(M + x, yB - 6 + y, v === 0 || y === 2 || y === 5 ? '#4d4a63' : y % 3 === 0 ? '#b1b2b8' : R(b, y / 3 | 0, 6) > .75 ? '#5f7a62' : R(b, y / 3 | 0, 5) > .5 ? '#9294a4' : '#777a90'); }
    // kap: brede rand onder, holle flanken, punt die naar rechts doorzakt
    const y0 = 16, H = 64, half = y => { const t = y / H; return t < .8 ? 5 + 41 * Math.pow(t / .8, 1.15) : 46 + 15 * Math.pow((t - .8) / .2, .8); }, mid = y => c + 13 * Math.max(0, 1 - y / 30) ** 2;
    yield; for (let x = -63; x <= 63; x++) for (let y = 0; y < H + 12; y++) { if (y === 0 && x % 32 === 0) yield;
      // elke rij pannen loopt rond de kap, dus in het midden lager
      let r = y; for (let i = 0; i < 3; i++) { const h = half(Math.max(0, Math.min(H, r))); const u = Math.min(1, Math.abs(x + c - mid(Math.max(0, r))) / h); r = y - 7 * Math.min(1, y / 40) * Math.sqrt(1 - u * u); }
      if (r < 0 || r > H) continue; const h = half(r), dxx = x + c - mid(r); if (Math.abs(dxx) > h) continue;
      const u = dxx / h, rij = r / 6 | 0, v = Math.floor(r) % 6, n0 = Math.asin(u) * h / 8 * 1.0 + (rij & 1) * .5 + 40, n = Math.floor(n0), z = (n0 - n) * 8, q = R(n, rij, 17);
      let t = q > .8 ? 3 : q > .28 ? 2 : 1; if (v === 5 || (v === 4 && (z < 1 || z >= 7))) t = 0; else if (z < 1) t = Math.max(0, t - 1); else if (v === 0 && t < 3) t++;
      let g = k[t]; g = warm(g, .2 * Math.max(0, -u * .7 + .4 - r / H * .3)); if (u > .3) g = paars(g, (u - .3) * .6);
      if (r > H * .8 - 4 && r < H * .8) g = paars(g, .38); else if (r >= H * .8 && r < H * .8 + 2) g = warm(g, .22);
      if (r > H - 1.2) g = K(BALK); else if (r > H - 2.4) g = k[3];
      p.set(c + x, y0 + y, g); }
    yield;
    // het puntje
    for (let i = 0; i <= 22; i++) { const t = i / 22, X = c + 13 + t * 17, Y = y0 + 2 - Math.sin(t * 2.5) * 8 + t * 9, r = 5.2 * (1 - t) + 1.6; for (let y = -6; y <= 6; y++) for (let x = -6; x <= 6; x++) if (Math.hypot(x, y) <= r) p.set(Math.round(X) + x, Math.round(Y) + y, i % 6 === 5 && y > -r + 1 ? k[0] : y < -r * .3 ? k[3] : y > r * .45 ? k[1] : k[2]); }
    // schaduw van de rand op de muur
    const balk = K(BALK), isBalk = q => q[0] === balk[0] && q[1] === balk[1] && q[2] === balk[2]; for (let x = 0; x < w; x++) for (let y = yM - 4; y < yM + 16; y++) if (p.get(M + x, y - 1) && isBalk(p.get(M + x, y - 1)) && !isBalk(p.get(M + x, y))) { for (let j = 0; j < 3; j++) p.set(M + x, y + j, paars(p.get(M + x, y + j), .35)); break; }
    // mos in plukken, valt over de rand
    for (const [mx, my, rx, ry] of [[-40, 58, 15, 5], [-25, 40, 6, 3], [38, 63, 13, 4], [21, 30, 7, 4], [-6, 14, 5, 4], [2, 70, 9, 3]]) for (let y = -ry; y <= ry; y++) for (let x = -rx; x <= rx; x++) { const d = Math.hypot(x / rx, y / ry) + (D.noise((mx + x) / 3, (my + y) / 2, 8) - .5) * .9; if (d < .82 && p.get(c + mx + x, y0 + my + y)) p.set(c + mx + x, y0 + my + y, MOS[d > .66 ? 0 : y < -ry * .2 ? 3 : R(mx + x >> 1, y, 4) > .5 ? 2 : 1]); }
    // rond raam in de kap, met houten ring en een eigen afdakje
    const rx = c - 1, ry = y0 + 41;
    for (let y = -11; y <= 10; y++) for (let x = -10; x <= 10; x++) { const d = Math.hypot(x, y); if (d <= 9.4) p.set(rx + x, ry + y, d > 8.4 ? HOUT[0] : d > 6.4 ? HOUT[x + y < -3 ? 5 : x + y > 4 ? 1 : 3] : !x || !y ? BALK : (x + y + 40) % 11 < 3 ? '#c8ecec' : y < -3 ? '#4d7c98' : '#76b4c4'); }
    for (let x = -13; x <= 13; x++) { const Y = ry - 14 + Math.round(x * x / 15); for (let j = 0; j < 5; j++) p.set(rx + x, Y + j, j === 4 ? k[0] : j === 0 ? k[3] : (x + 40) % 6 === 0 ? k[0] : k[x < 4 ? 2 : 1]); } lichten.push([rx - c, ry - yB]);
    // scheve schoorsteen van veldkeien, met een plaatje erop
    const sx = M + 18; for (let y = 0; y < 33; y++) { const s = Math.round(Math.sin(y / 33 * 2.6) * 3 - (33 - y) * .16); for (let x = 0; x < 11; x++) { const r = y / 5 | 0, v = (x + (r & 1) * 3) % 6; p.set(sx + x + s, 22 + y, y % 5 === 4 || v === 5 ? '#4d4a63' : x > 7 ? '#777a90' : R(x + (r & 1) * 3 / 6 | 0, r, 9) > .5 ? '#b1b2b8' : '#9294a4'); } }
    p.rect(sx - 1, 54, 14, 2, '#5d6480').rect(sx - 1, 54, 14, 1, '#a3abb5'); const s0 = sx - 5; p.rect(s0 - 1, 20, 13, 3, '#777a90').rect(s0 - 1, 20, 13, 1, '#c9c4c0').rect(s0 + 2, 20, 7, 1, '#2a2038');
    // deur
    for (let j = -3; j < 26; j++) for (let x = -9; x <= 9; x++) { const r = Math.hypot(x, j - 6), bin = j > 5 ? Math.abs(x) <= 6 : r <= 6.6, bui = j > 5 ? Math.abs(x) <= 8 : r <= 8.8, n = (x + 6) % 4 === 0; if (bin) p.set(dx + x, yB - 26 + j, D.mix(K('#4f7f6a'), n ? [20, 16, 40] : [255, 240, 200], n ? .35 : x < -3 ? .2 : .04)); else if (bui) p.set(dx + x, yB - 26 + j, HOUT[x < 0 ? 4 : 1]); }
    p.rect(dx - 6, yB - 18, 5, 1, '#3d3752').rect(dx - 6, yB - 7, 5, 1, '#3d3752').rect(dx + 3, yB - 12, 2, 2, '#ffd66e').rect(dx - 10, yB - 1, 21, 4, '#a7a4ab').rect(dx - 10, yB - 1, 21, 1, '#d6d2c8').rect(dx - 10, yB + 2, 21, 1, '#6d6a82');
    // raam met een bloembakje
    const wx = M + 66, wy = yB - 25; p.rect(wx - 2, wy - 2, 18, 16, BALK).rect(wx - 2, wy - 2, 18, 1, HOUT[4]); for (let j = 0; j < 12; j++) for (let i = 0; i < 14; i++) p.set(wx + i, wy + j, (i + j) % 11 < 3 ? '#c8ecec' : j < 3 ? '#4d7c98' : '#76b4c4');
    p.rect(wx + 7, wy, 1, 12, BALK).rect(wx, wy + 6, 14, 1, BALK).rect(wx - 3, wy + 13, 20, 4, HOUT[1]).rect(wx - 3, wy + 13, 20, 1, HOUT[4]); for (let i = -3; i < 17; i++) { const q = R(i, 3, 2); p.set(wx + i, wy + 12, q > .3 ? '#4f9a50' : '#2f6c4c'); if (q > .5) p.set(wx + i, wy + 11, q > .8 ? '#ffe08a' : q > .62 ? '#fff8ec' : '#6fb653'); } for (const [i, q] of [[-2, '#ffe08a'], [2, '#8f9ae0'], [5, '#fff8ec'], [9, '#ffe08a'], [13, '#8f9ae0']]) p.rect(wx + i, wy + 10, 2, 2, q); lichten.push([wx + 7 - c, wy + 6 - yB]);
    // stapeltje brandhout tegen de muur
    for (const [x, y] of [[8, 0], [15, 0], [22, 0], [11, 6], [18, 6], [15, 12]]) kop(p, M + x, yB - 2 - y, 3);
    p.rand(); return { c: p.klaar(), ox: c, oy: yB, w, lichten, rook: [s0 + 5 - c, 20 - yB], deur: dx - c };
  });

  D.T.waslijnlappen = () => doe(66, 38, p => {
    for (const x of [4, 58]) { paal(p, x, 3, 4, 33); p.rect(x - 2, 5, 8, 2, HOUT[3]).rect(x - 2, 5, 8, 1, HOUT[5]); }
    const touw = x => 8 + Math.round(Math.sin((x - 7) / 51 * Math.PI) * 3); for (let x = 8; x < 58; x++) p.set(x, touw(x), '#f3e6c8');
    // [x, breed, hoog, licht, midden, donker]; de roze lap is de grootste
    for (const [X, b, h, l, m, d] of [[10, 9, 12, '#ffe58a', '#f4c752', '#c47a30'], [21, 17, 20, '#ffa6cf', '#f55fa8', '#ad2f86'], [40, 7, 11, '#c4ea80', '#7dbb52', '#3a7f50'], [49, 7, 14, '#a8d8e4', '#4c8fb0', '#34506e']]) {
      for (let i = 0; i < b; i++) { const t = touw(X + i), hh = h - (i % 4 === 3 ? 1 : 0) + Math.round(Math.sin(i * .5)); for (let j = 0; j < hh; j++) { const v = (i + (j >> 3)) % 6; p.set(X + i, t + j, j < 2 || v === 1 ? l : v === 4 || i === b - 1 ? D.mix(K(m), K(d), .55) : j === hh - 1 ? d : m); } }
      for (const i of [1, b - 2]) p.rect(X + i, touw(X + i) - 2, 1, 4, HOUT[5]);
    }
  });

  D.T.werkbank = () => doe(54, 48, p => {
    // poten, onderplank, blad
    p.rect(8, 34, 38, 6, '#4a3350'); paal(p, 9, 30, 3, 11); paal(p, 42, 30, 3, 11);
    p.rect(7, 39, 40, 3, HOUT[1]).rect(7, 39, 40, 1, HOUT[3]); paal(p, 4, 33, 4, 13); paal(p, 46, 33, 4, 13);
    for (let y = 0; y < 12; y++) for (let x = 0; x < 48; x++) p.set(3 + x, 20 + y, y % 4 === 3 ? HOUT[2] : R(x >> 3, y, 3) > .8 ? HOUT[3] : y === 0 ? HOUT[5] : HOUT[4]);
    p.rect(3, 32, 48, 4, HOUT[2]).rect(3, 32, 48, 1, HOUT[5]).rect(3, 35, 48, 1, HOUT[0]).rect(48, 33, 3, 3, HOUT[1]);
    // houten hoofd (hoedenblok): schedel, smalle kin, hals en voetplank
    const tint = ['#6b4038', '#855340', '#a86f4a', '#c08a58', '#e0ac74'].map(K);
    p.rect(6, 25, 15, 5, HOUT[0]).rect(7, 25, 13, 3, HOUT[2]).rect(7, 25, 13, 1, HOUT[3]).rect(10, 18, 7, 8, HOUT[0]).rect(11, 18, 5, 8, HOUT[1]).rect(11, 18, 2, 8, HOUT[3]);
    for (let y = 0; y < 18; y++) { const b = [3, 5, 6, 6, 7, 7, 7, 7, 7, 7, 6, 6, 6, 5, 5, 4, 3, 2][y]; for (let x = -b; x <= b; x++) { const u = x / b, v = (y - 8) / 9, t = Math.floor(3.5 - u * 1.4 - v * 1.1 + (y % 5 === 3 && Math.abs(x) < b - 1 ? -.7 : 0)); p.set(13 + x, 2 + y, tint[Math.max(0, Math.min(4, t))]); } }
    p.rect(4, 10, 2, 4, HOUT[4]).rect(5, 11, 1, 2, HOUT[1]).rect(21, 10, 2, 4, HOUT[2]).rect(21, 11, 1, 2, HOUT[0]);
    // open schaar
    p.tekst(22, 19, ['kk.........kk', 'kwk.......kwk', 'kwwk.....kwwk', '.kwwk...kwwk.', '..kwwk.kwwk..', '...kwwkwwk...', '....kwbwk....', '.kkkkkkkkkkk.', 'krrrrk.krrrrk', 'krkkrk.krkkrk', 'krrrrk.krrrrk', '.kkkk...kkkk.'], { w: '#fff8ec', b: '#5d6480', k: '#4b3a50', r: '#e2553f' });
    // klosjes garen
    for (const [x, y, a, b] of [[36, 12, '#4c8fb0', '#a8d8e4'], [44, 14, '#f4c752', '#fff0a8']]) { p.rect(x, y, 7, 2, HOUT[5]).rect(x + 3, y, 1, 1, HOUT[0]).rect(x, y + 2, 7, 6, HOUT[0]).rect(x + 1, y + 2, 5, 6, a).rect(x + 1, y + 2, 1, 6, b).rect(x + 1, y + 4, 4, 1, b).rect(x + 1, y + 6, 4, 1, b).rect(x + 5, y + 2, 1, 6, D.mix(K(a), K('#2b2050'), .4)).rect(x, y + 8, 7, 2, HOUT[5]).rect(x, y + 10, 7, 1, HOUT[0]); }
  });

  D.T.vogelschrik = () => doe(38, 50, p => {
    paal(p, 17, 16, 4, 31); p.rect(13, 45, 12, 3, '#6b4038').rect(14, 44, 10, 1, '#8f5a42'); paal(p, 17, 38, 4, 8);
    // stok door de mouwen, stro als handen
    p.rect(3, 21, 32, 2, HOUT[2]).rect(3, 21, 32, 1, HOUT[4]);
    const jas = ['#3c3f66', '#53598a', '#6f79a8', '#98a4c4'];
    for (const s of [0, 1]) { for (let i = 0; i < 6; i++) lijn(p, s ? 31 : 6, 22, (s ? 34 : 3) - (i & 1) * (s ? 1 : -1), 18 + i * 2, i & 1 ? '#f4cd62' : '#dca544'); }
    for (let x = 6; x < 32; x++) { const zak = Math.abs(x - 18.5) > 6 ? 1 : 0; for (let y = 18 + zak; y < 26 + (x % 5 === 0 ? 1 : 0) - (Math.abs(x - 18.5) > 11 ? 1 : 0); y++) p.set(x, y, jas[y < 20 + zak ? 3 : y > 23 ? 0 : x < 20 ? 2 : 1]); }
    for (let y = 24; y < 40; y++) { const b = 6 + (y - 24) * .2; for (let x = -Math.round(b); x <= b; x++) { if (y > 36 && R(x + 20 >> 1, 4) > (40 - y) / 4) continue; p.set(18 + x, y, x === 0 ? jas[0] : Math.abs(x) > b - 1.5 ? jas[x < 0 ? 3 : 0] : (x + 20) % 5 === 0 ? jas[1] : jas[x < 0 ? 2 : 1]); } }
    p.rect(20, 28, 1, 1, '#f4c752').rect(20, 32, 1, 1, '#f4c752').rect(12, 30, 5, 5, '#c47a30').rect(12, 30, 5, 1, '#f4c752').rect(22, 33, 4, 4, '#a8434a').rect(22, 33, 4, 1, '#e58a5e').rect(14, 18, 4, 3, jas[1]).rect(20, 18, 4, 3, jas[0]);
    // hoofd van jute, plukje stro, geen hoed
    for (let i = 0; i < 9; i++) lijn(p, 14 + i, 7, 11 + i * 1.8, 2 + Math.abs(i - 4) * .6, i & 1 ? '#f4cd62' : '#dca544', 1);
    p.schaduwbol(18.5, 11.5, 7, 6.5, ['#a08058', '#c9a874', '#e2c794', '#f3e0b4'].map(K)); p.rect(14, 10, 2, 2, '#3a2c44').rect(20, 10, 2, 2, '#3a2c44').rect(15, 14, 6, 1, '#7a4a3c').rect(16, 13, 1, 3, '#7a4a3c').rect(19, 13, 1, 3, '#7a4a3c').rect(14, 17, 9, 2, '#e2553f').rect(14, 17, 9, 1, '#ff8a5c');
  });

  D.T.moestuin = () => doe(68, 50, p => {
    // bak: achterplank, zijplanken en voorplank, met aarde erin
    for (let y = 0; y < 30; y++) for (let x = 0; x < 58; x++) { const q = y % 10; p.set(5 + x, 11 + y, y < 3 ? '#4a2c38' : q === 9 ? '#54313a' : q < 2 ? '#8f5a4a' : R(x >> 1, y, 5) > .75 ? '#855340' : '#6b4038'); }
    p.rect(3, 8, 62, 3, HOUT[4]).rect(3, 8, 62, 1, HOUT[5]).rect(5, 11, 58, 1, HOUT[1]);
    p.rect(3, 8, 3, 33, HOUT[4]).rect(3, 8, 1, 33, HOUT[5]).rect(6, 11, 1, 29, HOUT[1]).rect(62, 8, 3, 33, HOUT[3]).rect(62, 11, 1, 30, HOUT[4]).rect(64, 9, 1, 32, HOUT[1]);
    // framboosjes achter, kruiden voor
    for (const [i, x] of [16, 34, 52].entries()) { p.rect(x - 1, 22, 2, 5, '#54313a'); for (const [a, b, c, d] of [[-3, 18, 5, 4], [3, 18, 5, 4], [0, 15, 5, 4], [0, 20, 6, 3]]) p.schaduwbol(x + a, b, c, d, GROEN, i * 7 + a + 9, .25); for (const [a, b] of [[-6, 17], [-1, 13], [3, 15], [-3, 20], [1, 18], [5, 19]]) { p.rect(x + a, b, 3, 3, '#d62f5e').rect(x + a, b, 2, 1, '#ff86a0'); p.set(x + a + 2, b + 2, '#8c2450'); } }
    for (const [i, x] of [11, 20, 29, 39, 48, 57].entries()) { const s = i % 3; if (s === 0) { p.schaduwbol(x, 33, 4, 4, ['#3a7f50', '#569c4e', '#7dbb52', '#c4ea80'].map(K), i, .3); } else if (s === 1) for (const a of [-3, -1, 1, 3]) { lijn(p, x + a * .4, 36, x + a, 29, '#569c4e'); p.rect(x + a, 27 + (a & 2), 1, 4, '#8f5ab0').set(x + a, 27 + (a & 2), '#cf9ae0'); } else for (let a = -4; a <= 4; a++) lijn(p, x + a * .3, 36, x + a, 28 + Math.abs(a), a & 1 ? '#7dbb52' : '#3a7f50'); }
    p.rect(3, 39, 62, 2, HOUT[4]).rect(3, 39, 62, 1, HOUT[5]).rect(3, 41, 62, 6, HOUT[2]).rect(3, 41, 62, 1, HOUT[3]).rect(3, 44, 62, 1, HOUT[1]).rect(3, 46, 62, 1, HOUT[0]).rect(62, 41, 3, 6, HOUT[1]);
    for (const x of [2, 62]) { p.rect(x, 37, 4, 11, HOUT[3]).rect(x, 37, 4, 2, HOUT[5]).rect(x + 3, 39, 1, 9, HOUT[0]); p.rect(x, 6, 4, 6, HOUT[3]).rect(x, 6, 4, 2, HOUT[5]).rect(x + 3, 8, 1, 4, HOUT[0]); }
  });

  D.T.waterton = () => doe(28, 38, p => {
    // paal met dakgoot erop, pijpje boven de ton
    paal(p, 21, 5, 4, 31); lijn(p, 17, 7, 21, 12, HOUT[1], 2);
    p.rect(2, 3, 24, 4, '#7e869b').rect(2, 3, 24, 1, '#c9d0cc').rect(2, 6, 24, 1, '#5d6480').rect(3, 4, 21, 1, '#3d3752').rect(9, 7, 4, 5, '#7e869b').rect(9, 7, 1, 5, '#c9d0cc').rect(12, 7, 1, 5, '#5d6480');
    for (let y = 15; y < 36; y++) { const b = 7 + (y > 18 && y < 32 ? 1 : 0); for (let x = -b; x <= b; x++) p.set(11 + x, y, y === 20 || y === 31 ? (x < 0 ? '#9a9db0' : '#5d6480') : x < -4 ? HOUT[4] : x > 4 ? HOUT[0] : x % 3 === 0 ? HOUT[1] : HOUT[2]); }
    for (let y = -3; y <= 3; y++) for (let x = -7; x <= 7; x++) { const r = Math.hypot(x / 7.4, y / 3.3); if (r <= 1) p.set(11 + x, 16 + y, r > .74 ? HOUT[y < 0 ? 4 : 5] : y < -1 ? '#2b3a5c' : '#4f9cb8'); }
    p.rect(10, 12, 1, 5, '#a8e4e4').rect(11, 12, 1, 5, '#76b4c4').rect(8, 17, 6, 1, '#c8ecec');
    // kraantje
    p.tekst(6, 22, ['..kkkkkk.', '..kgggdk.', '...kkdk..', '.kkkgdkk.', '.kggggggk', '.kgddddgk', '.kkkkkgdk', '......kdk', '......kkk'], { k: '#4a2c38', g: '#ffe58a', d: '#e2a23c' }); p.rect(13, 32, 1, 2, '#c8ecec');
  });

  D.T.kampvuur = aan => doe(36, 32, p => {
    const steen = (x, y) => p.schaduwbol(x, y, 3.6, 2.9, ['#4d4a63', '#777a90', '#9294a4', '#b1b2b8', '#d6d2c8'].map(K), x, .12);
    for (let y = -6; y <= 6; y++) for (let x = -12; x <= 12; x++) if (Math.hypot(x / 12, y / 6) < 1) p.set(18 + x, 21 + y, R(x >> 1, y, 3) > .7 ? '#5a4a58' : aan && Math.hypot(x / 9, y / 4) < 1 ? '#7d4038' : '#3a2c44');
    for (const [x, y] of [[9, 17], [15, 15], [22, 15], [28, 17]]) steen(x, y);
    const blok = (x0, y0, x1, y1) => { lijn(p, x0, y0, x1, y1, HOUT[0], 2, 4); lijn(p, x0, y0, x1, y1, HOUT[2], 2, 3); lijn(p, x0, y0, x1, y1, HOUT[4], 2, 1); };
    blok(10, 21, 22, 15); blok(25, 21, 13, 15); p.rect(9, 21, 3, 4, HOUT[5]).rect(10, 22, 1, 2, HOUT[2]).rect(25, 21, 3, 4, HOUT[4]).rect(26, 22, 1, 2, HOUT[1]);
    if (aan) for (const [s, kleur] of [[1, '#e2553f'], [.76, '#f0823c'], [.52, '#f4c752'], [.28, '#fff6cf']]) for (let y = 0; y < 22 * s; y++) { const t = y / (22 * s), b = 8 * s * Math.pow(1 - t, .75) * (t < .25 ? .75 + t : 1), m = Math.sin(t * 4) * 2 * t; for (let x = Math.ceil(-b); x <= b; x++) p.set(Math.round(18 + x + m), 23 - y, kleur); }
    if (aan) for (const [x, h] of [[12, 9], [24, 11]]) for (let y = 0; y < h; y++) { const b = Math.round(2.4 * (1 - y / h)); p.rect(x - b, 22 - y, b * 2 + 1, 1, y < h * .5 ? '#f0823c' : '#e2553f'); if (y < h * .5) p.rect(x, 22 - y, 1, 1, '#f4c752'); }
    if (aan) p.rect(9, 8, 2, 3, '#f0823c').rect(26, 7, 2, 3, '#f4c752').rect(12, 5, 1, 2, '#f4c752');
    for (const [x, y] of [[6, 21], [30, 21], [9, 25], [15, 27], [22, 27], [28, 25]]) steen(x, y);
  });

  D.T.brughout = () => doe(66, 38, p => {
    // stapel brugplanken: elke plank eigen lengte, dwarslatjes ertussen
    const plank = (x, y, b, sd, dy = 0) => { for (let i = 0; i < b; i++) { const Y = y + Math.round(dy * i / b), rafel = i > b - 3 && R(i, sd, 2) > .5 ? 1 : 0; p.rect(x + i, Y + rafel, 1, 4 - rafel, HOUT[R(i >> 2, sd) > .7 ? 3 : 4]).rect(x + i, Y + rafel, 1, 1, HOUT[5]).rect(x + i, Y + 4, 1, 3, HOUT[2]).rect(x + i, Y + 6, 1, 1, HOUT[0]); } p.rect(x, y, 1, 4, HOUT[5]).rect(x + 3, y + 2, 1, 1, '#5d6480').rect(x + b - 5, y + 2 + Math.round(dy), 1, 1, '#5d6480'); };
    for (const x of [6, 25]) p.rect(x, 32, 4, 4, HOUT[0]).rect(x, 32, 2, 4, HOUT[1]);
    plank(5, 21, 26, 1); plank(2, 26, 31, 2); p.rect(8, 20, 3, 6, HOUT[1]).rect(25, 20, 3, 6, HOUT[1]);
    plank(6, 14, 27, 3); plank(3, 18, 27, 4); plank(4, 12, 29, 5, -7);
    // kruiwagen: wiel links, bak, poot en handvatten rechts
    const kx = 4, ky = 2; lijn(p, 40 + kx, 28 + ky, 58 + kx, 21 + ky, HOUT[0], 2, 3); lijn(p, 40 + kx, 28 + ky, 58 + kx, 21 + ky, HOUT[4], 2, 1); p.rect(56 + kx, 20 + ky, 4, 3, '#a8434a');
    p.rect(51 + kx, 25 + ky, 3, 9, HOUT[1]).rect(51 + kx, 25 + ky, 1, 9, HOUT[3]);
    for (let y = 0; y < 11; y++) for (let x = Math.round(y * .5); x < 20 - y * .35; x++) p.set(35 + kx + x, 15 + ky + y, y % 5 === 4 ? '#34506e' : x < 2 + y * .5 ? '#a8d8e4' : x > 15 ? '#34506e' : '#4c8fb0');
    p.rect(35 + kx, 11 + ky, 20, 5, '#2b3a5c').rect(35 + kx, 11 + ky, 20, 1, '#a8d8e4').rect(35 + kx, 11 + ky, 1, 5, '#a8d8e4').rect(54 + kx, 11 + ky, 1, 5, '#4c8fb0').rect(35 + kx, 15 + ky, 20, 1, '#a8d8e4');
    for (let y = -5; y <= 5; y++) for (let x = -5; x <= 5; x++) { const r = Math.hypot(x, y); if (r <= 5.2) p.set(39 + kx + x, 28 + ky + y, r > 3.6 ? (x + y < -3 ? '#7e869b' : '#3d3752') : !x || !y ? HOUT[4] : HOUT[0]); }
  });
}
