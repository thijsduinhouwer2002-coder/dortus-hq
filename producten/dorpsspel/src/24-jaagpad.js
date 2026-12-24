// Het jaagpad: achter de herberg en de bakkerij langs de rivier. Drie keer splitst het water in drie geulen: bij het eilandje, bij het riet en bij de zandbank.
// Voor wie de plek ook in een ander scherm nodig heeft: D.gebied.jaagpad.splitsingen, .geul(i, x) en .plekken geven de maten zonder dat er iets getekend wordt.
D.G.ZWAAR.jaagpad = [['jaagherberg'], ['jaagbakkerij'], ['jaagwilg'], ['den', 0], ['den', 1], ['den', 2], ['boom', 1], ['boom', 2], ['boom', 3]];
{
  // een splitsing loopt van x0 tot x1. In het midden liggen de geulen 'uit' boven en onder elkaar. dek is de plek van de planken op de eilanden
  const YC = 340, BREED = 48, SPL = [{ naam: 'eiland', x0: 320, x1: 600 }, { naam: 'riet', x0: 655, x1: 935 }, { naam: 'zandbank', x0: 990, x1: 1270 }].map(s => ({ ...s, uit: 110, half: 26 }));
  const zacht = t => { t = Math.max(0, Math.min(1, t)); return t * t * (3 - 2 * t); }, open = x => { for (const s of SPL) if (x > s.x0 && x < s.x1) return zacht((x - s.x0) / 82) * zacht((s.x1 - x) / 82); return 0; };
  const geul = (i, x) => YC + (i - 1) * 110 * open(x);                                    // i is 0 (boven), 1 of 2 (onder)
  const DEK = [188, 279, 389], dekken = SPL.flatMap((s, n) => DEK.map((y, i) => ({ n, i, y, x0: s.x0 + 54, x1: s.x1 - 54 })));
  const bruggen = SPL.flatMap(s => [s.x0 + 73, s.x1 - 73].flatMap(x => [[x, 198, 268], [x, 289, 379]]));
  const palen = SPL.map(s => [s.x0 - 2, 284]), eenden = SPL.flatMap((s, n) => [0, 1, 2].map(i => [s.x0 + [132, 156, 142][(i + n) % 3], Math.round(YC + (i - 1) * 110 + [5, -3, 6][(i + n) % 3])]));
  D.G.lui('jaagpad', { naam: 'Het jaagpad', W: 1340, H: 620, start: [214, 210], randen: [{ x: 214, y: 6, naar: 'plein', kom: [214, 48] }], splitsingen: SPL, geul, plekken: { palen, eenden, dekken, bruggen, raam: [295, 142], gordijn: [112, 148], steiger: [84, 300], vlag: [290, 290], rots: [1306, 262] } }, function* () {
    const n = D.fbm, T = D.T, W = 1340, H = 620;
    // per kolom: waar de geulen liggen, hoe breed en hoe schuin
    const kol = Array.from({ length: W }, (_, x) => { const b = open(x), h = (open(x + 2) - open(x - 2)) * 110 / 4; return [geul(0, x), geul(1, x), geul(2, x), 1 / Math.hypot(1, h), BREED + (26 - BREED) * b + (x > 1280 ? (x - 1280) * -.12 : 0), b]; });
    const water = (x, y) => { const [a, m, z, c, h, b] = kol[Math.max(0, Math.min(W - 1, x | 0))], d = Math.min(Math.abs(y - a) * c, Math.abs(y - m), Math.abs(y - z) * c) - h; return d > 40 ? d : d + (n(x / 26, y / 26, 161) - .5) * (16 - b * 6) + (n(x / 70, y / 70, 162) - .5) * 14 * (1 - b); };
    const zand = (x, y) => Math.min(x > 1000 && x < 1262 && y > 240 && y < 450 ? -20 : 99, Math.hypot((x - 1290) / 1.2, y - 258) - 30);
    const paden = [[[214, -10], [214, 120], [212, 226]], [[40, 236], [120, 230], [212, 226], [270, 222], [322, 192], [382, 188]], [[296, 208], [308, 258]], ...[0, 1].flatMap(i => [[[SPL[i].x1 - 60, 188], [SPL[i].x1 + 4, 194], [SPL[i].x1 + 28, 206], [SPL[i + 1].x0 + 2, 194], [SPL[i + 1].x0 + 62, 188]], [[SPL[i].x1 + 28, 206], [SPL[i + 1].x0 - 12, 262]]]), [[1210, 188], [1262, 198], [1288, 236], [1292, 254]]];
    const opBrug = (x, y) => bruggen.some(b => Math.abs(x - b[0]) < 11 && y > b[1] - 12 && y < b[2] + 8), opDek = (x, y, r = 0) => dekken.some(d => x > d.x0 - r && x < d.x1 + r && y > d.y - 12 - r && y < d.y + 14 + r);
    let staat = 0;                                                                       // het bos achter het pad gaat pas dicht als de bomen er staan
    return yield* D.G.maak({ randen: D.gebied.jaagpad.randen, naam: 'Het jaagpad', w: W, h: H, seed: 21, water, paden, zand, padBreed: 10, start: [214, 210], gras: ['#458f5a', '#52a05a', '#64b05e', '#7cc068'], pluk: ['#3a7f54', '#94d070', '#458f5a'], bloemKans: .57,
      bloemen: [['#fff4d8', '#f4b63c'], ['#a9c4f4', '#fff0c8'], ['#ffd95e', '#d98a30'], ['#a9a4f0', '#fff0c8']],
      tint: (x, y, c) => y > 400 ? D.mix(c, [38, 96, 98], Math.min(.42, (y - 400) / 170)) : x > 672 && x < 918 && y > 215 ? D.mix(c, [120, 124, 66], .4) : c,
      dicht: (x, y) => staat && (x > 396 && y < 158 || x < 16), open: (x, y) => opBrug(x, y) || Math.abs(x - 84) < 11 && y > 270 && y < 312, kaal: opDek,
      vul: function* (k) {
        const { zet, lamp, huis } = k, nat = { schaduw: false }, plat = { ox: 0, oy: 0, voet: 1, schaduw: false };
        const hb = T.jaagherberg(); huis(110, 168, hb, 80); zet(T.jaaggordijn(2), 112, 141, { oy: 0, voet: 168.2, ...nat, naam: 'gordijn' }).huis = 1; yield; huis(312, 168, T.jaagbakkerij(), 76); yield;
        // de planken en de bruggetjes
        for (const d of dekken) { zet(T.jaagplanken(d.x1 - d.x0, d.n * 3 + d.i), d.x0, d.y - 12, { ...plat, naam: 'planken' }); yield; }
        for (const [x, a, b] of bruggen) { zet(T.jaagbrug(b - a), x, a - 6, { ...plat, ox: 18, voet: 1.5, naam: 'brug' }); yield; }
        dekken.forEach((d, i) => zet(T.jaaghek(0), d.x1 - 42, d.y - 8, { ...nat, naam: 'hekje' + i }));
        // de drie palen, 26-jaagpad-doen.js zet ze op stuk of heel
        palen.forEach(([x, y], i) => { zet(T.jaagpaal(0), x, y, { ox: 10, b: [10, 6], naam: 'jaagpaal' + i }); lamp(x + 13, y - 38, { r: 34, naam: 'jaaglamp' + i }); }); yield;
        // achter de herberg en de bakkerij
        zet(T.ton(), 188, 172, { b: [12, 7] }); zet(T.ton(), 34, 178, { b: [12, 7] }); zet(T.krat(1), 50, 180, { b: [14, 8] }); zet(T.was(), 118, 214, { b: [58, 4] }); zet(T.bank(), 158, 263, { b: [30, 8] }); yield;
        zet(T.meelzak ? T.meelzak() : T.zakken(), 262, 176, { b: [16, 8] }); zet(T.krat(0), 356, 178, { b: [14, 8] }); yield;
        zet(T.jaagsteiger(), 84, 274, { ...plat, ox: 15, naam: 'steigertje' }); zet(T.jaagvlag(0), 290, 290, { ox: 7, naam: 'vlag' });
        // het eilandje
        zet(T.jaagwilg(), 36, 288, { b: [12, 8], wieg: 1, laag: .3, naam: 'wilg' }); zet(T.struik(3, D.GROEN, '#fff4d8'), 440, 307, { b: [20, 7], wieg: 1 }); zet(T.jaagrots(2), 500, 309, { b: [16, 7] }); zet(T.struik(5, D.GROEN), 446, 418, { b: [20, 7], wieg: 1 }); zet(T.stronk(), 486, 417, { b: [16, 7] }); yield;
        [[422, 323, 0], [446, 327, 1], [471, 323, 0], [496, 328, 0]].forEach(([x, y, v], i) => zet(T.jaaglelie(v), x, y, { ...nat, voet: 2, oy: 6, naam: 'lelie' + i }));
        // het riet
        const s = SPL[1]; for (const [y, r] of [[216, 0], [262, 0], [308, 1], [371, 0], [420, 1], [484, 0]]) { for (let x = s.x0 + 58; x < s.x1 - 50; x += 10) { const q = R(x, y, 163); if (q > .82 || bruggen.some(b => Math.abs(b[0] - x) < 24)) continue; zet(T.jaagriet(x / 10 & 1, 0, 0), Math.round(x + q * 5), y + (q * 5 | 0), { ...nat, ox: 12, oy: 33, naam: 'jaagriet' }); } yield; void r; }
        // de zandbank, met een rots aan elke kant en kroos in de luwte
        zet(T.jaagrots(0), 1010, 214, { b: [34, 14] }); zet(T.jaagrots(0), 1206, 494, { b: [34, 14] }); zet(T.jaagrots(2), 1122, 419, { b: [16, 7] }); yield;
        for (const [x, i] of [[1090, 0], [1156, 1], [1108, 1], [1160, 0], [1084, 2], [1150, 2]]) zet(T.jaagkroos(52, 24, x % 5), x, geul(i, x), { ...nat, voet: .5, oy: 12, naam: 'kroos' }); yield;
        // het einde: een rots op het pad, en stenen in hard water
        zet(T.jaagrots(0), 1306, 264, { b: [40, 40], naam: 'eindrots' }); zet(T.jaagrots(1), 1322, 286, { b: [26, 12] }); zet(T.jaagrots(1), 1320, 236, { b: [26, 12] }); [[1286, 330, 1], [1312, 356, 1], [1272, 372, 2], [1326, 318, 2], [1300, 382, 2]].forEach(([x, y, v]) => zet(T.jaagrots(v), x, y, { ...nat, naam: 'steen' })); yield;
        eenden.forEach(([x, y], i) => { zet(T.jaageend(0), x, y, { ...nat, dobber: 1, naam: 'slaapeend' + i }); });
        // gewoon riet langs de rustige stukken
        for (let x = 20; x < W; x += 12) for (const kant of [-1, 1]) { if (R(x, kant, 164) > .36 || open(x) > .15 && open(x) < .95 || (x > 650 && x < 940) || kant > 0 && x > 1070 && x < 1200 || kant < 0 && (x < 96 || x > 124 && x < 196 || x > 290 && x < 336 || open(x) > .5 || x > 1240)) continue; const y = geul(1 + kant, x); let q = kant * 60; while (Math.abs(q) > 6 && k.op(k.wat, x, y + q) > -2) q -= kant; zet(T.jaagriet(x / 12 & 1, 0, 0), x, y + q + 2, { ...nat, ox: 12, oy: 33, wieg: 0, naam: 'oeverriet' }); }
        yield; const den = [0, 1, 2].map(i => T.den(i)), loof = [1, 2, 3].map(i => T.boom(i)), roze = T.boom(7, D.ROZE); yield;
        const vrijuit = (x, y) => k.op(k.wat, x, y - 64) > 4 && k.op(k.wat, x, y - 30) > 4 && !(Math.abs(x - 214) < 60 && y < 190) && !dekken.some(d => x > d.x0 - 20 && x < d.x1 + 20 && y > d.y - 10 && y < d.y + 84) && zand(x, y) > 40;
        D.G.bomen(k, { seed: 340, min: 30, pogingen: 5200, kans: (x, y) => !vrijuit(x, y) ? 0 : y > 400 ? .9 : y < 168 ? (x > 380 || x < 24 ? .8 : 0) : x < 26 ? 1 : 0, kies: (x, y, i) => y > 400 ? (R(i, 6, 41) > .8 ? loof[i % 3] : den[i % 3]) : R(i, 5, 41) > .9 ? roze : n(x / 120, y / 120, 60) > .55 ? den[i % 3] : loof[i % 3] }); yield;
        for (let i = 0; i < 1500; i++) { yield; const x = R(i, 1, 342) * W | 0, y = R(i, 2, 342) * H | 0; if (R(i, 3, 342) > .16 || !k.vrij(x, y, 9) || k.op(k.wat, x, y) < 24 || zand(x, y) < 14 || opDek(x, y, 16) || Math.abs(x - 214) < 40) continue; const q = R(i, 4, 342), c = q > .74 ? T.steen(i % 5) : T.struik(i % 6, D.GROEN, q > .55 ? '#6a7fd0' : q > .4 ? '#fff4d8' : null); if (!k.leeg(c, x, y)) continue; zet(c, x, y, q > .74 ? { b: [14, 7] } : { b: [20, 8], wieg: 1 }); }
        staat = 1;
      } });
  });
}
