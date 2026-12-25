// Geluid voor Gloop. Gemaakt met bouw.sh, niet met de hand wijzigen.
(() => { 'use strict';
// Geluid voor Gloop: alles wordt berekend, er zitten geen opnames of muziek van anderen in.
// Kern: bouwstenen, notenschrift en de lijsten waarin instrumenten, stukken en effecten zich aanmelden.
const G = {}; G.SR = 44100; G.TAU = Math.PI * 2;
G.instr = {}; G.stukken = {}; G.fx = {}; G.omgeving = {};
G.hz = m => 440 * 2 ** ((m - 69) / 12);
G.leeg = sec => new Float32Array(Math.max(1, Math.ceil(sec * G.SR)));
G.rng = zaad => { let a = zaad >>> 0 || 1; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
G.zaad = s => { let h = 2166136261; for (const c of String(s)) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return h >>> 0; };
// Tweede-orde filter (rbj). soort: lp, hp, bp, piek. Geeft een functie die monster voor monster filtert.
G.filter = (soort, f, q = .707, db = 0) => {
  let a0, a1, a2, b0, b1, b2, x1 = 0, x2 = 0, y1 = 0, y2 = 0;
  const zet = (fr, qq = q) => {
    const w = G.TAU * Math.min(fr, G.SR * .45) / G.SR, c = Math.cos(w), s = Math.sin(w) / (2 * qq), A = 10 ** (db / 40);
    if (soort === 'lp') { b1 = 1 - c; b0 = b2 = b1 / 2; } else if (soort === 'hp') { b1 = -1 - c; b0 = b2 = (1 + c) / 2; } else if (soort === 'bp') { b0 = s; b1 = 0; b2 = -s; } else { b0 = 1 + s * A; b1 = -2 * c; b2 = 1 - s * A; }
    if (soort === 'piek') { a0 = 1 + s / A; a1 = -2 * c; a2 = 1 - s / A; } else { a0 = 1 + s; a1 = -2 * c; a2 = 1 - s; }
    b0 /= a0; b1 /= a0; b2 /= a0; a1 /= a0; a2 /= a0;
  };
  zet(f);
  const doe = x => { const y = b0 * x + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2; x2 = x1; x1 = x; y2 = y1; y1 = y; return y; };
  doe.zet = zet; return doe;
};
// Omhulling: aanzet, uitsterven naar houd, loslaten. Tijden in seconden, duur is het moment van loslaten.
G.adsr = (t, duur, a, d, s, r) => { const e = t < a ? t / a : t < a + d ? 1 - (1 - s) * (t - a) / d : s; if (t < duur) return e; const bij = duur < a ? duur / a : duur < a + d ? 1 - (1 - s) * (duur - a) / d : s; return Math.max(0, bij * (1 - (t - duur) / r)); };
// Laatste stukje naar nul, zodat niets tikt. Haalt ook gelijkspanning weg.
G.rond = (b, begin = .001, eind = .01) => {
  let g = 0; for (const x of b) g += x; g /= b.length; const p = begin * G.SR | 0, q = Math.min(b.length, eind * G.SR | 0);
  for (let i = 0; i < b.length; i++) b[i] -= g; for (let i = 0; i < p; i++) b[i] *= i / p; for (let i = 0; i < q; i++) b[b.length - 1 - i] *= i / q; return b;
};
// Zet de piek op een vaste hoogte.
G.piek = (b, naar = .8) => { let m = 0; const l = Array.isArray(b) ? b : [b]; for (const c of l) for (const x of c) m = Math.max(m, Math.abs(x)); if (m > 0) for (const c of l) for (let i = 0; i < c.length; i++) c[i] *= naar / m; return b; };
G.erbij = (doel, bron, sec = 0, v = 1) => { const o = Math.round(sec * G.SR); for (let i = 0; i < bron.length && i + o < doel.length; i++) if (i + o >= 0) doel[i + o] += bron[i] * v; return doel; };
// Maakt een naadloze lus door het eind (naad seconden) door het begin te mengen. Geeft een buffer die naad korter is.
G.lus = (b, naad = 1) => { const n = naad * G.SR | 0, L = b.length - n, u = b.slice(0, L); for (let i = 0; i < n; i++) { const k = i / n; u[i] = b[i] * Math.sin(k * Math.PI / 2) + b[L + i] * Math.cos(k * Math.PI / 2); } return u; };

// Notenschrift. 'd4' is de d boven de middelste c (midi 62), 'eb3', 'f#5'.
const TOON = { c: 0, d: 2, e: 4, f: 5, g: 7, a: 9, b: 11 };
G.midi = s => { if (typeof s === 'number') return s; const m = /^([a-g])([b#]?)(-?\d)$/.exec(s); if (!m) throw new Error('geen noot: ' + s); return TOON[m[1]] + (m[2] === '#' ? 1 : m[2] === 'b' ? -1 : 0) + 12 * (+m[3] + 1); };
// Rij noten: "d4:1 f4+a4:.5 -:1 e4:.5!" duur in tellen, - is rust, + is samen, ! is een accent, ~ is zacht.
// o: i (instrument), t (begintel), v (kracht 0..1), p (links -1 .. rechts 1), laag, kort (deel van de duur dat klinkt), o (extra voor het instrument)
G.rij = (tekst, o) => {
  let t = o.t || 0; const uit = [];
  for (const w of tekst.trim().split(/[\s|]+/)) {
    const m = /^([^:]+):([\d.]+)([!~]?)$/.exec(w); if (!m) throw new Error('fout in rij: ' + w); const d = +m[2];
    if (m[1] !== '-') for (const n of m[1].split('+')) uit.push({ t, i: o.i, n: G.midi(n), d: d * (o.kort ?? .95), v: Math.min(1, (o.v ?? .6) * (m[3] === '!' ? 1.25 : m[3] === '~' ? .7 : 1)), p: o.p || 0, laag: o.laag || 'basis', o: o.o });
    t += d;
  }
  uit.eind = t; return uit;
};
// Slagwerk als patroon: "x--x--o-" per stap, x hard, o zacht. stap in tellen.
G.slag = (patroon, o) => { const uit = []; [...patroon.replace(/[\s|]/g, '')].forEach((c, k) => { if (c !== '-') uit.push({ t: (o.t || 0) + k * (o.stap || .5), i: o.i, n: o.n ?? 60, d: o.d ?? .5, v: (o.v ?? .5) * (c === 'o' ? .55 : 1), p: o.p || 0, laag: o.laag || 'basis', o: o.o }); }); return uit; };
// Instrumenten: (midi, duur in s, kracht 0..1, rnd, opties) => Float32Array mono, 44100.
// Aangeslagen en getokkeld (gitaar, pizz, bas, piano, marimba, klokjes, hout): een som van uitstervende eigentonen,
// elk met eigen hoogte, sterkte en uitsterftijd. Geblazen en gestreken: golftabellen in vier helderheden waar de noot
// doorheen beweegt, met ruis van adem of strijkstok erover. Zo is de stemming exact en kost een noot weinig rekentijd.
// Luidheid: bij kracht .6 is de RMS van de eerste halve seconde ongeveer DOEL, voor elk instrument en elke hoogte.
(() => {
  const S = G.SR, T = G.TAU, I = G.instr, DOEL = .085;
  const klem = (x, a, b) => x < a ? a : x > b ? b : x, zacht = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
  // De speler schaalt zelf ook met de kracht, daarom hier een flauwe kromme; kracht zit vooral in de helderheid.
  const sterk = v => (klem(v, .02, 1) / .6) ** .7;
  // Boven c5 hoort het oor beter: daar iets minder.
  const hoogte = m => 10 ** (-Math.max(0, m - 72) * .075 / 20);
  const RUIS = new Float32Array(65536), R2 = G.rng(4711); for (let i = 0; i < 65536; i++) RUIS[i] = R2() * 2 - 1;
  const SIN = new Float64Array(2048); for (let i = 0; i < 2048; i++) SIN[i] = Math.sin(T * i / 2048);
  const bult = (f, f0, q) => 1 / Math.sqrt(1 + (q * (f / f0 - f0 / f)) ** 2);

  // ---- uitstervende eigentonen. l: [frequentie, sterkte, demping per seconde, fase]. Vier tegelijk, stopt als ze weg zijn.
  const tril = (b, l, g = 1) => {
    const p = l.map(([f, a, d, h = 0]) => { a *= g; const w = T * f / S, r = Math.exp(-d / S); return { n: Math.min(b.length, Math.ceil(Math.log(Math.max(1.01, Math.abs(a) / 2e-5)) / d * S)), c: 2 * r * Math.cos(w), r: -r * r, y1: a * Math.sin(h - w) / r, y2: a * Math.sin(h - 2 * w) / (r * r) }; }).filter(x => x.n > 60).sort((x, y) => y.n - x.n), nul = { n: 0, c: 0, r: 0, y1: 0, y2: 0 };
    for (let j = 0; j < p.length; j += 4) {
      const A = p[j], B = p[j + 1] || nul, C = p[j + 2] || nul, D = p[j + 3] || nul, n = A.n, ac = A.c, ar = A.r, bc = B.c, br = B.r, cc = C.c, cr = C.r, dc = D.c, dr = D.r;
      let a1 = A.y1, a2 = A.y2, b1 = B.y1, b2 = B.y2, c1 = C.y1, c2 = C.y2, d1 = D.y1, d2 = D.y2;
      for (let i = 0; i < n; i++) { const w = ac * a1 + ar * a2, x = bc * b1 + br * b2, y = cc * c1 + cr * c2, z = dc * d1 + dr * d2; a2 = a1; a1 = w; b2 = b1; b1 = x; c2 = c1; c1 = y; d2 = d1; d1 = z; b[i] += w + x + y + z; }
    }
    return b;
  };
  // RMS over de eerste halve seconde, uitgerekend uit de lijst zelf (dus los van de duur van de noot).
  // Twee tonen vlak naast elkaar tellen samen op, die gaan als paar mee.
  const maatvan = l => { let e = 0; const q = d => (1 - Math.exp(-d)) / d; l.forEach(([f, a, d], i) => { e += a * a / 2 * q(d); const w = l[i + 1]; if (w && Math.abs(w[0] - f) < 2.5) e += a * w[1] * q((d + w[2]) / 2) * Math.cos(Math.PI * .25 * Math.min(2, Math.abs(w[0] - f))); }); return Math.sqrt(e); };
  // Een kast van een halve meter straalt de laagste tonen slecht af; het oor vult de grondtoon aan uit de boventonen.
  const straal = (f, g) => f / Math.sqrt(f * f + g * g);
  // Kort stootje gefilterde ruis: vinger, vilt, hak. d is de demping per seconde.
  const stoot = (b, rnd, f, q, d, sterkte, op = 0, aan = .001) => { const bp = G.filter('bp', f, q), n = Math.min(b.length - op, Math.ceil(7 / d * S)), k = Math.max(1, aan * S), r = Math.exp(-d / S), o = rnd() * 65536 | 0; let e = sterkte * Math.sqrt(S / f * q) * .5; for (let i = 0; i < n; i++) { b[i + op] += bp(RUIS[i + o & 65535]) * e * (i < k ? i / k : 1); e *= r; } return b; };
  // Glijden voor getokkelde tonen: de band loopt in het begin te langzaam of te snel.
  const glijd = (b, o, duur) => { if (!o.glij) return b; const u = new Float32Array(b.length), tg = o.glijtijd || Math.min(.16, duur * .45); let p = 0; for (let i = 0; i < b.length; i++) { const k = p | 0, x = p - k, a = b[k - 1] || 0, c = b[k] || 0, d = b[k + 1] || 0, e = b[k + 2] || 0; u[i] = c + .5 * x * (d - a + x * (2 * a - 5 * c + 4 * d - e + x * (3 * (c - d) + e - a))); const t = i / S / tg; p += t < 1 ? 2 ** (o.glij * (1 - zacht(t)) / 12) : 1; } return u; };
  // Aanzet zonder tik, en loslaten: de hand dempt eerst het hoog en dan de rest.
  const dicht = (b, duur, aan, los) => {
    const n = aan * S | 0, van = Math.min(b.length, duur * S | 0), m = b.length - van; for (let i = 0; i < n && i < b.length; i++) b[i] *= .5 - .5 * Math.cos(Math.PI * i / n);
    let y = b[van - 1] || 0; for (let i = 0; i < m; i++) { const t = i / S / los, c = Math.max(.06, 1 - t * 1.5), k = i / m; y += c * (b[van + i] - y); b[van + i] = y * Math.exp(-2.2 * t) * (.5 + .5 * Math.cos(Math.PI * k)); }
    return b;
  };

  // ---- snaren
  // Klankkast van een gitaar: lucht rond 100, bovenblad rond 200, wat hout rond 400, daarboven aflopend.
  const kast = f => straal(f, 95) * (.42 + .55 * bult(f, 102, 3.2) + .6 * bult(f, 204, 3) + .3 * bult(f, 410, 3)) / (1 + (f / 3200) ** 2);
  const baskast = f => straal(f, 85) * (.4 + .3 * bult(f, 62, 2) + .5 * bult(f, 108, 2.5) + .7 * bult(f, 200, 1.6) + .5 * bult(f, 480, 1.4)) / (1 + (f / 2400) ** 2);
  // Het omgekeerde teken bij elke derde boventoon scheelt 2 dB piek bij dezelfde klanksterkte.
  const snaar = (m, v, o) => {
    const f = G.hz(m), l = [], B = o.stijf || 0, n0 = Math.sqrt(1 + B), top = o.top;
    for (let k = 1; k <= 70; k++) {
      const fk = f * k * Math.sqrt(1 + B * k * k) / n0; if (fk > 9000) break;
      const a = (k % 3 === 2 ? -1 : 1) * Math.sin(Math.PI * k * o.plek) / k ** (o.val || 1) * Math.exp(-((fk / top) ** (o.bocht || 1.25))) * (o.kast ? o.kast(fk) : 1); if (Math.abs(a) < 2e-4) continue;
      const d = o.d0 + o.d1 * (fk / 1000) ** 1.5;
      // twee trilrichtingen (of twee snaren): de ene sterft sneller uit, samen een levendige staart
      if (k <= (o.dubbel || 5)) { const s = o.zweef * k; l.push([fk - s * .4, a * .62, d * 1.45], [fk + s * .6, a * .41, d * .62]); } else l.push([fk, a, d]);
    }
    return l;
  };
  const speelSnaar = (m, duur, v, rnd, o, s, extra) => {
    const b = G.leeg(duur + s.los), l = snaar(m, v, s), g = (s.doel || DOEL) * sterk(v) * hoogte(m) / maatvan(l); tril(b, l, g); extra(b, s.doel || DOEL * 1); return dicht(glijd(b, o, duur), duur, s.aan, s.los);
  };
  I.gitaar = (m, duur, v, rnd, o = {}) => { const f = G.hz(m), q = sterk(v) * DOEL;
    return speelSnaar(m, Math.max(duur, .3), v, rnd, o, { plek: .19 + .02 * rnd(), val: .85, bocht: 1.05, top: 420 + 2100 * v + f * 1.3, d0: .85 + 1.0 * (f / 220) ** .85, d1: 2.3, zweef: .12 + f * .0002, kast, aan: .0022, los: .16 },
      b => { tril(b, [[101, q * .3, 26], [203, q * .32, 34], [396, q * .14, 60]]); stoot(b, rnd, 700 + 700 * v, .8, 170, q * (.1 + .16 * v)); }); };
  I.pizz = (m, duur, v, rnd, o = {}) => { const f = G.hz(m), q = sterk(v) * DOEL * .7;
    return speelSnaar(m, Math.max(duur, .32), v, rnd, o, { doel: DOEL * .78, plek: .23, val: .85, top: 420 + 1800 * v + f * .8, d0: 5 + 2.2 * (f / 220), d1: 9, zweef: .25, dubbel: 3, kast: x => straal(x, 110) * (.4 + .5 * bult(x, 110, 2.5) + .6 * bult(x, 220, 2.5) + .35 * bult(x, 520, 2)) / (1 + (x / 2600) ** 2), aan: .003, los: .14 },
      b => { tril(b, [[118, q * .4, 38], [226, q * .35, 45], [430, q * .15, 70]]); stoot(b, rnd, 600, .8, 130, q * .2); }); };
  I.bas = (m, duur, v, rnd, o = {}) => { const f = G.hz(m), q = sterk(v) * DOEL;
    return speelSnaar(m, Math.max(duur, .22), v, rnd, o, { doel: DOEL * 1.2, plek: .17, val: .55, top: 420 + 1500 * v + f, d0: 1.7 + 1.1 * (f / 80), d1: 5.5, zweef: .1, dubbel: 4, stijf: .00006, kast: baskast, aan: .005, los: .13 },
      b => { tril(b, [[66, q * .3, 30], [112, q * .3, 34], [187, q * .2, 45]]); stoot(b, rnd, 520 + 400 * v, .7, 90, q * (.16 + .2 * v)); }); };
  I.piano = (m, duur, v, rnd, o = {}) => { const f = G.hz(m), q = sterk(v) * DOEL;
    return speelSnaar(m, Math.max(duur, .15), v, rnd, o, { plek: .118, val: .55, bocht: 1.05, top: 240 + 1300 * v ** 1.1 + f * 1.1, d0: .55 + .95 * (f / 220) ** .8, d1: 2, zweef: .1 + f * .00035, dubbel: 9, stijf: .00022 * 2 ** (Math.abs(m - 45) / 11), kast: x => (.6 + .4 * bult(x, 130, 1.2)) / (1 + (x / 2600) ** 2) * (x < 90 ? .55 + .45 * x / 90 : 1) * straal(x, 60), aan: .0045, los: .2 },
      b => { tril(b, [[88, q * .28, 48], [171, q * .2, 60], [297, q * .1, 85]]); stoot(b, rnd, 420, .7, 95, q * .3); stoot(b, rnd, 1100, 1, 260, q * .1 * v, S * .006 | 0); }); };

  // ---- staven en klokken: klinken uit, wat de duur ook is
  const staaf = (m, duur, v, rnd, l, los, aan, extra) => { const b = G.leeg(los), g = DOEL * sterk(v) * hoogte(m) / maatvan(l); tril(b, l, g); extra && extra(b, DOEL * sterk(v)); return dicht(b, los - .12, aan, .12); };
  I.marimba = (m, duur, v, rnd) => { const f = G.hz(m), h = (f / 262) ** .55, d = 4.2 * h, x = .5 + v * .8;
    return staaf(m, duur, v, rnd, [[f, 1, d], [f * 1.0009, .25, d * .55], [f * 3.98, .75 * x * Math.exp(-f / 260), d * 3.6], [f * 9.6, .3 * x * x * Math.exp(-f / 170), d * 9]], klem(7 / d, .5, 2.2), .0028,
      (b, q) => { stoot(b, rnd, 380 + f * .8, .9, 110, q * .4); tril(b, [[166, q * .22, 50], [342, q * .14, 70]]); }); };
  I.klokjes = (m, duur, v, rnd) => { const f = G.hz(m), d = 2.6 * (f / 1046) ** .5;
    return staaf(m, duur, v, rnd, [[f - .08, .85, d], [f + .5, .17, d * .8], [f * 2.003, .1 + .08 * v, d * 2.2], [f * 3.01, (.05 + .12 * v) * Math.exp(-f / 2600), d * 3.4], [f * .5, .05, d * 1.6]], klem(6 / d, 1.2, 2.6), .006, null); };

  // ---- golftabellen: spectrum(h, frequentie, helderheid 0..1) => sterkte. Vier tabellen, even hard, zelfde fasen.
  const N = 2048, tabellen = new Map();
  const tabel = (naam, m, spectrum) => {
    const k = naam + m; let t = tabellen.get(k); if (t) return t; const f = G.hz(m), n = Math.min(64, Math.max(1, Math.floor(8500 / f))), r = G.rng(G.zaad(naam)), fase = Array.from({ length: n + 1 }, () => r() * N | 0); fase[1] = 0;
    const a = [0, 1, 2, 3].map(z => { const l = [0]; let e = 0; for (let h = 1; h <= n; h++) { const x = spectrum(h, f * h, z / 3); l.push(x); e += x * x / 2; } e = Math.sqrt(e); return l.map(x => x / e); });
    const [A, B, C, D] = t = a.map(() => new Float32Array(N + 1));
    for (let h = 1; h <= n; h++) { const x = a[0][h], y = a[1][h], z = a[2][h], q = a[3][h], p = fase[h]; if (Math.max(x, y, z, q) > 8e-4) for (let i = 0; i < N; i++) { const w = SIN[i * h + p & 2047]; A[i] += x * w; B[i] += y * w; C[i] += z * w; D[i] += q * w; } }
    for (const b of t) b[N] = b[0];
    tabellen.set(k, t); return t;
  };
  // Langzaam dwalende waarde tussen -1 en 1: geen speler houdt een toon doodstil.
  const dwaal = (rnd, sec) => { const w = Array.from({ length: 64 }, () => rnd() * 2 - 1); return t => { const x = t / sec, i = x | 0, k = zacht(x - i); return w[i & 63] * (1 - k) + w[i + 1 & 63] * k; }; };
  const BL = 32;
  // o: tab, stemmen [[cent, sterkte]], aan, los, helder, vib (cent), vibhz, na (wanneer vibrato komt), trem, bij (inzakken of zwellen), ruis {f, q, v, inzet}, dwaal (cent)
  const golf = (m, duur, v, rnd, opt, o) => {
    duur = Math.max(duur, .06); const f = G.hz(m), len = Math.ceil((duur + o.los) * S), b = new Float32Array(len), nb = Math.ceil(len / BL) + 1, amp = new Float32Array(nb), hel = new Float32Array(nb), stap = new Float64Array(nb), aan = Math.min(o.aan, duur * .6);
    const d1 = dwaal(rnd, .13), d2 = dwaal(rnd, .21), g = DOEL * (o.niveau || 1) * sterk(v) * hoogte(m), tg = opt.glijtijd || Math.min(o.glijtijd || .15, duur * .5), glij = opt.glij || 0, vf = T * (o.vibhz || 5) * (.96 + .08 * rnd());
    for (let i = 0; i < nb; i++) {
      const t = i * BL / S, k = Math.min(t, duur), in_ = zacht(k / aan), uit = t > duur ? klem(1 - (t - duur) / o.los, 0, 1) : 1, vd = zacht((t - o.na) / .45), vs = Math.sin(vf * t);
      const c = o.vib * vd * vs + (o.dwaal || 1.5) * d1(t) + (o.schep || 0) * (1 - zacht(t / (aan * 1.2)));
      stap[i] = f * 2 ** (c / 1200 + (glij && t < tg ? glij * (1 - zacht(t / tg)) / 12 : 0)) * N / S;
      const zwel = 1 + (o.zwel || 0) * (zacht(k / Math.max(.5, duur * .55)) - .5);
      amp[i] = g * in_ * uit * uit * (3 - 2 * uit) * zwel * (1 + (o.trem || .03) * d2(t) + (o.vibam || 0) * vd * vs);
      hel[i] = klem((o.helder + (o.lucht || .06) * d2(t) + (o.vibam || 0) * vd * vs) * (.35 + .65 * in_) * (.4 + .6 * uit) * (.8 + .2 * zwel), 0, 1) * 2.999;
    }
    for (const [cent, st] of o.stemmen || [[0, 1]]) {
      const q = 2 ** (cent / 1200); let p = o.stemmen ? rnd() * N * .12 : 0;
      for (let j = 0, i = 0; j < nb - 1; j++) {
        const z = hel[j] | 0, A = o.tab[z], B = o.tab[z + 1]; let x = hel[j] - z, a = amp[j] * st, s = stap[j] * q; const dx = (hel[j + 1] - hel[j]) / BL, da = (amp[j + 1] - amp[j]) * st / BL, ds = (stap[j + 1] - stap[j]) * q / BL, e = Math.min(len, i + BL);
        for (; i < e; i++) { const n = p | 0, w = p - n, y = A[n] + w * (A[n + 1] - A[n]), y2 = B[n] + w * (B[n + 1] - B[n]); b[i] += a * (y + x * (y2 - y)); a += da; x += dx; s += ds; p += s; if (p >= N) p -= N; }
      }
    }
    if (o.ruis) { // ruis van adem of stok, volgt de klank en is bij de inzet sterker
      const r = o.ruis, bp = G.filter('bp', Math.min(r.f, 5000), r.q), h = rnd() * 65536 | 0, nv = r.v * Math.sqrt(S / r.f * r.q) * .8; let vorig = 0;
      for (let j = 0, i = 0; j < nb - 1; j++) { const t = i / S, k = 1 + r.inzet * Math.exp(-t / (aan * .6)), d = Math.min(1, t / .012); const naar = nv * k * d * (amp[j] * .85 + g * .15 * d * (t < duur ? 1 : klem(1 - (t - duur) / o.los, 0, 1))), e = Math.min(len, i + BL), da = (naar - vorig) / BL; for (; i < e; i++) { vorig += da; b[i] += bp(RUIS[i + h & 65535]) * vorig; } vorig = naar; }
    }
    const nl = Math.min(len, 130); for (let i = 0; i < nl; i++) b[len - 1 - i] *= i / nl; return b;
  };
  const af = (f, fc, orde) => 1 / (1 + (f / fc) ** orde);

  const cellokast = f => .45 + .5 * bult(f, 105, 3) + .7 * bult(f, 190, 3) + .4 * bult(f, 290, 4) + .55 * bult(f, 500, 2.5) + .3 * bult(f, 1250, 2.2);
  I.cello = (m, duur, v, rnd, o = {}) => golf(m, duur, v, rnd, o, { tab: tabel('cello', m, (h, f, z) => cellokast(f) / h ** .95 * af(f, 750 + 2100 * z, 2.6)), aan: .15 - .05 * v, los: .15, helder: .12 + .8 * v, vib: 13, vibhz: 5.3, na: .28, vibam: .07, zwel: .22, trem: .05, dwaal: 2, niveau: 1.17, glijtijd: .17, ruis: { f: 1500 + 600 * v, q: .6, v: .05 + .02 * v, inzet: 2.2 } });
  I.zaag = (m, duur, v, rnd, o = {}) => golf(m, duur, v, rnd, { glij: -.35, ...o }, { tab: tabel('zaag', m, (h, f, z) => h === 1 ? 1 : h > 4 ? 0 : (.05 + .55 * z * z) / h ** 1.6), aan: .19, los: .3, helder: .2 + .7 * v, vib: 24, vibhz: 5.6, na: .22, vibam: .06, zwel: .25, dwaal: 2.5, niveau: 1.28, glijtijd: .2, ruis: { f: G.hz(m) * 1.5, q: 1.2, v: .025, inzet: 2 } });
  // Riet op een dichte buis: oneven boventonen, de even komen pas boven de grens van de toongaten.
  const riet = grens => (h, f, z) => straal(f, 110) * (h & 1 ? 1 : .05 + .5 * klem((f - grens) / (grens * 1.5), 0, 1)) / h ** (.85 - .25 * z) * af(f, grens * (.5 + 1.15 * z), 2.8);
  I.klarinet = (m, duur, v, rnd, o = {}) => golf(m, duur, v, rnd, o, { tab: tabel('klarinet', m, riet(1500)), aan: .05, los: .09, helder: .08 + .75 * v, vib: 3.5, vibhz: 4.7, na: .6, vibam: .025, zwel: .18, schep: -14, trem: .035, niveau: 1.03, ruis: { f: 1700, q: .5, v: .035 - .012 * v, inzet: 2.5 } });
  I.basklarinet = (m, duur, v, rnd, o = {}) => golf(m, duur, v, rnd, o, { tab: tabel('basklarinet', m, riet(950)), aan: .06, los: .1, helder: .1 + .75 * v, vib: 2.5, vibhz: 4.4, na: .7, vibam: .02, zwel: .18, schep: -12, trem: .04, niveau: 1.05, glijtijd: .17, ruis: { f: 1100, q: .5, v: .045 - .015 * v, inzet: 2.5 } });
  const balgriet = (grens, val) => (h, f, z) => straal(f, 100) * (h === 1 ? .8 : 1) / h ** val * (.7 + .5 * bult(f, 480, 1.5) + .3 * bult(f, 1150, 2)) * af(f, grens * (.55 + .9 * z), 2.6);
  const zweving = (m, hz) => klem(hz / G.hz(m) * 1731, 2, 7);
  I.accordeon = (m, duur, v, rnd, o = {}) => { const c = zweving(m, .85); return golf(m, duur, v, rnd, o, { tab: tabel('accordeon', m, balgriet(1500, .8)), stemmen: [[-c * .3, .85], [c * 1.35, .42]], aan: .055, los: .08, helder: .15 + .65 * v, vib: 0, na: 9, zwel: .25, trem: .05, dwaal: .7, niveau: 1.12, ruis: { f: 1300, q: .5, v: .018, inzet: 2 } }); };
  I.harmonium = (m, duur, v, rnd, o = {}) => { const c = zweving(m, .35); return golf(m, duur, v, rnd, o, { tab: tabel('harmonium', m, balgriet(750, 1)), stemmen: [[-.4, .9], [c * 1.9, .28]], aan: .11, los: .16, helder: .1 + .5 * v, vib: 0, na: 9, zwel: .12, trem: .09, dwaal: 1.2, niveau: 1.1, ruis: { f: 600, q: .5, v: .04, inzet: 1 } }); };

  // ---- slagwerk. hard: RMS van het luidste stukje van 60 ms bij kracht .6
  const hard = (b, v, naar) => { const n = .06 * S | 0; let e = 0, m = 0; for (let i = 0; i < b.length; i++) { e += b[i] * b[i]; if (i >= n) e -= b[i - n] * b[i - n]; if (e > m) m = e; } const g = naar * (v / .6) ** .7 / Math.sqrt(m / n || 1); for (let i = 0; i < b.length; i++) b[i] *= g; return b; };
  const los = (r, x, k) => x * (1 + (r() - .5) * k);
  // Brush: draden die over het vel vegen, zwelt aan en trekt weg.
  I.veeg = (m, duur, v, rnd) => {
    const L = klem(duur, .16, .6), b = G.leeg(L + .06), n = b.length, bp = G.filter('bp', 1900, .55), lp = G.filter('lp', 2900 + 1800 * v, .6), hp = G.filter('hp', 380), top = los(rnd, .36, .3), h = rnd() * 65536 | 0; let kor = 0, y = 0, laag = 0;
    for (let i = 0; i < n; i++) { const x = i / n, e = (x < top ? zacht(x / top) : zacht((1 - x) / (1 - top)) ** 1.6), w = RUIS[i + h & 65535]; if (!(i & 63)) { bp.zet(1150 + 1000 * Math.sin(Math.PI * Math.min(1, x * 1.25)) + 500 * v); if (rnd() < .3) kor = .5 + rnd(); } y += (kor - y) * .01; laag += (w - laag) * .03; b[i] = hp(lp(bp(w) * (.65 + .5 * y) + laag * .5)) * e; }
    return hard(b, v, .06);
  };
  // Houten rand van een trom.
  I.tik = (m, duur, v, rnd) => { const b = G.leeg(.16), k = los(rnd, 1, .05), h = .35 + v; tril(b, [[372 * k, .5, 62], [815 * k, 1, 78], [1290 * k, .55 * h, 105], [1905 * k, .4 * h, 150], [2740 * k, .16 * h * h, 230]]); stoot(b, rnd, 1500, .8, 420, .35 * h); return dicht(hard(b, v, .06), .12, .0012, .04); };
  // Zachte grote trom: vel dat na de klap iets zakt, vilten klopper.
  I.bom = (m, duur, v, rnd) => { const b = G.leeg(.75), f = los(rnd, 52, .04); let p = 0, p2 = 0, a = 1, a2 = .45, z = .25 + .25 * v; const ra = Math.exp(-7.5 / S), rb = Math.exp(-14 / S), rz = Math.exp(-28 / S), w = 2048 * f / S; for (let i = 0; i < b.length; i++) { p += w * (1 + z); p2 += w * 1.594 * (1 + z); b[i] = SIN[p & 2047] * a + SIN[p2 & 2047] * a2; a *= ra; a2 *= rb; z *= rz; } tril(b, [[f * 2.14, .22, 22], [f * 2.65, .16 + .1 * v, 30], [f * 3.5, .1 + .1 * v, 42]]); stoot(b, rnd, 260 + 260 * v, .6, 75, .25 + .3 * v); return dicht(hard(b, v, .15), .6, .004, .15); };
  // Zaadjes in een kalebas: losse tikjes, heen en iets zachter terug.
  I.shaker = (m, duur, v, rnd) => { const b = G.leeg(.15), n = b.length, bp = G.filter('bp', los(rnd, 3500 + 1100 * v, .08), .9), bp2 = G.filter('bp', 2100, .8), lp = G.filter('lp', 5200 + 2200 * v); let e = 0; for (let i = 0; i < n; i++) { const t = i / S, dr = zacht(t / .045) * Math.exp(-Math.max(0, t - .045) * 42) + .1 * Math.exp(-(((t - .1) / .015) ** 2)); if (rnd() < .035) e += rnd() * dr; e *= .985; const w = e * (rnd() * 2 - 1); b[i] = lp(bp(w) + .5 * bp2(w)); } return dicht(hard(b, v, .04), .125, .002, .025); };
  // Voet op een houten vloer: doffe planken, hak met een beetje hout.
  I.stamp = (m, duur, v, rnd) => { const b = G.leeg(.4), k = los(rnd, 1, .06); tril(b, [[74 * k, 1, 19], [118 * k, .8, 26], [187 * k, .5, 36], [305 * k, .3 + .15 * v, 55], [520 * k, .12 + .14 * v, 85]]); stoot(b, rnd, 330, .6, 85, .5 + .3 * v); stoot(b, rnd, 1000, .8, 300, .2 * v, S * .004 | 0); return dicht(hard(b, v, .12), .3, .003, .1); };
})();
// Dagmuziek, door Thijs gekozen op 25 december. Tempo 116 (de rustige versie, dagrustig, had 84), en de brushes zitten nu in de basis: in het begin van het spel staat laag heel dicht.
// Het tempo komt van de begeleiding (gitaar in groepjes van 3 3 2, lopende bas), de melodie blijft lang en laag. Zo wordt het vlot zonder te huppelen.
// Vorm in maten: opmaat 4, A 8 (basklarinet), A' 8 (cello), B 8 (klarinet), adem 4, C 8 (basklarinet), A'' 8 (klarinet), B' 8, slot 4. Samen 60.
(() => {
  const N = [], zet = l => N.push(...l), HEEL = { laag: 'heel' };
  // Akkoord: drie gitaarstemmen, grondtoon en de tweede bastoon
  const K = {
    dm: ['a3 d4 f4', 'd2', 'a2'], dmc: ['a3 d4 f4', 'c2', 'a2'], bb7: ['ab3 d4 f4', 'bb1', 'f2'], bb: ['bb3 d4 f4', 'bb1', 'f2'], g: ['b3 d4 g4', 'g1', 'd2'], gb: ['b3 d4 g4', 'b1', 'd2'],
    f: ['a3 c4 f4', 'f2', 'c2'], fa: ['a3 c4 f4', 'a1', 'c2'], c: ['g3 c4 e4', 'c2', 'g2'], gm: ['bb3 d4 g4', 'g1', 'd2'], eb: ['bb3 eb4 g4', 'eb2', 'bb1'], a: ['a3 c#4 e4', 'a1', 'e2'], a4: ['a3 d4 e4', 'a1', 'e2']
  };
  // Volgorde van de stemmen per achtste; het accent valt op 1, 2-en en 4. Afgewisseld, zodat het geen machine wordt.
  const GREEP = [[0, 1, 2, 0, 1, 2, 0, 1], [0, 2, 1, 0, 2, 1, 2, 1], [0, 1, 2, 1, 0, 2, 1, -1]], ACC = [1, .62, .7, .95, .62, .7, .9, .6];
  const gitaar = (maat, akk, v = .36) => akk.forEach((a, k) => { const s = K[a][0].split(' '); GREEP[(maat + k) % 4 === 3 ? 2 : (maat + k) % 2].forEach((g, j) => { if (g >= 0) N.push({ t: (maat + k - 1) * 4 + j * .5, i: 'gitaar', n: G.midi(s[g]), d: .8, v: v * ACC[j], p: -.28, laag: 'basis' }); }); });
  // Bas: grondtoon, tweede toon op 2-en, en op tel 4 een stap naar het volgende akkoord toe
  const bas = (maat, akk, v = .5) => akk.forEach((a, k) => { const t = (maat + k - 1) * 4, w = G.midi(K[a][1]), d = G.midi(K[a][2]), n = G.midi(K[akk[k + 1] || 'dm'][1]), stap = n === w ? d : a[0] === 'a' && n % 12 === 2 ? n - 1 : n > w ? n - 2 : n + 2; [[0, w, 1.35, 1], [1.5, d, 1.35, .8], [3, stap, .85, .75]].forEach(([q, m, l, f]) => N.push({ t: t + q, i: 'bas', n: m, d: l, v: v * f, p: -.05, laag: 'basis' })); });
  const wijs = (i, maat, tekst, v, p, meer = {}) => zet(G.rij(tekst, { i, t: (maat - 1) * 4, v, p, kort: .96, ...meer }));
  const slag = (i, maat, aantal, patroon, v, p, meer = {}) => { for (let k = 0; k < aantal; k++) zet(G.slag(patroon, { i, t: (maat + k - 1) * 4, stap: .5, d: .3, n: 60 + k % 3, v, p, ...meer })); };
  const ritme = (maat, aantal, v = 1) => { slag('veeg', maat, aantal, 'xoxooxxo', .4 * v, .4); slag('tik', maat, aantal, '--x---x-', .26 * v, .3); slag('bom', maat, aantal, 'x--o----', .34 * v, 0); };

  const A = ['dm', 'dmc', 'bb7', 'g', 'dm', 'fa', 'gm', 'a'], B = ['bb', 'f', 'c', 'dm', 'bb', 'fa', 'gm', 'a'], C = ['gm', 'gm', 'dm', 'dm', 'eb', 'eb', 'a4', 'a'];
  const thema = o => ['d f e', 'a', 'ab g', 'f d', 'd f e', 'c', 'bb a g', 'a'].map((x, k) => { const n = x.split(' ').map(q => q + (q === 'c' ? o + 1 : o)); return n.length === 3 ? `${n[0]}:1.5 ${n[1]}:1.5 ${n[2]}:1` : k === 1 || k === 5 ? `${n[0]}:3 -:1` : k === 2 ? `${n[0]}:1.5 ${n[1]}:2.5` : k === 3 ? `${n[0]}:1 ${n[1]}:1.5 -:1.5` : `${n[0]}:2 -:2`; });
  // de as glijdt naar de g
  const glijd = van => { for (let k = van; k < N.length; k++) if (N[k].n % 12 === 7 && N[k - 1]?.n - N[k].n === 1 && N[k - 1].i === N[k].i) N[k].o = { glij: 1 }; };
  const zing = (i, maat, o, v, p) => { const k = N.length; wijs(i, maat, thema(o).join(' | '), v, p); glijd(k + 1); };

  // Opmaat: gitaar alleen, dan bas, dan de brushes
  gitaar(1, ['dm', 'dm', 'dmc', 'a4'], .34); bas(3, ['dmc', 'a4'], .46); slag('veeg', 3, 2, 'xoxooxxo', .28, .4);
  // A
  gitaar(5, A); bas(5, A); ritme(5, 8, .85); zing('basklarinet', 5, 3, .56, .22);
  // A': cello neemt over, de basklarinet vult alleen de gaten
  gitaar(13, A); bas(13, A, .52); ritme(13, 7); slag('veeg', 20, 1, 'x---o---', .4, .4); zing('cello', 13, 3, .56, .12);
  wijs('basklarinet', 13, '-:4 | -:3 f3:.5 e3:.5 | -:4 | -:2.5 b2:.5 d3:1 | -:4 | -:3 a3:.5 g3:.5 | -:4 | -:2 e3:.5 c#3:.5 a2:1', .42, .4);
  // B: open, de klarinet boven alles uit
  gitaar(21, B); bas(21, B, .54); ritme(21, 8);
  wijs('klarinet', 21, 'd5:3 c5:.5 d5:.5 | c5:1.5 a4:2.5 | g4:1.5 c5:1.5 e5:1 | d5:3 -:1 | d5:1.5 f5:2.5 | c5:1.5 a4:2.5 | bb4:1.5 a4:1.5 g4:1 | e4:2 -:2', .46, .15);
  // Adem: alleen een ostinate bas en de brushes, en een droge aantekening van de gitaar
  wijs('bas', 29, 'd2:1.5 d2:1.5 c2:1 | d2:1.5 d2:1.5 f2:1 | d2:1.5 d2:1.5 c2:1 | a1:1.5 a1:1.5 -:1', .5, -.05); slag('veeg', 29, 4, 'xo-xo-x-', .3, .4);
  wijs('gitaar', 30, '-:2 a4:.5 ab4:.5 g4:1 | -:4 | -:2 e4:.5 c#4:.5 a3:1', .44, -.28);
  // C: lager en ernstiger. In maat 35 en 36 loopt het thema van Moes voorbij (a e g d)
  gitaar(33, C, .34); bas(33, C); ritme(33, 8, .8);
  wijs('basklarinet', 33, 'bb3:1.5 a3:1.5 g3:1 | d3:3 -:1 | a3:1.5 e3:1.5 g3:1 | d3:3 -:1 | g3:1.5 bb3:1.5 d4:1 | eb4:1.5 d4:1.5 bb3:1 | a3:2 g3:2 | e3:3 -:1', .54, .22);
  wijs('cello', 34, '-:2 g2:2 | -:4 | -:2 a2:2 | bb2:4 | g2:4 | a2:4', .4, .05);
  // A'': thema hoog, cello eronder als lange lijn
  gitaar(41, A, .38); bas(41, A, .54); ritme(41, 8); zing('klarinet', 41, 4, .48, .15);
  wijs('cello', 41, 'a3:4 | f3:4 | f3:4 | d3:3 -:1 | a3:4 | a3:3 f3:1 | d3:3 e3:1 | e3:3 -:1', .4, .05);
  // B': met de cello als tweede stem
  gitaar(49, B, .38); bas(49, B, .56); ritme(49, 7); slag('veeg', 56, 1, 'x---o---', .4, .4);
  wijs('klarinet', 49, 'd5:3 c5:.5 d5:.5 | c5:1.5 a4:2.5 | g4:1.5 c5:1.5 e5:1 | d5:3 -:1 | f5:1.5 d5:2.5 | c5:1.5 a4:2.5 | bb4:1.5 a4:1.5 g4:1 | a4:2 -:2', .5, .15);
  wijs('cello', 49, 'f3:4 | a3:4 | e3:4 | f3:3 -:1 | bb3:4 | f3:4 | d3:3 bb2:1 | c#3:2 -:2', .46, .05);
  // Slot: afbouwen tot wat er in maat 1 begint
  gitaar(57, ['dm', 'dmc', 'gb', 'a4'], .34); wijs('bas', 57, 'd2:3 -:1 | c2:3 -:1 | b1:3 -:1 | a1:3 -:1', .46, -.05); slag('veeg', 57, 2, 'xoxooxxo', .28, .4);
  wijs('basklarinet', 57, '-:2 a3:1 ab3:1 | g3:3 -:1', .42, .3);

  // Laag heel: het dorp doet weer mee. Accordeon met liggende akkoorden, een tweede gitaar en zaadjes.
  const ac = (maat, tekst, v = .3) => wijs('accordeon', maat, tekst, v, -.5, HEEL);
  const Aac = 'd4+a4:4 | f4+a4:4 | d4+f4:4 | d4+f4:3 -:1 | d4+a4:4 | c4+a4:4 | d4+g4:4 | c#4+g4:3 -:1', Bac = 'd4+f4:4 | c4+a4:4 | c4+g4:4 | d4+a4:3 -:1 | d4+f4:4 | c4+f4:4 | d4+g4:4 | c#4+e4:2 -:2';
  ac(5, Aac, .26); ac(13, Aac); ac(21, Bac); ac(33, 'd4+g4:4 | bb3+g4:4 | d4+a4:4 | d4+f4:4 | bb3+g4:4 | bb3+g4:4 | d4+a4:4 | c#4+a4:3 -:1', .28); ac(41, Aac); ac(49, Bac, .34);
  slag('shaker', 13, 16, 'oxoxoxox', .2, -.4, HEEL); slag('shaker', 41, 15, 'oxoxoxox', .22, -.4, HEEL);
  wijs('klarinet', 13, '-:4 | -:2 c5:1.5 a4:.5 | f4:4 | -:1 b4:1.5 g4:1.5 | -:4 | -:1.5 a4:.5 c5:.5 f5:1.5 | d5:3 -:1 | c#5:1.5 e5:1.5 -:1', .38, .5, HEEL);

  // De gitaar wijkt uit als een stem ernaast een halve toon verderop ligt, en laat aan het eind van A' en B' een gat vallen.
  const wringt = (e, n) => N.some(x => x.i !== 'gitaar' && x.i !== 'bas' && x.n !== 60 && x.laag === 'basis' && x.d > .4 && x.t < e.t + e.d && x.t + x.d > e.t + .05 && [1, 11].includes(Math.abs(x.n - n) % 12));
  const noten = N.filter(e => { if (e.i !== 'gitaar') return true; if ([20, 56].includes(Math.floor(e.t / 4) + 1) && e.t % 4 > 1.6) return false; if (!wringt(e, e.n)) return true; const stem = [-3, -5, 2, -4, 3, 5].map(q => e.n + q).find(n => [0, 2, 4, 5, 7, 9].includes(n % 12) && !wringt(e, n) && N.some(x => x.i === 'gitaar' && x !== e && Math.abs(x.t - e.t) < 4 && Math.floor(x.t / 4) === Math.floor(e.t / 4) && x.n % 12 === n % 12)); if (stem === undefined) return false; e.n = stem; return true; });

  G.stukken.dag = {
    titel: 'Aan het werk', uitleg: 'overdag in het dorp; laag heel gaat open naarmate er meer hersteld is',
    tempo: 116, maat: 4, lengte: 240, lus: true, galm: .14, ruimte: 'dorp', speling: .007, v: 1.3, over: 2, onthoud: true, rust: [10, 25], noten
  };
})();
// Eerste, rustige dagmuziek. Niet meer in het spel: Thijs koos op 25 december de vlottere (20-muziek-dag.js). Vorm: opmaat 4, A 8, A' 8, B 8, leegte 4, A'' 8, C 8, A''' 8. Samen 56 maten.
// De zakkende as-g van Gloop krijgt elke keer een ander akkoord: Bes7, f-klein, G en C.
// De droge grap: aan het eind van elk deel stopt iedereen, en dan komt er een te late noot. Of niet.
(() => {
  // Elke zin van vier maten zwelt iets aan en zakt weer, met de top in de derde maat.
  const adem = l => { for (const e of l) { const k = e.t / 16 % 1; e.v *= .86 + .2 * Math.sin(Math.PI * k ** 1.25); } return l; };
  const deel = maat => (tekst, o) => adem(G.rij(tekst, { t: (maat - 1) * 4, ...o }));
  const glijd = l => { l.forEach((e, k) => { const v = l[k - 1]; if (v && Math.abs(e.t - v.t - .5) < .01 && v.n % 12 === 8) e.o = { glij: v.n - e.n }; }); return l; };
  const bas = { i: 'bas', v: .52, p: -.08, kort: .92 }, bk = { i: 'basklarinet', v: .52, p: .3, kort: .93 };
  const wijs = { i: 'gitaar', v: .5, p: -.28, kort: 1.05 }, slag = { i: 'gitaar', v: .33, p: -.28, kort: .8 };
  const kl = { i: 'klarinet', v: .46, p: .14, kort: .95, laag: 'heel' }, ac = { i: 'accordeon', v: .28, p: -.55, kort: .96, laag: 'heel' };
  const veeg = (maat, patroon, v = .3) => adem(G.slag(patroon, { i: 'veeg', t: (maat - 1) * 4, stap: .5, d: .4, v: v * 1.9, p: .45, laag: 'heel' }));
  const O = deel(1), A = deel(5), A2 = deel(13), B = deel(21), L = deel(29), A3 = deel(33), C = deel(41), A4 = deel(49);
  G.stukken.dagrustig = {
    titel: 'Aan het werk, rustig', uitleg: 'overdag in het kapotte dorp; laag heel gaat open naarmate er meer hersteld is',
    tempo: 84, maat: 4, lengte: 224, lus: true, swing: .4, galm: .16, ruimte: 'dorp', v: 1.5, over: 2, onthoud: true, rust: [25, 50],
    noten: [
      // Opmaat: de bas loopt alvast, de gitaar komt er te laat bij.
      ...O('d2:1.5 -:.5 a2:1 d2:.5 -:.5 | c2:1.5 -:.5 a2:1 -:1 | b1:1.5 -:.5 g2:1 -:1 | bb1:1.5 -:.5 a1:1 -:1', { ...bas, v: .58 }),
      ...O('-:4 | -:3 d4+f4:.5 -:.5 | -:1 d4+f4:.5 -:2.5 | -:1 d4+f4:.5 -:.5 c#4+g4:1~ -:1', slag),
      ...veeg(3, 'o---o--- o-x-o-x-', .24),

      // A: Gloop in de basklarinet, de gitaar geeft antwoord.
      ...A('d2:1.5 -:.5 a2:1 c2:1 | bb1:1.5 -:.5 f2:1 a1:1 | g1:1.5 -:.5 d2:1 bb1:1 | a1:1.5 -:.5 e2:1 -:1 | f2:1.5 -:.5 a2:1 f2:1 | e2:1.5 -:.5 bb2:1 g2:1 | a2:1.5 -:.5 e2:1 c#2:1 | d2:1 -:3', bas),
      ...glijd(A('d3:1 f3:.5 e3:1 a3:1.5 | ab3:.5 g3:1.5 -:2 | -:4 | -:4 | d3:1 f3:.5 e3:1 a3:1.5! | bb3:.5 g3:1.5 -:.5 e3:.5 f3:.5 d3:.5 | c#3:1.5 e3:.5 g3:1 -:1 | -:2.5 c#3:.5~ d3:1', bk)),
      ...A('-:1 a3+f4:.5 -:1.5 d4+f4:.5 -:.5 | -:1 d4+f4:.5 -:2.5 | -:1 bb3+e4:.5~ -:2.5 | -:1 g3+c#4:.5~ -:2.5 | -:1 a3+f4:.5 -:1.5 d4+f4:.5 -:.5 | -:1 bb3+d4:.5 -:2.5 | -:1 g3+c#4:.5 -:.5 a3+e4:.5 -:1.5 | a3+f4:.5 -:3.5', slag),
      ...A('-:8 | -:1 d5:.5 bb4:.5 -:.5 a4:.5 g4:1 | e4:1.5 -:.5 g4:.5 f4:.5 e4:1~', wijs),
      ...A('a4+c5:4 | f4+bb4:4 | bb3+d4:3 -:1 | c#4+g4:3 -:1 | a4+c5:4 | e4+bb4:4 | e4+g4:2 c#4+g4:2 | f4+c5:.5 -:3.5', ac),
      ...A('-:4 | -:2 c5:.5 d5:.5 f5:1 | e5:1 -:3 | -:4 | -:8 | -:1 a4:.5 c#5:.5 e5:1 g5:1 | f5:1~ -:3', kl),
      ...veeg(5, 'o-x-o-x- o-x-o-xo o-x-o-x- o-x-o--- o-x-o-x- o-x-o-xo o-x-o-x- x-------'),

      // A': de gitaar neemt het thema over, de bas zakt per halve toon.
      ...A2('d2:1.5 -:.5 a2:1 d2:1 | c2:1.5 -:.5 ab2:1 c2:1 | b1:1.5 -:.5 d2:1 g2:1 | bb1:1.5 -:.5 f2:1 bb1:1 | a1:1.5 -:.5 d2:1 e2:1 | a1:1 -:1 g2:1 e2:1 | d2:1.5 -:.5 a2:1 -:1 | g2:.5 -:3.5', bas),
      ...A2('d4:1 f4:.5 e4:1 a4:1.5! | ab4:.5 g4:1.5 -:.5 f4:.5 d4:.5 c4:.5 | b3:1 d4:.5 g4:1.5 -:1 | -:1 f4:.5 a4:1 g4:.5 f4:1 | e4:1 d4:.5 e4:2 -:.5 | -:.5 c#4:.5 e4:.5 g4:.5 bb4:1! a4:1 | f4:1.5 d4:.5~ -:2', wijs),
      ...A2('-:1 f3+a3:.5 -:1.5 a3:.5 -:.5 | -:1 f3+c4:.5 -:2.5 | -:1 g3+d4:.5 -:2.5 | -:1 f3+d4:.5 -:2.5 | -:1 g3+d4:.5 -:2.5 | -:4 | -:1 f3+a3:.5 -:2.5', slag),
      ...glijd(A2('-:8 | -:2 b2:.5 d3:.5 g3:1 | f3:1.5 d3:.5 -:2 | -:8 | -:2 a2:.5 c3:.5 d3:.5 -:.5 | -:1.5 ab2:.5 g2:1 -:1', { ...bk, v: .5 })),
      ...A2('a3+c4:4 | ab3+c4:4 | b3+d4:4 | a3+d4:4 | b3+d4:4 | g3+c#4:3 -:1 | a3+c4:4 | b3+d4:1 -:3', ac),
      ...A2('-:2 c5:2~ | d5:2.5 c5:.5 ab4:1 | b4:2.5 -:.5 d5:1 | f5:1.5 d5:.5 c5:1 d5:1 | e5:3 -:1 | -:4 | -:2 a4:.5 c5:.5 d5:1 | b4:1~ -:3', kl),
      ...veeg(13, 'o-x-o-x- o-x-o-xo o-x-o-x- o-x-o-xo o-x-o-x- o---o-x- o-x-o-x- x-------'),

      // B: F groot, de bas stapt door. Onder de gitaar zingt de basklarinet even het thema van Moes.
      ...B('f2:1 -:.5 f2:.5 a2:1 g2:1 | e2:1 -:.5 e2:.5 g2:1 e2:1 | d2:2 a2:1 c2:1 | bb1:1 -:.5 bb1:.5 d2:1 bb1:1 | a1:1.5 -:.5 c2:1 a1:1 | g1:1 -:.5 g1:.5 bb1:1 d2:1 | c2:1 -:1 g2:1 bb2:1 | a2:1 -:1 g2:.5 -:.5 e2:1~', { ...bas, v: .52 }),
      ...B('-:.5 c5:.5 a4:.5 c5:1! f4:.5 g4:.5 a4:.5 | g4:1.5 e4:.5~ -:2 | -:.5 a4:.5 f4:.5 a4:1! d4:.5 e4:.5 f4:.5 | d4:2.5 -:1.5 | a4:1 c5:.5 a4:1 f4:.5~ -:1 | bb4:1 d5:.5 bb4:1 g4:.5~ -:1 | e5:1.5! d5:.5 bb4:.5 g4:.5 e4:1 | c#4:1.5~ -:2.5', { ...wijs, v: .5 }),
      ...B('-:1 f3+c4:.5 -:1.5 c4:.5 -:.5 | -:1 g3+c4:.5 -:.5 c4+e4:.5 -:1.5 | -:1 f3+a3:.5 -:2.5 | -:1 f3+bb3:.5 -:1.5 f3+bb3:.5 -:.5 | -:1 f3+c4:.5 -:2.5 | -:1 f3+bb3:.5 -:2.5 | -:1 g3+c4:.5 -:2.5 | -:1 g3:.5~ -:2.5', slag),
      ...B('a3:3 e3:1 | g3:3 -:1 | d3:3~ -:1 | -:4 | -:8 | -:2 c3:1 e3:1 | g3:1.5 -:.5 e3:.5 c#3:.5~ -:1', { ...bk, v: .42 }),
      ...B('a3+e4:2 a3+c4:2 | g3+d4:2 g3+c4:2 | a3+c4:4 | bb3+d4:2 a3+d4:2 | a3+c4:4 | bb3+d4:4 | bb3+e4:4 | c#4+e4:2 -:2', ac),
      ...B('-:4 | -:1.5 g5:.5 e5:1 c5:1 | a4:1 -:3 | -:1 f5:1.5 d5:.5 c5:1 | -:12 | -:1.5 e5:.5 g5:.5 e5:.5 c#5:1~', kl),
      ...veeg(21, 'o-xoo-x- o-x-o-xo o-xoo-x- o-x-o-x- o-xoo-x- o-x-o-xo o-xoo-x- x---o---', .33),

      // Leegte: bijna niets. De bas zakt van d naar b, en A'' begint op bes.
      ...L('d2:1 -:3 | a1:2~ -:2 | c2:1 -:3 | -:2 b1:1 -:1', { ...bas, v: .48 }),
      ...L('-:2 a4:1 -:1 | -:4 | -:1 a4:.5 ab4:.5 g4:2 | -:4', { ...wijs, v: .44 }),
      ...L('-:8 | -:2 e4+g4:2~ | -:4', ac),

      // A'': thema hoog op de gitaar, eerst boven Bes. De basklarinet neemt het zakken over.
      ...A3('bb1:1.5 -:.5 f2:1 a1:1 | bb1:1.5 -:.5 d2:1 bb1:1 | a1:1.5 -:.5 e2:1 g2:1 | a2:1 g2:1 e2:1 c#2:1 | d2:1.5 -:.5 a2:1 c2:1 | b1:1.5 -:.5 d2:1 b1:1 | bb1:2 a1:1 -:1 | d2:.5 -:3 f#2:.5', bas),
      ...A3('d5:1 f5:.5 e5:1 a5:1.5 | ab5:.5 g5:1.5 -:1 f5:.5 d5:.5 | e5:1.5 d5:.5~ -:2 | -:1 c#5:.5 e5:.5 d5:.5 bb4:.5 g4:1 | a4:2 -:2 | -:4 | -:1 d4:.5 f4:.5 g4:.5 f4:.5 e4:.5 c#4:.5 | d4:.5 -:3.5', { ...wijs, v: .48 }),
      ...A3('-:1 f3+d4:.5 -:1.5 a3+d4:.5 -:.5 | -:1 f3+d4:.5 -:2.5 | -:1 g3+d4:.5 -:.5 g3+d4:.5 -:1.5 | -:1 g3+c#4:.5 -:2.5 | -:1 f3+a3:.5 -:1.5 f3+a3:.5 -:.5 | -:1 f3+b3:.5 -:.5 f3+b3:.5 -:1.5 | -:4 | f3+a3:.5 -:3.5', slag),
      ...glijd(A3('-:16 | -:2 a3:1.5 ab3:.5 | g3:2 f3:.5 d3:.5~ -:1', bk)),
      ...A3('a3+d4:4 | ab3+d4:4 | b3+d4:2 a3+d4:2 | g3+c#4:4 | a3+c4:4 | b3+f4:4 | bb3+d4:2 g3+c#4:2 | a3+c4:.5 -:3.5', ac),
      ...A3('-:4 | -:2 bb4:1 ab4:1 | g4:3 -:1 | -:4 | -:1 f5:1.5 e5:.5 c5:1 | d5:2.5 b4:.5 g4:1 | bb4:2 g4:1 -:1 | f4:.5 -:3.5', { ...kl, v: .42 }),
      ...veeg(33, 'o-x-o-x- o-x-o-xo o-x-o-x- o-x-o-xo o-x-o-x- o-x-o-xo o---o--- x-------'),

      // C: de weemoed. Lange bogen boven g klein en Es, de gitaar breekt de akkoorden.
      ...C('g1:3 -:1 | g1:2 d2:1 g2:1~ | f2:3 -:1 | f2:2 d2:1 f2:1~ | eb2:3 -:1 | eb2:2 bb1:1 g1:1~ | a1:3 -:1 | a1:2 -:2', { ...bas, v: .48, kort: .98 }),
      ...C('-:.5 d3:.5 bb3:.5 d4:.5 a4:2 | -:.5 d3:.5 bb3:.5 d4:.5 g4:1 -:1 | -:.5 d3:.5 a3:.5 d4:.5 f4:2 | -:.5 d3:.5 a3:.5 f4:.5 e4:1 -:1 | -:.5 bb2:.5 g3:.5 d4:.5 f4:2 | -:.5 bb2:.5 g3:.5 d4:.5 bb4:1 g4:1~ | -:.5 e3:.5 a3:.5 d4:.5 e4:2 | -:.5 e3:.5 g3:.5 c#4:.5 bb4:1~ a4:1~', { ...wijs, v: .44, kort: 1.5 }),
      ...C('-:2 d3:1 g3:1 | bb3:2.5! a3:.5 g3:1 | a3:3 -:1 | -:2 f3:1 a3:1 | bb3:2! g3:1.5 f3:.5 | g3:3 -:1 | -:1 e3:1 d3:1 e3:1 | c#3:2~ -:2', { ...bk, v: .46, kort: .98 }),
      ...C('bb3+f4:4 | bb3+f4:3 -:1 | c4+f4:4 | a3+c4:4 | bb3+d4:4 | bb3+d4:4 | a3+d4:4 | g3+c#4:3 -:1', ac),
      ...C('-:8 | -:1 f5:1 e5:1 d5:1 | c5:2 -:2 | -:2 d5:1 g5:1 | f5:2.5 d5:.5 bb4:1 | a4:3~ -:1', kl),
      ...veeg(41, 'o---o--- o---o-o- o---o--- o---o-o- o---o--- o---o-o- o---o--- o-------', .26),

      // A''': terug bij af. Het slotakkoord heeft geen terts; die (fis, groot) komt er pas bij als het dorp heel is.
      ...A4('d2:1.5 -:.5 a2:1 d2:1 | c2:1.5 -:.5 ab2:1 c2:1 | b1:1.5 -:.5 g2:1 b1:1 | bb1:1.5 -:.5 f2:1 bb1:1 | a1:1.5 -:.5 e2:1 -:1 | a1:1 -:1 g2:1 c#2:1 | d2:3 -:1 | -:4', bas),
      ...glijd(A4('d3:1 f3:.5 e3:1 a3:1.5 | ab3:.5 g3:1.5 -:2 | -:4 | -:1 a3:1.5 f3:1.5 | g3:2 d3:1.5 -:.5 | c#3:1~ -:3 | -:4 | -:2 ab2:.5 a2:1 -:.5', { ...bk, v: .5 })),
      ...A4('-:1 a3+f4:.5 -:1.5 d4+f4:.5 -:.5 | -:1 d4+f4:.5 -:1.5 c4+f4:.5 -:.5 | -:8 | -:1 g3+e4:.5 -:2.5 | -:4 | a3+d4:2 -:2', slag),
      ...A4('-:8 | -:.5 d4:.5 g4:.5 b4:1 a4:.5 g4:1 | f4:1.5 d4:.5~ -:2 | -:4 | -:.5 e4:.5 g4:.5 bb4:.5 a4:.5 g4:.5 e4:1~', wijs),
      ...A4('c4+a4:4 | c4+f4:4 | b3+d4:4 | a3+d4:4 | b3+d4:3 -:1 | g3+c#4:3 -:1 | a3+f#4:4 | a3+f#4:1~ -:3', ac),
      ...A4('-:4 | -:2 c5:.5 d5:.5 f5:1 | d5:2 -:2 | -:2 d5:1 c5:1 | b4:2 -:2 | -:4 | -:1 e5:2.5~ -:.5', kl),
      ...veeg(49, 'o-x-o-x- o-x-o-xo o-x-o-x- o-x-o-x- o-x-o-x- o---o--- o------- --------')
    ]
  };
})();
// Muziek onder de intro, 32 seconden. Tempo 120, dus een tel is een halve seconde.
// Feest in 7/8 (2+2+3), het briefje, wachten in de grot bij een kaars, zwart en stil, en een kale ochtend.
// In de grot speelt de cello het thema van Moes, laag en verstopt: hij schreef het briefje.
(() => {
  const M = 3.5, brief = 18, grot = 26, zwart = 36, ocht = 45;
  const weg = (l, van, naar, pan) => { const a = l[0].t, z = l[l.length - 1].t; for (const e of l) { const k = (e.t - a) / (z - a || 1); e.v *= van + (naar - van) * k; if (pan !== undefined) e.p += (pan - e.p) * k; } return l; };
  G.stukken.intro = {
    titel: 'De avond van het feest', uitleg: 'onder de intro, een keer; momenten zijn seconden vanaf het begin',
    tempo: 120, maat: 3.5, lengte: 64, galm: .22, ruimte: 'dorp', v: .95, over: .3,
    momenten: { feest: 0, brief: brief / 2, grot: grot / 2, zwart: zwart / 2, ochtend: ocht / 2, eind: 32 },
    noten: [
      // Feest
      ...G.rij('d5:1! f5:.5 e5:.5 a5:1! a5:.5 | ab5:.5 g5:1 f5:.5 d5:.5 e5:.5 f5:.5 | e5:1! g5:.5 e5:.5 c5:1 e5:.5 | c#5:.5 e5:.5 g5:.5 bb5:.5 a5:1! g5:.5 | f5:.5 e5:.5 d5:1 d5:.5! -:1', { i: 'accordeon', v: .7, p: -.2, kort: .85 }),
      ...G.rij('-:.5 f4+a4:.5 -:.5 f4+a4:.5 -:.5 f4+a4:.5 f4+a4:.5~ | -:.5 f4+b4:.5 -:.5 f4+b4:.5 -:.5 f4+b4:.5 f4+b4:.5~ | -:.5 e4+g4:.5 -:.5 e4+g4:.5 -:.5 e4+g4:.5 e4+g4:.5~ | -:.5 e4+g4:.5 -:.5 e4+g4:.5 -:.5 e4+g4:.5 e4+g4:.5~ | -:.5 f4+a4:.5 -:.5 f4+a4:.5 a3+f4:.5! -:1', { i: 'gitaar', v: .36, p: .35, kort: .6 }),
      ...G.rij('d2:1! a2:1 d2:1.5 | g2:1! d2:1 b1:1.5 | c2:1! g2:1 e2:1.5 | a2:1! e2:1 c#2:1.5 | d2:1! a1:1 d2:.5! -:1', { i: 'bas', v: .55, p: .05, kort: .75 }),
      ...G.rij('c5:1 e5:.5 c5:.5 g4:1 c5:.5 | a4:1 c#5:1 e5:1 c#5:.5 | d5:.5 c#5:.5 a4:1 a4:.5 -:1', { i: 'klarinet', t: 2 * M, v: .62, p: .5, kort: .85 }),
      ...G.slag('x-o-x-- x-o-x-o x-o-x-- x-o-xo- x-o-x--', { i: 'stamp', stap: .5, v: .75, p: .1 }),
      ...G.slag('---o--o ---o--o ---o--o ---o--o -------', { i: 'tik', stap: .5, v: .85, p: -.4 }),
      // Het briefje: Gloop leest, en loopt rechts het beeld uit.
      ...weg(G.rij('d3:1 f3:.5 e3:.5 a3:1.5 | ab3:.5 g3:1 -:.5 d3:.5 f3:.5 -:.5 | d3:.5', { i: 'basklarinet', t: brief, v: .8, p: 0, kort: .8 }), 1, .4, .8).map(e => e.t === brief + 4 ? { ...e, o: { glij: 1 } } : e),
      ...weg(G.rij('-:1 a3+d4:.5 -:1 a3+d4:.5 -:.5 | -:1 b3+d4:.5 -:1 a3:.5 -:.5', { i: 'pizz', t: brief, v: .44, p: -.2, kort: .9 }), 1, .55, .5),
      ...G.rij('d2:1 -:2.5 | g2:1 -:2.5', { i: 'bas', t: brief, v: .48, p: .05 }),
      // Grot: een kaars en niemand. Gloop zijn eigen thema komt niet verder dan de derde toon. Klinkt uit voor het zwart.
      ...G.rij('a2:3 e2:1 g2:2.5 d2:2', { i: 'cello', t: grot, v: .42, p: .15, kort: 1, o: { glij: 1 } }),
      ...G.rij('-:.5 d4:1 f4:1 e4:3 -:1.5 d4:1~', { i: 'piano', t: grot, v: .5, p: -.15, kort: 1 }),
      ...G.rij('-:3.5 b3:.5 -:2 g3:.5~', { i: 'pizz', t: grot, v: .36, p: .5 }),
      // Ochtend: het thema kaal, met de laatste stap op g en daaronder een a. Geen antwoord.
      ...G.rij('d4:2 f4:2 e4:2.5 a4:4! ab4:1.5 g4:5.5~', { i: 'piano', t: ocht + .5, v: .6, p: -.1, kort: 1 }),
      ...G.rij('bb2:5~ -:2.5 a2:4~', { i: 'piano', t: ocht + 7, v: .45, p: .1, kort: 1 })
    ]
  };
})();
// Muziek bij de nieuwe intro, per scène een los stukje. De intro wacht soms op de speler, daarom hebben scène 1 en 3 een vervolg (b, c)
// dat het spel start op een vast moment na het wachten. Tempo 60: een tel is hier precies een seconde.
// De rode draad: in scène 1 valt bij elke deur een instrument weg, in scène 4 komt er bij elke deur weer een bij, met dezelfde wijs.
(() => {
  // Geluid.muziek begint 0,15 s na de aanroep. at() rekent dat terug, zodat een klap op het beeld valt.
  const at = s => Math.max(0, s - .15);
  // Rij noten vanaf seconde s, q is de lengte van een tel in seconden
  const rij = (i, s, q, tekst, v, p = 0, meer = {}) => G.rij(tekst, { i, v, p, ...meer }).map(e => ({ ...e, t: at(s) + e.t * q, d: e.d * q }));
  const klap = (i, s, v, p = 0, n = 60) => [{ t: at(s), i, n, d: .4, v, p, laag: 'basis' }];
  const patroon = (i, s, stap, tekst, v, p) => G.slag(tekst, { i, stap, d: .2, v, p }).map((e, k) => ({ ...e, t: at(s) + e.t, n: 60 + k % 3 }));
  const glijd = (l, van) => l.map(e => ({ ...e, o: { glij: van } }));
  const HARD = { intro1: 1.6, intro1b: 1, intro2: 1.6, intro6: 1.5 };
  const stuk = (naam, titel, uitleg, sec, delen, meer = {}) => { G.stukken[naam] = { titel, uitleg, tempo: 60, maat: 1, lengte: sec, galm: .16, ruimte: 'dorp', speling: .004, v: HARD[naam] || 1.3, over: .4, noten: delen.flat(), ...meer }; };
  const Q = .55; // een sprongetje van Gloop in scène 1 duurt 0,55 s

  // 1. Goedemorgen: bij elk sprongetje landt een toon van zijn wijs. Dan een vraag die blijft hangen zolang het spel wacht.
  stuk('intro1', 'Goedemorgen', 'Scène 1, tot hij goedemorgen zegt.', 7, [
    rij('bas', .15, Q, 'd2:2 -:2 c2:1.6 -:.4 | bb1:1.4 -:.1 a1:3~', .46),
    rij('gitaar', Q, Q, 'd4:1 f4:1 e4:1 a4:1 ab4:.5 g4:1.1', .56, -.15),
    rij('gitaar', 3.6, 1, 'g3+c#4:3~', .42, -.15), rij('basklarinet', 3.6, 1, 'e3:1.8~', .36, .25)
  ]);
  // Iedereen rent weg. Drie deuren, en bij elke deur valt er een speler weg. Daarna is hij alleen.
  const A = .1375; // 8 van deze tellen tot elke volgende deur
  stuk('intro1b', 'Drie deuren', 'Scène 1, vanaf het moment dat iedereen wegrent (u = 5).', 7.8, [
    rij('klarinet', .15, A, 'd5:1 c5:1 d5:1 eb5:1 d5:1 c5:1 a4:1 ab4:.6', .5, .3, { kort: .75 }),
    rij('gitaar', .15, A, '-:1 a3+f4:1 -:1 a3+f4:1 -:1 a3+f4:1 -:1 a3+f4:1 | -:1 g3+e4:1 -:1 g3+e4:1 -:1 f3+d4:1 f3+d4:1 f3+d4:.6', .44, -.3, { kort: .7 }),
    rij('bas', .15, A, 'd2:1 a2:1 d2:1 a2:1 d2:1 a2:1 d2:1 a2:1 | c2:1 g2:1 c2:1 g2:1 bb1:1 f2:1 bb1:1 f2:1 | a1:1 e2:1 a1:1 e2:1 a1:1 g1:1 a1:1 -:1', .54, 0, { kort: .8 }),
    patroon('veeg', .15, A, 'xoxoxoxo xoxoxoxo', .46, .4), klap('stamp', 1.1, .5), klap('stamp', 2.2, .5), klap('stamp', 3.3, .55),
    rij('piano', 4.7, 1, 'd4:.8 f4:.8 e4:1.4~', .44, 0, { kort: 1 })
  ]);

  // 2. Het dak. Drie sprongen, dan zit hij op het gat en houdt de regen op: een lage toon die blijft. Om 5,8 schijnt de zon.
  stuk('intro2', 'Het dak', 'Scène 2, in een keer door. Regen tot 5,5 s, zon vanaf 5,8 s.', 11.2, [
    rij('piano', .5, 1, 'a3:.7~', .4, .1), rij('pizz', 1.42, .55, 'd3:1 f3:1.15 e3:1', .5, -.2),
    rij('cello', 2.8, 1, 'a2:2.5~', .44, -.1, { kort: 1 }), rij('basklarinet', 3.3, 1, 'd3:1 e3:.8~', .38, .25), rij('piano', 4.2, 1, 'f4:.6 e4:.7~', .36, .1),
    rij('gitaar', 5.8, Q / 2, 'a3:1 c4:1 f4:1 c4:1 | g3:1 c4:1 e4:1 c4:1 | bb3:1 d4:1 f4:1 d4:1 | g3:1 c4:1 e4:1 c4:1 | a3+c4+f4:4~', .4, -.3, { kort: 1.6 }),
    rij('bas', 5.8, Q, 'f2:1.8 -:.2 e2:1.8 -:.2 d2:1.8 -:.2 c2:1.8 -:.2 f1:2~', .46), rij('accordeon', 5.8, Q, 'a3+c4:2 g3+c4:2 bb3+d4:2 g3+c4:2 a3+c4:1.8~', .3, -.45),
    rij('klarinet', 5.8, Q, 'a4:1.5 g4:.5 e4:1 g4:1 f4:1.5 a4:.5 g4:2 a4:1.8~', .46, .2)
  ]);

  // 3. De vijver. Een seconde zomer, dan de plons. De bas blijft kloppen zolang het spel wacht, hoogstens tot 17 s.
  const pols = []; for (let s = 1.5, k = 0; s < 16.5; s += .32, k++) { pols.push(...rij('bas', s, .32, 'd2:.7', k % 4 ? .38 : .5)); if (k % 4 === 2) pols.push(...klap('tik', s, .3, .3)); }
  const druk = []; for (let s = 1.5; s < 16; s += 2.56) druk.push(...rij('cello', s, 1, 'ab2:1.28 a2:1.2', .4, -.25, { kort: 1 }));
  stuk('intro3', 'De vijver', 'Scène 3, tot het drinken. Plons op 1,1 s.', 17, [
    rij('gitaar', .15, .2, 'f3:1 a3:1 c4:1 f4:1', .44, -.3, { kort: 1 }), rij('klarinet', .35, .2, 'a4:1 c5:2', .42, .2), klap('bom', 1.1, .6),
    pols, druk, rij('pizz', 3.2, .115, 'd3:1 f3:1 e3:1 a3:1 ab3:1 d4:1', .56, .2, { kort: .8 })
  ]);
  // Drinken: het zakt niet, het stijgt. Hoe voller hij wordt, hoe hoger en hoe dichter op elkaar.
  const slok = []; { const l = ['d2', 'eb2', 'e2', 'f2', 'g2', 'ab2', 'a2', 'bb2', 'b2', 'c3', 'c#3', 'd3', 'eb3', 'e3', 'f3']; let s = .15; l.forEach((n, k) => { const d = .26 - k * .0105; slok.push(...glijd(rij('basklarinet', s, d, n + ':1', .4 + k * .016, .1, { kort: .85 }), -1)); if (k % 2 === 0) slok.push(...rij('bas', s, d, (k < 8 ? 'd2' : 'a1') + ':1', .46)); s += d; }); }
  stuk('intro3b', 'Leegdrinken', 'Scène 3, begint als de speler begint te drinken. Duurt 2,8 s, daarna is het stil.', 3.4, [slok]);
  stuk('intro3c', 'De deken', 'Scène 3, vanaf u = 10.', 5, [
    rij('cello', .15, .5, 'd3:1 f3:1 e3:1 a3:1 bb3:1 g3:1 f3:2.6~', .54, .05, { kort: 1 }), rij('accordeon', .15, .5, 'bb3+d4:2 a3+c4:2 bb3+d4:1 bb3+e4:1 a3+c4:2.4~', .3, -.45),
    rij('gitaar', .15, .25, 'bb3:1 d4:1 f4:1 d4:1 | a3:1 c4:1 e4:1 c4:1 | bb3:1 d4:1 e4:1 bb3:1 | a3:1 c4:1 f4:2~', .38, -.3, { kort: 1.6 }), rij('bas', .15, .5, 'bb1:1.8 -:.2 a1:1.8 -:.2 g1:.9 c2:.9 -:.2 f1:2.2~', .46)
  ]);

  // 4. Acht jaar later. Dezelfde wijs. Bij elke deur die opengaat (0, 1,1 en 2,2 s) komt er een speler bij. Lus van 17,6 s, dus wachten mag.
  const K = { dm: ['a3+d4+f4', 'd2'], am: ['a3+c4+e4', 'a1'], bb7: ['ab3+d4+f4', 'bb1'], bb: ['bb3+d4+f4', 'bb1'], f: ['a3+c4+f4', 'f2'], c: ['g3+c4+e4', 'c2'], gm: ['bb3+d4+g4', 'g1'], c4: ['bb3+c4+e4', 'c2'] };
  const loop4 = 'dm dm dm am bb7 bb f f c c bb am gm c4 f f'.split(' '), H = 2 * Q;
  stuk('intro4', 'Acht jaar later', 'Scène 4, blijft doorlopen tot het feest.', 16 * H, [
    loop4.flatMap((a, k) => rij('bas', .15 + k * H, Q, `${K[a][1]}:.9 -:.6 ${K[a][1]}:.45`, .54)),
    loop4.flatMap((a, k) => k ? rij('gitaar', .15 + k * H, Q, `-:.5 ${K[a][0]}:.4 -:.6 ${K[a][0]}:.4`, .33, -.3) : []),
    rij('accordeon', .15 + 2 * H, Q, 'd4:1 f4:1 e4:1 a4:1 | ab4:.5 g4:1.5 f4:1 g4:1 | a4:1.5 c5:.5 a4:1 f4:1 | g4:1 e4:1 c4:2 | d4:1 f4:1 e4:1 a4:1 | bb4:1.5 a4:.5 g4:1 e4:1 | f4:2.6 -:1.4', .5, -.2),
    rij('klarinet', .15 + 4 * H, Q, '-:2 d5:1 bb4:1 | c5:3 -:1 | -:2 e5:1 g4:1 | f4:1 a4:1 c5:2 | d5:1.5 c5:.5 bb4:2 | a4:2.6 -:1.4', .42, .3),
    patroon('veeg', .15 + 2 * H, Q / 2, 'xoxooxxo'.repeat(7), .38, .4), patroon('tik', .15 + 2 * H, Q, '-x-x'.repeat(7), .26, .2), patroon('stamp', .15 + 2 * H, H, 'x-'.repeat(7), .42, 0)
  ], { lus: true, v: 1.2 });

  // 5. Het feest: de dans uit de eerste intro. Na elk glas (4,9 5,9 6,9 s) loopt hij iets verder uit de maat. Valt stil op 8 s,
  // en als Gloop vanaf 11,4 s wegloopt hoor je de dans nog achter hem.
  const dans = G.stukken.intro.noten.filter(e => e.t < 17.5).map(e => ({ ...e, t: e.t / 2, d: e.d / 2 })), r = G.rng(5);
  const tot = (l, eind) => l.filter(e => e.t < eind - .02).map(e => ({ ...e, d: Math.min(e.d, Math.max(.06, eind - e.t)) }));
  const scheef = l => l.map(e => { const g = e.t > 6.8 ? 3 : e.t > 5.8 ? 2 : e.t > 4.8 ? 1 : 0, w = e.i === 'accordeon' || e.i === 'klarinet'; return g && w ? { ...e, t: e.t + g * .022 * r(), o: e.i === 'accordeon' && g > 1 && e.d > .3 ? { glij: -.4 * g } : e.o } : e; });
  stuk('intro5', 'Het feest', 'Scène 5, in een keer door. Stil van 8 tot 11,4 s, daarna klinkt het feest in de verte.', 14.6, [
    tot(scheef(dans), at(8)), tot(dans.filter(e => e.t >= 3.5 && e.t < 7), 7).map(e => ({ ...e, t: e.t - 3.5 + at(11.4), v: e.v * .42, p: e.p * .3 - .45 })).filter(e => e.t < 14.2)
  ], { v: .75, galm: .22 });

  // 6. De kaars. Zijn wijs komt niet verder dan de derde toon. Eronder, heel laag, het thema van wie de kaars neerzette. Stil als hij slaapt (5,3 s).
  stuk('intro6', 'De kaars', 'Scène 6. Stil vanaf 5,5 s.', 7, [
    rij('cello', .3, 1, 'a2:1.4 e2:.5 g2:1.4 d2:1.5~', .38, .15, { kort: 1, o: { glij: 1 } }), rij('piano', 1, 1, 'd4:.9 f4:1 e4:1.4~', .42, -.15, { kort: 1 })
  ], { galm: .2, over: 1 });

  // 7. Het plein. De dans zakt weg met de lampjes en houdt op 1,5 s op. Dan alleen het weer. Op 18,4 s de titel: zijn wijs, laag en niet van plan te vrolijk te worden.
  const T = 18.4;
  stuk('intro7', 'Het plein', 'Scène 7, in een keer door. Stil van 1,5 tot 8,5 s, dan vier klappen onder het slopen, en op 18,4 s de titel.', 22.4, [
    klap('bom', 8.55, .9), klap('bom', 10.5, .7), klap('bom', 12.4, .9), klap('bom', 14.2, 1),
    tot(dans, at(1.5)).map(e => e.t > .6 && ['accordeon', 'klarinet', 'bas'].includes(e.i) ? { ...e, v: e.v * (1.3 - e.t * .5), o: { glij: .8 } } : { ...e, v: e.v * (1.15 - e.t * .4) }),
    klap('bom', T, .8), rij('bas', T, 1, 'd2:1.5 bb1:.9 g1:1.8~', .6, 0, { kort: 1 }), rij('piano', T, 1, 'd2+a2:1.5~', .5, .05), rij('cello', T, 1, 'd3:1.5 d3:.9 d3:1.8~', .42, -.2, { kort: 1 }),
    glijd(rij('basklarinet', T, .4, 'd3:1 f3:1 e3:1 a3:3', .62, .1), 0), glijd(rij('basklarinet', T + 2.4, .4, 'ab3:1', .6, .1), 1), glijd(rij('basklarinet', T + 2.8, .4, 'g3:3~', .6, .1, { kort: 1 }), 1),
    rij('gitaar', T + 2.4, .05, '-:1 f4:1 -:1 bb3:1', .36, -.3, { kort: 20 })
  ], { v: .95, galm: .22, over: .3 });
})();
// Nacht: buiten in het donker, met een geleende hoed op zak. Vier zinnen van acht maten.
// 1-8 rondkijken (bas zakt d b bes a), 9-16 Gloop in d en een kwart hoger, 17-24 bijna niets en Moes op de zaag, 25-32 Gloop in de tenor boven een zakkende bas. Eindigt als vraag.
(() => {
  const R = G.rij, piano = (tekst, maat, v, o = {}) => R(tekst, { i: 'piano', t: (maat - 1) * 4, v: v * 1.15, p: -.12, kort: 1, ...o }), bas = (tekst, maat, v = .5) => R(tekst, { i: 'bas', t: (maat - 1) * 4, v: v * .55, p: .1, kort: .95 });
  const pizz = (tekst, maat, v = .4) => R(tekst, { i: 'pizz', t: (maat - 1) * 4, v, p: .32 }), klar = (tekst, maat, v, o) => R(tekst, { i: 'klarinet', t: (maat - 1) * 4, v, p: .22, o });
  const hoed = (tekst, maat, v = .45, o) => R(tekst, { i: 'basklarinet', t: (maat - 1) * 4, v: v * .85, p: -.3, laag: 'hoed', kort: .9, o });
  G.stukken.nacht = {
    titel: 'Een hoed op zak', uitleg: 'Buiten in het donker. Laag hoed: open zodra je een geleende hoed draagt.',
    tempo: 62, maat: 4, lengte: 128, lus: true, rust: [20, 40], onthoud: true, galm: .3, ruimte: 'nacht', speling: .018, v: 2.1, over: 2.5,
    noten: [
      // 1-8: rondkijken. De e boven bes (maat 6) is de nieuwsgierige toon.
      ...piano('-:1 a3:1 e4:2 | f4:1.5 e4:.5~ -:2 | -:1 b3:1 d4:2 | e4:1.5 d4:.5~ -:2', 1, .46), ...piano('d2:4 | -:4 | b1:4 | -:4 | bb1:4 | -:4 | a1:3 -:1 | -:4', 1, .42),
      ...piano('-:1 a3:1 d4:1 f4:1 | e4:3 -:1 | -:1 g3+d4:2 -:1 | -:2.5 e4:.5 a4:1~', 5, .44),
      ...pizz('-:3 a2:.5 -:.5 | -:4 | -:3 d3:.5 -:.5 | -:4 | -:2 f3:.5 -:1.5 | -:4 | -:3 e3:.5 -:.5', 2, .36),
      // 9-16: Gloop, eerst op d, dan op g. De piano blijft op de as hangen, de klarinet zakt.
      ...piano('d4:2 f4:2 | e4:1.5 a4:2.5 | ab4:2 -:2 | -:1 bb3:1 e4:2~', 9, .47), ...piano('g4:2 bb4:2 | a4:1.5 d5:2.5 | db5:2 -:2 | -:2 a3:1 e4:1~', 13, .49),
      ...piano('-:1 a2:3 | -:1 c3:3 | -:1 d3+f3:3 | -:4 | -:1 d3:3 | -:1 f3:3 | -:1 g3:3 | f3:2 -:2', 9, .36),
      ...bas('d2:3 -:1 | f2:3 -:1 | bb1:3 -:1 | c2:3 -:1 | g2:3 -:1 | bb1:3 -:1 | eb2:3 -:1 | a1:3 -:1', 9, .5),
      ...klar('-:2 ab4:2', 11, .32), ...klar('g4:2.5', 12, .34, { glij: 1 }), ...klar('-:2 db5:2', 15, .32), ...klar('c5:2.5', 16, .3, { glij: 1 }),
      // 17-24: twee losse vragen van de pizz, dan ver weg Moes (a e g d), een keer
      ...pizz('d3:.5 -:.5 a3:.5 -:2.5 | -:1 f3:.5 e3:.5 -:2', 17, .42), ...bas('-:4 | -:3 a1:1~ | bb1:4 | a1:4 | g1:4 | b1:4 | bb1:3 -:1 | a1:3 -:1', 17, .46),
      ...R('a5:5 e5:1 g5:3 d5:7', { i: 'zaag', t: 72, v: .1, p: .55, kort: 1, o: { glij: -1 } }),
      ...piano('-:1 d4:3 | -:2 a3+d4:2 | -:1 bb3:3 | -:2 g3:2 | -:1 f3:1 a3:2 | -:1 g3+d4:2 -:1', 19, .4),
      // 25-32: Gloop in de tenor, de bas zakt d c b bes mee. Dan g, a, en open.
      ...piano('d3:2 f3:2 | e3:1.5 a3:2.5 | ab3:4 | g3:3 -:1', 25, .49), ...bas('d2:3.5 -:.5 | c2:3.5 -:.5 | b1:3.5 -:.5 | bb1:3.5 -:.5 | g1:3 -:1 | a1:3 -:1 | a1:3~ -:1', 25, .52),
      ...piano('-:3 a4:1 | -:4 | -:1 d4+f4:2 -:1 | -:1 d4:2 -:1 | -:1 bb3:1 f4:1 a4:1 | -:1 g3+d4:1 -:2 | -:2 e4:.5 a4:1.5 | -:3 a2:1~', 25, .38),
      // Laag hoed: jij, maar dan als iemand anders. Sluipt door de gaten, zakt mee met Gloop, zwijgt bijna onder Moes.
      ...hoed('-:2 a2:.5 c3:.5 d3:.5 -:.5 | -:3.5 a2:.5 | b2:1 -:1 d3:.5 c#3:.5 d3:1 | -:4 | -:1 f3:.5 e3:.5 d3:1 c3:1 | a2:2 -:1 bb2:.5 a2:.5 | g2:1.5 f2:.5 e2:1 -:1', 2, .44),
      ...hoed('-:2 d3:.5 c3:.5 a2:1 | -:.5 a2:.5 c3:1 e3:.5 f3:1.5 | -:1 f3:1 ab3:2', 9, .46), ...hoed('g3:2', 12, .5, { glij: 1 }), ...hoed('-:2.5 e3:.5 d3:.5 c3:.5 | bb2:2 -:1 d3:.5 c#3:.5 | d3:1 -:1 f3:1 d3:1 | -:1 bb2:1 db3:2', 12, .48), ...hoed('c3:2', 16, .48, { glij: 1 }), ...hoed('-:3 b2:.5 bb2:.5', 16, .4),
      ...hoed('a2:1.5 -:2.5 | -:1.5 d3:.5 c#3:.5 d3:.5 f3:1 | -:4 | -:2 a2:2 | bb2:2 -:2 | b2:3 -:1 | -:2 d3:.5 c3:.5 bb2:.5 c3:.5 | a2:2 -:1 c#3:1', 17, .38),
      ...hoed('-:2 a3:.5 g3:.5 a3:1 | -:2 c4:1 e4:1 | d4:2 b3:2 | bb3:2 -:1 d3:1 | g2:2 -:1 f3:.5 e3:.5 | d3:2 c#3:2 | a2:3 -:1', 25, .46)
    ]
  };
})();
// Spanning: binnensluipen, bijna betrapt, Prul met zijn lamp. Drie zinnen van acht maten.
// Elke vierde maat houdt de basis zijn adem in. De ogen vullen dat gat: oog1 een droge toon, oog2 een toon die blijft hangen, oog3 laat geen adem meer over.
// Bas: d blijft staan | g en omhoog naar es | bes b c cis a, en dan maat 1. De cello zakt steeds als Gloop (a as g) en komt nooit thuis.
(() => {
  const R = G.rij, noten = [], M = (maat, tel = 0) => (maat - 1) * 4 + tel, zet = (...l) => l.forEach(x => noten.push(...x));
  // per maat: bas, basnoot aan het eind van de maat (of niets)
  const B = ['d2 d2', 'd2 -', 'd2 eb2', 0, 'd2 f2', 'f2 -', 'bb1 a1', 0, 'g1 bb1', 'g1 -', 'g1 ab1', 0, 'bb1 d2', 'eb2 -', 'eb2 g2', 0, 'bb1 d2', 'bb1 -', 'b1 d2', 0, 'c#2 e2', 'c#2 -', 'a1 g1', 0];
  B.forEach((x, k) => { if (!x) return; const [a, b] = x.split(' '); zet(R(b === '-' ? `${a}:.5 -:1 ${a}:.5~ -:2` : `${a}:.5 -:1 ${a}:.5~ -:1 ${b}:.5 -:.5`, { i: 'bas', t: M(k + 1), v: k % 8 === 0 ? .48 : .4, kort: .8 })); });
  // opmaat uit de stilte: de bas begint te laat, net voor de volgende zin
  zet(R('c2:.5', { i: 'bas', t: M(8, 3.5), v: .3 }), R('a1:.5', { i: 'bas', t: M(16, 3.5), v: .3 }), R('a1:.5', { i: 'bas', t: M(24, 3.5), v: .38 }));
  const tik = (p, maat, laag = 'basis', v = .42, stap = .5, pan = .35) => G.slag(p, { i: 'tik', t: M(maat), stap, v, p: pan, laag });
  for (const m of [1, 5, 9, 13, 17, 21]) zet(tik('--x---x- --x---o- --x---x- ------o-', m));
  const cello = (tekst, maat, v, o) => R(tekst, { i: 'cello', t: M(maat), v: v * 1.15, p: -.25, kort: .98, o });
  zet(cello('a2:8', 1, .4), cello('ab2:4', 3, .44, { glij: 1 }), cello('g2:3', 4, .38, { glij: 1 }), cello('a2:4 c3:4', 5, .42), cello('bb2:4', 7, .44), cello('a2:3', 8, .36, { glij: 1 }),
    cello('d3:8', 9, .42), cello('db3:4', 11, .46, { glij: 1 }), cello('c3:3', 12, .4, { glij: 1 }), cello('d3:4 eb3:4', 13, .44), cello('db3:4', 15, .48), cello('c3:3', 16, .4, { glij: 1 }),
    cello('d3:8', 17, .44), cello('d3:4 eb3:4 e3:8', 19, .48), cello('e3:4', 23, .5), cello('eb3:3.5', 24, .42, { glij: 1 }));

  // oog1: iemand kijkt op. Gloop op pizz (in de tweede zin op droge piano), met zijn laatste toon alleen in de stilte.
  const pz = (tekst, maat, v = .5, i = 'pizz') => zet(R(tekst, { i, t: M(maat), v: v * (i === 'piano' ? .85 : 1.1), p: .3, laag: 'oog1', kort: .8 }));
  pz('-:.5 d4:.5 -:.5 f4:.5 -:.5 e4:.5 -:1 | -:.5 a4:.5! -:3 | -:.5 ab4:.5 -:2 ab4:.5~ -:.5 | -:1 g4:.5 -:2.5', 1);
  pz('-:.5 d4:.5 -:.5 f4:.5 -:.5 e4:.5 -:1 | -:.5 a4:.5! -:3 | -:.5 ab4:.5 -:2 f4:.5~ -:.5 | -:2 g4:.5 -:1.5', 5);
  pz('-:.5 g3:.5 -:.5 bb3:.5 -:.5 a3:.5 -:1 | -:.5 d4:.5! -:3 | -:.5 db4:.5 -:2 db4:.5~ -:.5 | -:1 c4:.5 -:2.5', 9, .5, 'piano');
  pz('-:.5 g3:.5 -:.5 bb3:.5 -:.5 a3:.5 -:1 | -:.5 eb4:.5! -:3 | -:.5 db4:.5 -:2 bb3:.5~ -:.5 | -:2.5 c4:.5 -:1', 13, .5, 'piano');
  pz('-:.5 d4:.5 -:.5 f4:.5 -:2 | -:.5 ab4:.5! -:3 | -:.5 ab4:.5 -:.5 f4:.5 -:2 | -:1 g4:.5 -:2.5', 17, .54);
  pz('-:.5 g4:.5 -:.5 bb4:.5 -:2 | -:.5 e4:.5 -:.5 g4:.5 -:2 | -:.5 a4:.5! -:.5 g4:.5 -:.5 e4:.5 -:1 | -:1 a4:.5 -:1.5 a4:.5~ -:.5', 21, .54);

  // oog2: iemand schuift zijn stoel aan. Basklarinet als liggende toon tussen cello en pizz, die vlak voor de maatstreep van plaats verandert.
  const bk = (tekst, maat, v = .36) => zet(R(tekst, { i: 'basklarinet', t: M(maat), v: v * 1.2, p: -.4, laag: 'oog2', kort: .98 }));
  bk('f3:3 e3:1 | f3:3 -:1 | f3:4 | e3:2~ -:2', 1);
  bk('f3:3 e3:1 | a3:3 -:1 | f3:4 | e3:2~ -:2', 5);
  bk('bb3:3 a3:1 | bb3:3 -:1 | bb3:4 | g3:2~ -:2', 9);
  bk('bb3:3 a3:1 | g3:3 -:1 | bb3:4 | g3:2~ -:2', 13);
  bk('f3:3 g3:1 | ab3:3 -:1 | ab3:3 g3:1 | g3:2~ -:2', 17, .4);
  bk('g3:3 a3:1 | bb3:3 -:1 | bb3:4 | a3:2~ -:2', 21, .42);

  // oog3: ze kijken allemaal. Een vilten pianotoon die niet meer ophoudt, ook niet in de stille maat, en een hart eronder.
  const P = ['a3', 'a3', 'ab3', 'g3', 'a3', 'a3', 'ab3', 'a3', 'bb3', 'bb3', 'bb3', 'c4', 'bb3', 'bb3', 'bb3', 'c4', 'bb3', 'ab3', 'ab3', 'g3', 'g3', 'g3', 'g3', 'g3'];
  P.forEach((n, k) => { const stil = k % 4 === 3, w = .28 + (k % 8) * .012; zet(R(`${n}:.5! ${n}:.5~ ${n}:.5 ${n}:.5~ `.repeat(2), { i: 'piano', t: M(k + 1), v: w, p: .12, laag: 'oog3', kort: .55 }), G.slag(stil ? 'x-o---x-o---x-o-' : '------------x-o-', { i: 'bom', t: M(k + 1), stap: .25, v: stil ? .4 : .32, laag: 'oog3' })); });
  for (const m of [4, 8, 12, 16, 20, 24]) zet(tik('x-x-x-x-x-x-xoxo', m, 'oog3', .26, .25, -.35));

  G.stukken.spanning = {
    titel: 'Niet kraken', uitleg: 'Binnensluipen, bijna betrapt, Prul met zijn lamp. oog1, oog2 en oog3 gaan los open als de achterdocht stijgt.',
    tempo: 100, maat: 4, lengte: 96, lus: true, galm: .12, ruimte: 'kamer', speling: .006, v: 1.35, over: .6, onthoud: false, noten
  };
})();
// De herberg van Sjaan, laat op de avond. Een mankende wals, gespeeld door drie mensen in de hoek.
// Vorm in maten: A 9 (4+5), A' 9, tussen 2, B 10 (2+2+3+3), A 9 (gitaar vooraan), C 8 (Moes), A 9, slot 3. Samen 59.
(() => {
  const N = [], M = 3, doe = l => { N.push(...l); };
  const rij = (maat, i, v, p, tekst, meer = {}) => doe(G.rij(tekst, { i, v, p, t: maat * M, ...meer }));
  // Akkoorden voor gitaar en accordeon: drie stemmen boven c3, elke stem loopt hooguit een paar tonen.
  const A = {
    dm: 'f3+a3+d4', bb7: 'f3+ab3+d4', a7: 'e3+g3+c#4', gm: 'g3+bb3+d4', a7b: 'g3+a3+c#4', f: 'f3+a3+c4', eb: 'g3+bb3+eb4',
    bb: 'f3+bb3+d4', c: 'g3+c4+e4', g: 'g3+b3+d4', em: 'g3+bb3+d4'
  };
  // Mank: de tweede tel komt iets te vroeg, de derde sleept, en soms blijft hij weg. '3' is beide, '2' alleen tel twee, 'x' niets.
  const pof = (maat, akk, wijze, i, v, p, meer = {}) => akk.split(' ').forEach((a, k) => {
    const w = wijze[k], t = (maat + k) * M; if (w === 'x') return;
    const los = (tel, kr, kort) => A[a].split('+').forEach((n, j) => doe(G.rij(n + ':1', { i, v: v * kr * (1 - j * .05), p, t: t + tel + (i === 'gitaar' ? j * .022 : 0), kort, ...meer })));
    los(.95, 1, .62); if (w === '3') los(2.03, .78, .5);
  });
  const ACC = -.22, GIT = .34, BAS = .04, KLA = -.45, PNO = .5;
  const voet = (maat, patroon, v = .5) => doe(G.slag(patroon, { i: 'stamp', stap: 1, t: maat * M, v, p: -.12 }));
  const gang = 'dm dm bb7 a7 gm dm em a7b dm';

  // A: accordeon alleen vooraan. Maat 4 en maat 9 blijven leeg, daar wordt gepraat.
  rij(0, 'accordeon', .5, ACC, 'd4:1.5 f4:.5 e4:1 | a4:2.4 -:.6 | ab4:1.5 g4:1.1~ -:.4 | -:3 | g4:1 bb4:1! a4:1 | f4:2 d4:.7 -:.3 | e4:1.5 f4:.5 g4:1 | e4:1 c#4:1.6 -:.4 | d4:1.8~ -:1.2');
  rij(0, 'bas', .56, BAS, 'd2:2.8 -:.2 | a1:2.8 -:.2 | bb1:2.8 -:.2 | a1:1.8 -:.2 a2:1~ | g2:2.8 -:.2 | f2:2.8 -:.2 | e2:2.8 -:.2 | a1:1.8 -:.2 c#2:1~ | d2:1.6 -:1.4');
  pof(0, gang, 'x23223232', 'gitaar', .36, GIT);
  voet(4, 'o--------o--');

  // A': accordeon met een tweede stem eronder, de tweede zin klimt verder door. Gitaar vult de gaten.
  rij(9, 'accordeon', .52, ACC, '-:.5 d4:1 f4:.5 e4:1 | f4+a4:2.3 -:.7 | f4+ab4:1.5 d4+g4:1.1~ -:.4 | -:3 | bb4+d5:1.5! a4+c5:.5 g4+bb4:1 | f4+a4:2 f4:.8 -:.2 | e4:1 g4:1 bb4:1 | a4:1.5 g4:.5 e4:.8 -:.2 | d4+f4:2.2~ -:.8');
  rij(9, 'bas', .58, BAS, 'd2:2.8 -:.2 | a1:1.8 -:.2 a1:1~ | bb1:2.8 -:.2 | a1:1 e2:1 a2:1~ | g2:1.8 -:.2 g2:1~ | f2:2.8 -:.2 | e2:1.8 -:.2 bb1:1~ | a1:1.8 -:.2 c#2:1~ | d2:2.2 -:.8');
  pof(9, gang, '323x32322', 'gitaar', .38, GIT);
  rij(12, 'gitaar', .44, GIT, '-:.5 e4:.5 g4:.5 e4:.5 c#4:1~');
  voet(9, 'x--o-----x--o-----o--------');

  // Tussen: bas, gitaar en een voet. De accordeonist drinkt iets.
  rij(18, 'bas', .56, BAS, 'd2:1.8 -:.2 a1:1 | bb1:1 c2:1 e2:1');
  rij(18, 'gitaar', .42, GIT, '-:1 a3+d4:.8 -:.2 a3+e4:.8 -:.2 | -:1 bb3+f4:.8 -:.2 bb3+e4:.8 -:.2');
  voet(18, 'x-ox--', .52);

  // B: naar F, met een Es erin waar de kamer even opkijkt. Zinnen van 2, 2, 3 en 3 maten.
  rij(20, 'accordeon', .54, ACC, 'c5:2 a4:.8 -:.2 | -:1 f4:1 a4:.8 -:.2 | bb4:2 g4:.8 -:.2 | -:1 f4:1 bb4:.8 -:.2 | bb4+d5:1.5! c5:.5 g4+bb4:1 | f4+a4:1 d4+g4:1.6~ -:.4 | -:3 | g4:1 f4:1 e4:1 | d4+f4:2~ d4:.8 -:.2 | c#4+e4:1.8~ -:1.2');
  rij(20, 'bas', .58, BAS, 'f2:2.8 -:.2 | a1:1.8 -:.2 f2:1~ | eb2:2.8 -:.2 | d2:1.8 -:.2 f2:1~ | g2:2.8 -:.2 | f2:1.8 -:.2 f2:1~ | e2:1.8 -:.2 bb1:1~ | c#2:2.8 -:.2 | d2:1.8 -:.2 b1:1~ | a1:1.6 -:1.4');
  pof(20, 'f f eb bb gm gm em a7 dm a7b', '32323x2322', 'gitaar', .38, GIT);
  rij(26, 'gitaar', .44, GIT, '-:2 d4:.5 e4:.5');
  voet(20, 'x--o--x--o--x-----------o-----');

  // A: gitaar draagt het thema, accordeon ademt alleen nog op tel twee.
  rij(30, 'gitaar', .62, GIT * .6, 'd4:1.5 f4:.5 e4:1 | a4:3 | ab4:1.5 g4:1.5~ | -:1 e4:.5 c#4:.5 a3:1~ | g4:1 bb4:1! a4:1 | f4:2 d4:1 | e4:1.5 f4:.5 g4:1 | e4:1 c#4:2 | d4:3~', { kort: 1 });
  rij(30, 'bas', .5, BAS, 'd2:2.8 -:.2 | -:3 | bb1:2.8 -:.2 | a1:2.8 -:.2 | g2:2.8 -:.2 | f2:2.8 -:.2 | e2:2.8 -:.2 | a1:2.8 -:.2 | d2:1.8 -:.2 c2:1~');
  pof(30, gang, 'x22x22x22', 'accordeon', .26, ACC);

  // C: Moes, terloops. a e g d in de gitaar, het accordeon houdt twee stemmen aan. Bijna niemand in de kamer let op.
  rij(39, 'gitaar', .54, GIT * .6, 'a4:2 e4:1 | g4:3 | d4:3 | -:3 | a4:2 e4:1 | g4:2 d4:1 | -:3 | -:3', { kort: 1 });
  rij(39, 'accordeon', .3, ACC, 'a3+c4:2.7 -:.3 | g3+c4:2.7 -:.3 | g3+b3:2.7 -:.3 | f3+bb3:1.4 bb3+d4:1.4! -:.2 | a3+d4:2.7 -:.3 | bb3+d4:2.7 -:.3');
  rij(45, 'accordeon', .5, ACC, 'e4:1 g4:1 bb4:1 | a4:1.8~ g4:.7~ -:.5');
  rij(39, 'bas', .52, BAS, 'a1:2.6 -:.4 | g1:2.6 -:.4 | b1:2.6 -:.4 | bb1:1.8 -:.2 a1:1~ | d2:2.6 -:.4 | bb1:2.6 -:.4 | e2:2.8 -:.2 | a1:1 b1:1 c#2:1');
  pof(45, 'em a7', '23', 'gitaar', .36, GIT);
  voet(46, 'o-o', .45);

  // A: allemaal weer mee, iets steviger, en daarna zakt het in.
  rij(47, 'accordeon', .56, ACC, 'd4:1.5 f4:.5 e4:1 | f4+a4:2.4 -:.6 | f4+ab4:1.5 d4+g4:1.2 -:.3 | -:2 a4:1 | g4+bb4:1! bb4+d5:1 a4+c5:1 | f4+a4:2 d4:.8 -:.2 | bb3+e4:1.5 f4:.5 bb3+g4:1 | e4:1~ g3+c#4:1.6~ -:.4 | a3+d4:2.4~ -:.6');
  rij(47, 'bas', .6, BAS, 'd2:1.8 -:.2 d2:1~ | a1:2.8 -:.2 | bb1:1.8 -:.2 bb1:1~ | a1:1 b1:1 c#2:1 | g2:2.8 -:.2 | f2:1.8 -:.2 f2:1~ | e2:2.8 -:.2 | a1:2.8 -:.2 | d2:2.8 -:.2');
  pof(47, gang, '332333222', 'gitaar', .4, GIT);
  voet(47, 'x--o--x--o-ox-----o--------');

  // Slot: d onderin blijft liggen, de gitaar heeft het laatste woord. Thuis op d, dus maat 1 kan zo volgen, ook na een stilte.
  rij(56, 'bas', .48, BAS, 'd2:2.6 -:.4 | d2:2.6~ -:.4 | d2:2.6~ -:.4');
  rij(56, 'gitaar', .42, GIT, '-:1 a3:.5 d4:1.5 | -:1 g3:.5 bb3:.5 e4:1 | f3:.4 a3:.4 d4:2.2~', { kort: 1 });
  rij(56, 'accordeon', .28, ACC, '-:3 | g3+bb3:2.4 -:.6 | f3+a3:2.2~ -:.8');

  // Laat: de klarinet weet hoe het afloopt, de piano staat achterin en wordt met een hand bespeeld.
  const L = { laag: 'laat' }, daal = { laag: 'laat', o: { glij: 1 } };
  rij(1, 'klarinet', .46, KLA, '-:1 d5:1.8~ -:.2 | -:3 | -:.5 c#5:1.5 a4:.8~ -:.2 | d5:2.4 -:.6 | -:3 | bb4:2.6~ -:.4 | a4:1.6 g4:1 -:.4 | f4:2.4~ -:.6', L);
  rij(10, 'klarinet', .48, KLA, '-:1 d4:1.6~ -:.4', L);
  rij(11, 'klarinet', .48, KLA, 'ab3:1.5 g3:1.5 | g3:.8~ -:2.2', daal);
  rij(15, 'klarinet', .46, KLA, 'd4:2.6~ -:.4 | c#4:2.4 -:.6', L);
  rij(21, 'klarinet', .46, KLA, 'c5:1.6~ -:1.4 | -:3 | d5:1.6~ -:1.4 | -:3 | -:3 | d5:1 bb4:1 g4:.8 -:.2 | -:1 a4:1.7 -:.3', L);
  rij(29, 'klarinet', .48, KLA, '-:1 a4:.9 g4:.9 -:.2 | f4:2.4~ -:.6 | -:1 d5:1.8 -:.2', L);
  rij(32, 'klarinet', .48, KLA, 'd5:2.8 -:.2 | c#5:2 -:1 | bb4:2.6~ -:.4 | a4:2.6~ -:.4 | bb4:2.6 -:.4 | a4:1.6 g4:1 -:.4 | f4:2.4~ -:.6', L);
  rij(42, 'klarinet', .50, KLA, 'd5:1.5 c5:.5 bb4:1 | -:2 d5:.9 -:.1 | d5:2.6 -:.4', L);
  rij(49, 'klarinet', .50, KLA, '-:3 | e5:1.5 c#5:.8 -:.7 | -:3 | d5:2.4 -:.6 | -:3 | a4:1.8~ -:1.2', L);
  rij(56, 'klarinet', .50, KLA, 'a4:2 e4:1 | g4:2.8~ -:.2 | d4:2.4~ -:.6', { ...L, kort: 1 });
  rij(3, 'piano', .46, PNO, '-:1 e5:1 c#5:1', L); rij(8, 'piano', .44, PNO, '-:1 a4:1 d5:1', L);
  rij(18, 'piano', .46, PNO, '-:1 f5:1 e5:1 | d5:3~', L);
  rij(20, 'piano', .42, PNO, 'c4+a4:3 | -:3 | bb3+g4:3 | -:3 | bb3+d4:3 | -:3 | -:1 e5:1 d5:1 | bb4:1~ a4:2~', L);
  rij(39, 'piano', .44, PNO, '-:1 c5:1 e5:1~ | -:1 c5:1 e5:1~ | -:1 b4:1 g5:1~ | -:3 | -:1 d5:1 a4:1~ | -:3 | -:1 d5:2~ | c#5:3~', L);
  rij(50, 'piano', .46, PNO, '-:1 g4:1 e4:1~', L); rij(58, 'piano', .42, PNO, '-:2 a4:1~', L);

  G.stukken.herberg = { titel: 'Bij Sjaan', uitleg: 'Binnen in de herberg, laat op de avond. Laag "laat" (0 tot 1) gaat open naarmate de nacht vordert.', tempo: 104, maat: M, lengte: 59 * M, lus: true, swing: .5, galm: .16, ruimte: 'kamer', speling: .012, v: 1.32, over: 1.5, onthoud: true, rust: [8, 18], noten: N };
})();
// Korte stukjes die over de lopende muziek heen mogen. Alles rond d. tune: true betekent: speel met Geluid.tune(naam), niet met Geluid.muziek.
(() => {
  const tune = (naam, titel, uitleg, tempo, lengte, delen, meer = {}) => { G.stukken[naam] = { titel, uitleg, tempo, maat: 4, lengte, lus: false, tune: true, galm: .18, ruimte: 'dorp', speling: .006, v: 1, over: .05, noten: delen.flat(), ...meer }; };
  const r = (i, v, p, t, tekst, meer = {}) => G.rij(tekst, { i, v, p, t, ...meer });

  // Hersteld: Gloop, maar hij zakt niet weg. Blijft op a staan. Aan het eind een tik met de hamer, voor de zekerheid.
  tune('hersteld', 'Weer heel', 'Iets in het dorp is weer heel.', 108, 6, [
    r('gitaar', .62, .15, 0, 'd4:.5 f4:.5 e4:.5 a4:2.5', { kort: 1 }),
    r('gitaar', .4, .15, 1.5, 'f3:.04 c4:.96 -:.5 a3:.05 d4:1.95~', { kort: 1 }),
    r('bas', .5, 0, 0, 'bb1:1.4 -:.1 c2:1.3 -:.2 d2:2.4'),
    r('accordeon', .5, -.3, 1.5, 'g3+c4:1.4 a3+d4:2.2~'),
    r('tik', .5, .3, 4.5, 'c4:.5')
  ], { v: 1.15 });

  // Bewijs: het zakken eerst, dan een sprong omhoog die nergens landt.
  tune('bewijs', 'Een aantekening', 'Je vindt een aanwijzing, hij komt in je boekje.', 96, 5, [
    r('piano', .55, .15, 0, 'a4:.5 ab4:.5 g4:1 -:.5 e5:2.3~', { kort: 1 }),
    r('pizz', .5, -.2, 0, 'd3:.5 -:.5 a3:.5 -:1 g3:.5'),
    r('basklarinet', .44, -.3, 1, 'e3:1.3 -:.2 a3:1.8~')
  ], { v: 1.65 });

  // Betrapt: een klap, ruim een tel niets, een akkoord dat blijft hangen, en een bas die het licht uitdoet.
  tune('betrapt', 'Nacht kwijt', 'De nacht is voorbij, iemand had je door.', 80, 5, [
    r('stamp', .8, 0, 0, 'c4:.5'), r('bom', .62, 0, 0, 'c4:.5'), r('piano', .55, .05, 0, 'd2+a2:.3'), r('gitaar', .5, .2, 0, 'd3+ab3:.2'),
    r('basklarinet', .5, -.15, 2, 'ab2:1.9~', { kort: 1 }), r('accordeon', .55, -.3, 2, 'd3+f3:1.7~'),
    r('bas', .6, 0, 4, 'd2:.7')
  ], { v: 1.2, demp: 0 });

  // Ochtend: gordijn open. De klarinet gaat om de as heen en komt boven uit.
  tune('ochtend', 'Nieuwe dag', 'De nieuwe dag begint, na de haan.', 92, 7, [
    r('gitaar', .46, .25, 0, 'f3:.5 bb3:.5 d4:.5 bb3:.5 | g3:.5 c4:.5 e4:.5 c4:.5 | a3:.5 d4:.5 e4:2~', { kort: 1.6 }),
    r('bas', .5, 0, 0, 'bb1:1.8 -:.2 c2:1.8 -:.2 d2:2.6'),
    r('klarinet', .46, -.25, .5, 'd4:.5 f4:.5 e4:1 g4:1.4 a4:2.6~')
  ], { v: 1.5, demp: 0 });

  // Dagklaar: alles zakt in stappen naar d, elke noot iets later dan de vorige.
  tune('dagklaar', 'Naar bed', 'De dag zit erop.', 76, 6, [
    r('piano', .52, .15, 0, 'a4:.75 ab4:.75 g4:.8 e4:.9 d4:2.6~', { kort: 1.2 }),
    r('piano', .34, .15, 0, 'd3+f3:1.5 e3+bb3:.8 g3+c#4:.9 f3+a3:2.6~', { kort: 1 }),
    r('bas', .48, 0, 0, 'bb1:1.4 -:.1 g1:.75 -:.05 a1:.85 -:.05 d2:2.3'),
    r('basklarinet', .5, -.3, 3.2, 'a2:2.4~')
  ], { v: 1.65, demp: 0 });
})();
// Het lijf van Gloop: nat, zwaar, bescheiden. Bellen (Minnaert), ruis door bewegende holtes, een doffe massa.
(() => {
  const S = G.SR, T = G.TAU, mix = (a, b, u) => a + (b - a) * u, glad = u => u <= 0 ? 0 : u >= 1 ? 1 : u * u * (3 - 2 * u);
  // Waarde langs punten [[u, waarde], ...], vloeiend ertussen.
  const lijn = p => u => { let i = 1; while (i < p.length - 1 && u > p[i][0]) i++; const [a, x] = p[i - 1], [b, y] = p[i]; return mix(x, y, glad((u - a) / (b - a))); };
  // Een luchtbel in vloeistof: de toon buigt omhoog terwijl hij uitsterft. Kleine bellen zijn hoger en korter. lang < 1 dempt extra.
  const bel = (b, t, f, v, lang = 1, buig = .12) => {
    const d = (.043 * f + .0014 * f ** 1.5) / (lang * .65), n = Math.min(b.length - (t * S | 0), 5.5 / d * S | 0), o = t * S | 0, op = Math.min(.006, 1.2 / f); let p = 0, e = v; const w = T * f / S, w1 = w * buig * d / S, e1 = Math.exp(-d / S), op1 = 1 / S / op;
    for (let i = 0; i < n; i++) { p += w + w1 * i; b[o + i] += Math.sin(p) * e * (i * op1 < 1 ? i * op1 : 1); e *= e1; } return b;
  };
  // Een zwerm bellen: veel kleine, een paar grote.
  const zwerm = (b, t, duur, aantal, laag, hoog, v, r, lang = 1) => { for (let i = 0; i < aantal; i++) { const g = r() ** 2.2, f = hoog * (laag / hoog) ** g; bel(b, t + duur * r(), f * (.95 + r() * .1), v * (.25 + .75 * g) * (.5 + r() * .5), lang, .06 + r() * .14); } return b; };
  // Doffe massa: zakkende grondtoon die snel dichtvalt.
  const plof = (b, t, van, naar, tau, v) => { const o = t * S | 0, n = Math.min(b.length - o, tau * 6 * S | 0); let p = 0, e = v, z = T * (van - naar) / S; const w = T * naar / S, e1 = Math.exp(-1 / S / tau), z1 = e1 ** 1.6, op = .004 * S; for (let i = 0; i < n; i++) { p += w + z; z *= z1; b[o + i] += Math.sin(p) * e * (i < op ? i / op : 1); e *= e1; } return b; };
  // Vaste ruisvoorraad en filters met losse variabelen: scheelt veel rekentijd in de browser.
  const RUIS = (() => { const r = G.rng(4711), b = new Float32Array(1 << 17); for (let i = 0; i < b.length; i++) b[i] = r() * 2 - 1; return b; })(), RM = RUIS.length - 1;
  // Vast filter over een hele buffer. soort: lp of hp.
  const zeef = (b, soort, f, q = .707) => {
    const w = T * f / S, c = Math.cos(w), al = Math.sin(w) / (2 * q), a0 = 1 + al, b1 = (soort === 'lp' ? 1 - c : -1 - c) / a0, b0 = Math.abs(b1) / 2, a1 = -2 * c / a0, a2 = (1 - al) / a0; let x1 = 0, x2 = 0, y1 = 0, y2 = 0;
    for (let i = 0; i < b.length; i++) { const x = b[i], y = b0 * x + b1 * x1 + b0 * x2 - a1 * y1 - a2 * y2; x2 = x1; x1 = x; y2 = y1; y1 = y; b[i] = y; } return b;
  };
  // Resonantie die beweegt: hoek(u) geeft [frequentie, breedte, sterkte]. Telt op bij uit.
  const holte = (x, uit, hoek) => {
    const n = x.length; let x1 = 0, x2 = 0, y1 = 0, y2 = 0;
    for (let i = 0; i < n;) { const [f, br, v] = hoek(i / n), w = T * Math.min(f, 16000) / S, al = Math.sin(w) * br / f / 2, a0 = 1 + al, b0 = al / a0, a1 = -2 * Math.cos(w) / a0, a2 = (1 - al) / a0; for (const e = Math.min(n, i + 32); i < e; i++) { const y = b0 * (x[i] - x2) - a1 * y1 - a2 * y2; x2 = x1; x1 = x[i]; y2 = y1; y1 = y; uit[i] += y * v; } } return uit;
  };
  // Ruis door een holte die beweegt. f en v zijn functies van 0..1 over de duur. ruw: hoe korrelig, korrel: korrels per seconde.
  const ruis = (b, t, duur, o, r) => {
    const n = duur * S | 0, s = t * S | 0, q = o.q ?? 2, kn = S / (o.korrel || 90), ruw = o.ruw || 0, x = new Float32Array(n), y = new Float32Array(n), z = new Float32Array(n), van = r() * RM | 0; let a = .5, c = .5;
    for (let i = 0; i < n; i++) x[i] = RUIS[van + i & RM];
    holte(x, y, u => { const f = o.f(u); return [f, f / q, 1.52 * Math.sqrt(S * q / (3.14 * f))]; }); holte(y, z, u => { const f = o.f(u); return [f, f / (q * .6), 1]; });
    if (ruw) for (let i = 0; i < n;) { const l = Math.max(8, kn * (.5 + r()) | 0); a = c; c = r() ** 2 * 1.7; for (let j = 0; j < l && i < n; j++, i++) z[i] *= 1 - ruw + ruw * (a + (c - a) * j / l); }
    let v0 = o.v(0); for (let i = 0; i < n;) { const e = Math.min(n, i + 32), v1 = o.v(e / n), d = (v1 - v0) / (e - i); for (; i < e; i++) { v0 += d; if (s + i < b.length) b[s + i] += z[i] * v0; } v0 = v1; } return b;
  };
  // Hout, steen, metaal: een paar eigentonen die elk hun eigen tempo uitsterven, plus een beetje aanraking.
  const blok = (b, t, tonen, v, r, zacht = .0012) => {
    const o = t * S | 0; for (const [f, a, tau] of tonen) { const w = T * f * (.985 + r() * .03) / S, n = Math.min(b.length - o, tau * 6.5 * S | 0), h = r() * .6, c = 2 * Math.cos(w), d1 = Math.exp(-1 / S / tau), d2 = Math.exp(-1 / S / zacht); let y0 = Math.sin(h - w), y1 = Math.sin(h), e1 = a * v, e2 = 1; for (let i = 0; i < n; i++) { b[o + i] += y1 * e1 * (1 - e2); const y = c * y1 - y0; y0 = y1; y1 = y; e1 *= d1; e2 *= d2; } }
    const tk = new Float32Array(.02 * S | 0), van = r() * RM | 0; for (let i = 0; i < tk.length; i++) tk[i] = RUIS[van + i & RM]; zeef(tk, 'lp', .35 / zacht); for (let i = 0; i < tk.length && o + i < b.length; i++) b[o + i] += tk[i] * Math.exp(-i / S / (zacht * 2.2)) * Math.min(1, i / 30) * v * .5; return b;
  };
  // Stem: glottispuls (Rosenberg) plus adem door bewegende klinkerholtes. o: duur, toon(u), hard(u), mond(u) -> [[f, breedte, sterkte], ...]
  const stem = (b, t, o, r) => {
    const n = o.duur * S | 0, s = t * S | 0, bron = new Float32Array(n), adem = new Float32Array(n), y = new Float32Array(n), trek = o.trek ?? .012, kraak = o.kraak || 0, op = o.open ?? .42, dicht = .2, ad = o.adem ?? .05, van = r() * RM | 0;
    let p = 0, oud = 0, f0 = 100, sch = 1, per = 0;
    for (let i = 0; i < n; i++) {
      if (i === 0 || p >= 1) { p -= i ? 1 : 0; per++; f0 = o.toon(i / n) * (1 + (r() - .5) * 2 * trek); sch = (1 - trek * 4 * r()) * (kraak && per % 2 ? 1 - kraak : 1); }
      p += f0 / S; const q = p % 1, st = q < op ? .5 - .5 * Math.cos(Math.PI * q / op) : q < op + dicht ? Math.cos(Math.PI / 2 * (q - op) / dicht) : 0;
      bron[i] = (st - oud) * S / 900 * sch; oud = st; adem[i] = RUIS[van + i & RM] * ad * (.35 + .65 * st);
    }
    zeef(bron, 'lp', o.zacht || 1500, .6); const kl = o.klank ?? 1; for (let i = 0; i < n; i++) bron[i] = bron[i] * kl + adem[i];
    const m = []; for (let i = 0; i <= n; i += 32) m.push(o.mond(i / n)); for (let j = 0; j < m[0].length; j++) { let k = 0; holte(bron, y, () => { const [f, w, v] = m[k++][j]; return [f, w, j & 1 ? -v : v]; }); }
    zeef(zeef(y, 'hp', 70), 'lp', 3800, .6); for (let i = 0; i < n;) { const h = o.hard(i / n), e = Math.min(n, i + 32), d = (o.hard(e / n) - h) / (e - i); for (let j = 0; i < e; i++, j++) if (s + i < b.length) b[s + i] += y[i] * (h + d * j); } return b;
  };
  // Afwerken: hoog wegnemen, eind naar nul, en varianten op gelijke sterkte brengen (piek hooguit .85, hardste 25 ms rond rms).
  const af = (b, { hoog = 5000, rms = .3, eind = .02, begin = .002 } = {}) => {
    zeef(zeef(b, 'lp', hoog, .6), 'hp', 45); G.rond(b, begin, eind);
    let m = 0, e = 0, top = 0; const w = .025 * S | 0; for (let i = 0; i < b.length; i++) { m = Math.max(m, Math.abs(b[i])); e += b[i] * b[i]; if (i >= w) e -= b[i - w] ** 2; top = Math.max(top, e / w); }
    const g = Math.min(.85 / m, rms / Math.sqrt(top)); for (let i = 0; i < b.length; i++) b[i] *= g; return b;
  };
  G.lijf = { mix, glad, lijn, bel, zwerm, plof, ruis, blok, stem, af };
  const maak = (naam, uitleg, varianten, v, doe, meer = {}) => G.fx[naam] = { maak: doe, varianten, v, galm: .07, ruimte: 'dorp', speling: .04, uitleg, ...meer };
  const bult = (piek, a = 1, b = 1) => u => u < piek ? (u / piek) ** a : (1 - (u - piek) / (1 - piek)) ** b;

  maak('slok', 'Gloop slokt iets kleins op', 5, .5, (r, k) => {
    const b = G.leeg(.36), dicht = [.15, .13, .17, .14, .16][k], f = [205, 235, 180, 255, 215][k];
    ruis(b, 0, dicht, { f: lijn([[0, 330], [1, [1000, 1250, 850, 1100, 1350][k]]]), q: 2.6, v: u => .13 * u ** 1.4 * (1 - glad((u - .9) / .1)), ruw: .55, korrel: 110 }, r); zwerm(b, dicht * .3, dicht * .6, 5, 500, 1300, .06, r);
    bel(b, dicht + .012, f, .55, .75, .2); plof(b, dicht + .01, 125, 72, .035, .4); bel(b, dicht + [.075, .06, .085, .07, .05][k], f * [1.45, 1.3, 1.6, .8, 1.35][k], .26, .7, .18);
    ruis(b, dicht + .01, .07, { f: u => mix(620, 260, u), q: 1.4, v: u => .2 * Math.min(1, u * 12) * (1 - u) ** 2 }, r); zwerm(b, dicht + .06, .1, 4 + k % 3, 420, 1100, .07, r); return af(b);
  });
  maak('slokgroot', 'Gloop slokt iets groots op, een lantaarn of een kip: het gaat moeizaam', 4, .52, (r, k) => {
    const b = G.leeg(.74), a = [.3, .34, .27, .32][k], c = [.47, .5, .43, .52][k], f = [150, 138, 165, 128][k], stap = [11, 9, 13, 10][k];
    ruis(b, 0, a, { f: u => mix(260, 720, u) * (1 + .16 * Math.sin(T * stap * u * a)), q: 2.4, v: u => .16 * glad(u * 2.5) * (.6 + .4 * Math.sin(T * stap * u * a)) * (1 - glad((u - .92) / .08)), ruw: .7, korrel: 60 }, r);
    stem(b, .04, { duur: a - .05, toon: u => mix(62, 84, u), hard: u => .22 * Math.sin(Math.PI * u), mond: () => [[230, 110, 1], [480, 160, .4]], trek: .09, zacht: 700, adem: .1 }, r);
    bel(b, a + .01, f * 1.3, .4, .6, .16); plof(b, a, 120, 80, .03, .3); ruis(b, a + .05, c - a - .06, { f: u => mix(300, 480, u), q: 3, v: u => .1 * u, ruw: .8, korrel: 45 }, r);
    bel(b, c, f, .75, .85, .22); plof(b, c, 110, 58, .06, .55); bel(b, c + .085, f * 1.55, .3, .7, .2); ruis(b, c, .1, { f: u => mix(520, 200, u), q: 1.2, v: u => .13 * (1 - u) ** 2 }, r); zwerm(b, c + .07, .13, 7 + k, 260, 900, .1, r); return af(b);
  });
  maak('spuug', 'Gloop spuugt iets uit', 5, .42, (r, k) => {
    const b = G.leeg(.34), a = [.1, .12, .085, .11, .13][k], f = [165, 150, 185, 140, 172][k];
    ruis(b, 0, a, { f: u => mix(170, 420, u * u), q: 2, v: u => .1 * u ** 1.6 * (1 - glad((u - .88) / .12)), ruw: .5, korrel: 70 }, r); bel(b, a * .45, 210 + 20 * k, .09, .6);
    ruis(b, a + .006, .085, { f: u => mix([950, 820, 1100, 760, 900][k], 330, glad(u * 1.5)), q: 1.1, v: u => .3 * Math.min(1, u * 14) * (1 - u) ** 2.4 }, r); plof(b, a + .004, f * 1.5, f * .5, .03, .6); bel(b, a + .03, f * 1.9, .2, .5, .1);
    zwerm(b, a + .04, .13, 6 + k, 480, 1700, .085, r, .8); return af(b);
  });
  maak('spuugver', 'Gloop gooit iets ver weg', 4, .42, (r, k) => {
    const b = G.leeg(.48), a = [.12, .14, .1, .13][k], top = [1250, 1050, 1400, 1150][k];
    ruis(b, 0, a, { f: u => mix(190, 620, u * u), q: 2.6, v: u => .14 * u ** 1.3 * (1 - glad((u - .9) / .1)), ruw: .5, korrel: 90 }, r); plof(b, a, 230, 68, .035, .65);
    ruis(b, a + .004, .06, { f: u => mix(1200, 500, u), q: .9, v: u => .32 * Math.min(1, u * 12) * (1 - u) ** 2 }, r); ruis(b, a + .03, .25 + .02 * k, { f: u => mix(top, 420, u ** .7), q: 1.8, v: u => .12 * glad(u * 6) * (1 - u) ** 1.6 }, r);
    zwerm(b, a + .03, .22, 9, 500, 1900, .075, r, .8); return af(b);
  });

  // Stappen klinken elke 0,3 seconde: laag, kort, zacht, en nooit twee keer hetzelfde.
  const stap = (r, k, o) => {
    const b = G.leeg(o.lang || .13), kn = [.0, .5, .2, .8, .35, 1, .65, .12, .9, .45][k % 10], laat = .012 + r() * .022;
    ruis(b, 0, .055 + .03 * r(), { f: u => mix(mix(250, 390, kn), 190, u), q: 1.1, v: u => .17 * Math.sin(Math.PI * u ** .6) ** 1.5, ruw: .4, korrel: 80 }, r); plof(b, .008, mix(120, 160, kn), mix(72, 92, 1 - kn), .018 + r() * .01, .3);
    bel(b, laat, mix(170, 330, r()), .13 + .1 * r(), .6, .15); if (k % 3) bel(b, laat + .025 + r() * .02, mix(300, 560, r()), .05 + .04 * r(), .6, .15); return b;
  };
  const STAP = { speling: .07, galm: .03 };
  maak('stap', 'Gloop kruipt over gras of zand', 10, .13, (r, k) => af(stap(r, k, {}), { hoog: 1500, eind: .035, begin: .004 }), STAP);
  maak('stapsteen', 'Gloop kruipt over plavuizen', 8, .14, (r, k) => { const b = stap(r, k, {}); ruis(b, .004, .03, { f: u => mix(900 + 60 * k, 600, u), q: 1.3, v: u => .13 * Math.sin(Math.PI * u) }, r); bel(b, .05 + r() * .03, 520 + 420 * r(), .11, .7); blok(b, .008, [[390 + 25 * r(), .14, .008], [730 + 60 * r(), .09, .006], [1180, .04, .004]], 1, r, .002); return af(b, { hoog: 2400, eind: .03, begin: .003 }); }, { ...STAP, galm: .07 });
  maak('staphout', 'Gloop kruipt over planken', 8, .14, (r, k) => { const b = stap(r, k, { lang: .17 }), f = [148, 162, 139, 171, 155, 180, 144, 166][k]; blok(b, .008, [[f, .36, .032], [f * 2.32, .2, .02], [f * 3.9, .1, .012], [f * 5.6, .04, .007]], 1, r, .003); if (k === 3 || k === 6) ruis(b, .05, .08, { f: u => mix(420, 520, u), q: 9, v: u => .05 * Math.sin(Math.PI * u), ruw: .9, korrel: 70 }, r); return af(b, { hoog: 1900, eind: .04, begin: .003 }); }, { ...STAP, galm: .06, ruimte: 'kamer' });
  maak('stapnat', 'Gloop kruipt door een plas of langs het water', 8, .16, (r, k) => { const b = stap(r, k, { lang: .2 }); ruis(b, .006, .075, { f: u => mix(650 + 50 * (k % 4), 1050, u), q: .9, v: u => .12 * Math.sin(Math.PI * u ** .5) ** 2, ruw: .6, korrel: 130 }, r); zwerm(b, .015, .11, 6 + k % 4, 380, 1700, .15, r); return af(b, { hoog: 2800, eind: .04, begin: .003 }); }, STAP);

  maak('plat', 'Gloop maakt zich plat en glijdt onder een deur door', 3, .42, (r, k) => {
    const b = G.leeg(.68), h = [1, .88, 1.12][k]; plof(b, .01, 125, 70, .04, .28); ruis(b, 0, .66, { f: u => h * lijn([[0, 520], [.3, 270], [.75, 340], [1, 230]])(u), q: 2.8, v: u => .2 * glad(u * 5) * (1 - glad((u - .55) / .45)), ruw: .65, korrel: 48 + 14 * k }, r);
    ruis(b, .06, .5, { f: u => h * lijn([[0, 1300], [.4, 820], [1, 950]])(u), q: 2, v: u => .045 * Math.sin(Math.PI * u), ruw: .8, korrel: 75 }, r); zwerm(b, .08, .45, 10, 260, 900, .11, r); return af(b, { rms: .24 });
  });
  maak('plop', 'Gloop zit weer in zijn vorm', 4, .48, (r, k) => {
    const b = G.leeg(.4), f = [158, 176, 145, 190][k], w = [13, 11.5, 14.5, 12.5][k]; ruis(b, 0, .07, { f: u => mix(260, 560, u), q: 2.2, v: u => .13 * u * (1 - glad((u - .85) / .15)), ruw: .5 }, r); bel(b, .062, f, .6, .8, .2); plof(b, .06, 115, 66, .045, .35);
    ruis(b, .09, .28, { f: u => 290 + 70 * Math.sin(T * w * u * .28) * (1 - u), q: 2.4, v: u => .15 * (.5 - .5 * Math.cos(T * w * u * .28)) * (1 - u) ** 2 }, r); zwerm(b, .12, .13, 4, 380, 900, .08, r); return af(b);
  });
  maak('plak', 'Gloop kleeft aan het plafond', 4, .42, (r, k) => {
    const b = G.leeg(.36); ruis(b, 0, .045, { f: u => mix(780 + 90 * k, 380, u), q: 1, v: u => .26 * Math.min(1, u * 8) * (1 - u) ** 1.6 }, r); plof(b, .003, 170, 88, .024, .42);
    const n = 5 + k; for (let i = 0; i < n; i++) { const t = .07 + .2 * (i + r() * .7) / n; ruis(b, t, .014, { f: () => 620 + 700 * r(), q: 2.5, v: u => .11 * (1 - i / n * .6) * Math.sin(Math.PI * u) }, r); bel(b, t + .002, 360 + 420 * r(), .11 * (1 - i / n * .6), .6); } return af(b);
  });
  maak('landen', 'Gloop landt', 4, .48, (r, k) => {
    const b = G.leeg(.36); plof(b, .002, [150, 135, 165, 142][k], [62, 56, 68, 60][k], .055, .75); ruis(b, 0, .1, { f: u => mix(560 + 70 * k, 220, u ** .6), q: .9, v: u => .24 * Math.min(1, u * 14) * (1 - u) ** 2 }, r); bel(b, .05 + .01 * k, 185 + 22 * k, .24, .7);
    ruis(b, .1, .16, { f: u => mix(330, 250, u), q: 2, v: u => .08 * Math.sin(Math.PI * u) ** 2 }, r); zwerm(b, .05, .16, 7, 340, 1100, .09, r); return af(b);
  });
  maak('buikvol', 'De buik is vol, het past niet', 3, .46, (r, k) => {
    const b = G.leeg(.36), g = [.12, .135, .105][k]; for (let j = 0; j < 2; j++) { const t = .004 + j * g, z = j ? .72 : 1; plof(b, t, 170 - 14 * k, 92, .03, .5 * z); ruis(b, t, .07, { f: u => mix(330, 210, u), q: 1.3, v: u => .17 * z * Math.min(1, u * 9) * (1 - u) ** 2 }, r); stem(b, t + .008, { duur: .085, toon: u => mix(j ? 88 : 98, j ? 76 : 88, u), hard: u => .22 * z * Math.sin(Math.PI * u ** .7), mond: () => [[250, 90, 1], [560 + 40 * k, 160, .25]], trek: .04, zacht: 600, adem: .06 }, r); }
    return af(b, { hoog: 1800 });
  });
  maak('meng', 'Gloop schudt zijn buik om twee dingen te mengen', 3, .44, (r, k) => {
    const b = G.leeg(1.04), n = [5, 6, 5][k]; let t = .01;
    for (let i = 0; i < n; i++) { const d = .92 / n * (.92 + r() * .16) * (k === 2 ? 1.12 - i * .055 : 1), heen = i % 2, z = .75 + .25 * Math.sin(Math.PI * (i + .5) / n);
      ruis(b, t, d * .95, { f: u => heen ? mix(300, 640, glad(u)) : mix(560, 250, glad(u)), q: 1.9, v: u => .22 * z * Math.sin(Math.PI * u ** .8) ** 1.6, ruw: .5, korrel: 65 }, r); plof(b, t + d * .55, 135, 78, .03, .36 * z); bel(b, t + d * .6, 185 + 110 * r(), .22 * z, .75, .16); zwerm(b, t + d * .35, d * .6, 6, 330, 1100, .12 * z, r);
      if (i === 1 || i === 3) blok(b, t + d * .62, [[310 + 90 * r(), .16, .014], [690 + 80 * r(), .07, .008]], 1, r, .003); t += d * .98; }
    return af(b, { eind: .05 });
  });
  maak('menggoed', 'Het mengen is gelukt', 3, .48, (r, k) => {
    const b = G.leeg(.62), f = [172, 160, 184][k]; bel(b, .01, f * 1.5, .3, .8); ruis(b, 0, .12, { f: u => mix(480, 300, u), q: 1.8, v: u => .11 * Math.sin(Math.PI * u) }, r); bel(b, .13 + .012 * k, f, .6, .95, .16); plof(b, .13 + .012 * k, 118, 70, .05, .42);
    stem(b, .22, { duur: .34, toon: u => mix(94, 82, u) + 3 * Math.sin(Math.PI * u) + k * 3, hard: u => .34 * Math.sin(Math.PI * u ** .75) ** 1.4, mond: u => [[255, 80, 1], [mix(640, 540, u), 170, .22]], trek: .02, zacht: 650, adem: .09 }, r); zwerm(b, .22, .24, 6, 420, 950, .07, r); return af(b, { eind: .05 });
  });
  maak('mengfout', 'Het mengen mislukt: doffe lucht die ontsnapt', 4, .3, (r, k) => {
    const b = G.leeg([.42, .36, .48, .4][k]), d = [.27, .2, .32, .24][k], h = [88, 98, 80, 92][k]; plof(b, .004, 140, 85, .018, .2);
    stem(b, .025, { duur: d, toon: u => h * lijn([[0, .86], [.25, 1.08], [1, .74]])(u), hard: u => .16 * glad(u * 9) * (1 - glad((u - .45) / .55)) * (.82 + .18 * Math.sin(T * (17 + k) * u * d)), mond: u => [[lijn([[0, 280], [.3, 430], [1, 290]])(u), 100, 1], [lijn([[0, 720], [.35, 920], [1, 640]])(u), 150, .5], [2150, 260, .08]], trek: .1, kraak: .45, zacht: 1300, adem: .16, open: .34 }, r);
    ruis(b, .025, d, { f: u => mix(520, 300, u), q: 1.4, v: u => .2 * Math.sin(Math.PI * u ** .5), ruw: .5, korrel: 34 }, r); ruis(b, .025 + d * .8, .12, { f: u => mix(640, 420, u), q: 1.5, v: u => .055 * Math.sin(Math.PI * u ** .6) }, r); bel(b, .03 + d, 270 + 30 * k, .08, .6); return af(b, { hoog: 3200 });
  });
  maak('klont', 'De klont geeft niet mee', 3, .46, (r, k) => {
    // Trekken: rukjes die steeds sneller komen, tot het terugveert.
    const b = G.leeg(.88), eind = [.52, .58, .47][k]; let t = .02; while (t < eind) { const u = t / eind; ruis(b, t, .024, { f: () => mix(230, 520, u) * (.94 + r() * .12), q: 3.4, v: x => (.1 + .19 * u) * (1 - x) * Math.min(1, x * 7) }, r); bel(b, t, mix(140, 260, u) * (.75 + r() * .5), .03 + .03 * u, .45, .08); t += mix(.07, .022, u) * (.7 + .6 * r()); }
    ruis(b, .02, eind, { f: u => mix(210, 430, u), q: 2.2, v: u => .07 * u, ruw: .6, korrel: 40 }, r); plof(b, eind + .03, 140, 62, .055, .7); ruis(b, eind + .028, .09, { f: u => mix(620, 230, u), q: 1, v: u => .2 * Math.min(1, u * 12) * (1 - u) ** 2 }, r); bel(b, eind + .1, 190 + 15 * k, .26, .7); bel(b, eind + .19, 165, .11, .7); zwerm(b, eind + .06, .14, 5, 360, 800, .08, r); return af(b, { eind: .04 });
  });
  maak('schrik', 'Gloop schrikt en krimpt', 4, .42, (r, k) => {
    const b = G.leeg(.32), a = [.12, .1, .14, .11][k]; ruis(b, 0, a, { f: u => mix(420, 1250 - 90 * k, u ** .8), q: 1.7, v: u => .2 * u ** .7 * (1 - glad((u - .85) / .15)) }, r); stem(b, .005, { duur: a, toon: u => mix(105, 150, u), hard: u => .16 * Math.sin(Math.PI * u), mond: u => [[mix(300, 420, u), 120, 1], [mix(800, 1050, u), 180, .4]], adem: .3, trek: .04 }, r);
    bel(b, a + .012, 245 - 17 * k, .5, .5, .1); plof(b, a + .01, 150, 95, .022, .36); zwerm(b, a + .03, .09, 4, 450, 1000, .08, r); return af(b);
  });
  maak('zucht', 'Gloop zucht', 3, .36, (r, k) => {
    const d = [.95, .8, 1.1][k], b = G.leeg(d + .08), v = u => glad(u / .22) * (1 - glad((u - .25) / .75)); ruis(b, 0, d, { f: u => mix([620, 700, 560][k], 330, glad(u)), q: 1.5, v: u => .2 * v(u), ruw: .15, korrel: 25 }, r); ruis(b, 0, d, { f: u => mix(1450, 950, u), q: 2, v: u => .045 * v(u) }, r);
    stem(b, .06, { duur: d * .72, toon: u => mix(104, 74, glad(u)) - 3 * k, hard: u => .3 * v(u), mond: u => [[mix(430, 290, u), 110, 1], [mix(900, 680, u), 170, .3]], trek: .03, zacht: 700, adem: .15 }, r); bel(b, d * .84, 215, .07, .8); return af(b, { rms: .22, eind: .08, begin: .02 });
  });
  maak('blub', 'Gloop praat: een korte natte klank', 6, .36, (r, k) => {
    // vraag, vlak, neer, dubbel, aarzelend, kort
    const d = [.26, .2, .24, .32, .3, .13][k], h = [[[0, 92], [.5, 98], [1, 134]], [[0, 104], [1, 101]], [[0, 124], [.3, 118], [1, 78]], [[0, 112], [.45, 96], [.55, 108], [1, 86]], [[0, 90], [.4, 88], [.7, 101], [1, 95]], [[0, 118], [1, 100]]][k], b = G.leeg(d + .09), dub = k === 3;
    const mond = lijn(dub ? [[0, 0], [.22, 1], [.47, .05], [.72, .8], [1, 0]] : k === 4 ? [[0, 0], [.35, .3], [.7, 1], [1, .1]] : [[0, 0], [.42, 1], [1, .05]]);
    stem(b, .012, { duur: d, toon: lijn(h), hard: u => 1.5 * glad(u * 8) * (1 - glad((u - .7) / .3)) * (.3 + .7 * mond(u)), mond: u => { const m = mond(u); return [[mix(240, [430, 390, 460, 420, 370, 440][k], m), 95, 1], [mix(620, [1000, 820, 940, 880, 760, 900][k], m), 140, .45], [2100, 250, .05]]; }, trek: .03, zacht: 1000, adem: .12 }, r);
    bel(b, .006, 235 + 12 * k, .13, .6, .16); const n = dub ? 2 : 1; for (let j = 0; j < n; j++) bel(b, .012 + d * (dub ? .47 + j * .5 : .92), [330, 250, 205, 260, 280, 240][k] * (1 - j * .2), .2, .7, .18); zwerm(b, d * .2, d * .8, 6, 340, 1000, .09, r); return af(b, { hoog: 3000 });
  });
})();
// Vensters, boekje en gesprekken: hout, papier en touw. En de mompelstemmen van de bewoners.
(() => {
  const { mix, glad, lijn, bel, zwerm, plof, ruis, blok, stem, af } = G.lijf, T = G.TAU;
  const maak = (naam, uitleg, varianten, v, doe, meer = {}) => G.fx[naam] = { maak: doe, varianten, v, speling: .03, uitleg, ...meer };
  // Houtblokje met vier eigentonen. droog < 1 is kort en dof.
  const hout = (b, t, f, v, r, droog = 1, zacht = .0015) => { const w = () => .5 + r(), s = () => .88 + r() * .24; return blok(b, t, [[f, .5, .026 * droog], [f * 2.41 * s(), .3 * w(), .016 * droog * w()], [f * 3.86 * s(), .16 * w(), .009 * droog * w()], [f * 5.7 * s(), .06 * w(), .005 * droog]], v, r, zacht); };
  // Papier: ruis die ritselt in vlaagjes, met af en toe een knak in het blad.
  const papier = (b, t, d, f, v, r, knak = 6) => { ruis(b, t, d, { f, q: 1, v: u => v * Math.sin(Math.PI * u ** .8) ** 1.3, ruw: .75, korrel: 140 }, r); for (let i = 0; i < knak; i++) { const p = r(), s = t + d * (.1 + .8 * p); ruis(b, s, .006 + r() * .008, { f: () => f(p) * (.7 + r() * .7), q: 1.4, v: u => v * (.4 + .5 * r()) * Math.sin(Math.PI * u) }, r); } return b; };

  maak('vensteropen', 'Een venster gaat open: touw, papier, houten lat', 3, .17, (r, k) => {
    const b = G.leeg(.32), h = [205, 190, 222][k]; for (let i = 0; i < 6; i++) ruis(b, .005 + i * .017 + r() * .006, .013, { f: () => 380 + 45 * i, q: 3, v: u => .07 * Math.sin(Math.PI * u) }, r); papier(b, .03, .15, u => mix(900, 1900, u), .075, r); hout(b, .135 + .012 * k, h, .6, r); hout(b, .19 + .01 * k, h * 1.28, .2, r, .7); return af(b, { hoog: 3600 });
  });
  maak('vensterdicht', 'Het venster gaat dicht', 3, .16, (r, k) => { const b = G.leeg(.27), h = [168, 156, 182][k]; papier(b, 0, .11, u => mix(1600, 700, u), .08, r, 4); hout(b, .085 + .008 * k, h, .65, r, .9, .002); plof(b, .085 + .008 * k, 130, 85, .02, .2); return af(b, { hoog: 3000 }); });
  maak('kies', 'Door keuzes lopen', 6, .11, (r, k) => { const b = G.leeg(.055); hout(b, .001, [395, 455, 335, 425, 490, 362][k], .5, r, [.32, .28, .36, .3, .26, .4][k], [.0014, .001, .0018, .0012, .0016, .001][k]); return af(b, { hoog: 2600, begin: .0005 }); }, { speling: .05 });
  maak('bevestig', 'Een keuze bevestigen: een houten schuif valt in zijn gleuf', 4, .17, (r, k) => { const b = G.leeg(.17), h = [262, 248, 280, 236][k], t = [.03, .038, .026, .034][k]; ruis(b, 0, t, { f: u => mix(600, 900, u), q: 1.6, v: u => .05 * u, ruw: .5 }, r); hout(b, t * .3, h * 1.6, .16, r, .4); hout(b, t, h, .7, r, .8); return af(b, { hoog: 3000 }); });
  maak('terug', 'Een stap terug', 4, .15, (r, k) => { const b = G.leeg(.15), h = [186, 174, 198, 180][k]; hout(b, .002, h * 1.25, .4, r, .45, .002); ruis(b, .008, .05, { f: u => mix(760, 420, u), q: 1.4, v: u => .07 * Math.sin(Math.PI * u), ruw: .5 }, r); hout(b, .045 + .005 * k, h, .4, r, .6, .003); return af(b, { hoog: 2200 }); });
  maak('blader', 'Een bladzijde in het boekje omslaan', 5, .16, (r, k) => {
    const d = [.3, .26, .34, .28, .32][k], b = G.leeg(d + .09), top = [1900, 2200, 1700, 2050, 1800][k]; papier(b, 0, d, lijn([[0, 850], [[.55, .45, .62, .4, .5][k], top], [1, 900]]), .12, r, 9); ruis(b, d - .035, .06, { f: u => mix(520, 300, u), q: 1, v: u => .15 * Math.min(1, u * 6) * (1 - u) ** 2 }, r); return af(b, { hoog: 3400, eind: .03 });
  });
  maak('schrijf', 'Een potlood noteert een bewijs', 4, .15, (r, k) => {
    // Halen heen en weer: snel in het midden van een haal, bijna stil bij het keren.
    const b = G.leeg(.64), kist = [G.leeg(.64)]; let t = .012, i = 0; while (t < .54) { const d = .035 + r() * [.05, .035, .065, .045][k], z = .6 + r() * .4, f = (i % 2 ? 1500 : 1850) * (.9 + r() * .2); ruis(b, t, d, { f: u => f * (.72 + .45 * Math.sin(Math.PI * u)), q: 1.3, v: u => .13 * z * Math.sin(Math.PI * u) ** .8, ruw: .6, korrel: 260 }, r); ruis(kist[0], t, d, { f: () => 330, q: 2.5, v: u => .06 * z * Math.sin(Math.PI * u) }, r); blok(kist[0], t, [[290, .05, .009], [640, .03, .006]], z, r, .002); t += d + (r() < .28 ? .05 + r() * .03 : .006); i++; }
    G.erbij(b, kist[0]); blok(b, .56, [[270, .16, .016], [610, .1, .01], [1050, .05, .006]], .9, r, .0015); return af(b, { hoog: 3600, eind: .03 });
  });
  maak('vak', 'Een vakje in de buik wisselen', 5, .16, (r, k) => { const b = G.leeg(.1), f = [255, 300, 220, 335, 275][k]; bel(b, .003, f, .5, .45, .12); ruis(b, 0, .03, { f: u => mix(560, 340, u), q: 1.2, v: u => .13 * Math.sin(Math.PI * u) }, r); blok(b, .002, [[f * (1.7 + r() * .8), .16, .007], [f * (3 + r()), .07, .004]], 1, r, .002); if (k % 2) bel(b, .034, f * 1.7, .12, .5); return af(b, { hoog: 1900 }); });
  maak('kannie', 'Dat kan niet: twee doffe kloppen', 3, .18, (r, k) => { const b = G.leeg(.24), h = [150, 140, 161][k], t = [.095, .105, .088][k]; for (const [s, z] of [[.003, 1], [.003 + t, .78]]) { hout(b, s, h * (s > .05 ? .94 : 1), .5 * z, r, .5, .004); ruis(b, s, .035, { f: () => 260, q: 1, v: u => .12 * z * (1 - u) ** 2 * Math.min(1, u * 8) }, r); } return af(b, { hoog: 1500 }); });
  maak('stempel', 'Doel gehaald: een stempel op papier', 3, .42, (r, k) => {
    const b = G.leeg(.42), t = [.05, .055, .045][k], h = [128, 120, 137][k]; ruis(b, 0, t, { f: u => mix(500, 800, u), q: 1.3, v: u => .04 * u }, r); plof(b, t, [150, 132, 166][k], [68, 61, 77][k], [.04, .046, .034][k], .62); hout(b, t, h, .55, r, 1.3, .002); ruis(b, t, .04, { f: u => mix(1300, 600, u), q: .9, v: u => .2 * Math.min(1, u * 14) * (1 - u) ** 2 }, r);
    for (let i = 0; i < 5; i++) ruis(b, t + .15 + i * .013 + r() * .006, .012, { f: () => 700 + 160 * i, q: 2, v: u => .05 * Math.sin(Math.PI * u) }, r); hout(b, t + .235, h * 2.1, .1, r, .6); return af(b, { hoog: 3200 });
  }, { galm: .06, ruimte: 'kamer' });
  maak('munt', 'Een muntje valt op de toonbank', 4, .18, (r, k) => {
    // Kleine koperen munt: valt op hout, stuitert, en wordt door het blad gesmoord.
    const b = G.leeg(.36), f = [1510, 1390, 1620, 1460][k]; let t = .003, gat = [.085, .07, .098, .078][k], z = 1; for (let i = 0; i < 5 + k % 2; i++) { const w = .9 + r() * .2; blok(b, t, [[f, .16 * w, .03], [f * 1.013, .12, .024], [f * 1.72, .1 * w, .018], [f * 2.63, .05, .01]], z, r, .0007); hout(b, t, 255 + 20 * r(), .42 * z, r, .5); t += gat * (.92 + r() * .16); gat *= .66; z *= .62; } return af(b, { hoog: 4500, begin: .0005 });
  });
  maak('tekst', 'Een lettergreep in een gesprek', 6, .045, (r, k) => { const b = G.leeg(.04); ruis(b, 0, .02, { f: u => mix([520, 610, 470, 560, 660, 500][k], 330, u), q: 1.2, v: u => .2 * Math.sin(Math.PI * u ** .7) }, r); blok(b, .001, [[[310, 365, 270, 335, 400, 290][k], .1 + .12 * r(), .004 + .003 * r()], [[720, 850, 640, 930, 780, 1010][k], .04 + .07 * r(), .003]], 1, r, .002); return af(b, { hoog: 1600, begin: .001, eind: .008 }); }, { speling: .06 });

  // Bewoners mompelen met de mond bijna dicht. Klinkers: [holte 1, holte 2]. Vijf lettergrepen per persoon, elk met eigen klinker en verloop.
  const KL = { oe: [310, 760], o: [420, 840], u: [350, 1150], e: [430, 1450], a: [560, 1080], m: [260, 900] };
  const VERLOOP = [[1, 1.02, .93], [.95, 1, 1.05], [1.05, 1, .88], [.98, .96, .97], [.94, 1.06, .96]];
  const bewoner = (naam, wie, o) => maak('stem_' + naam, wie, 5, o.v || .2, (r, k) => {
    const hl = (o.helder ?? .4) * 2, d = o.duur[k], b = G.leeg(d + .025), [w1, w2] = o.klinkers[k].split('-'), A = KL[w1], B = KL[w2 || 'm'], M = KL.m, h = VERLOOP[k].map(x => 1 + (x - 1) * (o.zwaai ?? 1)), top = o.top || .4, L = o.lengte || 1, na = o.neus || 0;
    const holte = j => lijn([[0, M[j]], [.28, A[j]], [.68, mix(A[j], B[j], .5)], [1, mix(B[j], M[j], .5)]]), f1 = holte(0), f2 = holte(1);
    stem(b, .003, { duur: d, toon: u => o.toon * lijn([[0, h[0]], [.45, h[1]], [1, h[2]]])(u) * (1 + (o.beef || 0) * Math.sin(T * 23 * u * d + k)), hard: u => glad(u / (o.aanzet || .18)) * (1 - glad((u - top) / (1 - top))),
      mond: u => [[f1(u) * L, 85 + na * 50, 1 - na * .35], [f2(u) * L, 130 + na * 40, hl], [2450 * L, 260, hl * .22], ...(na ? [[265, 70, na], [1020, 130, na * .7]] : [])], zacht: o.zacht || 1300, adem: o.adem ?? .08, trek: o.trek ?? .012, kraak: o.kraak || 0, open: o.open, klank: o.klank }, r);
    return af(b, { hoog: 3000, rms: .27, eind: .015 });
  }, { speling: .025, galm: .04, ruimte: 'dorp' });
  bewoner('truus', 'Truus, smid: laag en droog', { toon: 148, duur: [.13, .11, .15, .12, .14], klinkers: ['o-oe', 'a-u', 'oe-m', 'u-o', 'o-a'], zwaai: .6, kraak: .22, trek: .02, adem: .05, helder: .4, zacht: 1200, open: .36, lengte: 1.04 });
  bewoner('bol', 'Bol, bakker: nerveus', { toon: 172, duur: [.09, .1, .08, .11, .095], klinkers: ['e-u', 'u-e', 'a-e', 'o-u', 'e-e'], zwaai: 1.7, beef: .035, trek: .03, adem: .12, helder: .5, zacht: 1500, aanzet: .12 });
  bewoner('prul', 'Prul, burgemeester: opgeblazen, door de neus', { toon: 112, duur: [.17, .15, .18, .14, .165], klinkers: ['a-o', 'o-m', 'a-u', 'e-a', 'o-a'], zwaai: 1.25, neus: .75, adem: .05, helder: .5, zacht: 1500, top: .55, lengte: .95 });
  bewoner('kaat', 'Kaat: kortaf', { toon: 196, duur: [.085, .08, .095, .08, .09], klinkers: ['a-m', 'e-m', 'o-m', 'u-m', 'a-e'], zwaai: .9, adem: .04, helder: .55, zacht: 1700, aanzet: .08, top: .3, open: .34, lengte: 1.08 });
  bewoner('mina', 'Mina: jong en rustig', { toon: 222, duur: [.14, .13, .16, .12, .15], klinkers: ['oe-u', 'u-oe', 'o-m', 'e-u', 'oe-o'], zwaai: .7, adem: .16, helder: .28, zacht: 950, aanzet: .3, top: .45, lengte: 1.12, open: .5 });
  bewoner('sjaan', 'Sjaan: hees', { toon: 134, duur: [.13, .15, .12, .16, .14], klinkers: ['a-o', 'o-u', 'e-o', 'oe-a', 'u-m'], zwaai: .9, kraak: .3, trek: .06, adem: .6, klank: .6, helder: .5, zacht: 1100, aanzet: .22, lengte: 1.02 });
})();
// Effecten van het dorp: hout, ijzer, water, vuur, stof. Alles uit trillende eigentonen, kleef-slip, bellen en gefilterde ruis.
(() => {
  const S = G.SR, T = G.TAU, bult = (u, a = .3) => u <= 0 || u >= 1 ? 0 : u < a ? Math.sin(u / a * Math.PI / 2) ** 2 : Math.cos((u - a) / (1 - a) * Math.PI / 2) ** 2;
  const w = (x, u) => typeof x === 'function' ? x(u) : x;
  // Vloeiende lijn door punten [[t, waarde], ...]
  const lijn = p => t => { if (t <= p[0][0]) return p[0][1]; for (let i = 1; i < p.length; i++) if (t < p[i][0]) { const k = (t - p[i - 1][0]) / (p[i][0] - p[i - 1][0]); return p[i - 1][1] + (p[i][1] - p[i - 1][1]) * (.5 - .5 * Math.cos(Math.PI * k)); } return p[p.length - 1][1]; };
  // Klap in een aandrijfbuffer: halve sinus van zoveel ms met wat ruis. Korter is harder materiaal.
  const klap = (x, t, ms, v, r, ruw = .3) => { if (ms > 1.8) klap(x, t, .6, v * ruw * .4, r, .5); // het eerste contact is altijd kort en geeft het hoog
    const n = Math.max(2, ms * S / 1800 | 0), o = t * S | 0; for (let i = 0; i < n && o + i < x.length; i++) x[o + i] += v * Math.sin(Math.PI * i / n) * (1 - ruw + ruw * (r() * 2 - 1) * 2) * 30 / n; };
  // Kleef-slip: het scharnier blijft hangen en schiet los, onregelmatig. tempo en kracht lopen met u van 0 tot 1.
  const slip = (x, t, duur, tempo, kracht, r, los = .22) => { let s = 0, dwaal = 0; while (s < duur) { const u = s / duur, a = w(kracht, u) * (.45 + .55 * r()); klap(x, t + s, .25 + r() * .35, a, r, .4); klap(x, t + s + .0006, .7, -a * .55, r, .2); dwaal = dwaal * .85 + (r() - .5) * .3; s += Math.max(.0012, (1 + dwaal + (r() - .5) * los) / w(tempo, u)); } };
  // Aandrijving door een rij eigentonen [Hz, sterkte, uitsterftijd in s]
  const bank = (x, tonen, uit = G.leeg(x.length / S), v = 1) => { for (const [f, a, tau] of tonen) { if (f > S * .45) continue; const d = Math.exp(-1 / (tau * S)), c = 2 * d * Math.cos(T * f / S), e = d * d, g = a * v * Math.sin(T * f / S) * .055 * (f / 300) ** .5; let p = 0, q = 0; for (let i = 0; i < uit.length; i++) { const y = g * x[i] + c * p - e * q + 1e-20; q = p; p = y; uit[i] += y; } } return uit; };
  // Eigentonen van een stuk hout: f0, demping (groter klinkt langer), helderheid
  const hout = (f0, demp, helder, r) => [1, 1.57, 2.41, 3.36, 4.72, 6.4, 8.9, 12.3, 17].map((k, i) => { const f = f0 * k * (.96 + r() * .08); return [f, helder ** (i * .8) * (.8 + r() * .4), demp * (120 / f) ** .6]; });
  const ijzer = (f0, lang, helder, r) => [1, 1.83, 2.71, 3.94, 5.3].map((k, i) => [f0 * k * (.98 + r() * .04), helder ** i, lang * k ** -.7]);
  // Gefilterde ruis met bewegende toon en omhulling (beide van u)
  const ruis = (b, t, duur, soort, f, q, env, v, r) => { const h = G.filter(soort, w(f, 0), q), n = duur * S | 0, o = t * S | 0; let e = 0; for (let i = 0; i < n && o + i < b.length; i++) { if (!(i & 31)) { const u = i / n; if (typeof f === 'function') h.zet(f(u)); e = w(env, u) * v; } const y = h(r() * 2 - 1) * e; if (o + i >= 0) b[o + i] += y; } return b; };
  const SIN = Float32Array.from({ length: 4097 }, (_, i) => Math.sin(T * i / 4096)), sin1 = p => { const x = (p - Math.floor(p)) * 4096, j = x | 0; return SIN[j] + (SIN[j + 1] - SIN[j]) * (x - j); }; // p in hele rondjes
  // Luchtbel in water (Minnaert): kleiner is hoger en korter, de toon loopt op terwijl hij uitsterft
  const bel = (b, t, f, v, stijg = .12) => { const s = 3 / f, d = .13 / s + .0072 * s ** -1.5, n = Math.min(5 / d, .5) * S | 0, o = t * S | 0, k = Math.exp(-d / S), dp = f * stijg * d / S / S; let p = 0, e = v, st = f / S; for (let i = 0; i < n && o + i < b.length; i++) { p += st; st += dp; e *= k; b[o + i] += e * sin1(p) * (i < 20 ? i / 20 : 1); } };
  // Stem van mens of dier: pulsbron met bewegende toon, een beetje ruis en klankholtes. Alles loopt met u.
  const stem = (b, t, duur, o, r) => {
    const n = duur * S | 0, begin = t * S | 0, fs = o.vorm.map(([f, q]) => G.filter('bp', w(f, 0), q)), g = o.vorm.map(x => x[2]), k = o.scherp ?? 5, PU = Float32Array.from({ length: 1025 }, (_, i) => Math.exp(k * (Math.cos(T * i / 1024) - 1))); let ph = 0, f = 200, v = 0, zin = 1, jit = 0, rv = 1;
    for (let i = 0; i < n && begin + i < b.length; i++) {
      if (!(i & 31)) { const u = i / n; jit = jit * .9 + (r() - .5) * .45; f = w(o.f, u) * (1 + jit * (o.tril ?? .02)); v = w(o.v, u); rv = w(o.ruis ?? .1, u); o.vorm.forEach(([q], j) => { if (typeof q === 'function') fs[j].zet(q(u)); }); }
      ph += f / S; if (ph >= 1) { ph -= 1; zin = zin === 1 ? 1 - w(o.schor ?? 0, i / n) * (.6 + .4 * r()) : 1; }
      const m = ph * 1024 | 0, c = PU[m] + (PU[m + 1] - PU[m]) * (ph * 1024 - m), x = -sin1(ph) * c * zin * 1.6 + rv * (r() * 2 - 1) * (.35 + c); let y = 0; for (let j = 0; j < fs.length; j++) y += fs[j](x) * g[j]; b[begin + i] += y * v;
    } return b;
  };
  const af = (b, druk = 0, eind = .03) => { G.rond(b, .001, eind); if (druk) { G.piek(b, druk); for (let i = 0; i < b.length; i++) b[i] = Math.tanh(b[i]); } return G.piek(b, .8); };
  G.dorpshulp = { bult, lijn, klap, slip, bank, hout, ijzer, ruis, bel, stem, af };
  // v uitgedrukt in de piek (dB) die de speler ervan maakt
  // (2,7 dB eraf: zoveel telt de begrenzer van de speler er vanzelf bij op)
  const V = G.dorpshulp.V = dB => 10 ** ((dB - 2.7) / 20) / (.8 * Math.SQRT1_2);
  const F = G.fx, SCHARNIER = r => [[310, .7, .012], [520, 1, .012], [840, .9, .009], [1270, .6, .007], [1890, .3, .005], [2750, .1, .004]].map(([f, a, t]) => [f * (.93 + r() * .14), a, t]);
  const klink = (b, t, v, r, f = 980) => { const x = G.leeg(b.length / S); klap(x, t, .5, v, r); klap(x, t + .055 + r() * .015, .7, v * .7, r); bank(x, ijzer(f, .02, .62, r), b); bank(x, hout(210, .03, .7, r), b, .8); };

  F.deuropen = { varianten: 3, v: V(-11), galm: .1, ruimte: 'kamer', uitleg: 'houten deur gaat open', maak: (r, k) => {
    const b = G.leeg(1.15), x = G.leeg(1.15), d = [.55, .7, .45][k]; klink(b, .01, .9, r, 900 + k * 90);
    slip(x, .17, d, u => 45 + [60, 35, 85][k] * bult(u, .55), u => .34 * bult(u, .25) + .05, r); bank(x, SCHARNIER(r), b);
    ruis(b, .14, d + .2, 'lp', 420, .7, u => bult(u, .35), .05, r); const y = G.leeg(1.15); klap(y, .2 + d, 5, .5, r); bank(y, hout(96, .05, .6, r), b); return af(b); } };
  F.deurdicht = { varianten: 3, v: V(-9), galm: .14, ruimte: 'kamer', uitleg: 'houten deur valt dicht', maak: (r, k) => {
    const b = G.leeg(.95), x = G.leeg(.95), y = G.leeg(.95), t = .3; slip(x, .02, t - .05, u => 55 + 70 * u, u => .13 * bult(u, .7), r); bank(x, SCHARNIER(r), b); ruis(b, .05, t, 'lp', 350, .7, u => u * u, .06, r);
    klap(y, t, 4, 1.6, r, .4); klap(y, t + .016 + r() * .01, 2.5, .6, r, .5); klap(y, t + .043, 2, .22, r, .5); bank(y, hout(78 + k * 7, .085, .74, r), b); klink(b, t + .03, .28, r, 1050); return af(b, 1.3); } };
  F.deurkier = { varianten: 3, v: V(-15), galm: .16, ruimte: 'kamer', uitleg: 'deur gaat heel langzaam op een kier', maak: (r, k) => {
    const b = G.leeg(2.7), x = G.leeg(2.7), t2 = 1.15 + r() * .3; slip(x, .05, t2 - .25, u => 13 + 30 * u * u, u => .25 + .5 * bult(u, .7), r, .5); slip(x, t2, .95, u => [30, 22, 44][k] - 14 * u + 10 * Math.sin(u * 7), u => .65 * bult(u, .3) + .1, r, .4); slip(x, t2 + 1.02, .3, 9, .25, r, .6);
    bank(x, SCHARNIER(r).map(([f, a, t]) => [f * .86, a, t * 1.5]), b); bank(x, hout(120, .05, .7, r), b, .35); return af(b); } };
  F.klop = { varianten: 3, v: V(-10), galm: .12, ruimte: 'dorp', speling: .02, uitleg: 'drie keer kloppen op een houten deur', maak: (r, k) => {
    const b = G.leeg(.95), x = G.leeg(.95), g = [.2, .235, .17][k]; let t = .005; for (const v of [.85, .7, 1]) { klap(x, t, 2.2 + r() * .5, v, r, .35); klap(x, t + .007, 1.5, v * .16, r, .5); t += g * (.95 + r() * .1); } bank(x, hout(128 + k * 9, .055, .8, r), b); return af(b, 1.1); } };
  F.bel = { varianten: 2, v: V(-14), galm: .12, ruimte: 'dorp', speling: .015, uitleg: 'deurbel aan een veer', maak: (r, k) => {
    const b = G.leeg(1.9), x = G.leeg(1.9), f = [880, 932][k]; let t = .03, v = 1; for (let i = 0; i < 9; i++) { klap(x, t, .8 + i * .1, v * (.75 + r() * .4), r, .1); t += (.085 + i * .011) * (.85 + r() * .3); v *= .74; }
    bank(x, [[f, 1, .42], [f * 1.004, .5, .5], [f * 2.32, .42, .22], [f * 3.55, .1, .1], [f * 5.1, .04, .05]], b); for (let i = 0; i < b.length; i++) b[i] *= 1 + .22 * Math.sin(T * 6.5 * i / S) * Math.exp(-2 * i / S);
    const y = G.leeg(1.9); klap(y, .012, 2, .5, r); bank(y, hout(260, .03, .6, r), b); return af(b, 0, .2); } };
  F.kraak = { varianten: 5, v: V(-15), galm: .1, ruimte: 'kamer', speling: .06, uitleg: 'vloerplank kraakt', maak: (r, k) => {
    const d = [.34, .5, .22, .62, .42][k], b = G.leeg(d + .2), x = G.leeg(d + .2), y = G.leeg(d + .2), snel = [u => 60 + 70 * u, u => 95 - 55 * u, u => 38 + 20 * u, u => 32 + 60 * bult(u, .5), u => u < .45 ? 70 + 50 * u : 48][k], kr = [u => bult(u, .6), u => bult(u, .15), u => 1 - u * .8, u => bult(u, .5), u => u < .4 ? bult(u / .4, .5) : u < .55 ? 0 : .75 * bult((u - .55) / .45, .3)][k];
    slip(x, .02, d, snel, u => .8 * kr(u), r, .28); const f = [250, 205, 330, 180, 285][k]; bank(x, [[f, .8, .02], [f * 1.9, 1, .013], [f * 3.1, .7, .009], [f * 4.6, .35, .006], [f * 7, .12, .004]], b); klap(y, .004, 7, .8, r, .1); bank(y, hout(74, .04, .5, r), b, .8); return af(b); } };
  F.hek = { varianten: 2, v: V(-12), galm: .06, uitleg: 'tuinhek open of dicht', maak: (r, k) => {
    const b = G.leeg(1.05), x = G.leeg(1.05), y = G.leeg(1.05), z = G.leeg(1.05); slip(x, .06, .42, u => [240, 290][k] + 130 * bult(u, .6), u => .22 * bult(u, .4), r, .1); bank(x, [[610, 1, .014], [1130, .7, .01], [1720, .35, .008], [2500, .1, .005]], b);
    klap(y, .56, 3, 1, r); klap(y, .625, 2.5, .5, r); klap(y, .7, 2.5, .2, r); bank(y, hout(165, .045, .72, r), b); klap(z, .57, .6, .35, r); klap(z, .64, .6, .16, r); bank(z, ijzer(720, .035, .6, r), b); return af(b); } };
  F.kist = { varianten: 2, v: V(-11), galm: .1, ruimte: 'kamer', uitleg: 'deksel van een kist gaat open', maak: (r, k) => {
    const b = G.leeg(.95), x = G.leeg(.95), y = G.leeg(.95); klink(b, .01, .6, r, 760); slip(x, .13, .36, u => 50 + 60 * u, u => .28 * bult(u, .6), r); bank(x, SCHARNIER(r), b); klap(y, .53, 4.5, 1.2, r, .3); klap(y, .575, 3, .35, r); bank(y, hout([112, 98][k], .075, .7, r), b); return af(b, 1); } };
  F.timmer = { varianten: 4, v: V(-9), galm: .1, speling: .03, uitleg: 'hamer op een spijker in hout', maak: (r, k) => {
    const b = G.leeg(.38), x = G.leeg(.38), y = G.leeg(.38); klap(x, .002, 1.6, 1, r, .4); klap(x, .05 + r() * .02, 1.4, .09, r, .4); bank(x, hout(190 + k * 14, .045, .82, r), b); klap(y, .002, .35, .5, r, .2); bank(y, ijzer(1500 + k * 170, .017, .55, r), b, .8); return af(b, 1.2); } };
  F.plankleg = { varianten: 3, v: V(-11), galm: .08, uitleg: 'plank wordt neergelegd', maak: (r, k) => {
    const b = G.leeg(.55), x = G.leeg(.55), f = [118, 134, 105][k], g = .07 + r() * .05; klap(x, .003, 2.5, .7, r); klap(x, .003 + g, 3, 1, r); klap(x, .003 + g * 1.55, 2, .28, r); bank(x, [[f, .8, .06], [f * 2.76, 1, .038], [f * 5.4, .6, .02], [f * 8.93, .28, .01], [f * 13.3, .08, .006]], b); ruis(b, .02 + g, .16, 'bp', 900, .8, u => bult(u, .1), .05, r); return af(b, 1); } };
  const vlam = (b, t, duur, v, r) => { let z = 0; const l = Array.from({ length: 60 }, () => z = z * .5 + r() * .7); ruis(b, t, duur, 'lp', u => 260 + 520 * bult(u, .12), .8, u => bult(u, .12) * (.4 + .6 * l[u * 59 | 0]), v, r); };
  F.lantaarn = { varianten: 2, v: V(-14), galm: .06, uitleg: 'luikje open en de vlam pakt', maak: (r, k) => {
    const b = G.leeg(1.25), x = G.leeg(1.25), y = G.leeg(1.25); slip(x, .01, .13, 330 + 40 * k, u => .12 * bult(u, .5), r, .1); klap(x, .16, .6, .5, r); bank(x, ijzer(690 + 60 * k, .03, .6, r), b); klap(y, .165, 1.4, .3, r); bank(y, hout(300, .02, .5, r), b);
    ruis(b, .33, .11, 'bp', u => 2300 - 700 * u, .9, u => bult(u, .15), .12, r); vlam(b, .4, .8, .8, r); for (let i = 0; i < 5; i++) { const z = G.leeg(.02); klap(z, 0, .3, .15 + r() * .2, r, .8); const q = G.leeg(.02); bank(z, [[900 + r() * 900, 1, .002]], q); G.erbij(b, q, .5 + r() * .5); } return af(b, 0, .15); } };
  F.lampuit = { varianten: 2, v: V(-18), galm: .05, uitleg: 'lamp uitblazen', maak: (r, k) => { const b = G.leeg(.55); ruis(b, .01, .24, 'bp', u => [820, 700][k] - 250 * u, .8, u => bult(u, .3), .5, r); ruis(b, .01, .26, 'lp', 300, .7, u => bult(u, .5) * (.7 + .3 * Math.sin(u * 40)), .5, r); ruis(b, .24, .25, 'bp', 1900, .7, u => (1 - u) ** 3 * Math.min(1, u * 12), .05, r); const x = G.leeg(.55); klap(x, .235, 1, .1, r); bank(x, ijzer(800, .012, .5, r), b); return af(b, 0, .08); } };
  F.plons = { varianten: 3, v: V(-10), galm: .12, uitleg: 'steen in de vijver', maak: (r, k) => {
    const b = G.leeg(1.25); ruis(b, 0, .1, 'lp', u => 2600 - 1700 * u, .7, u => bult(u, .06), .9, r); ruis(b, .01, .14, 'lp', 170, .8, u => bult(u, .2), 1.6, r); const f = [150, 125, 180][k]; bel(b, .075, f, 1, .55); bel(b, .11, f * 1.7, .45, .4);
    for (let i = 0; i < 46; i++) { const u = r() ** 1.7; bel(b, .1 + u * .85, 330 + r() * r() * 1500, .22 * (1 - u) * (.3 + r()), .15); } ruis(b, .1, .85, 'bp', u => 1500 - 500 * u, .6, u => bult(u, .1) ** 1.5, .22, r); return af(b, 1.1, .1); } };
  F.plonsklein = { varianten: 4, v: V(-17), galm: .12, uitleg: 'klein plonsje', maak: (r, k) => { const b = G.leeg(.42), f = [430, 520, 370, 610][k]; ruis(b, 0, .03, 'bp', 1300, .7, u => bult(u, .1), .3, r); bel(b, .012, f, .8, .35); bel(b, .045 + r() * .02, f * 1.5, .35, .3); for (let i = 0; i < 6; i++) bel(b, .05 + r() * .25, 600 + r() * 900, .13 * r(), .15); return af(b, 0, .06); } };
  const steen = (b, t, v, f, r) => { const x = G.leeg(.16), y = G.leeg(.16); klap(x, 0, .7 + 300 / f, v, r, .5); klap(x, .012 + r() * .01, .7, v * .3, r, .6); bank(x, [[f, 1, .011], [f * 1.62, .7, .008], [f * 2.55, .35, .005], [f * 3.9, .12, .003]], y); G.erbij(b, y, t); };
  F.steenleg = { varianten: 4, v: V(-12), galm: .08, uitleg: 'steen wordt gelegd', maak: (r, k) => { const b = G.leeg(.42), x = G.leeg(.42); steen(b, .002, 1, 520 + k * 60, r); steen(b, .055 + r() * .03, .35, 700 + k * 50, r); klap(x, .002, 6, .8, r, .1); bank(x, [[88 + k * 5, 1, .03], [170, .5, .02]], b); ruis(b, .05, .2, 'bp', 1100, .7, u => bult(u, .2) * (.4 + .6 * r()), .09, r); return af(b, 1); } };
  F.puin = { varianten: 4, v: V(-9), galm: .1, uitleg: 'puin valt om of wordt opgeruimd', maak: (r, k) => {
    const b = G.leeg(1.35), n = [30, 24, 34, 20][k]; for (let i = 0; i < n; i++) { const u = r() ** 1.6, t = .01 + u * 1.05, v = (1 - u * .8) * (.25 + r() * .75); if (r() < [.6, .3, .75, .5][k]) steen(b, t, v, 380 + r() * 700, r); else { const x = G.leeg(.2), y = G.leeg(.2); klap(x, 0, 1.5 + r() * 2, v * 1.1, r); bank(x, hout(130 + r() * 190, .04, .7, r), y); G.erbij(b, y, t); } }
    ruis(b, 0, .9, 'lp', 150, .8, u => bult(u, .08), 1, r); ruis(b, 0, 1.25, 'bp', 700, .6, u => bult(u, .1) ** 2, .16, r); return af(b, 1.3, .08); } };
  F.smidslag = { varianten: 3, v: V(-11), galm: .1, speling: .02, uitleg: 'hamer op het aambeeld', maak: (r, k) => {
    const b = G.leeg(1.1), x = G.leeg(1.1), y = G.leeg(1.1); klap(x, .002, .55, 1, r, .15); klap(x, .098 + k * .012, .45, .2, r, .15); klap(x, .172 + k * .015, .4, .08, r, .15); const f = 640, s = [[1, .8, .5], [.6, 1, .35], [.9, .5, .7]][k];
    bank(x, [[f, .55 * s[0], .13], [f * 1.79, .8 * s[1], .3], [f * 1.796, .45 * s[1], .34], [f * 2.93, .5 * s[2], .22], [f * 4.37, .2 * s[1], .12], [f * 6.6, .1, .05], [f * 9.1, .04, .025]], b); klap(y, .002, 3, 1, r); bank(y, hout(105, .035, .6, r), b, .9); return af(b, .9, .12); } };
  F.oven = { varianten: 2, v: V(-11), galm: .1, ruimte: 'kamer', uitleg: 'ovendeur open, vuur, dicht', maak: (r, k) => {
    const b = G.leeg(1.75), x = G.leeg(1.75), y = G.leeg(1.75); klap(x, .01, .8, .6, r); slip(x, .08, .25, u => 150 + 90 * u, u => .16 * bult(u, .5), r, .15); klap(x, 1.35, 1.2, 1, r); klap(x, 1.4, .8, .3, r); bank(x, ijzer(330 + 40 * k, .07, .66, r), b); klap(y, 1.35, 6, 1.4, r, .1); bank(y, [[92, 1, .05], [160, .6, .04]], b);
    let z = 0; const l = Array.from({ length: 41 }, () => z = z * .6 + r() * .5); ruis(b, .22, 1.18, 'lp', u => 180 + 320 * bult(u, .4), .7, u => bult(u, .35) * (.5 + .5 * l[u * 40 | 0]), .5, r); return af(b, 1, .08); } };
  F.kookpot = { varianten: 3, v: V(-17), galm: .06, ruimte: 'kamer', uitleg: 'pot die pruttelt', maak: (r, k) => {
    const b = G.leeg(1.9), x = G.leeg(1.9); for (let i = 0; i < 40; i++) { const u = r(), v = Math.sin(Math.PI * u) ** .6; bel(b, .02 + u * 1.55, 170 + r() * r() * 620, v * (.2 + r() * .6), .2 + r() * .25); } ruis(b, 0, 1.85, 'lp', 420, .8, u => Math.sin(Math.PI * u), .1, r); for (let i = 0; i < 5; i++) klap(x, .35 + k * .1 + i * (.07 + r() * .05), .7, .05 + r() * .07, r); bank(x, ijzer(830, .03, .55, r), b); return af(b, 0, .15); } };
  F.glas = { varianten: 4, v: V(-15), galm: .1, ruimte: 'kamer', uitleg: 'glas wordt neergezet', maak: (r, k) => { const b = G.leeg(.45), x = G.leeg(.45), y = G.leeg(.45), f = [1480, 1620, 1390, 1750][k]; klap(x, .002, .9, .5, r, .2); klap(x, .03 + r() * .018, .8, .2, r, .2); bank(x, [[f, .5, .045], [f * 2.18, .28, .028], [f * 3.7, .07, .014]], b); klap(y, .002, 2.6, 1, r); klap(y, .034, 2, .3, r); bank(y, hout(235, .035, .66, r), b); return af(b); } };
  F.stoel = { varianten: 3, v: V(-13), galm: .12, ruimte: 'kamer', uitleg: 'stoel schuift over de vloer', maak: (r, k) => {
    const d = [.42, .3, .55][k], b = G.leeg(d + .25), x = G.leeg(d + .25), y = G.leeg(d + .25); slip(x, .01, d, u => [118, 142, 96][k] * (1 - .25 * u) + 25 * Math.sin(u * 9), u => .5 * bult(u, .25), r, .2); bank(x, [[185, .8, .02], [370, 1, .016], [640, .8, .011], [1050, .45, .008], [1700, .15, .005]], b); ruis(b, .01, d, 'bp', 650, .7, u => bult(u, .25), .14, r); klap(y, d + .02, 3, .5, r); bank(y, hout(170, .035, .65, r), b); return af(b); } };
  F.hark = { varianten: 4, v: V(-16), galm: .03, uitleg: 'hark door de aarde', maak: (r, k) => {
    const d = [.46, .38, .52, .42][k], b = G.leeg(d + .08); ruis(b, .02, d, 'bp', u => 620 + 500 * bult(u, .6), .7, u => bult(u, .35) * (.55 + .45 * r()), .5, r); ruis(b, 0, .1, 'lp', 220, .8, u => bult(u, .2), 1, r); for (let i = 0; i < 34; i++) { const u = r(); steen(b, .03 + u * d * .8, .28 * bult(u, .4) * r() ** 2, 850 + r() * 900, r); } return af(b); } };
  F.oogst = { varianten: 3, v: V(-13), galm: .04, uitleg: 'kool uit de grond', maak: (r, k) => {
    const b = G.leeg(.72), x = G.leeg(.72), y = G.leeg(.72); slip(x, .02, .2, u => 60 + 260 * u * u, u => .15 + .5 * u, r, .7); klap(x, .225, .8, 1.2, r, .7); klap(x, .24, .6, .6, r, .8); bank(x, [[290, .6, .012], [560, 1, .008], [980, .7, .005], [1600, .35, .003]], b); klap(y, .235, 11, 1.6, r, .1); bank(y, [[82, 1, .035], [140, .5, .025]], b);
    for (let i = 0; i < 3; i++) ruis(b, .2 + i * .1 + r() * .03, .15, 'bp', 1700 + r() * 500, .7, u => bult(u, .25) * (.3 + .7 * r()), .22 / (i + 1), r); for (let i = 0; i < 10; i++) { const t = .32 + r() * .3; steen(b, t, .12 * r(), 600 + r() * 500, r); } return af(b, 1); } };
  F.hengel = { varianten: 2, v: V(-15), galm: .06, uitleg: 'hengel uitwerpen', maak: (r, k) => {
    const b = G.leeg(1.25), x = G.leeg(1.25); ruis(b, .02, .32, 'bp', u => 300 + 900 * bult(u, .6), 1.6, u => bult(u, .62), 1, r); slip(x, .24, .55, u => 95 - 70 * u, u => .17 * (1 - u), r, .1); bank(x, [[760, 1, .004], [1350, .6, .003]], b); ruis(b, .3, .45, 'bp', u => 1900 - 700 * u, 2, u => bult(u, .1), .06, r); bel(b, .86 + k * .05, 480, .3, .35); bel(b, .9 + k * .05, 720, .14, .3); ruis(b, .85 + k * .05, .03, 'bp', 1200, .7, u => bult(u, .1), .12, r); return af(b, 0, .1); } };
  F.beet = { varianten: 3, v: V(-12), galm: .08, uitleg: 'vis hapt', maak: (r, k) => {
    const b = G.leeg(.72), x = G.leeg(.72); bel(b, .005, 210 + k * 30, .9, .6); bel(b, .05, 330 + k * 40, .5, .4); ruis(b, .01, .3, 'bp', u => 700 + 700 * u, .7, u => bult(u, .15), .3, r); for (let i = 0; i < 18; i++) bel(b, .06 + r() * .4, 420 + r() * 1000, .22 * r(), .15); slip(x, .08, .26, u => 80 + 90 * u, u => .22 * bult(u, .3), r); bank(x, [[270, 1, .014], [610, .7, .008], [1150, .3, .005]], b); return af(b, 0, .08); } };
  F.veerpont = { varianten: 2, v: V(-13), galm: .1, uitleg: 'veerpont, hout en touw', maak: (r, k) => {
    const b = G.leeg(2.9), x = G.leeg(2.9), y = G.leeg(2.9), z = G.leeg(2.9); slip(x, .05, 1.05, u => 26 + 30 * bult(u, .6), u => .5 * bult(u, .5), r, .4); slip(x, 1.45, .95, u => 48 - 24 * u, u => .42 * bult(u, .35), r, .4); bank(x, [[150, .9, .03], [265, 1, .022], [480, .6, .014], [870, .25, .008]], b);
    slip(y, .3, 1.9, u => 170 + 60 * Math.sin(u * 8), u => .06 * bult(u, .5) * (.4 + .6 * Math.sin(u * 15) ** 2), r, .5); bank(y, [[720, 1, .005], [1240, .7, .004]], b); klap(z, 1.28, 7, .8, r, .1); klap(z, 2.45 + k * .1, 6, .4, r, .1); bank(z, hout(72, .09, .6, r), b);
    for (const t of [.2, 1.3, 2]) ruis(b, t, .75, 'bp', u => 380 + 260 * u, .7, u => bult(u, .4), .2, r); for (let i = 0; i < 26; i++) bel(b, .2 + r() * 2.3, 280 + r() * 600, .1 * r(), .15); return af(b, 0, .15); } };
  F.hoedop = { varianten: 3, v: V(-18), galm: .03, ruimte: 'kamer', uitleg: 'hoed op, zachte stof', maak: (r, k) => { const b = G.leeg(.36), x = G.leeg(.36); ruis(b, .005, .15, 'bp', u => 600 + 500 * u, .6, u => bult(u, .7) * (.7 + .3 * r()), .4, r); ruis(b, .15, .13, 'lp', u => 1000 - 700 * u, .7, u => bult(u, .12), .55, r); klap(x, .15, 9, .1, r, .1); bank(x, [[125 + k * 8, 1, .018], [230, .6, .012]], b); return af(b, 0, .05); } };
  F.hoedaf = { varianten: 3, v: V(-19), galm: .03, ruimte: 'kamer', uitleg: 'hoed af', maak: (r, k) => { const b = G.leeg(.3); ruis(b, .004, .07, 'lp', 700, .7, u => bult(u, .2), .5, r); ruis(b, .05, .2, 'bp', u => 700 + (700 + k * 120) * u, .6, u => bult(u, .3) * (.7 + .3 * r()), .4, r); return af(b, 0, .05); } };
  // Vast ritme voor het spel: 0 tot 1,5 s inademen (hard, raam trilt mee), 1,5 tot 2,5 s uitademen.
  F.snurk = { varianten: 3, v: V(-11), galm: .1, ruimte: 'kamer', speling: 0, uitleg: 'Truus snurkt: 1,5 s in, 1 s uit', maak: (r, k) => {
    const b = G.leeg(2.5), x = G.leeg(2.5), f0 = [62, 55, 70][k], top = u => bult(u, .6) ** .65, d = 1.42;
    stem(b, .02, d, { f: u => f0 * (.8 + .45 * bult(u, .7)), v: u => top(u) * (1 + .15 * Math.sin(u * 23)), scherp: 9, tril: .2, schor: [.5, .35, .65][k], ruis: u => .25 + .2 * u, vorm: [[u => 210 + 60 * u, 3, 1], [u => 480 + 160 * u, 4, .9], [u => 1050 + 200 * u, 5, .5], [2100, 4, .13]] }, r);
    slip(x, .55, .82, u => f0 * (1 + .25 * bult(u, .5)), u => .085 * bult(u, .55) ** 1.5, r, .3); bank(x, [[1180, 1, .013], [1730, .8, .01], [2640, .25, .006]], b); bank(x, [[235, 1, .025], [470, .6, .015]], b, .7);
    ruis(b, 1.56, .86, 'bp', u => 560 - 200 * u, 1.1, u => bult(u, .22) * (1 + .3 * Math.sin(u * 60) * (1 - u)), .5, r); stem(b, 1.53, .3, { f: 48, v: u => .3 * bult(u, .2), scherp: 6, tril: .3, ruis: .5, vorm: [[260, 2, 1], [600, 2, .5]] }, r); return af(b, .9, .06); } };
  F.klokslag = { v: V(-17), galm: .16, ruimte: 'nacht', speling: 0, uitleg: 'kerkklok ver weg, een slag', maak: r => {
    const b = G.leeg(5), x = G.leeg(5), p = 293.66; klap(x, .005, 1.6, 1, r, .1); bank(x, [[p / 2, .55, 1.5], [p, .8, 1], [p * 1.003, .45, 1.05], [p * 1.2, .75, .75], [p * 1.5, .25, .4], [p * 2, .8, .5], [p * 2.006, .35, .5], [p * 2.67, .25, .22], [p * 3.01, .22, .2], [p * 4.1, .08, .1]], b); const l = G.filter('lp', 1100); for (let i = 0; i < b.length; i++) b[i] = l(b[i]); return af(b, 0, 1.2); } };
  F.voetstap = { varianten: 6, v: V(-23), speling: .08, uitleg: 'bewoner loopt op zand', maak: (r, k) => { const b = G.leeg(.28), g = .055 + r() * .025; ruis(b, .002, .06, 'lp', 190 + 15 * k, .8, u => bult(u, .2), .9, r); ruis(b, .004, .1, 'bp', 650 + r() * 350, .6, u => bult(u, .2) * (.3 + .7 * r()), .4, r); ruis(b, g, .13, 'bp', 850 + r() * 450, .6, u => bult(u, .25) * (.25 + .75 * r()), .3, r); return af(b, 0, .03); } };
  F.voetstaphout = { varianten: 6, v: V(-21), galm: .1, ruimte: 'kamer', speling: .06, uitleg: 'bewoner loopt op een houten vloer', maak: (r, k) => { const b = G.leeg(.3), x = G.leeg(.3); klap(x, .002, 2 + r() * .6, 1, r, .4); klap(x, .003, .5, .22, r, .5); klap(x, .06 + r() * .025, 3.5, .4, r, .4); bank(x, hout([104, 116, 97, 124, 110, 91][k] * 1.25, .042, .74, r), b); ruis(b, .05, .09, 'bp', 700, .7, u => bult(u, .3), .035, r); if (k % 3 === 2) { const y = G.leeg(.3); slip(y, .07, .1, 75, .08, r); bank(y, [[320, 1, .012], [720, .7, .008]], b); } return af(b, .8); } };
})();
// Dieren: pulsbron met klankholtes en toonbuigingen, fluittonen voor vogels.
(() => {
  const S = G.SR, T = G.TAU, { bult, lijn, klap, slip, bank, hout, ruis, bel, stem, af, V } = G.dorpshulp, F = G.fx;
  // Fluittoon: sinus met een beetje tweede harmonische en adem. punten [[t in s, Hz, sterkte], ...]
  const fluit = (b, t, p, r, o = {}) => { const f = lijn(p.map(x => [x[0], x[1]])), a = lijn(p.map(x => [x[0], x[2]])), n = p[p.length - 1][0] * S | 0, s = t * S | 0; let ph = 0, fr = 0, v = 0, dv = 0; for (let i = 0; i < n && s + i < b.length; i++) { if (!(i & 15)) { const z = i / S; fr = f(z) * (o.tril ? 1 + o.diep * Math.sin(T * o.tril * z) : 1); dv = (a(z) * (o.beef ? 1 - .5 * (1 + Math.sin(T * o.beef * z)) * .9 : 1) - v) / 16; } v += dv; ph += T * fr / S; b[s + i] += v * (Math.sin(ph) + (o.boven ?? .06) * Math.sin(2 * ph) + (o.adem ?? .02) * (r() * 2 - 1)); } };
  const KIP = (o = 1) => [[u => (620 + 260 * bult(u, .4)) * o, 2.5, .8], [u => (1150 + 350 * bult(u, .4)) * o, 4, 1], [2250 * o, 5, .4], [3300 * o, 5, .1]];
  const tok = (b, t, d, f, v, r, o = {}) => stem(b, t, d, { f: u => f * (1 + (o.op ?? .18) * bult(u, o.piek ?? .3) - (o.zak ?? .12) * u), v: u => v * bult(u, o.aan ?? .18), scherp: 4, tril: .05, schor: o.schor ?? .25, ruis: .18, vorm: KIP(o.maat) }, r);
  F.kip = { varianten: 6, v: V(-16), galm: .06, speling: .06, uitleg: 'kip tokt, een beetje klagend', maak: (r, k) => {
    const b = G.leeg([.2, .5, .85, .95, .8, 1.2][k]);
    if (k === 0) tok(b, .01, .1, 390, 1, r); if (k === 1) { tok(b, .01, .08, 370, .8, r); tok(b, .24, .12, 410, 1, r); }
    if (k === 2) { tok(b, .01, .08, 380, .6, r); tok(b, .2, .55, 420, 1, r, { op: .22, zak: .3, piek: .25, aan: .3, schor: .15 }); } if (k === 3) { tok(b, .01, .07, 400, .7, r); tok(b, .17, .07, 390, .7, r); tok(b, .35, .08, 405, .8, r); tok(b, .56, .3, 470, 1, r, { zak: .28, aan: .25 }); }
    if (k === 4) tok(b, .02, .7, 340, 1, r, { op: .3, piek: .75, zak: .05, aan: .55, schor: .35 }); if (k === 5) { tok(b, .02, .34, 430, .9, r, { zak: .22, aan: .3 }); tok(b, .52, .5, 390, .8, r, { zak: .3, aan: .25, schor: .3 }); } return af(b, 0, .04); } };
  const vleugel = (b, t, n, v, r) => { for (let i = 0; i < n; i++) { ruis(b, t + i * .075 + r() * .01, .07, 'bp', 480 + r() * 250, .7, u => bult(u, .3), v * (1 - .6 * i / n), r); ruis(b, t + i * .075, .05, 'lp', 170, .8, u => bult(u, .3), v * (1 - .6 * i / n), r); } };
  F.kipschrik = { varianten: 3, v: V(-13), galm: .08, uitleg: 'kip schrikt en fladdert', maak: (r, k) => { const b = G.leeg(1.15); let t = .01; const n = [2, 3, 1][k]; for (let i = 0; i < n; i++) { tok(b, t, .07, 480 + 40 * i, .7, r); t += .105 + r() * .02; } stem(b, t, .36, { f: lijn([[0, 560], [.2, 900 + 60 * k], [.55, 820], [1, 560]]), v: u => bult(u, .2), scherp: 5, tril: .07, schor: .4, ruis: .35, vorm: KIP(1.12) }, r); tok(b, t + .45, .09, 500, .5, r); vleugel(b, .08, 11, .45, r); return af(b, 0, .05); } };
  // Vier lettergrepen, de laatste lang en zakkend. Schor: om en om zwakkere pulsen, ruis en een toon die net breekt.
  F.haan = { varianten: 2, v: V(-12), galm: .1, ruimte: 'dorp', speling: .015, uitleg: 'de haan kraait, wat schor', maak: (r, k) => {
    const b = G.leeg(2.35), h = [1, .93][k], g = (t, d, p, v, schor) => stem(b, t, d, { f: lijn(p.map(([a, f]) => [a, f * h])), v: u => v * (d > 1 ? 1 - .55 * u * u : 1) * Math.min(1, u * d / .03, (1 - u) * d / .07) * (.85 + .15 * Math.sin(u * 40 * d)), scherp: 6, tril: .035, schor, ruis: .22, vorm: [[u => 780 + 180 * bult(u, .4), 2, .7], [u => 1500 + 450 * bult(u, .35), 3, 1], [2700, 4, .4], [3800, 5, .12]] }, r);
    g(.01, .17, [[0, 430], [.5, 560], [1, 520]], .6, .3); g(.23, .13, [[0, 600], [.6, 700], [1, 660]], .75, .15); g(.41, .33, [[0, 660], [.3, 830], [1, 760]], .9, .2);
    if (k) { g(.8, .78, [[0, 700], [.18, 900], [.5, 930], [1, 800]], 1, u => .25 + .5 * u); g(1.6, .42, [[0, 690], [.3, 640], [1, 380]], .6, .75); return af(b, .7, .05); } // breekt af en haalt het net niet
    g(.79, 1.38, [[0, 700], [.12, 930], [.3, 960], [.55, 850], [.8, 690], [.93, 560], [1, 420]], 1, u => u < .1 ? .1 : .3 + .6 * u * u ); return af(b, .7, .05); } };
  F.eend = { varianten: 3, v: V(-14), galm: .08, uitleg: 'eend kwaakt', maak: (r, k) => { const b = G.leeg([.3, .75, 1.05][k]); for (let i = 0; i <= k; i++) { const v = 1 - i * .2, f = 265 - i * 14 + k * 8; stem(b, .01 + i * (.29 + r() * .02), .2 - i * .02, { f: u => f * (1.02 + .1 * bult(u, .3) - .16 * u), v: u => v * bult(u, .15) ** .7, scherp: 14, tril: .06, schor: .3, ruis: .3, vorm: [[u => 700 + 350 * bult(u, .4), 3, .6], [u => 1250 + 300 * bult(u, .4), 4.5, 1], [2350, 5, .5], [3300, 5, .12]] }, r); } return af(b, 0, .04); } };
  const waf = (b, t, d, f, v, r) => { stem(b, t, d, { f: lijn([[0, f * .72], [.22, f * 1.18], [.45, f], [1, f * .55]]), v: u => v * Math.min(1, u * 14) * (1 - u) ** 1.1, scherp: 6, tril: .06, schor: .35, ruis: u => .45 + .5 * u, vorm: [[u => 420 + 320 * bult(u, .3), 1.8, 1], [u => 900 + 420 * bult(u, .3), 3, .85], [2350, 3.5, .22]] }, r); ruis(b, t, .045, 'lp', 230, .8, u => bult(u, .25), v * .5, r); };
  F.hond = { varianten: 3, v: V(-11), galm: .1, speling: .03, uitleg: 'Bobbel blaft', maak: (r, k) => { const b = G.leeg([.36, .72, .5][k]); waf(b, .005, [.23, .19, .32][k], [265, 285, 235][k], 1, r); if (k === 1) waf(b, .34, .24, 262, .9, r); return af(b, 1, .05); } };
  F.hondgrom = { varianten: 2, v: V(-16), galm: .05, uitleg: 'Bobbel gromt', maak: (r, k) => { const b = G.leeg(1.5); stem(b, .02, 1.4, { f: u => [82, 74][k] * (.9 + .2 * bult(u, .6)), v: u => bult(u, .45) * (.65 + .35 * Math.sin(T * [27, 23][k] * 1.4 * u)), scherp: 9, tril: .15, schor: .45, ruis: .5, vorm: [[u => 270 + 90 * bult(u, .5), 2.5, 1], [u => 620 + 150 * bult(u, .5), 3, .6], [1450, 3, .2]] }, r); return af(b, 0, .08); } };
  F.hondkwispel = { varianten: 3, v: V(-17), galm: .06, uitleg: 'staart van Bobbel tegen hout', maak: (r, k) => { const b = G.leeg(1.6), x = G.leeg(1.6); let t = .02; for (let i = 0; i < 8; i++) { const v = (i & 1 ? .55 : 1) * (.7 + .3 * r()) * (1 - i * .06); klap(x, t, 7 + r() * 2, v, r, .15); ruis(b, t - .012, .05, 'bp', 800, .7, u => bult(u, .4), .025 * v, r); t += [.165, .185, .15][k] * (.93 + r() * .14); } bank(x, hout([165, 182, 152][k], .05, .76, r), b); return af(b, 0, .05); } };
  F.vogel = { varianten: 5, v: V(-21), galm: .11, ruimte: 'dorp', speling: .05, uitleg: 'vogels: merel, mees, vink, tjiftjaf, roodborst', maak: (r, k) => {
    const b = G.leeg([1.5, 1.15, 1.5, 1.35, 1.6][k]);
    if (k === 0) { fluit(b, .02, [[0, 1750, 0], [.04, 1780, .8], [.2, 1830, 1], [.26, 2150, .7], [.42, 2080, .9], [.48, 1900, 0]], r); fluit(b, .53, [[0, 2350, 0], [.03, 2300, .9], [.16, 1950, .9], [.24, 1680, .7], [.4, 1720, .8], [.46, 1700, 0]], r); fluit(b, 1.03, [[0, 2900, 0], [.02, 3300, .3], [.07, 2600, .25], [.11, 3400, .3], [.17, 2800, .2], [.22, 3100, .15], [.3, 2700, 0]], r, { boven: .15 }); }
    if (k === 1) for (let i = 0; i < 3; i++) { const t = .02 + i * .35; fluit(b, t, [[0, 3500, 0], [.015, 3450, .8], [.09, 3380, .7], [.12, 3300, 0]], r); fluit(b, t + .15, [[0, 2650, 0], [.02, 2620, 1], [.12, 2560, .8], [.16, 2520, 0]], r); }
    if (k === 2) { let t = .02; for (let i = 0; i < 9; i++) { const f = 3500 - i * 170; fluit(b, t, [[0, f + 500, 0], [.012, f + 300, .5 + i * .05], [.045, f - 350, .5 + i * .05], [.06, f - 450, 0]], r); t += .125 - i * .006; } fluit(b, t + .01, [[0, 2300, 0], [.03, 2700, 1], [.09, 2050, .9], [.15, 2600, .7], [.21, 2400, 0]], r); }
    if (k === 3) { let t = .02; for (const f of [3300, 2850, 3300, 2850, 2800, 3250]) { fluit(b, t, [[0, f + 900, 0], [.01, f + 500, .7], [.035, f, 1], [.08, f - 60, .5], [.11, f - 80, 0]], r); t += .205 + r() * .015; } }
    if (k === 4) { fluit(b, .02, [[0, 3300, 0], [.05, 3350, .5], [.22, 3200, .6], [.3, 2500, .5], [.36, 2400, 0]], r); fluit(b, .42, [[0, 2300, 0], [.03, 2400, .8], [.3, 2250, .7], [.36, 2200, 0]], r, { tril: 26, diep: .07 }); fluit(b, .85, [[0, 2900, 0], [.04, 3000, .6], [.14, 2350, .8], [.25, 2050, .7], [.33, 2500, .5], [.5, 1900, .5], [.6, 1850, 0]], r); } return af(b, 0, .05); } };
  F.uil = { varianten: 3, v: V(-19), galm: .16, ruimte: 'nacht', speling: .03, uitleg: 'bosuil in de verte', maak: (r, k) => {
    const b = G.leeg([1, 2.3, 1.5][k]), h = [1, 1, .94][k], hoe = (t, d, v, o) => fluit(b, t, [[0, 560 * h, 0], [d * .18, 660 * h, v], [d * .6, 650 * h, v * .9], [d, 580 * h, 0]], r, { boven: .1, adem: .035, ...o });
    if (k === 0) hoe(.03, .8, 1); if (k === 1) { hoe(.02, .16, .4); hoe(.45, .75, .8, { beef: 13 }); fluit(b, 1.18, [[0, 640, 0], [.08, 690, 1], [.5, 660, .9], [1, 570, 0]], r, { boven: .1, adem: .035 }); } if (k === 2) { hoe(.02, .35, .7); hoe(.62, .75, 1); } return af(b, 0, .1); } };
  F.krekel = { varianten: 4, v: V(-27), galm: .08, ruimte: 'nacht', speling: .03, uitleg: 'krekel tsjirpt', maak: (r, k) => { const f = [3650, 3800, 3500, 3720][k], n = [3, 4, 3, 5][k], b = G.leeg(.12 + n * .3); for (let i = 0; i < n; i++) for (let j = 0; j < 3; j++) fluit(b, .02 + i * .29 + j * .036 + r() * .003, [[0, f * .99, 0], [.007, f, .4 + .25 * j], [.017, f, .4 + .25 * j], [.026, f * .985, 0]], r, { boven: .03, adem: .08 }); return af(b, 0, .02); } };
  F.kikker = { varianten: 3, v: V(-20), galm: .12, ruimte: 'nacht', uitleg: 'kikker kwaakt', maak: (r, k) => { const n = [1, 2, 3][k], b = G.leeg(.15 + n * .42); for (let i = 0; i < n; i++) stem(b, .01 + i * .42, .3, { f: u => [44, 52, 47][k] * (1 + .35 * u), v: u => bult(u, .55) * (1 - .15 * i), scherp: 22, tril: .05, ruis: .12, vorm: [[u => 420 + 230 * u, 6, 1], [u => 1050 + 350 * u, 7, .7], [2100, 6, .12]] }, r); return af(b, 0, .04); } };
  F.vis = { varianten: 3, v: V(-14), galm: .06, uitleg: 'vis spartelt op de planken', maak: (r, k) => { const b = G.leeg(1.05), x = G.leeg(1.05); let t = .01; const n = [5, 6, 4][k]; for (let i = 0; i < n; i++) { const v = (.6 + r() * .4) * (1 - i * .1); klap(x, t, 5 + r() * 3, v, r, .3); ruis(b, t, .06, 'bp', u => 1500 - 800 * u, .7, u => bult(u, .08), .42 * v, r); bel(b, t + .015, 480 + r() * 500, .14 * v, .3); t += .1 + r() * .09; } bank(x, hout(185, .035, .72, r), b); return af(b, 0, .05); } };
})();
// Omgeving: een rustig stereo bed zonder losse gebeurtenissen, en daarboven geluiden op toevallige momenten.
(() => {
  const S = G.SR, T = G.TAU, { bult, lijn, klap, slip, bank, hout, ruis, bel, stem, af, V } = G.dorpshulp, F = G.fx, O = G.omgeving;
  // Langzame golf die precies in de lus past, tussen laag en hoog
  const golf = (L, r, laag, hoog, tot = 5) => { const p = Array.from({ length: tot }, (_, i) => [i + 1, r() * T, (.6 + r() * .4) / Math.sqrt(i + 1)]), m = p.reduce((a, x) => a + x[2], 0) * .75; return t => { let s = 0; for (const [k, f, a] of p) s += a * Math.sin(T * k * t / L + f); return laag + (hoog - laag) * Math.min(1, Math.max(0, .5 + .5 * s / m)); }; };
  // Laag ruis over de hele buffer; f en v zijn functies van de tijd
  const laag = (b, soort, f, q, v, r) => { const h = G.filter(soort, typeof f === 'function' ? f(0) : f, q); let e = 0, de = 0; e = typeof v === 'function' ? v(0) : v; for (let i = 0; i < b.length; i++) { if (!(i & 255)) { const t = i / S; if (typeof f === 'function') h.zet(f(t)); if (typeof v === 'function') de = (v(t + 256 / S) - e) / 256; } e += de; b[i] += h(r() * 2 - 1) * e; } };
  // Twee kanalen elk apart gemaakt, naad gemengd, op vaste gemiddelde sterkte
  const stereo = (sec, r, maak, na) => { const k = [0, 1].map(c => { const b = G.leeg(sec + 1); maak(b, G.rng(r() * 1e9), c); return G.lus(b, 1); }); let e = 0; for (const b of k) { let g = 0; for (const x of b) g += x; g /= b.length; for (let i = 0; i < b.length; i++) { b[i] -= g; e += b[i] * b[i]; } } const s = .1 / Math.sqrt(e / (2 * k[0].length)); for (const b of k) for (let i = 0; i < b.length; i++) b[i] *= s; if (na) na(k); return k; };

  // Losse geluiden die alleen bij de omgeving horen
  F.knetter = { varianten: 6, v: V(-20), galm: .05, ruimte: 'kamer', uitleg: 'haardvuur knettert', maak: (r, k) => { const b = G.leeg(.5), n = 2 + k; for (let i = 0; i < n; i++) { const x = G.leeg(.05), y = G.leeg(.05), f = 500 + r() * 1300, v = i ? r() * .6 : 1; klap(x, 0, .25 + r() * .4, v, r, .7); bank(x, [[f, 1, .004], [f * 2.3, .5, .002]], y); G.erbij(b, y, .005 + (i ? r() * .38 : 0)); } return af(b, 0, .05); } };
  F.druppel = { varianten: 5, v: V(-20), galm: .3, ruimte: 'nacht', speling: .06, uitleg: 'druppel in een plasje', maak: (r, k) => { const b = G.leeg(.3), f = [640, 820, 540, 980, 720][k]; ruis(b, 0, .006, 'bp', 2200, .7, u => bult(u, .3), .12, r); bel(b, .01, f, 1, .28); if (k & 1) bel(b, .07, f * 1.35, .35, .25); return af(b, 0, .05); } };
  F.gemompel = { varianten: 5, v: V(-22), galm: .15, ruimte: 'kamer', uitleg: 'iemand mompelt, zonder woorden', maak: (r, k) => { const b = G.leeg(1.9), f0 = [104, 172, 92, 148, 118][k], n = 5 + r() * 4 | 0; let t = .03; for (let i = 0; i < n && t < 1.6; i++) { const d = .13 + r() * .12, a = 300 + r() * 280, c = 750 + r() * 700, a2 = 300 + r() * 280, z = 1.08 - i / n * .22, v = .6 + r() * .4; stem(b, t, d, { f: u => f0 * z * (1 + .07 * bult(u, .4)), v: u => v * bult(u, .35), scherp: 5, tril: .05, ruis: .08, vorm: [[u => a + (a2 - a) * u, 4, 1], [c, 6, .3]] }, r); t += d * (.8 + r() * .35) + (r() < .2 ? .12 : 0); } const l = G.filter('lp', 900); for (let i = 0; i < b.length; i++) b[i] = l(b[i]); return af(b, 0, .08); } };
  F.tak = { varianten: 4, v: V(-20), galm: .25, ruimte: 'nacht', uitleg: 'boom kraakt of takje breekt', maak: (r, k) => { const d = [.7, .12, .95, .2][k], b = G.leeg(d + .3), x = G.leeg(d + .3); if (k & 1) { klap(x, .005, .5, 1, r, .7); klap(x, .03 + r() * .03, .4, .5, r, .7); klap(x, .11, .4, .2, r, .7); bank(x, [[620, 1, .009], [1180, .7, .006], [1900, .3, .003]], b); } else { slip(x, .02, d, u => 22 + 22 * bult(u, .5), u => .6 * bult(u, .5), r, .4); bank(x, [[165, 1, .03], [310, .9, .02], [540, .5, .012], [900, .2, .007]], b); } return af(b, 0, .06); } };
  F.windstoot = { varianten: 3, v: V(-17), galm: .15, ruimte: 'dorp', uitleg: 'vlaag om het huis', maak: (r, k) => { const b = G.leeg(2.4); ruis(b, .02, 2.3, 'bp', u => 260 + [260, 200, 330][k] * bult(u, .45), 7, u => bult(u, .45), 1, r); ruis(b, .02, 2.3, 'bp', u => 330 + 350 * bult(u, .4), .7, u => bult(u, .4), .35, r); return af(b, 0, .1); } };
  F.luik = { varianten: 3, v: V(-13), galm: .15, ruimte: 'dorp', uitleg: 'los luik klappert in de wind', maak: (r, k) => { const b = G.leeg(1.1), x = G.leeg(1.1), y = G.leeg(1.1); slip(y, .01, .3, u => 90 + 90 * u, u => .13 * bult(u, .6), r); bank(y, [[430, 1, .012], [900, .7, .008], [1500, .3, .005]], b); let t = .32; for (const v of [1, .45, .6, .2].slice(0, 2 + k)) { klap(x, t, 3.2, v, r, .4); t += .12 + r() * .12; } bank(x, hout(125, .05, .72, r), b); return af(b, 1, .06); } };

  O.dag = { v: .16, uitleg: 'overdag: bladeren, vogels in de verte, soms een kip', bed: r => { const L = 11, g = golf(L, r, .72, 1); return stereo(L, r, (b, q) => { const e = golf(L, q, .75, 1), h = golf(L, q, .4, 1, 9); laag(b, 'bp', t => 420 + 380 * g(t), .6, t => g(t) * e(t), q); laag(b, 'bp', 2100, .6, t => .16 * g(t) * h(t), q); laag(b, 'lp', 160, .7, t => .5 * e(t), q); }); },
    los: [{ fx: 'vogel', elke: [3, 11], v: .5, breed: .95, toon: .12 }, { fx: 'vogel', elke: [7, 24], v: .28, breed: 1, toon: .2 }, { fx: 'kip', elke: [16, 48], v: .3, breed: .8 }, { fx: 'hond', elke: [70, 180], v: .1, breed: .9 }] };
  O.nacht = { v: .16, uitleg: 'nacht: krekels, uil, heel lage wind', bed: r => { const L = 12, g = golf(L, r, .75, 1); return stereo(L, r, (b, q) => { laag(b, 'lp', t => 130 + 90 * g(t), .7, t => .8 * g(t), q); laag(b, 'bp', 480, .5, t => .16 * g(t), q); laag(b, 'bp', 3700, 9, .1, q); laag(b, 'bp', 3300, 12, golf(L, q, .02, .07, 7), q); }); },
    los: [{ fx: 'krekel', elke: [1.2, 4.5], v: .8, breed: .95 }, { fx: 'krekel', elke: [2, 8], v: .5, breed: .95, toon: .14 }, { fx: 'uil', elke: [18, 55], v: .32, breed: .9 }, { fx: 'kikker', elke: [25, 80], v: .4, breed: .9 }] };
  // Geroezemoes: zes stemmen op lage rekensnelheid, elk met eigen lettergrepen, daarna gladgetrokken
  const geroezemoes = (b, r, v) => { const D = 4, n = Math.ceil(b.length / D) + 2, u = new Float32Array(n), R = S / D; for (const f0 of [96, 118, 107, 168, 139, 196]) { let i = r() * 3000 | 0, zin = 6; while (i < n) { const d = (.11 + r() * .15) * R | 0, f1 = (260 + r() * 330) / R * T, f2 = (700 + r() * 600) / R * T, k = .97, c1 = 2 * k * Math.cos(f1), c2 = 2 * k * Math.cos(f2), f = f0 * (.86 + zin * .035 + r() * .06), a = .5 + r() * .5; let p = r(), x1 = 0, x2 = 0, y1 = 0, y2 = 0; for (let j = 0; j < d && i + j < n; j++) { p += f / R; if (p > 1) p -= 1; const s = Math.sin(Math.PI * j / d), e = (Math.exp(4 * (Math.cos(T * p) - 1)) - .2) * a * s * s, x = e + c1 * x1 - k * k * x2, y = e + c2 * y1 - k * k * y2; x2 = x1; x1 = x; y2 = y1; y1 = y; u[i + j] += (x + .35 * y) * s * .1; } i += d * (.75 + r() * .3) | 0; if (--zin < 0) { zin = 3 + r() * 7 | 0; i += (.15 + r() * .5) * R | 0; } } } const l = G.filter('lp', 1100), h = G.filter('hp', 120); for (let i = 0; i < b.length; i++) { const q = i / D, j = q | 0; b[i] += h(l(u[j] + (u[j + 1] - u[j]) * (q - j))) * v; } };
  O.herberg = { v: .16, uitleg: 'herberg: haard, gemompel, soms glas of een stoel', bed: r => { const L = 12; return stereo(L, r, (b, q) => { geroezemoes(b, q, .5); const f = golf(L, q, .65, 1, 24); laag(b, 'lp', 210, .8, t => .5 * f(t), q); laag(b, 'bp', 750, .6, t => .1 * f(t), q); for (let i = 0; i < 260; i++) { const o = q() * (b.length - 400) | 0, a = q() ** 3 * .22 + .02, n = 20 + q() * 60 | 0; for (let j = 0; j < n * 4; j++) b[o + j] += a * Math.sin(j / n * (4 + q() * .1)) * Math.exp(-j / n) * Math.min(1, j / 6); } }); },
    los: [{ fx: 'knetter', elke: [.8, 3.5], v: .7, breed: .35 }, { fx: 'gemompel', elke: [3, 10], v: .7, breed: .8, toon: .1 }, { fx: 'glas', elke: [8, 28], v: .3, breed: .8 }, { fx: 'stoel', elke: [25, 70], v: .25, breed: .7 }, { fx: 'voetstaphout', elke: [15, 50], v: .6, breed: .8 }] };
  const bellen = (b, r, n, laagste, hoogste, v) => { for (let i = 0; i < n; i++) bel(b, r() * (b.length / S - .05), laagste * (hoogste / laagste) ** r(), v * r() ** 2, .1 + r() * .1); };
  O.rivier = { v: .16, uitleg: 'rivier en haven: stromend water', bed: r => { const L = 10; return stereo(L, r, (b, q) => { const g = golf(L, q, .6, 1, 7); laag(b, 'bp', t => 420 + 160 * g(t), .55, t => .5 * g(t), q); laag(b, 'bp', 1500, .6, t => .13 * g(t), q); laag(b, 'lp', 170, .7, .35, q); bellen(b, q, 900, 330, 1600, .24); }); },
    los: [{ fx: 'plonsklein', elke: [9, 32], v: .45, breed: .9, toon: .2 }, { fx: 'eend', elke: [22, 70], v: .3, breed: .9 }, { fx: 'vogel', elke: [12, 40], v: .35, breed: 1, toon: .15 }] };
  O.bos = { v: .16, uitleg: 'bos: wind hoog in de bomen, krakend hout, weinig vogels', bed: r => { const L = 12, g = golf(L, r, .68, 1, 4); return stereo(L, r, (b, q) => { const e = golf(L, q, .72, 1); laag(b, 'bp', t => 300 + 260 * g(t), .7, t => g(t) * e(t), q); laag(b, 'bp', 1250, .5, t => .22 * g(t) * e(t), q); laag(b, 'lp', 120, .7, t => .6 * e(t), q); }); },
    los: [{ fx: 'tak', elke: [9, 30], v: .6, breed: .95, toon: .2 }, { fx: 'vogel', elke: [11, 36], v: .35, breed: 1, toon: .24 }, { fx: 'uil', elke: [50, 140], v: .35, breed: .9 }] };
  O.regen = { v: .16, uitleg: 'regen op daken en zand', bed: r => { const L = 10; return stereo(L, r, (b, q) => { const g = golf(L, q, .75, 1, 6); laag(b, 'bp', 1300, .45, t => .55 * g(t), q); laag(b, 'bp', 4200, .6, t => .1 * g(t), q); laag(b, 'lp', 260, .7, t => .45 * g(t), q); for (let i = 0; i < 2600; i++) { const o = q() * (b.length - 300) | 0, a = q() ** 3 * .55, n = 14 + q() * 40, f = 1.6 + q() * 1.8; for (let j = 0; j < 160; j++) b[o + j] += a * Math.sin(j / n * T * f / 2) * Math.exp(-j / n) * Math.min(1, j / 4); } bellen(b, q, 260, 500, 1700, .16); }); },
    los: [{ fx: 'druppel', elke: [2, 7], v: .3, breed: .9, toon: .25 }] };
  O.wind = { v: .22, uitleg: 'storm rond het huis', bed: r => { const L = 12, g = golf(L, r, .6, 1, 6); return stereo(L, r, (b, q) => { const e = golf(L, q, .65, 1, 8); laag(b, 'bp', t => 210 + 330 * g(t), .8, t => (.35 + g(t)) * e(t), q); laag(b, 'bp', t => 300 + 330 * g(t) * e(t), 9, t => 1.5 * g(t) ** 2 * e(t), q); laag(b, 'lp', 110, .8, t => 1.6 * (.4 + g(t)), q); laag(b, 'bp', 1600, .5, t => .18 * g(t) ** 1.5 * e(t), q); }); },
    los: [{ fx: 'windstoot', elke: [4, 11], v: .7, breed: .9, toon: .3 }, { fx: 'luik', elke: [5, 16], v: .5, breed: .9 }, { fx: 'tak', elke: [7, 22], v: .8, breed: .9 }, { fx: 'puin', elke: [25, 70], v: .2, breed: .9 }] };
  O.hol = { v: .15, uitleg: 'het hol van Gloop: doffe ruimte en druppels', bed: r => { const L = 10; return stereo(L, r, (b, q) => { const g = golf(L, q, .7, 1); laag(b, 'bp', 118, 2.5, t => g(t), q); laag(b, 'bp', 233, 5, t => .45 * g(t), q); laag(b, 'bp', 390, 4, t => .16 * g(t), q); }); },
    los: [{ fx: 'druppel', elke: [1.8, 6], v: .75, breed: .8, toon: .25 }, { fx: 'druppel', elke: [4, 13], v: .35, breed: 1, toon: .4 }] };
  O.binnen = { v: .14, uitleg: 'stil huis met een tikkende klok', bed: r => { const L = 10; return stereo(L, r, (b, q) => { const g = golf(L, q, .7, 1); laag(b, 'lp', 190, .7, t => .5 * g(t), q); laag(b, 'bp', 520, .6, t => .05 * g(t), q); }, k => { const q = G.rng(5); for (const [hoog, begin] of [[1, .25], [.84, 1.25]]) { const x = G.leeg(.25), y = G.leeg(.25); klap(x, .002, 1, .35, q, .2); klap(x, .021, .8, .12, q, .2); bank(x, hout(390 * hoog, .035, .75, q), y); bank(x, [[1500 * hoog, .35, .012]], y); G.piek(y, 1); for (let s = begin; s < L; s += 2) { const v = .85 + q() * .15; G.erbij(k[0], y, s, v * .5); G.erbij(k[1], y, s + .0004, v * .36); } } }); },
    los: [{ fx: 'kraak', elke: [35, 110], v: .22, breed: .8 }] };
})();
// Speler: zet stukken en effecten klaar in WebAudio. Dezelfde code draait live en bij het nameten.
(() => {
  const S = G.SR, klem = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const bewaard = new Map(), geheugen = () => Math.round(bezet * 4 / 1048576);
  // Bewaart uitgerekende noten als AudioBuffer. Wordt het te veel, dan gaat de langst niet gebruikte eruit.
  const GRENS = 96 * 1048576 / 4; let bezet = 0;
  const noot = e => {
    const v = Math.round(klem(e.v) * 10) / 10 || .1, d = Math.round(e.sec * 40) / 40, k = e.i + e.n + '|' + d + '|' + v + (e.o ? JSON.stringify(e.o) : ''); let b = bewaard.get(k);
    if (b) { bewaard.delete(k); bewaard.set(k, b); return b; }
    const f = G.instr[e.i]; if (!f) throw new Error('instrument bestaat niet: ' + e.i);
    b = buf(f(e.n, d, v, G.rng(G.zaad(k)), e.o || {})); bewaard.set(k, b); bezet += b.length;
    while (bezet > GRENS && bewaard.size > 1) { const [ok, ob] = bewaard.entries().next().value; bewaard.delete(ok); bezet -= ob.length; } return b;
  };
  const buf = d => { const l = Array.isArray(d) ? d : [d], b = new AudioBuffer({ numberOfChannels: l.length, length: l[0].length, sampleRate: S }); l.forEach((c, i) => b.copyToChannel(c, i)); return b; };
  // Galm: vroege weerkaatsingen plus een staart die naar achteren doffer wordt. Kamer, dorp of nacht.
  const RUIMTE = { kamer: [.55, 3200], dorp: [1.1, 4200], nacht: [2.4, 2600] };
  const galm = (ac, soort) => { const [duur, f] = RUIMTE[soort] || RUIMTE.dorp, r = G.rng(G.zaad(soort)), k = [0, 1].map(() => { const b = G.leeg(duur), lp = G.filter('lp', f), hp = G.filter('hp', 180); for (let i = 0; i < b.length; i++) { const t = i / S; if (!(i & 255)) lp.zet(f * (1 - .7 * t / duur)); b[i] = hp(lp(r() * 2 - 1)) * Math.exp(-6.5 * t / duur) * klem(t / .012); } for (let j = 0; j < 7; j++) b[(.006 + r() * .045) * S | 0] += (r() - .5) * 1.2; let e = 0; for (const x of b) e += x * x; for (let i = 0; i < b.length; i++) b[i] /= Math.sqrt(e); return b; }); const c = ac.createConvolver(); c.normalize = false; c.buffer = buf(k); return c; };
  const mixer = ac => {
    const m = { ac, duik: ac.createGain(), muziek: ac.createGain(), fx: ac.createGain(), sfeer: ac.createGain(), uit: ac.createGain(), galm: {} }, l = ac.createDynamicsCompressor();
    l.threshold.value = -7; l.knee.value = 6; l.ratio.value = 12; l.attack.value = .003; l.release.value = .18;
    m.duik.connect(m.muziek);
    // Stille bron: een volumeknop zonder ingang werkt zijn verloop niet bij en blijft dan hangen op de oude stand.
    m.stroom = ac.createConstantSource(); m.stroom.offset.value = 0; m.stroom.start(); for (const k of ['duik', 'muziek', 'fx', 'sfeer', 'uit']) m.stroom.connect(m[k]);
    for (const b of [m.muziek, m.fx, m.sfeer]) b.connect(m.uit); m.uit.connect(l).connect(ac.destination); return m;
  };
  // duik: hier hangt de gewone muziek aan, zodat die kan wegzakken onder een tune.
  const naarGalm = (m, bus, soort) => { if (!RUIMTE[soort]) soort = 'dorp'; const k = bus + soort; if (!m.galm[k]) { m.galm[k] = galm(m.ac, soort); m.galm[k].connect(m[bus]); } return m.galm[k]; };
  // Alle noten van een stuk op volgorde, met een klein beetje menselijke speling die elke keer hetzelfde is.
  const partij = s => { if (s._p) return s._p; const r = G.rng(G.zaad(s.naam || 'stuk')), los = s.speling ?? .008, spt = 60 / s.tempo; return s._p = s.noten.map(e => { let t = e.t; const f = t - Math.floor(t); if (s.swing && Math.abs(f - .5) < .01) t += s.swing * .5 / 3; return { ...e, sec: e.d * spt, op: Math.max(0, t * spt + (r() - .5) * 2 * los), v: klem(e.v * (.94 + r() * .12), .05, 1) }; }).sort((a, b) => a.op - b.op); };
  const duur = s => s.lengte * 60 / s.tempo;
  // Een groep hoort bij een spelend stuk: volume, lagen, droog en galm.
  const groep = (m, s, stand, bus = 'duik') => { const ac = m.ac, g = { uit: ac.createGain(), stuur: ac.createGain(), lagen: {} }; g.uit.connect(m[bus]); g.stuur.gain.value = s.galm ?? .2; g.stuur.connect(naarGalm(m, bus, s.ruimte || 'dorp')); for (const e of s.noten) if (!g.lagen[e.laag]) { const l = g.lagen[e.laag] = ac.createGain(); l.gain.value = e.laag === 'basis' ? 1 : stand[e.laag] ?? 0; l.connect(g.uit); m.stroom.connect(l); } g.uit.connect(g.stuur); g.los = () => { for (const k in g.lagen) m.stroom.disconnect(g.lagen[k]); g.uit.disconnect(); g.stuur.disconnect(); }; return g; };
  const zetNoot = (m, g, e, wanneer, v) => { const ac = m.ac, b = ac.createBufferSource(), q = ac.createGain(), p = ac.createStereoPanner(); b.buffer = noot(e); q.gain.value = v; p.pan.value = e.p; b.connect(q).connect(p).connect(g.lagen[e.laag]); b.start(wanneer); return b; };
  const fxbuf = (naam, k) => { const f = G.fx[naam]; f._b = f._b || []; return f._b[k] = f._b[k] || buf(f.maak(G.rng(G.zaad(naam + k)), k)); };
  const speelFx = (m, naam, o, wanneer, keus) => {
    const f = G.fx[naam]; if (!f) return null; const n = f.varianten || 1; let k = keus ?? Math.random() * n | 0; if (keus === undefined && n > 1 && k === f._vorige) k = (k + 1) % n; f._vorige = k;
    const d = fxbuf(naam, k), ac = m.ac, b = ac.createBufferSource(), q = ac.createGain(), p = ac.createStereoPanner();
    b.buffer = d; b.playbackRate.value = (o.toon || 1) * (keus === undefined ? 1 + (Math.random() - .5) * 2 * (f.speling ?? .04) : 1); q.gain.value = (f.v ?? .7) * (o.volume ?? 1); p.pan.value = klem(o.pan || 0, -1, 1);
    b.connect(q).connect(p).connect(m[o.bus || 'fx']); if (f.galm) { const s = ac.createGain(); s.gain.value = f.galm; p.connect(s).connect(naarGalm(m, o.bus || 'fx', o.ruimte || f.ruimte || 'dorp')); } b.start(wanneer ?? ac.currentTime); return b;
  };
  const bedbuf = o => o._b = o._b || (o.bed && buf(o.bed(G.rng(G.zaad(o.naam || 'bed')))));
  const bed = (m, o, uit) => { if (!bedbuf(o)) return null; const b = m.ac.createBufferSource(); b.buffer = o._b; b.loop = true; b.connect(uit); b.start(); return b; };

  // ---- live
  let M = null, nu = null, sfeer = null, gewenst = null, gewenstSfeer = null, stil = false, pauze = false, tune = null; const opruimen = []; const vol = { muziek: .8, fx: .9, sfeer: .8 }, stand = {}, plek = {};
  const VOORUIT = 1.2, VOOR = .5; // vooruit plannen; stilte vooraf bij nameten
  const ramp = (p, naar, sec) => { const t = M.ac.currentTime; p.cancelScheduledValues(t); p.setValueAtTime(p.value, t); p.linearRampToValueAtTime(naar, t + Math.max(.01, sec)); };
  // Opruimen gaat op de klok van het geluid zelf, die stilstaat bij pauze of een verborgen tabblad.
  const straks = (sec, doe) => opruimen.push({ op: M.ac.currentTime + sec, doe });
  const weg = (x, sec) => { if (!x) return; ramp(x.g.uit.gain, 0, sec); straks(sec + .1, () => { x.bronnen.forEach(b => { try { b.stop(); } catch (e) { } }); x.g.los(); }); };
  const wakker = () => { if (M && !pauze && !document.hidden && M.ac.state !== 'running') M.ac.resume().catch(() => { }); };
  const tik = () => {
    if (!M || M.ac.state !== 'running') return; const t = M.ac.currentTime;
    for (let i = opruimen.length; i--;) if (t > opruimen[i].op) opruimen.splice(i, 1)[0].doe();
    if (nu) { const s = nu.s, L = duur(s); for (let z = 0; z < 400; z++) { const e = nu.p[nu.k]; if (!e) { if (!s.lus) { if (t > nu.t0 + L) { const n = s.daarna; weg(nu, 2); nu = null; gewenst = null; if (n) A.muziek(n); } break; } const r = nu.rust && s.rust ? s.rust[0] + Math.random() * (s.rust[1] - s.rust[0]) : 0; nu.t0 += L + r; nu.k = 0; continue; } const w = nu.t0 + e.op; if (w > t + VOORUIT) break; nu.k++; if (w < t - .05) continue; const b = zetNoot(M, nu.g, e, Math.max(w, t), e.v); const l = nu.bronnen; l.add(b); b.onended = () => l.delete(b); } if (nu) plek[s.naam] = klem((t - nu.t0) / L); }
    if (sfeer) for (const l of sfeer.los) if (t > l.op) { l.op = t + l.elke[0] + Math.random() * (l.elke[1] - l.elke[0]); speelFx(M, l.fx, { volume: l.v ?? .5, pan: (Math.random() * 2 - 1) * (l.breed ?? .8), toon: 1 + (Math.random() - .5) * (l.toon ?? .08), bus: 'sfeer' }); }
  };
  const A = {
    // Aanroepen bij de eerste klik of toets. Vaker mag.
    start() {
      if (M) { wakker(); return true; } const C = window.AudioContext || window.webkitAudioContext; if (!C) return false;
      M = mixer(new C({ sampleRate: S, latencyHint: 'interactive' })); M.uit.gain.value = stil ? 0 : 1; A.volume(vol.muziek, vol.fx, vol.sfeer); pauze || document.hidden ? M.ac.suspend() : wakker(); setInterval(tik, 120);
      document.addEventListener('visibilitychange', () => document.hidden ? M.ac.suspend() : wakker());
      for (const e of ['pointerdown', 'keydown', 'touchend']) window.addEventListener(e, wakker, { passive: true, capture: true });
      if (gewenst) { const [n, o] = gewenst; gewenst = null; A.muziek(n, o); } if (gewenstSfeer) A.omgeving(gewenstSfeer); return true;
    },
    // Zet al het geluid stil en gaat later verder waar het was. Tijdens pauze klinken ook effecten niet.
    pauze(aan = !pauze) { pauze = !!aan; if (M) pauze ? M.ac.suspend() : wakker(); return pauze; },
    // Wissel van muziek. Zelfde naam nog een keer doet niets. null is stilte. o: {over: seconden, opnieuw: true, rust: false}
    muziek(naam, o = {}) {
      if (naam && !G.stukken[naam]) return false; if ((gewenst && gewenst[0]) === (naam || null) && !o.opnieuw) return true; gewenst = naam ? [naam, o] : null; if (!M) return true;
      const s = naam && G.stukken[naam], over = o.over ?? s?.over ?? 1.5; weg(nu, over); nu = null; if (!s) return true;
      const g = groep(M, s, stand), L = duur(s), p = partij(s); let van = s.lus && s.onthoud && !o.opnieuw ? (plek[naam] || 0) * L : 0; if (van) { const maat = (s.maat || 4) * 60 / s.tempo; van = Math.floor(van / maat) * maat; }
      if (o.over || van) { g.uit.gain.value = 0; ramp(g.uit.gain, s.v ?? 1, over); } else g.uit.gain.value = s.v ?? 1;
      nu = { s, g, p, k: 0, t0: M.ac.currentTime + .15 - van, bronnen: new Set(), rust: o.rust !== false }; while (p[nu.k] && p[nu.k].op < van - .01) nu.k++; tik(); return true;
    },
    // Kort stukje over de lopende muziek heen (hersteld, bewijs, betrapt, ochtend, dagklaar). De muziek zakt even weg.
    // Blijft klinken als de muziek ondertussen wisselt; het nieuwe stuk komt op als de tune klaar is. o: {volume, ruimte, demp}
    tune(naam, o = {}) {
      const s = G.stukken[naam]; if (!s || !M || stil || M.ac.state !== 'running') return false; const t = M.ac.currentTime, L = duur(s), g = groep(M, { ...s, ruimte: o.ruimte || s.ruimte }, stand, 'muziek'), x = { g, bronnen: new Set() };
      weg(tune, .15); tune = x; g.uit.gain.value = (s.v ?? 1) * (o.volume ?? 1); for (const e of partij(s)) x.bronnen.add(zetNoot(M, g, e, t + .05 + e.op, e.v));
      const p = M.duik.gain, laag = o.demp ?? s.demp ?? .25; p.cancelScheduledValues(t); p.setValueAtTime(p.value, t); p.linearRampToValueAtTime(laag, t + .2); p.setValueAtTime(laag, t + Math.max(.25, L - .3)); p.linearRampToValueAtTime(1, t + L + 1.2);
      straks(L + 4, () => { if (tune === x) { tune = null; g.los(); } }); return true;
    },
    // Laag van de muziek harder of zachter, 0 tot 1. Bijvoorbeeld laag('heel', herstelde dingen / 8).
    laag(naam, w, sec = 2) { if (!Number.isFinite(w)) return; stand[naam] = klem(w); const l = nu && nu.g.lagen[naam]; if (l) ramp(l.gain, stand[naam], sec); },
    omgeving(naam) { if (naam && !G.omgeving[naam]) return false; if (gewenstSfeer === (naam || null) && (sfeer || !M)) return true; gewenstSfeer = naam || null; if (!M) return true; weg(sfeer, 2); sfeer = null; if (!naam) return true; const s = G.omgeving[naam], uit = M.ac.createGain(); uit.gain.value = 0; uit.connect(M.sfeer); const m = M; m.stroom.connect(uit); ramp(uit.gain, s.v ?? .5, 2); const b = bed(M, s, uit); sfeer = { g: { uit, los: () => { m.stroom.disconnect(uit); uit.disconnect(); } }, bronnen: new Set(b ? [b] : []), los: (s.los || []).map(l => ({ ...l, op: M.ac.currentTime + Math.random() * l.elke[1] })) }; return true; },
    // Een effect. o: {pan: -1..1, volume: 0..1, toon: 1 is gewoon, ruimte: 'kamer'|'dorp'|'nacht'}
    speel(naam, o = {}) { return !!(M && !stil && M.ac.state === 'running' && speelFx(M, naam, o)); },
    // Volumes 0 tot 1
    volume(muziek, fx, sf) { if (Number.isFinite(muziek)) vol.muziek = klem(muziek); if (Number.isFinite(fx)) vol.fx = klem(fx); if (Number.isFinite(sf)) vol.sfeer = klem(sf); if (M) for (const k in vol) ramp(M[k].gain, vol[k] ** 1.6, .1); return { ...vol }; },
    stil(aan = !stil) { stil = !!aan; if (M) ramp(M.uit.gain, stil ? 0 : 1, .15); return stil; },
    // Rekent alvast noten uit in kleine hapjes, zodat het spel niet hapert.
    // Ook namen van omgevingen mogen; hun ruisbed kost 0,1 tot 0,4 s in een keer, dus doe die bij het laden.
    klaarzetten(...namen) { const rij = [], doeFx = n => { for (let k = 0; k < (G.fx[n].varianten || 1); k++) rij.push(() => fxbuf(n, k)); }; for (const n of namen) { if (G.stukken[n]) rij.push(...partij(G.stukken[n]).map(e => () => noot(e))); if (G.fx[n]) doeFx(n); const o = G.omgeving[n]; if (o) { rij.push(() => bedbuf(o)); (o.los || []).forEach(l => doeFx(l.fx)); } } return new Promise(ok => { const hap = () => { const t = performance.now(); while (rij.length && performance.now() - t < 5) rij.shift()(); rij.length ? setTimeout(hap, 8) : ok(); }; hap(); }); },
    lijst: () => ({ muziek: Object.keys(G.stukken).filter(n => !G.stukken[n].tune), tunes: Object.keys(G.stukken).filter(n => G.stukken[n].tune), effecten: Object.keys(G.fx), omgeving: Object.keys(G.omgeving) }),
    info: naam => { const s = G.stukken[naam]; return s ? { duur: duur(s), titel: s.titel, uitleg: s.uitleg, momenten: s.momenten, lagen: [...new Set(s.noten.map(e => e.laag))], positie: nu && nu.s === s ? klem((M.ac.currentTime - nu.t0) / duur(s)) : 0 } : G.fx[naam] || G.omgeving[naam]; },
    // Nameten: rekent een stuk, effect of omgeving uit zonder luidspreker. Geeft [links, rechts].
    async reken(soort, naam, o = {}) {
      const s = soort === 'muziek' ? G.stukken[naam] : null, f = soort === 'fx' ? G.fx[naam] : null, sec = o.sec || (s ? duur(s) + 3 : f ? 0 : 20); let lang = sec; if (f) { lang = fxbuf(naam, o.keus || 0).length / S + (f.galm ? 1 : .05); }
      const m = mixer(new OfflineAudioContext(2, Math.ceil((lang + VOOR) * S), S));
      if (s) { const g = groep(m, s, { ...Object.fromEntries(s.noten.map(e => [e.laag, 1])), ...o.lagen }); g.uit.gain.value = s.v ?? 1; for (const e of partij(s)) if (e.op < lang) zetNoot(m, g, e, e.op + VOOR, e.v); }
      else if (f) speelFx(m, naam, {}, VOOR, o.keus || 0);
      else { const a = G.omgeving[naam], u = m.ac.createGain(), r = G.rng(7); u.gain.value = a.v ?? .5; u.connect(m.sfeer); bed(m, a, u); for (const l of a.los || []) for (let t = r() * l.elke[1]; t < lang; t += l.elke[0] + r() * (l.elke[1] - l.elke[0])) speelFx(m, l.fx, { volume: l.v ?? .5, pan: (r() * 2 - 1) * (l.breed ?? .8), bus: 'sfeer' }, t, r() * (G.fx[l.fx].varianten || 1) | 0); }
      const b = await m.ac.startRendering(); return [0, 1].map(c => b.getChannelData(c).slice(VOOR * S));
    },
    _G: G, _geheugen: geheugen
  };
  for (const n in G.stukken) G.stukken[n].naam = n; for (const n in G.omgeving) G.omgeving[n].naam = n;
  window.Geluid = A;
})();
})();
