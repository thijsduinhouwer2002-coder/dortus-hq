// Boerderijen: huis van Kaat, huis van Mina en oma Riek, schuur, molen, kippenhok, trog en kar.
{
  const BALK = '#7a4a3c', ROOD = ['#7c2f3d', '#a8434a', '#cb5f4f', '#e58a5e'], KGROEN = ['#2c5a55', '#3d7a68', '#5a9b7c', '#8cc096'], BLAUW = ['#2f3f5c', '#43587a', '#5f7a98', '#88a4b8'];
  const paars = (c, t) => D.mix(typeof c === 'string' ? K(c) : c, K('#6a4a6a'), t);
  const hout = (p, x, y, w, h, kl = BALK) => { p.rect(x, y, w, h, kl); const l = D.mix(K(kl), K('#ffd9a0'), .3); if (w > h) p.rect(x, y, w, 1, l); else p.rect(x, y, 1, h, l); };
  const lijn = (p, x0, y0, x1, y1, c, dik = 1) => { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)); for (let i = 0; i <= n; i++) p.rect(Math.round(x0 + (x1 - x0) * i / n), Math.round(y0 + (y1 - y0) * i / n), dik, 1, c); };
  // dakvlak dat naar voren helt, zelfde pannen als het gewone huis
  const pan = (p, X, Y, wL, wR, hh, sd, kap) => { const k = kap.map(K); for (let y = 0; y < hh; y++) { const t = y / hh, a = Math.round(wL(t)), b = Math.round(wR(t)), rij = y / 6 | 0, v = y % 6; for (let x = a; x < b; x++) { const u = x + (rij & 1) * 4 + 400, n = u / 8 | 0, z = u % 8, q = R(n, rij, sd); let c = q > .8 ? 3 : q > .25 ? 2 : 1; if (v === 5 || (v === 4 && (z === 0 || z === 7))) c = 0; else if (z === 0) c = Math.max(0, c - 1); else if (v === 0 && c < 3) c--; let kl = D.mix(k[c], [255, 236, 180], .16 * (1 - t)); kl = D.mix(kl, [50, 30, 90], .2 * Math.max(0, (x - a) / (b - a) - .55)); p.set(X + x, Y + y, kl); } } };
  const nok = (p, x0, x1, y, kap) => { for (let x = x0; x < x1; x++) { p.set(x, y - 2, kap[3]); p.set(x, y - 1, (x - x0) % 9 === 7 ? kap[0] : kap[2]); p.set(x, y, kap[1]); p.set(x, y + 1, kap[0]); } };
  const goot = (p, x0, x1, y, kap) => p.rect(x0, y, x1 - x0, 1, kap[1]).rect(x0, y + 1, x1 - x0, 1, BALK);
  // staande of liggende planken; kl = [naad, donker, midden, licht]
  const plank = (kl, x, y, staand, sd) => { const a = staand ? x : y, b = staand ? y : x, br = staand ? 6 : 5, n = Math.floor(a / br), u = a - n * br, stuk = Math.floor((b + R(n, 3, sd) * 40) / 34), kop = Math.floor(b + R(n, 3, sd) * 40) % 34 === 0; if (u === br - 1 || kop) return K(kl[0]); const q = R(n, stuk, sd); let c = K(kl[q > .7 ? 3 : q > .25 ? 2 : 1]); if (u === 0) c = D.mix(c, [255, 240, 200], .22); if (R(staand ? x : x >> 2, staand ? y >> 2 : y, sd + 5) > .93) c = D.mix(c, K(kl[0]), .4); return c; };
  const voet = (p, x0, y, w, sd) => { for (let j = 0; j < 7; j++) for (let x = 0; x < w; x++) { const r = j >> 2, v = (x + r * 5) % 10, b = (x + r * 5) / 10 | 0; p.set(x0 + x, y - 7 + j, (v === 0 || j % 4 === 3) ? '#4d4a63' : R(b, r, sd) > .5 ? '#8d8ea0' : j % 4 === 0 ? '#b1b2b8' : '#777a90'); } };
  const raam = (p, x, y, w, h, { tralie, bak = true, sd = 1, balk = BALK } = {}) => {
    p.rect(x - 2, y - 2, w + 4, h + 4, balk).rect(x - 2, y - 2, w + 4, 1, D.mix(K(balk), K('#ffd9a0'), .45));
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) p.set(x + i, y + j, (i + j) % 11 < 3 ? '#c8ecec' : j < 3 ? '#4d7c98' : '#76b4c4');
    if (tralie) { for (let i = 2; i < w; i += 3) p.rect(x + i, y, 1, h, '#3d3752'); p.rect(x, y + (h >> 1), w, 1, '#3d3752'); p.rect(x - 3, y + h + 2, w + 6, 2, '#8d8ea0').rect(x - 3, y + h + 2, w + 6, 1, '#c9c4c0'); return; }
    p.rect(x + (w >> 1), y, 1, h, balk).rect(x, y + (h >> 1), w, 1, balk);
    if (bak) { p.rect(x - 3, y + h + 1, w + 6, 4, '#8f5a42').rect(x - 3, y + h + 1, w + 6, 1, '#c48a5c'); for (let i = -3; i < w + 3; i++) { const q = R(i, x, sd); p.set(x + i, y + h, q > .3 ? '#4f9a50' : '#2f6c4c'); if (q > .45) p.set(x + i, y + h - 1, q > .8 ? '#ffe08a' : q > .62 ? '#f27a86' : '#6fb653'); } }
  };
  // boogdeur, y is de onderkant van de muur
  const deur = (p, c, y, kl, stoep = true) => {
    for (let j = -3; j < 26; j++) for (let x = -9; x <= 9; x++) { const r = Math.hypot(x, j - 6), bin = j > 5 ? Math.abs(x) <= 6 : r <= 6.6, bui = j > 5 ? Math.abs(x) <= 8 : r <= 8.8, n = (x + 6) % 4 === 0; if (bin) p.set(c + x, y - 26 + j, D.mix(K(kl), n ? [20, 16, 40] : [255, 240, 200], n ? .35 : x < -3 ? .2 : .04)); else if (bui) p.set(c + x, y - 26 + j, x < 0 ? '#b9b3ae' : '#8a8594'); }
    p.rect(c + 3, y - 12, 2, 2, '#ffd66e'); if (stoep) p.rect(c - 10, y - 1, 21, 4, '#a7a4ab').rect(c - 10, y - 1, 21, 1, '#d6d2c8').rect(c - 10, y + 2, 21, 1, '#6d6a82');
  };
  const schoorsteen = (p, c, y, h = 24) => { for (let j = 0; j < h; j++) for (let x = 0; x < 11; x++) { const r = j >> 2; p.set(c + x, y + j, j < 3 ? (j ? '#8a8594' : '#c9c4c0') : (j % 4 === 3 || (x + (r & 1) * 3) % 6 === 0) ? '#59384a' : x > 7 ? '#7d4850' : R(x / 6 | 0, r, 5) > .5 ? '#b36e60' : '#9c5a56'); } p.rect(c + 2, y, 7, 1, '#2a2038'); };
  // schuin vlak: hoekpunt o, zijden a en b; f(s, t, x, y) geeft de kleur, s en t lopen van 0 tot 1
  const vlak = (p, o, a, b, f) => { const d = a[0] * b[1] - a[1] * b[0], X = [0, a[0], b[0], a[0] + b[0]], Y = [0, a[1], b[1], a[1] + b[1]]; for (let y = Math.floor(o[1] + Math.min(...Y)); y <= o[1] + Math.max(...Y); y++) for (let x = Math.floor(o[0] + Math.min(...X)); x <= o[0] + Math.max(...X); x++) { const u = x + .5 - o[0], v = y + .5 - o[1], s = (u * b[1] - v * b[0]) / d, t = (a[0] * v - a[1] * u) / d; if (s >= 0 && s < 1 && t >= 0 && t < 1) { const q = f(s, t, x, y); if (q) p.set(x, y, q); } } };
  const pleister = (x, y, sd) => R((x + y) >> 2, y >> 1, sd) > .82 ? K('#cdb08c') : K('#ead2a6');
  const halm = (p, x0, y0, w, h, sd, f = () => true) => { for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (f(x, y)) { const q = R(x + (y >> 1), y, sd) * .75 + (1 - y / h) * .3; p.set(x0 + x, y0 + y, q > .82 ? '#ffe58a' : q > .5 ? '#f4c752' : q > .22 ? '#e2a23c' : '#c47a30'); } };
  const bloem = (p, x, y, kl) => { p.rect(x - 1, y, 3, 1, kl).rect(x, y - 1, 1, 3, kl).set(x, y, '#ffe58a'); };
  const pot = (p, x, y, kl, sd) => { p.schaduwbol(x + 5, y - 13, 6.5, 5.5, GROEN.slice(1), sd, .25); for (const [a, b] of [[1, -14], [5, -17], [9, -14], [4, -11], [8, -10]]) bloem(p, x + a, y + b, kl); p.rect(x + 1, y - 8, 9, 7, '#b36e60').rect(x + 1, y - 8, 2, 7, '#e58a5e').rect(x + 8, y - 8, 2, 7, '#7d4850').rect(x + 2, y - 1, 7, 1, '#7d4850').rect(x, y - 9, 11, 2, '#cb5f4f').rect(x, y - 9, 11, 1, '#e8a07c'); };

  // Boerderij van Kaat: lang en laag, wonen links, stal rechts
  D.T.kaathuis = () => {
    const w = 120, muur = 37, dak = 40, M = 12, y0 = 20, yM = y0 + dak, yB = yM + muur, p = new D.Doek(w + M * 2, yB + 7), S = 70, sc = M + 97, lichten = [], kl = ['#54313a', '#7d4c40', '#8f5a42', '#a86f4a'];
    for (let y = 0; y < muur; y++) for (let x = 0; x < w; x++) { let q = x < S ? pleister(x, y, 3) : plank(kl, x, y, true, 6); if (y < 12) q = paars(q, y < 9 ? .55 : .3); if (x > w - 7) q = paars(q, .22); p.set(M + x, yM + y, q); }
    // dak met afgeschuinde koppen
    const af = t => t < .45 ? 20 - t / .45 * 19 : 1 - (t - .45) / .55 * 9;
    pan(p, M, y0, af, t => w - af(t), dak + 5, 11, KGROEN); nok(p, M + 19, M + w - 19, y0, KGROEN); goot(p, M - 8, M + w + 8, yM + 5, KGROEN);
    for (let y = 0; y < 18; y++) for (const s of [0, 1]) { const a = Math.round(af(y / (dak + 5))), X = s ? M + w - a - 2 : M + a; p.rect(X, y0 + y, 2, 1, KGROEN[s ? 0 : 3]); }
    hout(p, M, yM + 7, 4, muur - 7); hout(p, M + S - 2, yM + 7, 4, muur - 7); hout(p, M + w - 4, yM + 7, 4, muur - 7); voet(p, M, yB, w, 8);
    raam(p, M + 11, yB - 26, 13, 13, { sd: 3 }); raam(p, M + 50, yB - 26, 13, 13, { sd: 8 }); deur(p, M + 37, yB, '#a8434a'); lichten.push([17 - 60, -20], [56 - 60, -20]);
    // dakkapel boven het woondeel
    const kx = M + 37, ky = y0 + 13; p.rect(kx - 11, ky + 4, 23, 17, '#ead2a6').rect(kx - 11, ky + 4, 23, 3, '#9a7f86'); hout(p, kx - 12, ky + 4, 2, 18); hout(p, kx + 11, ky + 4, 2, 18); raam(p, kx - 6, ky + 8, 13, 9, { sd: 5 }); lichten.push([37 - 60, ky + 13 - yB]);
    for (let y = 0; y < 13; y++) { const b = 11 + y * 5 / 11 | 0; p.rect(kx - b, ky - 7 + y, b * 2 + 1, 1, '#24474a'); } pan(p, kx, ky - 6, t => -10 - t * 5, t => 11 + t * 5, 11, 4, KGROEN); for (let y = 0; y < 10; y++) for (let x = -14; x <= 14; x++) if (Math.abs(x) < 10 + y * .45 && (y + 1) % 6) p.set(kx + x, ky - 6 + y, D.mix(p.get(kx + x, ky - 6 + y), K('#d8e6a8'), .2)); p.rect(kx - 10, ky - 7, 21, 1, KGROEN[3]); goot(p, kx - 15, kx + 16, ky + 5, KGROEN);
    // staldeur: bovenluik open, onderdeur dicht, koe kijkt eroverheen
    const T = yB - 27; p.rect(sc - 14, T - 3, 29, 30, '#54313a').rect(sc - 14, T - 3, 29, 2, '#c08a58').rect(sc - 14, T - 3, 2, 30, '#c08a58').rect(sc - 12, T - 1, 25, 28, '#2a2038'); halm(p, sc - 12, T + 7, 25, 5, 4, (x, y) => R(x, 0, 8) * 5 < y + 1);
    for (let y = 0; y < 15; y++) for (let x = -12; x <= 12; x++) { const n = (x + 12) % 5 === 4; p.set(sc + x, yB - 15 + y, D.mix(K('#5a9b7c'), n ? [20, 16, 40] : [255, 240, 200], n ? .35 : x < -4 ? .18 : .04)); }
    p.rect(sc - 13, yB - 16, 27, 3, '#e0ac74').rect(sc - 13, yB - 16, 27, 1, '#f3cc92').rect(sc - 12, yB - 3, 25, 2, '#2c5a55'); lijn(p, sc - 12, yB - 5, sc + 10, yB - 12, '#e0ac74', 3); p.rect(sc - 12, yB - 1, 25, 1, '#4d4a63');
    p.rect(sc - 6, yB - 13, 10, 2, '#2c5a55');
    p.tekst(sc - 10, T - 1, ['...hh.........hh...', '...hhh.......hhh...', '....hhwwwwbbbhh....', '.bbb.wwwwwbbbb.bbb.', 'bbpbbwwwwwbbbbbbpbb', '.bbbbwkwwwbbkbbbbb.', '....wwkwwwbbkbb....', '.....wwwwwbbbb.....', '.....wwwwwwbbd.....', '.....wppppppqd.....', '....pppppppppqq....', '....ppnppppnpqq....', '....pppppppppqq....', '.....qqqqqqqqq.....'], { h: '#f3cc92', w: '#fff8ec', b: '#855340', d: '#6b4038', p: '#f6b0bb', q: '#c4638f', n: '#6d3563', k: '#2a2038' });
    // drempel, melkbus en hoefijzer
    p.tekst(M + 73, yB - 25, ['.iiiii.', 'iiiiiii', 'ii...ii', 'ii...ii', 'ii...ii', '.i...i.'], { i: '#c9d0cc' });
    p.tekst(M + 71, yB - 11, ['...aaaa...', '..abbbbc..', '...bbbc...', '..abbbbc..', '.abbbbbbc.', '.dddddddd.', '.abbbbbbc.', '.abbbbbbc.', '.abbbbbbc.', '.abbbbbbc.', '.dddddddd.', '..cccccc..'], { a: '#c9d0cc', b: '#a3abb5', c: '#5d6480', d: '#7e869b' });
    p.rect(sc - 15, yB, 31, 3, '#a7a4ab').rect(sc - 15, yB, 31, 1, '#d6d2c8').rect(sc - 15, yB + 2, 31, 1, '#6d6a82');
    // klimop links, van de grond tot over de goot
    for (let i = 0; i < 95; i++) { const a = R(i, 31, 16), b = R(i * 7 + 2, 55, 27), X = M - 5 + (a * a * 14 | 0), Y = yM - 9 + b * (muur + 7) | 0; if (X < M - 1 && Y > yM + 6) continue; p.rect(X, Y, 3, 2, GROEN[1 + (a * 3 | 0)]); p.set(X, Y, GROEN[R(i, 1, 9) > .5 ? 5 : 4]); }
    // weerhaan op de nok
    const hx = M + 88; p.rect(hx, 13, 1, 7, '#3d3752').rect(hx - 4, 15, 9, 1, '#5d6480'); p.tekst(hx - 6, 3, ['..r.........', '.rrr......gg', 'yggg.....ggg', '..ggg...gggg', '..gggggggggg', '...gggggggg.', '...ddddddd..', '....ddddd...', '......d.....', '......d.....'], { r: '#e2553f', y: '#ffe58a', g: '#f4c752', d: '#c47a30' });
    schoorsteen(p, M + 57, 6, 24); p.rand();
    return { c: p.klaar(), ox: M + 60, oy: yB, w, lichten, rook: [57 + 5 - 60, 6 - yB], deur: 37 - 60 };
  };

  // Huisje van Mina en oma Riek: de dakrand golft omhoog boven de deur. Ankerpunt is de voorrand van de stoep.
  D.T.minahuis = () => {
    const w = 92, muur = 37, dak = 46, M = 12, y0 = 16, yM = y0 + dak, yB = yM + muur, vl = 9, yV = yB + vl + 4, p = new D.Doek(w + M * 2, yV + 5), dx = 38, KAP = ['#6d3563', '#96477a', '#bd648f', '#e08fa8'], k = KAP.map(K), lichten = [], wit = '#f7ecd4';
    const golf = x => { const d = Math.abs(x - dx) / 21; return d >= 1 ? 0 : 12 * (.5 + .5 * Math.cos(d * Math.PI)); };
    for (let y = -10; y < muur; y++) for (let x = 0; x < w; x++) { let q = D.mix(pleister(x, y + 40, 5), K('#fff8ec'), .3); const r = y + golf(x); if (r < 13) q = paars(q, r < 10 ? .5 : .28); if (x > w - 7) q = paars(q, .2); p.set(M + x, yM + y, q); }
    hout(p, M, yM + 7, 4, muur - 7); hout(p, M + w - 4, yM + 7, 4, muur - 7); voet(p, M, yB, w, 5);
    // dak: rijen pannen volgen de golf
    for (let y = 0; y < dak + 5; y++) { const t = y / (dak + 5), uit = 9 - 9 * t - 9 * t * t * t; for (let x = Math.round(uit); x < Math.round(w - uit); x++) { const r = y + golf(x) * t * t, g = golf(x); if (y > dak + 4 - g) { continue; } const yy = Math.min(r, dak + 4), rij = yy / 6 | 0, v = Math.floor(yy) % 6, u = x + (rij & 1) * 4 + 400, n = u >> 3, z = u % 8, q = R(n, rij, 6); let c = q > .8 ? 3 : q > .25 ? 2 : 1; if (v === 5 || (v === 4 && (z === 0 || z === 7))) c = 0; else if (z === 0) c = Math.max(0, c - 1); else if (v === 0 && c < 3) c--; let kl = D.mix(k[c], [255, 236, 180], .16 * (1 - t)); kl = D.mix(kl, [50, 30, 90], .2 * Math.max(0, x / w - .55)); p.set(M + x, y0 + y, kl); } }
    nok(p, M + 9, M + w - 9, y0, KAP); for (let x = -9; x < w + 9; x++) { const Y = yM + 5 - Math.round(golf(x)); p.rect(M + x, Y, 1, 2, wit).rect(M + x, Y + 2, 1, 1, '#a98a94'); }
    // dakkapel rechts met puntdakje
    const kx = M + 70, ky = y0 + 9; for (let y = 0; y < 27; y++) for (let x = -10; x <= 10; x++) if (y >= Math.abs(x)) p.set(kx + x, ky + y, y - Math.abs(x) < 6 ? '#b99aa0' : '#f5e2bf'); raam(p, kx - 5, ky + 11, 11, 10, { sd: 12 }); lichten.push([70 - 46, ky + 16 - yV]);
    for (let i = 0; i <= 14; i++) for (let d = 0; d < 6; d++) for (const s of [-1, 1]) p.set(kx + s * i, ky - 5 + i + d, d === 5 ? wit : KAP[d < 1 ? 3 : i % 6 === 5 ? 0 : s < 0 ? 2 : 1]);
    // stoep van tegels
    for (let y = 0; y < vl; y++) for (let x = -3; x < w + 3; x++) { const r = y / 4 | 0, u = (x + 30 + r * 7) % 14; p.set(M + x, yB + y, u === 0 || y % 4 === 3 ? '#8a8594' : y < 2 ? '#a99fae' : R((x + 30 + r * 7) / 14 | 0, r, 3) > .5 ? '#d6d2c8' : '#c9c4c0'); }
    p.rect(M - 3, yB + vl, w + 6, 4, '#777a90').rect(M - 3, yB + vl, w + 6, 1, '#dedcd2').rect(M - 3, yB + vl + 3, w + 6, 1, '#4d4a63');
    raam(p, M + 9, yB - 25, 14, 13, { sd: 2 }); lichten.push([16 - 46, yB - 18 - yV]); deur(p, M + dx, yB, '#5a9b7c', false); p.rect(M + dx - 8, yB, 17, 2, '#a86f4a').rect(M + dx - 8, yB, 17, 1, '#e0ac74');
    // klimroos in een boog om de deur
    for (let i = 0; i < 70; i++) { const h = i / 69 * Math.PI, st = i % 2 * 2, X = M + dx - Math.round(Math.cos(h) * (10 + st)), Y = yB - 22 - Math.round(Math.sin(h) * (9 + st)); p.rect(X - 1, Y, 3, 2, GROEN[2 + (R(i, 2, 2) * 2 | 0)]); p.set(X - 1, Y, GROEN[4]); }
    for (let y = 0; y < 22; y++) for (const s of [-1, 1]) { const X = M + dx + s * 10; p.rect(X - 1 + (R(y, s, 4) > .5 ? 1 : 0), yB - 1 - y, 2, 1, GROEN[y % 3 ? 2 : 4]); }
    for (const [x, y] of [[-10, -8], [-11, -17], [-10, -26], [-5, -32], [1, -33], [7, -31], [11, -25], [10, -15], [11, -6]]) bloem(p, M + dx + x, yB + y, '#f27a86');
    // schommelstoel, opzij gezien, met breiwerk op de zitting
    const sx = M + 51, sy = yB - 22, wip = (ox, oy, kl) => { for (let x = -2; x <= 19; x++) p.rect(sx + x + ox, sy + 27 + oy - Math.round(((x - 8) / 10.5) ** 2 * 4.6), 1, 2, kl); };
    wip(4, -4, '#6b4038'); p.rect(sx + 7, sy + 12, 2, 10, '#6b4038').rect(sx + 18, sy + 12, 2, 9, '#54313a');
    for (let y = 0; y < 17; y++) { const X = sx + 16 - Math.round(y * .26); for (let x = 0; x < 9; x++) p.set(X + x, sy - 3 + y, y < 1 ? '#f3cc92' : y < 3 ? '#e0ac74' : y === 3 ? '#a86f4a' : x < 2 ? '#e0ac74' : x > 6 ? '#855340' : x === 4 ? '#c08a58' : '#6b4038'); }
    vlak(p, [sx + 1, sy + 17], [13, 0], [5, -5], () => K('#e0ac74')); p.rect(sx + 1, sy + 17, 14, 2, '#a86f4a').rect(sx + 2, sy + 19, 2, 8, '#c08a58').rect(sx + 12, sy + 19, 2, 8, '#a86f4a'); wip(0, 0, '#a86f4a');
    p.rect(sx, sy + 9, 13, 2, '#c08a58').rect(sx, sy + 9, 13, 1, '#f3cc92').rect(sx + 1, sy + 11, 2, 7, '#a86f4a');
    // breiwerk: roze lap over de zitting, twee pennen, bol wol op de stoep
    p.tekst(sx + 3, sy + 11, ['n.......n.', '.nn...nn..', '.rrnnnrrr.', '.rprprprr.', '.prprprpr.', '.rprprprp.', '.prprprpr.', '.rprprprp.', '.p.p.p.p..'], { r: '#e487a4', p: '#c4638f', n: '#5d6480' });
    p.tekst(sx - 5, yB + 2, ['.lll..', 'lllmm.', 'lmlmmd', 'mlmmdd', 'mmmdd.', '.ddd..'], { l: '#f6b0bb', m: '#e487a4', d: '#96477a' }); lijn(p, sx - 1, yB + 7, sx + 5, yB + 7, '#e487a4');
    // bloembak op de stoep onder het raam en een hangmand
    p.rect(M + 1, yB + 2, 26, 6, '#a86f4a').rect(M + 1, yB + 2, 26, 1, '#e0ac74').rect(M + 1, yB + 7, 26, 1, '#6b4038').rect(M + 25, yB + 3, 2, 4, '#7d4c40'); for (let i = 0; i < 26; i++) { const h = 2 + R(i, 7, 7) * 3 | 0; p.rect(M + 1 + i, yB + 2 - h, 1, h, GROEN[2 + (R(i, 8, 8) * 3 | 0)]); } for (let i = 0; i < 5; i++) bloem(p, M + 4 + i * 5, yB - 2 + (i & 1), ['#f4c752', '#ffd9d3', '#e2553f'][i % 3]);
    p.rect(M + 82, yM + 8, 1, 5, '#3b2a3e'); p.schaduwbol(M + 82, yM + 15, 5.5, 4, GROEN.slice(1), 5, .2); p.rect(M + 78, yM + 17, 9, 2, '#a86f4a').rect(M + 79, yM + 19, 7, 1, '#6b4038'); for (const [x, y] of [[-3, 14], [1, 12], [4, 15]]) bloem(p, M + 82 + x, yM + y, '#f6b0bb');
    // stoeprand vol potten
    pot(p, M + 78, yB + 7, '#ffd9d3', 4); schoorsteen(p, M + 16, 3, 24); p.rand();
    return { c: p.klaar(), ox: M + 46, oy: yV, w, lichten, rook: [16 + 5 - 46, 3 - yV], deur: dx - 46 };
  };

  // Rode schuur: puntgevel naar voren met geknikt dak
  D.T.schuur = () => {
    const w = 120, hw = 60, M = 11, muur = 42, diep = 24, kn = 36, h1 = 19, h2 = 27, th = h1 + h2, y0 = 6, ty = y0 + diep, yM = ty + th, yB = yM + muur, c = M + hw, p = new D.Doek(w + M * 2, yB + 7), lichten = [];
    const kl = ['#7c2f3d', '#a8434a', '#b84c48', '#cb5f4f'], wit = '#f7ecd4', k = BLAUW.map(K);
    const f = X => X < kn ? X * h1 / kn : h1 + (X - kn) * h2 / (hw - kn);
    for (let y = -th; y < muur; y++) for (let x = -hw; x < hw; x++) { const r = y + th - f(Math.abs(x)); if (r < 0) continue; let q = plank(kl, x + hw, y + 60, true, 7); if (r < 13 && y < 8) q = paars(q, .42); if (x > hw - 8) q = paars(q, .2); p.set(c + x, yM + y, q); }
    // twee dakdelen aan elke kant, leien lopen naar achteren
    for (const s of [-1, 1]) for (let X = 0; X <= hw + 5; X++) { const Y1 = Math.round(f(X)), Y0 = X ? Math.round(f(X - 1)) : Y1; for (let v = diep + 4; v >= 0; v--) { const st = X >= kn, br = st ? 4 : 6, u = st ? (X - kn) % 4 : X % 6, rij = st ? 6 + ((X - kn) >> 2) : X / 6 | 0, z0 = v + (rij & 1) * 4, z = z0 % 8, q = R(z0 >> 3, rij, s + 9); let t = q > .8 ? 3 : q > .25 ? 2 : 1; if (u === br - 1 || z === 7) t = 0; let kk = k[t]; kk = s < 0 ? D.mix(kk, [255, 236, 180], st ? .06 : .18) : D.mix(kk, [50, 30, 90], st ? .4 : .2); if (X < 2) kk = k[v % 9 === 0 ? 0 : 3]; if (X === hw + 5) kk = k[0]; for (let Y = Math.min(Y0 + (Y1 > Y0 ? 1 : 0), Y1); Y <= Y1; Y++) p.set(c + s * X, ty + Y + 4 - v, kk); } }
    // witte windveer
    for (const s of [-1, 1]) for (let X = 0; X <= hw + 5; X++) { const Y1 = Math.round(f(X)), Y0 = X ? Math.round(f(X - 1)) : Y1, n = Y1 - Y0; p.rect(c + s * X, ty + Y0 + 3, 1, 3 + n, wit).rect(c + s * X, ty + Y1 + 6, 1, 1, '#a98a94'); }
    const bies = (x, y, W, H) => { p.rect(x, y, W, H, wit); if (W > H) p.rect(x, y + H - 1, W, 1, '#c9b3a8'); else p.rect(x + W - 1, y, 1, H, '#c9b3a8'); };
    bies(M, yM + 7, 4, muur - 7); bies(M + w - 4, yM + 7, 4, muur - 7); bies(M + 4, yM - 3, w - 8, 3); voet(p, M, yB, w, 3);
    // hooiluik
    const lx = c - 13, ly = ty + 23, lh = 18; bies(lx - 3, ly - 3, 33, lh + 6); p.rect(lx, ly, 27, lh, '#2a2038'); halm(p, lx, ly + 7, 27, lh - 7, 3, (x, y) => y > 6 * ((x - 13) / 13) ** 2 + R(x, 1, 2) * 2 - 1);
    for (let i = 0; i < 14; i++) { const x = lx + 1 + i * 1.9 | 0; p.rect(x, ly + lh, 1, 2 + (R(i, 4, 4) * 5 | 0), i % 3 ? '#e2a23c' : '#ffe58a'); }
    for (const s of [-1, 1]) for (let y = 0; y < lh; y++) for (let x = 0; x < 11; x++) { const X = s < 0 ? lx - 15 + x : lx + 31 + x, e = x === 0 || x === 10 || y === 0 || y === lh - 1 || Math.abs(x - y * 10 / (lh - 1)) < 1; p.set(X, ly + y, e ? wit : x % 4 === 2 ? '#7c2f3d' : s < 0 ? '#cb5f4f' : '#a8434a'); }
    p.schaduwbol(c + .5, ty + 14, 4.6, 4.6, [K(wit)]).schaduwbol(c + .5, ty + 14, 3, 3, [K('#2a2038')]).rect(c, ty + 11, 1, 7, wit).rect(c - 3, ty + 14, 7, 1, wit);
    // dubbele deur met kruisen
    const dh = 35; bies(c - 24, yB - dh - 3, 49, dh + 3); for (const s of [0, 1]) { const X = s ? c + 1 : c - 21, W = 21; for (let y = 0; y < dh; y++) for (let x = 0; x < W; x++) { const g = x < 2 || x >= W - 2 || y < 2 || y >= dh - 2, a = x * (dh - 1) / (W - 1), kr = Math.abs(y - a) < 1.9 || Math.abs(y - (dh - 1 - a)) < 1.9; p.set(X + x, yB - dh + y, g || kr ? wit : x % 5 === 1 ? '#7c2f3d' : s ? '#a8434a' : '#b84c48'); } } p.rect(c, yB - dh, 1, dh, '#54313a'); p.rect(c - 5, yB - 19, 3, 5, '#3d3752').rect(c + 3, yB - 19, 3, 5, '#3d3752').rect(c - 5, yB - 19, 3, 1, '#a3abb5').rect(c + 3, yB - 19, 3, 1, '#a3abb5');
    p.rect(c - 26, yB - 1, 53, 5, '#a7a4ab').rect(c - 26, yB - 1, 53, 1, '#d6d2c8').rect(c - 26, yB + 3, 53, 1, '#6d6a82');
    for (const x of [-46, 34]) { raam(p, c + x, yB - 28, 13, 13, { bak: false, balk: wit }); p.rect(c + x - 3, yB - 13, 19, 2, wit).rect(c + x - 3, yB - 11, 19, 1, '#7c2f3d'); lichten.push([x + 6, -22]); }
    p.rand(); return { c: p.klaar(), ox: c, oy: yB, w, lichten, rook: null, deur: 0 };
  };

  // Molen van Teun: achtkantige romp op stenen voet. stand 0 t/m 3, elk 22,5 graden verder.
  D.T.molen = (stand = 0) => {
    const W = 138, c = 69, ay = 65, L = 61, yB = 160, vt = 124, kt = 52, p = new D.Doek(W, yB + 7), lichten = [];
    const half = y => y >= vt ? 29 + (y - vt) / (yB - vt) * 3 : 16 + (y - kt) / (vt - kt) * 11;
    for (let y = kt; y < yB; y++) { const h = half(y), st = y >= vt; for (let x = -Math.ceil(h); x <= h; x++) { const a = x / h, zij = Math.max(0, Math.abs(a) - .5) * 2, r = y + zij * 5; if (Math.abs(a) > 1 || r > yB) continue; let q;
      if (st) { const j = Math.floor(r - vt), rij = j / 5 | 0, u = Math.floor(x + rij * 5 + 100), n = u / 10 | 0; q = K(u % 10 === 0 || j % 5 === 4 ? '#5d5875' : R(n, rij, 4) > .6 ? '#b1b2b8' : R(n, rij, 4) > .25 ? '#9294a4' : '#8d8ea0'); if (j % 5 === 0 && u % 10) q = D.mix(q, K('#fff8ec'), .3); }
      else { const v = Math.floor(r) % 6; q = K(v === 5 ? '#cdb08c' : v === 0 ? '#fff8ec' : R(Math.floor(x + 90) / 9 | 0, r / 6 | 0, 2) > .75 ? '#ead2a6' : '#f7ecd4'); }
      if (a < -.5) q = D.mix(q, [255, 240, 200], .22); if (a > .5) q = paars(q, .38); if (Math.abs(Math.abs(a) - .5) < .6 / h) q = D.mix(q, K('#855340'), st ? .15 : .35); if (y < kt + 11) q = paars(q, .4); p.set(c + x, y, q); } }
    // houten rand tussen steen en romp
    for (let x = -31; x <= 31; x++) { const z = Math.max(0, Math.abs(x / 31) - .5) * 2 * 5, Y = Math.round(vt - z - 2); p.set(c + x, Y, '#f3cc92'); p.rect(c + x, Y + 1, 1, 2, x > 15 ? '#855340' : '#c08a58').set(c + x, Y + 3, '#54313a'); const q = p.get(c + x, Y + 4); if (q) p.set(c + x, Y + 4, paars(q, .5)); }
    // kap: ronde muts met leien
    const kap = ['#7c2f3d', '#a8434a', '#cb5f4f', '#e58a5e'].map(K); for (let y = 0; y < 30; y++) { const h = 22 * Math.pow(1 - ((29 - y) / 30) ** 2.2, .55); for (let x = -Math.floor(h); x <= h; x++) { const a = x / 22, r = y + 3 * a * a, rij = Math.floor(r / 5), v = Math.floor(r) % 5, u = Math.floor(x + (rij & 1) * 3 + 60), z = u % 7, q = R(u / 7 | 0, rij, 3); let t = v === 4 || (z === 0 && v === 3) ? 0 : z === 0 ? 1 : q > .75 ? 3 : q > .25 ? 2 : 1; let kk = kap[t]; kk = a < -.2 ? D.mix(kk, [255, 236, 180], .18) : a > .35 ? D.mix(kk, [50, 30, 90], .32) : kk; p.set(c + x, 30 + y, kk); } } p.rect(c - 23, 59, 47, 2, '#c08a58').rect(c - 23, 59, 47, 1, '#f3cc92').rect(c - 22, 61, 45, 2, '#6b4038');
    raam(p, c - 5, 96, 11, 12, { sd: 6 }); lichten.push([0, 102 - yB]); deur(p, c, yB, '#3f6d78');
    for (const x of [-22, 17]) { p.rect(c + x - 1, yB - 24, 8, 11, '#6b4038').rect(c + x, yB - 23, 6, 9, '#76b4c4').rect(c + x, yB - 23, 6, 2, '#4d7c98').rect(c + x + 3, yB - 23, 1, 9, '#6b4038').rect(c + x - 2, yB - 13, 10, 2, '#c9c4c0'); lichten.push([x + 3, -19]); }
    // wieken: roede, latten en doek, op een eigen laag zodat ze een donkere rand krijgen
    const GAT = [1, 2, 3], q = new D.Doek(W, yB + 7), g = stand * Math.PI / 8;
    for (let i = 0; i < 4; i++) { const h = g + i * Math.PI / 2, ux = Math.sin(h), uy = -Math.cos(h), vx = Math.cos(h), vy = Math.sin(h); for (let y = 0; y < yB; y++) for (let x = 0; x < W; x++) { const X = x - c, Y = y - ay, u = X * ux + Y * uy, v = X * vx + Y * vy; if (u < 0 || u > L + .3) continue; let kl;
      if (Math.abs(v) <= 1.5) kl = v < -.5 && i !== 1 ? '#c08a58' : u > L - 1 ? '#6b4038' : '#855340';
      else if (u > 14 && v > 1.5 && v < 14.6) { const m = (u - 14) % 9; kl = v > 13.2 || m < 1.3 || u > L - 1 ? '#a86f4a' : v < 8.4 ? (m > 7.4 || v < 2.6 ? '#dccbb8' : '#fff8ec') : GAT; }
      else if (u > 14 && v < -1.5 && v > -3.6) kl = v < -2.6 ? '#e0ac74' : '#c08a58';
      if (kl) q.set(x, y, kl); } }
    // slagschaduw op romp en kap
    for (let y = 0; y < yB - 4; y++) for (let x = 0; x < W - 3; x++) if (q.get(x, y) && q.get(x, y)[0] !== 1) { const o = p.get(x + 3, y + 4); if (o) p.set(x + 3, y + 4, paars(o, .38)); }
    q.rand(.3); for (let y = 0; y < yB + 7; y++) for (let x = 0; x < W; x++) { const o = q.get(x, y); if (o && o[0] !== 1) p.set(x, y, o); }
    // as met ijzeren kop
    p.schaduwbol(c, ay, 6.6, 6.6, ['#2a2038']); p.schaduwbol(c, ay, 5.4, 5.4, ['#3d3752', '#5d6480', '#7e869b', '#a3abb5', '#c9d0cc'].map(K)); p.rect(c - 1, ay - 1, 3, 3, '#3d3752');
    p.rand(); return { c: p.klaar(), ox: c, oy: yB, w: 64, lichten, rook: null, deur: 0 };
  };

  // Kippenhok op pootjes: voorgevel links, zijkant met nestkast rechts
  D.T.hoenderhok = () => doe(62, 52, p => {
    const kl = ['#855340', '#c08a58', '#cf9a64', '#e0ac74'], zk = ['#54313a', '#7d4c40', '#8f5a42', '#a86f4a'], dak = ['#7c2f3d', '#a8434a', '#cb5f4f', '#e58a5e'];
    const x0 = 6, x1 = 30, yo = 40, yt = 24, c = 18, dz = [22, -8];
    // poten: achter eerst
    p.rect(x0 + 21, 32, 3, 10, '#54313a');
    for (let x = x0 + 3; x < x1 + 14; x++) for (let y = 40; y < 43; y++) if (!p.get(x, y) && y < 42) p.set(x, y, '#3a2c48');
    p.rect(x0, 38, 3, 12, '#a86f4a').rect(x0, 38, 1, 12, '#e0ac74').rect(x1 - 3, 38, 3, 12, '#855340').rect(x1 - 3, 38, 1, 12, '#c08a58');
    // zijkant
    vlak(p, [x1, yt - 2], dz, [0, 18], (s, t) => K(zk[(t * 18 | 0) % 5 === 4 ? 0 : R(s * 3 | 0, t * 18 / 5 | 0, 3) > .6 ? 3 : 2]));
    // voorgevel met punt
    for (let y = 9; y < yo; y++) for (let x = x0; x < x1; x++) { if (y < yt && y - 9 < Math.abs(x + .5 - c) * 1.2) continue; let q = K(kl[(x - x0) % 5 === 4 ? 0 : R((x - x0) / 5 | 0, 1, 2) > .5 ? 3 : 2]); if (y - 9 - Math.abs(x + .5 - c) * 1.2 < 5) q = paars(q, .4); p.set(x, y, q); }
    p.rect(x0, yo - 2, x1 - x0, 2, '#a86f4a').rect(x0, yo - 2, x1 - x0, 1, '#f3cc92');
    // dak: rechtervlak, daarna de randplank
    vlak(p, [c, 6], dz, [16, 19], (s, t, x) => { const r = t * 18 | 0, v = r % 5, z = ((s * 17 | 0) + (r / 5 & 1) * 3) % 6; return K(dak[v === 4 || z === 5 ? 0 : R(s * 3 | 0, r / 5 | 0, 5) > .6 ? 3 : 2]); });
    for (let i = 0; i <= 15; i++) for (const s of [-1, 1]) { const Y = 5 + Math.round(i * 1.19); p.rect(c + s * i - (s < 0 ? 1 : 0), Y, 1, 4, s < 0 ? '#f7ecd4' : '#e8dcc8').set(c + s * i - (s < 0 ? 1 : 0), Y + 4, '#8f5a42'); }
    vlak(p, [c + 16, 24], dz, [0, 2], (s, t) => K(t < .5 ? '#f3cc92' : '#6b4038')); vlak(p, [c, 5], dz, [0, 2], (s, t) => K(t < .5 ? '#ffd0a0' : '#e58a5e'));
    // ingang met loopplank
    for (let y = -10; y < 0; y++) for (let x = -5; x < 5; x++) if (y > -6 || Math.hypot(x + .5, y + 5) < 5.4) p.set(c + x, yo - 2 + y, '#2a2038'); for (let y = -11; y < 0; y++) for (let x = -7; x < 7; x++) { const r = y > -6 ? Math.abs(x + .5) : Math.hypot(x + .5, y + 5); if (r >= 5.3 && r < 6.6) p.set(c + x, yo - 2 + y, '#f7ecd4'); }
    p.tekst(c - 4, yo - 12, ['..rr.r..', '..rrrr..', '..wwww..', '.wwwwww.', '.wkwwkw.', '.wwyyww.', '.wwyyww.', '.wwrrww.', 'wwwwwwww'], { r: '#e2553f', w: '#fff8ec', k: '#2a2038', y: '#f4c752' });
    for (let y = 0; y < 13; y++) { const b = 4 + y * .12 | 0; p.rect(c - b, yo - 3 + y, b * 2, 1, y % 4 === 1 ? '#6b4038' : y % 4 === 2 ? '#fff0c0' : '#e0ac74').set(c + b - 1, yo - 3 + y, '#a86f4a'); }
    // nestkast aan de zijkant: open klep, stro en eieren
    const nx = 37, ny = 28; p.rect(nx, ny, 22, 7, '#54313a').rect(nx + 1, ny - 4, 20, 4, '#c08a58').rect(nx + 1, ny - 4, 20, 1, '#f3cc92'); halm(p, nx + 1, ny + 2, 20, 5, 2); p.rect(nx + 1, ny + 1, 20, 1, '#c47a30');
    for (const x of [2, 9, 16]) p.rect(nx + x - 1, ny + 1, 6, 5, '#96532f').tekst(nx + x, ny + 1, ['.ww.', 'wwwe', 'wwwe', 'weee', '.ee.'], { w: '#fff8ec', e: '#e8c8a8' });
    p.rect(nx, ny + 6, 22, 8, '#c08a58').rect(nx, ny + 6, 22, 1, '#f3cc92').rect(nx, ny + 10, 22, 1, '#855340').rect(nx, ny + 13, 22, 1, '#6b4038').rect(nx + 20, ny + 7, 2, 7, '#855340').rect(nx + 1, ny + 14, 2, 6, '#6b4038').rect(nx + 19, ny + 14, 2, 6, '#54313a');
  });

  // Veetrog met water
  D.T.veetrog = () => doe(44, 20, p => {
    p.rect(5, 14, 4, 4, '#6b4038').rect(35, 14, 4, 4, '#54313a');
    for (let y = 0; y < 8; y++) p.rect(3, 8 + y, 38, 1, y === 0 ? '#f3cc92' : y === 4 ? '#6b4038' : y < 4 ? '#b67e54' : '#9a6648'); p.rect(2, 2, 40, 8, '#e0ac74').rect(2, 2, 40, 1, '#f3cc92').rect(2, 9, 40, 1, '#855340').rect(40, 3, 2, 7, '#a86f4a');
    p.rect(4, 4, 36, 4, '#4f9cb8').rect(4, 4, 36, 1, '#34628a').rect(8, 6, 8, 1, '#c8ecec').rect(22, 5, 5, 1, '#a8e4e4').rect(29, 7, 6, 1, '#a8e4e4');
    for (const x of [10, 31]) p.rect(x, 9, 3, 7, '#5d6480').rect(x, 9, 1, 7, '#a3abb5'); p.rect(38, 10, 3, 6, '#7d4c40');
  });

  // Boerenkar: grote wielen, bak vol pompoenen, disselboom rust op de grond
  D.T.akkerkar = () => doe(68, 46, p => {
    const wiel = (cx, cy, r, ver) => { for (let y = -r; y <= r; y++) for (let x = -r; x <= r; x++) { const d = Math.hypot(x, y), h = Math.atan2(y, x), sp = Math.abs(Math.sin(h * 4)) * d < 1.1; if (d > r + .2) continue; const kl = d > r - 1 ? '#5d6480' : d > r - 3.4 ? (x + y < 0 ? '#c08a58' : '#8f5a42') : d < 2.6 ? '#6b4038' : sp ? '#e0ac74' : null; if (kl) p.set(cx + x, cy + y, ver ? paars(kl, .5) : kl); } if (!ver) p.rect(cx - 1, cy - 1, 2, 2, '#f4c752'); };
    const pomp = (x, y, r, sd) => { const h = r * .82; p.schaduwbol(x, y, r + 1, h + 1, ['#7c3a34']); p.schaduwbol(x, y, r, h, ['#a8502f', '#c4602c', '#e07a34', '#f0923c', '#f4b252'].map(K), sd); for (const d of [-.5, .5]) for (let i = Math.ceil(-h); i <= h; i++) { const X = Math.round(x + d * r * Math.sqrt(Math.max(0, 1 - (i / h) ** 2))); if (Math.abs(i) < h - .5) p.set(X, y + i, '#c4602c'); } p.rect(x, Math.round(y - h) - 2, 2, 3, '#3a7f50').set(x, Math.round(y - h) - 2, '#aad75e'); };
    wiel(47, 29, 11, true);
    // bak: achterwand, lading, voorwand
    p.rect(23, 12, 40, 8, '#54313a').rect(23, 11, 40, 2, '#c08a58');
    [[30, 11, 6], [42, 10, 7], [54, 11, 6], [25, 16, 6], [37, 17, 6], [49, 17, 6]].forEach((a, i) => pomp(a[0], a[1], a[2], i));
    p.rect(17, 19, 44, 12, '#a86f4a').rect(17, 19, 44, 1, '#f3cc92').rect(17, 20, 44, 1, '#c98f5a').rect(17, 24, 44, 1, '#6b4038').rect(17, 28, 44, 3, '#7d4c40'); for (const x of [17, 58]) p.rect(x, 17, 3, 14, '#855340').rect(x, 17, 1, 14, '#e0ac74');
    lijn(p, 18, 29, 3, 42, '#c08a58', 2); lijn(p, 18, 30, 3, 43, '#6b4038', 2); p.rect(2, 41, 4, 3, '#5d6480');
    wiel(39, 32, 12, false);
  });
}

