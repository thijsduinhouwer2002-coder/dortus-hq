// De vijf nieuwe huizen en het kerkhofje. Plekken staan in D.land.PLEK (24-0-land.js).
(() => {
  const L = D.land, T = D.T, P = L.PLEK, bij = (n, x, y) => [P[n][0] + x, P[n][1] + y];
  // ---- de paden ernaartoe, van de voordeur naar de weg die er al ligt
  L.pad([bij('dot', 0, 2), bij('dot', 6, 16), bij('dot', 60, 18), [742, 572]]);
  L.pad([bij('otis', 0, 2), bij('otis', -4, 24), [992, 616]]);
  L.pad([bij('nell', 0, 2), bij('nell', 10, 14), [740, 198], [896, 194]]);
  // naast de herberg moet je Mina op haar ton kunnen zien zitten: de grote boom daar werd een struik, op dezelfde plek zodat iedereen dezelfde weg blijft lopen
  L.ruim(926, 840, 20, 10); L.ruim(912, 800, 10, 2); L.PLEK.minastruik = [938, 850]; L.zet('minastruik', T.struik(43, D.GROEN), { b: [12, 8], wieg: 1 });
  L.pad([[896, 940], [960, 918], bij('cora', -20, 16), bij('cora', 0, 4)]); L.pad([bij('cora', 0, 10), [1150, 850], [1196, 776], [1340, 748], [1484, 760]]);
  L.pad([bij('schuur', 0, 2), bij('schuur', -4, 30), [1404, 420], [1440, 458], [1486, 484]]);
  // ---- de huizen
  const pD = { r: '#a8434a', w: '#fff0c8', b: '#6b4038', g: '#5a9e50' }, doos = { p: pD, t: ['..rr.rr....', '...rrr.....', '.bbbrbbbb..', '.wwwrwwww..', '.wwwrwwww..', '.wwwrwwww..', '.bbbrbbbb..'] };
  L.huis('dot', { w: 86, dak: 42, muur: 36, ramen: [7, 58], deurX: 42, seed: 31, bord: doos, kap: ['#28566a', '#357f8e', '#4fa8ac', '#90d2c4'], gevel: ['#dcb9a0', '#f2d3b4', '#fdeacb'], deur: '#d08a34' });
  L.huis('otis', { w: 78, dak: 40, muur: 34, ramen: [7, 55], deurX: 39, schoorsteen: 12, seed: 34, klimop: -1, kap: ['#4c4a34', '#6d6d42', '#929254', '#bcb978'], gevel: ['#cdb79a', '#e6d2b0', '#f5e8cb'], deur: '#7d3f4a' });
  L.huis('nell', { w: 74, dak: 42, muur: 34, ramen: [6, 52], deurX: 37, schoorsteen: 54, seed: 37, klimop: 1, kap: ['#54406e', '#76589a', '#9d7cc0', '#c8aee0'], gevel: ['#c4c0b0', '#dedbc6', '#f0eedb'], deur: '#4f8a5c' });
  L.huis('cora', { w: 100, dak: 46, muur: 36, ramen: [9, 76], deurX: 48, topgevel: 48, schoorsteen: 78, seed: 41, kap: ['#7a4524', '#a8652c', '#cf8c40', '#efb965'], gevel: ['#c9b9a6', '#e6d8c2', '#f8eedb'], deur: '#3f6f98' });
  // de wagenschuur: planken muur, twee grote deuren met een balk ervoor, nergens een raam
  { const d = L.huis('schuur', { w: 96, dak: 44, muur: 38, ramen: [], deurX: 48, seed: 44, leeg: 0, kap: ['#4e4138', '#6e5a48', '#8e7659', '#b2977a'], gevel: ['#7d5a44', '#8f6a4e', '#a88060'], balk: '#54373a', deur: '#54373a' }), g = d.c.getContext('2d'), v = (k, ...q) => { g.fillStyle = k; g.fillRect(...q); }, R = D.hash;
    const X = P.schuur[0] - 48 - d.x, Y = P.schuur[1] - 38 - d.y;                          // linkerbovenhoek van de muur in de tekening
    for (let x = 4; x < 92; x++) for (let y = 8; y < 31; y++) { const q = x % 8, r = R(x >> 3, 3, 44); v(q === 0 ? '#5c3f38' : q === 1 ? '#b08a68' : r > .6 ? '#92694c' : r > .3 ? '#86604a' : '#9c7454', X + x, Y + y, 1, 1); if (R(x, y, 45) > .97) v('#5c3f38', X + x, Y + y, 1, 2); }
    v('#3a2634', X + 24, Y + 6, 48, 32); for (const [a, s] of [[25, 1], [49, -1]]) { for (let x = 0; x < 22; x++) for (let y = 0; y < 30; y++) { const q = x % 6; v(q === 0 ? '#4e3230' : q === 1 ? '#a4704c' : R(x / 6 | 0, a, 46) > .5 ? '#8a5a40' : '#7e523c', X + a + x, Y + 8 + y, 1, 1); } v('#b98a5e', X + a, Y + 9, 22, 3); v('#b98a5e', X + a, Y + 33, 22, 3); v('#6b4038', X + a, Y + 12, 22, 1); v('#6b4038', X + a, Y + 36, 22, 1);
      for (let i = 0; i < 21; i++) { v('#b98a5e', X + a + (s > 0 ? i : 21 - i), Y + 12 + i, 1, 3); v('#6b4038', X + a + (s > 0 ? i : 21 - i), Y + 15 + i, 1, 1); } }
    v('#d2a878', X + 21, Y + 21, 54, 4); v('#f0cf98', X + 21, Y + 21, 54, 1); v('#7a5238', X + 21, Y + 25, 54, 1); for (const x of [27, 66]) { v('#5d6480', X + x, Y + 19, 3, 8); v('#a3abb5', X + x, Y + 19, 1, 8); } }
  // ---- het kerkhofje: een laag hek eromheen, met een hekje naar het pad. Vier stenen stonden er al, er komt er een bij
  { const [x, y] = P.kerkhof; L.ruim(x - 60, y - 42, 130, 88); for (let i = -3; i <= 3; i++) L.zet('kerkhof', T.hek(), { dx: i * 16, dy: -28, b: [16, 5] }); for (let i = -3; i <= 3; i++) if (i < 1 || i > 2) L.zet('kerkhof', T.hek(), { dx: i * 16, dy: 40, b: [16, 5] });
    for (const s of [-1, 1]) { for (let i = 0; i < 5; i++) { const c = T.hekzij2(i & 1); L.zet('kerkhof', c, { dx: s * 57, dy: -28 + i * 14 + 6, ox: 2, oy: c.height + 5, b: [6, 14], schaduw: false }); } for (const j of [-27, 41]) L.zet('kerkhof', T.hekpaal(), { dx: s * 57, dy: j, b: [6, 6] }); }
    L.zet('kerkhof', T.graf(1), { dx: 34, dy: 26, b: [12, 5] }); L.zet('kerkhof', T.bloempot(), { dx: 22, dy: 28, b: [10, 5] }); L.zet('kerkhof', T.buxus(), { dx: -42, dy: 32, b: [10, 6] }); L.zet('kerkhof', T.buxus(), { dx: 44, dy: -14, b: [10, 6] }); }
})();
