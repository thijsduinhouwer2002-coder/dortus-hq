// Spul voor het jaagpad: lantaarnpalen, planken, bruggetjes, de achterkanten van herberg en bakkerij, riet, eenden, een reiger.
{
  const H1 = '#6b4038', H2 = '#855340', H3 = '#a86f4a', H4 = '#c08a58', H5 = '#e0ac74', H6 = '#f3cc92', NAAD = '#5a3640', T = D.T;
  const ROTS = ['#3f4460', '#545a76', '#6f7690', '#949bac', '#bcc4c6'].map(K), MOS = ['#2f6c4c', '#4f9a50', '#7dbb52'];
  const uitTekst = (l, pal, spiegel) => { const p = new D.Doek(Math.max(...l.map(r => r.length)) + 2, l.length + 2); p.tekst(1, 1, l, pal, spiegel); return p.rand(.3).klaar(); };

  // lantaarnpaal met een arm boven het water. stand 0: het glas is stuk, er brandt nog een vlammetje. 1: heel
  T.jaagpaal = stand => doe(34, 66, p => {
    p.rect(8, 8, 5, 55, H2).rect(8, 8, 1, 55, H4).rect(12, 8, 1, 55, H1).rect(7, 6, 7, 3, H6).rect(7, 8, 7, 1, H3);
    p.rect(6, 56, 9, 7, '#777a90').rect(6, 56, 9, 1, '#b1b2b8').rect(6, 60, 9, 1, '#4d4a63').rect(13, 57, 2, 6, '#5d5875');
    p.rect(13, 12, 14, 2, '#4b4560').rect(13, 12, 14, 1, '#8d89a6'); for (let i = 0; i < 6; i++) p.rect(13 + i, 19 - i, 2, 1, '#4b4560');
    p.rect(23, 14, 1, 3, '#4b4560').rect(20, 17, 7, 1, '#9a97ae').rect(19, 18, 9, 2, '#5d5875').rect(19, 20, 9, 11, '#3d3752').rect(18, 31, 11, 2, '#5d5875').rect(18, 31, 11, 1, '#8d89a6');
    if (stand) p.rect(20, 21, 7, 9, '#ffd772').rect(21, 22, 4, 6, '#fff6cf').rect(23, 21, 1, 9, '#c98a3c').rect(20, 21, 1, 3, '#fffdf0');
    else p.rect(20, 21, 7, 9, '#2c2844').rect(20, 27, 2, 3, '#a8d8dc').rect(20, 26, 1, 1, '#e4fbf4').rect(25, 28, 2, 2, '#a8d8dc').rect(26, 21, 1, 3, '#a8d8dc').rect(25, 21, 1, 1, '#a8d8dc').rect(23, 26, 1, 4, '#ffb648').rect(23, 27, 1, 2, '#fff0b0').rect(22, 29, 3, 1, '#f3e6c8');
    p.rect(9, 40, 3, 6, '#d2a870').rect(9, 41, 3, 1, '#a8794e').rect(9, 43, 3, 1, '#a8794e');
  });

  // planken over de natte grond langs een geul. l is de lengte
  T.jaagplanken = (l, s = 0) => doe(l + 2, 30, p => {
    for (let x = 4; x < l - 4; x += 30) p.rect(x, 22, 4, 6, H1).rect(x, 22, 1, 6, H3);
    for (let x = 1; x <= l; x++) { const i = (x - 1) / 7 | 0, u = (x - 1) % 7, q = R(i, s, 141), hoog = q > .8 ? 1 : 0, kort = R(i, s, 142) > .78 ? 2 : 0, c = q > .66 ? '#b98560' : q > .33 ? '#ab7552' : '#9d6a4e';
      for (let y = 3 - hoog; y < 21 - kort; y++) p.set(x, y, u === 6 ? NAAD : y === 3 - hoog ? H6 : u === 0 ? '#cf9c6c' : R(x, y >> 2, 143 + s) > .94 ? '#875740' : c);
      if (u < 6) p.rect(x, 21 - kort, 1, 1, H1).rect(x, 22 - kort, 1, 1, NAAD); if (u === 3) p.rect(x, 6, 1, 1, H1).rect(x, 17, 1, 1, H1);
      if (u < 4 && R(i, s, 144) > .8) p.rect(x, 20 - kort, 1, 1, MOS[1]).rect(x, 19 - kort, 1, 1, MOS[2]); }
  });
  // bruggetje van noord naar zuid, met leuningen aan de zijkant. l is de overspanning
  T.jaagbrug = l => doe(36, l + 18, p => {
    for (let y = 0; y < l + 6; y++) { const r = Math.floor(y / 6), u = y % 6, q = R(r, l, 145), c = q > .66 ? '#c08c62' : q > .33 ? '#b07a54' : '#a26e50'; for (let x = 8; x < 28; x++) p.set(x, y + 5, u === 5 ? NAAD : u === 0 ? H5 : x < 10 ? '#d2a072' : c); if (u === 2) p.rect(10, y + 5, 1, 1, H1).rect(25, y + 5, 1, 1, H1); }
    p.rect(8, l + 11, 20, 3, H1).rect(8, l + 11, 20, 1, H3);
    for (const x of [4, 28]) { p.rect(x, 3, 4, l + 6, H3).rect(x, 3, 1, l + 6, H5).rect(x + 3, 3, 1, l + 6, H1); for (let y = 0; y <= l; y += Math.max(12, l / 3 | 0)) p.rect(x - 1, y + 1, 6, 12, H2).rect(x - 1, y + 1, 2, 12, H4).rect(x - 1, y + 1, 6, 2, H6); p.rect(x, l + 8, 4, 8, H1).rect(x, l + 8, 1, 8, H3); }
  });
  // klein hekje naast de planken. dicht: het staat ervoor
  T.jaaghek = dicht => dicht ? doe(12, 34, p => { for (const y of [4, 24]) p.rect(4, y, 4, 9, H2).rect(4, y, 1, 9, H4).rect(4, y, 4, 2, H6); p.rect(5, 8, 2, 18, H5).rect(6, 8, 1, 18, H1).rect(8, 8, 1, 18, H3); })
    : doe(26, 20, p => { p.rect(2, 3, 4, 15, H2).rect(2, 3, 1, 15, H4).rect(2, 2, 4, 2, H6).rect(6, 6, 16, 2, H5).rect(6, 11, 16, 2, H4).rect(20, 4, 2, 12, H5).rect(6, 7, 16, 1, H3).rect(6, 12, 16, 1, H2); for (let i = 0; i < 12; i++) p.set(8 + i, 14 - i * .7, H3); });
  T.jaagsteiger = () => doe(30, 44, p => { for (let y = 2; y < 34; y++) { const r = y / 6 | 0, u = y % 6; for (let x = 3; x < 27; x++) p.set(x, y, u === 5 ? NAAD : u === 0 ? H5 : R(r, 3, 146) > .5 ? '#b67e54' : '#a26e50'); } p.rect(3, 34, 24, 3, H1).rect(3, 34, 24, 1, H3); for (const x of [2, 24]) p.rect(x, 27, 5, 14, H2).rect(x, 27, 1, 14, H4).rect(x, 27, 5, 2, H6); });

  // ---- de achterkanten. Zelfde huis als in het dorp, zonder uithangbord, met een ander raam
  const raamgat = (g, x, y, b, h) => { const f = (k, a, c, d, e) => { g.fillStyle = k; g.fillRect(a, c, d, e); }; f('#7a4a3c', x - 2, y - 2, b + 4, h + 4); f('#b37a55', x - 2, y - 2, b + 4, 1); f('#4d7c98', x, y, b, h); f('#76b4c4', x, y + 3, b, h - 3); for (let i = 0; i < h; i++) for (let j = 0; j < b; j++) if ((i + j) % 11 < 3) f('#c8ecec', x + j, y + i, 1, 1); f('#7a4a3c', x + (b >> 1), y, 1, h); f('#7a4a3c', x, y + (h >> 1), b, 1); };
  T.jaagherberg = () => { const h = T.huis({ w: 128, dak: 50, muur: 38, ramen: [100], deurX: 26, schoorsteen: 104, seed: 17, klimop: -1, kap: ['#6d3563', '#96477a', '#bd648f', '#e08fa8'], deur: '#3f7d6a' }); const g = h.c.getContext('2d'), y = h.oy - 27; raamgat(g, 10 + 54, y, 24, 14); g.fillStyle = '#8f5a42'; g.fillRect(10 + 50, y + 16, 32, 4); g.fillStyle = '#c48a5c'; g.fillRect(10 + 50, y + 16, 32, 1); h.lichten.push([2, -20]); h.gordijn = [0, -28]; return h; };
  // de bakkerij heeft achter een laag raam met een brede houten vensterbank
  T.jaagbakkerij = () => { const h = T.huis({ w: 96, dak: 46, muur: 36, ramen: [], deurX: 76, schoorsteen: 58, seed: 5 }); const g = h.c.getContext('2d'), y = h.oy - 26; raamgat(g, 10 + 18, y, 26, 14); const f = (k, a, c, d, e) => { g.fillStyle = k; g.fillRect(a, c, d, e); }; f('#4a2c38', 10 + 12, y + 16, 38, 6); f('#c08a58', 10 + 13, y + 16, 36, 4); f('#f3cc92', 10 + 13, y + 16, 36, 1); f('#855340', 10 + 13, y + 20, 36, 1); h.lichten.push([-17, -19]); return h; };
  // het gordijn achter het grote raam van de herberg. 0 dicht, 1 op een kier, 2 open
  T.jaaggordijn = s => doe(24, 14, p => { for (let y = 0; y < 14; y++) for (let x = 0; x < 24; x++) { const m = Math.min(x, 23 - x), b = [12, 9, 4][s]; if (m >= b) continue; p.set(x, y, y === 0 ? '#7a4a3c' : y === 13 ? '#b98a4a' : ['#d9a95c', '#f0cc7e', '#e2b768', '#c08f4c'][x % 4]); } }, false);

  // ---- riet. v: soort, b: buiging -2 tot 2, s: 0 bruine sigaren, 1 opengesprongen, 2 kaal
  T.jaagriet = (v, b, s) => doe(24, 36, p => { [4, 7, 10, 13, 16, 19].forEach((x, j) => { const l = 18 + (j * 7 + v * 5) % 11, kl = ['#3a7f50', '#569c4e', '#7dbb52'][(j + v) % 3]; let X = x, Y = 33; for (let i = 0; i < l; i++) { const t = i / l; X = x + b * t * t * 4; Y = 33 - i + Math.abs(b) * t * t * 1.5; p.set(X, Y, kl); if (i < l * .5) p.set(X + 1, Y, '#2a6350'); if (i === 7 + j % 3) for (let q = 1; q < 6; q++) p.set(X + (j & 1 ? q : -q), Y - q * .8, kl); }
    if (j % 2 === v % 2 && s < 2) { if (s) p.rect(X - 1, Y - 3, 4, 6, '#f3e6d4').rect(X - 1, Y - 3, 2, 3, '#fffaf0').rect(X + 1, Y + 1, 2, 2, '#d8c4b0'); else p.rect(X, Y - 3, 2, 6, '#845440').rect(X, Y - 3, 1, 4, '#b37a55').rect(X, Y - 5, 1, 2, '#c08a58'); } }); });
  T.jaaglelie = v => doe(22, 13, q => { q.schaduwbol(10, 6, 8, 4.4, ['#2f7a58', '#4fa35c', '#8ace6a'].map(K), 1, 0); q.rect(12, 6, 7, 1, '#3b7fa8').rect(14, 5, 5, 1, '#3b7fa8'); if (v) q.rect(5, 3, 5, 3, '#f7a0b0').rect(6, 2, 3, 2, '#ffd8dc').rect(7, 4, 1, 1, '#ffd95e'); });
  // kroos: een vlies van losse groene puntjes
  T.jaagkroos = (b, h, s = 0) => { const p = new D.Doek(b, h); for (let y = 0; y < h; y++) for (let x = 0; x < b; x++) { const q = Math.hypot((x - b / 2) / (b / 2), (y - h / 2) / (h / 2)) + (D.fbm(x / 7, y / 5, 150 + s) - .5) * .9; if (q > .92) continue; const r = R(x >> 1, y, 151 + s); if (q > .7 && r > .5) continue; p.set(x, y, r > .86 ? '#c4e67c' : r > .5 ? '#8fc65a' : r > .16 ? '#74ae50' : '#4f8f58'); } return p.klaar(); };
  T.jaagrots = v => doe([46, 30, 24][v], [38, 24, 18][v], p => { const [b, h] = [[46, 38], [30, 24], [24, 18]][v]; p.schaduwbol(b * .5, h * .55, b * .43, h * .42, ROTS, 40 + v, .3); if (!v) p.schaduwbol(b * .68, h * .68, b * .26, h * .26, ROTS, 44, .25); for (let x = 3; x < b * .7; x++) { let y = 0; while (y < h && !p.get(x, y)) y++; if (y < h * .5 && D.noise(x / 5, v, 47) > .42) p.rect(x, y, 1, 2 + (R(x, v, 48) * 3 | 0), MOS[x % 3]); } });
  // een wilg, met takken die naar het water hangen
  T.jaagwilg = () => { const p = new D.Doek(82, 88), W = ['#2c5a48', '#3f7a50', '#5f9a50', '#86b858', '#b4d86c'].map(K); for (let y = 40; y < 84; y++) { const b = 4 + (y > 77 ? y - 77 : 0); for (let x = -b; x <= b; x++) p.set(41 + x + Math.sin(y / 9) * 2, y, x < -b + 2 ? '#b08a68' : x > b - 3 ? '#54313a' : R(x, y >> 2, 71) > .6 ? '#6b4a44' : '#8a6450'); }
    [[41, 20, 20, 14], [24, 27, 16, 12], [58, 27, 16, 12], [41, 32, 24, 13]].forEach(([x, y, a, b], i) => p.schaduwbol(x, y, a, b, W, 72 + i, .25));
    for (let i = 0; i < 46; i++) { const x = 7 + i * 1.5, m = 1 - Math.abs(x - 41) / 36, y0 = 22 + (1 - m) * 10 + R(i, 1, 73) * 9, l = 20 + R(i, 2, 73) * 24 + (1 - m) * 6; if (Math.abs(x - 41) < 7 && l > 30) continue; for (let j = 0; j < l; j++) { const X = x + Math.sin(j / 8 + i) * 1.2, k = R(i, j >> 2, 74); p.set(X, y0 + j, W[Math.min(4, Math.max(0, (k > .7 ? 3 : k > .3 ? 2 : 1) + (x < 34 ? 1 : 0) - (j > l - 4 ? 0 : 0)))]); if (j % 3 === 0) p.set(X + 1, y0 + j, W[1]); } }
    return p.rand().klaar(); };
  T.jaagvlag = n => doe(24, 32, p => { p.rect(5, 4, 2, 26, H4).rect(6, 4, 1, 26, H1); p.rect(7, 5, 10, 7, '#f4c752').rect(7, 5, 10, 1, '#ffe99a').rect(15, 7, 2, 3, '#e08a2c').rect(7, 11, 8, 1, '#d98a30'); for (let i = 0; i < Math.min(6, n || 0); i++) { const x = 9 + i * 2, t = 18 + (i * 5) % 6; for (let y = t; y < 30; y++) p.set(x + (i & 1 ? (30 - y) * .15 : -(30 - y) * .1), y, i & 1 ? '#a86f4a' : '#c98f5a'); p.rect(x, t, 1, 1, '#8ace6a').rect(x + 1, t - 1, 1, 1, '#b4e070'); } });

  // ---- dieren
  const EP = { b: '#7d5c4c', B: '#a07a60', d: '#57403e', w: '#d8c0a4', y: '#2f7a5c', Y: '#5cae78', o: '#f0a93c', k: '#241830', r: '#e8dcc8' };
  // 0 slaapt met zijn kop in zijn veren, 1 kop omhoog
  T.jaageend = s => uitTekst([...(s ? ['...yYYy...........', '..yYYyyy..........', '..yykyyooo........', '..yyyyyoo.........', '...yyyyy..........', '...rrrr...........', '...bbbb.......dd..'] : ['..................', '..................', '..................', '..................', '..................', '.......yYYy.......', '....bbyYYyyyb..dd.']), ...(s ? ['..bBBBBbbbb..ddd..', '.bBBBwwwBBbbddb...', '.bBwBBBBBwwbbbb...', '.bbBwwwwwBbbbbd...', '..dbbbbbbbbbbd....', '...dddddddddd.....'] : ['..bBByyykkybbddd..', '.bBBBoowwwBbbddb..', '.bBwBBooBBwwbbbb..', '.bbBwwwwwwBbbbbd..', '..dbbbbbbbbbbbd...', '...dddddddddd.....'])], EP);
  T.jaagzwem = s => s ? uitTekst(['.......d......', '......dBd.....', '......bBb.....', '.....bBBbb....', '.....bwBBb....', '....bbwBBbb...'], EP) : uitTekst(['...........yYYy...', '..........yYYyyy..', '..........yyykyooo', '..........yyyyyoo.', '..........yyyyy...', '...........rrrr...', '..dd.......bbbb...', '..dddbbbbbBBBBbb..', '...bBBwwwwBBBBbb..', '...bbBBBBwwBBbbb..', '....dbbbbbbbbbd...'], EP);
  T.jaagpiep = () => uitTekst(['....yyy..', '...yykyoo', '...yyyy..', 'yyyyYYy..', 'yYYYYyy..', '.yyyyy...'], { y: '#e8b84a', Y: '#ffe89a', k: '#241830', o: '#e08a2c' });
  // de reiger: 0 staat, 1 slaapt, 2 pikt, 3 met een visje, 4 en 5 vliegt
  const RP = { g: '#93a4b8', G: '#c0ccd6', d: '#5f7088', w: '#f4f0ea', z: '#2f3350', o: '#f0a93c', p: '#c98a5c', v: '#e8f4f4', V: '#7fb0c8' };
  const poot = ['.....p..p.......', '.....p..p.......', '.....p..p.......', '.....p..p.......'], lijf = ['....Gww.........', '..GGGGww........', '.gGGGGGw........', 'dggGGgg.........', 'ddggggd.........', 'zd..pd..........'];
  T.jaagreiger = s => uitTekst([
    ['......zzww......', '....zz.wzwooooo.', '.......wwwoo....', '.......ww.......', '......ww........', '......ww........', '......www.......', '.......ww.......', '......www.......', ...lijf, ...poot],
    ['................', '................', '................', '................', '................', '.....zzww.......', '....z.wzwoo.....', '......wwwooo....', '.....Gwwwoo.....', ...lijf, '.....p...pp.....', '.....p..........', '.....p..........', '.....p..........'],
    ['................', '................', '................', '................', '................', '................', '................', '................', '................', '....Gwwwww......', '..GGGGwwwww.....', '.gGGGGG..www....', 'dggGGgg...zwz...', 'ddggggd...www...', 'zd..pd.....oo...', '.....p..p...oo..', '.....p..p....o..', '.....p..p.......', '.....p..p.......'],
    ['......zzww..v...', '....zz.wzwoovVv.', '.......wwwoo.v..', '.......ww.......', '......ww........', '......ww........', '......www.......', '.......ww.......', '......www.......', ...lijf, ...poot],
    ['.....zz.................', '.....zgg................', '......gGg...............', '......gGGg..............', '.......gGGg...zww.......', 'pppp...dgGGGGwwzwoooo...', '...pppdggGGGGwwwoo......', '......zddggww...........'],
    ['..............zww.......', 'pppp...ggGGGGwwzwoooo...', '...pppdggGGGGwwwoo......', '......zdgGGgww..........', '.......gGGg.............', '......gGGg..............', '......zgg...............', '......zz................']][s], RP);
  T.jaagkikker = s => uitTekst([['.wk..kw.', 'gGGggggd', 'gkkkkkkd', 'gGwwwggd', 'dggwwggd', 'dd.dd.dd'], ['.wk..kw.', 'gGGggggd', 'gkkkkkkd', 'wwwwwwww', 'wwGwwwwd', 'dwwwwwwd'], ['...wk.kw', '..gGgggg', '.gGgkkkk', 'ggGgwwg.', 'dg..dg..', 'd..dd...', 'dd......']][s], { g: '#6fb860', G: '#a4dc78', d: '#3f7a50', w: '#fff8ec', k: '#1c2440' });
  const LP = { b: '#3f9ac0', B: '#9ae4ee', k: '#24406a', v: '#e4fbf4', V: '#a8d8e0' };
  T.jaaglibel = s => uitTekst(s ? ['v....v......', '.vV..vV.....', '..vV..vV....', '...vv..vvkk.', 'bBbBbBbBbkkk'] : ['............', '............', '.vVVv.vVVvkk', 'bBbBbBbBbkkk', '..vVVv.vV...'], LP);
  T.jaagvogel = () => uitTekst(['...tt...', '..tktoo.', '..twww..', '.ttwwt..', 'ttttt...', 't.p.p...'], { t: '#a87a50', k: '#241830', w: '#f3e0bc', o: '#6a5468', p: '#c98a5c' });
  T.jaagtak = v => v ? uitTekst([['..OOO...', 'oOOoOOO.', '.oooOoOt', '..ooo...'], ['..LLL...', 'lLLlLLL.', '.lllLlLt', '..lll...']][v - 1], { o: '#d9803c', O: '#f8b85c', l: '#c8a83c', L: '#f4e07a', t: '#6b4038' }) : uitTekst(['...G......', '..GG...h..', 'hhHhhHhhhh', '.dddddpPd.', '....d.....'], { h: '#a86f4a', H: '#e0ac74', d: '#6b4038', G: '#8ace6a', p: '#e0509c', P: '#ffbcd0' });
  // de afdruk van Gloop in nat zand
  T.jaagafdruk = nat => { const p = new D.Doek(26, 15); for (let y = 0; y < 15; y++) for (let x = 0; x < 26; x++) { const q = Math.hypot((x - 12.5) / 11.5, (y - 7) / 6.2); if (q > 1.06) continue; p.set(x, y, q > .86 ? (y < 7 ? '#a8794e' : '#fff0c4') : nat ? (y < 5 ? '#4893b4' : (x + y * 3) % 13 < 3 ? '#c8f0ec' : '#5fb0c2') : y < 4 ? '#b98a5c' : '#cfa872'); } for (const x of [7, 15]) p.rect(x, 5, 3, 4, nat ? '#a8e4e4' : '#ecd096').rect(x, 5, 3, 1, '#a8794e'); p.rect(10, 11, 5, 1, nat ? '#a8e4e4' : '#a8794e'); return p.klaar(); };
}