// Akker en erf: hekwerk met vier kanten, gewassen, dieren, hooi en tuinspul. Dieren kijken naar links.
{
  const T = D.T, tint = l => l.map(K);
  // Rond lijf: vier of meer tinten van donker naar licht, licht van linksboven. n groter dan 2 is hoekiger.
  const lijf = (p, cx, cy, rx, ry, t, n = 2.5, vlek) => { for (let y = Math.floor(cy - ry); y <= cy + ry; y++) for (let x = Math.floor(cx - rx); x <= cx + rx; x++) { const a = (x - cx) / rx, b = (y - cy) / ry; if (Math.abs(a) ** n + Math.abs(b) ** n > 1) continue; const l = -b * .62 - a * .3 + .5, q = vlek && vlek(x, y) || t; p.set(x, y, q[Math.max(0, Math.min(q.length - 1, Math.floor(l * q.length)))]); } };
  // Poot: licht links, donker rechts, met hoef.
  const poot = (p, x, y, b, h, c, hoef, hh = 2) => { p.rect(x, y, b, h, c[1]).rect(x, y, 1, h, c[2]).rect(x + b - 1, y, 1, h, c[0]); if (hoef) p.rect(x, y + h - hh, b, hh, hoef); };
  const oog = (p, x, y, h = 3) => { p.rect(x, y, 2, h, '#2a2038'); p.set(x, y, '#fff8ec'); };

  // ---- Hekwerk ----
  // Alles wordt in een keer op een doek getekend en daarna per eigenaar uit elkaar geknipt: zo passen de delen altijd naadloos.
  const KB = 8, PB = 4, PH = 15, HOOG = 18, OPEN = 30, DIEP = 4;   // kant breed, paal breed en hoog, poortpaal hoog, opening, diepte op de grond
  const verdeel = (a, b, stap, rond) => { const n = Math.max(1, rond((b - a) / stap)); return Array.from({ length: n + 1 }, (_, i) => Math.round(a + (b - a) * i / n)); };
  const vleugel = (f, w, h) => { const p = new D.Doek(w, h); f(p); return p.rand().klaar(); };
  T.hekwerk = (b, h, o = {}) => {
    const mx = 2, my = 18, w = b + 4, H = h + my + 2, p = new D.Doek(w, H), wie = new Int16Array(w * H).fill(-1), voeten = [], poort = o.poort;
    let nu = 0; const deel = v => { nu = voeten.push(v) - 1; };
    const zet = (x, y, c) => { p.set(x + mx, y + my, c); wie[(y + my) * w + x + mx] = nu; };
    const vak = (x, y, W, HH, c) => { for (let j = 0; j < HH; j++) for (let i = 0; i < W; i++) zet(x + i, y + j, c); };
    // paal: v is de y waar hij de grond raakt
    const paal = (x, v, hoog = PH) => { const t = v - hoog; vak(x, t, PB, hoog, '#b67e54'); vak(x, t, 1, hoog, '#e8b87e'); vak(x + 3, t, 1, hoog, '#7d4c40'); vak(x, t, PB, hoog > PH ? 2 : 1, '#f3cc92'); if (hoog > PH) vak(x, t + 2, PB, 1, '#7d4c40'); };
    const plank = (x0, x1, v) => { for (const [d, c, l] of [[11, '#b67e54', '#e0ac74'], [6, '#9a6648', '#c98f5a']]) { vak(x0, v - d, x1 - x0, 3, c); vak(x0, v - d, x1 - x0, 1, l); } };
    // rij van links naar rechts
    const c = b >> 1, rij = (v, open) => { deel(v); const stuk = (a, z, pa, pz) => { plank(a + PB, z, v); verdeel(a, z, 16, Math.round).forEach((x, i, l) => paal(x, v, i === 0 ? pa : i === l.length - 1 ? pz : PH)); };
      if (open) { stuk(0, c - OPEN / 2 - PB, PH, HOOG); stuk(c + OPEN / 2, b - PB, HOOG, PH); } else stuk(0, b - PB, PH, PH); };
    // kant van achter naar voren: de palen staan onder elkaar, de planken zitten er aan de binnenkant tegenaan
    const m = (h + DIEP) >> 1, kant = (x, open) => { const stuk = (a, z, ha, hz, eindA, eindZ) => { const l = verdeel(a, z, 24, Math.round); l.forEach((v, i) => { const laatste = i === l.length - 1;
        if (i || !eindA) { if (!(laatste && eindZ)) { deel(v); paal(x, v, i === 0 ? ha : laatste ? hz : PH); } }
        if (!laatste) verdeel(v, l[i + 1], 18, Math.ceil).forEach((s, k, u) => { if (k === u.length - 1) return; deel(s + 1); for (let y = s - 11; y < u[k + 1] - 11; y++) ['#e0ac74', '#b67e54', '#4a2c38', '#9a6648'].forEach((k, j) => { if (j < 2 || y > DIEP - 7) zet((x ? x - 4 : x + PB) + j, y, k); }); }) }); };
      if (open) { stuk(DIEP, m - OPEN / 2, PH, HOOG, true, false); stuk(m + OPEN / 2 + DIEP, h, HOOG, PH, false, true); } else stuk(DIEP, h, PH, PH, true, true); };
    rij(DIEP, poort === 'boven'); kant(0, poort === 'links'); kant(b - PB, poort === 'rechts'); rij(h, poort === 'onder');
    p.rand();
    // de randpixels horen bij het voorste deel ernaast
    const rand = []; for (let y = 0; y < H; y++) for (let x = 0; x < w; x++) { const i = y * w + x; if (wie[i] >= 0 || !p.d[i * 4 + 3]) continue; let best = -1; for (const [a, d] of [[0, -1], [-1, 0], [1, 0], [0, 1]]) { const X = x + a, Y = y + d; if (X < 0 || Y < 0 || X >= w || Y >= H) continue; const q = wie[Y * w + X]; if (q >= 0 && (best < 0 || voeten[q] > voeten[best])) best = q; } rand.push([i, best]); }
    rand.forEach(([i, q]) => { wie[i] = q; });
    const uit = [], maat = voeten.map(() => [w, H, -1, -1]); for (let y = 0, i = 0; y < H; y++) for (let x = 0; x < w; x++, i++) if (wie[i] >= 0) { const m = maat[wie[i]]; if (x < m[0]) m[0] = x; if (y < m[1]) m[1] = y; if (x > m[2]) m[2] = x; if (y > m[3]) m[3] = y; }
    voeten.forEach((voet, n) => { const [x0, y0, x1, y1] = maat[n]; if (x1 < 0) return;
      const q = new D.Doek(x1 - x0 + 1, y1 - y0 + 1); for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) if (wie[y * w + x] === n) { const j = (y * w + x) * 4; q.set(x - x0, y - y0, [p.d[j], p.d[j + 1], p.d[j + 2]]); } uit.push({ c: q.klaar(), dx: x0 - mx, dy: y0 - my, voet }); });
    // het open hekje, draait om de linker of achterste poortpaal
    if (poort === 'onder' || poort === 'boven') { const v = poort === 'onder' ? h : DIEP, L = 15, zak = i => Math.round(i * .72);   // schuin naar voren opengedraaid
      const cv = vleugel(q => { for (let i = 0; i < L; i++) for (let j = 0; j < 13; j++) q.set(L - i, 1 + zak(i) + j, j === 0 ? '#f3cc92' : j === 3 || j === 9 ? '#855340' : i % 4 === 3 ? '#7d4c40' : i % 4 === 0 ? '#e8b87e' : '#c98f5a'); }, L + 2, 15 + zak(L - 1));
      uit.push({ c: cv, dx: c - OPEN / 2 - PB - L + 1, dy: v - 15, voet: v + zak(L - 1) }); }
    if (poort === 'links' || poort === 'rechts') { const v = m - OPEN / 2, L = 23, li = poort === 'links';   // recht naar buiten opengedraaid, je kijkt op de planken
      const cv = vleugel(q => { for (const [d, a, l] of [[4, '#b67e54', '#e0ac74'], [9, '#9a6648', '#c98f5a']]) q.rect(1, d, L, 3, a).rect(1, d, L, 1, l); for (const x of [1, 11, L - 2]) q.rect(x, 1, 3, 13, '#b67e54').rect(x, 1, 1, 13, '#e8b87e').rect(x + 2, 1, 1, 13, '#7d4c40').rect(x, 1, 3, 1, '#f3cc92'); }, L + 2, 15);
      uit.push({ c: cv, dx: li ? -L - 1 : b - 1, dy: v - 16, voet: v }); }
    return uit;
  };
  // Botsvakken precies onder de palen en planken, de poort blijft vrij.
  T.hekbotsen = (b, h, o = {}) => { const c = b >> 1, m = (h + DIEP) >> 1, l = [], w = OPEN / 2;
    const rij = (y, open) => open ? l.push([0, y, c - w, DIEP], [c + w, y, b - c - w, DIEP]) : l.push([0, y, b, DIEP]);
    const kant = (x, open) => open ? l.push([x, DIEP, KB, m - w - DIEP], [x, m + w, KB, h - DIEP - m - w]) : l.push([x, DIEP, KB, h - 2 * DIEP]);
    rij(0, o.poort === 'boven'); rij(h - DIEP, o.poort === 'onder'); kant(0, o.poort === 'links'); kant(b - KB, o.poort === 'rechts'); return l; };

  // ---- Gewassen ----
  const blad = (p, x, y, w, c = 2) => { p.rect(x, y, w, 2, GROEN[c]).rect(x, y, w - 1, 1, GROEN[c + 1]); };
  T.oogst = (s, v = 0) => {
    if (s === 'graan') return doe(16, 24, p => { p.rect(2, 11, 12, 11, '#c47a30'); for (let x = 2; x < 14; x += 3) p.rect(x + 1, 13, 1, 9, '#96532f'); [[4, 5], [11, 4], [7, 3], [2, 7], [9, 6], [13, 7], [5, 8]].forEach(([x, y], i) => { y += R(i, v, 71) * 2 | 0; p.rect(x, y + 5, 1, 22 - y - 5, i & 1 ? '#e2a23c' : '#f4c752'); for (let j = 0; j < 7; j++) { p.set(x, y + j, j & 1 ? '#f4c752' : '#ffe58a'); if (j) { p.set(x - 1, y + j, j & 1 ? '#ffe58a' : '#e2a23c'); if (x < 13) p.set(x + 1, y + j, j & 1 ? '#c47a30' : '#e2a23c'); } } }); });
    if (s === 'mais') return doe(16, 26, p => { p.rect(7, 5, 2, 19, '#3a7f50').rect(7, 5, 1, 19, '#7dbb52').rect(7, 2, 2, 4, '#e2a23c').rect(5, 3, 1, 2, '#f4c752').rect(10, 3, 1, 2, '#c47a30').rect(6, 4, 4, 1, '#f4c752');
      [[-1, 8], [1, 11], [-1, 19], [1, 20]].forEach(([r, y]) => { for (let i = 0; i < 6; i++) { const X = (r < 0 ? 6 : 9) + r * i, Y = y - (i < 3 ? i : 5 - i - (i === 5 ? 1 : 0)); p.rect(X, Y, 1, 2, r < 0 ? '#7dbb52' : '#3a7f50'); p.set(X, Y, r < 0 ? '#aad75e' : '#569c4e'); } });
      [[2, 9 + (v & 1)], [10, 12 - (v & 1)]].forEach(([x, y]) => { p.rect(x < 7 ? x + 4 : x - 1, y, 1, 9, '#2a6350').rect(x, y, 4, 8, '#f4c752').rect(x + 1, y - 1, 2, 1, '#f4c752').rect(x, y, 1, 7, '#ffe58a').rect(x + 3, y, 1, 7, '#e2a23c'); for (let j = 1; j < 6; j += 2) p.set(x + 1 + (j >> 1 & 1), y + j, '#c47a30'); p.rect(x, y + 6, 4, 3, '#569c4e').rect(x, y + 5, 1, 3, '#aad75e').rect(x + 3, y + 5, 1, 3, '#3a7f50'); }); });
    if (s === 'pompoen') return doe(16, 17, p => { blad(p, 2, 4, 4); blad(p, 10, 3, 4); for (let y = -5; y <= 5; y++) for (let x = -6; x <= 5; x++) if (((x + .5) / 6) ** 2 + (y / 5.4) ** 2 <= 1.04) { const a = x + 6, rib = a === 3 || a === 8; p.set(8 + x, 9 + y, rib ? '#b8562c' : y > 3 || x > 3 ? '#d06a2c' : x < -2 && y < 1 ? '#ffb468' : y < -2 ? '#ffb468' : '#f0823c'); } p.rect(7, 2, 2, 3, '#6b7a3c').rect(9, 2, 1, 1, '#8fa04a').rect(7, 4, 1, 1, '#aad75e'); });
    if (s === 'framboos') return doe(16, 22, p => { p.rect(7, 16, 2, 4, '#855340').rect(4, 17, 1, 3, '#855340').rect(11, 17, 1, 3, '#6b4038'); [[4.8, 6.5, 3.4, 3.8], [10.8, 5.8, 3.6, 3.8], [5, 13, 3.8, 4.4], [10.5, 13, 3.8, 4.4], [8, 9.5, 6, 5.6]].forEach((q, i) => p.schaduwbol(q[0], q[1], q[2], q[3], GROEN.slice(1, 5), v * 7 + i, .25));
      [[4, 4], [10, 5], [7, 9], [2, 11], [10, 13], [5, 15]].forEach(([x, y], i) => { if (v & 1) x = 13 - x; p.rect(x - 1, y - 1, 5, 4, '#2a4a4a').rect(x, y - 1, 3, 5, '#2a4a4a').tekst(x, y - 1, ['.G.', 'prr', 'rpd', 'rdr', '.r.'], { g: '#7dbb52', G: '#aad75e', p: '#ff86a4', r: '#dc2f60', d: '#a01f50' }); }); });
    if (s === 'aardbei') return doe(16, 15, p => { [[5, 6, 3.4, 3], [11, 6, 3.2, 3], [8, 4.5, 4, 2.6]].forEach((q, i) => p.schaduwbol(q[0], q[1], q[2], q[3], GROEN.slice(1, 5), v * 5 + i, .15)); p.rect(7, 3, 2, 2, '#fff8ec'); p.set(7, 4, '#f4c752'); [[2, 7], [9, 7]].forEach(([x, y]) => { p.rect(x, y, 5, 3, '#e2553f').rect(x + 1, y + 3, 3, 2, '#e2553f').rect(x + 2, y + 5, 1, 1, '#a8303f').rect(x + 4, y + 1, 1, 2, '#a8303f').rect(x + 3, y + 3, 1, 2, '#a8303f').rect(x, y, 5, 1, '#569c4e').rect(x + 2, y, 1, 2, '#aad75e'); p.set(x, y + 1, '#ff9a7c'); p.set(x + 1, y + 2, '#ffe58a'); p.set(x + 3, y + 2, '#ffe58a'); p.set(x + 2, y + 4, '#ffe58a'); }); });
    return doe(16, 15, p => p.tekst(2, 2, [['....llll....', '..lLwLLwLl..', '.lLLwLwLLLm.', 'mLlLLwwLLlLm', 'lLLmLwLLmLLl', 'LwLLmwLmLLwm', 'lLwLLwLLLwLm', 'mlLwLwLLwLmd', '.mlLwwLwLmd.', '..mmlwwlmd..', '....dmmd....'], ['...lll.ll...', '..LLwLLLwl..', 'mlLLwLwLLLm.', 'lLLmLwwLLlLm', 'LwLLLwLLmLLl', 'lLwLmwLmLLwm', 'mLLwLwLLLwLm', '.mlLwwLLwLmd', '.dmlLwwwLmd.', '..dmmlwlmd..', '....dmmd....']][v & 1], { w: '#eaf8c0', L: '#aad75e', l: '#7dbb52', m: '#569c4e', d: '#3a7f50' }));
  };

  // ---- Dieren ----
  T.koe = (v = 0) => doe(46, 34, p => {
    const wit = tint(['#a99bb8', '#d9cdd0', '#f7ecd4', '#fff8ec']), vl = v ? tint(['#6b4038', '#855340', '#a86f4a', '#c08a58']) : tint(['#2a2440', '#3a3350', '#4b4560', '#625c7c']);
    const plek = (x, y) => [[21, 11, 5.5, 5], [33, 17, 6, 5], [40, 9, 4, 4]].some(q => Math.hypot((x - q[0]) / q[2], (y - q[1]) / q[3]) + (R(x >> 1, y >> 1, 3) - .5) * .12 < 1) && vl;
    p.rect(42, 10, 2, 9, vl[2]).rect(43, 10, 1, 9, vl[0]).rect(41, 18, 3, 4, vl[1]);                 // staart
    poot(p, 20, 22, 3, 9, ['#7c6e92', '#8f82a4', '#9a8eac'], '#3a3350'); poot(p, 33, 22, 3, 9, ['#7c6e92', '#8f82a4', '#9a8eac'], '#3a3350');   // achterste poten
    p.rect(28, 23, 6, 3, '#f0a8b0').rect(29, 26, 1, 1, '#d98896').rect(32, 26, 1, 1, '#d98896');
    lijf(p, 28, 15.5, 14.5, 8.6, wit, 3.2, plek);
    poot(p, 15, 21, 4, 11, ['#a99bb8', '#e6dad6', '#fff8ec'], '#4b4560', 3); poot(p, 37, 21, 4, 11, ['#a99bb8', '#e6dad6', '#fff8ec'], '#4b4560', 3);
    // kop
    p.rect(4, 3, 2, 3, '#e6d3b0').rect(12, 3, 2, 3, '#e6d3b0').rect(4, 3, 1, 2, '#fff8ec').rect(12, 3, 1, 2, '#fff8ec');
    p.rect(2, 7, 3, 3, vl[2]).rect(13, 7, 4, 3, vl[1]).rect(14, 8, 2, 1, '#f0a8b0');
    lijf(p, 9, 11.5, 5.6, 7, vl, 3); p.rect(8, 5, 3, 10, '#fff8ec');
    lijf(p, 8.5, 16.5, 6, 3.6, tint(['#c97888', '#e4949e', '#f6b4b4', '#ffccc4']), 2.8); p.rect(6, 15, 1, 2, '#8a4458').rect(11, 15, 1, 2, '#8a4458').rect(7, 18, 4, 1, '#a85a6c');
    p.rect(5, 9, 3, 3, '#fff8ec').rect(11, 9, 3, 3, '#fff8ec').rect(6, 9, 2, 3, '#2a2038').rect(11, 9, 2, 3, '#2a2038'); p.set(6, 9, '#fff8ec'); p.set(11, 9, '#fff8ec');
    p.rect(13, 20, 4, 1, '#a8434a').rect(13, 21, 4, 3, '#f4c752').rect(13, 21, 1, 2, '#ffe58a').rect(14, 24, 2, 1, '#96532f'); });
  T.schaap = () => doe(32, 26, p => { const wol = tint(['#b5a6c0', '#d9cdd0', '#f7ecd4', '#fff8ec']), h = ['#3a3350', '#5a4a62', '#6f5e74'];
    poot(p, 13, 18, 2, 5, h); poot(p, 23, 18, 2, 5, h); poot(p, 10, 18, 3, 6, h, '#3a3350', 1); poot(p, 20, 18, 3, 6, h, '#3a3350', 1);
    lijf(p, 17.5, 12, 10, 7, wol, 2.4); [[10, 8], [15, 6], [21, 6], [26, 9], [27, 13], [24, 17], [18, 18], [12, 17]].forEach(([x, y]) => lijf(p, x, y, 3.4, 3.2, y > 14 ? wol.slice(0, 3) : wol, 2));
    [[14, 10], [20, 10], [17, 14], [23, 14], [12, 14]].forEach(([x, y]) => p.rect(x, y, 3, 1, '#d9cdd0').rect(x + 2, y - 1, 1, 1, '#d9cdd0'));
    p.rect(10, 9, 4, 2, '#6f5e74').rect(11, 10, 2, 1, '#e4949e'); lijf(p, 6.5, 12, 4, 5, tint(['#4b4058', '#5a4a62', '#6f5e74', '#8a7688']), 2.6); lijf(p, 7, 6.5, 4, 2.6, wol, 2);
    p.rect(4, 10, 2, 3, '#fff8ec').rect(8, 10, 2, 3, '#fff8ec').rect(4, 11, 1, 2, '#2a2038').rect(8, 11, 1, 2, '#2a2038').rect(5, 15, 3, 1, '#e4949e'); });
  T.varken = () => doe(32, 24, p => { const r = tint(['#b86a80', '#dd8f9c', '#f3aeb0', '#ffccc4']), a = ['#a85a72', '#c47888', '#d08894'];
    p.rect(28, 7, 2, 2, '#dd8f9c').rect(29, 5, 1, 2, '#f3aeb0').rect(27, 5, 2, 1, '#f3aeb0');
    poot(p, 14, 17, 3, 4, a); poot(p, 22, 17, 3, 4, a); lijf(p, 18, 11.5, 10.6, 7.6, r, 2.7);
    poot(p, 11, 17, 3, 5, ['#b86a80', '#dd8f9c', '#f3aeb0'], '#7d4850', 1); poot(p, 24, 17, 3, 5, ['#b86a80', '#dd8f9c', '#f3aeb0'], '#7d4850', 1);
    p.rect(3, 3, 4, 4, '#dd8f9c').rect(12, 3, 4, 4, '#b86a80').rect(4, 4, 2, 2, '#c97888'); lijf(p, 9, 10.5, 6.6, 6.4, r, 2.5);
    lijf(p, 7, 12.5, 3.6, 2.6, tint(['#d07c8c', '#f09ca4', '#ffc4bc', '#ffdcd0']), 2.6); p.rect(5, 12, 1, 2, '#7d3a50').rect(8, 12, 1, 2, '#7d3a50'); oog(p, 4, 7); oog(p, 11, 7); p.rect(7, 16, 4, 1, '#a85a72').rect(12, 11, 2, 1, '#f08898'); });
  T.kip = (v = 0) => doe(14, 14, p => { const w = v ? ['#855340', '#a86f4a', '#c98f5a', '#e0ac74'] : ['#c4b4c4', '#e6dad6', '#f7ecd4', '#fff8ec'];
    p.tekst(2, 2, ['.rr.......', 'crrc....c.', 'dkcc...ccb', 'oodcc.ccbb', 'rrcccccbb.', '.dccbbbcb.', '.dccabbca.', '..ccbaaa..', '...o..o...', '..oo.oo...'], { r: '#e2553f', a: w[0], b: w[1], c: w[2], d: w[3], k: '#2a2038', o: '#f0a93c' }); });
  T.haan = () => doe(18, 20, p => p.tekst(2, 2, ['.r.r..........', '.rrrr...ttt...', '.ccrr..tTTtt..', 'dkcc...tTuutt.', 'ookcc..tuuUtt.', 'oocccc.cuU.ut.', 'rrdcccccuU.uu.', 'rrdcccccc..uu.', '..dccbbbcc....', '..dcbabbbc....', '...ccbaabb....', '...ccbbbb.....', '....cbbb......', '....o..o......', '....o..o......', '...oo.oo......'].map((r, i) => i === 4 ? 'oodcc' + r.slice(5) : r), { r: '#e2553f', d: '#ffe58a', c: '#e2a23c', b: '#b8562c', a: '#7d3a38', k: '#2a2038', o: '#f4c752', t: '#4f9cb8', T: '#8ee0ec', u: '#3a6a88', U: '#2b4a6c' }));
  T.geit = () => doe(32, 30, p => { const w = tint(['#a8927c', '#d3bd9c', '#f0dfbe', '#fff8ec']), a = ['#8a7468', '#a8927c', '#b8a288'];
    p.rect(27, 6, 3, 3, '#f0dfbe').rect(28, 4, 2, 3, '#fff8ec'); poot(p, 15, 20, 2, 7, a, '#5a3640'); poot(p, 23, 20, 2, 7, a, '#5a3640');
    lijf(p, 19.5, 14, 9.4, 6.4, w, 2.9, (x, y) => Math.hypot((x - 24) / 5, (y - 11) / 5) < 1 && tint(['#6b4038', '#855340', '#a86f4a', '#c08a58']));
    p.rect(9, 10, 5, 8, '#f0dfbe'); poot(p, 11, 19, 3, 9, ['#a8927c', '#d3bd9c', '#fff8ec'], '#5a3640'); poot(p, 25, 19, 3, 9, ['#a8927c', '#d3bd9c', '#fff8ec'], '#5a3640');
    for (const [x, d] of [[5, 0], [9, 1]]) p.rect(x, 4, 2, 4, '#8a7468').rect(x + 1, 3, 2, 2, d ? '#6d5a5c' : '#8a7468').rect(x + 2, 2, 3, 1, '#b8a288').rect(x, 5, 1, 3, '#b8a288');
    p.rect(12, 9, 5, 2, '#d3bd9c').rect(13, 10, 3, 1, '#e4949e'); lijf(p, 7.5, 11.5, 4.6, 5, w, 2.6); p.rect(3, 13, 7, 3, '#fff8ec').rect(4, 13, 1, 1, '#c97888').rect(6, 13, 1, 1, '#c97888').rect(4, 15, 4, 1, '#a8686c').rect(5, 16, 3, 4, '#fff8ec').rect(7, 16, 1, 4, '#d3bd9c').rect(6, 20, 1, 1, '#f0dfbe'); oog(p, 4, 9); oog(p, 9, 9); });

  // ---- Hooi en tuinspul ----
  const HOOI = tint(['#8f5a34', '#b98036', '#dca544', '#f4cd62', '#ffe99a']);
  T.hooibaal = () => doe(30, 26, p => { const cx = 12, cy = 14, r = 9.6; for (let d = 7; d >= 0; d--) for (let y = -10; y <= 10; y++) for (let x = -10; x <= 10; x++) { const q = Math.hypot(x, y); if (q > r) continue; const X = cx + x + d, Y = cy + y - (d > 3 ? 1 : 0);
      if (d) p.set(X, Y, d === 3 || d === 6 ? '#a8702f' : HOOI[Math.max(0, Math.min(4, (R(X >> 2, Y, 5) > .75 ? 1 : 0) + (y < -6 ? 3 : y < 0 ? 2 : y < 6 ? 1 : 0)))]);
      else { const s = (q - Math.atan2(y, x) / Math.PI * 1.6 + 20) % 3.2; p.set(X, Y, q > 8.7 ? (x + y < 0 ? HOOI[4] : HOOI[1]) : s < 1 ? '#b98036' : x + y < -3 ? HOOI[4] : x + y > 8 ? HOOI[2] : HOOI[3]); } } });
  T.hooistapel = () => doe(48, 40, p => { for (let y = 0; y < 30; y++) { const u = y / 29, b = 20.5 * Math.sqrt(1 - (1 - u) ** 2 * .96) - (y > 26 ? y - 26 : 0) * -.4; for (let x = Math.ceil(-b); x <= b; x++) { const l = .62 - x / b * .32 - u * .5 + (R((x + 60 + (y >> 1)) >> 2, y >> 1, 4) - .5) * .42; if (y === 29 && R(x, 1, 7) > .6) continue; p.set(23 + x, 8 + y, HOOI[Math.max(0, Math.min(4, Math.floor(l * 5 + .6)))]); } }
    for (let i = 0; i < 70; i++) { const x = 4 + R(i, 1, 9) * 38 | 0, y = 11 + R(i, 2, 9) * 24 | 0, r = x < 23 ? -1 : 1; if (p.get(x, y) && p.get(x + 3 * r, y + 2)) for (let k = 0; k < 4; k++) p.set(x + k * r, y + (k >> 1), i % 3 ? '#a8702f' : '#fff0a8'); }
    // hooivork erin gestoken
    for (let i = 0; i < 17; i++) { p.set(38 - (i >> 1), 3 + i, '#c08a58'); p.set(39 - (i >> 1), 3 + i, '#6b4038'); } p.rect(37, 2, 4, 2, '#e0ac74').rect(28, 19, 5, 3, '#a8702f'); });
  T.akkerbus = () => doe(14, 20, p => { for (let y = 2; y < 18; y++) { const b = y < 4 ? 3 : y < 7 ? 2 : y < 9 ? y - 4 : 5; for (let x = -b; x < b; x++) p.set(7 + x, y, x < -b + 1 ? '#a3abb5' : x < -b + 3 ? '#dfe4e4' : x > b - 3 ? '#5d6480' : '#a3abb5'); } p.rect(4, 2, 6, 1, '#f0f2ec').rect(4, 4, 6, 1, '#5d6480').rect(2, 11, 10, 1, '#7e869b').rect(2, 16, 10, 1, '#7e869b').rect(2, 7, 1, 3, '#7e869b').rect(11, 7, 1, 3, '#5d6480').rect(5, 12, 4, 3, '#4c8fb0').rect(5, 12, 4, 1, '#8ec4d8'); });
  T.gieter = () => doe(18, 14, p => { p.tekst(2, 2, ['......hhhh....', 'ww...h....h...', 'www..llllll.h.', '.ww..kkkkkk..h', '..wm.lmmmmd..h', '...mmlmmmmd.h.', '....mlmmmmdh..', '.....lmmmmd...', '.....lmmmmd...', '.....dddddd...'], { h: '#3f7893', w: '#a8dcec', l: '#8ec4d8', m: '#4c8fb0', d: '#35607e', k: '#2b3a5c' }); });
  T.mand = (v = 0) => doe(20, 16, p => { for (let y = 0; y < 7; y++) { const b = 8 - (y >> 1) * .7; for (let x = Math.ceil(-b); x < b; x++) p.set(10 + x, 7 + y, y === 0 ? '#f3cc92' : y === 1 ? '#c08a58' : ((x + 20 >> 1) + (y >> 1)) & 1 ? (x < 3 ? '#c98f5a' : '#a86f4a') : (x < 3 ? '#a86f4a' : '#7d4c40')); }
    if (v) [[3, 5], [6, 5], [9, 5], [12, 5], [15, 5], [4, 3], [7, 3], [10, 3], [13, 3], [8, 2]].forEach(([x, y]) => { p.rect(x, y, 3, 3, '#e8406f').rect(x + 2, y + 1, 1, 2, '#b02a58').rect(x, y + 2, 3, 1, '#b02a58'); p.set(x, y, '#ffb0c4'); });
    else [[3, 4], [11, 4], [7, 4], [5, 2], [10, 2]].forEach(([x, y]) => { p.rect(x, y, 5, 4, '#e2553f').rect(x + 4, y, 1, 4, '#a8303f').rect(x, y + 3, 5, 1, '#c2403c').rect(x + 1, y + 1, 1, 1, '#ffb49a').rect(x + 2, y, 1, 1, '#6b4038'); });
    p.rect(2, 7, 16, 1, '#f3cc92'); });
  T.zonnebloem = () => doe(16, 36, p => { p.rect(7, 13, 2, 21, '#3a7f50').rect(7, 13, 1, 21, '#7dbb52'); [[-1, 22], [1, 26], [-1, 31]].forEach(([r, y]) => { for (let i = 0; i < 5; i++) { const x = r < 0 ? 6 - i : 9 + i, d = i === 0 || i === 4 ? 1 : 3; p.rect(x, y - (i >> 1) - (d >> 1), 1, d, r < 0 ? '#569c4e' : '#3a7f50'); p.set(x, y - (i >> 1) - (d >> 1), '#aad75e'); } });
    for (let y = -6; y <= 6; y++) for (let x = -6; x <= 5; x++) { const X = x + .5, q = Math.hypot(X, y), h = Math.atan2(y, X), z = 5.6 + Math.cos(h * 8) * .9; if (q > z) continue; p.set(8 + x, 8 + y, q < 2.9 ? (x + y < -1 ? '#a86f4a' : (x + y) & 1 ? '#6b4038' : '#855340') : Math.cos(h * 8) < -.3 ? '#e2a23c' : x + y < 0 ? '#ffe58a' : '#f4c752'); } });
  // Drie appelbomen. v 0: gewone kruin, 1: breed en laag met twee toppen, 2: hoog en rond.
  const KRUIN = [null, [[17, 22, 12, 11], [43, 19, 13, 12], [30, 29, 14, 11], [11, 34, 9, 9], [49, 33, 9, 10], [21, 40, 12, 8], [39, 40, 13, 8]], [[30, 13, 11, 10], [22, 22, 12, 11], [39, 23, 11, 11], [29, 33, 15, 12], [17, 37, 9, 9], [43, 38, 8, 8], [30, 43, 13, 9]]];
  const APPELS = [[[21, 15], [34, 10], [44, 21], [10, 27], [29, 24], [18, 36], [38, 33], [49, 35], [28, 42]], [[14, 16], [40, 13], [48, 23], [25, 27], [6, 32], [38, 28], [17, 40], [47, 37], [32, 40]], [[27, 8], [18, 21], [38, 18], [28, 27], [14, 34], [40, 32], [23, 42], [35, 45]]];
  const kruin = v => { const p = new D.Doek(60, 74); for (let y = 42; y < 69; y++) { const b = 4 + (y > 64 ? y - 64 : 0); for (let x = -b; x <= b; x++) p.set(30 + x, y, y < 56 ? '#4a2c38' : x < -b + 2 ? '#a9744a' : x > b - 3 ? '#54313a' : R(x, y >> 2, v) > .6 ? '#6b4038' : '#845440'); } KRUIN[v].forEach((b, i) => p.schaduwbol(...b, GROEN, v * 17 + i, .28)); return p.rand().klaar(); };
  T.appelboom = (v = 0) => { v = (v | 0) % 3; const c = v ? kruin(v) : T.boom(4), g = c.getContext('2d'); APPELS[v].forEach(([x, y]) => { const r = (a, b, w, h, k) => { g.fillStyle = k; g.fillRect(x + a, y + b, w, h); }; r(-1, 0, 7, 5, '#4a2c48'); r(0, -1, 5, 7, '#4a2c48'); r(0, 1, 5, 3, '#e2553f'); r(1, 0, 3, 5, '#e2553f'); r(4, 2, 1, 2, '#a8303f'); r(2, 4, 2, 1, '#a8303f'); r(1, 1, 1, 2, '#ff9a7c'); r(2, -1, 1, 2, '#6b4038'); r(3, -1, 2, 1, '#aad75e'); }); return c; };
  T.vogelverschrikker = () => doe(34, 48, p => { const stro = (x, y, r) => { for (let i = 0; i < 5; i++) p.rect(r ? x : x - 3 + (i & 1), y + i, 4 - (i & 1), 1, i & 1 ? '#f4c752' : '#ffe58a'); };
    p.rect(16, 34, 3, 12, '#855340').rect(16, 34, 1, 12, '#c08a58').rect(18, 34, 1, 12, '#6b4038'); stro(5, 22, false); stro(29, 22, true);
    // hemd met ruiten en wijde mouwen
    for (let y = 21; y < 28; y++) for (let x = 5; x < 29; x++) p.set(x, y, y === 21 ? '#ff9a7c' : (x + 1) % 5 === 0 || y === 24 ? '#a8343f' : x > 24 || y > 26 ? '#c2403c' : '#e2553f');
    for (let y = 28; y < 37; y++) for (let x = 10; x < 24; x++) p.set(x, y, (x + 1) % 5 === 0 || y === 30 ? '#a8343f' : x > 20 ? '#c2403c' : '#e2553f');
    p.rect(10, 33, 14, 5, '#4c8fb0').rect(10, 33, 14, 1, '#8ec4d8').rect(21, 34, 3, 4, '#35607e').rect(12, 21, 2, 12, '#4c8fb0').rect(20, 21, 2, 12, '#4c8fb0').rect(12, 32, 2, 2, '#ffe58a').rect(20, 32, 2, 2, '#ffe58a').rect(14, 28, 6, 5, '#f4c752').rect(14, 28, 6, 1, '#ffe58a');
    for (let x = 10; x < 24; x++) p.rect(x, 38, 1, 1 + (x * 7 % 3), x & 1 ? '#f4c752' : '#e2a23c');
    // hoofd van zakdoek, met lach
    lijf(p, 16.5, 14.5, 6.6, 6.4, tint(['#c08a58', '#e0ac74', '#f3cc92', '#ffe6b8']), 2.5); p.rect(12, 20, 10, 2, '#4c8fb0').rect(12, 20, 10, 1, '#8ec4d8');
    p.rect(13, 13, 2, 3, '#2a2038').rect(19, 13, 2, 3, '#2a2038').rect(13, 13, 1, 1, '#fff8ec').rect(19, 13, 1, 1, '#fff8ec').rect(16, 15, 2, 2, '#f0823c').rect(13, 17, 1, 1, '#6b4038').rect(20, 17, 1, 1, '#6b4038').rect(14, 18, 6, 1, '#6b4038').rect(11, 16, 2, 1, '#f08878').rect(21, 16, 2, 1, '#f08878');
    // strohoed
    for (let x = -11; x <= 11; x++) { const y = 10 + (Math.abs(x) > 8 ? 1 : 0); p.set(17 + x, y, '#ffe58a'); p.set(17 + x, y + 1, x > 4 ? '#c47a30' : '#e2a23c'); if (Math.abs(x) < 9) p.set(17 + x, 9, '#f4c752'); }
    for (let y = 2; y < 9; y++) { const b = y < 3 ? 4 : y < 5 ? 5 : 6; for (let x = -b; x <= b; x++) p.set(17 + x, y, y > 6 ? '#a8434a' : x > b - 3 ? '#e2a23c' : (x + y) % 3 === 0 ? '#e2a23c' : '#ffe58a'); } p.rect(21, 4, 2, 5, '#fff8ec').rect(20, 5, 4, 2, '#fff8ec').rect(21, 5, 2, 2, '#f4c752'); });
}
