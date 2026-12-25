// Wijk 2, de akkers: boerin Kaat met schuur, koeienwei en kippenren, Mina en oma Riek met de boomgaard, en de molen van Teun.
// de lijn hangt een beetje door; het losse laken hangt aan dezelfde lijn. D.T.akkerlaken(f, kleur): f is 0 tot 2, hoe hij waait
D.T.lijnhoog = x => 6 + Math.round(Math.sin((x - 5) / 78 * Math.PI) * 3);
D.T.akkerlaken = (f = 0, kleur = '#f7ecd4') => doe(36, 36, p => { for (let i = 0; i < 30; i++) { const top = D.T.lijnhoog(46 + i) - 5, w = Math.sin(i / 5 + f * 1.5), h = 29 + Math.round(Math.sin(i / 9 + f * 1.4) * 1.4); for (let j = top; j < h; j++) { const z = Math.round((j / 30) ** 2 * (f - 1) * 2), don = w < -.55, licht = w > .7; p.set(3 + i + z, j + 2, j > h - 3 ? D.mix(K(kleur), [90, 60, 120], .3) : D.mix(K(kleur), don ? [90, 70, 140] : [255, 255, 255], don ? .22 : licht ? .5 : 0)); } if (i === 2 || i === 27) p.rect(3 + i, top, 1, 4, '#a86f4a'); } });
D.G.lui('akkers', { naam: 'De akkers', W: 1160, H: 880, start: [580, 370], randen: [{ x: 1156, y: 356, naar: 'plein', kom: [1116, 358] }, { x: 480, y: 876, naar: 'verder', kom: [470, 846] }, { x: 1050, y: 876, naar: 'verder', kom: [1046, 846] }] }, function* () {
  const n = D.fbm, T = D.T, W = 1160, H = 880;
  const water = (x, y) => (Math.hypot((x - 236) / 66, (y - 122) / 27) - 1) * 40 + (n(x / 22, y / 22, 41) - .5) * 16;
  const paden = [[[1170, 356], [1040, 352], [900, 356], [760, 350], [640, 356], [500, 372], [400, 420], [330, 500], [318, 600], [330, 720], [420, 790], [480, 890]], [[797, 354], [797, 302]], [[980, 354], [980, 304]], [[616, 356], [616, 258]], [[400, 420], [300, 392], [206, 362], [206, 326]], [[322, 664], [390, 676], [440, 668], [440, 656]], [[760, 350], [728, 398], [722, 420]], [[980, 354], [962, 420], [962, 660], [1040, 770], [1050, 890]]];
  // akkers: x, y, breed, hoog, gewas. Elke rij is 16 hoog, alles staat binnen de aarde.
  const velden = [[1000, 428, 136, 100, 'graan'], [1000, 560, 136, 84, 'mais'], [800, 440, 136, 84, 'sla'], [800, 556, 136, 100, 'pompoen'], [560, 600, 168, 84, 'framboos'], [560, 716, 168, 68, 'aardbei']];
  const inVeld = (x, y, r = 0) => velden.some(v => x >= v[0] - r && x < v[0] + v[2] + r && y >= v[1] - r && y < v[1] + v[3] + r), aarde = ['#59364a', '#6f4450', '#87555a'].map(K);
  return yield* D.G.maak({ randen: D.gebied.akkers.randen, naam: 'De akkers', w: W, h: H, seed: 23, water, paden, gras: ['#649a48', '#74a94c', '#88b954', '#a0c95e'], pluk: ['#4f8644', '#bcdc72', '#649a48'], start: [580, 370], bloemen: [['#ffd95e', '#d98a30'], ['#fff4d8', '#f4b63c'], ['#f4695c', '#ffe08a']], bloemKans: .52,
    kaal: (x, y) => inVeld(x, y, 5), tint: (x, y, c) => { if (!inVeld(x, y)) return inVeld(x, y, 2) ? K('#4f7a42') : c; const v = velden.find(v => x >= v[0] && x < v[0] + v[2] && y >= v[1] && y < v[1] + v[3]), r = (y - v[1]) % 16; return aarde[r < 3 ? 0 : r < 5 ? 2 : R(x >> 1, y, 17) > .8 ? 2 : 1]; },
    vul: function* (k) {
      const { zet, lamp, huis } = k, lantaarn = (x, y) => { zet(T.lantaarn(), x, y, { b: [6, 20] }); lamp(x, y - 32); }, om = c => { const o = D.mk(c.width, c.height), g = o.getContext('2d'); g.scale(-1, 1); g.drawImage(c, -c.width, 0); return o; };
      const erf = (x, y, b, h, poort) => { for (const d of T.hekwerk(b, h, { poort })) zet(d.c, x + d.dx, y + d.dy, { ox: 0, oy: 0, voet: y + d.voet, schaduw: false, naam: 'hek' }); for (const q of T.hekbotsen(b, h, { poort })) k.bots.push([x + q[0], y + q[1], q[2], q[3]]); k.sg.fillStyle = '#000'; k.sg.fillRect(x + 3, y + 1, b, 4); if (poort) k.sg.clearRect(x + (b >> 1) - 14, y - 1, 28, 8); };
      // de melkerij: het lange lage gebouw zonder bloembakken en gordijntjes, met een hooiluik, melkbussen en een kan als uithangbord
      const melkerij = () => { const h = T.kaathuis(), g = h.c.getContext('2d'), v = (x, y, b, d, c) => { g.fillStyle = c; g.fillRect(x, y, b, d); }, yB = h.oy, pl = (x, y, b, d) => { for (let j = 0; j < d; j++) for (let i = 0; i < b; i++) v(x + i, y + j, 1, 1, R((x + i + y + j) >> 2, (y + j) >> 1, 3) > .82 ? '#cdb08c' : '#ead2a6'); };
        for (const x of [23, 62]) { pl(x - 4, yB - 15, 21, 8); v(x - 3, yB - 11, 19, 2, '#c08a58'); v(x - 3, yB - 11, 19, 1, '#f3cc92'); v(x - 3, yB - 9, 19, 1, '#6b4038'); }
        // luik met hooi in het dak
        v(41, 39, 17, 15, '#6b4038'); v(42, 40, 15, 12, '#2a2038'); for (let i = 0; i < 15; i++) { const q = 3 + (Math.sin(i / 4.6) * 4 | 0) + (R(i, 2, 6) * 2 | 0); v(42 + i, 52 - q, 1, q, i % 3 ? '#f4c752' : '#ffe58a'); if (i % 4 === 1) v(42 + i, 52, 1, 3, '#e2a23c'); } v(48, 33, 3, 6, '#54313a'); v(49, 39, 1, 4, '#a3abb5');
        // twee bussen tegen de muur
        const bus = T.akkerbus(); g.drawImage(bus, 14, yB - 18); g.drawImage(bus, 66, yB - 17);
        // uithangbord: een witte melkkan
        v(58, yB - 35, 2, 3, '#3d3752'); v(57, yB - 33, 17, 1, '#3d3752'); v(60, yB - 32, 1, 3, '#3d3752'); v(71, yB - 32, 1, 3, '#3d3752'); v(57, yB - 30, 18, 18, '#4a2c38'); v(58, yB - 29, 16, 16, '#4c8fb0'); v(58, yB - 29, 16, 1, '#8ec4d8'); ['.www...', 'wwwwww.', '.www..w', '.www..w', 'wwwwww.', 'wwwwm..', 'wwwwm..', 'wwwwm..', 'wwwmm..', '.mmm...'].forEach((q, j) => [...q].forEach((c, i) => c !== '.' && v(62 + i, yB - 26 + j, 1, 1, c === 'w' ? '#fff8ec' : '#c4b4c4')));
        h.lichten.splice(2, 1); return h; };
      const beest = (c, x, y, links) => zet(links ? c : om(c), x, y, { b: [c.width * .7, 7], naam: 'dier' });
      // gewone boerenspullen waar een kind zich achter kan verstoppen: ongeveer 30 hoog, met een naam zodat ze terug te vinden zijn
      const waslijn = () => doe(88, 42, p => { for (const x of [3, 81]) { p.rect(x, 3, 3, 37, '#855340').rect(x, 3, 1, 37, '#b07a52').rect(x - 1, 5, 5, 2, '#6b4038'); } for (let x = 6; x < 82; x++) p.set(x, D.T.lijnhoog(x), '#f3e6c8');
        [[9, 12, 15, '#e4707c'], [24, 8, 19, '#6aa7c8'], [35, 11, 13, '#f4c752']].forEach(([x, b, h, c]) => { for (let j = 0; j < h; j++) for (let i = 0; i < b; i++) p.set(x + i, D.T.lijnhoog(x + i) + 1 + j, D.mix(K(c), i % 5 === 4 ? [60, 40, 110] : [255, 255, 255], i % 5 === 4 ? .25 : j < 2 ? .3 : 0)); p.rect(x + 1, D.T.lijnhoog(x) - 1, 1, 3, '#a86f4a').rect(x + b - 2, D.T.lijnhoog(x + b) - 1, 1, 3, '#a86f4a'); }); });
      const appelmand = () => doe(40, 36, p => { for (let y = 0; y < 19; y++) { const b = 17 - (y * .22 | 0); for (let x = -b; x < b; x++) { const u = (x + b) / (2 * b), d = (((x + 40) >> 2) + (y >> 1)) & 1; p.set(20 + x, 15 + y, y < 2 ? (y ? '#c08a58' : '#f3cc92') : y === 9 || y === 10 ? (y === 9 ? '#dba66c' : '#7d4c40') : u > .8 ? (d ? '#7d4c40' : '#6b4038') : d ? (u < .2 ? '#dba66c' : '#c98f5a') : '#a86f4a'); } }
        [[5, 10], [12, 10], [19, 10], [26, 10], [9, 6], [16, 5], [23, 6], [14, 1]].forEach(([x, y], i) => p.rect(x + 1, y, 6, 8, '#a8303f').rect(x, y + 1, 7, 5, '#e2553f').rect(x + 6, y + 2, 1, 4, '#a8303f').rect(x + 1, y + 2, 2, 2, '#ff9a7c').rect(x + 3, y - 1, 1, 2, '#6b4038').rect(x + 4, y - 1, 2, 1, i & 1 ? '#aad75e' : '#6fb653')); p.rect(3, 15, 34, 1, '#f3cc92').rect(3, 16, 34, 1, '#c08a58'); });
      const kruiwagen = () => { const w = T.kruiwagen(), c = D.mk(w.width, w.height + 12), g = c.getContext('2d'); g.drawImage(doe(24, 21, p => { for (let y = 0; y < 19; y++) { const b = Math.min(10, 3 + Math.sqrt(y) * 2.1) + (R(y, 1, 61) * 2 | 0); for (let x = -b | 0; x < b; x++) p.set(12 + x, 1 + y, ['#e2a23c', '#f4c752', '#ffe58a', '#f4c752', '#d08a30'][(R(x + 20, y >> 1, 62) * 4 | 0) + (x > b - 4 ? 1 : 0)]); } }), 3, 0); g.drawImage(w, 0, 7, w.width, w.height - 7, 0, 19, w.width, w.height - 7); return c; };
      const balen = () => { const h = T.hooibaal(), c = D.mk(56, 46), g = c.getContext('2d'); g.drawImage(h, 13, 1); g.drawImage(h, 0, 20); g.drawImage(h, 26, 20); return c; };
      yield; huis(820, 298, melkerij(), 76, 'melkerij'); yield; huis(980, 298, T.schuur(), 100); yield; huis(448, 650, T.minahuis(), 80, 'mina');
      const m = [0, 1, 2, 3].map(i => T.molen(i)); huis(206, 322, m[2], 90, 'molen'); const md = k.dingen[k.dingen.length - 1]; md.beelden = m.map(q => q.c); md.naam = 'molen';
      // koeienwei
      yield; erf(500, 130, 232, 134, 'onder'); yield; beest(T.koe(0), 560, 190, true); beest(T.koe(1), 672, 180, false); beest(T.koe(0), 676, 236, true); beest(T.schaap(), 612, 168, true); beest(T.schaap(), 544, 240, false); zet(T.veetrog(), 616, 212, { b: [42, 8] });
      // de kippenren van oma Riek, met een echt hok
      yield; erf(664, 424, 116, 104, 'boven'); yield; zet(T.hoenderhok(), 706, 492, { b: [52, 14], naam: 'kippenhok' }); [[748, 466, 0, 1], [757, 484, 1, 0], [730, 506, 0, 0], [690, 508, 1, 1]].forEach(([x, y, v, l]) => beest(T.kip(v), x, y, l)); beest(T.haan(), 758, 505, true);
      // varkens en geit bij de schuur
      yield; erf(1064, 210, 84, 88, 'onder'); for (const [x, y] of [[1106, 242], [1096, 274]]) zet(T.varken(), x, y, { naam: 'varken', schaduw: false });
      yield; zet(T.hooistapel(), 600, 540, { b: [44, 12], naam: 'hooi' }); zet(T.akkerkar(), 900, 412, { b: [54, 12], naam: 'kar' }); zet(T.akkerbus(), 767, 308, { b: [10, 6] }); zet(T.geit(), 1040, 332, { naam: 'geit', schaduw: false });
      // gewassen
      yield; velden.forEach(([x, y, b, h, s]) => { for (let j = 0, r = 0; j + 16 <= h; j += 16, r++) for (let i = 4; i + 16 <= b; i += 16) if (!(s === 'pompoen' && (i / 16 + r | 0) % 2)) zet(T.oogst(s, (i / 16 + r | 0) & 1), x + i + 8, y + j + 15, { wieg: 1, laag: .3, naam: 'oogst' }); k.bots.push([x, y + 4, b, h - 4]); });
      yield; zet(T.vogelverschrikker(), 762, 588, { b: [12, 6], naam: 'verschrikker' }); zet(T.gieter(), 890, 548, { b: [14, 6] }); zet(T.mand(1), 744, 640, { b: [16, 7] }); zet(T.mand(1), 744, 662, { b: [16, 7] }); zet(T.krat(0), 746, 752, { b: [14, 8] });
      // Mina en oma Riek
      yield; [[382, 620], [368, 624], [516, 652], [530, 648]].forEach(([x, y]) => zet(T.zonnebloem(), x, y, { b: [6, 4], wieg: 1 })); zet(waslijn(), 472, 722, { b: [80, 4], naam: 'waslijn' }); zet(D.T.akkerlaken(0), 490, 721, { schaduw: false, voet: 723, naam: 'laken' }); zet(kruiwagen(), 286, 724, { b: [28, 8], naam: 'kruiwagen' }); zet(T.brievenbus(), 362, 708, { b: [6, 4] }); zet(T.bank(), 400, 706, { b: [30, 8] });
      // vijvertje met riet
      const riet = [0, 1].map(v => doe(20, 28, q => { for (let i = 0; i < 8; i++) { const x = 2 + i * 2, t = 5 + R(i, v, 9) * 12 | 0; q.rect(x, t, 1, 26 - t, i & 1 ? '#4f8644' : '#74a94c'); if (i % 3 === v) q.rect(x - 1, t - 2, 2, 6, '#8f5a42'); } }));
      yield; [[158, 124, 0], [172, 142, 1], [300, 142, 0], [314, 128, 1]].forEach(([x, y, v]) => zet(riet[v], x, y, { schaduw: false, wieg: 1, naam: 'riet' }));
      // zonnebloemveld met de bijen van Kaat
      yield; for (let j = 0; j < 3; j++) for (let i = 0; i < 7; i++) zet(T.zonnebloem(), 800 + i * 18 + (j & 1) * 9, 140 + j * 22, { b: [18, 8], wieg: 1, laag: .3, naam: 'zonnebloem' }); [960, 996, 1032].forEach(x => zet(T.boskorf(), x, 176, { b: [26, 8] }));
      // put bij de moestuin en de geplukte appels
      yield; zet(T.put(), 854, 744, { b: [34, 14] }); zet(T.gieter(), 890, 746, { b: [14, 6] }); zet(T.krat(0), 818, 748, { b: [14, 8] });
      yield; zet(T.bank(), 190, 762, { b: [30, 8] }); [[228, 760], [248, 762]].forEach(([x, y]) => zet(T.krat(1), x, y, { b: [14, 8] })); zet(T.mand(0), 150, 764, { b: [16, 7] }); zet(T.mand(0), 272, 766, { b: [16, 7] });
      // boomgaard
      yield; for (let j = 0; j < 3; j++) for (let i = 0; i < 3; i++) zet(T.appelboom((i + j * 2) % 3), 96 + i * 72 - (j & 1) * 10, 520 + j * 84, { oy: 69, b: [12, 8], wieg: 1, laag: .4, naam: 'boom' }); zet(T.mand(0), 130, 538, { b: [16, 7] }); zet(T.mand(0), 206, 622, { b: [16, 7] });
      zet(appelmand(), 284, 566, { b: [30, 10], naam: 'appelmand' });
      // molen
      yield; zet(T.zakken(), 258, 336, { b: [28, 10] }); zet(T.hooibaal(), 140, 340, { b: [26, 10] }); zet(T.hooibaal(), 110, 352, { b: [26, 10] });
      yield; [[470, 408], [700, 384], [842, 384], [1010, 384], [352, 590], [292, 372], [942, 712]].forEach(([x, y]) => lantaarn(x, y));
      yield; zet(balen(), 584, 456, { b: [48, 12], naam: 'hooibalen' }); zet(T.hooibaal(), 534, 472, { b: [26, 10] }); zet(T.wegwijzer(), 1096, 402, { b: [10, 6] }); zet(T.bloemboot(), 470, 500, { b: [56, 14] });
      yield; const loof = [0, 1, 2, 3].map(i => T.boom(i + 1)), goud = T.boom(9, D.GOUD);
      yield; D.G.bomen(k, { seed: 340, min: 30, kans: (x, y) => x > W - 60 && y > 300 && y < 420 || Math.abs(x - 206) < 104 && y > 150 && y < 400 || x > 24 && x < 300 && y > 440 && y < 790 ? 0 : x > 780 && y < 200 && y > 88 && x < 1070 || x > 140 && x < 330 && y > 90 && y < 190 ? 0 : Math.min(x, W - x, (y - 20) * 1.05, H - y + 30) < 62 ? 1 : inVeld(x, y, 30) ? 0 : n(x / 90, y / 90, 53) > .66 ? .3 : .01, kies: (x, y, i) => R(i, 5, 43) > .78 ? goud : loof[i % 4] });
      yield; for (let i = 0; i < 1100; i++) { yield; const x = R(i, 1, 242) * W | 0, y = R(i, 2, 242) * H | 0; if (R(i, 3, 242) > .1 || !k.vrij(x, y, 9)) continue; const q = R(i, 4, 242), c = q > .75 ? T.steen(i) : T.struik(i, D.GROEN, q > .45 ? '#ffe08a' : q > .25 ? '#e2553f' : null); if (!k.leeg(c, x, y)) continue; zet(c, x, y, { b: [16, 7], wieg: q > .75 ? 0 : 1 }); }
    } });
});
