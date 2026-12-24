// Havenspul: steiger, kraan, rekken, kisten, baken en klein spul.
{
  const H1 = '#6b4038', H2 = '#855340', H3 = '#a86f4a', H4 = '#c08a58', H5 = '#e0ac74', H6 = '#f3cc92', NAAD = '#5a3640';
  const T1 = '#a8794e', T2 = '#d2a870', T3 = '#f3e6c8';     // touw
  // dikke lijn met een kleur per kant: boven of links licht, onder of rechts donker
  const balk = (p, x0, y0, x1, y1, d, c = [H5, H3, H1]) => {
    const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)), plat = Math.abs(x1 - x0) >= Math.abs(y1 - y0);
    for (let i = 0; i <= n; i++) { const x = Math.round(x0 + (x1 - x0) * i / n), y = Math.round(y0 + (y1 - y0) * i / n); for (let k = 0; k < d; k++) p.set(x + (plat ? 0 : k), y + (plat ? k : 0), k === 0 ? c[0] : k === d - 1 ? c[2] : c[1]); }
  };
  const lijn = (p, x0, y0, x1, y1, c, a) => { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1); for (let i = 0; i <= n; i++) p.set(Math.round(x0 + (x1 - x0) * i / n), Math.round(y0 + (y1 - y0) * i / n), c, a); };
  // rechte paal met licht kopvlak
  const paal = (p, x, y, b, h) => p.rect(x, y, b, h, H2).rect(x, y, 1, h, H4).rect(x + b - 1, y, 1, h, H1).rect(x, y, b, 2, H6);
  const rimpel = (p, x, y, b) => { p.rect(x - 2, y, b + 4, 1, '#a8e4e4').rect(x - 4, y + 1, 3, 1, '#7cc8d4').rect(x + b + 1, y + 1, 3, 1, '#7cc8d4'); p.rect(x, y + 2, b, 1, '#7cc8d4'); };

  // Dek op y 8 tot 40, lengte is de lengte van het dek.
  D.T.steiger = (lengte, heel = true) => doe(lengte + 4, 58, p => {
    const L = 2, Re = lengte + 2, m = (L + Re) >> 1, n = Math.max(2, Math.round((lengte - 5) / 38) + 1), palen = [];
    for (let i = 0; i < n; i++) palen.push(Math.round(L + 1 + i * (lengte - 7) / (n - 1)));
    const weg = x => !heel && x > m - 27 && x < m + 22, staat = palen.filter(x => !weg(x));
    staat.forEach(x => paal(p, x, 2, 5, 10));
    const g0 = Math.floor((m - 20 - L) / 7), g1 = Math.floor((m + 20 - L) / 7);      // planken aan de rand van het gat
    for (let x = L; x < Re; x++) {
      const i = Math.floor((x - L) / 7), u = (x - L) % 7; let y0 = 8, y1 = 40;
      if (!heel) { if (i > g0 && i < g1) continue; const punt = [0, 3, 1, 4, 2, 5, 1][u]; if (i === g0) y1 = 21 + punt; if (i === g1) y0 = 27 - punt; if (i === g0 - 1) y1 = 40 - (u > 3 ? 3 + (u & 1) * 2 : 0); if (i === g1 + 1) y0 = 8 + (u < 3 ? 2 + (u & 1) * 2 : 0); }
      const q = R(i, 1, 41), c = q > .66 ? '#b67e54' : q > .33 ? '#ab7450' : '#a06a4a';
      for (let y = y0; y < y1; y++) p.set(x, y, u === 6 ? NAAD : y === y0 ? '#ecc088' : u === 0 ? D.mix(K(c), [255, 226, 160], .22) : R(x, y >> 2, 42) > .93 ? '#94603f' : c);
      if (u === 3) { if (y0 < 11) p.set(x, 11, H1); if (y1 > 38) p.set(x, 36, H1); }
      if (heel || i < g0 - (u > 4 ? 1 : 0) || i > g1) for (let y = 40; y < 44; y++) p.set(x, y, y === 40 ? H3 : y === 43 ? NAAD : H1);     // voorbalk
    }
    staat.forEach(x => { paal(p, x, 36, 5, 18); p.rect(x, 50, 5, 4, '#5a4a50').rect(x, 50, 1, 4, '#7f7a62'); });
    if (!heel) balk(p, m - 10, 14, m - 3, 35, 5, [H4, H2, H1]), p.rect(m - 10, 13, 5, 2, H6), p.rect(m - 4, 32, 5, 4, '#5a4a50');
    p.rand();
    if (!heel) { const q = new D.Doek(p.w, p.h); for (let i = 0; i < 18; i++) for (let k = 0; k < 5; k++) if (!(i > 15 && k & 1)) q.set(m - 9 + i, 47 - (i >> 2) + k, k === 0 ? H6 : k > 3 ? H1 : i === 3 ? H1 : H3); q.rand(); for (let y = 0; y < p.h; y++) for (let x = 0; x < p.w; x++) { const c = q.get(x, y); if (c && !p.get(x, y)) p.set(x, y, c); } }
    for (let x = L; x < Re; x++) for (let y = 45; y < 48; y++) if (!p.get(x, y) && p.get(x, 43)) p.set(x, y, '#1b2a63', 80);
    staat.forEach(x => rimpel(p, x, 54, 5)); if (!heel) { rimpel(p, m - 4, 36, 5); p.rect(m - 12, 53, 13, 1, '#a8e4e4').rect(m + 3, 51, 9, 1, '#a8e4e4').rect(m - 6, 55, 11, 1, '#7cc8d4'); }
  }, false);

  D.T.hijskraan = () => doe(64, 96, p => {
    balk(p, 10, 80, 19, 60, 3, [H3, H2, H1]);
    p.rect(3, 78, 34, 7, H4).rect(3, 78, 34, 1, H6).rect(3, 85, 34, 9, H2).rect(3, 85, 34, 1, H5); [3, 14, 25, 36].forEach(x => p.rect(x, 78, 1, 16, H1)); p.rect(34, 85, 3, 9, H1);
    paal(p, 17, 3, 7, 79); p.rect(18, 5, 2, 76, H3);
    balk(p, 22, 40, 43, 15, 5); p.rect(3, 10, 57, 6, H3).rect(3, 10, 57, 2, H5).rect(3, 10, 57, 1, H6).rect(3, 15, 57, 1, H1).rect(3, 10, 2, 6, H4);
    p.rect(17, 9, 7, 8, '#5d6480').rect(17, 9, 7, 1, '#a3abb5').rect(18, 12, 1, 1, '#a3abb5').rect(22, 12, 1, 1, '#a3abb5');
    balk(p, 7, 80, 17, 58, 4); balk(p, 32, 80, 23, 58, 4, [H3, H2, H1]); p.rect(5, 79, 7, 3, H2).rect(30, 79, 7, 3, H1);
    for (let y = -4; y <= 4; y++) for (let x = -4; x <= 4; x++) { const r = Math.hypot(x, y); if (r < 4.5) p.set(54 + x, 14 + y, r > 3.2 ? (x + y < 0 ? '#a3abb5' : '#5d6480') : r < 1.2 ? '#3d3752' : '#7e869b'); }      // katrol
    // kist aan de haak
    p.rect(46, 52, 16, 4, H5).rect(46, 52, 16, 1, H6).rect(46, 56, 16, 11, H3).rect(46, 56, 2, 11, H4).rect(60, 56, 2, 11, H1).rect(46, 61, 16, 1, H1).rect(46, 66, 16, 1, H1);
    p.rand();
    lijn(p, 50, 14, 27, 55, NAAD); lijn(p, 50, 13, 26, 55, T3); lijn(p, 57, 17, 57, 40, T3); lijn(p, 58, 17, 58, 40, T1);
    p.rect(55, 38, 5, 4, '#7e869b').rect(55, 38, 5, 1, '#a3abb5').rect(57, 42, 2, 3, '#3d3752').rect(54, 44, 5, 2, '#3d3752').rect(54, 43, 1, 1, '#3d3752');
    lijn(p, 56, 45, 47, 53, T3); lijn(p, 57, 45, 61, 53, T2); p.rect(53, 52, 2, 15, T2).rect(53, 52, 1, 15, T3);
    // draaiwiel met spaken
    for (let y = -9; y <= 9; y++) for (let x = -9; x <= 9; x++) { const r = Math.hypot(x, y), s = Math.min(Math.abs(x), Math.abs(y), Math.abs(x - y) * .7, Math.abs(x + y) * .7); if (r > 9.4) continue; if (r > 8.4) p.set(21 + x, 60 + y, NAAD); else if (r > 6) p.set(21 + x, 60 + y, x + y < -4 ? H6 : x + y > 5 ? H2 : H4); else if (r > 5) p.set(21 + x, 60 + y, NAAD); else if (r < 2) p.set(21 + x, 60 + y, '#a3abb5'); else if (s < .5) p.set(21 + x, 60 + y, H5); else p.set(21 + x, 60 + y, '#4a3350'); }
    p.rect(27, 63, 5, 3, NAAD).rect(27, 63, 4, 2, '#e2553f');
  }, false);

  // onderstel voor beide rekken: links en rechts een schuine voor- en achterpoot
  const rek = (p, b, h) => { [[4, 1], [b - 7, -1]].forEach(([x, k]) => { balk(p, x + 1, 5, x + 1 + k * 4, h - 8, 2, [H2, H1, H1]); balk(p, x, 4, x - k * 2, h - 3, 3); }); };

  D.T.nettenrek = () => doe(64, 42, p => {
    rek(p, 64, 42); p.rect(2, 4, 60, 3, H3).rect(2, 4, 60, 1, H6).rect(2, 6, 60, 1, H1); p.rand();
    const on = x => 26 + Math.round(5 * Math.abs(Math.sin((x - 9) / 45 * Math.PI * 3)));      // onderkant in drie bochten
    for (let x = 9; x <= 54; x++) for (let y = 7; y <= on(x); y++) { const l = (x + y) % 5 === 0 || (x - y + 100) % 5 === 0; if (l) p.set(x, y, x > 44 ? '#c9b48c' : '#f7ecd4'); else if (p.get(x, y) === null) p.set(x, y, '#3d3752', 95); }
    for (let x = 9; x <= 54; x++) { p.set(x, 7, T1); p.set(x, on(x), T2); p.set(x, on(x) + 1, NAAD); if ((x - 9) % 5 === 0) p.rect(x, 3, 2, 5, T3).rect(x + 1, 4, 1, 4, T1); }
    [9, 16, 24, 31, 39, 46, 54].forEach(x => { const y = on(x); p.rect(x - 2, y - 2, 5, 5, NAAD).rect(x - 1, y - 2, 3, 5, NAAD).rect(x - 1, y - 1, 3, 3, '#e08a3c').rect(x - 1, y - 1, 2, 1, '#ffd078').set(x + 1, y + 1, '#a8553a'); });
  }, false);

  // hangende vis, kop omlaag
  const HANG = ['Lm...md', 'LLm.mmd', '.Lmmmd.', '..Lmd..', '..Lmd..', '.LLmmd.', 'LLLmmdd', 'LLmLmmd', 'LLLmLmd', 'LLmLmmd', 'LLLmmmd', 'LLLLmmd', 'dddmmmd', 'LkkLmd.', '.kkLmd.', '..LLm..'];
  const VIS = [{ L: '#d3ecf0', m: '#6ea8c4', d: '#3f6f98', k: '#2b3a5c' }, { L: '#ffd9d3', m: '#f08f8a', d: '#b8566c', k: '#4a2a44' }];
  D.T.visrek = () => doe(52, 38, p => {
    rek(p, 52, 38); p.rect(2, 4, 48, 3, H3).rect(2, 4, 48, 1, H6).rect(2, 6, 48, 1, H1);
    for (let i = 0; i < 4; i++) { const x = 9 + i * 9, y = 10 + (i & 1); p.rect(x + 3, 4, 1, y - 1, T3); p.tekst(x, y, HANG, VIS[i & 1]); }
  });

  const LIG = ['....ddd.....z.', '..zmmmmmz..zdz', '.zmmmmmmmzzmd.', 'zmkkmdmmmmmmz.', 'zLkkmdLLmmzmd.', '.zLLLdLLLz.zdz', '..zzzLLzz...z.'];
  const KRAB = ['.rr........rr.', 'rlzr.k..k.rzlr', 'rrzr.w..w.rzrr', '.rr.rrrrrr.rr.', '..zrllrrrrrz..', '.zrrlrrrrrrdz.', '..zrrrrrrddz..', '.r.zddddddz.r.'];
  D.T.viskist = v => doe(18, 18, p => {
    p.rect(2, 2, 14, 8, '#c4e8f0'); for (let i = 0; i < 34; i++) p.set(2 + R(i, 1, 9) * 14, 2 + R(i, 2, 9) * 8, i % 3 ? '#f2fdff' : '#94c6da');
    if (v === 2) p.tekst(2, 2, KRAB, { r: '#e2553f', l: '#ff9a6c', d: '#a83a44', k: '#3d2038', w: '#ffe0c8', z: '#7a2a40' });
    else p.tekst(2, 2, LIG, v ? { m: '#f08f8a', d: '#c4566e', L: '#ffe9e0', k: '#3d2038', z: '#8a3a58' } : { m: '#4c8fb0', d: '#3f6f98', L: '#e4f6f6', k: '#1f2a50', z: '#2c4a78' });
    p.rect(2, 10, 14, 6, H3).rect(2, 10, 14, 1, '#dba66c').rect(2, 13, 14, 1, H1).rect(2, 10, 2, 6, '#c98f5a').rect(14, 10, 2, 6, '#7d4c40');
  });

  D.T.bolder = () => doe(16, 18, p => {
    p.rect(3, 14, 10, 2, '#5d6480').rect(3, 14, 10, 1, '#a3abb5').rect(5, 6, 6, 8, '#5d6480').rect(5, 6, 2, 8, '#a3abb5').rect(9, 6, 2, 8, '#3d3752');
    p.rect(2, 3, 12, 3, '#7e869b').rect(3, 2, 10, 2, '#a3abb5').rect(4, 2, 5, 1, '#d6dce0').rect(11, 4, 3, 2, '#4d4a63').rect(3, 5, 9, 1, '#5d6480');
    [8, 10].forEach(y => p.rect(4, y, 8, 2, T2).rect(4, y, 5, 1, T3).rect(9, y + 1, 3, 1, T1)); p.rect(12, 10, 1, 4, T2).rect(12, 14, 2, 2, T2).set(13, 14, T3);
  });

  D.T.touwrol = () => doe(22, 16, p => {
    for (let y = 2; y < 14; y++) for (let x = 2; x < 20; x++) {
      const a = (x - 10.5) / 8.6, top = Math.hypot(a, (y - 6) / 4.2), on = Math.abs(a) <= 1 ? 6 + 4.2 * Math.sqrt(1 - a * a) : 0;
      if (top <= 1) p.set(x, y, top < .34 ? '#5a3640' : top > .84 ? T3 : top > .7 ? T1 : top > .5 ? T3 : T1);
      else if (y > 6 && y <= on + 3.4) p.set(x, y, (Math.floor(y - on + 10) % 2) ? ((x + y) % 4 ? T2 : T3) : T1);
    }
    p.rect(16, 13, 4, 1, T2).rect(18, 12, 2, 1, T3);
  });

  D.T.fuik = () => doe(28, 22, p => {
    // bol dak, bogen aan de einden, net met een kreeft erin, twee latten ervoor
    const B = y => y < 5 ? 3 : y < 6 ? 2 : y < 8 ? 1 : 0;
    for (let y = 4; y < 20; y++) for (let x = 2 + B(y); x <= 25 - B(y); x++) p.set(x, y, (x + y) % 6 === 0 || (x - y + 42) % 6 === 0 ? '#8d8078' : '#3d3752');
    p.tekst(6, 7, ['.a..........a.', '..a........a..', 'rr..a.rr.a..rr', 'rlr..rlrd..rlr', '.rrrrrlrdrrrd.', '...d.rrrd.d...', '....d.rd.d....', '.....rrrd.....', '....rr.dd.....'], { a: '#ff9a6c', r: '#e2553f', l: '#ffb08a', d: '#a83a44' });
    for (let y = 4; y < 20; y++) { const l = 2 + B(y), e = 25 - B(y); p.rect(l, y, 2, 1, H5).set(l, y, H6); p.rect(e - 1, y, 2, 1, H2).set(e, y, H1); }
    p.rect(5, 4, 18, 2, H4).rect(5, 4, 18, 1, H6).rect(9, 6, 1, 12, H4).rect(18, 6, 1, 12, H3).rect(3, 17, 22, 3, H3).rect(3, 17, 22, 1, H5).rect(3, 19, 22, 1, H1);
    p.rect(11, 2, 6, 2, T2).rect(12, 2, 3, 1, T3);
  });

  D.T.anker = () => doe(30, 34, p => {
    p.schaduwbol(20, 21, 8, 10.5, ['#777a90', '#9294a4', '#b1b2b8', '#c9d0cc', '#e4e2d8'].map(K), 5, .12); for (let x = 0; x < 30; x++) for (let y = 32; y < 34; y++) p.set(x, y, '#000000', 0);
    const s = Math.sin(.3), c = Math.cos(.3), q = new D.Doek(30, 34);
    for (let y = 0; y < 34; y++) for (let x = 0; x < 30; x++) {
      const dx = x - 13, dy = y - 18, u = dx * c + dy * s, v = -dx * s + dy * c, r = Math.hypot(u, v - 2), ring = Math.hypot(u, v + 13);
      const steel = Math.abs(u) < 1.6 && v > -10 && v < 11, stok = Math.abs(v + 7) < 1.3 && Math.abs(u) < 6.6, boog = v > 3 && r < 11 && r > 7.8, punt = Math.abs(Math.abs(u) - 9.3) < (v - .5) * .8 && v > .5 && v < 5;
      if (ring < 3.4 && ring > 1.7) q.set(x, y, dx + dy < -11 ? '#a3abb5' : '#5d6480'); else if (steel || stok || boog || punt) q.set(x, y, (steel ? u < -.5 : stok ? v < -7 : boog ? r < 9 : u < -9 || (u > 0 && u < 9)) ? '#7e869b' : R(x >> 1, y >> 1, 6) > .8 ? '#a8604a' : '#4a4a66');
    }
    q.rand(); for (let y = 0; y < 34; y++) for (let x = 0; x < 30; x++) { const k = q.get(x, y); if (k) p.set(x, y, k); }
  });

  // Lamp zit op y 15 van het canvas, 49 boven de voet.
  D.T.havenlicht = () => doe(26, 66, p => {
    const L = 12.5;
    for (let y = 26; y < 58; y++) { const b = 3.6 + (y - 26) * .06, s = Math.floor((y - 26) / 6.5) & 1; for (let x = Math.ceil(L - b); x <= L + b; x++) { const t = (x - L) / b, naad = (x & 3) === 1; let c = s ? '#fff8ec' : '#e2553f'; c = D.mix(K(c), t < -.55 ? [255, 236, 170] : [70, 40, 100], t < -.55 ? .25 : t > .5 ? .34 : naad ? .14 : 0); p.set(x, y, c); } }
    p.rect(5, 57, 16, 7, '#777a90').rect(5, 57, 16, 2, '#b1b2b8').rect(18, 59, 3, 5, '#4d4a63').rect(7, 57, 2, 1, '#3d3752').rect(17, 57, 2, 1, '#3d3752');
    p.rect(4, 22, 18, 4, H3).rect(4, 22, 18, 1, H6).rect(4, 25, 18, 1, H1);
    p.rect(8, 10, 10, 12, '#3d3752').rect(9, 10, 8, 11, '#ffd772').rect(10, 12, 5, 7, '#fff3b8').rect(12, 13, 2, 4, '#fffdf0').rect(8, 10, 1, 12, '#7e869b');
    for (let y = 0; y < 8; y++) { const b = 1 + y; for (let x = -b; x <= b; x++) p.set(12.5 + x, 3 + y, x < -b * .3 ? '#ff8a5c' : x > b * .5 ? '#a83a44' : y === 7 ? '#a83a44' : '#e2553f'); } p.rect(12, 2, 2, 2, '#f4c752');
    p.rand(); for (let x = 4; x < 22; x += 4) p.rect(x, 18, 1, 4, '#5d6480'); p.rect(21, 18, 1, 4, '#3d3752').rect(4, 17, 5, 1, '#a3abb5').rect(17, 17, 5, 1, '#5d6480');
  }, false);

  D.T.zakken = () => doe(32, 26, p => {
    const zak = (x, y, rx, ry, s) => { const q = new D.Doek(32, 26); q.schaduwbol(x, y, rx, ry, ['#7d5444', '#9a7050', '#b98e60', '#d2aa74', '#e8c994'].map(K), s, .1);
      for (let b = 0; b < 26; b++) for (let a = 0; a < 32; a++) if (b > 23) q.set(a, b, '#000000', 0); else if (q.get(a, b) && (a + b) % 3 === 0 && (a - b) % 2 === 0) q.set(a, b, D.mix(q.get(a, b), [107, 64, 56], .16));
      q.tekst(x - 3, y - ry - 2, ['l.l.m.m', 'llmlmdm', '.lmmmd.', '..rrr..', '.lmmmd.'], { l: '#f3dcae', m: '#c9a06c', d: '#a87f58', r: '#a83a44' }); q.rand(); for (let b = 0; b < 26; b++) for (let a = 0; a < 32; a++) { const k = q.get(a, b); if (k) p.set(a, b, k); } };
    zak(16, 11, 7, 7, 2); zak(9, 19, 7, 7, 1); zak(23, 19, 7, 7, 3);
  }, false);

  const MW = { w: '#fff8ec', s: '#d9d3dc', g: '#a3abb5', d: '#5d6480', z: '#3d3752', o: '#f0a93c' };
  D.T.meeuw = v => v ? doe(16, 14, p => p.tekst(2, 2, ['z...........z', 'dg.........gd', 'wggg.....gggw', '.wwggg.ggggw.', '..swwggwgws..', '.....wwwzw...', '....swwwwwoo.', '..sswwwww....', '.ss..........'], MW))
    : doe(16, 14, p => p.tekst(2, 2, ['.......www..', '......wwzww.', '......wwwwoo', '..gg..wwww..', 'zdgggggwww..', '.zdggggwww..', '..swwwwww...', '....sss.....', '....o.o.....', '....oo.oo...'], MW));

  D.T.wegwijzer = () => doe(36, 40, p => {
    paal(p, 16, 2, 4, 36); p.rect(13, 35, 10, 3, '#777a90').rect(13, 35, 10, 1, '#b1b2b8').rect(20, 36, 3, 2, '#4d4a63').rect(16, 33, 4, 2, H1);
    const bord = (y, kant) => { for (let j = 0; j < 11; j++) for (let i = 0; i < 29; i++) { const punt = i - 23 - (5 - Math.abs(j - 5)); if (punt > 0) continue; p.set(kant > 0 ? 4 + i : 31 - i, y + j, j === 0 ? H6 : j === 10 ? H1 : (kant > 0 ? i === 0 : i === 28) ? H6 : H4); } };
    bord(5, 1); bord(18, -1);
    p.tekst(11, 7, ['....w....', '...ww....', '..wwwr...', '.wwwwr...', 'bbbbbbbbb', '.bbbbbbb.', '..ddddd..'], { w: '#fff8ec', r: '#e2553f', b: '#2c5486', d: '#1f3a68' });
    p.tekst(14, 19, ['..lgg..', '.lgggg.', 'lgggggd', 'gggggdd', '.ggddd.', '...h...', '...h...', '..hhh..'], { l: '#aad75e', g: '#3a7f50', d: '#1f4a4a', h: NAAD });
  });
}

