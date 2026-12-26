// Dag 7, vrij: de tekeningen. Wat er wanneer staat, regelt 58-v7-dag.js.
(() => {
  if (!D.GESPREK.vrij7) return;
  const B = {};
  // een heel dunne boom. Bun past er twee keer achter
  B.boompje = doe(40, 66, p => { p.rect(18, 26, 3, 37, '#6b4038').rect(18, 26, 1, 37, '#a86f4a').rect(16, 61, 7, 2, '#6b4038').rect(21, 34, 5, 1, '#6b4038').rect(12, 38, 6, 1, '#6b4038'); p.schaduwbol(19, 15, 12, 11, ['#2f5f4a', '#3f8650', '#5a9e50', '#8ace6a', '#b8e47e'].map(D.kleur), 6, .3); p.schaduwbol(27, 32, 5, 3, ['#3f8650', '#5a9e50', '#8ace6a'].map(D.kleur), 7, .3).schaduwbol(11, 37, 4, 3, ['#3f8650', '#5a9e50', '#8ace6a'].map(D.kleur), 8, .3); });
  B.mot = [0, 1].map(f => doe(9, 7, p => p.rect(4, 2, 1, 4, '#5a4a62').rect(f ? 2 : 1, f ? 1 : 2, 3, f ? 4 : 2, '#e8dcc8').rect(5, f ? 1 : 2, 3, f ? 4 : 2, '#cdbba0'), false));
  // de pet die Otis voor zijn gezicht houdt, met twee handen
  B.pet = doe(20, 13, p => p.rect(3, 2, 13, 7, '#5f6f52').rect(3, 2, 13, 2, '#8a9a70').rect(2, 8, 15, 2, '#46543e').rect(6, 4, 1, 4, '#46543e').rect(11, 4, 1, 4, '#46543e').rect(1, 5, 3, 4, '#d99a72').rect(15, 5, 3, 4, '#d99a72'));
  // Mina's kaart: drie dingen in krijt, en de rest vond ze valsspelen. Gevonden is een kring eromheen
  const zw = p => { const L = '#f4f0e8'; for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) p.rect(12 + i * 6, 16 + j * 5, 6, 5, (i + j) & 1 ? L : '#4a4a60'); p.rect(11, 15, 20, 1, L).rect(11, 31, 20, 1, L); }, bm = p => { const L = '#f4f0e8'; p.rect(57, 20, 1, 13, L); for (let a = 0; a < 26; a++) p.set(57 + Math.round(Math.cos(a / 4) * 7), 14 + Math.round(Math.sin(a / 4) * 5), L); p.rect(54, 33, 7, 1, L); }, mn = p => { const L = '#f4f0e8'; p.rect(82, 24, 20, 1, L).rect(84, 32, 16, 1, L); for (let i = 0; i < 8; i++) p.rect(82 + (i >> 2), 24 + i, 1, 1, L).rect(101 - (i >> 2), 24 + i, 1, 1, L); for (const [x, y] of [[86, 21], [91, 20], [96, 21]]) p.rect(x, y, 3, 3, '#f08a9a'); p.rect(88, 14, 3, 3, L).rect(94, 14, 3, 3, L).rect(91, 15, 3, 1, L); };
  const kaarten = {}; B.kaart = v => { const n = ['otis', 'bol', 'mina'].map(i => +!!v[i]).join(''); return kaarten[n] ||= doe(116, 44, p => { p.rect(2, 3, 111, 38, '#3c3a52').rect(3, 2, 109, 40, '#3c3a52').rect(3, 4, 108, 1, '#565470'); for (let i = 0; i < 60; i++) p.set(5 + D.hash(i, 1, 9) * 104 | 0, 6 + D.hash(i, 2, 9) * 32 | 0, '#4c4a66'); zw(p); bm(p); mn(p); for (let x = 40; x < 46; x += 2) p.set(x, 26, '#a8a4bc'); for (let x = 68; x < 80; x += 2) p.set(x, 26, '#a8a4bc'); [[21, 23, v.otis], [57, 22, v.bol], [92, 23, v.mina]].forEach(([x, y, a]) => { if (!a) return; for (let i = 0; i < 70; i++) p.rect(x + Math.round(Math.cos(i / 11) * 17), y + Math.round(Math.sin(i / 11) * 15), 1, 1, '#ffd860'); }); }); };
  // krijtstreepjes op de grond, om en om
  B.streep = [0, 1].map(v => doe(22, 17, p => { p.schaduwbol(10.5, 10, 8.5, 5, ['#33364e', '#454a64', '#5a6078', '#6e758c', '#8a92a6'].map(D.kleur), 3 + v, .25); for (let i = 0; i < 9; i++) p.rect(v ? 14 - i : 5 + i, 5 + i, 4, 1, '#ffffff'); p.rect(v ? 4 : 14, 7, 2, 1, '#e8ecf4'); }));
  // Mina's lampion op een steen
  B.lampion = doe(18, 24, p => { p.rect(8, 1, 1, 4, '#5a3530').rect(4, 4, 9, 2, '#a8434a').rect(2, 6, 13, 10, '#f4695c').rect(3, 5, 11, 12, '#f4695c').rect(5, 7, 4, 7, '#ffd08a').rect(6, 8, 2, 4, '#fff6cf').rect(11, 6, 1, 10, '#c8434a').rect(4, 17, 9, 2, '#a8434a').rect(6, 19, 1, 3, '#f4c752').rect(10, 19, 1, 3, '#f4c752'); });
  // mos op een grafsteen, in twee lagen
  B.mos = [0, 1].map(v => doe(14, 16, p => { for (let y = 1; y < 14; y++) for (let x = 1; x < 13; x++) if (D.hash(x, y, 31) > (v ? .72 : .3)) p.set(x, y, ['#3f7d50', '#5a9e50', '#7dbb52'][(x + y * 2) % 3]); }, false));
  // de deur van Sal op een kier
  B.kier = doe(8, 22, p => p.rect(1, 1, 1, 20, '#2a1420').rect(2, 1, 3, 20, '#ffd772').rect(3, 1, 1, 20, '#fff2c0').rect(5, 1, 1, 20, '#e09a3c'), false);
  D.v7beeld = B;
})();
