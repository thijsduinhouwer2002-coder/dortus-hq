// Wijk 4, de heuvel: kaal en winderig boven het dorp. De school van juf Ada, de praktijk van dokter Wim en de oude toren.
// NAMEN (vind ze met D.gebied.heuvel.dingen.find(d => d.naam === '...'), alleen in doe, tik, teken of onder):
//   school, praktijk, toren     de drie huizen. deuren met naar: 'klas', 'wacht', 'toren'
//   kap        schoorsteenkap van de school. d.c is recht, d.stuk is geknikt. Zet zelf d.c = d.stuk zolang hij stuk is
//   kaprook    rook die neerslaat over het dak, d.beelden heeft 4 plaatjes. Staat op d.weg = true, aanzetten zolang de kap geknikt is
//   vaan       vaantje op de school, d.beelden heeft 4 plaatjes (wappert)
//   klok       klok boven in de toren, d.beelden: [recht, naar links, naar rechts]
//   touw       klokkentouw langs de toren. d.c is heel, d.stuk is geknapt
//   wc, wcdeur klein huisje op het achtererf. wcdeur.beelden: [dicht, kier, open]
//   stoeltje   vier keer, op het schoolplein.   hinkelbaan  plat op de stenen, je loopt eroverheen
//   schommel   de boom met de tak. De plank hangt eraan vanuit 26-heuvel-doen.js (naam b_plank)
//   vel        briefje op de deur van Wim. Staat op d.weg = true, alleen op dag 18 aanzetten
//   wimbank, kruiden (drie keer), uitzichtbank, kijker, windzak (d.beelden, 3), vlieger, bal (rolt), muurtje, rots, boom, kei, gras, lantaarn
// LAMPEN met een naam: zolder (raam van Ada, kant van de toren), torenlicht (naast de torendeur), dal (raampjes van het dorp beneden)
// Vrij gehouden om iets te doen: schoolplein (480 tot 660, 330 tot 420), achtererf (680 tot 790, 262 tot 300), vliegerveld (180 tot 420, 510 tot 610)
// D.gebied.heuvel.lip(x): op welke hoogte de heuvel afloopt. Daaronder kun je niet lopen, behalve op de trap (530 tot 570).
{ const LIP = [[0, 606], [120, 650], [300, 684], [480, 694], [620, 694], [720, 676], [820, 650], [940, 632], [1010, 566], [1100, 470]], hoogte = new Float32Array(1101);
for (let x = 0, i = 0; x <= 1100; x++) { while (i < LIP.length - 2 && x > LIP[i + 1][0]) i++; const a = LIP[i], b = LIP[i + 1]; hoogte[x] = a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) + (D.noise(x / 22, 1, 5) - .5) * 20 * Math.min(1, Math.max(0, Math.abs(x - 550) - 24) / 60); }
const lip = x => hoogte[Math.max(0, Math.min(1100, x | 0))];
D.G.lui('heuvel', { naam: 'De heuvel', W: 1100, H: 760, start: [550, 640], lip, randen: [{ x: 550, y: 756, naar: 'plein', kom: [550, 716] }] }, function* () {
  const n = D.fbm, T = D.T, W = 1100, H = 760, DAL = 480, optrap = x => x > 529 && x < 571; let dal = null;
  const plein = (x, y) => (Math.hypot((x - 565) / 122, (y - 372) / 66) - 1) * 66 + (n(x / 14, y / 14, 35) - .5) * 10;
  const paden = [[[550, 690], [548, 620], [566, 520], [562, 430]], [[460, 384], [350, 398], [262, 386], [224, 372], [224, 346]], [[676, 378], [770, 386], [836, 356], [850, 330], [850, 294]], [[666, 340], [704, 306], [728, 276]], [[848, 344], [906, 420], [926, 510], [902, 588]], [[548, 610], [640, 616], [760, 600], [890, 588]], [[548, 610], [450, 590], [372, 572]]];
  // de trap: treden met een lichte neus, versleten in het midden, met een stenen wang aan elke kant
  const trap = (x, y) => { const u = Math.abs(x - 550), r = Math.floor((y - 690) / 8), v = y - 690 - r * 8, q = R(Math.floor((x + (r & 1) * 7) / 15), r, 671); if (u > 17) return K(u > 19 ? '#565568' : (y % 11 === 0 ? '#565568' : x < 550 ? '#c8c8bf' : '#8b8c95')); if (v > 5) return K(v === 7 ? '#403f55' : '#565568'); if (v === 0) return K(u < 7 && q > .4 ? '#c8c8bf' : '#e2e0d4'); if ((x + (r & 1) * 7) % 15 === 0) return K('#70707f'); return K(q > .85 ? '#7a9f68' : q > .5 ? '#a8a9aa' : '#b9b8b2'); };
  const tint = (x, y, c) => { const d = y - lip(x); if (optrap(x) && y > 688) return trap(x, y); if (d < -5) { const kaal = n(x / 30, y / 24, 672); return kaal > .7 ? D.mix(c, K('#b9b39a'), R(x >> 1, y >> 1, 673) > .4 ? .5 : .25) : c; }
    if (d < 0) return d > -2 ? K('#a3bf7c') : c; const hoog = 40 + n(x / 11, 3, 674) * 12; if (d < 3 + R(x >> 1, 1, 675) * 5) return K(d < 2 ? '#55805c' : '#3c6152'); if (d < hoog) { const w = D.G.heuvelwand(x, y); return D.mix(w, [44, 42, 92], .1 + d / hoog * .32); } const i = ((y - DAL) * W + x) * 4, p = dal.d; return p[i + 3] ? [p[i], p[i + 1], p[i + 2]] : K('#3c6152'); };
  return yield* D.G.maak({ randen: D.gebied.heuvel.randen, naam: 'De heuvel', w: W, h: H, seed: 31, steen: plein, paden, padBreed: 9, start: [550, 640], gras: ['#5c7f62', '#6b8f6a', '#7d9f74', '#93b080'], pluk: ['#4a6c58', '#b4c794', '#5c7f62'],
    bloemen: [['#fff4d8', '#f4b63c'], ['#a9a4f0', '#fff0c8'], ['#d9b7e0', '#fff0c8']], bloemKans: .62, kaal: (x, y) => y > lip(x) - 8, dicht: (x, y) => y < 118 || y > lip(x) - 6 && !optrap(x), tint,
    vul: function* (k) {
      const { zet, lamp, huis } = k, plat = { schaduw: false }, lantaarn = (x, y) => { zet(T.lantaarn(), x, y, { b: [6, 20], naam: 'lantaarn' }); lamp(x, y - 32); };
      const film = (beelden, x, y, q) => { const d = zet(beelden[0], x, y, q); d.beelden = beelden; return d; }, rij = (a, f) => Array.from({ length: a }, (_, i) => f(i));
      { const q = yield* D.G.heuveldal(W, DAL, H - DAL, lip); dal = q.p; for (const [x, y] of q.lichten) lamp(x, y, { r: 10, naam: 'dal' }); }
      // de rots waar de heuvel tegenaan ligt
      yield; for (let i = 0; i < 5; i++) zet(T.heuvelrots(220, i * 220), i * 220, 118, { ox: 0, oy: 74, voet: 118, ...plat, naam: 'rots' }); k.sg.fillStyle = '#000'; k.sg.fillRect(0, 116, W, 7);
      // de school
      yield; const sc = T.heuvelschool(); huis(560, 300, sc, 100, 'klas'); k.lampen[k.lampen.length - 1].naam = 'zolder';
      yield; const kx = 560 + sc.rook[0], ky = 300 + sc.rook[1]; zet(T.heuvelkap(0), kx + 1, ky + 1, { ...plat, voet: 300.1, naam: 'kap' }).stuk = T.heuvelkap(1);
      film(rij(4, T.heuvelkaprook), kx + 9, ky, { ...plat, ox: 9, oy: 14, voet: 300.2, naam: 'kaprook' }).weg = true; film(rij(4, T.heuvelvaan), 560 + sc.vaan[0], 300 + sc.vaan[1], { ...plat, ox: 3, voet: 300.1, naam: 'vaan' });
      // dokter Wim
      yield; huis(230, 340, T.heuvelpraktijk(), 84, 'wacht'); zet(T.vel(1), 224, 330, { ...plat, voet: 340.1, naam: 'vel' }).weg = true;
      zet(T.bank(), 306, 350, { b: [30, 8], naam: 'wimbank' }); [[152, 346, 0], [146, 372, 1], [152, 398, 2]].forEach(([x, y, v]) => zet(T.heuvelkruiden(v), x, y, { b: [32, 9], naam: 'kruiden' }));
      // de oude toren
      yield; const to = T.heuveltoren(); huis(850, 290, to, 170, 'toren'); film(rij(3, T.heuvelklok), 850 + to.klok[0], 290 + to.klok[1], { ...plat, voet: 290.1, naam: 'klok' });
      zet(T.heuveltouw(1), 850 + to.touw[0], 290 + to.touw[1], { ...plat, oy: 1, voet: 290.2, naam: 'touw' }).stuk = T.heuveltouw(0); lamp(850 + to.lamp[0], 290 + to.lamp[1], { r: 44, naam: 'torenlicht' });
      // schoolplein en achtererf
      yield; zet(T.heuvelhinkel(), 630, 416, { ...plat, voet: 2, naam: 'hinkelbaan' }); [[474, 354, 0], [500, 346, 1], [488, 384, 2], [520, 372, 3]].forEach(([x, y, v]) => zet(T.heuvelstoeltje(v), x, y, { b: [12, 6], naam: 'stoeltje' })); zet(T.heuvelbal(), 678, 418, { schaduw: false, naam: 'bal' });
      yield; zet(T.heuvelwc(), 734, 250, { oy: 56, b: [32, 14], naam: 'wc' }); film(rij(3, T.heuvelwcdeur), 734, 250, { ...plat, oy: 56, voet: 250.1, naam: 'wcdeur' });
      // muurtjes en de rand
      const muurtje = (x, y, b, v = 0) => zet(T.heuvelmuurtje(b, v), x, y, { b: [b - 4, 9], naam: 'muurtje' });
      yield; [[682, 236, 44, 0], [788, 236, 48, 1], [208, 498, 72, 2], [388, 496, 64, 0], [624, 674, 84, 1], [470, 674, 92, 2], [734, 652, 64, 0], [394, 668, 40, 1]].forEach(q => muurtje(...q));
      yield; zet(T.bank(), 900, 612, { b: [30, 8], naam: 'uitzichtbank' }); zet(T.heuvelkijker(), 942, 604, { b: [14, 7], naam: 'kijker' }); film(rij(3, T.heuvelwindzak), 162, 536, { ox: 5, laag: .3, naam: 'windzak' }); k.bots.push([157, 530, 10, 6]); zet(T.vlieger(), 420, 490, { ...plat, voet: 497, naam: 'vlieger' });
      zet(T.heuvelschommel(), 744, 500, { ox: 34, oy: 111, b: [20, 9], laag: .36, naam: 'schommel' });
      yield; [[522, 656], [600, 452], [438, 416], [276, 408], [784, 368], [690, 292], [862, 604], [340, 560]].forEach(([x, y]) => lantaarn(x, y));
      yield; const bo = rij(3, T.heuvelboom), den = rij(3, i => T.den(i)); D.G.bomen(k, { seed: 77, min: 44, pogingen: 1800, kans: (x, y) => y > lip(x) - 24 || y > 62 && y < 190 || x > 120 && x < 470 && y > 470 && y < 640 || x > 640 && x < 806 && y < 340 || Math.abs(x - 850) < 80 && y < 340 || x > 830 && y > 520 || y < 62 && Math.abs(x - 860) < 70 ? 0 : y < 62 ? .5 : Math.min(x, W - x) < 90 ? .55 : .035, kies: (x, y, i) => R(i, 5, 443) > (y < 62 ? .3 : .62) ? den[i % 3] : bo[i % 3] });
      [[36, 52], [84, 44], [150, 56], [262, 42], [308, 58], [452, 46], [640, 54], [682, 40], [764, 50], [958, 44], [1002, 58], [1062, 46]].forEach(([x, y], i) => zet(den[i % 3], x, y, { oy: 73, wieg: 1, laag: .4, naam: 'boom' }));
      yield; for (let i = 0; i < 1500; i++) { yield; const x = R(i, 1, 442) * W | 0, y = R(i, 2, 442) * H | 0; if (R(i, 3, 442) > .3 || y > lip(x) - 12 || y < 136 || !k.vrij(x, y, 9) || x > 180 && x < 430 && y > 504 && y < 622) continue; const q = R(i, 4, 442), kei = q > .72, c = kei ? T.heuvelkei(q > .94 ? 3 : i % 3) : T.heuvelgras(n(x / 80, y / 80, 444) > .55 ? 2 : i % 4); if (!k.leeg(c, x, y)) continue; zet(c, x, y, { b: kei ? [q > .94 ? 36 : 17, 7] : null, wieg: kei ? 0 : 1, laag: .3, naam: kei ? 'kei' : 'gras' }); }
    } });
}); }
