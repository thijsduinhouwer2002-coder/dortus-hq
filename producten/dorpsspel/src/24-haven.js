// Wijk 3, de haven: rivier, stenen kade met een havenkom, steiger, veerpont en drie huizen. De overkant is de rand van het bos.
D.G.lui('haven', { naam: 'De haven', W: 1040, H: 780, start: [470, 270], randen: [{ x: 4, y: 128, naar: 'plein', kom: [44, 134] }, { x: 1036, y: 664, naar: 'bos', kom: [1000, 684] }] }, function* () {
  const n = D.fbm, T = D.T, W = 1040, H = 780, vak = D.G.vak;
  const mid = y => 812 + Math.sin(y / 110 + .6) * 20, KADE = [500, 236, 716, 520], KOM = [566, 292, 760, 440];
  const water = (x, y) => { const rivier = Math.abs(x - mid(y)) - 122 + (n(x / 26, y / 26, 33) - .5) * 20 + (n(x / 80, y / 80, 36) - .5) * 40, land = -vak(x, y, ...KADE); return Math.min(Math.max(rivier, land), vak(x, y, ...KOM)); };
  const steen = (x, y) => { const k = vak(x, y, ...KADE), ruw = (n(x / 12, y / 12, 35) - .5) * 8; if (x > 556) return k - 1; const hx = Math.max(0, 548 - x), hy = Math.max(0, Math.abs(y - 378) - 94); return Math.max(k, hx && hy ? Math.hypot(hx, hy) - 48 : -99) + ruw; };
  const zand = (x, y) => Math.max(D.G.vak(x, y, 560, 60, 720, 214), Math.hypot((x - 690) / 1.1, (y - 140) / .85) - 92);
  const paden = [[[-10, 128], [110, 150], [215, 226], [330, 256], [420, 262], [510, 272]], [[236, 236], [232, 202]], [[566, 236], [588, 196], [612, 166]], [[372, 452], [440, 456], [506, 440]], [[330, 256], [246, 330], [226, 440], [262, 520], [372, 460]], [[262, 520], [350, 600], [452, 686], [560, 699], [692, 690]], [[925, 692], [985, 690], [1050, 664]]];
  const STEIGER = { x: 714, y: 454, l: 122 }, PONT = [748, 706];
  // de pont vaart: bij beide kanten is het dek open, en pontvast (in 26-haven-doen.js) zegt waar hij nu echt ligt
  const uit = yield* D.G.maak({ randen: D.gebied.haven.randen, naam: 'De haven', w: W, h: H, seed: 3, water, steen, paden, zand, gras: ['#43906a', '#4f9f66', '#61b069', '#7bc072'], pluk: ['#38785c', '#92d07e', '#43906a'], start: [470, 270],
    bloemen: [['#fff4d8', '#f4b63c'], ['#a9c4f4', '#fff0c8'], ['#a9a4f0', '#fff0c8'], ['#f7a0b0', '#fff0c8']],
    tint: (x, y, c) => x > 900 ? D.mix(c, [40, 100, 104], Math.min(.42, (x - 900) / 160)) : c,
    open: (x, y) => x > 700 && x < STEIGER.x + STEIGER.l && y > STEIGER.y + 10 && y < STEIGER.y + 40 || (x > 685 && x < PONT[0] + 36 || x > PONT[0] + 128 && x < 968) && y > PONT[1] - 40 && y < PONT[1] - 14,
    vul: function* (k) {
      const { zet, lamp, huis } = k, nat = { schaduw: false }, paal = doe(14, 40, p => p.rect(4, 4, 6, 34, '#855340').rect(4, 4, 2, 34, '#c08a58').rect(3, 3, 8, 3, '#e0ac74').rect(3, 9, 8, 4, '#f3cc92').rect(3, 11, 8, 1, '#a86f4a')), lantaarn = (x, y) => { zet(T.lantaarn(), x, y, { b: [6, 20], naam: 'lantaarn' }); lamp(x, y - 32); };
      yield; huis(262, 196, T.vissershuis(), 80, 'joop'); yield; huis(372, 440, T.pakhuis(), 126, 'pakhuis'); yield; huis(560, 690, T.veerhuis(), 80, 'fenna');
      // op de kade
      yield; zet(T.hijskraan(), 540, 352, { ox: 20, b: [34, 14], schaduw: false, naam: 'hijskraan' });
      const licht = zet(T.havenlicht(), 702, 278, { b: [22, 10], naam: 'havenlicht' }); lamp(702, licht.y + 15, { r: 90 });
      yield; lantaarn(520, 262); lantaarn(612, 512); lantaarn(706, 512);
      yield; [[600, 286], [664, 286], [600, 452], [690, 452]].forEach(([x, y]) => zet(T.bolder(), x, y, { b: [12, 6], naam: 'bolder' }));
      yield; [590, 608, 626].forEach((x, i) => zet(T.viskist(i), x, 262, { b: [16, 9], naam: 'viskist' + i }));
      yield; zet(T.visrek(), 662, 262, { b: [48, 7], naam: 'visrek' }); zet(T.touwrol(), 536, 398, { b: [18, 7] }); zet(T.ton(), 516, 396, { b: [12, 7] }); zet(T.ton(), 530, 418, { b: [12, 7] });
      yield; zet(T.nettenrek(), 562, 486, { b: [58, 7], naam: 'nettenrek' }); zet(T.fuik(), 640, 482, { b: [24, 9] }); zet(T.fuik(), 674, 500, { b: [24, 9] }); zet(T.krat(2), 684, 474, { b: [14, 8] });
      yield; zet(T.bank(), 644, 516, { b: [30, 8] });
      // bij het pakhuis en de huizen
      yield; zet(doe(28, 7, p => p.rect(2, 2, 24, 3, '#855340').rect(2, 2, 24, 1, '#c08a58')), 408, 457, { b: [26, 9], naam: 'bakplank', schaduw: false }); zet(doe(30, 11, p => p.schaduwbol(14.5, 5, 12.5, 3.6, ['#777a90', '#9294a4', '#b1b2b8', '#c9d0cc'].map(K), 4, .1)), 690, 162, { b: [24, 6], naam: 'stapelsteen' });
      yield; zet(T.zakken(), 318, 458, { b: [28, 10] }); zet(T.krat(0), 344, 458, { b: [14, 8] }); zet(T.ton(), 462, 424, { b: [12, 7] }); zet(T.krat(1), 478, 426, { b: [14, 8] });
      yield; zet(T.anker(), 346, 216, { b: [26, 9] }); zet(T.brievenbus(), 216, 254, { b: [6, 4] });
      yield; zet(T.nettenrek(), 108, 236, { b: [58, 7] }); zet(T.wegwijzer(), 420, 306, { b: [10, 6] }); lantaarn(296, 278); lantaarn(212, 400); lantaarn(486, 672); lantaarn(652, 672);
      yield; zet(T.bootKiel(), 636, 128, { b: [66, 14], naam: 'bootKiel' }); zet(T.bank(), 440, 722, { b: [30, 8] });
      // op en in het water
      yield; zet(T.steiger(STEIGER.l), STEIGER.x, STEIGER.y, { ox: 0, oy: 0, voet: 1, ...nat, naam: 'steiger' }).stuk = T.steiger(STEIGER.l, false);
      const touw = (x0, y0, x1, y1, voet) => { const X = Math.min(x0, x1), Y = Math.min(y0, y1), t = doe(Math.abs(x1 - x0) + 3, Math.abs(y1 - y0) + 8, p => { for (let i = 0; i <= 60; i++) { const u = i / 60, x = x0 + (x1 - x0) * u - X + 1, y = y0 + (y1 - y0) * u - Y + 1 + Math.sin(u * Math.PI) * 4; p.set(x, y, i % 6 < 4 ? '#f3e6c8' : '#c08a58'); p.set(x, y + 1, '#8a7480'); } }, false); zet(t, X - 1, Y - 1, { ox: 0, oy: 0, voet, ...nat }); };
      yield; touw(600, 440, 618, 418, 453); touw(690, 440, 672, 416, 453); touw(755, 492, 768, 520, 539); touw(755, 456, 762, 438, 455);
      yield; zet(T.visboot(), 652, 432, { ...nat, oy: 88, dobber: 1, naam: 'visboot' }); zet(T.roeiboot(), 786, 538, { ...nat, dobber: 1 }); zet(T.roeiboot('#e2553f'), 776, 450, { ...nat, dobber: 1 }); zet(T.boei(), 846, 330, { ...nat, dobber: 1 }); lamp(846, 300, { r: 40 });
      yield; const py = PONT[1] - 68; zet(T.pont(), PONT[0], py, { oy: 0, voet: 1, ...nat, naam: 'pont' }); zet(T.pont('hek'), PONT[0], py, { oy: 0, voet: PONT[1], ...nat, naam: 'ponthek' }); lamp(PONT[0] + 32, py + 10, { r: 50, naam: 'pontlamp' });
      // het trektouw van oever naar oever, met een paal aan elke kant
      const L = 672, Rr = 962;
      yield; zet(doe(Rr - L, 6, p => p.rect(0, 2, Rr - L, 1, '#f3e6c8').rect(0, 3, Rr - L, 1, '#8a7480'), false), L, py + 1, { ox: 0, oy: 0, voet: .5, ...nat, naam: 'ponttouw' });
      yield; zet(paal, L, py + 30, { b: [8, 5] }); zet(paal, Rr, py + 30, { b: [8, 5] });
      const riet = i => doe(20, 28, q => { [3, 6, 9, 13, 16].forEach((x, j) => { const t = 4 + ((j + i) * 7) % 9; q.rect(x, t, 1, 26 - t, j & 1 ? '#3a7f50' : '#7dbb52'); if (j % 2 === 0) q.rect(x - 1, t - 2, 2, 5, '#845440'); }); });
      const lelie = doe(18, 12, q => { q.schaduwbol(8, 6, 7, 4, ['#2f7a58', '#4fa35c', '#8ace6a'].map(K), 1, 0); q.rect(8, 5, 5, 1, '#3b7fa8').rect(5, 3, 3, 3, '#f7a0b0').rect(6, 3, 1, 1, '#fff'); });
      yield; for (let y = 60, i = 0; y < H; y += 13, i++) for (const s of [-1, 1]) { if (R(i, s, 81) > .4 || (s < 0 && y > 40 && y < 236)) continue; let x = mid(y) + s * 150; while (k.op(k.wat, x, y) > -3 && Math.abs(x - mid(y)) > 60) x -= s; if ((s < 0 && y > 220 && y < 545) || (y > 600 && y < 740)) continue; x -= s * 6; zet(riet(i), x, y + 4, { ...nat, wieg: 1, naam: 'riet' }); if (R(i, s, 82) > .55) zet(lelie, x - s * 22, y + 8, { ...nat, voet: 2 }); }
      yield; [[632, 284, 0], [806, 480, 0], [626, 190, 0]].forEach(([x, y, v]) => zet(T.meeuw(v), x, y, { b: [6, 3] }));
      // bomen: dicht aan de rand en aan de overkant, open rond de haven
      yield; zet(T.ton(), 596, 146, { b: [12, 7] }); zet(T.roeiboot('#f4c752'), 756, 176, { ...nat, dobber: 1 }); zet(paal, 716, 180, { b: [8, 5] }); touw(720, 146, 738, 158, 181); zet(T.bank(), 650, 202, { b: [30, 8] }); zet(T.fuik(), 640, 88, { b: [24, 9] });
      yield; zet(T.bloemboot(), 462, 206, { b: [56, 14] }); zet(T.was(), 420, 132, { b: [58, 4] }); zet(T.houtstapel(), 150, 452, { b: [42, 18] }); zet(T.stronk(), 196, 462, { b: [16, 8] });
      yield; const den = [0, 1, 2].map(i => T.den(i)), loof = [0, 1, 2, 3].map(i => T.boom(i + 1)), roze = T.boom(7, D.ROZE);
      yield; D.G.bomen(k, { seed: 140, min: 29, kans: (x, y) => zand(x, y) < 30 ? 0 : x > 930 ? 1 : Math.min(x, (y - 20) * 1.1, H - y + 34) < 62 ? 1 : x < 480 && n(x / 90, y / 90, 51) > .58 ? .35 : .012, kies: (x, y, i) => x > 930 ? den[i % 3] : R(i, 5, 41) > .92 ? roze : n(x / 120, y / 120, 60) > .56 ? den[i % 3] : loof[i % 4] });
      yield; for (let i = 0; i < 900; i++) { yield; const x = R(i, 1, 42) * W | 0, y = R(i, 2, 42) * H | 0; if (R(i, 3, 42) > .13 || !k.vrij(x, y, 10) || zand(x, y) < 12) continue; const q = R(i, 4, 42); const c = q > .6 ? T.steen(i) : T.struik(i, D.GROEN, q > .4 ? '#6a7fd0' : q > .25 ? '#fff4d8' : null); if (!k.leeg(c, x, y) || k.op(k.wat, x, y) < 26) continue; zet(c, x, y, q > .6 ? { b: [14, 7] } : { b: [20, 8], wieg: 1 }); }
    } });
  const vast = uit.vast; uit.vast = (x, y) => { const q = D.gebied.haven.pontvast?.(x, y); return q === undefined ? vast(x, y) : q; };
  return uit;
});
