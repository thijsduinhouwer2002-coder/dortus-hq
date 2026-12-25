// Twee dingen die groot in beeld komen, voor dag 1 tot en met 4:
//   het vel van Prul   vanzelf op dag 1, als hij het heeft opgehangen (terwijl Truus er iets van zegt). Daarna bij de blauwe kraam nog eens te lezen met E (scherm D.prulvel).
//   de avondregel      aan het eind van dag 2, 3 en 4 gaat het boekje één keer vanzelf open, met de regel van die dag (scherm D.dagregel). Dag 1 heeft zijn eigen boekje (46-w1-begin.js).
//                      D.avondregel(dan): geeft true als het boekje opengaat. dan() komt als het dicht is. S.regel is de laatste dag die erin staat.
(() => {
  const M = D.motor, { S, ik, wie, w, klank } = M, T = D.dagen, N = D.noise, R = D.hash, K = D.kleur, $ = id => document.getElementById(id), cg = $('s').getContext('2d'), klem = (v, a, b) => Math.max(a, Math.min(b, v));
  // letters van precies één spelpixel, en dan twee of drie keer zo groot
  const groot = (g, t, x, y, n, kl) => { if (!t) return; const b = D.prent.breed(t) + 2, c = D.mk(b, 16); D.prent.schrijf(c.getContext('2d'), t, 1, 0, kl); g.imageSmoothingEnabled = false; g.drawImage(c, 0, 0, b, 16, Math.round(x), Math.round(y), b * n, 16 * n); };
  const midden = (g, t, x, y, n, kl) => groot(g, t, x - D.prent.breed(t) * n / 2, y, n, kl);

  // ---- het vel
  const VB = 356, VH = 218, vellen = {}, feest = () => klem(31 - D.toondag(), 0, 30);
  const vel = n => vellen[n] ||= (() => { const p = new D.Doek(VB + 16, VH + 30), licht = K('#fbf0d2'), geel = K('#f0dcae'), bruin = K('#d2ac74'), rand = K('#8a5a3c');
    // gescheurde randen, vlekken, een vouw in het midden
    const in1 = (x, y) => { const l = 3 + N(y / 7, 1, 301) * 5, r = VB - 3 - N(y / 7, 2, 301) * 5, t = 2 + N(x / 11, 3, 301) * 3, o = VH - 3 - N(x / 6, 4, 301) * 7; return x > l && x < r && y > t && y < o; };
    for (let y = 0; y < VH; y++) for (let x = 0; x < VB; x++) { if (!in1(x, y)) continue; const Y = y + 12; let k = N(x / 34, y / 22, 302) > .6 ? geel : licht; if (R(x >> 1, y, 303) > .985) k = bruin; const buiten = !in1(x - 2, y) || !in1(x + 2, y) || !in1(x, y - 2) || !in1(x, y + 2), naast = !in1(x - 7, y) || !in1(x + 7, y) || !in1(x, y - 6) || !in1(x, y + 7); if (naast) k = D.mix(k, bruin, .42); if (buiten) k = rand; if (y === VH >> 1 && !buiten) k = D.mix(k, bruin, .6); if (y === (VH >> 1) + 1 && !buiten) k = K('#fffaf0'); p.set(x + 8, Y, k); }
    // het zit vast met roze slijm, en dat druipt
    for (const [x, b, l] of [[60, 34, 15], [186, 46, 22], [310, 30, 12]]) { p.schaduwbol(x, 12, b / 2 + 2, 9, ['#7a1f6e', '#ad2f86', '#e0509c', '#ff80b4', '#ffbcd0'].map(K), x, .06); for (let i = 0; i < 4; i++) { const X = x - b / 2 + 4 + i * (b - 8) / 3 | 0, h = 5 + R(i, x, 304) * l | 0; p.rect(X - 1, 14, 6, h + 1, '#ad2f86').rect(X, 14, 4, h, '#e0509c').rect(X, 14, 1, h - 2, '#ff80b4').rect(X + 1, 14 + h - 3, 1, 2, '#ffbcd0'); } }
    // het zegel van de burgemeester
    p.schaduwbol(318, VH - 24, 19, 18, ['#6e1a30', '#8a2438', '#b0343c', '#d8505a'].map(K), 9, .08); p.schaduwbol(318, VH - 25, 13, 12, ['#8a2438', '#a82c40', '#c03c48'].map(K), 5, .05); p.rect(311, VH - 32, 14, 3, '#f0a8a0').rect(313, VH - 38, 10, 7, '#f0a8a0').rect(313, VH - 34, 10, 1, '#8a2438').rect(312, VH - 27, 12, 2, '#d8707a');
    const c = p.klaar(), g = c.getContext('2d'), m = (VB >> 1) + 8, kop = n > 1 ? `NOG ${n} DAGEN` : n ? 'NOG 1 DAG' : 'VANDAAG';
    midden(g, kop, m, 50, 3, '#8a2438'); g.fillStyle = '#c08f58'; g.fillRect(m - 120, 104, 240, 2);
    const tekst = D.BOEK.papier.replace(/^[^.]*\.\s*/, ''); (l => l.forEach((t, i) => midden(g, t, m, 118 + i * 30, 2, '#4a2412')))(D.prent.regels(tekst, 158)); groot(g, 'Burgemeester Prul', 40, VH - 28, 1, '#7a5238'); return c; })();
  // het hangt scheef: de rechterkant zakt een paar pixels
  const zwaai = (g, c, x, y) => { for (let i = 0; i < c.width; i += 31) g.drawImage(c, i, 0, Math.min(31, c.width - i), c.height, x + i, y + (i / 31 | 0), Math.min(31, c.width - i), c.height); };
  const tekenvel = (g, t) => { const c = vel(feest()), u = klem(t / .3, 0, 1), y = Math.round(10 - (1 - u) ** 2 * 240); g.save(); g.globalCompositeOperation = 'source-over'; g.imageSmoothingEnabled = false; g.globalAlpha = .62 * u; g.fillStyle = '#160a1e'; g.fillRect(0, 0, D.W, D.H); g.globalAlpha = .3; g.fillStyle = '#000'; g.fillRect((D.W - VB >> 1) + 8, y + 24, VB - 8, VH); g.globalAlpha = 1; zwaai(g, c, (D.W - c.width) >> 1, y); g.restore(); };
  let velT = 0; const nuvel = () => S.fase === 'spel' && S.stap === 'w1kraam' && S.w1?.f === 'plakt' && S.papier && D.praatNu() && !S.zwart;
  { const teken = D.teken, stap = D.stap; D.teken = () => { teken(); if (!nuvel()) return; tekenvel(cg, velT); $('praat').classList.remove('boven'); $('hud').hidden = $('tip').hidden = true; D.heel = 1; }; D.stap = dt => { velT = nuvel() ? velT + dt : 0; return stap(dt); }; }
  const V = D.prulvel = { aan: false, t: 0, open: o => { Object.assign(V, { aan: true, t: 0, o: o || {} }); klank.schrijf(); }, stap: dt => { V.t += dt; }, dicht: () => { if (!V.aan) return; V.aan = false; V.o.klaar?.(); }, toets: () => { if (V.t > .4) V.dicht(); }, muis: (x, y, s) => { if (s === 'neer') V.toets(); }, staat: () => ({ t: V.t }),
    teken: g => { g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.drawImage(w.grond, 340, 262, D.W, D.H, 0, 0, D.W, D.H); tekenvel(g, V.t); if (V.t > .5) D.prent.toets(g, 'E', 'verder', 288, 326); } };
  M.SCHERMEN.push('prulvel');

  // ---- de regel van de dag
  const DAG = { 2: 'w2kaars', 3: 'avond', 4: 'hoepel' }, NACHT = { w2slaap: 2, w4slaap: 4 };
  // kleine tekening onder de regel: de kaars, de lege stoel naast Bol, het ronde ijzer
  const SCHETS = { 2: ['.....#.....', '....##.....', '....#.#....', '...#...#...', '...#.#.#...', '....###....', '.....#.....', '...#####...', '...#...#...', '...#...##..', '...#...#...', '...##..#...', '...#...#...', '...#...#...', '.#########.', '#.........#', '.#########.'],
    3: ['...........######...', '..........#......#..', '.........#........#.', '.........#.#...#..#.', '.........#........#.', '.........#..##....#.', '..........#......#..', '#..........######...', '#.........#......#..', '#........#........#.', '#........#.#....#.#.', '#######..#.#....#.#.', '#.....#..##########.', '#.....#....#....#...', '#.....#....#....#...'],
    4: ['......#######......', '....##.......##....', '...#...#####...#...', '..#..##.....##..#..', '.#..#.........#..#.', '.#.#...........#.#.', '#..#...........#..#', '#.#.............#.#', '#.#.............#.#', '.##.............##.', '.................#.', '..#................'] };
  let plaat = null; const B = D.dagregel = { aan: false, open: o => { const q = D.schrijfboek.delen; plaat ||= q.bouw(1); const dag = o.dag, k = DAG[dag]; M.noteer(k, 1); const oud = Object.keys(S.boek).filter(i => i !== k && i !== 'brief' && typeof D.BOEK[i] === 'string').slice(-7);
      Object.assign(B, { aan: true, o, dag, in: 0, t: 0, n: 0, laatst: 0, klaarT: undefined, l: D.prent.regels(D.BOEK[k], 104), oud: oud.map(i => q.stukken(D.BOEK[i], q.PB - 34)) }); B.lang = B.l.reduce((a, t) => a + t.length, 0); klank.schrijf(); },
    stap: dt => { B.t += dt; B.in = Math.min(1, B.in + dt * 3.2); if (B.in === 1 && B.t > .7 && B.n < B.lang) { const was = B.n; B.n = Math.min(B.lang, B.n + dt * 26); if ((was / 7 | 0) !== (B.n / 7 | 0)) klank.schrijf(); } },
    toets: k => { if (!['e', ' ', 'enter', 'escape'].includes(k) || B.in < 1) return; if (B.n < B.lang) { B.n = B.lang; B.laatst = B.t; return; } if (B.t - B.laatst < .08) return; B.dicht(1); }, muis: (x, y, s) => { if (s === 'neer') B.toets('e'); }, staat: () => ({ dag: B.dag, n: B.n }),
    dicht: af => { if (!B.aan) return; B.aan = false; if (af === 1) { S.regel = B.dag; B.o.dan?.(); } },
    teken: g => { const q = D.schrijfboek.delen, u = 1 - (1 - B.in) ** 3, X = q.RX + 8; g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.fillStyle = '#120a1c'; g.fillRect(0, 0, D.W, D.H); g.globalAlpha = u; g.save(); g.translate(0, Math.round((1 - u) * 60)); g.drawImage(plaat, 0, 0);
      let y = q.BY + 27; for (const l of B.oud) { if (y + l.length * 15 > q.BY + q.PH - 14) break; for (const t of l) { q.zin(g, t, q.BX + 14, y, q.OUD); y += 15; } y += 6; }
      g.fillStyle = '#f7ecd4'; for (let i = 40; i < 178; i += 15) { g.fillRect(q.RX + 2, q.BY + i, q.PB - 14, 1); } // de lijntjes zijn hier verder uit elkaar
      g.fillStyle = '#dfcdb4'; for (let i = 0; i < 5; i++) for (let x = 0; x < 212; x += 7) g.fillRect(X + x, q.BY + 73 + i * 30, 5, 1);
      groot(g, `Dag ${B.dag}`, X, q.BY + 14, 2, '#a02c50'); let n = B.n | 0, pot = null; B.l.forEach((t, i) => { const d = t.slice(0, Math.max(0, n)); n -= t.length; if (d) { groot(g, d, X, q.BY + 49 + i * 30, 2, q.INKT); if (d.length < t.length || n <= 0) pot = [X + D.prent.breed(d) * 2 + 2, q.BY + 69 + i * 30]; } });
      const r = SCHETS[B.dag], k = 4, m = q.RX + q.PB / 2 - r[0].length * k / 2, sy = q.BY + 284 - r.length * k; if (B.n >= B.lang) { B.klaarT ??= B.t; B.sch = Math.min(1, (B.t - B.klaarT) * 1.2); r.forEach((z, j) => { if (j > B.sch * r.length) return; [...z].forEach((c, i) => { if (c !== '#') return; g.fillStyle = (i * 7 + j * 3) % 5 ? '#8a6a62' : '#a2806e'; g.fillRect(m + i * k, sy + j * k, k, k); }); }); }
      const klaar = B.n >= B.lang, [px, py] = pot && !klaar ? pot : [q.RX + 212, q.BY + 276], s = pot && !klaar ? Math.round(Math.sin(B.t * 30)) : 0; for (let i = 0; i < 40; i++) { const x = px + i * .8 | 0, Y = py - i + s; g.fillStyle = i < 3 ? '#2a1420' : i < 8 ? '#f0d8a4' : i > 34 ? '#ff80b4' : '#e2a23c'; g.fillRect(x, Y, 6, 1); if (i > 7 && i < 35) { g.fillStyle = '#a8702f'; g.fillRect(x + 4, Y, 2, 1); } }
      if (klaar) D.prent.toets(g, 'E', B.o.slaap ? 'boekje dicht, en slapen' : 'boekje dicht', B.o.slaap ? 238 : 270, 334); g.restore(); g.globalAlpha = 1; } };
  M.SCHERMEN.push('dagregel');
  D.avondregel = (dan, slaap) => { if (!S.nieuwbegin || S.fase !== 'spel') return false; const n = D.toondag(); if (!DAG[n] || !/^(w[1-4]|nSlaap)/.test(S.stap) || (S.regel || 0) >= n || B.aan) return false; B.open({ dag: n, dan, slaap }); return true; };

  // ---- in het hol: even staan, dan gaat het boekje open. En het bord zegt ook daar nog wat je moet doen
  { const slaap = T.w2slaap, doel = slaap.doel; slaap.doel = d => S.kamer === 'hol' && !S.holbed ? [...D.DOEL.w2.slaap, [D.hol.BED.x, D.hol.BED.y - 46], undefined, 'w2slaap'] : doel(d); }
  let inhol = 0; const alt = T.altijd, { tik, kansen } = alt; alt.tik = dt => { tik(dt); const nacht1 = S.stap === 'nSlaap' && S.nacht === 1 && S.w3?.f === 'slaap' && S.boek.avond && !S.mislukt; // nacht 1: hij ligt al in zijn hol. Boekje dicht is dan slapen
    if ((nacht1 || S.kamer === 'hol' && NACHT[S.stap]) && S.nieuwbegin && !S.holbed && !S.zwart && !D.praatNu()) { if ((inhol += dt) > .9 && D.avondregel(nacht1 ? M.slapen : null, nacht1)) inhol = 0; } else inhol = 0; };
  alt.kansen = k => { kansen(k); if (S.nieuwbegin && S.papier && !S.kamer && S.stap[0] !== 'n' && S.stap !== 'w1kraam' && w.kapot[0].gemaakt) k({ x: 673, y: 446, hoog: 44 }, 26, 'lezen', () => V.open({}), -20, 'papier lezen'); };
})();
