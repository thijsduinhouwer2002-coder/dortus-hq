// Het platte mandje van onder de kar van Teun. Dezelfde kleuren en pitjes als de roze klodder (jam in 12-spul.js). Moet voor 40-spel.js staan.
D.SPUL.mandje = D.SPUL.mandje || { naam: 'Mandje', een: 'een plat mandje', c: doe(18, 11, p => {
  p.rect(2, 2, 14, 6, '#8f5a34').rect(3, 8, 12, 1, '#5a3438').rect(1, 1, 16, 2, '#c88a52').rect(1, 1, 16, 1, '#f0c890');
  for (let y = 3; y < 8; y++) for (let x = 2; x < 16; x++) if ((x + (y >> 1) * 2) % 4 < 2) p.set(x, y, y & 1 ? '#c88a52' : '#b0743f');
  p.rect(4, 3, 4, 3, '#e0509c').rect(5, 2, 2, 1, '#ff9ac4').rect(5, 6, 2, 2, '#8a2a6c').rect(10, 5, 4, 2, '#e0509c').rect(11, 4, 2, 1, '#ff9ac4'); p.set(5, 4, '#d8405c'); p.set(7, 5, '#d8405c'); p.set(12, 5, '#d8405c'); }) };
