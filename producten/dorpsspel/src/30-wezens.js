// Gloop en de bewoners, vier kijkrichtingen: onder, boven, rechts (links is gespiegeld).
D.gloop = (() => {
  const K = D.kleur, t = ['#7a1f6e', '#ad2f86', '#e0509c', '#ff80b4', '#ffbcd0'].map(K), C = {};
  const maak = (r, f) => { const p = new D.Doek(38, 34), s = Math.sin(f / 6 * Math.PI * 2), hh = 22 - s * 2.4, bw = 12.5 + s * 1.3, cx = 19, bot = 31;
    for (let y = 0; y <= hh; y++) { const u = y / hh, b = u < .55 ? Math.sqrt(1 - (1 - u / .55) ** 2) * bw * .88 : bw * (.88 + (u - .55) * .3); for (let x = -Math.round(b); x <= b; x++) { const a = x / bw, li = .82 - u * .55 - a * .38 + (r === 'boven' ? -.04 : 0); let k = li > .92 ? 4 : li > .66 ? 3 : li > .38 ? 2 : li > .14 ? 1 : 0; if (u > .93) k = Math.max(0, k - 1); p.set(cx + x, bot - hh + y, t[k]); } }
    [-10, -4, 3, 9].forEach((x, i) => p.rect(cx + x, bot, 2 + (i & 1), 1 + ((f + i) % 3 === 0 ? 1 : 0), t[1]));
    const top = Math.round(bot - hh); p.rect(cx - 7, top + 4, 4, 2, '#fff0f4').rect(cx - 8, top + 6, 2, 2, '#fff0f4');
    const oog = (x, dx, dy) => { p.rect(x, top + 8, 7, 7, '#fffdf0').rect(x + 1, top + 7, 5, 9, '#fffdf0').rect(x + 1 + dx, top + 10 + dy, 4, 4, '#1c2440').rect(x + 1 + dx, top + 10 + dy, 2, 1, '#ffffff'); };
    if (r === 'onder') { oog(cx - 9, 1, 0); oog(cx + 2, 0, 0); p.rect(cx - 3, top + 17, 6, 1, '#5a1454').rect(cx - 2, top + 18, 4, 1, '#5a1454'); p.set(cx - 2, top + 18, '#ffffff'); p.set(cx + 1, top + 18, '#ffffff'); }
    if (r === 'rechts') { oog(cx - 2, 2, 0); oog(cx + 6, 1, 0); p.rect(cx + 4, top + 17, 6, 1, '#5a1454'); }
    return p.rand(.3).klaar(); };
  for (const r of ['onder', 'boven', 'rechts']) C[r] = [0, 1, 2, 3, 4, 5].map(f => maak(r, f));
  return C;
})();

D.mens = u => {
  const K = D.kleur, C = {}, don = (k, a = .3) => D.mix(K(k), [40, 24, 80], a), lic = (k, a = .3) => D.mix(K(k), [255, 246, 214], a);
  const maak = (r, f) => { const p = new D.Doek(24, 34), st = f === 1 ? 1 : f === 3 ? -1 : 0, y = st ? 1 : 2, zij = r === 'rechts', cx = 12;
    // benen
    const been = (x, op) => p.rect(x, 26, 3, 5 - op, u.broek).rect(x, 30 - op, 3 + (zij ? 1 : 0), 2, '#4a3040');
    if (zij) { been(cx - 2 - st * 2, st > 0 ? 1 : 0); been(cx - 1 + st * 2, st < 0 ? 1 : 0); } else { been(cx - 4, st > 0 ? 2 : 0); been(cx + 1, st < 0 ? 2 : 0); }
    // lijf
    const b = zij ? 4 : 5; for (let j = 0; j < 10; j++) { const e = u.jurk && j > 5 ? 1 : 0; for (let i = -b - e; i < b + e; i++) p.set(cx + i, y + 16 + j, i < -b + 2 ? lic(u.shirt, .25) : i > b - 3 ? don(u.shirt) : u.shirt); }
    if (u.schort && r !== 'boven') { p.rect(zij ? cx : cx - 3, y + 18, zij ? 3 : 6, 8, u.schort); p.rect(zij ? cx : cx - 3, y + 21, zij ? 3 : 6, 1, don(u.schort, .2)); } else p.rect(cx - b, y + 23, b * 2, 1, don(u.broek, .4));
    // armen
    const arm = (x, d) => { p.rect(x, y + 17 + d, 2, 5, don(u.shirt, .15)).rect(x, y + 22 + d, 2, 2, u.huid); }; if (zij) arm(cx - 1 + st * 2, 0); else { arm(cx - 7, st > 0 ? -1 : 0); arm(cx + 5, st < 0 ? -1 : 0); }
    // hoofd
    for (let j = 0; j < 12; j++) for (let i = -6; i < 6; i++) { if ((j === 0 || j === 11) && (i < -4 || i > 3)) continue; if (j === 10 && (i === -6 || i === 5)) continue; p.set(cx + i, y + 4 + j, i < -4 ? lic(u.huid, .2) : i > 3 ? don(u.huid, .18) : u.huid); }
    const h = u.haar, hl = lic(h, .3), hd = don(h, .35);
    if (r === 'boven') { for (let j = 0; j < (u.lang ? 15 : 10); j++) for (let i = -7; i < 7; i++) { const e = j === 0 ? 4 : j === 1 ? 5.5 : j === (u.lang ? 14 : 9) ? 5 : 6.5; if (Math.abs(i + .5) > e) continue; p.set(cx + i, y + 3 + j, j > 0 && j < 3 && i > -5 && i < 1 ? hl : i > 3 || (j > 4 && (i === -3 || i === 1)) ? hd : h); } }
    else { for (let j = 0; j < 5; j++) for (let i = -6; i < 6; i++) if ((j > 0 || (i > -5 && i < 4)) && (j < 3 || (i + 9) % 4 < 2 || i < -4 || i > 3)) p.set(cx + i, y + 3 + j, j === 1 && i > -4 && i < 1 ? hl : i > 3 ? hd : h);
      const l = u.lang ? 12 : 5; p.rect(cx - 7, y + 5, 2, l, h); if (!zij) p.rect(cx + 5, y + 5, 2, l, hd); else p.rect(cx - 6, y + 6, 4, l - 1, h);
      const oy = y + 10; if (zij) { p.rect(cx + 2, oy, 2, 3, '#2a2140'); p.set(cx + 2, oy, '#fff'); p.set(cx + 6, oy + 2, u.huid); p.set(cx + 1, oy + 3, '#ee9a8c'); } else { p.rect(cx - 4, oy, 2, 3, '#2a2140').rect(cx + 2, oy, 2, 3, '#2a2140'); p.set(cx - 4, oy, '#fff'); p.set(cx + 2, oy, '#fff'); p.set(cx - 5, oy + 3, '#ee9a8c'); p.set(cx + 4, oy + 3, '#ee9a8c'); p.rect(cx - 1, oy + 4, 2, 1, don(u.huid, .5)); }
      if (u.baard) for (let j = 0; j < 5; j++) for (let i = -5 + (j > 3 ? 2 : 0); i < 5 - (j > 3 ? 2 : 0); i++) if (!zij || i > -2) if (j > 0 || Math.abs(i + .5) > 3) p.set(cx + i, y + 13 + j, j < 2 ? lic(u.baard, .15) : u.baard); }
    return p.rand(.3).klaar(); };
  for (const r of ['onder', 'boven', 'rechts']) C[r] = [0, 1, 2, 3].map(f => maak(r, f)); return C;
};

