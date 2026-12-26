// Dag 5, vrij: de tekeningen. Wat er wanneer staat, regelt 50-v5-dag.js.
(() => {
  if (!D.GESPREK.vrij5) return;
  const B = {};
  D.SPUL.meelbak = { naam: 'Flour', een: 'a scoop of flour', c: doe(20, 16, p => { p.rect(3, 7, 13, 7, '#8f5a42').rect(3, 7, 13, 1, '#e0ac74').rect(4, 13, 11, 1, '#5a3530').schaduwbol(9.5, 6, 5.6, 3.4, ['#cdb79a', '#ead9bd', '#fbf0d8', '#fffaf0'].map(D.kleur), 2, .05); }) };
  D.SPUL.bel = { naam: 'Bell on a string', een: 'a bell on a string', c: doe(18, 18, p => { p.rect(8, 1, 1, 5, '#f3e6c8').rect(6, 5, 6, 2, '#c8963a').rect(5, 7, 8, 5, '#f0c23c').rect(5, 7, 2, 5, '#ffe08a').rect(4, 12, 10, 2, '#c8963a').rect(8, 14, 2, 2, '#5a3530'); }) };
  D.SPUL.krijt = { naam: 'Chalk', een: 'a piece of chalk', c: doe(16, 12, p => { for (let i = 0; i < 9; i++) p.rect(3 + i, 8 - (i >> 1), 3, 3, i < 2 ? '#d8d0dc' : '#fffaf0'); }) };
  // meel op de vloer: glad, met stapjes van schoenen, of met pootjes
  B.meel = soort => B['m' + soort] ||= doe(52, 20, p => { for (let y = 0; y < 16; y++) { const b = 24 * Math.sqrt(1 - ((y - 8) / 8.6) ** 2); for (let x = Math.round(26 - b); x < 26 + b; x++) if (D.hash(x >> 1, y, 71) > .12 + Math.abs(x - 26) / 90) p.set(x, 1 + y, D.hash(x, y, 72) > .8 ? '#ead9bd' : '#fffaf0'); }
    const D1 = '#a98a70'; if (soort === 'stap') for (const [x, y] of [[12, 9], [20, 5], [28, 10], [37, 6]]) p.rect(x, y, 4, 2, D1).rect(x + 5, y, 2, 2, D1); if (soort === 'poot') for (const [x, y] of [[10, 10], [17, 6], [24, 11], [32, 7], [39, 11]]) p.rect(x, y, 2, 2, D1).rect(x - 1, y - 1, 1, 1, D1).rect(x + 2, y - 1, 1, 1, D1).rect(x + 1, y - 2, 1, 1, D1); }, false);
  B.draad = doe(56, 20, p => { p.rect(2, 4, 2, 14, '#8f5a42').rect(52, 4, 2, 14, '#8f5a42'); for (let x = 3; x < 53; x++) p.set(x, 7 + Math.round(Math.sin((x - 3) / 50 * Math.PI) * 3), '#f3e6c8'); p.rect(26, 10, 5, 4, '#f0c23c').rect(25, 14, 7, 1, '#c8963a').rect(28, 15, 1, 1, '#5a3530'); });
  B.streep = doe(34, 5, p => p.rect(1, 2, 30, 2, '#fffaf0'), false);
  B.leeg = doe(38, 34, p => { p.rect(2, 8, 33, 23, '#8f5a42').rect(4, 10, 29, 12, '#3a2030').rect(2, 8, 33, 2, '#e0ac74').rect(2, 21, 33, 10, '#c08a58').rect(2, 21, 33, 2, '#e0ac74').rect(2, 26, 33, 1, '#5a3530').rect(5, 21, 2, 10, '#8f5a42').rect(30, 21, 2, 10, '#8f5a42'); });
  B.vat = doe(34, 38, p => { p.rect(4, 10, 25, 25, '#a86f4a').rect(4, 10, 4, 25, '#c98f5a').rect(25, 10, 4, 25, '#7a4a3c').rect(3, 15, 27, 2, '#5d6480').rect(3, 28, 27, 2, '#5d6480').schaduwbol(16.5, 9, 11.5, 5, ['#cdb79a', '#ead9bd', '#fbf0d8', '#fffaf0'].map(D.kleur), 1, .08).rect(22, 1, 2, 8, '#8f5a42'); });
  B.boek = doe(26, 16, p => { p.rect(2, 4, 21, 9, '#5a3530').rect(3, 3, 9, 9, '#fffaf0').rect(13, 3, 9, 9, '#fff0d0').rect(12, 3, 1, 9, '#cdb890'); for (let i = 0; i < 3; i++) p.rect(5, 5 + i * 2, 6, 1, '#8a7a92').rect(15, 5 + i * 2, 5, 1, '#8a7a92'); });
  B.kopje = doe(12, 11, p => p.rect(2, 3, 6, 6, '#fffaf0').rect(2, 3, 1, 6, '#d8d0dc').rect(8, 4, 2, 3, '#fffaf0').rect(3, 3, 4, 1, '#a86f4a'));
  B.schort = doe(16, 22, p => p.rect(6, 1, 3, 3, '#5a3530').rect(3, 4, 9, 14, '#fffaf0').rect(3, 4, 2, 14, '#d8d0dc').rect(5, 10, 5, 4, '#e8e0ec').rect(2, 6, 1, 8, '#fffaf0').rect(12, 6, 1, 8, '#fffaf0'));
  B.poes = [0, 1].map(f => doe(24, 16, p => { const K = '#2a2038', L = '#4a3c58'; p.rect(5, 6, 12, 5, K).rect(5, 6, 12, 1, L).rect(15, 3, 6, 5, K).rect(15, 2, 1, 2, K).rect(20, 2, 1, 2, K).rect(19, 5, 1, 1, '#ffe08a').rect(3, 2, 2, 6, K); for (const x of f ? [5, 8, 13, 16] : [6, 7, 14, 15]) p.rect(x, 11, 2, 3, K); }));
  D.v5beeld = B;
})();
