// Eigen lijnletters, kapitaalhoogte 10. Geen lettertypebestand nodig.
const R = Math.PI / 180;
const b = (cx, cy, rx, ry, van, tot) => {
  const n = Math.max(3, Math.ceil(Math.abs(tot - van) / 15));
  return Array.from({ length: n + 1 }, (_, i) => {
    const a = (van + ((tot - van) * i) / n) * R;
    return [cx + rx * Math.cos(a), cy + ry * Math.sin(a)];
  });
};

// teken: [breedte, ...streken]
const T = {
  A: [7, [[0, 0], [3.5, 10], [7, 0]], [[1.2, 3.4], [5.8, 3.4]]],
  B: [6, [[0, 0], [0, 10], ...b(3.2, 7.6, 2.4, 2.4, 90, -90), [0, 5.2]], [[3.2, 5.2], ...b(3.4, 2.6, 2.6, 2.6, 90, -90), [0, 0]]],
  C: [6.8, b(4, 5, 4, 5, 48, 312)],
  D: [6.8, [[0, 0], [0, 10], ...b(2.2, 5, 4.6, 5, 90, -90), [0, 0]]],
  E: [5.4, [[5.4, 10], [0, 10], [0, 0], [5.4, 0]], [[0, 5.1], [4.6, 5.1]]],
  F: [5.2, [[5.2, 10], [0, 10], [0, 0]], [[0, 5], [4.4, 5]]],
  G: [7.4, [...b(4, 5, 4, 5, 48, 330), [7.4, 4.6], [4.4, 4.6]]],
  H: [6.4, [[0, 0], [0, 10]], [[6.4, 0], [6.4, 10]], [[0, 5], [6.4, 5]]],
  I: [0, [[0, 0], [0, 10]]],
  J: [4.4, [[4.4, 10], ...b(2.2, 2.4, 2.2, 2.4, 0, -160)]],
  K: [6, [[0, 0], [0, 10]], [[6, 10], [0, 3.9]], [[2.3, 6.2], [6, 0]]],
  L: [5, [[0, 10], [0, 0], [5, 0]]],
  M: [8, [[0, 0], [0, 10], [4, 3.6], [8, 10], [8, 0]]],
  N: [6.6, [[0, 0], [0, 10], [6.6, 0], [6.6, 10]]],
  O: [8, b(4, 5, 4, 5, 0, 360)],
  P: [5.8, [[0, 0], [0, 10], ...b(3.1, 7.2, 2.7, 2.8, 90, -90), [0, 4.4]]],
  Q: [8, b(4, 5, 4, 5, 0, 360), [[4.8, 2.6], [7.8, -0.6]]],
  R: [6, [[0, 0], [0, 10], ...b(3.1, 7.2, 2.7, 2.8, 90, -90), [0, 4.4]], [[2.9, 4.4], [6, 0]]],
  S: [5.8, [...b(2.9, 7.5, 2.7, 2.5, 35, 270), ...b(2.9, 2.5, 2.9, 2.5, 90, -145)]],
  T: [6.4, [[0, 10], [6.4, 10]], [[3.2, 10], [3.2, 0]]],
  U: [6.4, [[0, 10], ...b(3.2, 3.2, 3.2, 3.2, 180, 360), [6.4, 10]]],
  V: [6.8, [[0, 10], [3.4, 0], [6.8, 10]]],
  W: [9.6, [[0, 10], [2.4, 0], [4.8, 7.6], [7.2, 0], [9.6, 10]]],
  X: [6.4, [[0, 0], [6.4, 10]], [[0, 10], [6.4, 0]]],
  Y: [6.4, [[0, 10], [3.2, 4.8], [6.4, 10]], [[3.2, 4.8], [3.2, 0]]],
  Z: [6, [[0, 10], [6, 10], [0, 0], [6, 0]]],
  0: [6.4, b(3.2, 5, 3.2, 5, 0, 360)],
  1: [2.6, [[0, 7.8], [2.6, 10], [2.6, 0]]],
  2: [5.8, [...b(2.9, 7.1, 2.8, 2.9, 160, -35), [0, 0], [5.8, 0]]],
  3: [5.6, [...b(2.7, 7.6, 2.4, 2.4, 145, -90), ...b(2.7, 2.6, 2.8, 2.6, 90, -145)]],
  4: [6.2, [[4.6, 0], [4.6, 10], [0, 3], [6.2, 3]]],
  5: [5.6, [[5, 10], [0.7, 10], [0.3, 5.4], ...b(2.7, 3.2, 2.9, 3.2, 115, -145)]],
  6: [6, b(3, 3.1, 3, 3.1, 0, 360), [[4.8, 10], [0.35, 4.6]]],
  7: [5.6, [[0, 10], [5.6, 10], [1.8, 0]]],
  8: [5.8, b(2.9, 7.6, 2.4, 2.4, 0, 360), b(2.9, 2.6, 2.9, 2.6, 0, 360)],
  9: [6, b(3, 6.9, 3, 3.1, 0, 360), [[5.65, 5.4], [1.2, 0]]],
  ' ': [2.6],
  '-': [3.2, [[0, 4.8], [3.2, 4.8]]],
  '.': [0, [[0, 0], [0, 0.01]]],
  '!': [0, [[0, 10], [0, 3.6]], [[0, 0], [0, 0.01]]],
  "'": [0, [[0, 10], [0, 7.6]]],
  '+': [5, [[0, 4.8], [5, 4.8]], [[2.5, 7.3], [2.5, 2.3]]],
  '♥': [8, [...b(2.1, 7, 2.1, 2.1, 0, 205), [4, 1], ...b(5.9, 7, 2.1, 2.1, -25, 180)]],
  Ø: [8, b(4, 5, 4, 5, 0, 360), [[0.8, -0.4], [7.2, 10.4]]],
  Ł: [5, [[0, 10], [0, 0], [5, 0]], [[-1.3, 3.9], [2.4, 6.3]]],
  ẞ: [5.8, [[0, 0], [0, 7.4], ...b(2.6, 7.4, 2.6, 2.6, 180, -60), [2.6, 5.4], ...b(2.8, 2.7, 3, 2.7, 80, -130)]],
};
const DAK = 11.6;
const ACCENT = {
  '\u0301': (x) => [[[x - 0.6, DAK], [x + 1, DAK + 1.7]]],
  '\u0300': (x) => [[[x + 0.6, DAK], [x - 1, DAK + 1.7]]],
  '\u0302': (x) => [[[x - 1.6, DAK], [x, DAK + 1.6], [x + 1.6, DAK]]],
  '\u030c': (x) => [[[x - 1.6, DAK + 1.6], [x, DAK], [x + 1.6, DAK + 1.6]]],
  '\u0308': (x) => [[[x - 1.5, DAK + 0.6], [x - 1.5, DAK + 0.61]], [[x + 1.5, DAK + 0.6], [x + 1.5, DAK + 0.61]]],
  '\u0307': (x) => [[[x, DAK + 0.6], [x, DAK + 0.61]]],
  '\u0303': (x) => [[[x - 1.9, DAK + 0.2], [x - 0.8, DAK + 1.2], [x + 0.8, DAK + 0.2], [x + 1.9, DAK + 1.2]]],
  '\u030a': (x) => [b(x, DAK + 0.9, 1.1, 1.1, 0, 360)],
  '\u0306': (x) => [b(x, DAK + 1.4, 1.6, 1.4, 180, 360)],
  '\u0327': (x) => [[[x, 0], [x + 0.5, -1.5], [x - 0.8, -2.2]]],
  '\u0328': (x) => [[[x + 1.4, 0], [x + 0.9, -1.4], [x + 2.2, -1.9]]],
};
const TUSSEN = 3.3; // ruimte tussen hartlijnen van letters

