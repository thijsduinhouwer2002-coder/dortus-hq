// Tekeningen die alleen de intro nodig heeft: Gloop in alle maten, een kleine Mina, open deuren, en de vijver die leegloopt.
// Alles op de gewone pixelmaat van het dorp, met dezelfde kleuren en dezelfde rand. Niets wordt uitgerekt.
D.INTROBEELD = (() => {
  const K = D.kleur, w = D.wereld, ROZE = ['#7a1f6e', '#ad2f86', '#e0509c', '#ff80b4', '#ffbcd0'].map(K), BLAUW = ['#2f5f8c', '#3b7fa8', '#4893b4', '#5fb0c2', '#a8dce0'].map(K), mem = {};
  // b: halve breedte, h: hoogte, f: golf door zijn lijf (0 tot 6), oog: 0 open, 1 dicht, 2 links, 3 rechts, 5 blij. water: 0 tot 1, hoe vol hij zit. dun: doorzichtig
  const slijm = ({ b, h, f = 0, oog = 0, water = 0, dun = 0, kant = 0 }) => { const n = Math.floor(f * 2) % 12, key = [b, h, n, oog, Math.round(water * 12), dun, kant].join(); if (mem[key]) return mem[key];
    const a = n / 12 * Math.PI * 2, s = Math.sin(a), hh = Math.round(h - s * Math.max(1, h * .05)), bw = b + s * Math.max(.7, b * .04), m = Math.ceil(b * 1.12) + 6, p = new D.Doek(m * 2, h + 12), cx = m, bot = h + 7, top = bot - hh, vol = 1 - water * .86;
    const breed = v => v < .55 ? Math.sqrt(1 - (1 - v / .55) ** 2) * bw * .88 : bw * (.88 + (v - .55) * .3), scheef = v => Math.sin(a + 1) * (1 - v) * b * .06 + kant * (1 - v) * 1.4;
    for (let y = 0; y <= hh; y++) { const v = y / hh, B = Math.round(breed(v)), o = scheef(v), nat = water > .02 && v > vol + Math.sin(a) * .01; for (let x = -B; x <= B; x++) { const q = x / bw, li = .82 - v * .55 - q * .38; let k = li > .92 ? 4 : li > .66 ? 3 : li > .38 ? 2 : li > .14 ? 1 : 0; if (v > .94) k = Math.max(0, k - 1); let c = ROZE[k]; const rand = B - Math.abs(x); if (nat && rand > b * .07 && v < .97) c = D.mix(ROZE[k], v - vol < 1.6 / hh ? BLAUW[4] : BLAUW[k], .8); p.set(cx + Math.round(x + o), top + y, c, dun && rand > 1 && y > 1 ? 255 - dun * 45 : 255); } }
    for (let i = 0; i * 4 < b * 2 - 3; i++) p.rect(cx - b + 1 + i * 4, bot, 2 + (i & 1), 1 + ((n / 2 + i * 2) % 6 < 2 ? 1 : 0), ROZE[1]);
    const g = b / 9, gl = Math.max(2, Math.round(g * 2.6)); p.rect(cx - Math.round(b * .52), top + Math.round(h * .13), gl, Math.max(1, Math.round(g * .8)), '#fff0f4').rect(cx - Math.round(b * .66), top + Math.round(h * .19), Math.max(1, Math.round(g * .8)), Math.max(2, Math.round(g * 1.6)), '#fff0f4');
    // gezicht: ogen groeien minder hard mee dan zijn lijf, dan blijft hij Gloop
    const ew = b < 8 ? 3 : b < 12 ? 5 : b < 24 ? 7 : 10, eh = b < 8 ? 4 : b < 12 ? 7 : b < 24 ? 9 : 14, af = b < 8 ? 1 : b < 12 ? 2 : b < 24 ? 5 : 12, ey = top + Math.round(h * (b < 12 ? .26 : .24)), ox = Math.round(scheef(.3)) + kant * 2, pu = Math.max(2, Math.round(ew * .55)), dx = oog === 2 ? -1 : oog === 3 ? 1 : 0;
    for (const z of [-1, 1]) { const x = cx + ox + (z < 0 ? -ew - (af >> 1) : (af + 1) >> 1); if (oog === 1) { p.rect(x, ey + eh - 3, ew, 1, ROZE[0]); if (ew > 6) p.rect(x + 1, ey + eh - 2, ew - 2, 1, ROZE[0]); continue; }
      p.rect(x, ey + 1, ew, eh - 2, '#fffdf0'); if (ew > 3) p.rect(x + 1, ey, ew - 2, eh, '#fffdf0'); const px = x + ((ew - pu) >> 1) + dx * Math.max(1, (ew - pu) >> 1), py = ey + ((eh - pu) >> 1); p.rect(px, py, pu, pu, '#1c2440').rect(px, py, Math.max(1, pu >> 1), Math.max(1, pu >> 1), '#ffffff'); if (oog === 5) p.rect(x, ey + eh - Math.round(eh * .3), ew, Math.round(eh * .3) + 1, ROZE[2]).rect(x + 1, ey + eh - Math.round(eh * .3), ew - 2, 1, ROZE[1]); }
    const my = ey + eh + Math.max(1, Math.round(g)), mw = Math.max(2, Math.round(3.4 * Math.min(g, 3))); p.rect(cx + ox - (mw >> 1), my, mw, Math.max(1, Math.round(g * .5)), '#5a1454'); if (oog === 5 && b > 7) p.rect(cx + ox - (mw >> 1) - 1, my - 1, 1, 1, '#5a1454').rect(cx + ox + mw - (mw >> 1), my - 1, 1, 1, '#5a1454');
    return mem[key] = p.rand(.3).klaar(); };
  // zet dat plaatje op een ding in het dorp, met zijn voet op (x, y)
  const opding = (d, o, x, y, hoog = 0) => { d.c = slijm(o); d.x = Math.round(x) - (d.c.width >> 1); d.y = Math.round(y - hoog) - d.c.height + 4; };
  const schim = (g, x, y, b) => { x = Math.round(x); y = Math.round(y); g.fillStyle = 'rgba(27,42,99,.32)'; g.fillRect(x - b + 2, y - 3, b * 2 - 2, 5); g.fillRect(x - b, y - 2, b * 2 + 2, 3); };
  // Mina, acht jaar jonger: zelfde hoofd, een korter lijf en korte benen
  const kort = (m, weg = 6) => { const doe = l => l.map(c => { const e = D.mk(c.width, c.height), g = e.getContext('2d'), van = Math.round(c.height * .62); g.drawImage(c, 0, 0, c.width, van, 0, weg, c.width, van); g.drawImage(c, 0, van + weg, c.width, c.height - van - weg, 0, van + weg, c.width, c.height - van - weg); return e; }), b = m.beeld0 || m.beeld, uit = {}; for (const r of ['onder', 'boven', 'rechts']) uit[r] = doe(Array.from({ length: b[r].length }, (_, i) => b[r][i])); return uit; };
  // deuren: [midden, onderkant, kleur]
  const DEUREN = { bol: [497, 333, '#3f6d78'], kaat: [200, 539, '#c47a30'], prul: [810, 299, '#a8434a'] };
  const deur = (() => { const c = {}; return (id, u) => { const n = Math.round(Math.max(0, Math.min(1, u)) * 3), key = id + n; if (!n) return null; if (c[key]) return c[key]; const p = new D.Doek(17, 27), kl = K(DEUREN[id][2]), br = [0, 9, 5, 2][n];
    for (let y = 0; y < 26; y++) for (let x = -6; x <= 6; x++) { if (y < 6 && Math.hypot(x, y - 6) > 6.6) continue; const blad = x + 6 < br; p.set(8 + x, y, blad ? D.mix(kl, [20, 16, 40], (x + 6) % 4 === 0 ? .4 : .12 + n * .08) : y > 22 ? '#b98a5c' : x > 4 ? '#5a3a40' : y > 15 ? '#6b4438' : '#3a2436'); } if (br > 3) p.rect(8 - 6 + br - 2, 14, 1, 2, '#ffd66e'); return c[key] = p.klaar(); }; })();
  // een deur die open en dicht kan: zet(0) is dicht, zet(1) wagenwijd open
  const maakdeur = (F, id) => { const [x, y] = DEUREN[id], d = F.ding({ c: deur(id, 1), x: x - 8, y: y - 26, voet: y + 1.5, weg: true }); return { u: 0, zet(u) { this.u = u; const c = deur(id, u); d.weg = !c; if (c) d.c = c; } }; };
  // de vijver. stand 0: vol, 12: leeg. Per pixel weten we hoe ver hij van de kant ligt
  const VX = 1050, VY = 580, VB = 240, VH = 136; let diep = null; const plaat = [];
  const vijver = n => { if (plaat[n]) return plaat[n]; if (!diep) { diep = new Float32Array(VB * VH); for (let y = 0; y < VH; y++) for (let x = 0; x < VB; x++) diep[y * VB + x] = w.isWater[(y + VY) * w.W + x + VX] === 1 ? w.vijver(x + VX, y + VY) : 9; }
    const p = new D.Doek(VB, VH), l = 1 - n / 12, M = ['#4a3440', '#5c4248', '#6e514c', '#86654f', '#9c7a5a'].map(K);
    for (let y = 0; y < VH; y++) for (let x = 0; x < VB; x++) { const v = diep[y * VB + x]; if (v >= 1) continue; if (v < l * .97 - .02) { const r = v / l; p.set(x, y, K(r < .55 ? '#3b7fa8' : r < .8 ? '#4893b4' : '#5fb0c2')); continue; }
      const q = v * 3.4 + (D.noise(x / 7, y / 4, 12) - .5) * 2.2, boven = y > 0 && diep[(y - 1) * VB + x] < l * .97 - .02; let c = M[Math.max(0, Math.min(4, Math.round(q)))]; if (boven || v < l * .97 + .03) c = K('#cfe6dc'); else if (D.noise(x / 5, y / 2.4, 31) > .74) c = K('#7f97a8'); p.set(x, y, c); } return plaat[n] = p.klaar(); };
  const tekenvijver = (g, cx, cy, u) => { const n = Math.round(u * 12); if (n > 0) g.drawImage(vijver(n), VX - cx, VY - cy); };
  return { slijm, opding, schim, kort, DEUREN, maakdeur, tekenvijver, vijver, VX, VY };
})();
