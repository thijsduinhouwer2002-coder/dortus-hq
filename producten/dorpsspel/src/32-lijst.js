// Pixellogo, houten borden en knoppen. Uitgegaan van ons eigen titelscherm van Hats of the Fallen.
(() => {
  const OUT = '#1c0d22', GL = {
    G: '....#####.##|..##########|.####...####|.###......##|####.......#|###.........|###.........|###..#######|###..#######|###.....###.|####....###.|.###....###.|.####...###.|..#########.|...#######..|....#####...',
    O: '....#####....|..#########..|.####...####.|.###.....###.|###.......###|###.......###|###.......###|###.......###|###.......###|###.......###|###.......###|###.......###|.###.....###.|.####...####.|..#########..|....#####....',
    P: '##########..|###########.|.###....####|.###.....###|.###.....###|.###.....###|.###....####|.##########.|.#########..|.###........|.###........|.###........|.###........|.###........|#####.......|######......',
    D: '#########...|###########.|.###...#####|.###.....###|.###.....###|.###......##|.###......##|.###......##|.###......##|.###......##|.###.....###|.###.....###|.###....####|.###...####.|##########..|########....',
    H: '#####...#####|.###.....###.|.###.....###.|.###.....###.|.###..#..###.|.###.###.###.|.###########.|.###########.|.###.###.###.|.###..#..###.|.###.....###.|.###.....###.|.###.....###.|.###.....###.|#####...#####|####.....####',
    L: '#####......|#####......|.###.......|.###.......|.###.......|.###.......|.###.......|.###.......|.###.......|.###.......|.###.....#.|.###.....##|.###....###|.###...####|##########.|##########.',
    E: '###########.|###########.|.###....###.|.###.....##.|.###..#...#.|.###.##.....|.######.....|.######.....|.###.##.....|.###..#...#.|.###......##|.###.....###|.###....###.|.###...####.|###########.|###########.',
    N: '####.....####|####......##.|.####.....##.|.#####....##.|.##.###...##.|.##.####..##.|.##..###..##.|.##..####.##.|.##...###.##.|.##...######.|.##....#####.|.##....#####.|.##.....####.|.##.....####.|####.....###.|#####.....##.' };
  const S5 = { O: '.###.|#...#|#...#|#...#|#...#|.###.', T: '#####|..#..|..#..|..#..|..#..|..#..', E: '####|#...|###.|#...|#...|####', N: '#...#|##..#|#.#.#|#..##|#...#|#...#', D: '####.|#...#|#...#|#...#|#...#|####.', G: '.####|#....|#..##|#...#|#...#|.####', S: '.####|#....|.###.|....#|....#|####.', L: '#...|#...|#...|#...|#...|####' };
  D.logo = () => {
    const c = D.mk(230, 128), g = c.getContext('2d'), M = {}, mid = 115;
    const x2 = a => { const h = a.length, w = Math.max(...a.map(r => r.length)), at = (x, y) => x >= 0 && y >= 0 && x < w && y < h && a[y][x] === '#', o = []; for (let y = 0; y < h; y++) { const l1 = [], l2 = []; for (let x = 0; x < w; x++) { const p = at(x, y), t = at(x, y - 1), b = at(x, y + 1), l = at(x - 1, y), r = at(x + 1, y), k = t !== b && l !== r; l1.push(k && l === t ? l : p, k && t === r ? r : p); l2.push(k && l === b ? l : p, k && b === r ? r : p); } o.push(l1, l2); } return o; };
    for (const k in GL) M[k] = x2(GL[k].split('|'));
    const word = (str, cy, ramp, gap) => { let b = -gap; for (const q of str) b += M[q][0].length + gap; let x = Math.round(mid - b / 2); return [...str].map((q, i) => { const n = str.length - 1, k = (i - n / 2) / (n / 2), r = { c: q, x, y: cy + Math.round(k * k * 5), ramp }; x += M[q][0].length + gap; return r; }); };
    const goud = ['#fffbd8', '#ffe98f', '#ffd257', '#f5b13e', '#dd8a30', '#b9632b'], roze = ['#ffe6ee', '#ffb8d2', '#ff80b4', '#e0509c', '#ad2f86', '#7a1f6e'];
    const all = [...word('GLOOP', 18, roze, 4), ...word('HOEDEN', 82, goud, 3)], paint = (l, dx, dy, col) => { g.fillStyle = col; M[l.c].forEach((r, y) => r.forEach((v, x) => v && g.fillRect(l.x + x + dx, l.y + y + dy, 1, 1))); };
    for (const l of all) for (const [dx, dy] of [[-3, 0], [3, 0], [0, -3], [-2, -2], [2, -2], [-3, 6], [3, 6], [0, 8], [-2, 7], [2, 7], [-3, 3], [3, 3]]) paint(l, dx, dy, '#150820');
    for (const l of all) { for (let i = 5; i > 0; i--) paint(l, 0, i, i > 3 ? '#3a1444' : '#5a1a5c'); for (const [dx, dy] of [[-1, 0], [1, 0], [0, -1], [-1, 1], [1, 1]]) paint(l, dx, dy, '#2a0f2c'); }
    for (const l of all) { const m = M[l.c], h = m.length, on = (x, y) => m[y]?.[x]; m.forEach((r, y) => r.forEach((v, x) => { if (!v) return; const f = y / h * 4.4 + .6 + ((x + y) % 2 ? .22 : -.22); let k = l.ramp[Math.min(5, Math.max(0, f | 0))]; if (!on(x, y - 1) || !on(x - 1, y)) k = l.ramp[Math.max(0, (f | 0) - 2)]; else if (!on(x, y + 1) || !on(x + 1, y)) k = l.ramp[Math.min(5, (f | 0) + 2)]; g.fillStyle = k; g.fillRect(l.x + x, l.y + y, 1, 1); })); }
    // slijm dat van GLOOP af druipt
    [[0, 9, 7], [1, 14, 5], [2, 13, 9], [3, 9, 6], [4, 5, 8]].forEach(([i, dx, n]) => { const X = all[i].x + dx, Y = all[i].y + 32; g.fillStyle = '#150820'; g.fillRect(X - 1, Y, 5, n + 2); g.fillStyle = '#e0509c'; g.fillRect(X, Y - 1, 3, n); g.fillRect(X, Y + n - 1, 3, 1); g.fillStyle = '#ffb8d2'; g.fillRect(X, Y - 1, 1, n); });
    const rb = (x, y, w, h, k) => { g.fillStyle = k; g.fillRect(x, y, w, h); }, ry = 60, B = 116, L = mid - B / 2;
    for (const s of [0, 1]) { const x = s ? L + B - 8 : L - 10; rb(x, ry + 4, 18, 13, OUT); rb(x + 1, ry + 5, 16, 11, '#2f6c4c'); rb(x + 1, ry + 14, 16, 2, '#1d4b47'); g.clearRect(s ? x + 15 : x, ry + 8, 3, 5); }
    rb(L, ry, B, 15, OUT); rb(L + 1, ry + 1, B - 2, 13, '#4f9a50'); rb(L + 1, ry + 1, B - 2, 2, '#a4dc78'); rb(L + 1, ry + 11, B - 2, 3, '#2f6c4c');
    const T = 'EN DE GELEENDE', br = [...T].reduce((s, q) => s + (q === ' ' ? 5 : S5[q].split('|')[0].length + 2), -2); let x = Math.round(mid - br / 2); for (const q of T) { if (q === ' ') { x += 5; continue; } const r = S5[q].split('|'); for (const p of [1, 0]) r.forEach((z, y) => [...z].forEach((v, i) => v === '#' && rb(x + i, ry + 4 + y + p, 1, 1, p ? '#1d4b47' : '#fff6e0'))); x += r[0].length + 2; }
    const hoed = (h, i, dx, dy) => g.drawImage(D.hoeden[h], all[i].x + dx - 12, all[i].y + dy - 12); hoed('bakker', 0, 12, 2); hoed('hoog', 2, 13, 1); hoed('stro', 4, 10, 1); hoed('doek', 5, 6, 1); hoed('strik', 10, 21, 1); hoed('pad', 8, 12, 1);
    return c; };
  // lijsten in negen stukken, elke pixel zo groot als in het spel
  const frame = (n, base, rings, tex, cut = 2) => { const c = D.mk(n, n), g = c.getContext('2d'), r = (x, y, w, h, k) => { g.fillStyle = k; g.fillRect(x, y, w, h); }; r(0, 0, n, n, base); if (tex) tex(r, n); rings.forEach(([a, b], i) => { const m = n - 2 * i; r(i, i, m, 1, a); r(i, i, 1, m, a); r(i, n - 1 - i, m, 1, b); r(n - 1 - i, i, 1, m, b); }); for (let i = 0; i < cut; i++) { const w = cut - i; for (const [x, y] of [[0, i], [n - w, i], [0, n - 1 - i], [n - w, n - 1 - i]]) g.clearRect(x, y, w, 1); for (const [x, y] of [[w, i], [n - w - 1, i], [w, n - 1 - i], [n - w - 1, n - 1 - i]]) r(x, y, 1, 1, rings[0][0]); } return [c, r]; };
  const el = document.getElementById('v'), zet = (k, [c]) => el.style.setProperty('--f-' + k, `url(${c.toDataURL()})`), H = D.hash;
  const hout = frame(40, '#7a4a30', [[OUT, OUT], ['#f0b870', '#4a2826'], ['#a86a40', '#5a3228'], [OUT, '#2a1420']], (r, n) => { for (let y = 0; y < n; y += 8) { r(0, y, n, 1, '#4a2826'); r(0, y + 1, n, 1, '#95603c'); } for (let i = 0; i < 60; i++) r(H(i, 1) * n | 0, H(i, 2) * n | 0, 3 + H(i, 3) * 7 | 0, 1, H(i, 4) < .5 ? '#6a3e2a' : '#885236'); });
  for (const [x, y] of [[3, 3], [31, 3], [3, 31], [31, 31]]) { const r = hout[1]; r(x, y, 6, 6, OUT); r(x + 1, y + 1, 4, 4, '#8a90a6'); r(x + 1, y + 1, 3, 1, '#e4ecf0'); r(x + 4, y + 2, 1, 3, '#4b4f68'); } zet('hout', hout);
  zet('perk', frame(40, '#f0d8a4', [['#5a3020', '#3f1f1a'], ['#fbeabf', '#c08f58'], ['#e9ca90', '#d5ad74']], (r, n) => { for (let i = 0; i < 46; i++) r(H(i, 5) * n | 0, H(i, 6) * n | 0, 1 + H(i, 7) * 3 | 0, 1, H(i, 8) < .55 ? '#e8cb92' : '#f7e4b8'); for (let i = 3; i < 37; i += 5) { r(i, 3, 3, 1, '#ddb981'); r(i, 36, 3, 1, '#c99e66'); r(3, i, 1, 3, '#ddb981'); r(36, i, 1, 3, '#c99e66'); } }, 3));
  const knop = (k, a, b, l, d) => zet(k, frame(20, a, [[OUT, OUT], [l, d]], (r, n) => { r(0, n >> 1, n, n >> 1, b); r(0, n - 5, n, 3, d); }));
  knop('knop', '#c88a52', '#b07244', '#f3c48a', '#7a4630'); knop('knopa', '#e2a868', '#ca8c54', '#ffe0a8', '#8f5636'); knop('groen', '#78c452', '#58a848', '#d0f090', '#2f7040'); knop('groena', '#94dc64', '#6cc054', '#ecffb0', '#3a8048'); knop('goud', '#ffd860', '#f0b23c', '#fff4b0', '#b06a28'); knop('vak', '#5a3a4a', '#4a2c40', '#8a6070', '#301a30');
  const h = vol => { const p = new D.Doek(9, 8); p.tekst(0, 0, ['.oo...oo.', 'olloooloo', 'olrrrrrdo', 'orrrrrrdo', '.orrrrdo.', '..orrdo..', '...odo...', '....o....'], vol ? { o: '#4a1030', l: '#ffd0dc', r: '#f0487c', d: '#b02868' } : { o: '#8a5a48', l: '#e6c48c', r: '#e6c48c', d: '#d2ac74' }); return p.klaar().toDataURL(); };
  el.style.setProperty('--hart', `url(${h(1)})`); el.style.setProperty('--leeg', `url(${h(0)})`);
  // tekst met pixelhartjes in plaats van letters
  D.tekst = (e, t) => { if (e._t === t) return; e._t = t; e.textContent = ''; for (const q of t.split(/([♥♡])/)) { if (q === '♥' || q === '♡') { const i = document.createElement('i'); i.className = 'hart' + (q === '♡' ? ' leeg' : ''); e.append(i); } else if (q) e.append(q); } };

  // Maten van de vensters. Alles telt in hele schermpixels, anders worden letters en randen wazig.
  const maat = () => { const d = devicePixelRatio || 1, rond = n => Math.round(n * d) / d, w = rond(el.offsetWidth), h = rond(el.offsetHeight), s = w / D.W * d, u = Math.max(s < 1.5 ? 1 : 2, Math.round(s * .7)), klein = s >= 1.5 && s < 2.4, z = (k, n) => el.style.setProperty(k, n / d + 'px');
    Object.assign(el.style, { width: w + 'px', height: h + 'px', left: 0, top: 0 }); const r = el.getBoundingClientRect(); el.style.left = rond(r.left) - r.left + 'px'; el.style.top = rond(r.top) - r.top + 'px';
    z('--u', u); z('--v', klein ? u * .75 : u); z('--k', s >= 1 && s % 1 < .3 ? Math.floor(s) : s); el.classList.toggle('klein', klein); };
  // Zet hint, melding en ballonnen op hun plek: binnen beeld, en nooit over elkaar of over een ander venster.
  const $ = id => document.getElementById(id), kader = e => { const x = e.offsetLeft, y = e.offsetTop; return [x, y, x + e.offsetWidth, y + e.offsetHeight]; }, raakt = (a, b, m) => a[0] < b[2] + m && a[2] > b[0] - m && a[1] < b[3] + m && a[3] > b[1] - m;
  const schik = () => {
    const B = el.clientWidth, H2 = el.clientHeight, u = parseFloat(el.style.getPropertyValue('--u')), m = 2 * u, film = D.S.fase === 'film', p = parseFloat(el.style.getPropertyValue('--k'));
    for (const id of ['tip', 'meld']) { const e = $(id); if (!e.hidden) e.style.left = Math.round((B - e.offsetWidth) / 2) + 'px'; }
    const lijst = [...document.querySelectorAll('.ballon')].filter(e => !e.hidden); if (!lijst.length) return;
    const vast = ['doel', 'klok', 'onder', 'knoppen', 'tip', 'meld', 'praat'].map($).filter(e => e.offsetWidth).map(kader); if (film && !$('briefje').hidden) { const f = $('briefje'), x = B / 2, y = H2 * .44; vast.push([x - f.offsetWidth / 2, y - f.offsetHeight / 2, x + f.offsetWidth / 2, y + f.offsetHeight / 2]); }
    const boven = film ? 30 * p + m : 4 * u, onder = H2 - (film ? 44 * p + m : 4 * u);
    // de nieuwste ballon staat het dichtst bij wie hem zegt
    for (const e of lijst.reverse()) { const ax = parseFloat(e.style.left) / 100 * B, ay = parseFloat(e.style.top) / 100 * H2, b = e.offsetWidth, h = e.offsetHeight, schaal = B / D.W; e.style.visibility = ''; if (ax < 0 || ax > B || ay < -40 * schaal || ay > H2) { e.style.visibility = 'hidden'; continue; }
      const kx = x => Math.round(Math.max(4 * u, Math.min(B - 4 * u - b, x))), ky = y => Math.round(Math.max(boven, Math.min(onder - h, y))), wx = kx(ax - b / 2), wy = ky(ay - h); let best = null, prijs = 1e9;
      for (const x of [wx, ...vast.flatMap(v => [kx(v[0] - m - b), kx(v[2] + m)])]) for (const y of [wy, ...vast.flatMap(v => [ky(v[1] - m - h), ky(v[3] + m)])]) { const q = Math.abs(x - wx) + Math.abs(y - wy) * (y > wy ? 1.5 : 1); if (q < prijs && !vast.some(v => raakt([x, y, x + b, y + h], v, m - 1))) { best = [x, y]; prijs = q; } }
      if (!best) { e.style.visibility = 'hidden'; continue; } e.style.left = best[0] + 'px'; e.style.top = best[1] + 'px'; vast.push([best[0], best[1], best[0] + b, best[1] + h]); } };
  // pas als het spel er staat: na elk getekend beeld alles schikken
  document.addEventListener('DOMContentLoaded', () => { const t = D.teken; D.teken = () => { t(); schik(); }; addEventListener('resize', maat); maat(); });
})();