// Havenhuizen: pakhuis, veerhuis en vissershuis. Zelfde pannen, balken, ramen en stenen voet als D.T.huis, elk een eigen vorm.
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
  const bordje = (p, x, y, t, pal) => { const w = t[0].length + 4, h = t.length + 4; p.rect(x, y, w, h, '#6b4038').rect(x + 1, y + 1, w - 2, h - 2, '#e6bd7c').rect(x + 1, y + 1, w - 2, 1, '#ffdf9f').rect(x + w - 2, y + 2, 1, h - 3, '#c99a5e'); p.tekst(x + 2, y + 2, t, pal); };

  // Pakhuis: twee lagen hoog, puntgevel met laadluik en hijsbalk
  D.T.pakhuis = () => {
    const w = 150, muur = 64, dak = 62, M = 11, y0 = 6, yM = y0 + dak, yB = yM + muur, c = M + 75, p = new D.Doek(w + M * 2, yB + 7);
    const kl = ['#6b4038', '#9a6648', '#a9744f', '#b9845b'], ijzer = '#3d3752', verf = '#3f6d78', lichten = [];
    for (let y = 0; y < muur; y++) for (let x = 0; x < w; x++) { let q = plank(kl, x, y, true, 4); if (y < 11) q = paars(q, y < 9 ? .55 : .3); if (x > w - 9) q = paars(q, .22); p.set(M + x, yM + y, q); }
    pan(p, M, y0, t => 7 - t * 15, t => w - 7 + t * 15, dak + 5, 3, ROOD); nok(p, M + 5, M + w - 5, y0, ROOD); goot(p, M - 8, M + w + 8, yM + 5, ROOD);
    hout(p, M, yM + 7, 4, muur - 7); hout(p, M + w - 4, yM + 7, 4, muur - 7); hout(p, M, yM + 29, w, 3); voet(p, M, yB, w, 4);
    // puntgevel: planken lopen door tot de grond
    const ty = yM - 48, hel = 1.42, half = 38;
    for (let y = 0; y < 48 + muur - 7; y++) { const hw = Math.min(half - 2, y / hel); for (let x = -Math.floor(hw); x <= hw; x++) { let q = plank(kl, x + 75, y, true, 4); if (y < 56 && hw - Math.abs(x) < 6) q = paars(q, .45); if (y >= 56 && x > half - 5) q = paars(q, .2); p.set(c + x, ty + y, q); } }
    hout(p, c - half + 1, yM + 8, 4, muur - 15); hout(p, c + half - 4, yM + 8, 4, muur - 15); hout(p, c - half + 1, yM + 24, half * 2 - 1, 3);
    for (let X = 0; X <= half + 4; X++) for (let d = 0; d < 10; d++) { const Y = ty - 6 + Math.round(X * hel) + d; for (const s of [-1, 1]) p.set(c + s * X, Y, d > 7 ? BALK : ROOD[d < 2 ? 3 : (X % 6 === 5 || d === 7) ? 0 : s < 0 ? 2 : 1]); }
    // laadluik: open, deurtjes plat tegen de gevel, kist erin
    const lx = c - 9, ly = yM - 5, lh = 27;
    p.rect(lx - 2, ly - 2, 22, lh + 4, BALK).rect(lx - 2, ly - 2, 22, 1, '#b37a55').rect(lx, ly, 18, lh, '#2a2038').rect(lx, ly, 18, 4, '#1f1830');
    p.rect(lx + 1, ly + 15, 10, 12, '#a86f4a').rect(lx + 1, ly + 15, 10, 2, '#dba66c').rect(lx + 1, ly + 21, 10, 1, '#6b4038').rect(lx + 9, ly + 17, 2, 10, '#7d4c40');
    p.rect(lx + 12, ly + 18, 6, 9, '#8f5a42').rect(lx + 12, ly + 18, 6, 2, '#e2b27a').rect(lx + 12, ly + 20, 1, 7, '#c98f5a').rect(lx + 12, ly + 21, 6, 1, '#9a9db0').rect(lx + 12, ly + 25, 6, 1, '#9a9db0');
    for (const s of [0, 1]) { const X = s ? c + 11 : c - 20; for (let y = 0; y < lh; y++) for (let x = 0; x < 9; x++) p.set(X + x, ly + y, D.mix(K(verf), x % 3 === 2 ? [20, 16, 40] : [255, 240, 200], x % 3 === 2 ? .35 : s ? .04 : .16)); p.rect(X, ly + 4, 9, 2, ijzer).rect(X, ly + lh - 6, 9, 2, ijzer); }
    hout(p, lx - 4, ly + lh, 26, 3, '#9a6648');
    // hijsbalk steekt uit de nok naar voren, met katrol, touw en haak
    const hy = ty + 13; p.rect(c - 6, hy - 2, 13, 4, '#54313a').rect(c - 6, hy - 2, 13, 1, BALK);
    for (let y = 2; y < 21; y++) for (let x = 5; x < 9; x++) { const q = p.get(c + x, hy + y); if (q && y > 2 + x - 5) p.set(c + x, hy + y, paars(q, .55)); }
    p.rect(c - 4, hy, 9, 11, '#e0ac74').rect(c - 4, hy, 2, 11, '#f3cc92').rect(c + 4, hy, 1, 11, '#855340').rect(c - 4, hy + 10, 9, 7, '#6b4038').rect(c - 4, hy + 10, 9, 1, '#f3cc92').rect(c - 2, hy + 12, 5, 3, '#855340').rect(c - 5, hy + 4, 11, 2, ijzer);
    p.rect(c - 2, hy + 16, 5, 6, ijzer).rect(c - 2, hy + 16, 1, 6, '#7e869b'); p.schaduwbol(c + .5, hy + 22, 3.6, 3.6, ['#3d3752', '#5d6480', '#7e869b', '#a3abb5'].map(K)); p.rect(c, hy + 22, 1, 1, '#2a2038');
    p.rect(c, hy + 26, 1, 12, '#f3e6c8'); p.tekst(c - 2, hy + 38, ['.aba.', '..b..', '..b.b', 'b..bb', 'bbbb.', '.bb..'], { a: '#a3abb5', b: '#c9d0cc' });
    // dubbele deur met ijzerbeslag
    const dh = 34; p.rect(c - 20, yB - dh - 3, 41, dh + 3, '#5a3640').rect(c - 20, yB - dh - 3, 41, 1, '#b37a55').rect(c - 20, yB - dh - 3, 1, dh + 3, '#b37a55');
    for (let y = 0; y < dh; y++) for (let x = -18; x <= 18; x++) { const n = (x + 18) % 5 === 4; p.set(c + x, yB - dh + y, x === 0 ? '#1f2a3c' : D.mix(K(verf), n || y < 2 ? [20, 16, 40] : [255, 240, 200], n || y < 2 ? .38 : x < 0 ? .16 : .04)); }
    for (const y of [6, 23]) { p.rect(c - 18, yB - dh + y, 14, 3, ijzer).rect(c + 5, yB - dh + y, 14, 3, ijzer).rect(c - 18, yB - dh + y, 14, 1, '#7e869b').rect(c + 5, yB - dh + y, 14, 1, '#7e869b'); for (const x of [-16, -10, 9, 15]) p.set(c + x, yB - dh + y + 1, '#c9d0cc'); }
    for (const x of [-5, 3]) p.tekst(c + x, yB - 20, ['.gg.', 'g..g', 'g..g', '.gg.'], { g: '#ffd66e' });
    p.rect(c - 22, yB - 1, 45, 5, '#a7a4ab').rect(c - 22, yB - 1, 45, 1, '#d6d2c8').rect(c - 22, yB + 3, 45, 1, '#6d6a82');
    // ramen met tralies, twee lagen
    for (const x of [12, 126]) { raam(p, M + x, yM + 13, 12, 10, { tralie: 1 }); lichten.push([x + 6 - 75, 18 - muur]); }
    for (const x of [126]) { raam(p, M + x, yM + 39, 12, 11, { tralie: 1 }); lichten.push([x + 6 - 75, 44 - muur]); }
    // bord met anker
    bordje(p, M + 9, yM + 35, ['......aaa......', '.....a...a.....', '......aaa......', '...aaaaaaaaa...', '.......a.......', '.......a.......', '.a.....a.....a.', 'aaa....a....aaa', '.aa....a....aa.', '..aaa..a..aaa..', '....aaaaaaa....', '......aaa......'], { a: '#34506e' });
    p.rand(); return { c: p.klaar(), ox: c, oy: yB, w, lichten, rook: null, deur: 0 };
  };

  // Veerhuis: schilddak, veranda met afdak op vier palen. Het ankerpunt is de voorrand van de veranda.
  D.T.veerhuis = () => {
    const w = 100, muur = 44, dak = 40, M = 11, y0 = 14, yM = y0 + dak, yB = yM + muur, vl = 11, yV = yB + vl + 5, p = new D.Doek(w + M * 2, yV + 7), dx = M + 41, lichten = [];
    const g = ['#cdb08c', '#ead2a6', '#f8e7c0'].map(K);
    for (let y = 0; y < muur; y++) for (let x = 0; x < w; x++) { let q = R((x + y) >> 2, y >> 1, 7) > .82 ? g[0] : g[1]; if (x < 2) q = g[2]; if (y < 21) q = paars(q, y < 18 ? .55 : .3); if (x > w - 8) q = paars(q, .2); p.set(M + x, yM + y, q); }
    hout(p, M, yM, 4, muur); hout(p, M + w - 4, yM, 4, muur); voet(p, M, yB, w, 7);
    pan(p, M, y0, t => 16 - t * 22, t => w - 16 + t * 22, dak, 7, KGROEN); nok(p, M + 14, M + w - 14, y0, KGROEN);
    // vloer van de veranda: planken bovenop, donkere voorkant op stenen
    for (let y = 0; y < vl; y++) for (let x = -3; x < w + 3; x++) { const n = Math.floor((x + 3) / 7), u = (x + 3) % 7; let q = K(u === 6 ? '#855340' : R(n, 2, 7) > .5 ? '#c08a58' : '#b67e54'); if (y < 3) q = paars(q, .4); if (y === vl - 1) q = K('#f3cc92'); p.set(M + x, yB + y, q); }
    for (let y = 0; y < 5; y++) for (let x = -3; x < w + 3; x++) p.set(M + x, yB + vl + y, (x + 3) % 7 === 6 ? '#54313a' : y === 0 ? '#855340' : '#6b4038');
    deur(p, dx, yB, '#a8434a', false); raam(p, M + 8, yM + 22, 14, 12, { sd: 7 }); raam(p, M + 76, yM + 22, 14, 12, { sd: 9 }); lichten.push([15 - 50, yM + 28 - yV], [83 - 50, yM + 28 - yV]);
    // bel aan een beugel naast de deur, met touwtje
    const bx = dx + 17, by = yM + 21; p.rect(bx - 6, by - 2, 2, 9, '#3d3752').rect(bx - 6, by - 1, 9, 2, '#3d3752').rect(bx - 6, by - 1, 9, 1, '#7e869b');
    p.tekst(bx - 4, by + 1, ['...ddd...', '..eddcb..', '..eddcb..', '..eddcb..', '.eedddcb.', '.eedddcb.', 'eeeddddcb', 'bbbbbbbba', '...aba...'], { a: '#6b3a35', b: '#96532f', c: '#c47a30', d: '#f4c752', e: '#ffe58a' }); p.rect(bx, by + 10, 1, 6, '#f7ecd4').rect(bx - 1, by + 15, 3, 2, '#e2553f');
    // palen, hekje en trede
    const top = yM + 14, onder = yB + vl; for (const [a, b] of [[0, 25], [68, 96]]) { p.rect(M + a, onder - 9, b - a, 8, '#7d4c40'); for (let y = onder - 7; y < onder - 1; y += 3) p.rect(M + a, y, b - a, 1, '#6b4038'); for (let x = a + 4; x < b; x += 5) p.rect(M + x, onder - 10, 2, 9, '#e0ac74').rect(M + x + 1, onder - 10, 1, 9, '#c08a58'); p.rect(M + a, onder - 12, b - a, 2, '#f3cc92').rect(M + a, onder - 10, b - a, 1, '#a86f4a').rect(M + a, onder - 1, b - a, 1, '#e0ac74'); }
    for (const x of [-2, 26, 64, w - 2]) { p.rect(M + x, top, 4, onder - top, '#a86f4a').rect(M + x, top, 1, onder - top, '#e8b87e').rect(M + x + 3, top, 1, onder - top, '#6b4038').rect(M + x - 1, onder - 3, 6, 3, '#855340').rect(M + x - 1, onder - 3, 6, 1, '#e0ac74'); }
    p.rect(dx - 11, yB + vl, 23, 3, '#c08a58').rect(dx - 11, yB + vl, 23, 1, '#f3cc92').rect(dx - 11, yB + vl + 3, 23, 4, '#7d4c40');
    // afdak over de palen
    goot(p, M - 7, M + w + 7, yM - 1, KGROEN); pan(p, M, yM + 1, t => -5 - t * 4, t => w + 5 + t * 4, 15, 12, KGROEN); for (let y = 1; y < 6; y++) for (let x = -9; x < w + 9; x++) { const q = p.get(M + x, yM + y); if (q) p.set(M + x, yM + y, D.mix(q, K('#2a2050'), .62 - y * .08)); } goot(p, M - 9, M + w + 9, yM + 16, KGROEN); p.rect(M - 7, yM + 18, w + 14, 1, '#54313a');
    // bord met pontje, op twee pootjes op het afdak
    const sx = dx - 14, sy = yM - 13; p.rect(sx + 3, sy + 16, 2, 7, '#54313a').rect(sx + 24, sy + 16, 2, 7, '#54313a');
    bordje(p, sx, sy, ['.........rrrrrrr.........', '........rrrrrrrrr........', '.........hhhhhhh.........', '.........hwwhwwh.........', '.........hwwhwwh.........', 'bb.......hhhhhhh.......bb', '.bb.b.b.bhhhhhhhb.b.b.bb.', '..bbbbbbbbbbbbbbbbbbbbb..', '..ddddddddddddddddddddd..', 'aa.ddddddddddddddddddd.aa', 'aaeaaaeeaaaeaaaaeeaaaeaaa', '.aaa..aaa..aaaa..aaa..aa.'], { r: '#e2553f', h: '#4d7c98', w: '#fff8ec', b: '#855340', d: '#5a3640', a: '#4c8fb0', e: '#c8ecec' });
    schoorsteen(p, M + 72, 2); p.rand();
    return { c: p.klaar(), ox: M + 50, oy: yV, w, lichten, rook: [72 + 5 - 50, 2 - yV], deur: 41 - 50 };
  };

  // Vissershuis: puntgevel naar voren, met een lage schuur ernaast
  D.T.vissershuis = () => {
    const w = 92, hw = 34, M = 10, muur = 38, diep = 26, th = 33, y0 = 8, ty = y0 + diep, yM = ty + th, yB = yM + muur, c = M + hw, p = new D.Doek(w + M * 2, yB + 7), lichten = [];
    const kl = ['#5f8398', '#86adbd', '#97bfcb', '#abd0d6'], wit = '#e8dcc8', k = BLAUW.map(K), hel = th / hw;
    const verf = (x, y) => { let q = plank(kl, x, y + 50, false, 6); const s = D.fbm(x / 5, y / 2.5, 9); if (s > .66) q = K(R(x, y, 2) > .4 ? '#b9a28c' : '#a08a7c'); return q; };
    // schuurtje rechts, iets lager
    for (let y = 8; y < muur; y++) for (let x = hw * 2; x < w; x++) { let q = verf(x, y); if (y < 19) q = paars(q, y < 17 ? .5 : .28); if (x < hw * 2 + 4) q = paars(q, .35); if (x > w - 6) q = paars(q, .2); p.set(M + x, yM + y, q); }
    pan(p, M, yM - 12, () => hw * 2 - 2, t => w + 1 + t * 6, 25, 5, BLAUW); nok(p, M + hw * 2, M + w + 1, yM - 12, BLAUW); goot(p, M + hw * 2, M + w + 7, yM + 13, BLAUW);
    hout(p, M + w - 3, yM + 15, 3, muur - 15, wit);
    // voorgevel
    for (let y = -th; y < muur; y++) for (let x = -hw; x < hw; x++) { const rnd = y + th - Math.abs(x) * hel; if (rnd < 0) continue; let q = verf(x + hw, y); if (rnd < 11 ) q = paars(q, .42); if (x > hw - 6) q = paars(q, .18); p.set(c + x, yM + y, q); }
    // dakvlakken links en rechts van de nok, pannen lopen naar achteren
    for (let X = 0; X <= hw + 6; X++) for (const s of [-1, 1]) for (let v = 0; v < diep + 6; v++) {
      const Y = Math.round(ty + X * hel) + 5 - v, rij = X / 6 | 0, z0 = v + (rij & 1) * 4, n = z0 >> 3, z = z0 % 8, u = X % 6, q = R(n, rij, s + 20); let t = q > .8 ? 3 : q > .25 ? 2 : 1;
      if (u === 5 || z === 7) t = 0; else if (u === 0 && t < 3) t--; let kk = k[Math.max(0, t)]; kk = s < 0 ? D.mix(kk, [255, 236, 180], .14) : D.mix(kk, [50, 30, 90], .24); if (v < 2) kk = K(v ? wit : '#a99a98'); else if (v === 2) kk = k[3]; if (X < 2 && v > 2) kk = k[v % 9 === 0 ? 0 : s < 0 || !X ? 3 : 2]; if (X === hw + 6 && v > 1) kk = k[0]; p.set(c + s * X, Y, kk); }
    hout(p, M, yM + 7, 3, muur - 7, wit); hout(p, M + hw * 2 - 3, yM + 7, 3, muur - 7, wit); voet(p, M, yB, w, 6);
    deur(p, M + 16, yB, '#a8434a'); raam(p, M + 49, yB - 27, 12, 13, { sd: 5 }); lichten.push([55 - 46, -20]);
    // bord met vis aan een beugel
    p.rect(M + 26, yB - 29, 18, 1, '#3b2a3e').rect(M + 28, yB - 28, 1, 2, '#3b2a3e').rect(M + 41, yB - 28, 1, 2, '#3b2a3e');
    bordje(p, M + 27, yB - 26, ['....bb......', '..bbbbbb...b', '.bbbbbbbb.bb', 'bkbbbbbbbbbb', 'lllllllbbbb.', '.lllllll..bb', '...lll.....b'], { b: '#34628a', l: '#6aa7c8', k: '#fff8ec' });
    // reddingsboei in de punt
    for (let y = -8; y <= 8; y++) for (let x = -8; x <= 8; x++) { const r = Math.hypot(x, y); if (r > 8.4 || r < 3.6) continue; const rood = Math.abs(Math.abs(x) - Math.abs(y)) > 3.4; let q = K(rood ? '#fff8ec' : '#e2553f'); if (r > 7 && x + y > 0 || r < 4.6 && x + y < 0) q = paars(q, .4); p.set(c + x, yM - 5 + y, q); }
    // hengel staat op de grond en leunt tegen de goot, met molen, snoer en dobber
    const ex = M + 98, ey = yM - 14, hx = M + 72; lijn(p, hx + 1, yB, ex, ey, '#54313a', 2); lijn(p, hx, yB, ex, ey, '#f3cc92', 1); lijn(p, hx, yB, hx + 5, yB - 10, '#6b4038', 3); lijn(p, hx, yB, hx + 5, yB - 10, '#a86f4a', 1);
    p.rect(hx + 8, yB - 14, 5, 5, '#3d3752').rect(hx + 9, yB - 13, 3, 3, '#a3abb5').rect(hx + 13, yB - 12, 2, 1, '#3d3752');
    p.rect(ex, ey, 1, 36, '#f7ecd4').rect(ex - 1, ey + 36, 3, 3, '#e2553f').rect(ex - 1, ey + 39, 3, 2, '#fff8ec');
    p.rand(); return { c: p.klaar(), ox: M + 46, oy: yB, w, lichten, rook: null, deur: 16 - 46 };
  };
}

