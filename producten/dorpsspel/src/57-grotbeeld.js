// Dag 6: van dichtbij kijken in de grot. Eén groot beeld: de kom waar Gloop lag, een opgebrande kaars op een steen, en het vet daartussen.
// D.grotbeeld.open({ onthoud, klaar(uitslag) }). onthoud.gepast: hij lag er al eens. onthoud.vet: 'mee' of 'liggen'. Het spel zegt nergens wat het betekent.
// Alles ligt eerst als hoogtekaart op de grond (rond is daar echt rond) en wordt dan schuin van boven bekeken.
(() => {
  const W = 640, H = 360, N = D.noise, R = D.hash, K = D.kleur, klem = (v, a, b) => Math.max(a, Math.min(b, v)), glad = t => t * t * (3 - 2 * t), RAD = Math.PI / 180;
  const PLET = .62, HOOG = .8, GH = 640, KOM = { x: 404, y: 372, r: 126 }, STEEN = { x: 150, y: 196, a: 98, b: 68, h: 34 }, KAARS = { x: 146, y: 186, r: 17, h: 17 };
  const HOEKEN = [167, 183, 198, 212, 226, 241, 257], op = (x, y, h = 0) => [x, y * PLET - h * HOOG];      // waar de zeven stralen ophouden, gezien vanuit de kom
  const T = { zand: ['#2b2140', '#40304f', '#59435c', '#74586a', '#8f7078', '#ab8a86', '#c8a896'], steen: ['#211b38', '#352d50', '#4c4569', '#676084', '#857fa0', '#a7a2bd', '#cdc9da'], vet: ['#8b6560', '#b48c78', '#d6b592', '#ecd5ac', '#f8e9c8', '#fff8e4', '#ffffff'], slijm: ['#571a5a', '#86287a', '#bb3f92', '#e868a8', '#ff9cc6', '#ffd2e4', '#ffffff'], zwart: ['#120c1c', '#1a1226', '#241a30', '#33283e', '#463a50', '#5a4d62', '#6d6075'], blauw: ['#1c3468', '#27508f', '#3470b4', '#4a90cf', '#76b6e4', '#a8d8f2', '#d4f0fa'] };
  for (const k in T) T[k] = T[k].map(K);
  const S0 = [K('#0d0a1a')], MAT = ['zand', 'steen', 'vet', 'slijm', 'zwart', 'blauw'];

  // ---- de hoogtekaart. vet: 1 = de rand ligt er nog, 0 = afgebroken
  let kaarten = {}, bezig = null;
  const stralen = HOEKEN.map((g, i) => { const a = g * RAD, ex = KOM.x + Math.cos(a) * KOM.r, ey = KOM.y + Math.sin(a) * KOM.r, nx = Math.cos(a), ny = Math.sin(a), l = [], u0 = (i - 3) / 3;
    const p0 = [KAARS.x + 6, KAARS.y + 4], p1 = [KAARS.x + 40 + (3 - Math.abs(i - 3)) * 8, KAARS.y + 26 - u0 * 34], p2 = [ex + nx * 74, ey + ny * 74], p3 = [ex, ey];
    for (let j = 0; j <= 150; j++) { const t = j / 150, s = 1 - t, b = [s * s * s, 3 * s * s * t, 3 * s * t * t, t * t * t], w = (N(t * 7, i * 5, 3) - .5) * 20 * Math.sin(t * Math.PI); l.push([p0[0] * b[0] + p1[0] * b[1] + p2[0] * b[2] + p3[0] * b[3] + ny * w, p0[1] * b[0] + p1[1] * b[1] + p2[1] * b[2] + p3[1] * b[3] - nx * w, t]); } return l; });
  const maak = function* (heel) {
    const h = new Float32Array(W * GH), m = new Uint8Array(W * GH), vet = new Float32Array(W * GH);
    // stralen: smal onderweg, en waar ze tegenaan liepen dik en hoog
    stralen.forEach((l, i) => l.forEach(([x, y, t]) => { const e = Math.hypot(x - KOM.x, y - KOM.y) - KOM.r, stuw = Math.exp(-Math.max(0, e) / 17), b = 3.4 + (i * 3 % 4) * .9 + Math.exp(-(((t - .3 - (i * 3 % 5) * .09) / .05) ** 2)) * 2.6 + stuw * 13 + N(t * 16, i, 7) * 2, z = 3.4 + stuw * (25 + (i * 5 % 4) * 2.4) + N(t * 22, i, 8) * 1.6;
      for (let Y = Math.max(0, y - b | 0); Y <= y + b + 1; Y++) for (let X = Math.max(0, x - b | 0); X <= x + b + 1; X++) { const q = ((X - x) ** 2 + (Y - y) ** 2) / (b * b), r = Math.hypot(X - KOM.x, Y - KOM.y); if (q >= 1 || r < KOM.r || !heel && r < KOM.r + 19 + N(X / 5, Y / 5, 71) * 7) continue; const v = z * Math.sqrt(1 - q), k = Y * W + X; if (v > vet[k]) vet[k] = v; } }));
    // de muur zelf: een doorlopende rand, aan de binnenkant precies rond en recht omhoog
    if (heel) for (let y = 200; y < 460; y++) for (let x = 230; x < 420; x++) { const r = Math.hypot(x - KOM.x, y - KOM.y), d = r - KOM.r; if (d < 0 || d > 16) continue; let g = Math.atan2(y - KOM.y, x - KOM.x) / RAD; if (g < 0) g += 360; if (g < 157 || g > 268) continue; const eind = glad(klem(Math.min(g - 157, 268 - g) / 12, 0, 1)), v = (33 + N(g / 5, 3, 72) * 5 + 5 * Math.max(...HOEKEN.map(q => Math.exp(-(((g - q) / 5) ** 2))))) * eind * (1 - (d / 16) ** 1.6), k = y * W + x; if (v > vet[k]) vet[k] = v; }
    // het plasje rond de stomp
    for (let y = KAARS.y - 34; y < KAARS.y + 40; y++) for (let x = KAARS.x - 46; x < KAARS.x + 56; x++) { const q = Math.hypot((x - KAARS.x - 4) / 34, (y - KAARS.y - 2) / 25) + (N(x / 9, y / 9, 5) - .5) * .6; if (q < 1) { const k = y * W + x; vet[k] = Math.max(vet[k], 4.5 * Math.sqrt(1 - q)); } }
    yield;
    for (let y = 0; y < GH; y++) { if (y % 6 === 5) yield; for (let x = 0; x < W; x++) { const k = y * W + x, dx = x - KOM.x, dy = y - KOM.y, r = Math.hypot(dx, dy), ho = Math.atan2(dy, dx); let z, w = 0;
      const wand = 92 + N(x / 40, 1, 21) * 34 + N(x / 11, 2, 22) * 9;
      z = (N(x / 46, y / 46, 11) - .5) * 9 + (N(x / 9, y / 9, 12) - .5) * 1.5;
      // het zand is opzij geduwd, met een ribbel of twee eromheen
      z += 7 * Math.exp(-(((r - KOM.r - 15) / 9) ** 2)) + 1.6 * Math.exp(-(((r - KOM.r - 36) / 7) ** 2)); if (r > KOM.r + 40) z += Math.sin((r + N(x / 30, y / 30, 13) * 26) / 6) * .8;
      if (r < KOM.r + 4) { const u = Math.min(1, r / KOM.r); z = z * .15 - 21 * Math.pow(1 - u ** 2.4, .8) - 1; }
      const sl = 6.5 + (N(ho * 5 + 9, 3, 14) - .5) * 7; if (Math.abs(r - KOM.r + 5) < sl) { w = 3; z += 3.4 * Math.sqrt(1 - ((r - KOM.r + 5) / sl) ** 2); }
      const st = Math.hypot((x - STEEN.x) / STEEN.a, (y - STEEN.y) / STEEN.b) + (N(Math.atan2(y - STEEN.y, x - STEEN.x) * 2 + 9, 4, 15) - .5) * .22;
      if (st < 1) { w = 1; z = 4 + (STEEN.h - 4) * Math.sqrt(1 - st ** 7) + (N(x / 20, y / 20, 16) - .5) * 5 + (N(x / 6, y / 6, 17) - .5) * 1.4; }
      if (y < wand) { w = 1; z = 20 + (wand - y) * 1.5 + (N(x / 17, y / 9, 18) - .5) * 22 + (N(x / 6, y / 5, 19) - .5) * 6; }
      for (const [px, py, pr] of KEIEN) { const q = Math.hypot(x - px, (y - py) * 1.15) / pr; if (q < 1) { w = 1; z = Math.max(z, pr * .75 * Math.sqrt(1 - q * q) + 1); } }
      if (vet[k] > .6) { w = 2; z += vet[k]; }
      const ka = Math.hypot(x - KAARS.x, y - KAARS.y); if (ka < KAARS.r) { w = 2; z = STEEN.h + KAARS.h + 2 - (ka < KAARS.r - 4 ? 5 : 0) + (N(x / 4, y / 4, 23) - .5) * 1.5 + (dx * .02); }
      h[k] = z; m[k] = w; } }
    yield;
    // van voor naar achter kijken: wat hoger is, dekt af wat erachter ligt
    const p = new D.Doek(W, H), glim = [], LX = .74, LY = -.44, LZ = .72, nl = Math.hypot(LX, LY, LZ);
    for (let x = 0; x < W; x++) { if (x % 8 === 7) yield; let top = H; for (let y = GH - 1; y > 0 && top > 0; y--) { const k = y * W + x, z = h[k], sy = Math.round(y * PLET - z * HOOG); if (sy >= top) continue; const w = m[k];
      const a = h[k + (x < W - 1 ? 1 : 0)] - h[k - (x ? 1 : 0)], b = h[Math.min(GH - 1, y + 1) * W + x] - h[k - W]; let n = [-a / 2, -b / 2, 1], muur = top - sy > 5 && sy < H - 6 && h[Math.min(GH - 1, y + 1) * W + x] < z - 4;
      const wax = w === 2, inkant = wax && muur && Math.abs(Math.hypot(x - KOM.x, y - KOM.y) - KOM.r) < 3; if (inkant) { n = [(KOM.x - x) / KOM.r * 1.2, (KOM.y - y) / KOM.r * 1.2, .55]; }
      const l = Math.hypot(...n); let li = (n[0] * LX + n[1] * LY + n[2] * LZ) / l / nl;
      // slagschaduw
      let s = 1; if (!inkant) for (let q = 3; q < 60; q += 3) { const X = x + LX * q * 1.15 | 0, Y = y + LY * q * 1.15 | 0; if (X < 0 || X >= W || Y < 0) break; if (h[Y * W + X] > z + q * .78 + 1) { s = .5; break; } }
      const e = Math.hypot((x - 330) / 330, (y - 310) / 270), pool = klem(1.12 - e * e * .62, .1, 1), diep = Math.hypot(x - KOM.x, y - KOM.y) < KOM.r ? .93 : 1;
      for (let Y = Math.max(0, sy); Y < top; Y++) { const u = (Y - sy) / Math.max(1, top - sy); let mat = MAT[w], v = (.16 + klem(li, 0, 1) * .84 * s) * pool * diep;
        if (wax) { v = .34 + v * .72; if (inkant) { const g = Math.atan2(y - KOM.y, x - KOM.x); v = (u < .08 ? 1.2 : .6 - u * .26 + .2 * Math.exp(-(((g + 2.45) / .16) ** 2)) + .1 * Math.exp(-(((g + 1.95) / .06) ** 2))) * pool; if (u > .84) { mat = 'slijm'; v = .72; } } else if (muur) v *= .92 - u * .25; if (Math.hypot(x - KAARS.x, y - KAARS.y) < KAARS.r + .5 && muur) { v = (.95 - Math.abs(x - KAARS.x - 5) / 26) * pool; if (u > .5 && u < .84) mat = 'blauw'; } }
        if (w === 3) { v = .22 + v * .78; const g = n[0] / l * .5 + n[1] / l * -.55 + n[2] / l * .66; if (g > .8 + R(x >> 2, y >> 2, 31) * .1) v = 1; }
        if (w === 1 && muur) v *= .8 - u * .25;
        const r = T[mat], i = klem(Math.floor(v * r.length + ((x + Y) & 1 ? .1 : -.1) - .05), 0, r.length - 1); p.set(x, Y, r[i]); }
      if (w === 3 && R(x, y, 33) > .985) glim.push([x, sy]); top = Math.max(0, sy); } }
    // het zwarte pitje, omgevallen, met de bovenste straal er nog aan vast
    { const [x, y] = op(KAARS.x, KAARS.y, STEEN.h + KAARS.h); p.rect(x - 1, y - 7, 2, 8, '#120c1c').rect(x, y - 9, 4, 2, '#120c1c').rect(x + 3, y - 8, 2, 3, '#120c1c').rect(x + 4, y - 6, 2, 1, '#33283e').rect(x, y - 8, 1, 1, '#5a4d62');
      for (let i = 0; i < 22; i++) { const u = i / 21, X = x + 5 + u * 26, Y = y - 6 + u * u * 8 + Math.sin(u * 9) * .8; p.rect(X, Y, 2, 3 + u * 2, '#f8e9c8').rect(X, Y, 1, 1, '#ffffff').rect(X, Y + 3 + u * 2, 1, 1, '#b48c78'); } }
    return { c: p.klaar(), glim }; };
  const KEIEN = [[560, 520, 20], [586, 540, 12], [44, 420, 17], [70, 442, 9], [586, 210, 15], [300, 150, 8], [520, 180, 10], [96, 560, 24], [18, 330, 11], [470, 560, 8]];
  const zorg = (heel, ms) => { const n = heel ? 1 : 0; if (kaarten[n]) return true; if (!bezig || bezig.n !== n) bezig = { n, l: maak(heel) }; const t = performance.now(); do { const q = bezig.l.next(); if (q.done) { kaarten[n] = q.value; bezig = null; return true; } } while (performance.now() - t < ms); return false; };

  // ---- Gloop zoals hij daar lag: laag en breed, precies in de kom
  const CX = KOM.x, CY = KOM.y * PLET, RX = KOM.r + 1, RY = RX * PLET, TOP = 94; let lijf = null, stuk = null, half = {};
  const maaklijf = () => { const t = ['#6a1862', '#8f2478', '#b8378c', '#e0509c', '#f56caa', '#ff8fc0', '#ffbcd6'].map(K), p = new D.Doek(270, 190), cx = 135, cy = 100;
    for (let y = -TOP; y <= RY; y++) for (let x = -RX; x <= RX; x++) { const ry = y < 0 ? TOP : RY, q = Math.hypot(x / RX, y / ry); if (q > 1) continue; const nz = Math.sqrt(1 - q * q), li = x / RX * .34 - y / ry * .52 + nz * .6 + .06, i = klem(Math.floor(li * 7 + ((x + y) & 1 ? .12 : -.12)), 0, 6); p.set(cx + x, cy + y, t[q > .985 ? 0 : i], q > .97 ? 255 : 222); }
    const glans = (x, y, a, b, k) => { for (let j = -b; j <= b; j++) for (let i = -a; i <= a; i++) if ((i / a) ** 2 + (j / b) ** 2 <= 1) p.set(cx + x + i + (j * -.9 | 0), cy + y + j, k); }; glans(56, -62, 15, 5, '#fff0f6'); glans(80, -42, 5, 3, '#ffd0e2');
    return p.klaar(); };
  // het stuk dat loslaat: alles wat in het ene beeld wel staat en in het andere niet
  const maakstuk = () => { const a = kaarten[1].c.getContext('2d').getImageData(0, 0, W, H), b = kaarten[0].c.getContext('2d').getImageData(0, 0, W, H).data, d = a.data; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = (y * W + x) * 4, licht = d[i] + d[i + 1] + d[i + 2]; if (Math.abs(d[i] - b[i]) + Math.abs(d[i + 1] - b[i + 1]) + Math.abs(d[i + 2] - b[i + 2]) < 12 || licht < 400 || x < 230 || x > 410 || y < 100 || y > 262 || d[i] - d[i + 1] > 70) d[i + 3] = 0; } const c = D.mk(W, H); c.getContext('2d').putImageData(a, 0, 0); return c; };

  // ---- letters op hele spelpixels, net als in het luik
  const letters = new Map(), meet = D.mk(4, 4).getContext('2d'), FONT = `${56 / 3}px J10, monospace`, breed = t => { meet.font = FONT; return Math.ceil(meet.measureText(t).width); };
  const schrijf = (g, t, x, y, kl) => { const k = t + kl; let c = letters.get(k); if (!c) { c = D.mk(breed(t) + 2, 16); const q = c.getContext('2d'); q.font = FONT; q.textBaseline = 'alphabetic'; q.fillText(t, 1, 11); const b = q.getImageData(0, 0, c.width, 16), v = K(kl); for (let i = 0; i < b.data.length; i += 4) { const a = b.data[i + 3] > 127; b.data[i] = v[0]; b.data[i + 1] = v[1]; b.data[i + 2] = v[2]; b.data[i + 3] = a ? 255 : 0; } q.putImageData(b, 0, 0); letters.set(k, c); } g.drawImage(c, Math.round(x), Math.round(y)); };
  const klank = n => { try { D.motor.klank[n]?.(); } catch (e) { /* geluid mag ontbreken */ } };

  // ---- het scherm. fase: kijk, lig, breek
  let o = null, fase = 'kijk', t = 0, tijd = 0, muis = null, knoppen = [], zin = null, los = 0, spat = [];
  const vetWeg = () => o.onthoud.vet === 'mee', dicht = () => { if (!P.aan) return; P.aan = false; const u = { gepast: !!o.onthoud.gepast, vet: o.onthoud.vet || 'liggen' }, f = o.klaar; o = null; f?.(u); };
  // het vrije dorp: vijf dingen om van dichtbij te bekijken. A en D: een ander ding, E: kijken
  const vrij = () => !!D.S.vrij, V7 = () => D.GESPREK.vrij7, PUNT = [['stomp', 146, 72, 24, 14], ['streep', 146, 92, 24, 10], ['vet', 306, 170, 46, 34], ['kom', 404, 232, 92, 54]]; let wijs = 0;
  const gez = () => o.onthoud.gezien ||= {}, letop = k => { gez()[k] = 1; zin = V7()[k][0][1]; zint = 0; klank(k === 'streep' ? 'feit' : 'tok'); }; let zint = 0;
  const kan = () => { const k = PUNT[wijs][0], g = gez(); return k === 'stomp' ? 'Look at the stump' : k === 'streep' ? 'Look at the edge' : k === 'vet' ? g.vet && !vetWeg() ? 'Break it off' : 'Look at the wax' : !g.kom || g.pas ? 'Look at the hollow' : 'Lie down'; };
  const doev = k => { const w = keus().find(q => q[0] === k); if (!w) return; if (w[2] === 'draai') { wijs = (wijs + (k === 'a' ? PUNT.length - 1 : 1)) % PUNT.length; zin = null; klank('kies'); return; } if (w[2] === 'weg') return dicht(); if (w[2] === 'op') { fase = 'kijk'; t = 0; zin = null; o.onthoud.gepast = 1; klank('spuug'); return; }
    if (w[1] === 'Lie down') { fase = 'lig'; t = 0; zin = null; klank('slok'); } else if (w[1] === 'Break it off') { fase = 'breek'; t = los = 0; zin = null; klank('klop'); } else letop(PUNT[wijs][0] === 'kom' && gez().pas ? 'druppel' : PUNT[wijs][0]); };
  const keus = () => vrij() ? fase === 'breek' ? [] : fase === 'lig' ? t < 1.3 ? [] : [['e', 'Get up', 'op']] : [['a', 'Back', 'draai'], ['d', 'Next', 'draai'], ['e', kan()], ['q', 'Leave', 'weg']] : fase === 'breek' ? [] : fase === 'lig' ? t < 1.3 ? [] : [['e', 'Opstaan']] : o.onthoud.gepast && !vetWeg() ? [['e', 'Losbreken'], ['r', 'Gaan liggen'], ['q', 'Laten liggen']] : [['e', 'Gaan liggen'], ['q', 'Weggaan']];
  const doe = k => { if (vrij()) return doev(k); const w = keus().find(q => q[0] === k); if (!w) return; if (w[1] === 'Gaan liggen') { fase = 'lig'; t = 0; klank('slok'); } else if (w[1] === 'Opstaan') { fase = 'kijk'; t = 0; o.onthoud.gepast = 1; klank('spuug'); } else if (w[1] === 'Losbreken') { fase = 'breek'; t = los = 0; klank('klop'); } else { if (w[1] === 'Laten liggen') o.onthoud.vet = 'liggen'; dicht(); } };
  const P = D.grotbeeld = { aan: false, zorg,
    open: q => { zorg(1, 1e9); if (q.onthoud?.vet === 'mee') zorg(0, 1e9); o = { onthoud: {}, ...q }; o.onthoud = o.onthoud || {}; P.aan = true; wijs = 0; fase = 'kijk'; t = tijd = 0; zin = null; muis = null; knoppen = []; spat = []; },
    dicht, staat: () => ({ fase, t, knoppen: keus().map(q => q[1]), onthoud: o?.onthoud }),
    stap: dt => { if (!P.aan) return; t += dt; tijd += dt; if (!vetWeg()) zorg(0, 3);
      zint += dt; if (fase === 'lig' && t > 1.1 && !zin) { if (vrij()) letop('pas'); else zin = D.LOS.n3.kom; } if (fase !== 'lig' && (!vrij() || zint > 6)) zin = null;
      if (fase === 'breek') { if (los === 0 && t > .45) { los = 1; klank('klop'); } if (los === 1 && t > .9) { los = 2; zorg(0, 1e9); klank('hersteld'); for (let i = 0; i < 26; i++) { const a = (165 + R(i, 1, 90) * 95) * RAD; spat.push({ x: CX + Math.cos(a) * RX, y: CY + Math.sin(a) * RY - 8, vx: (R(i, 2, 90) - .4) * 60, vy: -20 - R(i, 3, 90) * 60, t: 0 }); } } if (t > 2.3) { o.onthoud.vet = 'mee'; klank('slok'); fase = 'kijk'; t = 0; if (vrij()) { letop('vetmee'); return; } dicht(); return; } }
      for (const s of spat) { s.t += dt; s.vy += 190 * dt; s.x += s.vx * dt; s.y += s.vy * dt; } spat = spat.filter(s => s.t < .8); },
    toets: k => { if (k === 'e' || k === ' ' || k === 'enter') doe('e'); else if (k === 'q') doe('q'); else if (k === 'r') doe('r'); else if (vrij() && /^(a|arrowleft|w|arrowup)$/.test(k)) doe('a'); else if (vrij() && /^(d|arrowright|s|arrowdown)$/.test(k)) doe('d'); else if (k === 'escape' && fase !== 'breek') { if (fase === 'lig') { fase = 'kijk'; o.onthoud.gepast = 1; if (vrij()) return; } dicht(); } },
    muis: (x, y, soort) => { muis = [x, y]; if (soort !== 'neer') return; const q = knoppen.find(b => x > b[0] && x < b[0] + b[2] && y > b[1] && y < b[1] + b[3]); if (q) return doe(q[4]); if (vrij()) { if (fase !== 'kijk') return; const i = PUNT.findIndex(([, a, b, c, d]) => Math.abs(x - a) < c && Math.abs(y - b) < d); if (i < 0) return; if (i === wijs) return doe('e'); wijs = i; zin = null; klank('kies'); return; } if (Math.hypot((x - CX) / RX, (y - CY) / RY) < 1) { if (keus().some(q => q[1] === 'Gaan liggen')) doe(keus().find(q => q[1] === 'Gaan liggen')[0]); else doe('e'); } },
    teken: (g, W2, H2) => { if (!P.aan) return; const kaal = vetWeg() || fase === 'breek' && los === 2; g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; const b = kaarten[kaal ? 0 : 1] || kaarten[1]; g.drawImage(b.c, 0, 0);
      // het slijm glimt nog, en er valt water in de verte
      b.glim.forEach(([x, y], i) => { const q = Math.sin(tijd * 1.5 + i * 2.1); if (q < .55) return; g.fillStyle = '#ffffff'; g.fillRect(x - 1, y, 3, 1); if (q > .85) g.fillRect(x, y - 1, 1, 3); });
      for (let i = 0; i < 26; i++) { const x = (R(i, 1, 95) * W + tijd * (3 + i % 4)) % W, y = 60 + (R(i, 2, 95) * 260 + Math.sin(tijd * .5 + i) * 8), q = Math.sin(tijd * .7 + i * 2.3); if (q > .1) { g.globalAlpha = q * .35; g.fillStyle = '#d8d0ea'; g.fillRect(x | 0, y | 0, 1, 1); } } g.globalAlpha = 1;
      if (fase === 'lig') { lijf = lijf || maaklijf(); const u = klem(t / .7, 0, 1), v = glad(u), dr = Math.exp(-Math.max(0, t - .7) * 3.2) * Math.sin((t - .7) * 15) * (t > .7 ? 5 : 0) + Math.sin(tijd * 1.5) * 1.2, br = 270 * (.55 + v * .45) + dr, ho = 190 * (.75 + v * .25) - dr, x = CX + (1 - v) * 190, onder = CY + 90 - Math.sin(u * Math.PI) * 60 + (1 - v) * 70; g.drawImage(lijf, x - br / 2 | 0, onder - ho | 0, br | 0, ho | 0);
        // wat er in zijn buik zit, en zijn ogen
        const X = Math.round(x), Y = Math.round(onder - ho + 92); g.globalAlpha = .55; (D.S.buik || []).slice(0, 5).forEach((q, i) => { const c = D.SPUL[q.id]?.c; if (c) g.drawImage(c, X - 70 + i * 34 - c.width, Y + 22 + (i & 1) * 16 + Math.round(Math.sin(tijd * 1.4 + i * 2) * 2), c.width * 2, c.height * 2); }); g.globalAlpha = 1;
        const slaap = t > 3.2 || t % 2.9 < .12, kijk = t > 1.2 ? -4 : 0; for (const z of [-1, 1]) { const ex = X - 14 + z * 27, ey = Y - 34; if (slaap) { g.fillStyle = '#6a1862'; g.fillRect(ex - 11, ey + 2, 22, 3); g.fillRect(ex - 14, ey, 4, 3); g.fillRect(ex + 10, ey, 4, 3); continue; } g.fillStyle = '#6a1862'; g.fillRect(ex - 11, ey - 14, 22, 28); g.fillRect(ex - 14, ey - 10, 28, 20); g.fillStyle = '#fffdf0'; g.fillRect(ex - 10, ey - 12, 20, 24); g.fillRect(ex - 12, ey - 9, 24, 18); g.fillStyle = '#1c2440'; g.fillRect(ex - 5 + kijk, ey - 5, 11, 12); g.fillStyle = '#ffffff'; g.fillRect(ex - 3 + kijk, ey - 4, 4, 4); }
        g.fillStyle = '#6a1862'; g.fillRect(X - 22, Y - 10, 16, 3); g.fillRect(X - 25, Y - 12, 4, 3); g.fillRect(X - 7, Y - 12, 4, 3); }
      if (fase === 'breek') { if (los < 2 && !stuk && kaarten[0]) stuk = maakstuk(); if (los === 1) { g.fillStyle = '#4a2c38'; const n = klem((t - .45) * 40, 0, 16); for (let i = 0; i < n; i++) { const a = (162 + i * 6.4) * RAD, x = CX + Math.cos(a) * (RX + 21), y = (KOM.y + Math.sin(a) * (KOM.r + 21)) * PLET - 8; g.fillRect(x + R(i, 1, 9) * 4 | 0, y + R(i, 2, 9) * 5 | 0, 7, 2); g.fillRect(x + 4 | 0, y + 2 | 0, 2, 5); } }
        if (los === 2) { stuk = stuk || maakstuk(); const u = klem((t - .9) / 1.2, 0, 1), v = glad(u), s = 1 - v * .72; g.drawImage(stuk, 230, 100, 190, 170, 230 + v * 60 + (95 - 95 * s) | 0, 100 - Math.sin(u * Math.PI) * 46 + v * 210 | 0, 190 * s | 0, 170 * s | 0); } else if (los === 1 && (t * 24 | 0) & 1) g.drawImage(stuk || b.c, 230, 100, 180, 160, 231, 100, 180, 160); }
      g.fillStyle = '#f8e9c8'; for (const s of spat) g.fillRect(s.x | 0, s.y | 0, 3, 2);
      if (vrij() && fase === 'kijk') { const [, x, y, b, h] = PUNT[wijs], u = Math.sin(tijd * 4) > 0 ? 1 : 0, L = 9; for (const [k, z] of [['#1c0d22', 1], ['#ffd860', 0]]) { g.fillStyle = k; for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const X = x + sx * (b + u) + z, Y = y + sy * (h + u) + z; g.fillRect(sx < 0 ? X : X - L, Y, L + 2, 2); g.fillRect(X, sy < 0 ? Y : Y - L, 2, L + 2); } } }
      if (zin && vrij()) { const w = breed(zin), x = W / 2 - w / 2 | 0, y = 304; g.fillStyle = '#1c0d22'; g.fillRect(x - 11, y - 2, w + 22, 23); g.fillStyle = '#f0d8a4'; g.fillRect(x - 9, y, w + 18, 19); schrijf(g, zin, x, y + 2, '#4a2412'); }
      else if (zin) { const w = breed(zin), x = CX - 14 - w / 2 | 0; g.fillStyle = '#1c0d22'; g.fillRect(x - 9, 100, w + 18, 19); g.fillStyle = '#f0d8a4'; g.fillRect(x - 8, 101, w + 16, 17); g.fillStyle = '#1c0d22'; g.fillRect(CX - 17, 119, 7, 2); g.fillRect(CX - 15, 121, 3, 2); schrijf(g, zin, x, 102, '#4a2412'); }
      // onderin wat je kunt doen
      const l = keus(); knoppen = []; let br = -8; for (const q of l) br += breed(q[1]) + 38; let x = W / 2 - br / 2 | 0; for (const [k, w] of l) { const n = breed(w) + 30, y = 334; g.fillStyle = 'rgba(28,13,34,.86)'; g.fillRect(x, y, n, 19); g.fillStyle = '#ffd860'; g.fillRect(x + 4, y + 3, 15, 13); g.fillStyle = '#b06a28'; g.fillRect(x + 4, y + 14, 15, 2); schrijf(g, k.toUpperCase(), x + 11 - breed(k.toUpperCase()) / 2, y + 2, '#4a2412'); schrijf(g, w, x + 24, y + 3, '#fff0cc'); knoppen.push([x, y, n, 19, k]); x += n + 8; }
      if (muis) { const [a, c] = muis.map(Math.round); g.fillStyle = '#1c0d22'; for (let i = 0; i < 9; i++) g.fillRect(a, c + i, 9 - i + 1, 1); g.fillStyle = '#fff8ec'; for (let i = 1; i < 7; i++) g.fillRect(a + 1, c + i, 7 - i, 1); } } };
  if (!D.motor.SCHERMEN.includes('grotbeeld')) D.motor.SCHERMEN.push('grotbeeld');
})();