// Hoeden zijn losse tekeningen, zodat iedereen elke hoed kan dragen. Onderrand staat op y 12, midden op x 12.
D.hoeden = (() => {
  const K = D.kleur, cx = 12, y = 6, H = {}, doe = f => { const p = new D.Doek(24, 16); f(p); return p.rand(.3).klaar(); };
  H.bakker = doe(p => { p.schaduwbol(cx - .5, y, 7, 4.4, ['#b9a9c0', '#dcd2dc', '#fff8ec', '#ffffff'].map(K), 1, 0); p.rect(cx - 5, y + 3, 10, 3, '#fff8ec').rect(cx - 5, y + 5, 10, 1, '#c7b8cc').rect(cx + 3, y + 3, 2, 3, '#dcd2dc'); });
  H.stro = doe(p => { for (let i = -9; i < 9; i++) { p.set(cx + i, y + 5, i < 4 ? '#f4cd62' : '#dca544'); p.set(cx + i, y + 6, '#c08a36'); } p.rect(cx - 5, y, 10, 5, '#f4cd62').rect(cx - 5, y, 10, 1, '#ffe99a').rect(cx + 3, y + 1, 2, 2, '#dca544').rect(cx - 5, y + 3, 10, 2, '#cb5f4f'); });
  H.hoog = doe(p => { p.rect(cx - 5, y - 3, 10, 9, '#3c3560').rect(cx - 5, y - 3, 2, 9, '#665c94').rect(cx - 5, y - 3, 10, 1, '#665c94').rect(cx - 5, y + 3, 10, 2, '#e2a23c').rect(cx - 8, y + 5, 16, 2, '#3c3560').rect(cx - 8, y + 5, 16, 1, '#665c94'); });
  H.doek = doe(p => { p.rect(cx - 6, y + 2, 12, 4, '#cb5f4f').rect(cx - 5, y + 1, 10, 1, '#e58a5e').rect(cx + 6, y + 4, 2, 4, '#a8434a').rect(cx + 3, y + 2, 3, 4, '#a8434a'); [[-4, 3], [-1, 4], [2, 3]].forEach(([a, b]) => p.set(cx + a, y + b, '#fff4d8')); });
  H.strik = doe(p => { p.tekst(cx - 8, y - 2, ['.ll..........dd.', 'lrrr........rrdd', 'lrrrrr.ww.rrrrdd', 'lrrrrrddddrrrrdd', 'lrrrrrddddrrrrd.', 'lrrr..dddd..rrd.', '.rr...r..d...dd.', '.....rr..dd.....'], { l: '#ffb8b4', r: '#f27a86', d: '#c4638f', w: '#ffb8b4' }); });
  H.eigen = doe(p => { p.schaduwbol(cx - .5, y + 3, 6, 4.5, ['#a8434a', '#e2553f', '#f4c752', '#ffe58a'].map(K), 1, 0); p.rect(cx - 6, y + 5, 11, 1, '#a8434a').rect(cx - 1, y - 4, 1, 3, '#6b4038').rect(cx - 6, y - 5, 5, 1, '#5f8fb8').rect(cx, y - 5, 5, 1, '#9cc8dc'); });
  H.pad = doe(p => { p.schaduwbol(cx - .5, y + 1, 9, 5.5, ['#26406e', '#3a66a0', '#58a0d0', '#8ee0ec', '#d6fff6'].map(K), 1, 0); p.rect(cx - 9, y + 5, 18, 1, '#cdb8c8'); [[-5, -1], [1, -3], [4, 1]].forEach(([a, b]) => p.rect(cx + a, y + b, 2, 2, '#d6fff6')); });
  return H;
})();
