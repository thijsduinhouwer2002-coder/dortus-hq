// De trap naar de heuvel, langs het raadhuis naar de noordrand, en de horizon: toren, molenwieken en de hoge bosrand over de rivier.
// Past D.wereld van buitenaf aan. Open en dicht gaat met w.zetUit('heuvel', true of false), net als bij akkers en haven.
// Dicht tot en met dag 15: heel, met een hekje ervoor. Daarna: in stukken, met een touw ervoor. Open: zes treden, S.trap_krom[0] is de onderste.
(() => {
  let vers = true;                            // waar tot de loopkaart is bijgewerkt
  const w = D.wereld, K = D.kleur, R = D.hash, n = D.fbm, S = () => D.S || {}, X = 894, open = () => !vers && !!w.uitgang.heuvel.open;               // X is het midden van de trap
  const PAD = [[866, 486], [872, 430], [884, 360], [889, 290], [896, 190], [X, 130], [X, -12]];

  // ---- bomen die in de weg staan. De roze naast het raadhuis schuift een stukje op, zodat het paar blijft
  const isBoom = (d, x, y) => d.voet === y && d.x + (d.c.width >> 1) === x && d.c.height > 60, boom = (x, y) => w.dingen.find(d => isBoom(d, x, y));
  const vakVan = (x, y) => w.bots.findIndex(b => b[0] === x - 6 && b[1] === y - 8 && b[2] === 12 && b[3] === 8);
  const oud = [], kap = (x, y) => { const d = boom(x, y), i = vakVan(x, y); if (!d) return null; oud.push([d.c, x, y]); w.dingen.splice(w.dingen.indexOf(d), 1); if (i >= 0) w.bots.splice(i, 1); return d; };
  const roos = kap(909, 322); if (roos) { roos.x += 19; w.dingen.push(roos); w.bots.push([922, 314, 12, 8]); }

  // ---- grond: het pad, en gras zonder de schaduw van bomen die er niet meer staan. Zelfde regels als in 20-wereld.js
  const GX = 832, GB = 150, GH = 496, tussen = (px, py, a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], t = Math.max(0, Math.min(1, ((px - a[0]) * dx + (py - a[1]) * dy) / (dx * dx + dy * dy))); return Math.hypot(px - a[0] - t * dx, py - a[1] - t * dy); };
  const padAf = (x, y) => { let m = 1e9; for (let i = 1; i < PAD.length; i++) m = Math.min(m, tussen(x, y, PAD[i - 1], PAD[i])); return m; }, plein = (x, y) => Math.hypot((x - 810) / 114, (y - 512) / 62);
  const slagen = lijst => { const c = D.mk(GB, GH), g = c.getContext('2d', { willReadFrequently: true }); for (const [b, x, y] of lijst) { const s = D.mk(b.width, b.height), q = s.getContext('2d'); q.drawImage(b, 0, 0); q.globalCompositeOperation = 'source-in'; q.fillRect(0, 0, s.width, s.height); g.setTransform(1, 0, -.62, .4, x - GX, y - 1); g.drawImage(s, -(b.width >> 1), 5 - b.height); }
    g.setTransform(1, 0, 0, 1, -GX, 0); g.beginPath(); g.moveTo(865, 300); g.lineTo(899, 288); g.lineTo(903, 241.7); g.lineTo(869, 234.2); g.fill(); return g.getImageData(0, 0, GB, GH).data; };
  { const weg = slagen(oud), bos = slagen(w.dingen.filter(d => d.wieg && d.c.height > 60 && d.voet < 520 && d.x > 750 && d.x < 1000).map(d => [d.c, d.x + (d.c.width >> 1), d.voet]));
    const gr = ['#4b9552', '#58a453', '#68b256', '#7dc05c'].map(K), zd = ['#b98a5c', '#cfa06a', '#dfb67c', '#eecb94'].map(K), blauw = K('#1b2a63'), nu = w.schoon.getContext('2d').getImageData(GX, 0, GB, GH).data;
    // plukken en bloemen, eerst zonder en dan met het nieuwe pad (los = alleen waar ze blijven staan)
    const plukken = metPad => { const u = new Array(GB * GH), zet = (x, y, k) => { x -= GX; if (x >= 0 && y >= 0 && x < GB && y < GH) u[y * GB + x] = k; }, buiten = (x, y) => x < GX - 5 || x > GX + GB + 2 || y > GH + 2 || y < 3 || plein(x, y) <= 1.1 || Math.min(Math.abs(x - 810), 99) <= 17 || (metPad && padAf(x, y) <= 17);
      for (let i = 0; i < 15000; i++) { const x = R(i, 1, 70) * w.W | 0; if (x < GX - 5 || x > GX + GB + 2) continue; const y = R(i, 2, 70) * w.H | 0; if (buiten(x, y)) continue; const d = R(i, 3, 70) > .5; for (const [a, b] of [[0, 0], [1, 1], [2, 0], [3, 1], [1, 2], [2, 2]]) zet(x + a, y + b, d ? '#3f8650' : '#94d066'); if (!d) zet(x + 1, y + 3, '#4b9552'); }
      const bk = [['#fff4d8', '#f4b63c'], ['#f7a0b0', '#fff0c8'], ['#a9a4f0', '#fff0c8'], ['#ffd95e', '#d98a30'], ['#f4695c', '#ffe08a']];
      for (let i = 0; i < 6200; i++) { const x = R(i, 1, 71) * w.W | 0; if (x < GX - 5 || x > GX + GB + 2) continue; const y = R(i, 2, 71) * w.H | 0; if (buiten(x, y) || n(x / 50, y / 50, 72) < .56) continue; const f = bk[Math.floor(n(x / 90, y / 90, 73) * 5 + R(i, 4, 71) * 1.4) % 5]; zet(x, y + 2, '#3f8650'); zet(x, y + 3, '#3f8650'); for (const [a, b] of [[0, -1], [-1, 0], [1, 0], [0, 1]]) zet(x + a, y + b, f[0]); zet(x, y, f[1]); } return u; };
    const was = plukken(false), wordt = plukken(true), p = new D.Doek(GB, GH);
    for (let j = 0; j < GH; j++) for (let i = 0; i < GB; i++) { const q = j * GB + i, x = GX + i, y = j, a0 = weg[q * 4 + 3], a1 = bos[q * 4 + 3], af = padAf(x, y); if (af > 22 && !a0 && !a1) continue; const pl = (plein(x, y) - 1) * 60; if (pl < 6) continue;
      const v = n(x / 46, y / 46, 1) + (R(x >> 1, y, 2) - .5) * .07; let b = gr[v > .62 ? 3 : v > .5 ? 2 : v > .36 ? 1 : 0]; if (R(x, y, 3) > .985) b = gr[0]; else if (R(x, y, 4) > .99) b = K('#9ad568');
      let s = a1 / 255, c = wordt[q] ? K(wordt[q]) : b;
      if (!a0) { const o = was[q] ? K(was[q]) : b; let t = 0, m = 0; for (let k = 0; k < 3; k++) { const e = blauw[k] - o[k]; t += (nu[q * 4 + k] - o[k]) * e; m += e * e; } s = Math.max(s, Math.min(1, Math.max(0, t / m / .3))); }   // de schaduw die er al lag, blijft liggen
      if (af < 20) { const pd = af + (n(x / 9, y / 9, 11) - .5) * 9 - 11; if (pd < 0) { const z = n(x / 14, y / 14, 12); c = zd[pd > -2.2 ? 0 : z > .58 ? 3 : z > .38 ? 2 : 1]; if (R(x >> 1, y >> 1, 13) > .985) c = K('#a9785a'); } else if (pd < 1.4) c = gr[0]; }
      p.set(i, j, D.mix(c, blauw, s * .3)); }
    const c = p.klaar(); w.schoon.getContext('2d').drawImage(c, GX, 0); const g = w.grond.getContext('2d'); g.drawImage(c, GX, 0);
    // het begin van het pad heeft ook een beetje slijm gekregen, net als de andere paden bij het plein
    g.globalAlpha = .55; for (const [x, y, l] of [[872, 440, 8], [874, 418, 6], [879, 380, 10], [885, 330, 6]]) { g.fillStyle = '#e0509c'; g.fillRect(x - (l >> 1), y, l, 3); g.fillRect(x - (l >> 1) + 1, y - 1, l - 2, 5); g.fillStyle = '#ffbcd0'; g.fillRect(x - (l >> 1) + 2, y, 2, 1); } g.globalAlpha = 1; }

  // ---- de trap: zes treden tussen twee wallen van keien. Ligt plat, dus Gloop loopt eroverheen
  const TB = 72, TH = 88, TX = X - 36, TY = 32, KEI = ['#454a68', '#5d6480', '#7e869b', '#a3abb5', '#c9d0cc'].map(K);
  const plaat = (p, cx, y, b, helling, i, dik = 0) => { for (let x = -b; x <= b; x++) { const v = Math.round(x * helling), k = R(x + 60 >> 3, i, 311); for (let t = 0; t < 11; t++) { const zij = Math.abs(x) >= b, c = t === 0 ? '#e6e4d8' : t < 7 + dik ? (R(x >> 1, t + i * 9, 312) > .9 ? '#a9a5aa' : t === 1 || k > .66 ? '#cfcbc4' : k > .3 ? '#c2bdba' : '#b7b1b2') : t < 10 ? (t === 7 + dik ? '#8d8a9c' : '#747489') : '#474760'; p.set(cx + x, y + v + t, zij ? (x < 0 ? '#d9d6cc' : '#5f6079') : c); } } };
  const barst = (p, x, y) => [[0, 1], [1, 2], [1, 3], [2, 4], [1, 5], [2, 6], [3, 7], [3, 8]].forEach(([a, b]) => p.set(x + a, y + b, '#5a5870'));
  const teken = (stuk, krom) => { const c = doe(TB, TH, p => {
    for (let y = 2; y < 78; y++) for (let x = 12; x < 60; x++) { const z = n(x / 7, y / 5, 313); p.set(x, y, stuk ? (z > .62 ? '#a87e58' : z > .42 ? '#96694a' : '#7d5540') : z > .5 ? '#7d5a4a' : '#6b4a44'); }
    if (stuk) { // geulen in de aarde, en wat er van de treden over is
      for (const [x, y, l] of [[22, 12, 12], [46, 22, 16], [30, 40, 14], [50, 52, 12], [20, 56, 14]]) for (let i = 0; i < l; i++) p.rect(x + Math.round(Math.sin(i * .6) * 1.4), y + i, 2, 1, '#5f4038');
      [[36, 4, 15, .04, 5], [26, 16, 8, -.3, 4], [48, 19, 6, .4, 4], [44, 32, 11, .22, 3], [22, 38, 5, .5, 2], [30, 50, 10, -.24, 1], [52, 51, 4, -.5, 1], [40, 64, 9, .3, 0]].forEach(([x, y, b, h, i]) => plaat(p, x, y, b, h, i)); barst(p, 34, 4); barst(p, 44, 33);
      [[20, 66, 5, 4], [56, 66, 4, 3], [28, 75, 4, 3], [50, 77, 5, 4], [36, 29, 3, 2], [17, 28, 3, 3], [55, 40, 3, 3], [40, 47, 2, 2]].forEach(([x, y, a, b], i) => p.schaduwbol(x, y, a, b, KEI, i + 40, .3));
    } else for (let i = 5; i >= 0; i--) { const h = krom[i], y = 65 - i * 12, b = 22 - (i >> 1); if (h === 1) { plaat(p, 34, y + 1, b - 1, -.13, i); barst(p, 44, y - 1); } else if (h >= 4) { plaat(p, 38, y + 1, b - 1, .13, i); barst(p, 26, y - 1); } else plaat(p, 36, y, b, 0, i, h === 3 ? 1 : 0); }
    for (const [k, x] of [[0, 9], [1, 63]]) for (let i = 0; i < 8; i++) { const a = 6 + R(i, k, 314) * 2, y = 8 + i * 10; p.schaduwbol(x + (R(i, k, 315) - .5) * 4, y, a, 6 + R(i, k, 316) * 1.5, KEI, i + k * 9, .3); }
    for (let i = 0; i < 26; i++) { const k = i & 1, x = (k ? 57 : 3) + R(i, 1, 317) * 11 | 0, y = 6 + R(i, 2, 317) * 74 | 0; p.rect(x, y, 2, 2, i % 3 ? '#569c4e' : '#7dbb52').set(x + 1, y - 1, '#94d066'); } }); const g = c.getContext('2d'); g.clearRect(15, 0, 42, 2); g.clearRect(16, 78, 40, 2); return c; };
  const beelden = {}, KROM = [2, 3, 1, 2, 3, 2], RECHT = [2, 3, 2, 2, 3, 2], welke = () => { const stuk = D.trapstuk?.() || !open() && S().dag >= 16, l = stuk ? null : S().trap_krom, krom = !open() && S().dag < 16 ? RECHT : Array.isArray(l) && l.length ? KROM.map((v, i) => l[i] || 2) : KROM, k = stuk ? 'stuk' : krom.join(''); return beelden[k] || (beelden[k] = teken(stuk, krom)); };
  const paal = (p, x, y, h) => p.rect(x, y, 6, h, '#855340').rect(x, y, 2, h, '#c08a58').rect(x + 5, y, 1, h, '#6b4038').rect(x - 1, y, 8, 2, '#e0ac74');
  const hekje = doe(62, 36, p => { for (const y of [13, 23]) p.rect(6, y, 50, 4, '#b67e54').rect(6, y, 50, 1, '#e0ac74').rect(6, y + 3, 50, 1, '#7d4c40'); for (let x = 12; x < 50; x += 8) p.rect(x, 9, 4, 22, '#a8724e').rect(x, 9, 1, 22, '#e0ac74').rect(x + 3, 9, 1, 22, '#7d4c40').rect(x + 1, 8, 2, 1, '#f3cc92'); paal(p, 3, 5, 29); paal(p, 53, 5, 29); p.rect(50, 17, 4, 5, '#7e869b').rect(50, 17, 4, 1, '#c9d0cc').set(51, 19, '#3a2a4c');
    p.rect(17, 10, 27, 13, '#7d4c40').rect(18, 11, 25, 11, '#eadcb8').rect(18, 11, 25, 1, '#fff4d8').rect(18, 21, 25, 1, '#c4ab84'); const L = { L: ['x..', 'x..', 'x..', 'x..', 'xxx'], a: ['...', '.xx', 'x.x', 'x.x', '.xx'], t: ['.x.', 'xxx', '.x.', '.x.', '.xx'], e: ['...', '.x.', 'xxx', 'x..', '.xx'], r: ['...', 'x.x', 'xx.', 'x..', 'x..'], '.': ['...', '...', '...', '...', 'x..'] }; [...'Later.'].forEach((k, i) => p.tekst(20 + i * 4 - (i > 4 ? 1 : 0), 14, L[k], { x: '#3a2a4c' })); });
  const touw = doe(62, 32, p => { paal(p, 3, 6, 24); paal(p, 53, 4, 26); for (let x = 7; x < 56; x++) { const y = Math.round(12 + Math.sin((x - 7) / 48 * Math.PI) * 7); p.rect(x, y, 1, 2, x % 4 < 2 ? '#f3e6c8' : '#dcc9a0').set(x, y + 2, '#a08a68'); } for (const [x, y] of [[2, 11], [52, 10]]) p.rect(x, y, 8, 2, '#f3e6c8').rect(x, y + 2, 8, 1, '#c8b088').rect(x, y + 3, 8, 1, '#f3e6c8'); p.rect(56, 15, 2, 8, '#f3e6c8').rect(55, 22, 2, 2, '#dcc9a0'); });
  const slag = c => { const s = D.mk(c.width + 26, 20), q = s.getContext('2d'); q.setTransform(1, 0, -.62, .42, 16, 18); q.drawImage(c, -(c.width >> 1), 2 - c.height); q.setTransform(1, 0, 0, 1, 0, 0); q.globalCompositeOperation = 'source-in'; q.fillStyle = 'rgba(27,42,99,.3)'; q.fillRect(0, 0, s.width, s.height); return s; };
  const voorop = { hek: [hekje, slag(hekje)], touw: [touw, slag(touw)] }, soort = () => S().dag >= 16 ? 'touw' : 'hek';
  const levend = (o, velden) => { for (const k in velden) Object.defineProperty(o, k, { get: velden[k], set: () => { }, enumerable: true }); w.dingen.push(o); };
  levend({ x: TX, y: TY, voet: 1.5, wieg: 0, huis: 1, naam: 'heuveltrap' }, { c: welke });
  levend({ x: X - 44, y: 97, voet: 2, wieg: 0, naam: 'heuvelslag' }, { c: () => voorop[soort()][1], weg: () => open() });
  levend({ x: X - 31, y: 82, voet: 114, wieg: 0, naam: 'heuvelhek' }, { c: () => voorop[soort()][0], weg: () => open() });
  // de wallen zijn altijd dicht, de trap zelf alleen als de heuvel dicht is
  w.bots.push([TX + 2, 32, 13, 80], [TX + 57, 32, 13, 80]);
  w.uitgang.heuvel = { x: X, y: 136, open: true, wat: [{ d: {}, s: {}, vak: [TX + 2, 40, 68, 74], open: false }] };
// De loopkaart opnieuw uitrekenen kost ruim 100 ms. Dat gebeurt een keer, op het titelscherm, of eerder als iemand hem in deze strook nodig heeft.
  { const eigen = {}; const reken = () => { if (!vers) return; vers = false; Object.assign(w, eigen); w.zetUit('heuvel', false); };
    const strook = (x, y) => x > 840 && x < 950 && y < 440;      // daarbuiten is de oude kaart precies gelijk, dus die mag zolang antwoorden
    for (const k of ['vast', 'pad', 'zetUit']) eigen[k] = w[k];
    { const kern = eigen.vast; w.extra = []; /* wat er maar op sommige dagen staat: w.extra.push((x, y) => dicht) */ eigen.vast = (x, y) => kern(x, y) || w.extra.some(f => f(x, y)); }
    w.zetUit = (...a) => { reken(); return eigen.zetUit(...a); }; w.vast = (x, y) => { if (strook(x, y)) reken(); return eigen.vast(x, y); };
    w.pad = (...a) => { const r = eigen.pad(...a); if (!vers || r && !strook(a[0], a[1]) && !strook(a[2], a[3]) && !r.some(q => strook(...q))) return r; reken(); return eigen.pad(...a); };
    setTimeout(reken, 200); }

  // ---- de horizon. Alles een beetje in de nevel, achter de voorste bomen, en ver buiten waar je kunt lopen
  const NEVEL = K('#5f8f8e'), ver = (c, t = .42) => { const g = c.getContext('2d'); g.globalCompositeOperation = 'source-atop'; g.globalAlpha = t; g.fillStyle = `rgb(${NEVEL})`; g.fillRect(0, 0, c.width, c.height); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; return c; };
  const horizon = (c, x, y, voet, extra = {}) => w.dingen.push({ c, x, y, voet, wieg: 0, huis: 1, naam: 'horizon', ...extra });
  horizon(ver(doe(34, 74, p => { // de oude toren: spits met een hap eruit, twee galmgaten
    for (let y = 0; y < 22; y++) { const b = 1 + y * .62; for (let x = Math.ceil(-b); x <= b; x++) { if (x > 3 && y > 9 && y < 16 && x + y > 15) continue; p.set(17 + x, 4 + y, y % 5 === 4 ? '#3f3f5c' : x < -b * .3 ? '#8886a6' : x > b * .45 ? '#4d4a6c' : '#66648a'); } }
    p.rect(16, 1, 2, 4, '#5a5870'); for (let y = 26; y < 58; y++) for (let x = 6; x < 28; x++) p.set(x, y, y % 6 === 5 || (x + (y / 6 | 0) * 4) % 8 === 0 ? '#7a7488' : x < 11 ? '#d6cfc4' : x > 22 ? '#8e8798' : '#b3aab0'); p.rect(4, 26, 26, 2, '#d6cfc4').rect(4, 28, 26, 1, '#6c6580'); for (const x of [11, 19]) p.rect(x, 33, 5, 9, '#3a3654').rect(x + 1, 32, 3, 1, '#3a3654'); })), 984, 1, 78);
  { const wiek = 12, blad = [...Array(wiek)].map((_, k) => ver(doe(52, 74, p => { // de molen: kap en romp staan stil, de wieken draaien een kwart in twaalf beelden
      for (let y = 26; y < 72; y++) { const b = 8 + (y - 26) * .12; for (let x = Math.ceil(-b); x <= b; x++) p.set(26 + x, y, y % 7 === 6 ? '#8f7c78' : x < -b * .35 ? '#efe3cc' : x > b * .45 ? '#a8968e' : '#d2c2b0'); } p.schaduwbol(26, 23, 10, 7, ['#4d3338', '#6d4c48', '#8c685a', '#ab8872'].map(K), 3, 0);
      for (let q = 0; q < 4; q++) { const h = (q + k / wiek) * Math.PI / 2, c = Math.cos(h), s = Math.sin(h); for (let r = 2; r < 23; r += .5) { if (r > 6) for (let z = 1; z < 6; z += .5) p.set(26 + c * r - s * z, 25 + s * r + c * z, (r | 0) % 4 === 0 || z > 5 ? '#a8724e' : '#f6ecd6'); p.set(26 + c * r, 25 + s * r, '#6b4038'); } } p.rect(25, 24, 3, 3, '#54313a'); }), .34));
    const m = { x: 8, y: 262, voet: 350, wieg: 0, huis: 1, naam: 'horizon' }; levend(m, { c: () => blad[Math.floor((S().t || 0) * 1.6) % wiek] }); }
  { const DEN = ['#16383f', '#1d4b47', '#27614c', '#3a7a50', '#559550'].map(K), hoog = [0, 1].map(s => ver(doe(56, 112, p => { for (let l = 5; l >= 0; l--) { const br = 9 + l * 3.1; for (let y = 0; y < 27; y++) { const b = br * y / 27 + 1 + (y % 4 === 3 ? 1.5 : 0); for (let x = Math.ceil(-b); x <= b; x++) p.set(28 + x, 2 + l * 16 + y, DEN[Math.max(0, Math.min(4, Math.floor((.75 - x / br * .5 - y / 27 * .5 + (R(x, y >> 1, s * 7 + l + 320) - .5) * .4 - (y > 23 ? .2 : 0)) * 5)))]); } } }), .3));
    [[1712, 112], [1737, 143], [1708, 186], [1734, 247], [1712, 277], [1736, 340], [1712, 397], [1737, 698], [1712, 736], [1734, 773], [1708, 814], [1736, 860], [1712, 905], [1735, 950]].forEach(([x, y], i) => horizon(hoog[i & 1], x - 28, y - 104, y)); }
  w.dingen.sort((a, b) => a.voet - b.voet);
})();
