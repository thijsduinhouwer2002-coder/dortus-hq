// Het karrenpad naar de akkers: een helling van linksonder naar rechtsboven. Tekent de grond, de losse stammen, de kei en de kar.
// Alles rekent in s (langs het pad, omhoog) en t (dwars, omlaag is plus). Pas getekend als het nodig is, in stukjes.
D.KARRENPAD = (() => {
  const T = D.T, n = D.fbm, W = 900, H = 540, P0 = [95, 478], U = [2 / Math.sqrt(5), -1 / Math.sqrt(5)], V = [1 / Math.sqrt(5), 2 / Math.sqrt(5)];
  const punt = (s, t = 0) => ({ x: P0[0] + s * U[0] + t * V[0], y: P0[1] + s * U[1] + t * V[1] });
  const st = (x, y) => { const a = x - P0[0], b = y - P0[1]; return { s: a * U[0] + b * U[1], t: a * V[0] + b * V[1] }; };
  const PLEK = { kar: 74, modder: 350, dun: 15, drempel: 528, hout: 604, plat: 712, hek: { x: 792, y: 100 } };
  const klem = (x, a, b) => Math.max(a, Math.min(b, x));

  // ---- de grond
  function* maakGrond(uit) {
    const p = new D.Doek(W, H), gr = ['#4b9552', '#58a453', '#68b256', '#7dc05c'].map(K), zd = ['#b98a5c', '#cfa06a', '#dfb67c', '#eecb94'].map(K), aa = ['#59364a', '#6f4450', '#87555a'].map(K), md = ['#432a36', '#573842', '#6b464a', '#84595a'].map(K), wand = ['#a07c68', '#8f6e64', '#7e5e5c', '#6a4d54'].map(K);
    // hoogte in treden, alleen naast het pad. Ruis op een grof net, dat scheelt veel tijd
    const HB = (W >> 2) + 2, net = new Float32Array(HB * ((H >> 2) + 12)), TR = [96, 232, 372, 500, 628, 748, 850], HOOG = 15;
    for (let j = 0; j < (H >> 2) + 12; j++) for (let i = 0; i < HB; i++) { const x = i * 4, y = j * 4 - 32, q = st(x, y); net[j * HB + i] = Math.abs(q.t) < 64 ? -1 : q.s + (n(x / 105, y / 80, 5) - .5) * 190 + (q.t > 0 ? 40 : -20); }
    const trede = (x, y) => { const X = x / 4, Y = (y + 32) / 4, i = X | 0, j = Y | 0, f = X - i, g = Y - j, k = j * HB + i, a = net[k], b = net[k + 1], c = net[k + HB], d = net[k + HB + 1]; if (a < 0 || b < 0 || c < 0 || d < 0) return -1; const h = (a * (1 - f) + b * f) * (1 - g) + (c * (1 - f) + d * f) * g; let q = 0; while (q < TR.length && h > TR[q]) q++; return q; };
    const plein = (x, y) => Math.min(Math.hypot((x - 770) / 78, (y - 152) / 30) - 1, Math.max(Math.abs(x - PLEK.hek.x) / 17 - 1, (y - 152) / 40)) * 26;
    uit.wand = new Uint8Array(W * H); const kaal = uit.kaal = new Uint8Array(W * H);
    for (let y = 0; y < H; y++) { for (let x = 0; x < W; x++) {
      const i = y * W + x, q = st(x, y), v = n(x / 46, y / 46, 1) + (R(x >> 1, y, 2) - .5) * .07; let c = gr[v > .62 ? 3 : v > .5 ? 2 : v > .36 ? 1 : 0];
      if (R(x, y, 3) > .985) c = gr[0]; else if (R(x, y, 4) > .99) c = K('#9ad568');
      const ruis = (n(x / 9, y / 9, 11) - .5) * 9, at = Math.abs(q.t), pt = q.s < PLEK.plat + 10 ? at + ruis - 35 : 99, pl = plein(x, y) + ruis * .8, pd = Math.min(pt, pl), akker = y < 92 && x > 508 + ruis;
      // zon op de bovenkant van de helling, koeler onderin
      c = D.mix(c, q.s > 380 ? [255, 236, 150] : [40, 96, 120], Math.min(.13, Math.abs(q.s - 380) / 3200));
      if (akker && pd > 0) { kaal[i] = 1; const r = (y + 200) % 13; c = aa[r < 3 ? 0 : r < 5 ? 2 : R(x >> 1, y, 17) > .8 ? 2 : 1]; if (y > 88) c = gr[0]; }
      if (pd < 0) { kaal[i] = 1; const z = n(x / 14, y / 14, 12); c = zd[z > .58 ? 3 : z > .38 ? 2 : 1]; if (pd > -2.2) c = zd[0]; if (R(x >> 1, y >> 1, 13) > .985) c = K('#a9785a');
        // karrensporen, met een lichte rand aan de zonkant, en gras ertussen
        if (q.s < PLEK.plat && pt < 0) { const w = Math.sin(q.s / 38) * 2, a = Math.abs(Math.abs(q.t - w) - 11); if (a < 2) c = D.mix(c, K('#8f5f48'), a < 1 ? .55 : .35); else if (a < 3.2 && q.t - w > 0 === Math.abs(q.t - w) > 11) c = D.mix(c, K('#fff0c0'), .3); if (Math.abs(q.t - w) < 4 && n(x / 12, y / 12, 55) > .56) c = gr[R(x, y, 56) > .5 ? 1 : 2]; }
      } else if (pd < 1.4) c = gr[0];
      // greppel aan weerszijden
      if (q.s > 62 && q.s < PLEK.plat - 8 && pl > 2) { const g = at + (n(x / 16, y / 16, 21) - .5) * 5; if (g > 50 && g < 65) { kaal[i] = 1; const diep = g > 53 && g < 62; c = g < 51.5 ? K('#94d066') : q.t < 0 ? (g > 61 ? gr[3] : g > 57 ? wand[(g - 57) * .8 & 3] : diep ? K(R(x >> 2, y >> 1, 22) > .6 ? '#2f5a48' : '#274a44') : gr[0]) : (g > 62 ? K('#94d066') : g < 57 ? wand[(57 - g) * .8 & 3] : diep ? K(R(x >> 2, y >> 1, 22) > .6 ? '#2f5a48' : '#274a44') : gr[0]); } }
      // modder dwars over het pad
      { const m = Math.max(Math.abs(q.s - PLEK.modder) - PLEK.dun, at - 41) + ruis * .9; if (m < 0) { const z = n(x / 7, y / 5, 61); c = md[m > -2 ? 0 : z > .62 ? 3 : z > .46 ? 2 : 1]; if (m < -3 && R(x >> 2, y, 62) > .93) c = K('#b08c88'); } else if (m < 2.5) c = D.mix(c, md[1], .45); }
      // drempel van platte stenen
      { const w = q.s - PLEK.drempel; if (at < 38 && Math.abs(w) < 6) { const k = Math.floor((q.t + 100) / 10), u = (q.t + 100) % 10, o = R(k, 3, 71); c = Math.abs(w) > 5 || u < 1 ? K('#6f5f68') : w > 2 || u < 2.2 ? K('#ddd3c6') : o > .6 ? K('#c8bab2') : K('#b0a2a6'); } }
      if (!akker && at > 66 && pl > 6) { const a = trede(x, y); if (a >= 0) { let h = 0; if (trede(x, y - HOOG) > a) { while (h < HOOG && trede(x, y - h) <= a) h++; } if (h) { uit.wand[i] = 1; c = h < 2 ? K('#a8dc74') : h < 3 ? gr[0] : wand[klem((h - 3) / 3.2 + (R(x >> 2, y >> 1, 19) > .6 ? 1 : 0) | 0, 0, 3)]; if (h > 4 && R(x >> 1, y >> 1, 20) > .95) c = K('#a98e7c'); } else if (trede(x, y - HOOG - 3) > a) c = D.mix(c, [27, 42, 99], .24); } }
      p.set(x, y, c);
    } if (y % 6 === 5) yield; }
    // plukken en bloemen
    const gras = (x, y) => { for (const [a, b] of [[0, 0], [4, 4], [4, 0], [0, 4]]) { const k = (y + b) * W + x + a; if (x < 2 || y < 2 || x > W - 7 || y > H - 7 || kaal[k] || uit.wand[k]) return false; } return Math.abs(st(x, y).s - PLEK.modder) > 22 || Math.abs(st(x, y).t) > 48; };
    for (let i = 0; i < 4600; i++) { const x = R(i, 1, 70) * W | 0, y = R(i, 2, 70) * H | 0; if (!gras(x, y)) continue; const d = R(i, 3, 70) > .5; [[0, 0], [1, 1], [2, 0], [3, 1], [1, 2], [2, 2]].forEach(([a, b]) => p.set(x + a, y + b, d ? '#3f8650' : '#94d066')); if (!d) p.set(x + 1, y + 3, '#4b9552'); }
    const bk = [['#fff4d8', '#f4b63c'], ['#f7a0b0', '#fff0c8'], ['#a9a4f0', '#fff0c8'], ['#ffd95e', '#d98a30'], ['#f4695c', '#ffe08a']];
    for (let i = 0; i < 2100; i++) { const x = R(i, 1, 171) * W | 0, y = R(i, 2, 171) * H | 0; if (!gras(x, y) || n(x / 50, y / 50, 172) < .55) continue; const f = bk[Math.floor(n(x / 90, y / 90, 173) * 5 + R(i, 4, 171) * 1.4) % 5]; p.set(x, y + 2, '#3f8650'); p.set(x, y + 3, '#3f8650'); [[0, -1], [-1, 0], [1, 0], [0, 1]].forEach(([a, b]) => p.set(x + a, y + b, f[0])); p.set(x, y, f[1]); }
    yield;
    // ---- spullen
    const dingen = [], schaduw = D.mk(W, H), sg = schaduw.getContext('2d');
    const werp = (c, x, y, ox, oy) => { const s = D.mk(c.width, c.height), g = s.getContext('2d'); g.drawImage(c, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = '#1b2a63'; g.fillRect(0, 0, s.width, s.height); sg.save(); sg.transform(1, 0, -.62, .42, x, y); sg.drawImage(s, -ox, -oy); sg.restore(); };
    const zet = (c, x, y, o = {}) => { x |= 0; y |= 0; const ox = o.ox ?? c.width >> 1, oy = o.oy ?? c.height - 2, d = { c, x: x - ox, y: y - oy, voet: o.voet ?? y, wieg: o.wieg || 0 }; dingen.push(d); if (o.schaduw !== false) werp(c, x, y - 1, ox, oy); return d; };
    const { x: hx, y: hy } = PLEK.hek; for (let x = hx - 21; x > 520; x -= 16) zet(T.hek(), x, hy); for (let x = hx + 21; x < W + 10; x += 16) zet(T.hek(), x, hy); for (const x of [hx - 14, hx + 14]) zet(T.hekpaal(), x, hy + 1);
    uit.poort = zet(T.poort(), hx, hy, { schaduw: false }); uit.poort.dicht = uit.poort.c; uit.poort.open = T.poortopen();
    for (let j = 0; j < 5; j++) for (let x = 524 + (j & 1) * 6; x < W; x += 14) if (Math.abs(x - hx) > 27) zet(T.graan((x + j) % 7), x, 30 + j * 13, { wieg: 1, schaduw: j === 4 });
    const hout = punt(PLEK.hout, -76); zet(T.stammen(), hout.x - 24, hout.y - 6); zet(T.stammen(), hout.x + 14, hout.y + 8); uit.hout = hout; zet(T.hakblok(), hout.x + 50, hout.y - 6);
    [[16, 26], [-8, 8], [8, -20]].forEach(([s, t]) => { const q = punt(s, t); zet(T.hooi(), q.x, q.y); }); uit.hooi = punt(4, 12);
    zet(T.hooiwagen(), 690, 330); zet(T.schoof(), 742, 322); zet(T.stronk(), 330, 480); zet(T.omstam(), 520, 470); zet(T.wiel(), 60, 392); zet(T.verschrikker(), 640, 82, { voet: 83 });
    // bomen: geen kruin over het pad, de greppel of de akker
    const bomen = [], soort = [0, 1, 2, 3].map(i => T.boom(i + 1)), den = [0, 1, 2].map(i => T.den(i)), roze = T.boom(7, D.ROZE), goud = T.boom(9, D.GOUD);
    const mag = (x, y, b, h) => { for (let a = -b; a <= b; a += 9) for (let k = 0; k <= h; k += 9) { const q = st(x + a, y - k); if (Math.abs(q.t) < 71 || (x + a > 505 && y - k < 112 && y > 22) || plein(x + a, y - k) < 8) return false; } return !dingen.some(d => d.x < x + b && d.x + d.c.width > x - b && d.y < y && d.voet > y - h); };
    for (let i = 0; i < 2600 && bomen.length < 120; i++) { const x = R(i, 1, 240) * W | 0, y = 30 + R(i, 2, 240) * (H + 40) | 0, rand = Math.min(x, W - x, y - 10, H - y + 50), k = rand < 70 ? 1 : n(x / 90, y / 90, 250) > .56 ? .7 : .05; if (R(i, 3, 240) > k || !mag(x, y, 27, 70) || bomen.some(b => Math.hypot(b[0] - x, (b[1] - y) * 1.5) < 31)) continue; bomen.push([x, y]); const q = R(i, 5, 241); zet(q > .94 ? roze : q > .86 ? goud : n(x / 120, y / 120, 260) > .5 ? den[i % 3] : soort[i % 4], x, y, { oy: (q <= .86 && n(x / 120, y / 120, 260) > .5 ? 78 : 74) - 5, wieg: 1 }); }
    const laag = []; for (let i = 0; i < 700 && laag.length < 46; i++) { const x = R(i, 1, 242) * W | 0, y = 20 + R(i, 2, 242) * (H - 20) | 0; if (!mag(x, y, 15, 20) || uit.wand[y * W + x] || laag.some(b => Math.hypot(b[0] - x, b[1] - y) < 40)) continue; laag.push([x, y]); const q = R(i, 4, 242); zet(q > .7 ? T.steen(i) : T.struik(i, D.GROEN, q > .5 ? '#e2553f' : q > .35 ? '#6a7fd0' : null), x, y, { wieg: q <= .7 }); }
    yield;
    dingen.sort((a, b) => a.voet - b.voet); const grond = p.klaar(), g = grond.getContext('2d'); g.globalAlpha = .3; g.drawImage(schaduw, 0, 0); g.globalAlpha = 1; Object.assign(uit, { grond, dingen, bomen, klaar: true });
  }
  let af = null, bezig = null; const wereld = {};
  const maak = () => { if (af) return af; bezig = bezig || maakGrond(wereld); while (!bezig.next().done); bezig = null; return af = wereld; };
  // vast tekenen in de loze tijd, zodat het openen niet hapert
  const klaarzetten = () => { if (af || bezig) return; bezig = maakGrond(wereld); const later = window.requestIdleCallback || (f => setTimeout(() => f({ timeRemaining: () => 6 }), 16)), door = d => { if (!bezig) return; do { if (bezig.next().done) { bezig = null; af = wereld; return; } } while (d.timeRemaining() > 5); later(door); }; later(door); };

  // ---- een stam in elke stand: bast die echt meedraait, een zaagvlak met ringen
  const BAST = ['#46303a', '#6b4038', '#845440', '#a9744a', '#c98f5a'].map(K), MOS = ['#2a6350', '#3a7f50', '#569c4e', '#7dbb52', '#aad75e'].map(K), SM = 68, TAU = Math.PI * 2;
  const stam = (b, zink = 0) => { const a = Math.round(b.a / TAU * 180) / 180 * TAU, rol = Math.round(b.rol / TAU * 28) / 28 * TAU, key = `${a}|${rol}|${zink}`; if (b.key === key) return b.beeld; b.key = key; b.beeld = b.beeld || D.mk(SM, SM);
    const p = new D.Doek(SM, SM), c = Math.cos(a), s = Math.sin(a), r = b.r, L = b.L, voor = s >= 0 ? 1 : -1, plat = r * (.34 + .42 * Math.abs(s)), M = SM / 2;
    for (let y = 0; y < SM; y++) for (let x = 0; x < SM; x++) { const X = x - M, Y = y - M + 4 - zink * 4, u = (X * c + Y * s) * voor, v = X * -s + Y * c; if (Math.abs(v) > r || Math.abs(u) > L + plat) continue;
      // half weggezakt: de zijkanten en het eind zitten onder de modder of het gras
      if (zink && (Math.abs(v) > r * (.98 - zink * .34 + (D.noise(u / 4 + 30, v > 0 ? 3 : 9, b.nr) - .5) * .5) || zink === 1 && u > L + plat * .35 || u < -L + 3 + D.noise(v, 5, b.nr) * 4)) continue;
      const w = v / r, e = (u - L) / plat; if (e * e + w * w <= 1) { const q = Math.hypot(e, w), h = ((Math.atan2(w, e) - rol) % TAU + TAU) % TAU; p.set(x, y, q > .8 ? '#8f5a42' : h < .3 && q > .15 ? '#a86f4a' : (q * 4.2 | 0) & 1 ? '#d9a86c' : '#f0cb92'); continue; }
      if (u > L) continue; if (u < -L) { const e2 = (u + L) / plat; if (e2 * e2 + w * w > 1) continue; }
      const nz = Math.sqrt(1 - w * w), th = ((Math.asin(w) - rol) % TAU + TAU) % TAU, li = s * w * .5 - c * w * .68 + nz * .55, kr = (R(Math.floor(u / 5 + 40 + (th * 3 | 0) * .7), th * 3 | 0, b.nr) - .5) * .5, k = klem((li + kr + .55) / 1.5 * 5 | 0, 0, 4);
      const mos = th > .5 && th < 2.1 && D.noise(u / 6 + 9, th * 2, b.nr) > .5, kaalplek = th > 3.5 && th < 4.4 && u > -L * .5 && u < -L * .05; p.set(x, y, mos ? MOS[k] : kaalplek ? (k > 2 ? '#f0cb92' : '#d9a86c') : BAST[k]); }
    p.rand(zink ? .5 : .32); if (!zink) for (let y = 0; y < SM; y++) for (let x = 0; x < SM; x++) { const X = x - M - 5, Y = y - M - 3, u = X * c + Y * s, v = X * -s + Y * c; if (Math.abs(u) < L + 2 && Math.abs(v) < r && !p.d[(y * SM + x) * 4 + 3]) p.set(x, y, [27, 42, 99], 72); }
    b.beeld.getContext('2d').putImageData(new ImageData(p.d, SM, SM), 0, 0); return b.beeld; };

  // de kei: een bol die draait zoals hij rolt
  const MOSS = ['#3c4a58', '#4d6260', '#667c68', '#839a78', '#a6b890'].map(K), STEEN = ['#454a68', '#5d6480', '#7e869b', '#a3abb5', '#c9d0cc'].map(K), draai = (m, ax, ay, h) => { const c = Math.cos(h), s = Math.sin(h), d = 1 - c, r = [c + ax * ax * d, ax * ay * d, ay * s, ax * ay * d, c + ay * ay * d, -ax * s, -ay * s, ax * s, c]; return [0, 1, 2].flatMap(i => [0, 1, 2].map(j => r[i * 3] * m[j] + r[i * 3 + 1] * m[3 + j] + r[i * 3 + 2] * m[6 + j])); };
  const kei = (b, zink = 0) => { const key = b.mat.map(v => Math.round(v * 9)).join() + zink; if (b.key === key) return b.beeld; b.key = key; b.beeld = b.beeld || D.mk(36, 34); const p = new D.Doek(36, 34), r = b.r, m = b.mat;
    for (let y = -r; y <= r * (zink ? .1 : 1); y++) for (let x = -r; x <= r; x++) { const a = x / r, e = y / r, q = a * a + e * e; if (q > 1) continue; const z = Math.sqrt(1 - q), X = m[0] * a + m[3] * e + m[6] * z, Y = m[1] * a + m[4] * e + m[7] * z, Z = m[2] * a + m[5] * e + m[8] * z, t = D.noise(X * 2.2 + 20, Y * 2.2 + Z * 5 + 20, 7), k = klem((-a * .5 - e * .68 + z * .52 + (t - .5) * .8 + .6) / 1.55 * 5 | 0, 0, 4); p.set(17 + x, 15 + y + zink * 5, Math.abs(t - .42) < .035 ? STEEN[Math.max(0, k - 2)] : X > .55 && t > .5 ? MOSS[k] : t > .64 ? STEEN[Math.min(4, k + 1)] : STEEN[k]); }
    p.rand(.34); if (!zink) for (let y = 0; y < 34; y++) for (let x = 0; x < 36; x++) if (Math.hypot((x - 22) / 13, (y - 25) / 6) < 1 && !p.d[(y * 36 + x) * 4 + 3]) p.set(x, y, [27, 42, 99], 72); b.beeld.getContext('2d').putImageData(new ImageData(p.d, 36, 34), 0, 0); return b.beeld; };

  // ---- de kar van Teun, met de bomen omhoog. helt is de schuinte: .5 op de helling, 0 bovenaan
  const karren = {}, wielen = []; const bak = steun => doe(78, 50, p => {
    for (let i = 0; i < 26; i++) p.rect(75 - i - 1, 32 - (i >> 3), 1, 3, i % 9 === 8 ? '#6b4038' : '#a86f4a').set(75 - i - 1, 32 - (i >> 3), '#e0ac74'); if (steun) p.rect(63, 34, 3, 13, '#7d4c40').rect(63, 34, 1, 13, '#b67e54'); p.rect(74, 31, 3, 5, '#4b4560');
    const t = ['#9a8470', '#cdb79a', '#ead9bd', '#fbf0d8'].map(K); [[41, 13, 9, 8, 1], [11, 14, 8, 7, 2], [26, 9, 10, 8, 3]].forEach(([x, y, a, b, s]) => { p.schaduwbol(x, y, a, b, t, s, .06); p.rect(x - 3, y - b - 1, 6, 3, '#ead9bd').rect(x - 3, y - b + 1, 6, 1, '#8f5a34').rect(x - 2, y, 4, 4, '#b98036').rect(x - 1, y + 1, 2, 2, '#ead9bd'); });
    p.rect(2, 17, 51, 17, '#a86f4a').rect(2, 17, 51, 1, '#f3cc92').rect(2, 18, 51, 1, '#dba66c').rect(2, 22, 51, 1, '#7d4c40').rect(2, 23, 51, 1, '#c98f5a').rect(2, 28, 51, 1, '#7d4c40').rect(2, 29, 51, 1, '#c98f5a').rect(2, 33, 51, 2, '#6b4038'); for (const x of [3, 26, 49]) p.rect(x, 17, 3, 17, '#6c728c').rect(x, 17, 1, 17, '#a3abb5').rect(x + 1, 19, 1, 1, '#2a2140').rect(x + 1, 31, 1, 1, '#2a2140');
    for (let i = 0; i < 16; i++) p.rect(7 + R(i, 1, 77) * 40 | 0, 19 + R(i, 2, 77) * 12 | 0, 2 + (i & 1), 1, i & 1 ? '#f3e9d8' : '#8f5a42'); });
  const kar = (steun, helt) => { const h = Math.round(helt * 8) / 8, k = steun + '|' + h; if (karren[k]) return karren[k]; const b = bak(steun), c = D.mk(78, 104), g = c.getContext('2d'); for (let x = 0; x < 78; x++) g.drawImage(b, x, 0, 1, 50, x, 27 - Math.round((x - 25) * h), 1, 50); return karren[k] = c; };
  const wiel = rol => { const f = ((Math.round(rol / (Math.PI / 4) * 8) % 8) + 8) % 8; if (wielen[f]) return wielen[f]; const h = f / 8 * Math.PI / 4; return wielen[f] = doe(30, 30, p => { for (let y = -14; y <= 14; y++) for (let x = -14; x <= 14; x++) { const r = Math.hypot(x, y), a = ((Math.atan2(y, x) - h) / (Math.PI / 4) % 1 + 1) % 1, s = Math.min(a, 1 - a) * Math.PI / 4 * r; if (r < 13.3 && r > 11.7) p.set(15 + x, 15 + y, x + y < 0 ? '#8a90a6' : '#4b4f68'); else if (r <= 11.7 && r > 8.8) p.set(15 + x, 15 + y, x + y < -4 ? '#dba66c' : x + y < 6 ? '#a86f4a' : '#7d4c40'); else if (r <= 3) p.set(15 + x, 15 + y, r < 1.3 ? '#c9d0cc' : '#4b4560'); else if (r <= 8.8) p.set(15 + x, 15 + y, s < 1 ? '#c08a58' : '#3b2432'); } }); };
  return { W, H, U, V, PLEK, punt, st, maak, klaarzetten, stam, SM, kei, draai, kar, wiel };
})();
