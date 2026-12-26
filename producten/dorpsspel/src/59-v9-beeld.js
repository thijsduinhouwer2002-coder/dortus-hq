// Dag 9, vrij: de tekeningen in het dorp. Wat er wanneer staat, regelt 59-v9-dag.js.
(() => {
  if (!D.GESPREK.vrij9) return;
  const B = D.v9beeld = {}, R = D.hash;
  B.muurtje = doe(40, 18, p => { p.rect(1, 3, 38, 14, '#5c5a70'); for (let r = 0; r < 3; r++) for (let i = 0; i < 5; i++) { const x = 2 + i * 8 - (r & 1) * 3, y = 4 + r * 4, k = ['#8d8ea0', '#a3a4b2', '#7a7b90'][R(i, r, 3) * 3 | 0]; p.rect(Math.max(2, x), y, Math.min(7, 38 - x), 3, k).rect(Math.max(2, x), y, Math.min(7, 38 - x), 1, '#c4c5ce'); } p.rect(0, 1, 40, 3, '#aeb0bc').rect(0, 1, 40, 1, '#dcdde2').rect(5, 15, 6, 2, '#5a9c4e').rect(29, 16, 7, 1, '#7dbb52'); });
  // de goede hoed van Cora, met een hap eruit
  B.hoed = doe(22, 12, p => { p.rect(5, 1, 11, 7, '#fff8ec').rect(5, 1, 11, 1, '#ffffff').rect(5, 5, 11, 2, '#c8505c').rect(1, 7, 20, 3, '#f0e2cc').rect(1, 7, 20, 1, '#fffaf0'); });
  { const g = B.hoed.getContext('2d'); for (const [x, y, b] of [[16, 5, 4], [15, 6, 5], [16, 7, 6], [15, 8, 6], [17, 9, 5]]) g.clearRect(x, y, b, 1); }
  // planken voor de deur van het dichte huis: 0 tot 3
  B.planken = [0, 1, 2, 3].map(n => doe(56, 46, p => { const pl = (x, y, l, a, z) => { for (let i = 0; i < l; i++) for (let j = 0; j < 7; j++) p.set(x + i, Math.round(y + i * a) + j, j === 0 ? '#fff0c4' : j === 6 ? '#a8743e' : R((i + 9) / 8 | 0, j, z) > .7 ? '#d9a058' : '#efc27c'); for (const i of [3, l - 5]) p.rect(x + i, Math.round(y + i * a) + 3, 2, 2, '#4b4f68').set(x + i, Math.round(y + i * a) + 3, '#dfe6ea'); }; if (n > 0) pl(4, 6, 46, .06, 1); if (n > 1) pl(6, 18, 44, -.08, 2); if (n > 2) { pl(3, 28, 48, .1, 3); p.rect(44, 30, 3, 3, '#4b4f68').rect(47, 29, 2, 1, '#c9d0cc'); } }));
  // een doek over wat ze niet doet. n: hoeveel eronder ligt
  B.kleed = [1, 2].map(n => doe(36, 24, p => { const h = n === 2 ? 15 : 10; for (let x = 1; x < 35; x++) { const q = Math.abs(x - 17) / 17, y0 = Math.round(21 - h * (1 - q ** 2.6) - Math.sin(x * .9) * .6 - (n === 2 && x > 18 ? 2 : 0)); for (let y = y0; y < 23; y++) p.set(x, y, y === y0 ? '#e8dcc8' : (x + (y >> 1)) % 7 < 1 ? '#8a7c86' : y > 19 ? '#9a8c92' : '#c4b6b0'); } }));
  // het luik voor een raam van 32 bij 32
  B.luik = doe(32, 32, p => { p.rect(3, 4, 26, 24, '#3a2638').rect(4, 5, 24, 22, '#8f5a42'); for (let x = 4; x < 28; x += 6) p.rect(x, 5, 1, 22, '#54313a').rect(x + 1, 5, 1, 22, '#b67e54'); p.rect(4, 9, 24, 3, '#6b4038').rect(4, 20, 24, 3, '#6b4038').rect(4, 9, 24, 1, '#a86f4a').rect(4, 20, 24, 1, '#a86f4a'); });
  B.bak = doe(40, 26, p => { p.rect(1, 8, 38, 17, '#6b4038').rect(2, 9, 36, 15, '#c98f5a').rect(2, 9, 36, 1, '#f0cb92'); for (const y of [14, 19]) p.rect(2, y, 36, 1, '#8f5a42'); p.rect(12, 12, 16, 9, '#fff6e0').rect(12, 20, 16, 1, '#d8b684').rect(14, 14, 3, 1, '#54313a').rect(18, 14, 7, 1, '#54313a').rect(14, 17, 9, 1, '#54313a').rect(5, 3, 5, 6, '#4f6d9a').rect(28, 5, 7, 4, '#a8434a'); });
  B.krat = doe(26, 20, p => { p.rect(1, 2, 24, 17, '#5a3640').rect(1, 1, 24, 4, '#f0cb92').rect(1, 4, 24, 1, '#a86f4a'); for (const y of [6, 12]) p.rect(1, y, 24, 5, '#c98f5a').rect(1, y, 24, 1, '#e8b87e'); p.rect(1, 5, 3, 14, '#a86f4a').rect(22, 5, 3, 14, '#8f5a42'); });
  B.kom = doe(16, 12, p => { p.rect(2, 4, 12, 3, '#fff8ec').rect(3, 4, 10, 2, '#e08a3c').rect(4, 4, 3, 1, '#ffc878').rect(3, 7, 10, 2, '#dccbb8').rect(5, 9, 6, 2, '#a7a4ab'); });
  // het open luikje in de muur van de herberg, met licht erachter
  B.raampje = doe(26, 22, p => { p.rect(5, 2, 16, 15, '#5a3228').rect(6, 3, 14, 13, '#ffd772').rect(7, 4, 5, 11, '#fff0a8').rect(12, 3, 1, 13, '#c98f5a').rect(0, 2, 5, 15, '#2f5a54').rect(21, 2, 5, 15, '#2f5a54').rect(0, 2, 1, 15, '#6ab094').rect(21, 2, 1, 15, '#6ab094').rect(4, 17, 18, 2, '#f0cb92'); });
})();