// Boten. Alles wat drijft heeft een open onderkant met schuim: de grond tekent het water, niet wij.
{
  const PAARS = K('#3a2050'), WARM = K('#ffe6b0'), SCHUIM = '#a8e4e4';
  const licht = (c, t) => D.mix(typeof c === 'string' ? K(c) : c, WARM, t), donker = (c, t) => D.mix(typeof c === 'string' ? K(c) : c, PAARS, t);
  // tekenen, rand eromheen, de rand onder water weer weg en schuim ervoor in de plaats; na(p) komt boven op de rand
  const drijf = (w, h, lijn, f, na) => doe(w, h, p => {
    f(p); const vol = new Uint8Array(w * h); for (let i = 0; i < w * h; i++) vol[i] = p.d[i * 4 + 3] ? 1 : 0;
    p.rand();
    for (let x = 0; x < w; x++) for (let y = h - 1; y >= lijn(x); y--) if (!vol[y * w + x]) p.d[(y * w + x) * 4 + 3] = 0;
    for (let x = 0; x < w; x++) for (let y = h - 1; y > 0; y--) if (vol[y * w + x]) { if (y + 1 < lijn(x)) break; const q = R(x >> 2, 5, w); if (q > .3) p.set(x, y + 1, SCHUIM); if (q > .72 && x & 2) p.set(x, y + 2, SCHUIM); if (q < .22) p.set(x, y, SCHUIM); break; }
    if (na) na(p);
  }, false);

  // Romp met de boeg naar rechts. x0..x1 lengte, cy hart van het boord, b halve breedte, H hoogte boven water, zeeg = hoe ver de boeg omhoog loopt
  const romp = o => {
    const { x0, x1, cy, b, H, zeeg, steven } = o, L = x1 - x0, xw = x1 - steven;
    const half = (x, eind, B) => { const u = (x - x0) / (eind - x0); if (u > 1) return 0; const achter = Math.min(1, .55 + .45 * Math.sqrt(Math.min(1, (x - x0) / (L * .1)))); return B * achter * (u < .5 ? 1 : Math.sqrt(Math.max(0, 1 - ((u - .5) / .5) ** 2.3))); };
    const op = x => { const u = (x - x0) / L; return zeeg * Math.max(0, (u - .35) / .65) ** 2 + zeeg * .2 * Math.max(0, .3 - u) / .3; };
    const r = { achter: x => Math.round(cy - half(x, x1, b) - op(x)), voor: x => Math.round(cy + half(x, x1, b) - op(x)) };
    r.water = x => x <= xw ? Math.round(cy + H + half(x, xw + 1, b)) : Math.round(cy + H - (H + zeeg - 2) * ((x - xw) / steven) ** 1.25);
    r.teken = p => { for (let x = x0; x <= x1; x++) {
      const a = r.achter(x), v = r.voor(x), w = Math.max(v + 2, r.water(x)), u = (x - x0) / L, d = u < .1 ? .0 : u > .62 ? (u - .62) * .9 : .06;
      for (let y = a; y <= v; y++) {
        const i = y - a, wand = o.wand;
        let c = i < o.boord || v - y < o.boord ? null : i < wand + o.boord ? donker(o.binnen, i < o.boord + 1 ? .5 : .28) : (y - cy + 60) % o.plank === 0 ? donker(o.dek, .32) : R((x + (y / o.plank | 0) * 13) / 17 | 0, y / o.plank | 0, 4) > .55 ? licht(o.dek, .14) : K(o.dek);
        if (c && x < x0 + o.boord + 1) c = null;
        if (!c) c = v - y < o.boord ? (v === y && o.boord > 1 ? K('#c08a58') : K('#f3cc92')) : i === 0 ? K('#f3cc92') : K('#e0ac74');
        p.set(x, y, c);
      }
      for (let y = v + 1; y <= w; y++) {
        const i = y - v, h = r.water(x) - v, t = i / Math.max(1, h); let c = o.verf;
        if (i === 1) c = donker(c, .45); else if (i > o.bies && i <= o.bies + o.biesB) c = K('#fff8ec');
        else if (w - y < o.onder) c = donker(c, .55); else if ((i - o.bies - o.biesB) % 5 === 4 && i > o.bies + 2 && o.naden) c = donker(c, .24);
        else c = t < .5 ? licht(c, .1 + (u < .55 ? .06 : 0)) : K(c);
        p.set(x, y, donker(c, Math.min(.42, d)));
      }
    } };
    return r;
  };

  D.T.visboot = () => {
    const r = romp({ x0: 3, x1: 110, cy: 58, b: 13, H: 17, zeeg: 9, steven: 11, boord: 2, wand: 4, plank: 4, binnen: '#a86f4a', dek: '#c08a58', verf: '#e2553f', bies: 2, biesB: 2, onder: 4, naden: 1 });
    return drijf(114, 92, x => x < 100 ? 68 : 99, p => {
      r.teken(p);
      // schaduw op het dek: rechts van het stuurhutje en onder de spullen
      const schaduw = (x, y, w, h) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const c = p.get(x + i, y + j); if (c && y + j < r.voor(x + i) - 1) p.set(x + i, y + j, donker(c, .34)); } };
      schaduw(46, 53, 8, 13); schaduw(12, 66, 36, 2);
      // mast
      p.rect(63, 5, 3, 52, '#a86f4a').rect(63, 5, 1, 52, '#e0ac74').rect(65, 5, 1, 52, '#6b4038').rect(61, 55, 7, 3, '#855340').rect(61, 55, 7, 1, '#c08a58').rect(63, 4, 3, 1, '#f3cc92');
      // opgerold zeil aan de giek, naar de boeg toe
      p.rect(66, 33, 32, 2, '#855340').rect(66, 33, 32, 1, '#c08a58');
      for (let x = 67; x < 96; x++) { const h = 6 - (x > 92 ? x - 92 : 0) + (x % 8 < 5 ? 1 : 0), y0 = 33 - h; for (let y = y0; y < 33; y++) p.set(x, y, x % 8 === 6 ? '#a86f4a' : y === y0 ? '#fff8ec' : y > 30 ? '#c9b3b4' : x % 8 === 7 ? '#dccabc' : '#f7ecd4'); }
      // vlaggetje, waait naar rechts
      for (let i = 0; i < 13; i++) { const g = i > 4 && i < 10 ? 1 : 0; for (let j = 0; j < 8 - (i > 9 ? 2 * (i - 9) : 0); j++) p.set(66 + i, 6 + g + j + (i > 9 ? i - 9 : 0), i > 5 && i < 8 ? '#fff8ec' : j < 2 ? '#7fb9d0' : '#4c8fb0'); }
      // stuurhutje: voorkant, donkere rechterkant, dak met dikte
      const hx = 13, hb = 34, hy = 38, hh = 28;
      p.rect(hx, hy, hb, hh, '#f7ecd4').rect(hx, hy, 2, hh, '#fff8ec').rect(hx + hb - 4, hy, 4, hh, '#b99aa6').rect(hx + hb - 4, hy, 1, hh, '#7a5a70');
      for (let y = hy + 3; y < hy + hh; y += 4) p.rect(hx + 2, y, hb - 6, 1, '#dfcdb8');
      p.rect(hx, hy, hb, 3, '#9a7f92').rect(hx, hy + hh - 2, hb, 2, '#6b4038').rect(hx, hy + hh - 2, hb - 4, 1, '#855340');
      p.rect(hx + 3, hy + 5, 12, 23, '#6b4038').rect(hx + 4, hy + 6, 10, 22, '#4c8fb0').rect(hx + 4, hy + 6, 1, 22, '#7fb9d0').rect(hx + 7, hy + 6, 1, 22, '#376f92').rect(hx + 11, hy + 6, 1, 22, '#376f92').rect(hx + 11, hy + 17, 2, 2, '#ffd66e');      p.rect(hx + 17, hy + 6, 12, 12, '#6b4038').rect(hx + 17, hy + 6, 12, 1, '#b37a55').rect(hx + 16, hy + 18, 14, 1, '#c48a5c');
      for (let j = 0; j < 10; j++) for (let i = 0; i < 10; i++) p.set(hx + 18 + i, hy + 7 + j, (i + j) % 11 < 3 ? '#c8ecec' : j < 3 ? '#4d7c98' : '#76b4c4');
      for (let y = 0; y < 15; y++) { const s = y < 12 ? (11 - y) / 4 | 0 : 0; for (let x = hx - 3 + s; x < hx + hb + 3 - s; x++) p.set(x, 25 + y, y > 11 ? donker('#376f92', y === 14 ? .5 : .25) : y === 0 ? '#9fd0de' : y === 11 ? '#7fb9d0' : (x - hx + 30) % 6 === 0 ? '#376f92' : x > hx + hb - 5 ? '#40809f' : '#4c8fb0'); }
      // schoorsteentje op het dak
      p.rect(19, 15, 6, 15, '#5d6480').rect(19, 15, 2, 15, '#a3abb5').rect(24, 15, 1, 15, '#3d3752').rect(18, 14, 8, 3, '#7e869b').rect(18, 14, 8, 1, '#c3cad2').rect(20, 14, 4, 1, '#3d3752').rect(19, 21, 6, 2, '#e2553f');
      // viskist met drie vissen
      schaduw(74, 63, 22, 3);
      p.rect(74, 48, 19, 9, '#5a3640').rect(74, 48, 19, 1, '#f3cc92').rect(74, 48, 1, 9, '#e0ac74').rect(92, 48, 1, 9, '#855340').rect(74, 57, 19, 7, '#e0ac74').rect(74, 57, 19, 1, '#f3cc92').rect(74, 60, 19, 1, '#855340').rect(90, 58, 3, 6, '#a86f4a').rect(74, 64, 19, 1, '#5a3640').rect(73, 48, 1, 17, '#5a3640').rect(93, 48, 1, 17, '#5a3640').rect(74, 47, 19, 1, '#5a3640');
      [[76, 49], [81, 51], [77, 53]].forEach(([x, y]) => { p.rect(x + 1, y, 7, 3, '#8fc4d4').rect(x + 1, y, 7, 1, '#d8f2ee').rect(x + 8, y + 1, 1, 1, '#8fc4d4').rect(x + 9, y, 1, 3, '#8fc4d4'); p.set(x + 2, y + 1, '#2b3a5c'); });
      // touwrol
      schaduw(52, 64, 14, 4);
      for (let y = -4; y <= 6; y++) for (let x = -6; x <= 6; x++) { const b = Math.hypot(x / 6.3, y / 4.2), z = y > 0 && Math.hypot(x / 6.3, (y - 2) / 4.2) <= 1; if (b <= 1) p.set(59 + x, 62 + y, b < .3 ? '#6b4038' : (b * 6 | 0) & 1 ? '#f3e6c8' : '#c9a578'); else if (z) p.set(59 + x, 62 + y, '#a8806a'); }
      // autobanden als stootkussen, aan een touwtje
      [[25, 78], [53, 78], [79, 74]].forEach(([x, y]) => { p.rect(x, r.voor(x) - 1, 1, y - r.voor(x) - 2, '#f3e6c8'); for (let j = -5; j <= 5; j++) for (let i = -5; i <= 5; i++) { const q = Math.hypot(i, j); if (q < 5.5 && q > 1.9) p.set(x + i, y + j, q > 4.6 ? '#2c2744' : i + j < -3 ? '#7e869b' : i + j < 2 ? '#4b4560' : '#3d3752'); } });
    });
  };

  D.T.roeiboot = (kleur = '#4c8fb0') => {
    const r = romp({ x0: 2, x1: 53, cy: 12, b: 9, H: 6, zeeg: 3, steven: 5, boord: 2, wand: 2, plank: 4, binnen: '#855340', dek: '#a86f4a', verf: kleur, bies: 1, biesB: 1, onder: 2 });
    return drijf(56, 30, x => x < 49 ? 17 : 29, p => {
      r.teken(p);
      [13, 30].forEach(x => { for (let i = 0; i < 6; i++) { const a = r.achter(x + i) + 2, b = r.voor(x + i) - 2; for (let y = a; y <= b; y++) p.set(x + i, y, i === 0 ? '#f3cc92' : i === 5 ? '#6b4038' : '#e0ac74'); } for (let y = r.achter(x + 6) + 3; y <= r.voor(x + 6) - 2; y++) p.set(x + 6, y, '#6b4038'); });
      [26, 27, 28].forEach(x => { const c = x === 27 ? '#fff6cf' : '#3d3752'; p.rect(x, r.achter(x) - 1, 1, 2, c).rect(x, r.voor(x) - 1, 1, 2, c); });
      // riemen liggen op de bankjes, blad naar achteren
      [8, 14].forEach(y => { p.rect(12, y, 30, 2, '#fff8ec').rect(12, y + 1, 30, 1, '#a8806a').rect(6, y - 1, 8, 4, '#fff8ec').rect(6, y + 2, 8, 1, '#c9b3b4').rect(8, y - 1, 2, 4, kleur).rect(39, y, 3, 2, '#6b4038'); });
    });
  };

  // Pont. D.T.pont('hek') geeft alleen het voorste hek, even groot, om over mensen aan boord heen te tekenen.
  D.T.pont = deel => {
    // palen met een leuning en een touw eronder; om = donkere omtrek, nodig waar het voor het dek langs loopt
    const palen = [12, 34, 55, 76], hek = (p, y, om) => {
      if (om) { p.rect(12, y - 15, 68, 5, '#5a3640'); palen.forEach(x => p.rect(x - 1, y - 17, 6, 18, '#5a3640')); }
      for (let q = 0; q < 3; q++) for (let x = palen[q] + 4; x < palen[q + 1]; x++) { const n = (x - palen[q] - 4) / (palen[q + 1] - palen[q] - 5), z = Math.round(Math.sin(n * Math.PI) * 2); p.set(x, y - 8 + z, '#f3e6c8'); if (om) p.set(x, y - 7 + z, '#5a3640'); }
      p.rect(12, y - 14, 68, 3, '#c98f5a').rect(12, y - 14, 68, 1, '#f3cc92');
      palen.forEach(x => p.rect(x, y - 16, 4, 16, '#c98f5a').rect(x, y - 16, 1, 16, '#f3cc92').rect(x + 3, y - 16, 1, 16, '#855340').rect(x, y - 16, 4, 2, '#ffe6b0'));
    };
    if (deel === 'hek') return doe(92, 70, p => hek(p, 57, 1), false);
    return drijf(92, 70, x => x < 11 || x > 80 ? 53 : 60, p => {
      // kleppen: lopen af naar het water, met latten tegen het uitglijden
      for (let i = 0; i < 10; i++) [[10 - i, 0], [81 + i, 1]].forEach(([x, re]) => { const z = i * .5 | 0; for (let y = 29; y < 53; y++) p.set(x, y + z, i === 0 ? '#5d6480' : i === 4 || i === 8 ? '#e0ac74' : i === 5 || i === 9 ? '#5a3640' : donker((y - 29) % 5 === 4 ? '#6b4038' : '#a86f4a', re ? .16 : .04)); p.rect(x, 53 + z, 1, 2, '#6b4038'); });
      // dek: planken in de lengte, zo leest het als vloer
      for (let y = 23; y < 58; y++) for (let x = 11; x < 81; x++) { const n = (y - 24) / 5 | 0, u = (y - 24) % 5, v = (x + n * 23) % 46; p.set(x, y, y === 23 || x === 11 ? '#c98f5a' : u === 4 ? '#6b4038' : v === 0 ? '#6b4038' : (v === 2 || v === 44) && u === 1 ? '#6b4038' : u === 0 ? '#b67e54' : R((x + n * 23) / 46 | 0, n, 8) > .6 ? '#9a6648' : '#a86f4a'); }
      // voorkant: dikke balk op drijvers
      p.rect(11, 58, 70, 4, '#c08a58').rect(11, 58, 70, 1, '#f3cc92').rect(11, 61, 70, 1, '#6b4038').rect(11, 62, 70, 5, '#4a3048');
      for (let x = 15; x < 74; x += 17) { p.rect(x, 62, 11, 5, '#855340').rect(x, 62, 11, 1, '#5a3640').rect(x, 63, 11, 1, '#a86f4a').rect(x + 2, 62, 1, 5, '#7e869b').rect(x + 8, 62, 1, 5, '#5d6480'); }
      p.rect(77, 58, 4, 9, '#6b4038');
      // slagschaduw van het achterste hek
      for (let x = 14; x < 81; x++) for (const y of [28, 29, 30]) p.set(x, y, donker(p.get(x, y), .3));
      hek(p, 27);
      // trektouw over de katrol
      p.rect(0, 3, 92, 1, '#f3e6c8').rect(0, 4, 92, 1, '#c9a578');
      p.rect(43, 8, 5, 20, '#a86f4a').rect(43, 8, 2, 20, '#e0ac74').rect(47, 8, 1, 20, '#6b4038').rect(41, 26, 9, 3, '#5d6480').rect(41, 26, 9, 1, '#a3abb5');
      for (let j = -5; j <= 5; j++) for (let i = -5; i <= 5; i++) { const q = Math.hypot(i, j); if (q < 5.4) p.set(45 + i, 8 + j, q < 1.5 ? '#f4c752' : q > 4.2 ? '#3d3752' : i + j < 0 ? '#a3abb5' : '#7e869b'); }
      // lantaarn op de hoekpaal
      p.rect(75, 7, 6, 1, '#9a97ae').rect(74, 8, 8, 9, '#3d3752').rect(75, 9, 6, 6, '#ffd772').rect(76, 10, 3, 4, '#fff6cf');
      for (let x = 14; x < 81; x++) p.set(x, 56, donker(p.get(x, 56), .3));
      hek(p, 57, 1);
    });
  };

  // Roeiboot op zijn kop op het strand, half geverfd
  D.T.bootKiel = () => doe(76, 38, p => {
    const oud = '#b98a6e', nieuw = '#4c8fb0', x0 = 3, x1 = 55;
    // blokken waar het boord op rust
    [11, 38].forEach(x => p.rect(x, 25, 7, 5, '#6b4038').rect(x, 25, 2, 5, '#855340'));
    for (let x = x0; x <= x1; x++) {
      const u = (x - x0) / (x1 - x0), f = u < .45 ? .86 + .14 * Math.sqrt(u / .45) : Math.sqrt(Math.max(0, 1 - ((u - .45) / .55) ** 2.2)), v = Math.round(16 + 10 * f), kiel = Math.round(16 - 8 * f), a = kiel - Math.round(3 * f);
      for (let y = a; y <= v; y++) {
        const t = (y - kiel) / Math.max(1, v - kiel), vers = x < 27 + Math.round((R(y >> 1, 3) - .5) * 10); let c = K(vers ? nieuw : oud);
        if (y > v - 2) c = K(y === v ? '#855340' : '#f3cc92');
        else if (y < kiel) c = licht(c, .4);
        else { const n = t * 4, k = Math.floor(n), eerst = Math.floor((y - 1 - kiel) / Math.max(1, v - kiel) * 4); c = k > eerst && k ? donker(c, .42) : k === 0 ? licht(c, .22) : k === 1 ? licht(c, .08) : k === 2 ? c : donker(c, .16); }
        if (x < x0 + 2) c = licht(c, .25); else if (u > .7) c = donker(c, (u - .7) * .9); p.set(x, y, c);
      }
      // kielbalk met een vin bij de achtersteven, loopt voor over in de steven
      const vin = x < 15 ? Math.min(3, (15 - x) >> 1) : 0; p.rect(x, kiel - 1 - vin, 1, 3 + vin, '#c08a58'); p.set(x, kiel - 1 - vin, '#f3cc92'); p.set(x, kiel + 1, '#6b4038');
    }
    // riem op het zand ervoor
    p.rect(8, 33, 38, 2, '#e0ac74').rect(8, 34, 38, 1, '#a86f4a').rect(44, 32, 10, 4, '#fff8ec').rect(44, 35, 10, 1, '#c9b3b4').rect(47, 32, 2, 4, nieuw).rect(8, 33, 4, 2, '#6b4038');
    // verfpot met kwast erop
    p.rect(61, 25, 12, 11, '#7e869b').rect(61, 25, 3, 11, '#c3cad2').rect(70, 25, 3, 11, '#5d6480').rect(61, 29, 12, 3, '#fff8ec').rect(62, 23, 10, 4, '#a3abb5').rect(63, 24, 8, 2, '#6fb3d0').rect(65, 26, 2, 5, '#6fb3d0');
    for (let i = 0; i < 9; i++) p.rect(67 + (i >> 1), 23 - i, 2, 1, i < 2 ? '#a3abb5' : '#e2553f');
  });

  // Brede drijver, daarop een toren met witte band en een lampje
  D.T.boei = () => drijf(28, 38, () => 27, p => {
    const kl = (c, s) => s < -.5 ? licht(c, .32) : s > .72 ? donker(c, .45) : s > .3 ? donker(c, .24) : K(c), cx = 13.5;
    const schijf = (y0, y1, b0, b1, plat, f) => { for (let y = y0; y <= y1 + plat; y++) for (let x = 2; x < 26; x++) { const yy = Math.min(y, y1), b = b0 + (b1 - b0) * (yy - y0) / (y1 - y0), s = (x - cx) / b; if (Math.abs(s) > 1 || y > y1 + plat * Math.sqrt(1 - s * s)) continue; p.set(x, y, kl(f(y - plat * Math.sqrt(1 - s * s)), s)); } };
    schijf(27, 31, 11.6, 11.6, 4, y => y < 28.4 ? '#fff8ec' : '#e2553f');
    for (let y = -4; y <= 4; y++) for (let x = 2; x < 26; x++) { const q = Math.hypot((x - cx) / 11.6, y / 4.4); if (q <= 1) p.set(x, 27 + y, q > .84 ? '#ffb08a' : y < 0 ? '#c9503f' : '#e2553f'); }
    schijf(9, 26, 4, 7.4, 2, y => y >= 13 && y < 19 ? '#fff8ec' : '#e2553f');
    p.rect(8, 8, 12, 2, '#a3abb5').rect(16, 8, 4, 2, '#5d6480').rect(10, 3, 8, 5, '#3d3752').rect(11, 3, 6, 4, '#ffd772').rect(12, 3, 2, 3, '#fff6cf').rect(11, 2, 6, 1, '#9a97ae');
  });


}

