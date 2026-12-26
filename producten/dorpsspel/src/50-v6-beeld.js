// Dag 6, vrij: de tekeningen. Wat er wanneer staat, regelt 50-v6-dag.js.
(() => {
  if (!D.GESPREK.vrij6) return;
  const B = {};
  // de stok van Riek aan een haak, en haar slaapmuts ernaast: die ligt klaar
  B.stok = doe(22, 34, p => { p.rect(6, 2, 2, 3, '#4b4560').rect(8, 3, 3, 2, '#8a90a6'); for (let y = 4; y < 32; y++) p.rect(8, y, 2, 1, y % 7 === 3 ? '#6b4038' : '#a86f4a').set(8, y, '#d9a56c'); p.rect(9, 2, 5, 2, '#a86f4a').rect(13, 3, 2, 4, '#a86f4a').rect(9, 2, 5, 1, '#d9a56c').rect(8, 30, 2, 2, '#3a2230');
    p.rect(15, 9, 5, 3, '#e8e4f4').rect(15, 11, 5, 1, '#a8a0c8').rect(16, 6, 4, 3, '#b8a8dc').rect(18, 4, 3, 3, '#b8a8dc').rect(19, 7, 2, 4, '#fff6e4'); });
  // de laarzen van Truus: gepoetst, met ijzeren neuzen
  B.laarzen = doe(24, 19, p => { for (const x of [2, 12]) p.rect(x + 1, 2, 5, 11, '#5a3a3c').rect(x + 1, 2, 1, 11, '#8a5a50').rect(x + 1, 2, 5, 2, '#a86f5a').rect(x + 1, 11, 8, 5, '#5a3a3c').rect(x + 6, 11, 4, 5, '#9aa4bc').rect(x + 7, 11, 2, 1, '#ffffff').rect(x + 6, 14, 4, 2, '#6a7490').rect(x, 16, 10, 1, '#2a1828'); });
  // de hengel van Joe tegen de muur, met een web aan het haakje
  B.hengel = doe(40, 62, p => { for (let i = 0; i < 54; i++) p.rect(8 + (i * .34 | 0), 58 - i, i < 14 ? 3 : 2, 1, i < 10 ? '#5a3530' : i % 11 === 0 ? '#e0ac74' : '#a86f4a'); p.rect(11, 44, 5, 5, '#6a7490').rect(12, 45, 2, 2, '#c9d0dc'); for (let y = 4; y < 34; y++) p.set(26 + ((y - 4) / 30 * 6 | 0), y, '#d8d4e8'); p.rect(31, 34, 1, 4, '#8a90a6').rect(32, 37, 2, 1, '#8a90a6').rect(34, 35, 1, 2, '#8a90a6');
    for (const [a, b] of [[-7, -5], [0, -8], [7, -5], [8, 2], [4, 7], [-4, 7], [-8, 2]]) for (let i = 0; i < 9; i++) p.set(Math.round(31 + a * i / 8), Math.round(32 + b * i / 8), '#f0ecfa'); for (const r of [3, 6]) for (let i = 0; i < 26; i++) p.set(Math.round(31 + Math.cos(i / 26 * 6.283) * r), Math.round(32 + Math.sin(i / 26 * 6.283) * r), i % 5 ? '#d8d4e8' : '#ffffff'); p.rect(27, 28, 2, 2, '#2a1828'); }, false);
  // het bordje op de pont. De verf is nog nat
  B.bordje = doe(46, 26, p => { p.rect(12, 0, 1, 5, '#c8a070').rect(33, 0, 1, 5, '#c8a070').rect(2, 4, 42, 19, '#6b4038').rect(3, 5, 40, 17, '#f0d8a4').rect(3, 5, 40, 1, '#fff6d8').rect(3, 21, 40, 1, '#c8a070'); for (const [y, l] of [[8, [4, 5, 3, 5]], [13, [6, 7, 5]]]) { let x = 7; for (const w of l) { p.rect(x, y, w, 3, '#3f6f9c'); x += w + 3; } } p.rect(20, 16, 1, 4, '#3f6f9c').rect(31, 16, 1, 2, '#3f6f9c'); });
  // drie zakken voor Teun, los en gestapeld
  B.zak = doe(22, 22, p => { p.schaduwbol(11, 13, 9, 7, ['#9a8470', '#cdb79a', '#ead9bd', '#fbf0d8'].map(D.kleur), 4, .06); p.rect(8, 3, 6, 3, '#ead9bd').rect(8, 6, 6, 1, '#8f5a34').rect(9, 12, 4, 3, '#c98a3c').rect(10, 13, 2, 1, '#ead9bd'); });
  // de kar van Teun met Teun erop, naar links. Wiel in acht standen
  const karren = {}; B.kar = rol => { const n = ((Math.round(rol / (Math.PI / 4) * 8) % 8) + 8) % 8; return karren[n] ||= (() => { const c = D.mk(82, 108), g = c.getContext('2d'); g.translate(82, 0); g.scale(-1, 1); g.drawImage(D.KARRENPAD.kar(false, 0, 3), 0, 0); g.drawImage(D.KARRENPAD.wiel(n / 8 * Math.PI / 4), 10, 47); g.drawImage(D.duwen.slaper(), 4, 18); return c; })(); };
  // draden door de naald: het vakje onderaan, dubbel zo groot
  B.naald = (g, X, Y, q) => { const R = (k, x, y, a, b) => { g.fillStyle = k; g.fillRect(Math.round(X + x), Math.round(Y + y), a, b); }, h = [18, 12, 8][q.n] || 8, y = 34 + q.y; R('#1c0d22', 0, 0, 180, 72); R('#f0b870', 1, 1, 178, 70); R('#a86a40', 2, 2, 176, 68); R('#4a2c40', 4, 4, 172, 64);
    R('#e8ecf8', 118, y - h / 2 - 5, 9, 4); R('#e8ecf8', 118, y - h / 2 - 2, 2, h + 4); R('#b8c0d8', 125, y - h / 2 - 2, 2, h + 4); R('#b8c0d8', 118, y + h / 2 + 1, 9, 3); R('#d0d6e8', 120, y + h / 2 + 4, 5, Math.max(0, 62 - y - h / 2)); R('#2a1828', 120, y - h / 2 - 1, 5, h + 2);
    // haar hand houdt de naald onderaan vast, en die trilt
    const hy = Math.min(60, y + h / 2 + 16); R('#6b3a3c', 116, hy - 1, 46, 14); R('#efc3a4', 117, hy, 46, 12); R('#ffdcc0', 117, hy, 12, 3); R('#7f6fa8', 146, hy - 2, 24, 14);
    const tip = 88 + q.x * 46; for (let x = 10; x < tip; x++) R('#ffe0a0', x, 33 + Math.round(Math.sin(x / 13) * 3 * (1 - x / tip)), 1, 2); R('#e0509c', tip - 4, 31, 6, 6); R('#ff9cc4', tip - 3, 32, 2, 2); };
  D.v6beeld = B;
})();
