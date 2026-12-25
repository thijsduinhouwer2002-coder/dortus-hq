// Dag 3 bij Bol: mandjes met koeken, om in te slikken en neer te zetten. Laden voor 40-spel.js, dan staan ze ook in de buik.
(() => {
  const mandje = (a, b) => doe(16, 14, p => { p.rect(3, 1, 9, 1, '#8f5a34').rect(2, 2, 1, 4, '#8f5a34').rect(12, 2, 1, 4, '#8f5a34'); for (const [x, y] of [[3, 4], [7, 3], [10, 5]]) p.rect(x, y, 4, 3, a).rect(x, y, 3, 1, b); p.rect(1, 7, 14, 1, '#f0cb92'); for (let y = 8; y < 13; y++) for (let x = 1 + (y > 11 ? 1 : 0); x < 15 - (y > 11 ? 1 : 0); x++) p.set(x, y, (x + (y & 1) * 2) % 4 < 2 ? '#c98f5a' : '#a86f4a'); });
  Object.assign(D.SPUL, { w3mand: { naam: 'Mandje koeken', een: 'een mandje koeken', c: mandje('#d8923c', '#f8d080') }, zwartmandje: { naam: 'Mandje, zwart', een: 'een mandje zwarte koeken', c: mandje('#3a2630', '#6a4a50') } });
  // dezelfde koek als in 46-w4.js, daar staat hij er met een vraag voor
  D.SPUL.koek ||= { naam: 'Koek', een: 'een koek', c: doe(14, 10, p => p.rect(3, 1, 8, 8, '#d6923e').rect(2, 2, 10, 6, '#d6923e').rect(3, 1, 7, 2, '#f0bd6a').rect(2, 3, 2, 3, '#f0bd6a').rect(4, 8, 7, 1, '#a8642c').rect(5, 4, 1, 1, '#7d4636').rect(8, 3, 1, 1, '#7d4636').rect(9, 6, 1, 1, '#7d4636').rect(6, 7, 1, 1, '#7d4636')) };
})();
