'use strict'
// H.audio: muziek en geluid, alles berekend in de browser. Instrumenten en geluidjes zijn kleine zelf gemaakte
// geluidsgolven (Float32Array), afgespeeld via WebAudio. Zo kost een noot maar een bron en een volumeknop.
;(() => {
  const SR = 44100, TAU = Math.PI * 2, NN = { c: 0, d: 2, e: 4, f: 5, g: 7, a: 9, b: 11 }
  const hz = m => 440 * Math.pow(2, (m - 69) / 12)

  // ======== klankbouwstenen
  const mkb = (d, sr = SR) => new Float32Array(Math.ceil(d * sr))
  // toon van f0 naar f1. w: 0 sinus, 1 driehoek, 2 blok (zacht), 3 zaag (zacht). Golf uit een tabel, hoogte en sterkte lopen mee
  const WAVE = [[1], [1, 0, -1 / 9, 0, 1 / 25], [.75, 0, .25, 0, .136, 0, .083], [.6, .3, .2, .133, .1]].map(h => { const T = new Float32Array(1025); h.forEach((a, j) => { if (a) for (let i = 0; i < 1025; i++) T[i] += a * Math.sin(TAU * (j + 1) * i / 1024) }); return T })
  function osc(b, t0, d, f0, f1, amp, o = {}) {
    const n0 = t0 * SR | 0, n = Math.min(b.length - n0, d * SR | 0), at = (o.atk ?? .003) * SR, T = WAVE[o.w || 0], r = Math.exp(Math.log(f1 / f0) / n), vib = o.vib || 0, vr = o.vr || 6, dk = Math.exp(-(o.k ?? 5) / n); let ph = 0, f = f0 / SR, e = amp, v = 1
    for (let i = 0; i < n; i++) {
      if (vib && !(i & 15)) v = 1 + vib * Math.sin(TAU * vr * i / SR)
      ph += f * v; ph -= ph | 0; f *= r; e *= dk; const q = ph * 1024, k = q | 0, x = T[k] + (T[k + 1] - T[k]) * (q - k)
      b[n0 + i] += e * x * (i < at ? i / at : 1) * (i > n * .9 ? (1 - i / n) * 10 : 1)
    }
  }
  // ruis door een filter dat van f0 naar f1 schuift. m: lp, bp, hp
  function nz(b, t0, d, f0, f1, amp, o = {}) {
    const n0 = t0 * SR | 0, n = Math.min(b.length - n0, d * SR | 0), at = (o.atk ?? .002) * SR, k = o.k ?? 5, q = 1 / (o.q || .8), rnd = H.rng(o.seed || 77 + n), md = o.m || 'bp', r = Math.log(f1 / f0) / n, dk = Math.exp(-k / n); let lo = 0, ba = 0, fc = 0, e = amp
    for (let i = 0; i < n; i++) {
      if (!(i & 15)) fc = 2 * Math.sin(Math.PI * Math.min(.16, f0 * Math.exp(r * i) / SR / 1)); const x = rnd() * 2 - 1; e *= dk
      let hi = 0; for (let z = 0; z < 2; z++) { hi = x - lo - q * ba; ba += fc * hi * .5; lo += fc * ba * .5 }
      const g = o.gr ? (Math.sin(TAU * o.gr * i / SR) > 0 ? 1 : .15) : 1
      b[n0 + i] += e * g * (md === 'lp' ? lo : md === 'hp' ? hi : ba * q) * (i < at ? i / at : 1) * (i > n * .9 ? (1 - i / n) * 10 : 1)
    }
  }
  // klankkleur van een stemmetje: zaag door twee vaste klinkerpieken
  function vox(b, t0, d, f0, f1, amp, F1, F2, o = {}) {
    const n0 = t0 * SR | 0, n = Math.min(b.length - n0, d * SR | 0), T = WAVE[0], G = new Float32Array(14), D = new Float32Array(14), at = Math.min(.071, .012 / d), end = Math.min(220, n >> 2); let ph = 0, f = f0
    for (let i = 0; i < n; i++) {
      const u = i / n; if (!(i & 63)) { f = (f0 + (f1 - f0) * u) * (1 + (o.vib ?? .02) * Math.sin(TAU * (o.vr || 9) * i / SR)); const a1 = F1 + (o.d1 || 0) * u, a2 = F2 + (o.d2 || 0) * u; for (let h = 1; h < 14; h++) { const fh = f * h, g = fh > 5200 ? 0 : Math.exp(-(((fh - a1) / 190) ** 2)) + .55 * Math.exp(-(((fh - a2) / 260) ** 2)) + .06 / h; if (!i) G[h] = g; D[h] = (g - G[h]) / 64 } }
      ph += f / SR; ph -= ph | 0; let v = 0; for (let h = 1; h < 14; h++) { G[h] += D[h]; const q = ph * h; v += G[h] * T[(q - (q | 0)) * 1024 | 0] } b[n0 + i] += amp * v * Math.min(1, u / at) * Math.pow(1 - u, .8) * (n - i < end ? (n - i) / end : 1)
    }
  }
  const pluck = (b, t0, d, f, amp, o = {}) => { // getokkelde snaar (Karplus-Strong met precieze toonhoogte)
    const sr = o.sr || SR, n0 = t0 * sr | 0, n = Math.min(b.length - n0, d * sr | 0), len = sr / f - .5, N = Math.floor(len) + 2, l = new Float32Array(N), rnd = H.rng(o.seed || 5), br = o.br ?? .5; let y = 0
    for (let i = 0; i < N; i++) { y += ((rnd() * 2 - 1) - y) * br; l[i] = y } let m = 0; for (const v of l) m += v / N; for (let i = 0; i < N; i++) l[i] -= m
    const D = Math.exp(-6.9 / (f * (o.t60 || .8))); let w = 0, prev = 0
    for (let i = 0; i < n; i++) { let rp = w - len; while (rp < 0) rp += N; const i0 = Math.floor(rp), fr = rp - i0, x = l[i0 % N] * (1 - fr) + l[(i0 + 1) % N] * fr, v = (x + prev) * .5 * D; prev = x; l[w] = v; w = (w + 1) % N; const u = i / n; b[n0 + i] += amp * v * (u > .92 ? (1 - u) / .08 : 1) * Math.min(1, i / 24) }
  }
  const norm = (b, peak) => { // gelijkspanning eruit, randen zacht, op vaste piek
    let x1 = 0, y1 = 0, m = 0; for (let i = 0; i < b.length; i++) { const x = b[i]; y1 = x - x1 + .9965 * y1; x1 = x; b[i] = y1 }
    const e = Math.min(300, b.length >> 1); for (let i = 0; i < e; i++) b[b.length - 1 - i] *= i / e
    for (const v of b) m = Math.max(m, Math.abs(v)); if (m) { m = peak / m; for (let i = 0; i < b.length; i++) b[i] *= m } return b
  }

  // ======== instrumenten: [bouwer(f) , laagste, hoogste, uitklinken?]
  const add = (b, sr, f, parts) => { for (const [r, a, dec, at] of parts) { if (f * r > sr * .45) continue; const w = TAU * f * r / sr, k = Math.exp(-1 / (dec * sr)), A = (at || .002) * sr, c = 2 * Math.cos(w); let e = a, s1 = -Math.sin(w), s2 = -Math.sin(2 * w); for (let i = 0; i < b.length && e > 1e-4; i++) { const s = c * s1 - s2; s2 = s1; s1 = s; b[i] += e * s * (i < A ? i / A : 1); e *= k } } return b }
  const sus = (f, d, sr, harm, det, atk, vib, vr, noise) => { // een trilling in een tabel, dan aflezen: snel genoeg om tijdens het spel te maken
    const b = mkb(d, sr), T = new Float32Array(2049); harm.forEach((a, j) => { if (a && f * (j + 1) * 1.02 < sr * .45) for (let i = 0; i < 2049; i++) T[i] += a * Math.sin(TAU * (j + 1) * i / 2048 + j * 1.7) })
    for (const [dt, ga] of det) { let ph = Math.abs(dt) * .07, st = 0; for (let i = 0; i < b.length; i++) { if (!(i & 31)) { const t = i / sr; st = f * (1 + dt * .001 + vib * Math.min(1, t * 1.6) * Math.sin(TAU * vr * t + dt)) / sr } ph += st; if (ph >= 1) ph -= 1; const q = ph * 2048, k = q | 0; b[i] += ga * (T[k] + (T[k + 1] - T[k]) * (q - k)) } }
    const rn = H.rng(f | 0); let y = 0; for (let i = 0; i < b.length; i++) { const t = i / sr; if (noise) { y += (rn() * 2 - 1 - y) * .25; b[i] += y * noise } b[i] *= Math.min(1, t / atk) } return b }
  const INST = {
    celesta: { d: 1.7, mk: (f, b) => add(b, SR, f, [[1, 1, .55], [2, .12, .3], [4, .32, .16], [6.2, .05, .05]]), p: .8 },
    box: { d: 1.9, mk: (f, b) => add(b, SR, f, [[1, 1, .6], [1.003, .35, .7], [3, .22, .2], [5.4, .13, .07], [8.9, .05, .03]]), p: .8 },
    marimba: { d: .7, mk: (f, b) => add(b, SR, f, [[1, 1, .17], [3.93, .34, .05], [9.4, .13, .015]]), p: .9 },
    glass: { d: 2.2, mk: (f, b) => add(b, SR, f, [[1, 1, .7, .014], [2.002, .28, .5, .01], [2.997, .16, .25, .005], [5, .07, .1]]), p: .7 },
    pizz: { d: .75, mk: (f, b) => { pluck(b, 0, .75, f, 1, { t60: .55, br: .42 }); return add(b, SR, f, [[1, .16, .1]]) }, p: .9 },
    bass: { d: 1.2, sr: 22050, mk: (f, b) => { pluck(b, 0, 1.2, f, .8, { t60: 1.5, br: .16, sr: 22050 }); return add(b, 22050, f, [[1, .5, .35, .004], [2, .16, .2]]) }, p: .9 },
    tuba: { d: 1, sr: 22050, s: 1, mk: f => sus(f, 1, 22050, [1, .7, .45, .25, .14, .07], [[0, 1]], .035, .002, 5, .04), p: .8 },
    strings: { d: 3.4, sr: 22050, s: 1, mk: f => sus(f, 3.4, 22050, [1, .55, .4, .24, .16, .1, .06], [[-3.4, .6], [0, .8], [4.1, .6]], .16, .004, 5.3), p: .7 },
    choir: { d: 4, sr: 22050, s: 1, mk: f => sus(f, 4, 22050, f < 330 ? [1, .8, .5, .12, .05] : [1, .4, .12, .03], [[-5, .6], [0, .7], [5.6, .6]], .4, .005, 4.6, .03), p: .6 },
    whistle: { d: 3, s: 1, mk: f => sus(f, 3, SR, [1, .1, .05], [[0, 1]], .05, .007, 5.4, .05), p: .8 },
    accordeon: { d: 2.4, sr: 22050, s: 1, mk: f => sus(f, 2.4, 22050, [1, .55, .7, .3, .28, .14, .1, .06], [[-3.6, .55], [0, .9], [4.2, .55]], .035, .001, 5, .015), p: .7 },
    blub: { d: .55, mk: (f, b) => { let ph = 0; for (let i = 0; i < b.length; i++) { const t = i / SR; ph += f * (1 - .42 * Math.exp(-t / .013)) / SR; ph -= ph | 0; b[i] += Math.min(1, t / .008) * Math.exp(-t * 7) * (Math.sin(TAU * ph) + .4 * Math.sin(TAU * 2 * ph) * Math.exp(-t * 9) + .16 * Math.sin(TAU * 3 * ph)) } return b }, p: .9 },
    reed: { d: 2, sr: 22050, s: 1, mk: f => sus(f, 2, 22050, [1, .15, .62, .12, .34, .08, .16], [[0, 1]], .03, .003, 5, .02), p: .7 }
  }
  const DR = {
    k: b => { osc(b, 0, .2, 125, 44, 1, { k: 4 }); nz(b, 0, .02, 900, 400, .2) }, s: b => { nz(b, 0, .16, 2600, 1700, .7, { q: .7, k: 5, atk: .012 }); osc(b, 0, .07, 210, 170, .25) }, h: b => nz(b, 0, .06, 7000, 6800, .7, { m: 'hp', k: 6 }),
    w: b => { osc(b, 0, .07, 900, 860, .8, { k: 7 }); osc(b, 0, .05, 1430, 1380, .4, { k: 8 }) }, t: b => { osc(b, 0, .3, 118, 82, 1, { k: 4 }); nz(b, 0, .03, 500, 300, .3) }, a: b => { for (const [f, a] of [[1870, .5], [2790, .4], [4310, .3], [6120, .15]]) osc(b, 0, .3, f, f, a, { k: 7 }); nz(b, 0, .02, 5000, 4000, .4) }, r: b => { nz(b, 0, .09, 5200, 4600, .6, { q: 1.4, atk: .03, k: 3 }) }
  }

  // ======== muziek: elk teken is een achtste, - houdt vast, . is stil. A, A met ander slot, B, A, en een adempauze zonder lied
  const SONGS = {
    crypt: { bar: 6, step: .218, key: 'd', scale: 'd e f g a bb c c#', lead: 'celesta', chords: 'pizz', bass: 'bass', counter: 'strings', pad: 0, rev: .3,
      cA: 'dm dm gm dm bb gm a7 a7', mA: 'a4 d5 f5 - e5 d5|a5 - - - f5 -|g5 bb5 d6 - bb5 g5|a5 - - - - .|f5 - bb5 - a5 g5|g5 - d5 - g5 f5|e5 c#5 e5 g5 f5 e5|a5 - - . a4 -', eC: 'a7 dm', eM: 'e5 a5 g5 e5 c#5 e5|d5 - - - . .',
      cB: 'f c gm dm bb f gm a7', mB: 'c6 - a5 - f5 -|g5 - c5 e5 g5 -|bb5 - g5 - d5 -|f5 - a4 d5 f5 -|d6 - c6 bb5 a5 g5|a5 - f5 - c5 -|bb5 a5 g5 - bb5 -|a5 - g5 e5 c#5 -', acc: 'b.c.c.', drums: ['k...s.', 'k.h.s.', 'k...s.', 'k.w.ww'] },
    fungal: { bar: 8, step: .262, sw: .16, key: 'g', scale: 'g a bb c d e f', lead: 'marimba', chords: 'pizz', bass: 'bass', counter: 'reed', pad: 0, rev: .16,
      cA: 'gm c gm c bb f gm dm', mA: 'g4 . bb4 d5 . bb4 g4 .|e5 . c5 e5 . g5 e5 .|d5 . bb4 g4 . a4 bb4 .|c5 - - . g4 a4 bb4 c5|d5 . f5 d5 . bb4 d5 .|c5 . a4 c5 . f5 e5 c5|bb4 . g4 bb4 d5 . g5 .|f5 - d5 - a4 - . .', eC: 'f gm', eM: 'a4 c5 . f5 . e5 c5 a4|g4 . . g5 g4 . . .',
      cB: 'bb c dm gm bb c f dm', mB: 'f5 - - d5 bb4 - d5 -|g5 - - e5 c5 - e5 -|a5 - f5 - d5 - f5 -|g5 - - - d5 bb4 g4 .|f5 - - d5 bb4 c5 d5 f5|e5 - - c5 g4 - c5 -|a4 - c5 - f5 - a5 -|a5 g5 f5 d5 . a4 . .', vol: 1.12, acc: 'b.c.F.cc', drums: ['k.rws.r.', 'k.rws.rw', 'k.rws.r.', 'kwr.s.ww'] },
    frost: { bar: 6, step: .262, key: 'e', scale: 'e f# g a b c d d#', lead: 'box', chords: 'glass', bass: 'bass', counter: 'choir', pad: 1, rev: .42,
      cA: 'em c g d am em c b7', mA: 'b5 - g5 e5 - g5|c6 - b5 g5 - e5|d5 - g5 b5 - d6|a5 - - - f#5 -|c6 - a5 e5 - a5|b5 - g5 e5 - b4|c5 - e5 g5 - f#5|f#5 - - d#5 - .', eC: 'b7 em', eM: 'a5 - f#5 d#5 - f#5|e5 - - - - .',
      cB: 'c d bm em am d g b7', mB: 'e6 - d6 c6 - g5|f#5 - a5 d6 - a5|b5 - - f#5 - d5|g5 - - b5 - -|c6 - b5 a5 - e5|a5 - - f#5 - d5|b5 - g5 d5 - g5|f#5 - a5 b5 - .', acc: 'b13531', drums: ['k..r..', 'k..r.h', 'k..r..', 'k.hrhh'] },
    forge: { bar: 8, step: .246, key: 'c', scale: 'c d eb f g ab bb b', lead: 'reed', chords: 'pizz', bass: 'tuba', counter: 'strings', pad: 0, rev: .2, vol: 1.2,
      cA: 'cm g7 cm fm ab eb fm g7', mA: 'c5 . c5 eb5 g5 - eb5 .|d5 . d5 f5 g5 - f5 .|eb5 . eb5 g5 c6 - g5 .|ab5 - f5 - c5 - . .|c6 . c6 ab5 eb5 - ab5 .|bb5 . bb5 g5 eb5 - g5 .|ab5 g5 f5 . f5 eb5 d5 c5|b4 - d5 - g5 - . .', eC: 'g7 cm', eM: 'g5 f5 d5 . b4 c5 d5 b4|c5 . . g5 c5 . . .',
      cB: 'ab bb eb cm fm cm fm g7', mB: 'eb6 - - c6 ab5 - c6 -|d6 - - bb5 f5 - bb5 -|g5 - bb5 - eb6 - bb5 -|c6 - - - g5 - eb5 -|ab5 - - f5 c5 - f5 -|g5 - - eb5 c5 - eb5 -|f5 - ab5 - c6 - ab5 -|g5 - f5 - d5 - b4 -', acc: 'b.c.F.c.', drums: ['k.a.s.a.', 'k.a.s.aa', 'k.a.s.a.', 'k.a.sttt'] },
    moon: { bar: 6, step: .3, key: 'a', scale: 'a b c d e f g g#', lead: 'whistle', chords: 'celesta', bass: 'bass', counter: 'strings', pad: 1, rev: .45,
      cA: 'f g f em f g am am', mA: 'c6 - - b5 a5 -|b5 - - - d5 -|a5 - - g5 f5 a5|g5 - - - e5 -|f5 - a5 - c6 -|d6 - - b5 g5 -|e6 - d6 c6 b5 a5|a5 - - - - .', eC: 'g c', eM: 'b5 - a5 g5 d5 b4|c5 - - - - .',
      cB: 'dm g c am f em dm e7', mB: 'a5 - f5 - d5 -|g5 - b5 - d6 -|e6 - - - c6 -|a5 - c6 - e6 -|f6 - e6 c6 a5 -|g5 - b5 - e6 -|d6 - a5 - f5 -|e5 - g#5 - b5 -', vol: .72, acc: 'b.1353', drums: ['k...r.', 'k..hr.', 'k...r.', 'k.h.rh'] },
    boss: { bar: 8, step: .197, key: 'd', scale: 'd e f g a bb c c#', lead: 'reed', chords: 'pizz', bass: 'tuba', counter: 'strings', pad: 0, rev: .2, vol: 1.2, hot: 1,
      cA: 'dm dm bb a7 dm gm a7 a7', mA: 'd5 d5 a4 d5 f5 - e5 d5|a5 - g5 f5 e5 - f5 -|bb5 bb5 f5 bb5 d6 - c6 bb5|a5 - g5 - e5 - c#5 -|d5 d5 a4 d5 f5 - a5 -|g5 - bb5 - d6 - bb5 -|a5 g5 e5 c#5 a5 g5 e5 g5|a5 - - - . a4 a4 c#5', eC: 'a7 dm', eM: 'e5 g5 a5 c#6 bb5 a5 g5 e5|d5 . d5 . d5 - . .',
      cB: 'gm dm bb f gm dm bb a7', mB: 'd6 - - bb5 g5 - bb5 -|a5 - - f5 d5 - f5 -|d6 - - bb5 f5 - bb5 -|c6 - - a5 f5 - a5 -|bb5 a5 g5 - d5 - g5 -|f5 e5 d5 - a4 - d5 -|bb4 d5 f5 bb5 d6 - bb5 -|a5 - c#6 - e6 - a5 -', acc: 'bbcbFbcb', drums: ['k.h.s.h.', 'kkh.s.hk', 'k.h.s.h.', 'k.k.stts'] }
    ,
    // Feestwals van Klagendam. Begint met het deuntje van Gloop: laag, laag, HOOG, midden (1 1 5 3)
    dorp: { bar: 6, step: .182, key: 'g', scale: 'g a b c d e f#', lead: 'accordeon', chords: 'pizz', bass: 'tuba', counter: 'reed', pad: 0, rev: .18, full: 1, vol: .95,
      cA: 'g g d7 d7 g c d7 g', mA: 'g4 g4 d5 - b4 -|g4 - b4 - d5 -|f#4 f#4 c5 - a4 -|f#4 - a4 - c5 -|g4 g4 d5 - b4 -|c5 - e5 - g5 -|f#5 e5 d5 - c5 a4|b4 - g4 - . .', eC: 'd7 g', eM: 'f#5 e5 d5 c5 a4 f#4|g4 - d5 g5 . .',
      cB: 'c c g g am am d7 d7', mB: 'e5 - - g5 - e5|c5 - e5 - g5 -|d5 - - b4 - d5|g5 - - - - .|c5 - - e5 - a5|a5 - e5 - c5 -|f#5 - - a5 - f#5|d5 - - c5 a4 -', acc: 'b.c.c.', drums: ['k.r.r.', 'k.h.h.', 'k.r.r.', 'k.w.rr'] },
    // Dezelfde melodie in mineur, op de vlucht
    jacht: { bar: 6, step: .139, key: 'g', scale: 'g a bb c d eb f f#', lead: 'reed', chords: 'pizz', bass: 'tuba', counter: 'strings', pad: 0, rev: .16, full: 1, hot: 1, vol: 1.1,
      cA: 'gm gm d7 d7 gm cm d7 gm', mA: 'g4 g4 d5 - bb4 -|g4 - bb4 - d5 -|f#4 f#4 c5 - a4 -|f#4 - a4 - c5 -|g4 g4 d5 - bb4 -|c5 - eb5 - g5 -|f#5 eb5 d5 - c5 a4|bb4 - g4 - g4 g4', eC: 'd7 gm', eM: 'f#5 eb5 d5 c5 a4 f#4|g4 - g4 g4 g4 .',
      cB: 'cm cm gm gm eb eb d7 d7', mB: 'eb5 - - g5 - eb5|c5 - eb5 - g5 -|d5 - - bb4 - d5|g5 - - - f5 d5|eb5 - - g5 - bb5|bb5 - g5 - eb5 -|f#5 - - a5 - f#5|d5 - - c5 a4 f#4', acc: 'b.cb.c', drums: ['k.hs.h', 'k.hs.k', 'k.hs.h', 'k.ssts'] },
    // Weer dezelfde melodie, nu bij het haardvuur
    einde: { bar: 6, step: .3, key: 'g', scale: 'g a b c d e f#', lead: 'celesta', chords: 'glass', bass: 'bass', counter: 'strings', pad: 1, rev: .4, full: 1, vol: .85,
      cA: 'g em d d7 g c d7 g', mA: 'g4 g4 d5 - b4 -|g4 - b4 - d5 -|f#4 f#4 c5 - a4 -|f#4 - a4 - c5 -|g4 g4 d5 - b4 -|c5 - e5 - g5 -|f#5 - d5 - c5 a4|b4 - g4 - . .', eC: 'd7 g', eM: 'f#5 - d5 c5 a4 -|g4 - - - . .',
      cB: 'c d em em am c d d7', mB: 'e5 - - g5 - e5|d5 - - a4 - d5|b4 - e5 - g5 -|g5 - - - e5 -|c5 - - e5 - a5|g5 - e5 - c5 -|a5 - - f#5 - d5|f#5 - - c5 a4 -', acc: 'b13531', drums: ['......', '....r.', '......', '....rr'] }
  }
  const TRANS = { crypt: 0, fungal: 5, frost: 2, forge: -2, moon: -5 }, SHIFT = { crypt: 0, fungal: -7, frost: 2, forge: -2, moon: 7 } // baasthema en jingles in de toon van het hoofdstuk
  Object.assign(TRANS, { dorp: 0, jacht: 0, einde: 0 }); Object.assign(SHIFT, { dorp: 2, jacht: -7, einde: 2 })
  // elk hoofdstuk een eigen baasstuk: de baasmars in de toon van het hoofdstuk, met het lied van dat hoofdstuk als middendeel
  { const NM = ['c', 'c#', 'd', 'eb', 'e', 'f', 'f#', 'g', 'g#', 'a', 'bb', 'b'], P0 = s => (NN[s[0]] + (s[1] === '#' ? 1 : s[1] === 'b' ? -1 : 0) + 12) % 12, mv = (s, k) => s.replace(/([a-g])([#b]?)(\d)/g, (_, a, c, o) => { const m = P0(a + c) + 12 * +o + k; return NM[(m % 12 + 12) % 12] + Math.floor(m / 12) }), mc = (s, k) => s.split(' ').map(q => { const m = /^([a-g][#b]?)(.*)$/.exec(q); return NM[(P0(m[1]) + k + 12) % 12] + m[2] }).join(' ')
    const wide = m => m.split('|').map(b => { const t = b.split(' '); return t.length === 8 ? b : [t[0], t[1], t[2], t[3], t[4], t[4] === '.' ? '.' : '-', t[5], t[5] === '.' ? '.' : '-'].join(' ') }).join('|')
    const V = { crypt: {}, fungal: { step: .205, sw: .1, chords: 'marimba', drums: ['k.hws.h.', 'kwh.s.hk', 'k.hws.h.', 'k.kwstts'], vol: 1.1 }, frost: { counter: 'choir', chords: 'box', step: .2, rev: .34, drums: ['k.h.s.hh', 'k.h.s.h.', 'k.h.s.hh', 'k.khstts'], vol: 1.05 }, forge: { step: .19, drums: ['k.a.s.a.', 'kka.s.ak', 'k.a.s.a.', 'k.kastts'] }, moon: { lead: 'whistle', chords: 'celesta', counter: 'choir', step: .212, rev: .38, vol: .78 } }
    const B = SONGS.boss; for (const b in V) { const k = TRANS[b], S = SONGS[b]; SONGS['boss_' + b] = { ...B, cA: mc(B.cA, k), mA: mv(B.mA, k), eC: mc(B.eC, k), eM: mv(B.eM, k), cB: S.cA, mB: wide(S.mA), key: S.key, scale: [...new Set([...mc(B.scale, k).split(' '), ...mc(S.scale, 0).split(' ')])].join(' '), ...V[b] } } SONGS.boss = SONGS.boss_crypt }
  const pc = s => NN[s[0]] + (s[1] === '#' ? 1 : s[1] === 'b' && s.length > 1 ? -1 : 0)
  const note = s => { const m = /^([a-g])([#b]?)(\d)$/.exec(s); return NN[m[1]] + (m[2] === '#' ? 1 : m[2] === 'b' ? -1 : 0) + 12 * (+m[3] + 1) }
  const chord = s => { const m = /^([a-g][#b]?)(m?)(7?)$/.exec(s), r = (pc(m[1]) + 12) % 12, t = [r, (r + (m[2] ? 3 : 4)) % 12, (r + 7) % 12]; if (m[3]) t.push((r + 10) % 12); return t }
  const near = (p, c) => { let m = c - ((c - p) % 12 + 12) % 12; if (c - m > 6) m += 12; return m }
  const cache = {}
  // maakt van een stuk een lijst per achtste: [instrument, toon, duur in achtsten, sterkte, laag (0 altijd, 1 nacht), plek links/rechts]
  function compile(name, trans = 0) {
    const key = name + trans; if (cache[key]) return cache[key]
    const S = SONGS[name], B = S.bar, bars = [], sp = s => s.split(' '), ml = s => s.split('|').map(sp)
    const cA = sp(S.cA), mA = ml(S.mA), cE = [...cA.slice(0, 6), ...sp(S.eC)], mE = [...mA.slice(0, 6), ...ml(S.eM)], cB = sp(S.cB), mB = ml(S.mB)
    for (const [c, m, f] of [[cA, mA, 'a'], [cE, mE, 'a2'], [cB, mB, 'b'], [cE, mE, 'a3'], [cA, null, 'rust']]) c.forEach((q, i) => bars.push({ c: chord(q), m: m && m[i], f, i }))
    const steps = Array.from({ length: bars.length * B }, () => []), N = (s, ...a) => { a[1] += trans; steps[s % steps.length].push(a) }
    let ct = 60
    bars.forEach((b, bi) => {
      const o = bi * B, [r, t3, t5] = b.c, bass = near(r, 40), lead = S.lead
      // lied
      if (b.m) for (let i = 0; i < B; i++) { const x = b.m[i]; if (!x || x === '-' || x === '.') continue; let L = 1; while (i + L < B && b.m[i + L] === '-') L++; const m = note(x), v = (i === 0 ? .92 : i % 2 ? .7 : .82)
        N(o + i, lead, m, L, v, 0, .1); if (b.f === 'a3' || b.f === 'b') N(o + i, S.hot ? 'pizz' : lead === 'celesta' ? 'box' : 'celesta', m + (m > 76 ? -12 : 12), L, .3, 1, .35)
        if (S.hot || b.f !== 'a') N(o + i, 'pizz', m - 12, L, .42, 1, -.3) }
      else if (b.i % 2 === 0) { // in elke adempauze: het deuntje van Gloop (1 1 5 3) op zijn eigen borrelstem
        const g = near(r, 62), z = B === 8 ? [[0, 0, 1], [1, 0, 1], [2, 7, 3], [5, (t3 - r + 12) % 12, 1], [6, 0, 2]] : [[0, 0, 1], [1, 0, 1], [2, 7, 2], [4, (t3 - r + 12) % 12, 2]]
        for (const [i, d, L] of z) { N(o + i, 'blub', g + d, L, i ? .5 : .56, 0, 0); if (d === 7) N(o + i, lead, g + d + 12, L, .16, 0, .3) } }
      else if (b.i % 2 === 1) { N(o, lead, near(t5, 74), 2, .34, 0, .3); N(o + 2, lead, near(t3, 79), B - 2, .28, 0, -.3) } // adempauze: een echo
      // begeleiding
      const vo = [near(r, 60), near(t3, 60), near(t5, 60)].sort((a, c) => a - c)
      for (let i = 0; i < B; i++) { const x = S.acc[i]; if (x === 'b') N(o + i, S.bass, S.hot && i % 2 ? bass + 12 : bass, S.hot ? 1 : 2, i ? .6 : .85, 0, 0); else if (x === 'F') N(o + i, S.bass, near(t5, 41), 2, .68, 0, 0); else if (x === 'c') vo.forEach((m, j) => N(o + i, S.chords, m, 1, .34 - j * .03, 0, -.25 + j * .1)); else if (x === '1' || x === '3' || x === '5') N(o + i, S.chords, vo[(x - 1) / 2] + (S.chords === 'celesta' ? 12 : 0), 2, .3, 0, -.3) }
      if (S.pad) vo.forEach((m, j) => N(o, 'choir', m, B, .17, 0, j * .3 - .3))
      // tegenstem: dichtstbijzijnde akkoordtoon, elke maat een andere rol
      let best = 0, bd = 99; for (const p of b.c) { const m = near(p, bi % 8 < 4 ? ct + 1 : ct - 1), d = Math.abs(m - ct) + (m === ct ? 1.5 : 0) + (m < 53 || m > 69 ? 6 : 0); if (d < bd) { bd = d; best = m } } ct = best
      N(o, S.counter, ct, B, b.m ? .3 : .42, 1, -.15)
      if (S.hot) for (let i = 0; i < B; i += 2) N(o + i, 'strings', bass + 12, 1, .22, 1, .2)
      const d = S.drums[bi % 4]; for (let i = 0; i < B; i++) if (d[i] !== '.') N(o + i, d[i], 60 - trans, 1, d[i] === 'k' ? .7 : d[i] === 's' ? .4 : d[i] === 't' ? .6 : .26, 1, d[i] === 'w' ? .3 : d[i] === 'h' || d[i] === 'r' ? -.25 : 0)
    })
    return cache[key] = { steps, bars, S, trans, len: steps.length * S.step }
  }

  // ======== geluidjes: [duur, piek, bouwer, {key: in de toon van de muziek, v: variatie in halve tonen, n: aantal versies, gap: minste tijd ertussen}]
  const bell = (b, t, f, a, d = .7) => { osc(b, t, d, f, f, a, { k: 5 }); osc(b, t, d * .6, f * 2.01, f * 2.01, a * .4, { k: 6 }); osc(b, t, d * .3, f * 5.2, f * 5.2, a * .2, { k: 6 }) }
  const arp = (b, ms, t, st, a, d) => ms.forEach((m, i) => bell(b, t + i * st, hz(m), a, d))
  const crunch = (b, t, m, s) => { for (let i = 0; i < m; i++) nz(b, t + i * .017 + H.hash(i + s) * .012, .03, 1200 + H.hash(i * 3 + s) * 2600, 700, .7, { q: 2, seed: i * 31 + s + 1 }) }
  const FX = {
    ui: [.07, .3, b => { osc(b, 0, .06, 660, 880, .8, { w: 1, k: 6 }); nz(b, 0, .012, 3000, 2000, .3) }, { v: .5 }],
    hover: [.04, .12, b => osc(b, 0, .035, 900, 980, .8, { k: 5 }), { v: .5, gap: .05 }],
    nope: [.24, .4, b => { osc(b, 0, .1, 196, 185, .8, { w: 2, k: 3 }); osc(b, .11, .13, 156, 140, .8, { w: 2, k: 3 }) }],
    place: [.3, .65, b => { osc(b, 0, .14, 190, 80, 1, { k: 5 }); nz(b, 0, .06, 1500, 500, .7); osc(b, .05, .1, 620, 600, .3, { w: 1, k: 7 }); nz(b, .07, .12, 3400, 2000, .15) }, { v: 1 }],
    upgrade: [.95, .55, b => { arp(b, [74, 77, 81, 86], 0, .075, .6, .5); nz(b, 0, .4, 3000, 8000, .12, { k: 2, atk: .1 }) }, { key: 1 }],
    sell: [.4, .45, b => { nz(b, 0, .12, 900, 400, .6); bell(b, .08, 1720, .4, .25); bell(b, .14, 2110, .4, .25) }, { v: 1 }],
    // vallen
    spikes: [.32, .6, b => { for (let i = 0; i < 3; i++) { osc(b, i * .02, .22, 2300 + i * 610, 2200 + i * 600, .3, { k: 7 }) } nz(b, 0, .07, 2500, 6500, 1, { q: 1.5 }); osc(b, 0, .06, 300, 150, .6) }, { v: 2 }],
    spring: [.5, .6, b => { osc(b, 0, .42, 170, 520, .8, { w: 1, k: 3, vib: .13, vr: 19 }); osc(b, 0, .3, 340, 1040, .25, { k: 4, vib: .13, vr: 19 }); nz(b, 0, .03, 1600, 700, .5) }, { v: 2 }],
    glue: [.42, .6, b => { for (let i = 0; i < 4; i++) { const t = i * .075, f = 180 + H.hash(i + 3) * 160; osc(b, t, .09, f, f * 2.1, .7, { k: 3, atk: .015 }) } nz(b, 0, .3, 500, 220, .7, { m: 'lp', q: 2, k: 4 }) }, { v: 2 }],
    fire: [.65, .6, b => { nz(b, 0, .6, 350, 1300, 1, { q: .6, atk: .05, k: 4 }); nz(b, .02, .5, 2400, 900, .35, { k: 4, atk: .04 }); crunch(b, .15, 5, 9) }, { v: 1.5 }],
    frost: [.7, .5, b => { nz(b, 0, .35, 7000, 2500, .5, { m: 'hp', k: 5 }); for (let i = 0; i < 6; i++) bell(b, i * .035, 1900 * Math.pow(1.19, i) * (1 + H.hash(i) * .04), .3, .35) }, { v: 1.5 }],
    axe: [.5, .75, b => { nz(b, 0, .2, 350, 1500, .8, { q: 1.6, atk: .09, k: 2 }); osc(b, .15, .2, 150, 55, 1.1, { k: 4 }); nz(b, .15, .05, 2200, 900, .9); osc(b, .15, .3, 1240, 1220, .25, { k: 6 }); osc(b, .15, .22, 1985, 1960, .16, { k: 6 }) }, { v: 1.5 }],
    mimic: [.4, .7, b => { osc(b, 0, .09, 240, 420, .4, { w: 3, k: 2, atk: .03 }); nz(b, .1, .05, 1100, 500, 1, { q: 1.2 }); osc(b, .1, .1, 260, 100, 1, { k: 5 }); nz(b, .2, .04, 1300, 600, .7, { q: 1.2 }); osc(b, .2, .08, 230, 110, .7) }, { v: 2 }],
    tesla: [.42, .5, b => { nz(b, 0, .36, 5200, 1700, 1, { q: 1.2, gr: 61, k: 4 }); osc(b, 0, .3, 116, 98, .7, { w: 2, k: 3 }); nz(b, 0, .02, 4000, 3000, 1) }, { v: 2 }],
    portal: [.75, .5, b => { osc(b, 0, .7, 220, 880, .6, { k: 2.4, atk: .06, vib: .05, vr: 13 }); osc(b, .05, .6, 331, 1322, .35, { k: 2.4, atk: .06, vib: .05, vr: 11 }); nz(b, 0, .6, 600, 3800, .35, { q: 3, atk: .1, k: 3 }) }, { v: 1.5 }],
    magnet: [.5, .55, b => { osc(b, 0, .4, 92, 138, .8, { w: 2, k: 1.5, atk: .05, vib: .04, vr: 25 }); osc(b, .3, .19, 1510, 1490, .45, { k: 6 }); osc(b, .3, .16, 2290, 2260, .3, { k: 6 }); nz(b, .3, .03, 3000, 2000, .6) }, { v: 1.5 }],
    // klappen en helden
    hit: [.12, .45, b => { nz(b, 0, .06, 1700, 600, 1); osc(b, 0, .09, 260, 110, .8, { k: 5 }) }, { v: 3, gap: .05 }],
    crit: [.35, .7, b => { nz(b, 0, .09, 2600, 700, 1); osc(b, 0, .18, 230, 60, 1.1, { k: 4 }); bell(b, .01, 1320, .3, .3) }, { v: 2 }],
    yelp: [.24, .42, b => vox(b, 0, .22, 480, 300, 1, 750, 1500, { d1: -250 }), { v: 5, gap: .1 }],
    death: [.4, .5, b => { nz(b, 0, .25, 1200, 300, .9, { atk: .01, k: 4 }); osc(b, 0, .16, 420, 130, .7, { w: 1, k: 3 }); osc(b, .1, .2, 700, 1300, .2, { k: 4, atk: .03 }) }, { v: 2, gap: .06 }],
    ghost: [1, .3, b => osc(b, 0, .95, 520, 780, 1, { k: 1.8, atk: .2, vib: .05, vr: 6 }), { v: 2 }],
    dodge: [.2, .35, b => nz(b, 0, .19, 700, 3200, 1, { q: 2, atk: .06, k: 3 }), { v: 2 }],
    step: [.06, .2, b => { nz(b, 0, .04, 700, 380, 1, { k: 5 }); osc(b, 0, .05, 140, 90, .5) }, { v: 3, gap: .07, n: 1 }],
    land: [.18, .4, b => { osc(b, 0, .13, 150, 62, 1, { k: 4 }); nz(b, 0, .09, 800, 300, .5) }, { v: 2, gap: .06 }],
    spawn: [.75, .3, b => { for (let i = 0; i < 9; i++) osc(b, i * .055 + H.hash(i) * .02, .05, 300 + i * 17, 330 + i * 17, .5, { w: 3, k: 3 }); nz(b, .5, .2, 500, 200, .7) }, { v: 2, gap: .5 }],
    steal: [.5, .5, b => { bell(b, 0, 1568, .5, .3); bell(b, .07, 1318, .5, .3); bell(b, .14, 1046, .5, .35); nz(b, 0, .2, 4000, 6000, .2) }],
    escape: [.6, .45, b => { osc(b, 0, .2, 392, 370, .7, { w: 1, k: 2, vib: .03 }); osc(b, .2, .36, 311, 262, .7, { w: 1, k: 2.5, vib: .04 }) }],
    heal: [.5, .3, b => arp(b, [81, 86], 0, .07, .5, .4), { key: 1, gap: .15 }], photo: [.4, .45, b => { nz(b, 0, .03, 3200, 1800, 1); nz(b, .07, .05, 2200, 1200, .8); osc(b, .08, .3, 2400, 5200, .1, { k: 2 }) }, { v: 1 }],
    armor: [.6, .55, b => { for (let i = 0; i < 4; i++) for (const f of [980, 1630, 2710]) osc(b, i * i * .035, .22, f * (1 + i * .07), f * (1 + i * .07), .3, { k: 6 }); nz(b, 0, .04, 2500, 1500, .6) }, { v: 1.5 }],
    // munten, hoeden
    coin: [.3, .4, b => { osc(b, 0, .28, 1174.7, 1174.7, .7, { k: 6 }); osc(b, 0, .2, 2960, 2960, .35, { k: 7 }); osc(b, 0, .1, 4870, 4870, .2, { k: 7 }) }, { key: 1, gap: .035 }],
    clink: [.1, .2, b => { osc(b, 0, .09, 2450, 2440, .7, { k: 6 }); osc(b, 0, .05, 4120, 4100, .4, { k: 6 }) }, { v: 3, gap: .04 }],
    hat: [.22, .55, b => { osc(b, 0, .12, 300, 900, 1, { k: 4, atk: .004 }); nz(b, 0, .02, 1500, 800, .5); nz(b, .03, .17, 1200, 3200, .18, { k: 3, q: 2 }) }, { v: 2 }],
    hatland: [.4, .5, b => { osc(b, 0, .12, 520, 240, 1, { k: 4 }); nz(b, 0, .05, 700, 400, .6); bell(b, .05, 1174.7, .25, .3) }, { key: 1 }],
    // Gloop
    bite: [.5, .8, b => { nz(b, 0, .05, 1500, 500, 1, { q: 1.4 }); osc(b, 0, .12, 330, 85, 1.1, { k: 4 }); crunch(b, .07, 5, 2); nz(b, .16, .05, 1000, 400, .9, { q: 1.4 }); osc(b, .16, .12, 250, 75, .9, { k: 4 }); osc(b, .3, .15, 210, 420, .4, { k: 3, atk: .02 }) }, { v: 1.5 }],
    burp: [.55, .6, b => { const n = b.length; let ph = 0; for (let i = 0; i < n; i++) { const u = i / n, f = 92 - 34 * u + 9 * Math.sin(u * 41); ph += f / SR; const p = ph % 1, g = Math.exp(-p * 7) * Math.sin(TAU * p * (4.6 - u * 1.6)) + .4 * Math.exp(-p * 9) * Math.sin(TAU * p * 9.5); b[i] += g * Math.min(1, u * 12) * Math.pow(1 - u, .7) } }, { v: 2, gap: 1 }],
    miss: [.16, .4, b => { nz(b, 0, .05, 1200, 500, .8); osc(b, 0, .1, 280, 120, .8) }, { v: 2 }],
    spit: [.3, .6, b => { nz(b, 0, .09, 900, 2600, 1, { q: 1.5 }); osc(b, .02, .22, 520, 160, .6, { k: 4, vib: .06, vr: 30 }) }, { v: 2 }],
    splat: [.3, .55, b => { nz(b, 0, .13, 1400, 350, 1, { q: 1, m: 'lp' }); for (let i = 0; i < 3; i++) osc(b, .06 + i * .06, .06, 300 + i * 90, 700 + i * 90, .4, { k: 3 }) }, { v: 2 }],
    slam: [.9, .9, b => { osc(b, 0, .55, 130, 34, 1.3, { k: 4 }); nz(b, 0, .3, 700, 120, 1, { m: 'lp', k: 5 }); nz(b, .1, .6, 400, 180, .5, { k: 4 }); for (let i = 0; i < 4; i++) nz(b, .25 + i * .11, .04, 1500, 900, .22) }],
    // momenten
    night: [2.6, .5, b => { for (const [f, a, d] of [[146.8, .8, 2.5], [293.7, .5, 1.8], [349.2, .3, 1.3], [587.3, .22, .9], [831, .1, .5]]) osc(b, 0, d, f, f * .999, a, { k: 4, atk: .004 }); nz(b, 0, .03, 900, 500, .3); vox(b, 1.1, .28, 330, 345, .3, 420, 800, { vib: .01 }); vox(b, 1.5, .55, 330, 290, .3, 420, 800, { vib: .02 }) }, { key: 1 }],
    star1: [.6, .5, b => arp(b, [74, 81], 0, .06, .7, .5), { key: 1 }], star2: [.6, .5, b => arp(b, [77, 84], 0, .06, .7, .5), { key: 1 }], star3: [.95, .55, b => arp(b, [81, 86, 89, 93], 0, .06, .6, .7), { key: 1 }],
    win: [2.2, .65, b => { const m = [62, 65, 69, 74, 69, 74, 77]; m.forEach((n, i) => { const t = i * .13; osc(b, t, i > 5 ? 1.2 : .3, hz(n), hz(n), .5, { w: 2, k: 3, atk: .01 }); bell(b, t, hz(n + 12), .4, .6) }); for (const n of [62, 65, 69, 74]) osc(b, .78, 1.3, hz(n), hz(n), .28, { w: 1, k: 3, atk: .02 }); nz(b, .78, .5, 6000, 7000, .2, { m: 'hp' }) }, { key: 1, gap: 1.5 }],
    lose: [2.2, .55, b => { [[69, 0], [68, .28], [67, .56], [65, .84]].forEach(([n, t], i) => { osc(b, t, i > 2 ? 1.2 : .27, hz(n), hz(n) * (i > 2 ? .985 : 1), .6, { w: 3, k: 2, atk: .02, vib: .012, vr: 5 }); osc(b, t, i > 2 ? 1.2 : .27, hz(n - 12), hz(n - 12), .4, { w: 1, k: 2, atk: .02 }) }) }, { key: 1, gap: 1.5 }],
    boss: [2.2, .8, b => { for (const n of [38, 45, 50, 53]) osc(b, 0, 1.7, hz(n), hz(n), .45, { w: 3, k: 2.2, atk: .04 }); osc(b, 0, .5, 90, 38, 1, { k: 3 }); osc(b, .55, .5, 90, 38, .9, { k: 3 }); nz(b, 0, 1, 300, 150, .5, { m: 'lp', k: 3 }); for (const n of [56, 57]) osc(b, .55, 1.3, hz(n), hz(n), n === 57 ? .3 : 0, { w: 3, k: 2.5, atk: .05 }) }, { key: 1 }],
    bossdeath: [2.4, .9, b => { osc(b, 0, 1, 150, 28, 1.3, { k: 4 }); nz(b, 0, 1.4, 2200, 120, 1, { m: 'lp', k: 5 }); for (let i = 0; i < 4; i++) nz(b, .2 + i * .15, .25, 900 - i * 120, 200, .6, { k: 5, seed: i + 3 }); arp(b, [74, 77, 81, 86, 89, 93], .7, .07, .3, .7) }, { key: 1 }],
    combo: [.6, .5, b => { bell(b, 0, hz(74), .6, .4); bell(b, .07, hz(81), .6, .5); nz(b, 0, .1, 2000, 6000, .3) }, { key: 1 }],
    quest: [.9, .5, b => arp(b, [69, 74, 77, 81], 0, .09, .6, .5), { key: 1 }], skill: [.9, .5, b => { arp(b, [62, 69, 74, 81], 0, .06, .5, .6); nz(b, 0, .5, 1500, 6500, .15, { atk: .2, k: 2 }) }, { key: 1 }],
    relic: [1.6, .5, b => { arp(b, [74, 81, 77, 86, 81, 89], 0, .08, .45, .9); for (const n of [62, 69]) osc(b, 0, 1.4, hz(n), hz(n), .25, { k: 2.4, atk: .15 }) }, { key: 1 }], unlock: [1.1, .55, b => { nz(b, 0, .04, 2500, 1500, .8); nz(b, .1, .04, 1800, 1200, .8); arp(b, [74, 77, 81], .18, .08, .6, .7) }, { key: 1 }],
    route: [.4, .55, b => { for (let i = 0; i < 4; i++) nz(b, i * .045, .025, 1900, 1200, .5, { q: 2, seed: i + 1 }); osc(b, .19, .16, 170, 80, 1, { k: 4 }); nz(b, .19, .05, 1200, 600, .7) }, { v: 1 }],
    pop: [.5, .45, b => { nz(b, 0, .05, 1200, 500, 1); osc(b, 0, .12, 220, 80, .8); for (let i = 0; i < 9; i++) nz(b, .1 + H.hash(i + 5) * .3, .015, 4500, 4000, .3, { seed: i + 1 }) }, { v: 3 }],
    spore: [.8, .5, b => { nz(b, 0, .7, 380, 900, 1, { atk: .12, k: 3 }); osc(b, .05, .5, 300, 180, .3, { k: 2, atk: .1, vib: .06, vr: 7 }) }], lava: [1.5, .6, b => { nz(b, 0, 1.4, 160, 420, 1.2, { m: 'lp', atk: .25, k: 2.4, q: 1.4 }); osc(b, 0, 1.2, 52, 74, .8, { k: 2, atk: .2, vib: .05 }); crunch(b, .4, 12, 4) }], ice: [.9, .5, b => { nz(b, 0, .1, 3500, 1500, .8); for (let i = 0; i < 8; i++) osc(b, i * .06, .3, 2600 - i * 170, 2500 - i * 170, .28, { k: 6 }) }], moon: [1.8, .45, b => { osc(b, 0, 1.7, 440, 659.3, .5, { k: 1.8, atk: .3, vib: .02 }); osc(b, .1, 1.6, 659.3, 440, .35, { k: 1.8, atk: .3, vib: .02 }) }, { key: 1 }], warn: [.5, .5, b => { osc(b, 0, .16, 587.3, 587.3, .7, { w: 1, k: 3 }); osc(b, .2, .24, 587.3, 587.3, .7, { w: 1, k: 3 }) }, { key: 1, gap: .8 }]
    ,
    // ---- versie 2: Gloop loopt. n = aantal versies, i = welke
    blub: [.42, .5, (b, i) => { const [f, up, two] = [[150, 1.7, 0], [128, 2.1, 0], [170, .62, 0], [140, 1.45, 1], [118, 1.25, 1]][i]; const bl = (t, d, f0, u) => { osc(b, t, d, f0, f0 * u, .9, { k: 2.4, atk: .02 }); vox(b, t, d, f0, f0 * u, .32, 380, 820, { d1: u > 1 ? 260 : -120, vib: .01 }); osc(b, t + d * .8, .05, f0 * u * 2, f0 * u * 3.4, .3, { k: 3, atk: .006 }) }; if (two) { bl(0, .13, f, 1.15); bl(.17, .2, f * 1.12, up) } else bl(0, .27, f, up); nz(b, 0, .05, 500, 300, .25, { m: 'lp' }) }, { v: 1.2, n: 5, gap: .12 }],
    slijm: [.15, .3, (b, i) => { osc(b, 0, .09, 150 + i * 22, 300 + i * 30, .8, { k: 3, atk: .012 }); nz(b, 0, .07, 700, 330, .6, { m: 'lp', q: 1.4 }); osc(b, .06, .05, 420 + i * 60, 720 + i * 60, .22, { k: 3, atk: .008 }) }, { v: 1.5, n: 4, gap: .08 }],
    druip: [.42, .5, b => { osc(b, 0, .24, 380, 95, .9, { k: 2, atk: .012, vib: .03, vr: 17 }); nz(b, 0, .2, 900, 260, .6, { m: 'lp', q: 2, k: 3 }); for (let i = 0; i < 4; i++) osc(b, .16 + i * .045, .06, 210 - i * 22, 420 - i * 40, .4, { k: 3, atk: .01 }) }, { v: 1.5 }],
    drup: [.36, .5, b => { osc(b, 0, .16, 105, 330, .9, { k: 2.5, atk: .012 }); nz(b, .07, .12, 1100, 320, .7, { m: 'lp' }); osc(b, .16, .1, 380, 800, .3, { k: 3, atk: .01 }); osc(b, .23, .08, 500, 950, .2, { k: 3, atk: .01 }) }, { v: 1.5 }],
    hoedop: [.4, .45, b => { osc(b, 0, .07, 320, 760, .8, { k: 3, atk: .004 }); bell(b, .04, hz(74), .4, .26); bell(b, .11, hz(81), .5, .28) }, { key: 1 }],
    hoedterug: [.24, .42, b => { osc(b, 0, .1, 240, 640, .9, { k: 3, atk: .005 }); nz(b, .05, .12, 900, 400, .4, { m: 'lp' }); osc(b, .1, .1, 520, 380, .4, { k: 4 }) }, { v: 1.5 }],
    haal: [.4, .3, b => { nz(b, 0, .36, 500, 1500, .6, { q: 2, atk: .22, k: 1 }); osc(b, .05, .3, 240, 520, .4, { w: 1, k: .8, atk: .16 }); osc(b, .27, .11, 1560, 1560, .3, { k: 5 }) }, { v: 1.5, gap: .15 }],
    zwiep: [.24, .42, b => nz(b, 0, .22, 420, 1900, 1, { q: 1.5, atk: .07, k: 3 }), { v: 2, gap: .06 }],
    baaszwiep: [.42, .7, b => { nz(b, 0, .28, 240, 1000, 1, { q: 1.3, atk: .12, k: 2 }); osc(b, .2, .2, 110, 42, 1, { k: 4 }); nz(b, .2, .1, 900, 300, .6, { m: 'lp' }) }, { v: 1.5 }],
    au: [.62, .7, b => { nz(b, 0, .05, 1500, 600, .9); osc(b, 0, .13, 260, 80, 1, { k: 4 }); vox(b, .05, .3, 250, 165, .5, 640, 1050, { d1: -260, vib: .04, vr: 13 }); osc(b, .1, .48, 175, 130, .5, { k: 3, atk: .02, vib: .16, vr: 14 }) }, { v: 1.5 }],
    pijl: [.32, .45, b => { pluck(b, 0, .28, 196, .9, { t60: .22, br: .5 }); nz(b, .01, .17, 2600, 1100, .5, { q: 2, k: 3, atk: .015 }) }, { v: 2 }],
    bal: [.42, .55, b => { osc(b, 0, .2, 190, 70, 1, { k: 4 }); nz(b, 0, .36, 420, 1200, .7, { q: .8, atk: .03, k: 3.5 }) }, { v: 1.5 }],
    baaspasop: [.85, .5, b => { for (const f of [98, 146.8]) osc(b, 0, .8, f * .94, f, .5, { w: 3, k: 1, atk: .28, vib: .02, vr: 9 }); nz(b, 0, .75, 260, 900, .35, { q: 1.6, atk: .5, k: .6 }); osc(b, .6, .2, 587, 587, .22, { w: 1, k: 3, atk: .02 }) }, { gap: .3 }],
    baasklap: [.95, .9, b => { osc(b, 0, .5, 125, 32, 1.3, { k: 4 }); nz(b, 0, .26, 1300, 180, 1, { m: 'lp', k: 5 }); for (let i = 0; i < 5; i++) nz(b, .16 + i * .09, .06, 900 - i * 90, 420, .28, { seed: i + 9 }) }, { v: 2, gap: .11 }],
    baasopen: [.8, .5, b => { osc(b, 0, .3, 700, 330, .5, { w: 1, k: 2, atk: .02, vib: .05, vr: 9 }); bell(b, .18, hz(74), .5, .5); bell(b, .28, hz(81), .6, .5) }, { key: 1 }],
    klaar: [.34, .28, b => { osc(b, 0, .05, 310, 420, .5, { k: 4 }); bell(b, .02, hz(69), .5, .3) }, { key: 1, gap: .15 }],
    gloop: [1.5, .55, b => { const m = [62, 62, 69, 65], t = [0, .16, .32, .66]; m.forEach((n, i) => { osc(b, t[i], i === 2 ? .3 : .16, hz(n) * .72, hz(n), .5, { k: 1.6, atk: .012 }); bell(b, t[i] + .03, hz(n + 12), .35, .5) }); bell(b, .92, hz(74), .4, .55); osc(b, .92, .2, hz(62) * .7, hz(62), .5, { k: 2, atk: .012 }) }, { key: 1, gap: 1 }], // het deuntje van Gloop, los
    // ---- het dorp
    gil: [.72, .5, (b, i) => {
      if (i === 0) vox(b, 0, .62, 430, 560, .9, 720, 1500, { vib: .07, vr: 8.5, d1: 120 }) // Truus: trilt
      else if (i === 1) { vox(b, 0, .16, 175, 240, 1, 620, 1100); vox(b, .15, .5, 250, 150, 1, 760, 1180, { vib: .05, vr: 6, d1: -300 }) } // Harm: WAAH naar beneden
      else if (i === 2) { vox(b, 0, .13, 260, 270, .9, 520, 900); vox(b, .14, .13, 520, 500, .7, 620, 1300); vox(b, .28, .12, 260, 250, .9, 520, 900); vox(b, .41, .24, 540, 470, .7, 620, 1300, { vib: .04 }) } // Ben: slaat over
      else { vox(b, 0, .1, 330, 420, .8, 420, 800); vox(b, .1, .55, 420, 210, .9, 450, 850, { vib: .03, vr: 11, d1: -80 }) } // Bas: oe-oe-oeh
    }, { v: 1.5, n: 4, gap: .12 }],
    brul: [1.05, .8, b => { const n = b.length; let ph = 0; for (let i = 0; i < n; i++) { const u = i / n, t = i / SR, f = (u < .16 ? 78 + u * 260 : 122 - (u - .16) * 72) * (1 + .03 * Math.sin(TAU * 23 * t)); ph += f / SR; ph -= ph | 0; const e = Math.min(1, u * 14) * Math.pow(1 - u, .7), o = .6 + .4 * Math.sin(TAU * 27 * t); b[i] += .8 * e * o * (Math.exp(-ph * 5) * Math.sin(TAU * ph * (3.4 + 2 * Math.sin(Math.PI * u))) + .5 * Math.sin(TAU * ph)) } nz(b, 0, .8, 380, 240, .5, { m: 'lp', atk: .08, k: 3 }); for (let i = 0; i < 4; i++) osc(b, .7 + i * .06, .07, 190 + i * 45, 380 + i * 60, .3, { k: 3, atk: .012 }) }, { v: 1 }],
    plof: [.32, .55, b => { osc(b, 0, .14, 210, 68, 1, { k: 4 }); nz(b, 0, .24, 800, 260, .7, { m: 'lp', atk: .008, k: 4 }) }, { v: 2, gap: .05 }],
    taart: [.6, .6, b => { nz(b, 0, .16, 1000, 260, 1, { m: 'lp', q: 1.2 }); osc(b, 0, .1, 230, 90, .8, { k: 4 }); for (let i = 0; i < 4; i++) osc(b, .1 + i * .075, .07, 260 - i * 20, 520 - i * 40, .35, { k: 3, atk: .012 }); osc(b, .05, .4, 1244, 1238, .16, { k: 5 }); osc(b, .05, .3, 1990, 1985, .08, { k: 6 }) }, { v: 1.5 }],
    tomaat: [.26, .5, b => { nz(b, 0, .1, 1700, 420, 1, { m: 'lp' }); osc(b, 0, .07, 340, 140, .7, { k: 4 }); osc(b, .08, .07, 480, 820, .3, { k: 3, atk: .01 }) }, { v: 2.5, gap: .05 }],
    deur: [.95, .55, b => { for (let i = 0; i < 15; i++) { const u = i / 15; osc(b, .02 + u * .5 + H.hash(i) * .012, .05, 210 + 90 * Math.sin(u * 5), 190 + 90 * Math.sin(u * 5), .32, { w: 3, k: 3, atk: .004 }) } osc(b, .62, .26, 118, 48, 1.1, { k: 4 }); nz(b, .62, .14, 700, 220, .8, { m: 'lp' }); nz(b, .7, .05, 1500, 900, .22) }],
    fakkel: [.75, .5, b => { nz(b, 0, .09, 1500, 900, .5); nz(b, .05, .6, 260, 900, 1, { q: .7, atk: .09, k: 3.4 }); crunch(b, .3, 5, 21) }, { v: 1.5 }],
    keuze: [.55, .4, b => { bell(b, 0, hz(62), .5, .4); bell(b, .09, hz(69), .55, .45) }, { key: 1 }],
    kaart: [2.4, .6, b => { nz(b, 0, .3, 900, 2600, .3, { q: 1.4, atk: .1, k: 3 }); osc(b, .24, .9, 74, 70, 1, { k: 4 }); nz(b, .24, .08, 500, 260, .5, { m: 'lp' }); [62, 62, 69, 65].forEach((n, i) => { const t = [.4, .62, .84, 1.28][i]; bell(b, t, hz(n), .5, .9); bell(b, t, hz(n + 12), .22, .7) }); for (const n of [38, 45, 50]) osc(b, .24, 2, hz(n), hz(n), .16, { w: 1, k: 2.5, atk: .1 }) }, { key: 1, gap: 1 }],
    praat_hoog: [.085, .3, (b, i) => vox(b, 0, .08, 345, 330, 1, KLK[i][0], KLK[i][1], { vib: 0 }), { v: 1.6, n: 6, gap: .035 }],
    praat_laag: [.1, .36, (b, i) => vox(b, 0, .095, 128, 118, 1, KLK[i][0] * .84, KLK[i][1] * .84, { vib: 0 }), { v: 1.3, n: 6, gap: .035 }],
    praat_robot: [.085, .28, (b, i) => { osc(b, 0, .08, 165, 165, .55, { w: 2, k: 1, atk: .004 }); vox(b, 0, .08, 165, 165, .7, KLK[i][0], KLK[i][1], { vib: 0 }); osc(b, 0, .05, 990 + i * 60, 990 + i * 60, .1, { k: 3 }) }, { v: 0, n: 6, gap: .035 }],
    menigte: [2.6, .3, b => { nz(b, 0, 2.9, 420, 430, .5, { q: .7, k: 0, atk: .001 }); nz(b, 0, 2.9, 1100, 1080, .12, { q: 1, k: 0, atk: .001, seed: 5 }); for (let i = 0; i < 13; i++) { const t = H.hash(i * 3) * 2.6, f = 110 + H.hash(i * 7) * 170, d = .1 + H.hash(i) * .13, q = KLK[i % 6]; vox(b, t, d, f, f * (.85 + H.hash(i + 40) * .35), .34, q[0], q[1], { vib: 0 }) } }, { loop: .3, gap: .5 }],
    knetter: [2.6, .22, b => { nz(b, 0, 2.9, 210, 220, .5, { m: 'lp', k: 0, atk: .001 }); for (let i = 0; i < 26; i++) nz(b, H.hash(i * 5) * 2.8, .02, 1000 + H.hash(i) * 1800, 800, .25 + H.hash(i + 9) * .5, { seed: i + 2, q: 1.5 }) }, { loop: .3, gap: .5 }]
  }
  const KLK = [[800, 1250], [500, 1850], [330, 2150], [480, 850], [350, 720], [290, 1050]] // a e i o u m
  const klank = c => { const q = 'aeioum'.indexOf(c = String(c).toLowerCase()); return q >= 0 ? q : /[a-z0-9]/.test(c) ? c.charCodeAt(0) * 7 % 6 : -1 }
  const ALIAS = { start: 'skill', page: 'dodge', lever: 'route', ready: 'quest', wearhat: 'hatland', music: 'ui', toggle: 'ui', pause: 'ui', achieve: 'star3', click: 'ui', button: 'ui', tick: 'hover', error: 'nope', deny: 'nope', buy: 'sell', chomp: 'bite', levelup: 'upgrade', star: 'star1', ember: 'fire', select: 'ui', open: 'ui', close: 'ui', drag: 'hover', drop: 'place', bossDeath: 'bossdeath', bossSpawn: 'boss', heroDeath: 'death', gold: 'coin', combine: 'combo', reward: 'relic', nightStart: 'night' }

  // ======== motor: werkt op een echte en op een offline AudioContext
  function engine(ac) {
    const G = v => { const g = ac.createGain(); g.gain.value = v; return g }, bufs = {}, E = { ac, vol: 1, keep: 0 }
    const out = G(1), comp = ac.createDynamicsCompressor(), post = G(.62), clip = ac.createWaveShaper(); comp.threshold.value = -11; comp.knee.value = 6; comp.ratio.value = 14; comp.attack.value = .003; comp.release.value = .16
    const cv = new Float32Array(2049); for (let i = 0; i < 2049; i++) { const x = (i / 1024 - 1) * 1.0, a = Math.abs(x); cv[i] = Math.sign(x) * (a < .7 ? a : .7 + .17 * Math.tanh((a - .7) / .17)) } clip.curve = cv
    out.connect(comp); comp.connect(post); post.connect(clip); clip.connect(ac.destination)
    const mus = E.mus = G(.5), sfx = E.sfxG = G(.7), duck = E.duck = G(1), rev = ac.createConvolver(), rg = G(.9); mus.connect(duck); duck.connect(out); sfx.connect(out)
    const L = 1.7, ir = ac.createBuffer(2, L * SR, SR); for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c), r = H.rng(11 + c * 5); let y = 0; for (let i = 0; i < d.length; i++) { const t = i / SR, k = .5 - .42 * Math.min(1, t / .9); y += (r() * 2 - 1 - y) * k; d[i] = t < .012 ? 0 : y * Math.exp(-t * 4.2) * Math.min(1, (t - .012) * 60) } } rev.buffer = ir; rev.connect(rg)
    const revM = G(1), revS = G(1); rg.connect(out); revM.connect(rev); revS.connect(rev); E.revM = revM; E.revS = revS
    const toBuf = (a, sr) => { const b = ac.createBuffer(1, a.length, sr); b.copyToChannel(a, 0); return b }
    E.inst = (n, m) => { const I = INST[n], r = I ? Math.round(m / 4) * 4 : 60, k = n + r; if (bufs[k]) return [bufs[k], r]; let a; if (I) { a = mkb(I.d, I.sr || SR); a = I.mk(hz(r), a) || a; norm(a, I.p) } else { a = mkb(.32); DR[n](a); norm(a, .8) } bufs[k] = toBuf(a, I?.sr || SR); return [bufs[k], r] }
    E.snd = (n, i = 0) => bufs['_' + n + i] ||= (() => {
      const [d, p, f, c] = FX[n], x = c?.loop || 0, a = mkb(d + x); f(a, i); norm(a, p); if (!x) return toBuf(a, SR)
      const m = a.length - (x * SR | 0), k = a.length - m, l = a.slice(0, m); for (let j = 0; j < k; j++) { const u = j / k; l[j] = a[j] * Math.sqrt(u) + a[m + j] * Math.sqrt(1 - u) } return toBuf(l, SR) // lus: het staartje loopt over in het begin
    })()
    E.loop = n => { const s = ac.createBufferSource(), g = G(0); s.buffer = E.snd(n); s.loop = true; s.connect(g); g.connect(sfx); s.start(); return { g: g.gain, stop: t => { g.gain.cancelScheduledValues(t); g.gain.setTargetAtTime(0, t, .15); s.stop(t + 1); s.onended = () => g.disconnect() } } }
    let live = 0
    E.note = (deck, t, [n, m, L, v, lay, pan], step) => {
      const [b, r] = E.inst(n, m), s = ac.createBufferSource(), g = ac.createGain(); s.buffer = b; s.playbackRate.value = INST[n] ? Math.pow(2, (m - r) / 12) : 1; g.gain.value = v; s.connect(g)
      let end = t + b.duration / s.playbackRate.value; if (INST[n]?.s) { const o = t + L * step * .94; if (o + .5 < end) { g.gain.setValueAtTime(v, o); g.gain.setTargetAtTime(0, o, .07); end = o + .45 } }
      const P = deck.pans[lay][pan > .2 ? 2 : pan < -.2 ? 0 : 1]; g.connect(P); s.start(t); s.stop(end); live++; s.onended = () => { live--; s.disconnect(); g.disconnect() }
    }
    E.live = () => live
    // een speler per stuk: twee lagen, elk links, midden, rechts
    E.deck = (name, trans, lvl, night, t) => {
      const song = compile(name, trans); night = night || !!song.S.full; const D = { song, name, gain: G(lvl), lay: [G(1), G(night ? 1 : 0)], pans: [[], []], i: 0, next: t, night, dead: 0, step: song.S.step, tick: 0 }
      const send = G(song.S.rev), trim = G(song.S.vol || 1); D.gain.connect(trim); trim.connect(mus); D.gain.connect(send); send.connect(revMs()); D.send = send; D.trim = trim
      D.lay.forEach((l, k) => { l.connect(D.gain); for (const p of [-.45, 0, .45]) { const q = ac.createStereoPanner(); q.pan.value = p; q.connect(l); D.pans[k].push(q) } }); return D
    }
    const revMs = () => mus2 // galm van de muziek volgt de muziekknop
    const mus2 = E.mus2 = G(.5); mus2.connect(revM)
    E.run = (D, until) => { const S = D.song.S; while (D.next < until) { const st = D.song.steps[D.i], sw = S.sw && D.i % 2 ? S.sw * D.step : 0; for (let k = 0; k < st.length; k++) { const n = st[k]; if (n[4] && !D.night) continue; const j = (H.hash(D.i * 13 + k) - .5) * .008; E.note(D, Math.max(ac.currentTime, D.next + sw + j + .004), n, D.step) } D.i = (D.i + 1) % D.song.steps.length; D.next += D.step } }
    E.setNight = (D, on, t) => { if (D.night === on) return; D.night = on; D.lay[1].gain.setTargetAtTime(on ? 1 : 0, t, on ? .5 : .9) }
    E.play = (n, t, o = {}) => {
      const b = E.snd(n, o.i), s = ac.createBufferSource(), g = ac.createGain(); s.buffer = b; s.playbackRate.value = Math.pow(2, (o.semi || 0) / 12); g.gain.value = o.vol ?? 1; s.connect(g); if (FX[n][3]?.loop) { const v = o.vol ?? 1; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .15); g.gain.setValueAtTime(v, t + b.duration - .4); g.gain.linearRampToValueAtTime(0, t + b.duration - .01) } let e = g
      if (o.pan) { e = ac.createStereoPanner(); e.pan.value = o.pan; g.connect(e) } e.connect(sfx); let w = null; if (o.rev) { w = G(o.rev); e.connect(w); w.connect(sfxR) } s.start(t); live++; s.onended = () => { live--; g.disconnect(); if (e !== g) e.disconnect(); w?.disconnect() }
    }
    const sfxR = E.sfxR = G(.7); sfxR.connect(revS)
    return E
  }

  // ======== spelen in het spel
  let E = null, cur = null, old = [], want = true, biome = 'crypt', timer = 0, lm = -1, ls = -1, lp = null, run = 0, runT = -9, lastBite = 0
  const last = {}, lastV = {}, loops = {}, REV = { kaart: .4, gloop: .3, brul: .2, baasklap: .25, baasopen: .3, keuze: .3, klaar: .25, deur: .3, hoedop: .15, blub: .1, menigte: .15, night: .4, boss: .4, bossdeath: .5, win: .3, lose: .3, ghost: .5, relic: .5, unlock: .4, star3: .4, combo: .3, portal: .35, frost: .3, slam: .3, moon: .5, hatland: .2, coin: .12, quest: .3, skill: .3, upgrade: .3 }
  const bossOn = () => !!H.S && H.S.phase === 'night' && H.S.heroes?.some(h => h.boss && h.state !== 'dying' && h.state !== 'eaten')
  const PENTA = [0, 3, 5, 7, 10, 12, 15, 17, 19, 22, 24]
  function sfx(n, o = {}) {
    n = FX[n] ? n : ALIAS[n]; let i = 0; if (o.ch != null && n?.startsWith('praat') && (i = klank(o.ch)) < 0) return; if (!n || !E || E.ac.state !== 'running' || !(H.opts.sfx > 0)) return
    const c = FX[n][3] || {}, t = E.ac.currentTime; if (t - (last[n] ?? -9) < (c.gap ?? .03) || E.live() > 70 && !(FX[n][1] > .6)) return; last[n] = t
    if (c.n && o.ch == null) { i = o.voice != null ? Math.abs(o.voice | 0) % c.n : Math.floor(Math.random() * (c.n - 1)); if (o.voice == null && i >= (lastV[n] ?? -1)) i++; i %= c.n; lastV[n] = i } // nooit twee keer dezelfde
    let semi = o.pitch || 0; if (c.key) semi += SHIFT[biome]; if (c.v) semi += (Math.random() * 2 - 1) * c.v
    if (n === 'coin') { run = t - runT < .5 ? Math.min(run + 1, PENTA.length - 1) : 0; runT = t; semi += PENTA[run] }
    E.play(n, t, { i, semi, vol: (o.vol ?? 1) * (c.v ? .88 + Math.random() * .24 : 1), pan: o.x != null ? H.clamp((o.x - 320) / 420, -.7, .7) : 0, rev: REV[n] })
    if (FX[n][0] > 1.9 || n === 'slam') { const g = E.duck.gain; g.cancelScheduledValues(t); g.setTargetAtTime(n === 'slam' ? .7 : .4, t, .04); g.setTargetAtTime(base(), t + FX[n][0] * .6, .35) }
  }
  // doorlopend geluid: loop('menigte', .6) aan of zachter, loop('menigte', 0) uit. Stopt vanzelf als de fase wisselt
  function loop(n, v = 1) {
    if (!E || !FX[n]?.[3]?.loop) return; const t = E.ac.currentTime, l = loops[n]
    if (!(v > 0)) { if (l) { l.l.stop(t); delete loops[n] } return }
    const q = l || (loops[n] = { l: E.loop(n), ph: H.S?.phase, p: false }); q.v = v; q.l.g.setTargetAtTime(v * (H.paused ? .3 : 1), t, .25)
  }
  const base = () => H.paused ? .35 : H.S?.phase === 'over' ? .55 : 1
  function start() { // na de eerste klik of toets
    if (E) { if (E.ac.state === 'suspended' && !document.hidden) E.ac.resume(); return }
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return
    try { E = engine(new AC({ latencyHint: 'interactive' })) } catch (e) { return }
    E.ac.resume(); timer = setInterval(tick, 90)
    const q = Object.keys(FX).flatMap(k => Array.from({ length: FX[k][3]?.n || 1 }, (_, i) => [k, i])); const warm = () => { if (q.length) { E.snd(...q.shift()); setTimeout(warm, 25) } }; setTimeout(warm, 400) // rustig vooraf maken
  }
  function warmSong(name, tr) { // instrumenten per stuk vooraf maken, een per keer
    const song = compile(name, tr), seen = new Set(), l = []; for (const s of song.steps) for (const n of s) { const k = n[0] + (INST[n[0]] ? Math.round(n[1] / 4) : ''); if (!seen.has(k)) { seen.add(k); l.push(n) } }
    song.warm = false; const go = () => { const t0 = performance.now(); while (l.length && performance.now() - t0 < 5) { const n = l.shift(); E.inst(n[0], n[1]) } if (l.length) setTimeout(go, 12); else song.warm = true }; go()
  }
  function tick() {
    const ac = E.ac, t = ac.currentTime; if (ac.state !== 'running') return
    if (H.opts.music !== lm) { lm = H.opts.music; for (const g of [E.mus, E.mus2]) g.gain.setTargetAtTime(lm * .8, t, .05) } if (H.opts.sfx !== ls) { ls = H.opts.sfx; for (const g of [E.sfxG, E.sfxR]) g.gain.setTargetAtTime(ls, t, .05) }
    const b = base(); if (b !== lp) { lp = b; E.duck.gain.setTargetAtTime(b, t, .3) }
    const boss = bossOn(), name = !want || !(H.opts.music > 0) ? '' : boss ? SONGS['boss_' + biome] ? 'boss_' + biome : 'boss' : biome, tr = 0, night = H.S?.phase === 'night' || !!SONGS[biome].full
    for (const k in loops) { const l = loops[k]; if (l.ph !== H.S?.phase) loop(k, 0); else if (l.p !== H.paused) { l.p = H.paused; l.l.g.setTargetAtTime(l.v * (l.p ? .3 : 1), t, .2) } }
    if (name !== (cur?.name || '') || cur && cur.tr !== tr) {
      if (name) { const s = compile(name, tr); if (s.warm === undefined) warmSong(name, tr); if (!s.warm) { play(t); return } }
      if (cur) { cur.gain.gain.setTargetAtTime(0, t, boss ? .15 : .55); cur.dead = t + (boss ? .5 : 1.6); old.push(cur) }
      cur = name ? E.deck(name, tr, 0, night, t + (boss ? .25 : .7)) : null; if (cur) { cur.tr = tr; cur.gain.gain.setTargetAtTime(1, t + (boss ? .2 : .6), boss ? .05 : .35) }
    }
    play(t); if (cur) E.setNight(cur, night, t)
  }
  function play(t) {
    for (const D of [cur, ...old]) if (D && !(D.dead && t > D.dead)) { if (D.next < t - .3) D.next = t + .06; E.run(D, t + .3) } // achtergelopen (tabblad sliep)? niet inhalen
    old = old.filter(D => { if (t < D.dead + 3) return true; D.gain.disconnect(); D.send.disconnect(); D.trim.disconnect(); return false })
  }
  H.audio = {
    init() {
      for (const e of ['pointerdown', 'keydown', 'touchend']) addEventListener(e, start, { passive: true, capture: true })
      document.addEventListener('visibilitychange', () => { if (E) document.hidden ? E.ac.suspend() : E.ac.resume() })
      const on = H.on, X = h => ({ x: h?.x }), S = (ev, f) => on(ev, d => { if (E) f(d) })
      S('heroSpawn', ({ h }) => sfx('spawn', X(h))); S('heroHit', ({ h, by, crit, dmg }) => { if (by === 'burn' || dmg < 1) return; sfx(crit ? 'crit' : 'hit', X(h)); if (Math.random() < .3) sfx('yelp', { x: h?.x, pitch: PITCH[h?.type] || 0, vol: .6 }) })
      S('heroDeath', ({ h, by }) => { sfx('death', X(h)); sfx('yelp', { x: h?.x, pitch: PITCH[h?.type] || 0 }); if (by !== 'bite') setTimeout(() => sfx('ghost', { x: h?.x, vol: .5 }), 220) })
      S('heroDodge', ({ h }) => sfx('dodge', X(h))); S('heroEscape', () => sfx('escape')); S('heroSteal', () => sfx('steal'))
      S('trapFire', ({ tr }) => sfx(tr?.type, { x: H.COLS[tr.slot % 5] })); S('portal', ({ x }) => sfx('portal', { x, pitch: 3 })); S('heroBlock', ({ h }) => { sfx('clink', { x: h?.x, vol: 2, pitch: -7 }) }); S('heroHeal', ({ h }) => sfx('heal', X(h))); S('heroBlink', ({ h }) => sfx('portal', { x: h?.x, pitch: 7, vol: .6 })); S('armorOff', ({ h }) => sfx('armor', X(h))); S('photo', ({ h }) => sfx('photo', X(h))); S('achieve', () => sfx('star3')); S('buy', () => sfx('sell'))
      S('bossTrick', ({ h, kind }) => sfx({ freeze: 'ice', rage: 'fire', shield: 'skill', summon: 'warn', blink: 'portal', phase: 'brul' }[kind] || 'hat', X(h))); S('trapPlace', ({ tr }) => sfx('place', { x: H.COLS[tr.slot % 5] })); S('trapUpgrade', () => sfx('upgrade')); S('trapSell', () => sfx('sell'))
      const gx = () => H.S?.gloop?.x ?? 560
      S('bite', ({ hit }) => { const x = gx(); if (!hit) return sfx('miss', { x }); sfx('bite', { x }); if (H.t - lastBite > 5 || Math.random() < .3) { lastBite = H.t; setTimeout(() => sfx('burp', { x }), 620) } })
      S('spit', () => sfx('spit', { x: gx() })); S('spitHit', ({ x }) => sfx('splat', { x })); S('slam', () => sfx('slam'))
      S('ooze', ({ x }) => sfx('druip', { x })); S('oozed', ({ x }) => sfx('drup', { x })); S('hatGrab', ({ x }) => sfx('hoedop', { x })); S('hatBack', ({ x }) => sfx('hoedterug', { x }))
      S('heroWind', ({ h }) => sfx('haal', { x: h?.x, pitch: h?.boss ? -7 : 0, vol: h?.boss ? 1.3 : 1 })); S('heroSwing', ({ h, hit }) => { sfx(h?.boss ? 'baaszwiep' : 'zwiep', X(h)); if (hit) sfx('clink', { x: h?.x, vol: 1.4, pitch: -5 }) })
      S('gloopHit', ({ x, n }) => { sfx('au', { x }); for (let i = 0; i < Math.min(3, n || 0); i++) setTimeout(() => sfx('hat', { x, vol: .5, pitch: -3 - i * 2 }), 90 + i * 80) })
      S('heroShot', ({ s }) => sfx(/arrow|pijl|bolt|dart/i.test(s?.kind || '') ? 'pijl' : 'bal', { x: s?.x, pitch: /ice|ijs|frost|snow|magi|orb/i.test(s?.kind || '') ? 5 : 0 }))
      S('bossMove', ({ h, kind = '', phase, x }) => { const k = String(kind); x = x ?? h?.x; if (phase === 'warn') return sfx('baaspasop', { x, pitch: (PITCH[h?.type] || 0) / 3 }); if (phase !== 'go') return
        if (/charge|dash|rush/i.test(k)) sfx('baaszwiep', { x }); else if (/throw|shoot|shot/i.test(k)) sfx('bal', { x, vol: 1.2 }); else if (/summon|horn/i.test(k)) sfx('warn', { x }); else if (/blink|swap|hat/i.test(k)) sfx('portal', { x }); else { sfx('baasklap', { x }); if (h?.type === 'frostqueen') sfx('ice', { x, vol: .7 }); if (h?.type === 'baronember') sfx('fire', { x, vol: .8 }) } })
      S('guard', ({ x }) => sfx('clink', { x, vol: 2.4, pitch: -9 })); S('heartBack', ({ x }) => sfx('heal', { x, vol: 1.4 })); S('heroDizzy', ({ h }) => sfx('spring', { x: h?.x, vol: .4, pitch: 5 })); S('heroLured', ({ h }) => sfx('hover', { x: h?.x, vol: 2 })); S('crownThief', ({ h }) => sfx('steal', X(h))); S('storyChoice', () => sfx('keuze'))
      S('heroCharge', ({ h }) => sfx('zwiep', { x: h?.x, pitch: -4 })); S('bossOpen', ({ h }) => sfx('baasopen', X(h))); S('introEnd', () => { sfx('deur'); setTimeout(() => sfx('gloop'), 900) })
      S('nightStart', () => sfx('night')); S('nightEnd', ({ win, stars }) => { sfx(win ? 'win' : 'lose'); if (win) for (let i = 1; i <= Math.min(3, stars || 0); i++) setTimeout(() => sfx('star' + i), 700 + i * 380) })
      S('bossSpawn', () => sfx('boss')); S('bossDeath', () => sfx('bossdeath')); S('hatGet', ({ x }) => sfx('hat', { x })); S('relicPick', () => sfx('relic')); S('unlock', () => sfx('unlock')); S('route', () => sfx('route'))
      S('combo', ({ n, x }) => sfx('combo', { x, pitch: PENTA[Math.min(6, Math.max(0, (n || 2) - 2))] })); S('hazard', ({ kind, warn }) => sfx(warn > 0 ? 'warn' : /spor/.test(kind) ? 'spore' : /lava/.test(kind) ? 'lava' : /ic|ijs|frost/.test(kind) ? 'ice' : 'moon'))
      S('quest', () => sfx('quest')); S('skill', () => sfx('skill')); S('ui', ({ name }) => sfx(FX[name] || ALIAS[name] ? name : 'ui')); S('win', () => sfx('win')); S('over', () => sfx('lose'))
    },
    setBiome(b) { if (SONGS[b]) biome = b }, song: () => biome, sfx, loop,
     music(on) { want = on !== false }, start,
    stats: () => E && { state: E.ac.state, live: E.live(), song: cur?.name, night: cur?.night, step: cur?.i, old: old.length },
    _t: { engine, compile, SONGS, FX, INST, DR, hz, note, pc, chord, TRANS, SHIFT, SR, mkb, norm } // voor test/audio.js
  }
  const PITCH = { peasant: 0, thief: 4, knight: -5, mage: 1, bard: 5, priest: -1, dwarf: -7, ranger: 2, barbarian: -9, ghost: 7, pirate: -4, alchemist: 3, ninja: 6, tourist: 8, kingpip: -8, frostqueen: 6, baronember: -12, archmage: -3, hatmaker: 4 }
})()
