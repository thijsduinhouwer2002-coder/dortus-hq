// Dag 3, vrij: de tekeningen en de oude wagenschuur van binnen. Wat er wanneer te zien is, staat in 48-v3-dag.js.
// D.v3beeld = { weegschaal(stand, kantel), hek(dicht), bord(hoek, touw), hokslot, hoktouw, deur, lijn, kist, kar, kaas, blik, open, vaan(klein), groot, VAK }
(() => {
  if (!D.GESPREK.vrij3) return;
  const INKT = '#2a1a34', ST = '#8a8fa8', SL = '#c8d0dc', SD = '#565a70', H1 = '#c08a58', H2 = '#e0ac74', H3 = '#8f5a42', H4 = '#5a3530', B = {};
  const kaas = (p, x, y) => p.rect(x, y + 1, 7, 4, '#f7ecd0').rect(x + 1, y, 5, 1, '#fffaf0').rect(x, y + 4, 7, 1, '#cdb890').rect(x + 5, y + 1, 2, 3, '#e6d3a8');
  B.kaas = doe(9, 7, p => kaas(p, 1, 1));
  // op het dak ligt een grotere punt, anders zie je hem niet
  B.kaasdak = doe(17, 13, p => { for (let x = 0; x < 17; x++) { const h = Math.round(x * .45); p.rect(x, 8 - h - (h > 6 ? 0 : 0), 1, 5 + h, INKT); } for (let x = 2; x < 16; x++) { const h = Math.round(x * .45); p.rect(x, 9 - h, 1, Math.max(1, h - 1), '#fffaf0').rect(x, 8, 1, 3, '#f2dc9c').rect(x, 11, 1, 1, '#cfae68'); } p.rect(5, 9, 2, 1, '#cfae68').rect(11, 9, 3, 2, '#cfae68').rect(12, 5, 2, 1, '#e6d3a8'); });

  // ---- de weegschaal van Dot: links wat ze weegt, rechts het gewicht. stand: 'heel', 'aardappel' of 'zak'. kantel: -4 tot 4, plus is rechts omlaag
  const schaal = {}; B.weegschaal = (stand, k = 0) => schaal[stand + k] ||= doe(48, 40, p => {
    p.rect(13, 34, 22, 4, H3).rect(13, 34, 22, 1, H2).rect(23, 9, 3, 26, SD).rect(23, 9, 1, 26, ST).rect(22, 6, 5, 4, '#e8b84a').rect(22, 6, 5, 1, '#fff0a8');
    for (let i = -17; i <= 17; i++) p.rect(24 + i, 10 + Math.round(i / 17 * k), 1, 2, i & 3 ? SL : ST);
    for (const s of [-1, 1]) { const X = 24 + s * 17, Y = 12 + s * k; for (let i = 0; i < 12; i++) { p.set(X - (i / 2 | 0), Y + i, SD); p.set(X + (i / 2 | 0), Y + i, SD); } p.rect(X - 7, Y + 12, 15, 2, '#e8b84a').rect(X - 5, Y + 14, 11, 1, '#b07a2c').rect(X - 7, Y + 12, 15, 1, '#fff0a8');
      if (s < 0) { if (stand === 'zak') p.rect(X - 5, Y + 2, 11, 10, '#e8d8bc').rect(X - 5, Y + 2, 2, 10, '#fffaf0').rect(X + 4, Y + 3, 2, 9, '#c4a47c').rect(X - 2, Y, 5, 3, '#c8505c'); else p.rect(X - 4, Y + 7, 9, 5, '#d08a5c').rect(X - 4, Y + 7, 9, 1, '#f0bd8a'); }
      else if (stand === 'heel') p.rect(X - 4, Y + 4, 9, 8, '#3a3850').rect(X - 4, Y + 4, 2, 8, '#6c6e86').rect(X - 1, Y + 1, 3, 3, SD).rect(X - 1, Y + 6, 3, 1, SL).rect(X - 1, Y + 6, 1, 2, SL).rect(X - 1, Y + 8, 3, 1, SL).rect(X + 1, Y + 9, 1, 1, SL).rect(X - 1, Y + 10, 3, 1, SL);
      else if (stand === 'aardappel') { p.rect(X - 6, Y + 8, 6, 4, '#b98a5c').rect(X - 5, Y + 7, 4, 1, '#d8b07c').rect(X + 1, Y + 8, 6, 4, '#a87a4c').rect(X + 2, Y + 7, 4, 1, '#d8b07c').rect(X - 3, Y + 4, 6, 4, '#c4966a').rect(X - 2, Y + 3, 4, 1, '#e2bc8c'); } } if (stand === 'aardappel') kaas(p, 32, 33); });

  // ---- het hekje van het kerkhof, open op dag 1 en 2, op dag 3 dicht met klimop
  B.hekopen = doe(12, 24, p => { p.rect(1, 2, 3, 20, H3).rect(1, 2, 1, 20, H2); for (const y of [6, 14]) p.rect(3, y, 8, 3, H1).rect(3, y, 8, 1, H2); p.rect(9, 4, 2, 16, H3).rect(9, 10, 3, 3, SL); });
  B.hekdicht = doe(40, 26, p => { for (const y of [8, 16]) p.rect(3, y, 34, 3, H1).rect(3, y, 34, 1, H2).rect(3, y + 2, 34, 1, H3); for (let i = 0; i < 5; i++) p.rect(5 + i * 7, 4, 3, 19, H3).rect(5 + i * 7, 4, 1, 19, H2); for (let i = 0; i < 46; i++) { const t = i / 46, x = 30 + Math.sin(i * 1.3) * 5 * (1 - t * .3), y = 24 - t * 22, k = D.hash(i, 1, 61); p.rect(x, y, 3, 2, k > .6 ? '#8ace6a' : k > .3 ? '#4f9a50' : '#2a5f48'); } p.rect(35, 2, 4, 22, H3).rect(35, 2, 1, 22, H2); kaas(p, 33, 0); });

  // ---- het uithangbord van Truus aan een paal. hoek 0 is recht, 7 hangt zo ver door als het kan. touw: vastgebonden met touw
  const borden = {}; B.bord = (hoek, touw, metkaas) => borden[[hoek, touw, metkaas]] ||= doe(40, 50, p => {
    p.rect(3, 4, 4, 44, H4).rect(3, 4, 2, 44, H3).rect(3, 4, 1, 44, H2).rect(1, 2, 8, 3, H3).rect(1, 2, 8, 1, H2).rect(6, 8, 30, 3, H4).rect(6, 8, 30, 1, H2); for (let i = 0; i < 7; i++) p.rect(6 + i, 17 - i, 2, 2, H3);
    const x0 = 11, b = 23, y0 = 18, dy = x => Math.round((x - x0) / b * hoek), kleur = touw ? '#f0d8a0' : ST; for (let y = 11; y < y0; y += touw ? 1 : 2) { p.rect(x0 + 2, y, 2, 1, ST); if (y < y0 + dy(x0 + b - 3) && (!hoek || y < 14)) p.rect(x0 + b - 3, y, 2, 1, kleur); } if (touw) p.rect(x0 + b - 5, y0 - 2, 6, 2, '#f0d8a0').rect(x0 + b - 5, 7, 6, 2, '#f0d8a0');
    for (let x = x0; x < x0 + b; x++) for (let y = 0; y < 16; y++) { const r = Math.min(x - x0, x0 + b - 1 - x, y, 15 - y); p.set(x, y0 + y + dy(x), r === 0 ? INKT : y === 1 ? '#e8c890' : D.hash(x >> 2, y, 7) > .7 ? '#b08a5c' : '#c4a070'); }
    ['..ssssss...', '..dddddds..', '..dddddd...', '.....b.....', '.....b.....', '.....b.....', '.....b.....'].forEach((l, j) => [...l].forEach((k, i) => { const X = x0 + 6 + i; if (k !== '.') p.set(X, y0 + 4 + j + dy(X), { s: '#a3abb5', d: '#5d6480', b: '#6b4038' }[k]); })); if (metkaas) kaas(p, 30, 3); });

  // ---- het hangslot aan het hok, en het touw dat er op dag 3 omheen zit
  B.hokslot = doe(9, 11, p => p.rect(2, 1, 5, 1, SL).rect(1, 2, 1, 4, SL).rect(7, 2, 1, 4, ST).rect(1, 5, 7, 5, '#e8b84a').rect(1, 5, 7, 1, '#fff0a8').rect(1, 9, 7, 1, '#a86a20').rect(4, 7, 1, 2, INKT));
  B.hoktouw = doe(20, 16, p => { for (let i = 0; i < 4; i++) p.rect(2, 3 + i * 3, 15, 2, i & 1 ? '#d8b878' : '#f0d8a0').rect(2, 4 + i * 3, 15, 1, '#b98a5c'); p.rect(8, 1, 3, 14, '#f0d8a0').rect(6, 7, 7, 3, '#b98a5c').rect(7, 7, 5, 2, '#fff0c8'); });

  // ---- de deur van je hol: in het gras, en later tegen de muur. Planken, een klein rond raampje, een scharnier
  const deur = (p, x, y, b, h) => { p.rect(x, y, b, h, INKT); for (let i = 1; i < b - 1; i++) p.rect(x + i, y + 1, 1, h - 2, i % 7 === 0 ? H4 : i % 7 === 1 ? '#d89c64' : D.hash(i, 3, 12) > .5 ? '#b0764e' : '#a86a44'); };
  B.deurplat = doe(50, 24, p => { deur(p, 2, 4, 46, 17); p.rect(2, 21, 46, 1, 'rgba(0,0,0,0)').rect(8, 5, 3, 15, SD).rect(8, 5, 1, 15, SL).rect(38, 5, 3, 15, '#8f5a42').rect(20, 8, 9, 8, INKT).rect(21, 9, 7, 6, '#ffd772').rect(5, 6, 5, 3, ST); kaas(p, 40, 13); });
  B.deurstaat = doe(24, 36, p => { deur(p, 3, 2, 18, 32); p.rect(8, 7, 8, 7, INKT).rect(9, 8, 6, 5, '#ffd772').rect(3, 26, 7, 3, ST).rect(3, 26, 7, 1, SL).rect(17, 18, 2, 3, '#e8b84a'); });
  // de deken aan de lijn
  const lijn = vol => doe(58, 40, p => { for (const x of [3, 52]) p.rect(x, 3, 3, 35, H3).rect(x, 3, 1, 35, H2); for (let x = 5; x < 53; x++) p.set(x, 7 + Math.round(Math.sin((x - 5) / 48 * Math.PI) * 2), '#f0d8a0'); if (!vol) return; for (let x = 12; x < 46; x++) for (let y = 9; y < 32; y++) { const s = (x - 12) / 8 | 0, r = (y - 9) / 6 | 0; if (y > 30 && (x & 3) === 0) continue; p.set(x, y, x === 12 || x === 45 || y === 31 ? '#3a1e4e' : (s + r) % 3 === 0 ? '#eadcb8' : (s + r) % 3 === 1 ? '#c8505c' : '#96384e'); } for (const x of [16, 40]) p.rect(x, 7, 2, 4, '#fff0c0'); for (let y = 24; y < 31; y++) for (let x = 38; x < 45; x++) if (x + y > 65) p.set(x, y, '#5a2a4c'); }); B.lijn = lijn(1); B.lijnleeg = lijn(0);
  // de deur weer op zijn plek: hij vult het zwarte gat, met het rondje erin en twee scharnieren
  B.deurdicht = doe(24, 28, p => { for (let y = 0; y < 28; y++) { const h = y < 11 ? Math.round(Math.sqrt(1 - ((11 - y) / 11.5) ** 2) * 12) : 12; for (let x = 12 - h; x < 12 + h; x++) { const rand = x === 12 - h || x === 11 + h || y === 0; p.set(x, y, rand ? INKT : x % 6 === 0 ? H4 : x % 6 === 1 ? '#d89c64' : D.hash(x, 3, 12) > .5 ? '#b0764e' : '#a86a44'); } } p.rect(8, 6, 8, 7, INKT).rect(9, 7, 6, 5, '#ffd772').rect(1, 15, 8, 3, ST).rect(1, 15, 8, 1, SL).rect(1, 22, 8, 3, ST).rect(1, 22, 8, 1, SL).rect(18, 17, 2, 3, '#e8b84a'); });
  // de kist van Prul met het bordje, en zijn kruiwagen met twee wielen
  B.kist = doe(34, 34, p => { p.rect(4, 17, 26, 15, H4).rect(5, 18, 24, 12, '#a86f4a').rect(5, 18, 24, 1, H2).rect(5, 23, 24, 1, H3).rect(7, 14, 20, 4, '#3a2230').rect(14, 9, 2, 7, SL).rect(13, 6, 4, 4, SL).rect(14, 7, 2, 2, ST).rect(20, 1, 12, 10, INKT).rect(21, 2, 10, 8, '#f7ecd4').rect(22, 4, 8, 1, '#7a4a5c').rect(22, 6, 6, 1, '#7a4a5c').rect(22, 8, 7, 1, '#7a4a5c').rect(25, 11, 2, 6, H3); });
  B.kar = doe(46, 28, p => { p.rect(8, 8, 26, 9, '#6a4c8c').rect(8, 8, 26, 2, '#a884c8').rect(10, 17, 22, 2, '#3c2850').rect(33, 10, 11, 2, H1).rect(33, 10, 11, 1, H2).rect(33, 15, 2, 9, H3); for (const x of [6, 21]) for (let a = 0; a < 36; a++) for (const [r, k] of [[5, '#4a2c2e'], [4, H1]]) p.set(x + 6 + Math.round(Math.cos(a / 5.73) * r), 21 + Math.round(Math.sin(a / 5.73) * r), k); p.rect(12, 20, 1, 3, INKT).rect(27, 20, 1, 3, INKT).rect(17, 10, 8, 5, '#e8b84a').rect(19, 11, 4, 3, '#6a4c8c'); });
  B.blik = doe(16, 12, p => { p.rect(2, 3, 11, 8, SD).rect(2, 3, 3, 8, SL).rect(2, 3, 11, 1, SL).rect(3, 4, 9, 1, INKT); for (let i = 0; i < 4; i++) p.rect(4 + i * 2, 1 + (i & 1), 1, 3, ST); });
  // over de deuren van de wagenschuur heen: de balk ligt ernaast en een deur staat op een kier
  B.open = doe(66, 40, p => { p.rect(9, 13, 46, 7, '#8f6a4e'); for (let i = 0; i < 46; i++) if (i % 6 === 0) p.rect(9 + i, 13, 1, 7, H4); p.rect(32, 1, 13, 31, '#1a0e1c').rect(33, 5, 8, 27, '#4a2c30').rect(35, 14, 4, 18, '#8a5a34').rect(36, 20, 2, 12, '#d89040').rect(45, 0, 3, 33, H4).rect(45, 0, 1, 33, H2).rect(31, 0, 1, 33, H4); for (let i = 0; i < 30; i++) p.rect(4 + (i / 5 | 0), 5 + i, 3, 1, i & 1 ? H2 : H1).rect(3 + (i / 5 | 0), 5 + i, 1, 1, H4); });

  // ---- de windvaan: een haan die op een laars lijkt, kijkt naar links. Vijf stukken horen er niet bij
  const VAK = { schakel: [28, 12, 17, 15], hangslot: [21, 34, 18, 23], scharnier: [48, 42, 27, 18], klink: [66, 78, 28, 15], gewicht: [118, 91, 23, 26] }; B.VAK = VAK;
  B.groot = doe(152, 128, p => {
    const ij = ['#3c4058', '#4b5068', '#5c627c', '#6e7590'], blik = (x, y, b, h, s, t = 0) => { for (let j = 0; j < h; j++) for (let i = 0; i < b; i++) { const r = Math.min(i, j, b - 1 - i, h - 1 - j); p.set(x + i + Math.round(j * t), y + j, r === 0 ? '#262038' : ij[Math.max(0, Math.min(3, (D.hash((x + i) >> 2, (y + j) >> 1, s) * 2.2 + (j < h * .35 ? 1.4 : .3)) | 0))]); } for (const [a, c] of [[3, 3], [b - 4, 3], [3, h - 4], [b - 4, h - 4]]) p.rect(x + a + Math.round(c * t), y + c, 2, 2, '#a3abb5'); };
    // de paal en de pijl
    p.rect(74, 70, 6, 54, '#262038').rect(75, 70, 3, 54, '#6e7590').rect(75, 70, 1, 54, '#a3abb5').rect(56, 120, 42, 6, H4).rect(56, 120, 42, 2, H2); p.rect(18, 97, 104, 5, '#262038').rect(18, 98, 104, 2, '#8a8fa8'); for (let i = 0; i < 12; i++) p.rect(8 + i, 99 - i, 1, i * 2 + 1, '#6e7590');
    // staart van lepels en vorken, de voet van de laars
    for (const [x, y, q] of [[116, 22, -1], [122, 32, 0], [120, 44, 1]]) { p.rect(100, y + 8, x - 96, 4, '#262038').rect(100, y + 9, x - 97, 2, '#8a8fa8').rect(x, y + 4 + q, 14, 11, '#262038').rect(x + 1, y + 5 + q, 12, 9, '#8a8fa8').rect(x + 2, y + 6 + q, 6, 3, '#c8d0dc'); }
    blik(38, 40, 70, 36, 3); blik(36, 12, 30, 34, 5); blik(56, 62, 50, 14, 8); // lijf en hals: een laars
    p.rect(36, 4, 5, 9, '#a8434a').rect(43, 1, 5, 12, '#c8505c').rect(50, 3, 5, 10, '#a8434a').rect(57, 6, 5, 7, '#c8505c'); for (let i = 0; i < 12; i++) p.rect(24 + i, 24 + (11 - i) / 2, 1, i / 1.3 + 2, i < 2 ? '#262038' : '#e8b84a'); // kam en snavel
    // oog: de schakel van de ketting
    p.rect(31, 14, 13, 11, '#262038').rect(32, 15, 11, 9, '#eef4f8').rect(33, 16, 9, 7, '#a3abb5').rect(35, 18, 5, 3, '#262038').rect(32, 15, 11, 1, '#ffffff');
    // kinlel: het hangslot
    p.rect(26, 36, 9, 2, '#eef4f8').rect(25, 37, 2, 7, '#eef4f8').rect(33, 37, 2, 7, '#a3abb5').rect(23, 43, 14, 12, '#7c4a14').rect(24, 44, 12, 10, '#e8b84a').rect(24, 44, 12, 2, '#fff0a8').rect(29, 47, 2, 5, INKT);
    // vleugel: jouw scharnier
    for (const s of [0, 1]) p.rect(50 + s * 13, 45, 10, 12, '#4a2814').rect(51 + s * 13, 46, 8, 10, '#c8763c').rect(51 + s * 13, 46, 8, 2, '#f0a868').rect(54 + s * 13, 49, 2, 2, '#4a2814').rect(54 + s * 13, 53, 2, 2, '#4a2814'); p.rect(60, 44, 3, 14, '#f0a868').rect(62, 44, 1, 14, '#8a4a20');
    // poot: de klink van het hek
    p.rect(68, 81, 24, 5, '#3a2418').rect(69, 82, 22, 2, '#b06a48').rect(69, 82, 22, 1, '#e09a70').rect(86, 80, 5, 11, '#3a2418').rect(87, 81, 3, 9, '#b06a48').rect(69, 79, 5, 9, '#3a2418').rect(70, 80, 3, 7, '#e09a70');
    // tegenwicht: het gewicht van Dot
    p.rect(126, 93, 7, 4, '#262038').rect(121, 97, 17, 18, '#191426').rect(122, 98, 15, 16, '#3a3850').rect(122, 98, 3, 16, '#6c6e86').rect(127, 101, 6, 2, '#eef4f8').rect(127, 101, 2, 5, '#eef4f8').rect(127, 105, 6, 2, '#eef4f8').rect(131, 106, 2, 4, '#eef4f8').rect(127, 110, 6, 2, '#eef4f8'); });
  // klein, voor in de schuur en later bij de smidse. scheef: er is een stuk uit
  const klein = {}; B.vaan = scheef => klein[!!scheef] ||= doe(48, 50, p => { const q = scheef ? .28 : 0, z = (x, y, b, h, k) => { for (let i = 0; i < b; i++) p.rect(x + i, y + Math.round((x + i - 22) * q), 1, h, k); }; p.rect(21, 24, 3, 24, SD).rect(21, 24, 1, 24, SL).rect(12, 46, 20, 3, H3).rect(12, 46, 20, 1, H2); z(5, 34, 34, 2, ST); z(36, 32, 6, 7, '#3a3850');
    z(10, 14, 24, 12, INKT); z(11, 15, 22, 10, SD); z(9, 4, 11, 12, INKT); z(10, 5, 9, 11, '#6e7590'); z(10, 1, 2, 4, '#c8505c'); z(13, 0, 2, 5, '#a8434a'); z(16, 1, 2, 4, '#c8505c'); z(5, 9, 5, 3, '#e8b84a'); z(11, 7, 3, 2, '#eef4f8'); z(8, 14, 4, 5, '#e8b84a'); if (!scheef) z(16, 17, 8, 4, '#c8763c'); z(33, 9, 9, 3, ST); z(33, 14, 11, 3, SL); });

  // twee stapels kratten, samen net breed genoeg om hem te verbergen
  B.stapel = i => { const c = D.mk(34, 66), g = c.getContext('2d'), k = [0, 1, 2].map(v => D.T.krat(v)); for (const [v, x, y] of i ? [[1, 0, 48], [2, 16, 48], [0, 1, 32], [1, 17, 33], [2, 0, 16], [0, 16, 17], [1, 5, 1]] : [[2, 0, 48], [0, 16, 48], [1, 0, 32], [2, 15, 32], [0, 1, 17], [1, 16, 16], [2, 11, 0]]) g.drawImage(k[v], x, y); return c; };

  // ---- de oude wagenschuur van binnen. Planken, stro, een lantaarn, en kratten voor iets wat achterin staat
  const W = 640, H = 360, X0 = 206, Y0 = 156, BR = 228, HO = 104, M = 54, R = D.hash; let kamer = null;
  B.plek = { VAAN: { x: X0 + 138, y: Y0 + 22, hoog: 46, kamer: 'wagenschuur' }, KRAT: [[X0 + 122, Y0 + 32], [X0 + 155, Y0 + 32]], IVO: [X0 + 78, Y0 + 52], x0: X0, y0: Y0 };
  const maak = () => { const p = new D.Doek(W, H), dingen = [], bots = [], K = D.kleur, stand = D.v3stand || (() => ({}));
    p.rect(0, 0, W, H, '#140a18').rect(X0 - 6, Y0 - M - 6, BR + 12, HO + M + 12, '#2a1420').rect(X0 - 4, Y0 - M - 4, BR + 8, HO + M + 8, '#54373a').rect(X0 - 4, Y0 - M - 4, BR + 8, 1, '#8f6a4e');
    for (let y = 0; y < HO; y++) for (let x = 0; x < BR; x++) { const n = D.noise(x / 22, y / 12, 5), s = R(x >> 2, y, 6); let c = K(n > .6 ? '#a8805c' : n > .4 ? '#96704f' : '#866246'); if (s > .93) c = K('#e2b860'); else if (s > .9) c = K('#6e4e3a'); if (y < 7) c = D.mix(c, [40, 18, 36], .4 - y * .05); p.set(X0 + x, Y0 + y, c); }
    for (let y = 0; y < M; y++) for (let x = 0; x < BR; x++) { const u = x % 13, n = x / 13 | 0; p.set(X0 + x, Y0 - M + y, u === 0 ? '#4a3034' : u === 1 ? '#a87c5a' : R(n, y >> 2, 9) > .82 ? '#74503e' : R(n, 1, 8) > .5 ? '#8a6248' : '#7e583f'); } for (const y of [10, 40]) p.rect(X0, Y0 - M + y, BR, 5, '#6b4838').rect(X0, Y0 - M + y, BR, 1, '#b8906a').rect(X0, Y0 - M + y + 4, BR, 1, '#3f2430');
    for (let i = 0; i < 5; i++) { const x = X0 + 26 + i * 44; p.rect(x, Y0 - M + 16, 1, 24, '#f8e0a0').rect(x + 1, Y0 - M + 18, 1, 18, '#c89c60'); for (let j = 0; j < 40; j++) { const X = x + j * .5, Y = Y0 + 4 + j, c = p.get(X | 0, Y | 0); if (c) { p.set(X, Y, D.mix(c, [255, 226, 160], .34)); p.set(X + 1, Y, D.mix(c, [255, 226, 160], .2)); } } } // zon door de kieren
    const dx = X0 + 60, dy = Y0 + HO; p.rect(dx - 20, dy, 40, 6, '#2a1420').rect(dx - 17, dy, 34, 5, '#fff0c0'); for (let j = 0; j < 22; j++) for (let i = -14 + (j >> 1); i < 14 - (j >> 1); i++) { const c = p.get(dx + i, dy - 1 - j); if (c) p.set(dx + i, dy - 1 - j, D.mix(c, [255, 232, 170], .4 - j * .016)); }
    for (let i = 0; i < 70; i++) p.rect(X0 + 8 + R(i, 1, 21) * (BR - 20), Y0 + 10 + R(i, 2, 21) * (HO - 16), 4, 1, i & 1 ? '#e2b860' : '#c89c50');
    const zet = (c, x, y, b, als, voet) => { const f = typeof c === 'function', e = f ? c() : c, d = { x: x - (e.width >> 1), y: y - e.height + 2, voet: voet ?? y, huis: 1 }; if (f) Object.defineProperty(d, 'c', { get: c, enumerable: true }); else d.c = c; if (als) Object.defineProperty(d, 'weg', { get: () => !als(), set: () => {}, enumerable: true }); dingen.push(d); if (b) bots.push([x - b[0] / 2, y - b[1], b[0], b[1], als]); return d; };
    zet(D.T.ton(), X0 + 16, Y0 + 16, [16, 10]); zet(D.T.krat(0), X0 + 212, Y0 + 14, [18, 10]); zet(D.T.krat(2), X0 + 208, Y0 + 78, [18, 10]); zet(D.T.ton(), X0 + 18, Y0 + 88, [16, 10]);
    zet(doe(44, 44, q => { for (let a = 0; a < 200; a++) for (const [r, k] of [[20, INKT], [19, H3], [18, H1], [17, H2], [16, H4]]) q.set(22 + Math.round(Math.cos(a / 31.8) * r), 22 + Math.round(Math.sin(a / 31.8) * r), k); for (let i = -16; i < 17; i++) { q.rect(22 + i, 21, 1, 2, H1).rect(21, 22 + i, 2, 1, H1).rect(22 + (i * .7 | 0), 22 + (i * .7 | 0), 1, 1, H3).rect(22 + (i * .7 | 0), 22 - (i * .7 | 0), 1, 1, H3); } q.rect(19, 19, 7, 7, H4).rect(20, 20, 4, 4, H2); }), X0 + 186, Y0 + 8, [34, 8]);
    zet(doe(50, 26, q => { q.rect(2, 8, 46, 6, H3).rect(2, 8, 46, 1, H2).rect(4, 14, 4, 11, H4).rect(42, 14, 4, 11, H4).rect(6, 5, 12, 2, SL).rect(16, 3, 4, 6, SD).rect(26, 5, 5, 3, '#c8505c').rect(34, 6, 8, 1, ST).rect(34, 4, 1, 4, ST).rect(22, 6, 2, 2, '#e8b84a'); }), X0 + 68, Y0 + 16, [46, 12]); // werkbank met gereedschap
    zet(doe(12, 18, q => q.rect(3, 6, 7, 10, SD).rect(4, 7, 5, 8, '#ffc860').rect(5, 9, 3, 5, '#fff6cf').rect(4, 4, 5, 2, SD).rect(5, 1, 3, 1, SL).rect(4, 2, 1, 2, SL).rect(8, 2, 1, 2, SL)), X0 + 86, Y0 + 6, null, null, Y0 + 17);
    zet(() => B.vaan(stand().scheef), X0 + 138, Y0 + 16, [30, 8], () => !stand().weg);
    B.plek.KRAT.forEach(([x, y], i) => { const uit = i ? 46 : -36, d = zet(B.stapel(i), x, y, [30, 11]), bx = d.x, b = bots.at(-1), bx0 = b[0]; Object.defineProperty(d, 'x', { get: () => Math.round(bx + uit * (stand().krat?.[i] || 0)), set: () => {}, enumerable: true }); Object.defineProperty(b, 0, { get: () => bx0 + uit * (stand().krat?.[i] || 0) }); });
    const g = p.klaar(); dingen.sort((a, b) => a.voet - b.voet); const q = g.getContext('2d'); q.fillStyle = 'rgba(30,14,40,.34)'; dingen.forEach(d => { if (d.voet > 60 && d.c.width > 13 && d.voet < 260) { q.beginPath(); q.ellipse(d.x + d.c.width / 2 + 2, Math.min(d.voet, Y0 + HO), d.c.width * .46, 4, 0, 0, 7); q.fill(); } });
    return kamer = { id: 'wagenschuur', W, H, grond: g, schoon: g, dingen, bots, ogen: [], stof: [X0, Y0 - 40, BR, HO + 30], x0: X0, y0: Y0, deur: { x: dx, y: dy - 4 }, licht: [186, 160, 158], straal: D.mk(320, 180), gloed: D.mk(W, H), lampen: [{ x: X0 + 86, y: Y0 - 2, r: 74, flik: 1, gloed: 18 }, { x: dx, y: dy - 8, r: 46, gloed: 0 }],
      vast: (x, y) => x < X0 + 8 || x > X0 + BR - 8 || y < Y0 + 8 || y > Y0 + HO - 2 || bots.some(b => (!b[4] || b[4]()) && x > b[0] - 3 && x < b[0] + b[2] + 3 && y > b[1] && y < b[1] + b[3] + 2) }; };
  Object.defineProperty(D.kamers, 'wagenschuur', { get: () => kamer || maak(), enumerable: false, configurable: true });
  D.motor.BUITEN.wagenschuur = [1392, 364]; D.v3beeld = B;
})();
