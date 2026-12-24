// Dag 4: zes manden, zes handen. Elke hand staat hier als maten plus een paar kenmerken; daaruit komen de grote tekening en de schets.
// D.HANDEN[id] = { naam, groot (180 x 120), stand (Prul: van blote hand naar handschoen), schets (44 x 30), links }. D.toonHand(g, id, t) tekent alles in een lijst; t is tellen sinds het openen.
(() => {
  const K = D.kleur, B = 180, H = 120, R = D.hash;
  const sch = (k, a) => D.mix(k, [44, 20, 74], a), lic = (k, a) => D.mix(k, [255, 246, 214], a);
  // zes tinten, van donkere naad tot glans
  const tinten = h => { const k = K(h); return [sch(k, .66), sch(k, .42), sch(k, .2), k, lic(k, .26), lic(k, .52)]; };
  // Maten in het vlak van de hand: u loopt naar de vingertoppen, v naar de duim. Vinger: begin u, v, dikte, lengte, hoek.
  const GEWOON = { arm: 10.5, pols: 10, vingers: [[33, 11.5, 5.4, 31, .1], [36, 2.6, 5.6, 35, .02], [34, -6.4, 5.3, 31, -.06], [28, -14.6, 4.5, 24, -.16]], duim: [[7, 9, 7.2], [20, 22, 6.4], [35, 28.5, 5]] };
  const PERSOON = {
    truus: { naam: 'Truus', links: 1, huid: '#b87a5c', mouw: '#7a8a9c', mouwTot: -30, m: { arm: 13, pols: 12, vingers: [[33, 13.5, 6.5, 28, .12], [36, 2.4, 6.8, 32, .02], [34, -9, 6.4, 28, -.08], [28, -18.6, 5.6, 22, -.18]], duim: [[6, 11, 8.6], [20, 26, 7.8], [34, 33, 6.4]] } },
    prul: { naam: 'Prul', huid: '#e8a880', mouw: '#5a4585', mouwTot: -26, boord: '#efe6d6', stof: '#7f8496', stofVan: -7, m: { arm: 8.5, pols: 8, vingers: [[34, 10, 4.5, 33, .08], [37, 2.2, 4.7, 38, .02], [35, -5.5, 4.5, 34, -.05], [29, -12.6, 3.9, 27, -.14]], duim: [[7, 8, 6], [21, 20, 5.2], [36, 26, 4.2]] } },
    kaat: { naam: 'Kaat', huid: '#f4c49c', mouw: '#5a9b7c', mouwTot: -24, boord: '#e8d4a8', m: { ...GEWOON, arm: 11.5, pols: 11 } },
    sjaan: { naam: 'Sjaan', huid: '#e59a82', mouw: '#96477a', mouwTot: -38, m: GEWOON },
    teun: { naam: 'Teun', huid: '#f1e6d6', mouw: '#8a9cb4', mouwTot: -22, stomp: 1, m: { ...GEWOON, arm: 10, vingers: [[33, 12, 5.6, 33, .1], [36, 2.8, 5.8, 37, .02], [34, -6.6, 5.5, 33, -.06], [28, -15, 5, 12, -.18]] } },
    mina: { naam: 'Mina', huid: '#e2a07c', mouw: '#f0bd6a', mouwTot: -26, stof: '#d9a83c', stofVan: -5, slap: 1, m: { arm: 6, pols: 6, vingers: [[32, 11, 6, 21, .2], [34, 1.6, 6.2, 23, .05], [31, -8, 6, 20, -.12], [25, -16, 5.4, 15, -.3]], duim: [[6, 9, 7.2], [17, 21, 6.6], [26, 30, 5.8]] } } };
  const HOEK = .6, cs = Math.cos(HOEK), sn = Math.sin(HOEK), OX = 70, OY = 37;   // pols op het doek, arm komt van linksboven
  // een ronde staaf tussen twee punten: hoogte op (u, v), waar je langs de staaf zit, en hoe ver opzij
  const staaf = (u, v, a, b) => { const x = b[0] - a[0], y = b[1] - a[1], l2 = x * x + y * y, t = Math.max(0, Math.min(1, ((u - a[0]) * x + (v - a[1]) * y) / l2)), du = u - a[0] - x * t, dv = v - a[1] - y * t, r = a[2] + (b[2] - a[2]) * t, q = r * r - du * du - dv * dv, l = Math.sqrt(l2); return q <= 0 ? null : { z: Math.sqrt(q), t: ((u - a[0]) * x + (v - a[1]) * y) / l, s: ((v - a[1]) * x - (u - a[0]) * y) / l, l, r }; };
  const vinger = f => { const [u, v, r, l, h] = f, k = .56, h2 = h - .2, p = [u, v, r], m = [u + Math.cos(h) * l * k, v + Math.sin(h) * l * k, r * .98], e = [m[0] + Math.cos(h2) * l * (1 - k), m[1] + Math.sin(h2) * l * (1 - k), r * .86]; return [p, m, e]; };
  // het model: voor elk punt welk deel bovenop ligt, hoe hoog, en waar je op dat deel zit
  const model = o => { const V = o.m.vingers.map(vinger), Du = o.m.duim, arm = o.m.arm, pols = o.m.pols;
    return (u, v) => { let z = 0, deel = null, bij = null; const neem = (s, naam, plus = 0, extra) => { if (s && s.z + plus > z) { z = s.z + plus; deel = naam; bij = extra ? { ...s, ...extra } : s; } };
      neem(staaf(u, v, [-130, 0, arm * 1.15], [0, 0, pols]), 'arm');
      // handrug: vier botten die in elkaar overlopen
      let som = 0; V.forEach(([p], i) => { const s = staaf(u, v, [2, 5 - i * 3.4, pols * .82], [p[0], p[1], p[2] + 2.2]); if (s) som += s.z ** 5; }); if (som) neem({ z: som ** .2, t: u, s: v }, 'rug', .6);
      const web = staaf(u, v, [6, 4, pols * .8], [Du[1][0] - 1, Du[1][1] - 5, 5]); neem(web, 'rug', -1.5);
      V.forEach((p, i) => { const a = staaf(u, v, p[0], p[1]), b = staaf(u, v, p[1], p[2]); neem(a, 'v' + i, -.4, { d: a?.t, tot: 0 }); neem(b, 'v' + i, -.4, { d: b ? b.t + b.l * 0 : 0, tip: b ? b.l + p[2][2] - b.t : 99 }); });
      const a = staaf(u, v, Du[0], Du[1]), b = staaf(u, v, Du[1], Du[2]); neem(a, 'duim', -1); neem(b, 'duim', -.5, { tip: b ? b.l + Du[2][2] - b.t : 99, d: b?.t });
      return { z, deel, bij }; }; };
  const maak = (id, stof = 99) => {   // stof: tot hoever de handschoen nog NIET zit, gemeten vanaf de pols
    const o = PERSOON[id], M = model(o), p = new D.Doek(B, H), T = tinten(o.huid), S = o.stof && tinten(o.stof), W = tinten(o.mouw), veld = [], om = (x, y) => { const X = x - OX, Y = y - OY; return [X * cs + Y * sn, X * sn - Y * cs]; };
    for (let y = 0; y < H; y++) for (let x = 0; x < B; x++) { const [u, v] = om(x + .5, y + .5); let q = M(u, v); const tot = o.mouwTot + Math.sin(v * .5) * .8;
      if (u < tot + 6) { const rm = o.m.arm * 1.15 + 5 + (tot - u) * .05, d = rm * rm - v * v; if (d > 0 && u < tot) q = { z: Math.sqrt(d) + 1, deel: 'mouw', bij: { t: tot - u, s: v } }; }
      if (o.stof && u >= o.stofVan - 9 && u < o.stofVan + 5 && stof < 0) { const rm = o.m.pols + (o.slap ? 6.5 : 2) + (o.stofVan + 5 - u) * (o.slap ? .28 : .05), d = rm * rm - v * v; if (d > 0 && q.deel !== 'mouw') q = { z: Math.sqrt(d) + .8, deel: 'boord', bij: { t: u - o.stofVan + 9, s: v } }; }
      veld.push({ ...q, u, v }); }
    const F = (x, y) => veld[Math.max(0, Math.min(H - 1, y)) * B + Math.max(0, Math.min(B - 1, x))];
    for (let y = 0; y < H; y++) for (let x = 0; x < B; x++) { const f = F(x, y); if (!f.deel) continue; const { u, v, deel, bij } = f, gl = o.links ? -1 : 1;
      const nx = (F(x - 1, y).z - F(x + 1, y).z) / 2, ny = (F(x, y - 1).z - F(x, y + 1).z) / 2, n = Math.hypot(nx, ny, 1), l = (-nx * .5 * gl - ny * .66 + .62) / n;
      let k = l > .93 ? 4 : l > .56 ? 3 : l > .2 ? 2 : 1; const aan = o.stof && deel !== 'mouw' && deel !== 'arm' && u > stof, pal = deel === 'mouw' ? W : deel === 'boord' || aan ? S : T, isV = deel[0] === 'v', tip = bij.tip ?? 99;
      const naast = [[1, 0], [0, 1], [-1, 0], [0, -1]].map(([a, b]) => F(x + a, y + b)), naad = naast.some(q => q.deel && q.deel !== deel && q.z > f.z + .2 && (isV || deel === 'duim' || (deel === 'rug' || deel === 'arm') && (q.deel === 'mouw' || q.deel === 'boord'))); if (naad) k = 0;
      let c = null; const zet = q => { c = typeof q === 'string' ? K(q) : q; };
      if (deel === 'mouw') { if (o.boord && bij.t < 6) { const b = tinten(o.boord); zet(b[bij.t > 5 ? 1 : k]); } else if (!o.boord && bij.t < 7) { if (bij.t > 6) k = 0; else k = Math.min(5, k + 1); } else if ((bij.t + v * .35 + 200) % 17 < 1.2 && Math.abs(v) < 9) k = Math.max(0, k - 1); }
      // nagels en kootjes, alleen op de blote hand
      const r = bij.r || 5, nagelOp = !aan && tip < 99 && !(o.stomp && deel === 'v3'), nd = nagelOp ? Math.hypot((tip - 5.4) / 4.6, bij.s / (r * .66)) : 9;
      if (nagelOp && nd < 1 && k > 0) { zet(tip < 2.6 ? '#fff6e6' : lic(T[4], nd < .55 ? .5 : .25)); if (id === 'kaat') { if (tip < 4 || Math.abs(bij.s) > r * .46) zet('#2b1c22'); } if (id === 'prul' && (deel === 'v0' || deel === 'v1' || deel === 'duim')) zet('#26305e'); if (id === 'teun') zet('#e6bfa4'); } else if (nagelOp && nd < 1.32 && k > 0) k = Math.max(0, id === 'kaat' ? 0 : k - 1);
      if (!c && !aan && (isV || deel === 'duim') && bij.d != null && tip === 99 && Math.abs(bij.d - bij.l + 1) < .6 && Math.abs(bij.s) < r * .6) k = Math.max(1, k - 1);
      if (!c && !aan && isV && tip < 99 && Math.abs(bij.d - 2) < .6 && Math.abs(bij.s) < r * .55) k = Math.max(1, k - 1);
      // stof: naden, en bij Prul strak met drie stiksels op de handrug
      if (aan && !o.slap) { if (deel === 'rug') for (const q of [6.8, -2, -10]) if (Math.abs(v - q * (.45 + u / 62)) < .6 && u > 10 && u < 30) k = Math.max(0, k - 2); if (isV && l > .85) k = 5; }
      if (deel === 'boord') { if (o.slap) { if ((v + 60) % 5 < 1.5) k = Math.max(0, k - 1); zet(tinten('#5a8f52')[bij.t < 1.3 ? 0 : k]); } else if (bij.t < 1.2 || Math.abs(bij.t - 4) < .6) k = Math.max(0, k - 1); }
      p.set(x, y, c || pal[k]); f.k = k; }
    const op = (u, v) => [Math.round(OX + u * cs + v * sn - .5), Math.round(OY + u * sn - v * cs - .5)], stip = (u, v, c, w = 1, h = w) => { const [x, y] = op(u, v); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) if (p.get(x + i, y + j)) p.set(x + i, y + j, c); };
    const vlek = (u, v, r, f, ruw = .5) => { const [X, Y] = op(u, v); for (let y = -r - 2; y <= r + 2; y++) for (let x = -r - 2; x <= r + 2; x++) { const q = p.get(X + x, Y + y); if (q && Math.hypot(x, y) < r * (1 + ruw * (D.noise((X + x) / 3, (Y + y) / 3, 5) * 2 - 1))) p.set(X + x, Y + y, f(q)); } }, lijn = (a, b, c, w = 1) => { const [x0, y0] = op(...a), [x1, y1] = op(...b), m = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1); for (let i = 0; i <= m; i++) for (let j = 0; j < w; j++) { const x = Math.round(x0 + (x1 - x0) * i / m), y = Math.round(y0 + (y1 - y0) * i / m) + j; if (p.get(x, y)) p.set(x, y, c); } };
    const V = o.m.vingers.map(vinger), Du = o.m.duim;
    // Wat iemand bijblijft
    if (id === 'truus') { [[4, -7, 7], [22, -13, 6], [30, 6, 5], [V[1][2][0], V[1][2][1], 6], [V[0][1][0], V[0][1][1], 4], [V[3][1][0], V[3][1][1], 5], [-18, 5, 6]].forEach(([u, v, r]) => vlek(u, v, r, q => D.mix(q, [34, 24, 40], .5)));
      lijn([15, 30.5], [30, 24.5], '#7a3a3c', 4); lijn([15, 30.5], [30, 24.5], '#ffe3cf', 2); [[18, 29.5], [22, 27.8], [26, 26.2]].forEach(([u, v]) => lijn([u - 1.5, v - 2.6], [u + 1.5, v + 2.8], '#ffe3cf')); }
    if (id === 'kaat') { [[12, -8, 5], [28, 9, 4]].forEach(([u, v, r]) => vlek(u, v, r, q => D.mix(q, [92, 58, 40], .4), .9)); for (let i = 0; i < 14; i++) stip(-14 + R(i, 1, 7) * 42, -9 + R(i, 2, 7) * 18, '#cf8a5e'); }
    if (id === 'sjaan') { V.forEach(f => { for (const [a, b, t] of [[0, 1, .45], [0, 1, .62], [0, 1, .84], [0, 1, .98], [1, 2, .18], [1, 2, .34]]) { const u = f[a][0] + (f[b][0] - f[a][0]) * t, v = f[a][1] + (f[b][1] - f[a][1]) * t; lijn([u, v - 3], [u + .6, v + 3], '#b0605e'); } }); for (const q of [4, 9, 14, 19]) lijn([q, -8 + q * .1], [q + 2, 6], '#c4736a'); [[24, 24], [28, 26]].forEach(([u, v]) => lijn([u, v - 3], [u - 1, v + 3], '#b0605e'));
      // nat: glimmende druppels, en schuim over de pols
      [[6, 1], [17, -9], [27, 3], [40, 11], [52, 2], [44, -9], [-20, 4]].forEach(([u, v]) => { const [x, y] = op(u, v); p.rect(x, y, 2, 3, '#bfeaf0').rect(x, y, 1, 1, '#ffffff').rect(x, y + 3, 2, 1, '#8a5a78'); });
      [[-9, 9, 6], [-12, 1, 7], [-7, -7, 6], [-3, 4, 4], [2, -11, 4], [-17, -9, 5], [31, 30, 4], [26, -18, 4]].forEach(([u, v, r]) => { const [x, y] = op(u, v); p.schaduwbol(x, y, r, r, ['#a9c4dc', '#d3e6f0', '#f4fbff', '#ffffff'].map(K), 1, 0).rect(x - (r >> 1), y - (r >> 1), 2, 1, '#ffffff'); }); }
    if (id === 'teun') { for (let y = 0; y < H; y++) for (let x = 0; x < B; x++) { const f = F(x, y); if (!f.deel || !f.k) continue; const n = D.fbm(x / 8, y / 8, 9); if (f.deel === 'mouw') { if (n > .56 - Math.max(0, 14 - f.bij.t) * .012) p.set(x, y, D.mix(p.get(x, y), [255, 250, 238], .62)); } else if (n < .32) p.set(x, y, D.mix(p.get(x, y), [206, 134, 98], .62)); else if (R(x, y, 3) > .95) p.set(x, y, '#ffffff'); }
      const e = V[3][2]; vlek(e[0] + 2.6, e[1] - .6, 3, () => K('#dc9c86'), .1); lijn([e[0] + 2, e[1] - 2.2], [e[0] + 3, e[1] + 1.6], '#a85a58'); }
    if (id === 'prul') { if (stof > 5) V.slice(0, 2).concat([[0, Du[1], Du[2]]]).forEach(f => vlek(f[2][0] - 1, f[2][1], 5, q => D.mix(q, [38, 48, 104], .72), .7)); vlek(-14, 3, 4, () => K('#26305e'), .7); stip(-19, -2, '#26305e', 2); stip(-10, -4, '#26305e', 1); stip(-20, 5, '#3c4a8c', 1); }
    if (id === 'mina') { V.concat([Du]).forEach(f => { const e = f[2], m = f[1]; lijn([m[0] + (e[0] - m[0]) * .55, e[1] - 4], [m[0] + (e[0] - m[0]) * .35, e[1] + 4], '#8a6420'); lijn([e[0] + 1.5, e[1] - 1], [e[0] - 2, e[1] + 2], '#a87a28'); });
      for (const [u, v] of [[13, 7], [16, -8], [27, 1]]) { const [x, y] = op(u, v); [[0, -3], [3, 0], [0, 3], [-3, 0]].forEach(([a, b]) => p.rect(x + a - 1, y + b - 1, 3, 3, '#d8505c')); p.rect(x - 1, y - 1, 3, 3, '#fff0c0'); }
      vlek(42, 10, 5, () => K('#3558b8'), .6); vlek(5, -4, 3, () => K('#3558b8'), .8); vlek(-19, 1, 3, () => K('#3558b8'), .5); stip(33, 14, '#3558b8', 2); stip(24, 16, '#3558b8', 2); }
    const q = p.rand(.26).klaar(); if (!o.links) return q; const c = D.mk(B, H), g = c.getContext('2d'); g.translate(B, 0); g.scale(-1, 1); g.drawImage(q, 0, 0); return c; };

  // De schets: dezelfde maten, klein en met potlood. Alleen lijnen, een beetje arcering, en het ene ding dat je onthield.
  const SB = 44, SH = 30, schets = id => { const o = PERSOON[id], M = model(o), p = new D.Doek(SB, SH), z = .46, lood = '#5b4650', zacht = '#8d7468', op = (u, v) => [Math.round(8 + u * z), Math.round(18 - v * z)], F = (x, y) => M((x - 8) / z, (18 - y) / z), D0 = {}, dl = (x, y) => D0[x + ',' + y] ||= F(x, y);
    for (let y = 0; y < SH; y++) for (let x = 0; x < SB; x++) { const f = dl(x, y); if (!f.deel) continue; const buiten = [[1, 0], [0, 1], [-1, 0], [0, -1]].some(([a, b]) => !dl(x + a, y + b).deel), r = dl(x + 1, y), b = dl(x, y + 1), nd = q => q.deel && q.deel !== f.deel && (q.deel[0] === 'v' && f.deel[0] === 'v'); if (buiten || nd(b) || nd(r)) p.set(x, y, R(x, y, 4) > .93 ? zacht : lood); else if (id === 'prul' && f.deel !== 'arm') p.set(x, y, (x + y) % 2 ? '#8b8a96' : '#b4b0b4'); else if (id === 'mina' && f.deel !== 'arm' && (x + y) % 4 === 0) p.set(x, y, '#c79a4c'); }
    const L = (a, b, c) => { const [x0, y0] = op(...a), [x1, y1] = op(...b), m = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1); for (let i = 0; i <= m; i++) p.set(Math.round(x0 + (x1 - x0) * i / m), Math.round(y0 + (y1 - y0) * i / m), c); }, V = o.m.vingers.map(vinger);
    if (id === 'truus') { L([14, 31], [31, 22], '#c03c3c'); L([20, 22], [25, 31], '#c03c3c'); for (let i = 0; i < 16; i++) { const [x, y] = op(4 + R(i, 1) * 24, -12 + R(i, 2) * 16); p.set(x, y, '#5b4650'); } }
    if (id === 'prul') { const [x, y] = op(-9, 0); p.rect(x - 1, y - 1, 3, 3, '#33408c').rect(op(-3, 0)[0], y - 4, 1, 9, lood); }
    if (id === 'kaat') V.concat([o.m.duim]).forEach(f => { const [x, y] = op(f[2][0] + 1, f[2][1]); p.rect(x, y - 1, 2, 3, '#2b1c22'); });
    if (id === 'sjaan') { V.forEach(f => [.5, .95].forEach(t => { const [x, y] = op(f[0][0] + (f[1][0] - f[0][0]) * t, f[1][1]); p.rect(x, y, 1, 2, zacht); })); [[-6, 12, 3], [-1, -14, 2], [12, -21, 3], [44, 24, 2], [52, 28, 1]].forEach(([u, v, r]) => { const [x, y] = op(u, v); for (let a = -r; a <= r; a++) for (let b = -r; b <= r; b++) { const q = Math.hypot(a, b); if (q <= r + .3) p.set(x + a, y + b, q > r - .8 ? '#4c8fb0' : '#ffffff'); } }); }
    if (id === 'teun') { const [x, y] = op(V[3][2][0] + 3, V[3][2][1]); p.rect(x, y - 1, 2, 4, '#c03c3c'); for (let i = 0; i < 12; i++) p.set(4 + R(i, 3, 2) * 36 | 0, 1 + R(i, 4, 2) * 27 | 0, '#ffffff'); }
    if (id === 'mina') { const [x, y] = op(16, 0); p.rect(x - 1, y, 3, 1, '#c03c3c').rect(x, y - 1, 1, 3, '#c03c3c'); const [a, b] = op(45, 11); p.rect(a, b, 3, 2, '#3558b8'); L([-6, 13], [-6, -13], lood); }
    const q = p.klaar(); if (!o.links) return q; const c = D.mk(SB, SH), g = c.getContext('2d'); g.translate(SB, 0); g.scale(-1, 1); g.drawImage(q, 0, 0); return c; };

  // Tekenen kost even tijd, dus pas als iemand ernaar kijkt
  const lui = (o, r, f) => { let c; Object.defineProperty(o, r, { get: () => c ||= f(), enumerable: true }); }; D.HANDEN = {};
  for (const id in PERSOON) { const h = D.HANDEN[id] = { naam: PERSOON[id].naam, links: !!PERSOON[id].links }; lui(h, 'schets', () => schets(id)); lui(h, 'groot', () => maak(id, -99)); if (id === 'prul') { h.stand = [null, null, null, null, null, null, null, null]; [99, 66, 54, 42, 30, 18, 6, -99].forEach((n, i) => lui(h.stand, i, () => n < 0 ? h.groot : maak(id, n))); } }

  // De mand van voren, met wat er nog in ligt
  const LB = 208, LH = 148, manden = {}, mand = id => manden[id] ||= (() => { const p = new D.Doek(LB, LH), cx = 104, y0 = 75;
    for (let y = -11; y <= 11; y++) for (let x = -78; x <= 78; x++) { const r = Math.hypot(x / 78, y / 11); if (r <= 1) p.set(cx + x, y0 + y, r > .93 ? '#e0ac74' : y < -4 ? '#7d4c40' : y < 1 ? '#54313a' : '#3b2432'); }
    // doek in de mand, met de kruimels of steeltjes
    const los = (n, f) => { for (let i = 0; i < n; i++) f(cx - 62 + R(i, 1, 31) * 124 | 0, y0 - 5 + R(i, 2, 31) * 10 | 0, i); };
    if (id === 'prul') los(26, (x, y, i) => p.rect(x, y, 2 + i % 3, 2, i % 2 ? '#c88a52' : '#8f5a34').set(x, y, '#f0cb92')); if (id === 'mina') los(16, (x, y, i) => { p.rect(x, y, 4, 1, '#6fb653').rect(x + 3, y - 2, 1, 2, '#4f9a50'); if (i % 4 === 0) p.rect(x - 2, y, 3, 3, '#3b2a5e').set(x - 2, y, '#8a78b8'); }); if (id === 'kaat') los(7, (x, y) => p.rect(x, y, 4, 1, '#fffaf0').rect(x + 1, y - 1, 2, 1, '#d8ccd0')); if (id === 'teun') los(30, (x, y) => p.rect(x, y, 3, 1, '#f3e9d8')); if (id === 'truus') los(14, (x, y, i) => p.rect(x, y, 2 + i % 2, 2, '#241a2c')); if (id === 'sjaan') los(9, (x, y) => p.rect(x, y, 3, 1, '#9fd0dc'));
    for (let y = 0; y < 74; y++) { const b = 78 - y * .3; for (let x = -Math.round(b); x <= b; x++) { const voor = Math.sqrt(Math.max(0, 1 - (x / 78) ** 2)) * 11, Y = Math.round(y0 + voor + y - 1); if (Y >= LH) continue; let c; if (y < 6) c = (x + y * 2 + 400) % 9 < 1.5 ? '#7d4c40' : y < 1 ? '#f3cc92' : y < 4 ? '#c98f5a' : '#8f5a42'; else { const rij = (y - 6) / 6 | 0, kol = Math.floor((x + 400) / 11), op = (rij + kol) % 2, i = (x + 400) % 11, j = (y - 6) % 6; c = i < 1 ? '#4b2a30' : op ? j < 1 ? '#e8b87e' : j < 4 ? '#c08a58' : '#8f5a42' : j < 1 ? '#6b4038' : i > 2 && i < 9 ? '#a06a4a' : '#6b4038'; } p.set(cx + x, Y, x > b * .72 ? D.mix(K(c), [44, 20, 74], .32) : c); } }
    return p.klaar(); })();
  // achtergrond en houten rand
  const TINT = { truus: ['#4a3038', '#6b4038'], prul: ['#3c3560', '#5a4585'], kaat: ['#3f5a4c', '#5a8064'], sjaan: ['#3a4a5e', '#587288'], teun: ['#5a5470', '#7a7690'], mina: ['#2a2348', '#443a68'] }, randen = {}, lijst = id => randen[id] ||= (() => { const c = D.mk(LB + 16, LH + 16), g = c.getContext('2d'), r = (x, y, w, h, k) => { g.fillStyle = k; g.fillRect(x, y, w, h); }, w = LB + 16, h = LH + 16, [a, b] = TINT[id];
    r(1, 0, w - 2, h, '#1c0d22'); r(0, 1, w, h - 2, '#1c0d22'); r(1, 1, w - 2, h - 2, '#a86a40'); r(1, 1, w - 2, 1, '#f0b870'); r(1, 1, 1, h - 2, '#f0b870'); r(1, h - 2, w - 2, 1, '#4a2826'); r(w - 2, 1, 1, h - 2, '#4a2826'); for (let i = 0; i < 90; i++) { const boven = i & 1; r(4 + R(i, 1) * (w - 20) | 0, (boven ? 3 : h - 6) + R(i, 2) * 3 | 0, 4 + R(i, 3) * 9 | 0, 1, R(i, 4) > .5 ? '#885236' : '#c08050'); } r(6, 6, w - 12, h - 12, '#5a3228'); r(7, 7, w - 14, h - 14, '#1c0d22');
    r(8, 8, LB, LH, a); for (let y = 0; y < LH; y++) for (let x = 0; x < LB; x++) { const d = Math.hypot((x - 104) / 120, (y - 60) / 84), n = (x + y) % 2 ? .06 : -.06; if (d + n < .78) r(8 + x, 8 + y, 1, 1, b); }
    for (const [x, y] of [[2, 2], [w - 6, 2], [2, h - 6], [w - 6, h - 6]]) { r(x, y, 4, 4, '#1c0d22'); r(x + 1, y + 1, 2, 2, '#c3cad2'); } return c; })();
  // t in tellen: de hand komt met de mand van opzij in beeld. Zonder x en y staat hij midden boven, vrij van het praatvenster.
  D.toonHand = (g, id, t = 9, x = (D.W - LB - 16) / 2 | 0, y = 26) => { const h = D.HANDEN[id]; if (!h) return; const u = Math.min(1, Math.max(0, t / .45)), in1 = 1 - (1 - u) ** 3, dx = Math.round((1 - in1) * 90) * (h.links ? 1 : -1), adem = t > .5 ? Math.round(Math.sin(t * 1.7) * .7) : 0;
    g.drawImage(lijst(id), x, y); g.save(); g.beginPath(); g.rect(x + 8, y + 8, LB, LH); g.clip(); g.drawImage(mand(id), x + 8 + dx, y + 8 + adem); const st = h.stand, c = st ? st[Math.max(0, Math.min(st.length - 1, Math.floor((t - 1.3) * 9)))] : h.groot, zak = id === 'teun' && t > 1.5 ? Math.round(Math.max(0, Math.sin(t * .9)) * 3) : 0;
    g.drawImage(c, x + 8 + (h.links ? 28 : 0) + dx, y + 4 + adem + zak); g.restore(); };
})();