/** Tekens die een telefoon of tekstverwerker er zelf van maakt, terug naar wat wij kunnen maken.
 *  Harten van elke soort worden het gewone hart, kromme apostrofs en streepjes de rechte, vreemde spaties een gewone. */
export function schoneNaam(naam) {
  return String(naam ?? '')
    .replace(/[\u2764\u2661\u2665\u2763\u{1F493}-\u{1F49F}\u{1F5A4}\u{1F90D}\u{1F90E}\u{1F9E1}\u{1FA75}-\u{1FA77}]/gu, '♥')
    .replace(/[\u2018\u2019\u201A\u201B\u02BB\u02BC\u02B9\u2032\uFF07\u0060\u00B4]/g, "'")
    .replace(/[\u2010-\u2015\u2212\u00AD\uFE58\uFE63\uFF0D]/g, '-')
    .replace(/\u2026/g, '...')
    .replace(/[\uFE00-\uFE0F\u200B-\u200F\u202A-\u202E\u2060-\u2064\u2066-\u2069\uFEFF]/g, '') // onzichtbare tekens achter een hartje
    .replace(/\s+/g, ' ').trim();
}

/** Naam naar streken. Weigert tekens die we niet kennen, in plaats van ze stil te vervangen. */
export function naamStreken(naam) {
  const tekst = schoneNaam(naam).replace(/ß/g, 'ẞ').toUpperCase().normalize('NFD');
  const streken = [];
  let x = 0, vorige = null, onder = 0, boven = 10;
  for (const t of tekst) {
    if (ACCENT[t]) {
      if (!vorige) throw new Error('De naam begint met een los accent.');
      streken.push(...ACCENT[t](vorige.x + vorige.w / 2));
      if (t === '\u0327' || t === '\u0328') onder = -2.2; else boven = 13.4;
      continue;
    }
    const g = T[t];
    if (!g) throw new Error(`Het teken "${t}" kan nog niet in de greep. Kies letters uit het gewone alfabet, cijfers, spatie, - . ! ' + of ♥.`);
    if (vorige) x += TUSSEN;
    streken.push(...g.slice(1).map((s) => s.map(([a, c]) => [a + x, c])));
    vorige = { x, w: g[0] };
    x += g[0];
  }
  return { streken, breedte: x, onder, boven };
}

export function afstandTotStreken(streken, x, y) {
  let m = Infinity;
  for (const s of streken) {
    for (let i = 0; i + 1 < s.length; i++) {
      const ax = s[i][0], ay = s[i][1], vx = s[i + 1][0] - ax, vy = s[i + 1][1] - ay;
      const l = vx * vx + vy * vy;
      let t = l ? ((x - ax) * vx + (y - ay) * vy) / l : 0;
      t = t < 0 ? 0 : t > 1 ? 1 : t;
      const dx = x - ax - t * vx, dy = y - ay - t * vy, d = dx * dx + dy * dy;
      if (d < m) m = d;
    }
  }
  return Math.sqrt(m);
}