// Stapel boomstammen: vijf stammen, twee op drie, de zaagvlakken naar je toe, het hout loopt naar achteren.
D.T.houtstapel = () => doe(48, 42, p => { const stam = (x, y) => { for (let d = 11; d >= 0; d--) for (let j = -6; j <= 6; j++) for (let i = -6; i <= 6; i++) if (Math.hypot(i, j) <= 6.2) p.set(x + i, y + j - d, d ? (i < -2 ? '#a86f4a' : i > 3 ? '#54313a' : (j + d) % 5 === 0 ? '#6b4038' : '#855340') : Math.hypot(i, j) > 5 ? '#6b4038' : Math.hypot(i, j) > 3.4 ? '#e0ac74' : Math.hypot(i, j) > 2.2 ? '#c08a58' : Math.hypot(i, j) > 1 ? '#f0cb92' : '#c08a58'); }; [[10, 33], [24, 33], [38, 33], [17, 22], [31, 22]].forEach(([x, y]) => stam(x, y)); });
// Oud bootje op het gras, vol bloemen.
D.T.bloemboot = () => doe(66, 36, p => { const half = x => { const u = (x - 3) / 59; return 9 * (u < .15 ? .75 + u * 1.6 : u < .55 ? 1 : Math.sqrt(Math.max(0, 1 - ((u - .55) / .45) ** 2.2))); };
  for (let x = 3; x < 62; x++) { const b = half(x), v = Math.round(17 + b), o = Math.round(26 + b * .75) - (x > 52 ? (x - 52) >> 1 : 0); for (let y = v; y <= o; y++) p.set(x, y, (y - v) % 4 === 3 ? '#6b7c8c' : R(x >> 2, y >> 1, 61) > .72 ? '#a86f4a' : x > 46 ? '#6f93a4' : '#9cc0c8'); for (let y = Math.round(17 - b); y < v; y++) p.set(x, y, y - Math.round(17 - b) < 2 || v - y < 3 ? (v - y === 1 ? '#c08a58' : '#f3cc92') : '#4a2c38'); }
  for (let i = 0; i < 90; i++) { const x = 7 + R(i, 1, 62) * 48 | 0, b = half(x) - 3, y = 15 + (R(i, 2, 62) * 2 - 1) * b | 0; if (b > 1) p.rect(x, y, 3, 2, GROEN[2 + (R(i, 3, 62) * 3 | 0)]); }
  [[9, 13, 0], [16, 18, 1], [21, 9, 2], [28, 16, 0], [34, 10, 1], [39, 18, 2], [45, 12, 0], [50, 17, 1], [14, 9, 2], [33, 20, 0]].forEach(([x, y, c]) => { const k = ['#f27a86', '#fff4d8', '#a9a4f0'][c]; p.rect(x - 1, y, 4, 2, k).rect(x, y - 1, 2, 4, k).rect(x, y, 2, 2, '#f4c752'); }); });
