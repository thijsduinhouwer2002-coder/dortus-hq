'use strict'
/*WERKER*/
// Kerker: alles onder de grond. Stilstaand werk wordt per hoofdstuk een keer gebakken, bewegend werk is klein.
;(() => {
  const W = 640, Y0 = 92, HH = 268, L = H.LANES
  const rgb = s => [parseInt(s.slice(0, 2), 16), parseInt(s.slice(2, 4), 16), parseInt(s.slice(4, 6), 16)]
  const ramp = s => s.split(' ').map(rgb)
  const css = (c, a = 1) => `rgba(${c[0]},${c[1]},${c[2]},${a})`
  // ---------- palet per hoofdstuk (donker naar licht) ----------
  const WOOD = ramp('2b1b2c 4a2d33 70463a 976642 bd9058 dcb87c')
  const GOLD = ramp('4d2430 8a4a2c c67b2c f0b23c ffdb6b fff6c4')
  const IRON = ramp('201d33 353450 555878 7f86a3 b3bdcc')
  const BONE = ramp('4f4560 85788a b9ab9f e2d8bd fbf5de')
  const P = {
    crypt: { style: 'brick', rock: ramp('1a1430 281e44 3a2d5a 503f73 6c598f 8d7bab'), wall: ramp('2b2348 382f58 453b68 524777 625686 756a99'),
      trim: ramp('33294c 54466c 796888 9f8fa3 c7b8bb ebdfd0'), floor: ramp('3a2d50 5d4b6e 877393 b5a0a9 decdb8 fff3d2'), soil: ramp('221630 3a2438 57363c 7a5140'),
      cloth: ramp('3f1236 72193f a82a44 d64f4c f08a62'), glow: [1, .62, .28], glow2: [1, .60, .26], pw: .86, gem: ramp('5a2a9a a25ae0 e8b0ff'), sign: 0, bars: [120, 140, 240], flame: ramp('d8412c ff8a2a ffd04a fff6c8'), glass: ramp('5a3fd0 3f7de8 e2517f ffc95a 7ee0d0'),
      water: ramp('121a3c 1c3160 3a5f94 8fc0d8'), beam: [150, 170, 255], ambient: [.40, .37, .56], sky: [.92, .94, 1.08], fog: [.34, .27, .56], fogAmt: .13, grade: [1.03, .99, 1.04] },
    fungal: { style: 'cobble', rock: ramp('141a34 1c2a44 274052 34585c 4a7566 749a78'), wall: ramp('272a4e 2f365a 384467 445474 536583 6b7c94'),
      trim: ramp('2c2a40 4e4250 7a6258 a68a68 d0b684 f4e6b4'), floor: ramp('2b3d44 47614f 6b8a54 98b562 c8dc80 f3fbb8'), soil: ramp('1c2230 33302f 4f4430 6d6238'),
      cloth: ramp('3a1a52 632b7c 9a48a4 ce74bd f3aed0'), glow: [.40, .92, .74], glow2: [1, .50, .78], pw: .78, gem: ramp('8a2a78 e05aa8 ffc0dc'), sign: 1, bars: [110, 190, 220], flame: ramp('1c9a8a 45d8a0 a8f7b0 f4ffdc'), glass: ramp('2f9e8f 6fd66e e079c6 f4e07a 5fc8ff'),
      water: ramp('0c2836 12484f 2a8078 86dcae'), beam: [170, 240, 225], ambient: [.40, .43, .55], sky: [.92, 1.05, 1], fog: [.20, .38, .46], fogAmt: .14, grade: [.98, 1.04, 1] },
    frost: { style: 'ice', rock: ramp('17233f 22365c 31507c 4a719e 74a0c4 b2d6e8'), wall: ramp('2f3a62 384870 43577e 50688c 627d9e 7f9ab6'),
      trim: ramp('34507c 5178a4 78a2c6 a5cbe0 d2edf4 ffffff'), floor: ramp('3b5d8c 5b89b6 86b7d8 b4dcee e0f7fb ffffff'), soil: ramp('24304e 3c4d70 7e9cbc e6f4fa'),
      cloth: ramp('1c2360 2c3d92 4668c2 7ba4e2 c0dcf6'), glow: [.50, .74, .95], glow2: [1, .66, .34], pw: .66, gem: ramp('2f7ad0 6fc8f4 e8fcff'), sign: 0, bars: [130, 160, 250], flame: ramp('2f62e0 49a6ff a3e8ff ffffff'), glass: ramp('2a50c8 3f9be0 9a70e0 f4e2a8 58c8d0'),
      water: ramp('142c58 20508a 5096c8 d4f4ff'), beam: [180, 220, 255], ambient: [.40, .43, .58], sky: [.95, 1.02, 1.1], fog: [.42, .58, .86], fogAmt: .16, grade: [.98, 1.01, 1.05] },
    forge: { style: 'plate', rock: ramp('1f1220 341a28 4e2730 6e3a38 945546 bd7c58'), wall: ramp('29263e 343149 413d56 504b64 645e76 80798e'),
      trim: ramp('2a2438 453c50 675a68 8f7f82 bfa898 f0d8b4'), floor: ramp('3e2832 65434a 8f655c bd8e70 e6bd86 ffe6ae'), soil: ramp('24141e 3d2028 5a3030 7c4638'),
      cloth: ramp('3a1220 6c1c24 a8342a de6432 f8a34c'), glow: [1, .54, .24], glow2: [1, .54, .24], pw: .85, gem: ramp('b03018 ff7a24 ffe07a'), sign: 0, bars: [120, 150, 235], flame: ramp('c62a1e ff6a1c ffb62e fff2a8'), glass: ramp('e0381e ff7a22 ffc23c fff0a0 b32a4c'),
      water: ramp('7a1a1c d13a1c ff8a24 ffe27a'), beam: [255, 200, 140], ambient: [.42, .38, .50], sky: [1.08, .92, .86], fog: [.46, .24, .26], fogAmt: .11, grade: [1.03, .99, .97] },
    moon: { style: 'marble', rock: ramp('151638 222452 33386f 4a5290 6e79b4 a0abd8'), wall: ramp('302a58 3d3566 4a4174 594f83 6d6296 877dae'),
      trim: ramp('3a3868 605c90 8d88b4 bab4d0 e4dce8 fffaf0'), floor: ramp('41457a 676da2 959cc6 c4cae4 e9ecf8 ffffff'), soil: ramp('1d1c44 34325f 55548a 8a8cc0'),
      cloth: ramp('27195c 44308c 6e54c0 a48ce4 dccdfb'), glow: [1, .86, .70], glow2: [.70, .60, 1], pw: .62, gem: ramp('7a48d0 c08cff fbe6ff'), sign: 0, bars: [150, 150, 255], flame: ramp('b07ae8 f0b8d8 ffe6c0 ffffff'), glass: ramp('3a44c8 7a48d8 f0c050 f4ecff 3f90d8'),
      water: ramp('17194c 2a3280 6a78cc dce4ff'), beam: [205, 210, 255], ambient: [.42, .40, .58], sky: [.98, .98, 1.12], fog: [.40, .36, .78], fogAmt: .15, grade: [1.01, 1, 1.06] }
  }
  // ---------- toeval en vormen ----------
  const h2 = (x, y) => { let n = Math.imul(x | 0, 374761393) + Math.imul(y | 0, 668265263) | 0; n = Math.imul(n ^ n >>> 13, 1274126177); return ((n ^ n >>> 16) >>> 0) / 4294967296 }
  const vn = (x, y) => { const X = Math.floor(x), Y = Math.floor(y), a = H.ease(x - X), b = H.ease(y - Y); return H.lerp(H.lerp(h2(X, Y), h2(X + 1, Y), a), H.lerp(h2(X, Y + 1), h2(X + 1, Y + 1), a), b) }
  const BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5]
  const bay = (x, y) => BAY[(y & 3) * 4 + (x & 3)] / 16 - .47
  const pick = (r, v, x, y, d = .5) => r[H.clamp(Math.round(v * (r.length - 1) + bay(x, y) * d), 0, r.length - 1)]
  const cell = (x, y, sx, sy) => { // steen met onregelmatige rand: id, afstand tot voeg, plek binnen de steen
    const X = Math.floor(x / sx), Y = Math.floor(y / sy); let f1 = 99, f2 = 99, bx = 0, by = 0, id = 0
    for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) {
      const cx = X + i, cy = Y + j, px = (cx + .2 + h2(cx, cy) * .6 + (cy & 1) * .5 - .25) * sx, py = (cy + .2 + h2(cx + 57, cy + 13) * .6) * sy, dx = (x - px) / sx, dy = (y - py) / sy, d = Math.hypot(dx, dy)
      if (d < f1) { f2 = f1; f1 = d; bx = dx; by = dy; id = h2(cx + 9, cy + 91) } else if (d < f2) f2 = d
    }
    return { id, e: f2 - f1, dx: bx, dy: by }
  }
  class Buf { // plaatje in wereldmaten
    constructor (x, y, w, h) { this.x = x; this.y = y; this.w = w; this.h = h; this.d = new Uint8ClampedArray(w * h * 4) }
    i (x, y) { x = (x | 0) - this.x; y = (y | 0) - this.y; return x < 0 || y < 0 || x >= this.w || y >= this.h ? -1 : (y * this.w + x) * 4 }
    set (x, y, c, a = 1) {
      const i = this.i(x, y), d = this.d; if (i < 0 || !c) return
      if (a >= 1 || !d[i + 3]) { d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2]; d[i + 3] = a * 255 } else { d[i] += (c[0] - d[i]) * a; d[i + 1] += (c[1] - d[i + 1]) * a; d[i + 2] += (c[2] - d[i + 2]) * a; d[i + 3] = Math.max(d[i + 3], a * 255) }
    }
    mul (x, y, k) { const i = this.i(x, y), d = this.d; if (i < 0) return; d[i] *= k; d[i + 1] *= k; d[i + 2] *= Math.pow(k, .75) }
    rect (x, y, w, h, c, a) { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.set(x + i, y + j, c, a) }
    line (x0, y0, x1, y1, c, a) { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1); for (let i = 0; i <= n; i++) this.set(Math.round(x0 + (x1 - x0) * i / n), Math.round(y0 + (y1 - y0) * i / n), c, a) }
    spr (x, y, rows, map, a) { rows.forEach((r, j) => { for (let i = 0; i < r.length; i++) if (map[r[i]]) this.set(x + i, y + j, map[r[i]], a) }) }
    canvas () { const g = H.mk(this.w, this.h); g.putImageData(new ImageData(this.d, this.w, this.h), 0, 0); return g.canvas }
  }
  const mapOf = r => { const m = {}; r.forEach((c, i) => { m[i] = c }); return m }
  // ---------- plattegrond ----------
  const CX = 566
  // elke wereld heeft eigen bogen: [eerste vak, laatste vak], en een lijst vakken waar de achterwand open ligt (31-wereld.js tekent wat erachter zit)
  const one = [[0, 0], [1, 1], [2, 2], [3, 3], [4, 4]]
  const SPANS = {
    crypt: [[[0, 0], [1, 1], [2, 3], [4, 4]], [[0, 0], [1, 1], [2, 3], [4, 4]], [[0, 0], [1, 1], [2, 3], [4, 4]]],
    fungal: [[[0, 0], [1, 2], [3, 3], [4, 4]], [[0, 0], [1, 2], [3, 4]], [[0, 0], [1, 2], [3, 3], [4, 4]]],
    frost: [[[0, 0], [1, 1], [2, 4]], [[0, 0], [1, 1], [2, 4]], [[0, 1], [2, 2], [3, 3], [4, 4]]],
    forge: [[[0, 0], [1, 2], [3, 3], [4, 4]], [[0, 0], [1, 2], [3, 3], [4, 4]], [[0, 0], [1, 1], [2, 2], [3, 4]]],
    moon: [[[0, 0], [1, 3], [4, 4]], [[0, 0], [1, 3], [4, 4]], [[0, 1], [2, 2], [3, 3], [4, 4]]]
  }
  const OPEN = { crypt: [[2, 3], [2, 3], [1, 2, 3]], fungal: [[1, 2], [1, 2, 3, 4], [1, 2]], frost: [[2, 3, 4], [2, 3, 4], [2, 3]], forge: [[1, 2, 4], [0, 1, 2, 3], [3, 4]], moon: [[1, 2, 3], [1, 2, 3], [0, 1, 4]] }
  let SP = SPANS.crypt
  const pilOf = l => [94, ...SP[l].map(q => 166 + 72 * q[1])]
  const spanAt = (x, l) => SP[l].find(q => x >= 94 + 72 * q[0] && x < 166 + 72 * q[1]) || SP[l][SP[l].length - 1]
  const laneCeil = (x, l) => { // hoogste open y in gang l
    const y = L[l]
    if (x < 68 || x >= 488) return 999
    if (x < 74 || x >= 476) return y - 39
    if (x < 91 || x >= 457) return y - 41
    const q = spanAt(x, l), m = 130 + 36 * (q[0] + q[1]), t = Math.abs(x + .5 - m) / (36 * (q[1] - q[0] + 1) - 3)
    if (t >= 1) return y - 32
    return Math.round(y - 32 - 15 * Math.pow(1 - Math.pow(t, 2.1), .55))
  }
  const hallCeil = x => { const t = Math.abs(x + .5 - CX) / 81; return t >= 1 ? 999 : Math.round(176 - 68 * Math.pow(1 - Math.pow(t, 1.75), .72)) }
  const cave = x => 319 + Math.round(vn(x / 23, 4) * 9 - 3 + vn(x / 7, 8) * 4) + Math.round(Math.max(0, vn(x / 26, 77) - .66) * 260)
  const WATER = 332
  function plan () {
    const m = new Uint8Array(W * HH) // 0 rots, 1 gang, 2 schacht, 3 zaal, 4 waterhol
    for (let y = Y0; y < 360; y++) for (let x = 0; x < W; x++) {
      let k = 0
      if (x >= 36 + Math.round(vn(y / 6, 1) * 2 - 1) && x < 68 + (y > 112 && L.some(l => y < l && y >= l - 39) ? 0 : Math.round(vn(y / 6, 9) * 2 - 1)) && y < 296) k = 2
      if (x >= 486 && y < 296 && y >= hallCeil(x)) k = 3
      for (let l = 0; l < 3; l++) if (y < L[l] && y >= laneCeil(x, l)) k = k || 1
      if (!k && y >= cave(x)) k = 4
      m[(y - Y0) * W + x] = k
    }
    const dist = (f) => { const d = new Float32Array(W * HH); for (let i = 0; i < d.length; i++) d[i] = f(m[i]) ? 0 : 99
      const at = (x, y) => x < 0 || y < 0 || x >= W || y >= HH ? 99 : d[y * W + x]
      for (let y = 0; y < HH; y++) for (let x = 0; x < W; x++) { const i = y * W + x; d[i] = Math.min(d[i], at(x - 1, y) + 1, at(x, y - 1) + 1, at(x - 1, y - 1) + 1.4, at(x + 1, y - 1) + 1.4) }
      for (let y = HH - 1; y >= 0; y--) for (let x = W - 1; x >= 0; x--) { const i = y * W + x; d[i] = Math.min(d[i], at(x + 1, y) + 1, at(x, y + 1) + 1, at(x + 1, y + 1) + 1.4, at(x - 1, y + 1) + 1.4) }
      return d }
    return { m, out: dist(k => k && k < 4), inn: dist(k => !k) }
  }
  const PLAN = {}
  // ---------- bakken ----------
  const SKULL = ['.23332.', '2344433', '3444443', '3004003', '3004003', '2340432', '.23232.', '.20202.']
  const FACE = { 0: BONE[0], 2: BONE[2], 3: BONE[3], 4: BONE[4] }
  const BONEROW = ['33...33', '3444443', '22...22']
  const URN = ['..0110..', '.023320.', '..0220..', '.012320.', '01233420', '01233420', '01123320', '.011220.', '..0110..']
  const HAT = ['...22...', '..2332..', '..2332..', '..1111..', '22333322', '.111111.']
  const CHEST = ['.0000000000.', '012333333210', '023434444320', '012333333210', '055555555550', '011226622110', '022346643220', '022334433220', '011222222110', '000000000000']
  const CHESTO = ['.0000000000.', '011111111110', '01........10', '0..........0', '055555555550', '0..........0', '011111111110', '011222222110', '011111111110', '000000000000']
  function bake (name) {
    const p = P[name], st = p.style, pl = (SP = SPANS[name], PLAN[name] ||= plan()), rnd = H.rng(77 + H.BIOMES.indexOf(name) * 131), seed = H.BIOMES.indexOf(name) * 211
    const b = new Buf(0, Y0, W, HH), e = new Buf(0, Y0, W, HH), A = { torches: [], drips: [], shrooms: [], glints: [], falls: [], moss: [] }
    const at = (x, y) => x < 0 || x >= W || y < Y0 || y >= 360 ? 0 : pl.m[(y - Y0) * W + x]
    // achterwand: rustig in het midden van elk vak, meer tekening bij pilaren en randen
    const wall = (x, y, det) => {
      let v = .42, s = seed
      if (st === 'brick' || st === 'plate') {
        const bh = st === 'plate' ? 14 : 8, bw = st === 'plate' ? 24 : 15, r = Math.floor((y + 3) / bh), xx = x + (r & 1) * (bw >> 1) + Math.floor(h2(r, s) * 4), c = Math.floor(xx / bw), fx = xx - c * bw, fy = y + 3 - r * bh, q = h2(c + s, r)
        v += (q - .5) * .20 * det
        if (fx === 0 || fy === 0) v -= .10 + .16 * det; else if (fy === 1) v += .05 + .10 * det; else if (fx === 1) v += .08 * det; else if (fy === bh - 1 || fx === bw - 1) v -= .07 * det
        if (st === 'plate' && (fx === 3 || fx === bw - 3) && (fy === 3 || fy === bh - 3)) v += .22 * det + .04
        if (st === 'plate' && (fx === 4 || fx === bw - 2) && (fy === 4 || fy === bh - 2)) v -= .15 * det
        if (st === 'brick' && q > .86 && det > .6 && fx > 1 && fy > 1) v -= .3
        if (st === 'brick' && q < .18 && fy === 2 + (fx >> 2) % 4 && fx > 3 && fx < 11) v -= .16 * det
      } else if (st === 'cobble') {
        const c = cell(x + s, y, 13, 10); v += (c.id - .5) * .2 * det - (c.dx + c.dy * 1.3) * .22 * (.35 + det * .65); if (c.e < .16) v -= .12 + .18 * det
        const m = vn(x / 9, y / 7 + s); if (m > .66) v += (m - .6) * .5 * det
      } else if (st === 'ice') {
        const c = cell(x + s, y + 5, 27, 19); v += (c.id - .5) * .16 - (c.dx * .6 + c.dy) * .10; if (c.e < .07) v += .16 + .10 * det; else if (c.e < .13) v -= .10
        const g = (x + y * 2 + Math.floor(c.id * 40)) % 46; if (g < 3 && c.id > .45) v += .10 * (.4 + det * .6); if (g === 5 && c.id > .45) v += .07
      } else { // marmer
        const bh = 16, bw = 24, r = Math.floor(y / bh), xx = x + (r & 1) * 12, c = Math.floor(xx / bw), fx = xx - c * bw, fy = y - r * bh, q = h2(c + s, r)
        v += (q - .5) * .10; if (fx === 0 || fy === 0) v -= .09 + .12 * det; else if (fy === 1 || fx === 1) v += .05 + .08 * det
        const m = Math.abs(vn(x / 17 + q * 9, y / 11 + q * 5) - .5); if (m < .025) v += .10 * (.4 + det * .6)
      }
      return v
    }
    for (let y = Y0; y < 360; y++) for (let x = 0; x < W; x++) {
      const i = (y - Y0) * W + x, k = pl.m[i], o = pl.out[i], n = pl.inn[i]
      if (k === 1 || k === 3) {
        const lane = k === 1, l = y < 162 ? 0 : y < 230 ? 1 : 2, hf = (lane ? L[l] : 296) - y
        const near = lane ? Math.min(...pilOf(l).map(q => Math.abs(q - x))) : Math.min(Math.abs(x - 506), Math.abs(x - 632), 40)
        let det = H.clamp(1 - (near - 6) / 20, 0, 1) * .85 + H.clamp((vn(x / 21 + seed, y / 13) - .52) * 2.2, 0, .5); det = Math.max(det, H.clamp(1 - n / 9, 0, 1) * .8, .10)
        let v = wall(x, y, Math.min(1, det))
        const fl = lane ? L[l] : 296, h = fl - y; if (h < 9) v -= .015 * (9 - h) // rustig donker bij de voeten
        if (n < 3) v -= .30; else if (n < 5) v += .12; else if (n < 6) v -= .22; else if (n < 12) v -= (12 - n) * .022 // binnenboog en schaduw eronder
        b.set(x, y, pick(p.wall, v, x, y, .35)); if (lane && hf < 36 && n > 5) b.mul(x, y, .84 + .16 * Math.max(0, hf - 24) / 12) // rustiger achter wie er loopt
        if (n >= 3 && n < 5 && ((x + y * 2) % 11 === 0)) b.mul(x, y, .8)
      } else if (k === 2) {
        let v = wall(x, y, .8) - .10; if (n < 2) v -= .4; else if (n < 5) v -= .16; b.set(x, y, pick(p.wall, v, x, y, .3))
      } else if (k === 4) {
        const top = y - cave(x); b.set(x, y, pick(p.rock, .04 + (top < 2 ? 0 : vn(x / 12, y / 5) * .16), x, y, .3))
      } else {
        const c = cell(x + seed + vn(x / 9, y / 9) * 4, y + vn(x / 8 + 40, y / 8) * 4, 16, 10), calm = H.clamp((vn(x / 34, y / 22 + seed) - .35) * 2.4, .15, 1), near = H.clamp(1 - (o - 5) / 11, 0, 1)
        let v = .40 + ((c.id - .5) * .34 - (c.dx * .7 + c.dy) * .34) * (.35 + calm * .65); if (c.e < .13) v -= .30 * (.4 + .6 * calm); else if (c.e < .22 && c.dx + c.dy < 0) v += .10
        v = v * (.42 + .58 * near) + .02
        const wx = y > 105 && ((x > 88 && x < 460) || x > 490)
        if (wx && o <= 5.3 && y < 304) { // gemetselde rand langs bogen
          let q; if (x > 490) q = Math.floor(Math.atan2(y - 176, x - CX) * 12.2); else { const bx = x < 94 ? 84 : x > 454 ? 465 : 94; q = Math.floor((x - bx) / 7 + 50) + (y > 160 ? 60 : 0) }
          const qn = x > 490 ? Math.floor(Math.atan2(y - 176, x - 1 - CX) * 12.2) : Math.floor(((x - 1) - (x < 94 ? 84 : x > 454 ? 465 : 94)) / 7 + 50) + (y > 160 ? 60 : 0)
          v = o < 1.5 ? .34 : o < 2.5 ? .60 : o < 4 ? .52 : .44; v += (h2(q, 3 + seed) - .5) * .18; if (q !== qn) v -= .3; if (o > 4.6) v = .04
          if (st === 'cobble') { const z = Math.sin(x * .32 + o * 1.4 + (y > 160 ? 2 : 0)); b.set(x, y, pick(p.trim, o > 4.6 ? 0 : o < 1.5 ? .15 : .36 + z * .22, x, y, .3)) } else if (st === 'marble' && o >= 2.5 && o < 4) b.set(x, y, GOLD[q !== qn ? 1 : 3]); else if (st === 'ice' && o >= 2.5 && o < 4.6) b.set(x, y, pick(p.trim, v + .28, x, y, .3)); else b.set(x, y, pick(p.trim, v, x, y, .3)); continue
        }
        if (o < 1.3) v = .62 + (c.id - .5) * .3; else if (o < 2.6) v += .14
        const sd = Y0 + 5 + Math.round(vn(x / 7, 2) * 5)
        if (y < sd) b.set(x, y, pick(p.soil, (st === 'ice' ? .95 : .75) - (y - Y0) * .09 + (h2(x, y) > .85 ? .25 : 0) - (y === sd - 1 ? .3 : 0), x, y))
        else b.set(x, y, pick(p.rock, v, x, y, .4))
      }
    }
    // begraven dingen
    const buried = (x, y, rows, m) => { for (let j = -1; j <= rows.length; j++) for (let i = -1; i <= rows[0].length; i++) b.mul(x + i, y + j, .72); b.spr(x, y, rows, m, .8) }
    const crystal = (x, y, s, dir, glow = 1) => { // drie punten, licht links
      for (const [dx, hh, w, ln] of [[-s * .5, s * .8, 2, -.35], [0, s * 1.4, 3, 0], [s * .55, s * .7, 2, .4]]) for (let j = 0; j < hh; j++) { const t = j / hh, ww = Math.max(0, Math.round(w * (t < .65 ? 1 : (1 - t) / .35))); for (let i = -ww; i <= ww; i++) { const X = Math.round(x + dx + ln * j + i), Y = y - j * dir, c = p.gem[i < -ww * .3 ? 2 : i <= 0 ? 1 : 0]; b.set(X, Y, i === ww || i === -ww ? p.rock[0] : c); if (i > -ww && i < ww && glow) e.set(X, Y, c, (i <= 0 ? .30 : .14) * glow) } }
    }
    const ammonite = (x, y, r, a = .7) => { for (let t = 0; t < 17; t += .04) { const q = r * Math.exp(-t * .13), X = x + Math.cos(t) * q, Y = y + Math.sin(t) * q; b.set(X, Y, (t * 2.6 | 0) % 3 ? p.trim[3] : p.trim[1], a); if (t < 9) b.set(X + 1, Y + 1, p.rock[0], .6) } }
    const root = (x, y, len, w, dx) => { let X = x; for (let j = 0; j < len; j++) { X += dx + (vn(j / 5, x) - .5) * 1.1; const ww = Math.max(1, Math.round(w * (1 - j / len))); for (let i = 0; i < ww; i++) if (at(Math.round(X) + i, y + j) !== 1) b.set(Math.round(X) + i, y + j, i ? p.soil[1] : p.soil[3]); if (w > 2 && j && j % 9 === 0) { let q = X, d = h2(j, x) > .5 ? 1 : -1; for (let s = 0; s < len / 3; s++) { q += d * .7; b.set(Math.round(q), y + j + s, p.soil[2]) } } } }
    for (const [x, l, w, d] of [[8, 34, 3, .1], [27, 22, 2, -.3], [112, 15, 2, .3], [190, 13, 3, -.4], [262, 14, 2, .4], [334, 12, 2, -.3], [430, 15, 3, .3], [474, 22, 3, .15], [622, 20, 3, .3], [500, 26, 3, -.1]]) if (st !== 'plate' || x % 3) root(x, 95, l, w, d)
    ammonite(17, 153, 9); buried(12, 205, SKULL, FACE); buried(6, 226, BONEROW, FACE); buried(20, 229, BONEROW, FACE); ammonite(26, 284, 6)
    crystal(9, 190, 9, 1); crystal(27, 262, 7, 1); crystal(622, 108, 5, -1); buried(10, 243, URN, mapOf(p.trim)); buried(504, 98, SKULL, FACE)
    { // visfossiel links, botjes tussen de gangen
      for (let i = 0; i < 17; i++) { b.set(10 + i, 124, BONE[2], .8); if (i > 3 && i < 14 && i % 2 === 0) { const q = 4 - Math.abs(i - 8) * .5; b.line(10 + i, 124, 9 + i, 124 - q, BONE[1], .8); b.line(10 + i, 124, 9 + i, 124 + q, BONE[1], .8) } } b.line(26, 124, 29, 120, BONE[2]); b.line(26, 124, 29, 128, BONE[2]); b.rect(8, 122, 4, 5, BONE[2], .8); b.set(9, 124, p.rock[0])
      for (const y of [170, 238]) for (let q = 0; q < 6; q++) { const x = 100 + q * 64 + Math.floor(rnd() * 30), z = rnd(); if (z < .3) buried(x, y + 1, BONEROW, FACE); else if (z < .5) crystal(x, y + 4, 3, 1, .8); else if (z < .7) ammonite(x, y + 2, 3); else if (z < .85) b.spr(x, y, ['.343.', '34443', '.232.'], mapOf(GOLD), .75) }
    }
    // waterhol: oppervlak en glans
    for (let x = 0; x < W; x++) for (let y = WATER; y < 360; y++) if (at(x, y) === 4) { const v = y === WATER ? .95 : y === WATER + 1 ? .6 : .42 - (y - WATER) * .015 + (vn(x / 13, y * .8) > .66 ? .22 : 0); b.set(x, y, pick(p.water, v, x, y, .3)); if (name === 'forge' && y < WATER + 14) e.set(x, y, pick(p.water, v, x, y, .3), .5) }
    // ---------- metselwerk en meubels ----------
    const pillar = (x, top, bot, w, big) => {
      if (bot > top && st === 'cobble') { // reuzenpaddenstoel als pilaar
        for (let y = top; y < bot; y++) { const t = (y - top) / (bot - top), o = Math.round(Math.sin(t * 5 + x) * .8), g = Math.round(Math.pow(t, 5) * 3); for (let i = -g; i < w + g; i++) { const k = (i + g) / (w + g * 2 - 1); let v = .84 - Math.abs(k - .3) * .75 - (i % 3 === 2 ? .1 : 0); if (k === 0 || k === 1) v = .05; b.set(x + i + o, y, pick(p.trim, v, x + i, y, .3)) } for (let i = 0; i < 4; i++) b.mul(x + w + g + o + i, y, .72 + i * .07) }
        const R = big ? 15 : 13, hh = big ? 11 : 8, cx = x + (w - 1) / 2; for (let y = -hh; y < 3; y++) for (let i = -R; i <= R; i++) { const d = Math.hypot(i / R, (y - 1) / (hh + 1)); if (y > 0) { if (Math.abs(i) < R - y * 2) b.set(cx + i, top + y, p.trim[i & 1 ? 4 : 2]) } else if (d <= 1) { const spot = (i * 3 + y * 7 + 90) % 17 < 3 && d < .8; b.set(cx + i, top + y, spot ? p.cloth[4] : pick(p.cloth, .62 - i / R * .3 - y / hh * .25 - (d > .86 ? .45 : 0), i, y, .3)); if (spot) e.set(cx + i, top + y, p.cloth[4], .4) } }
        return }
      if (bot > top && (st === 'plate' || st === 'ice')) {
        for (let y = top; y < bot; y++) { for (let i = 0; i < w; i++) { let v; const j = (y - top) % 10
          if (st === 'plate') { const web = i > 2 && i < w - 3; v = web ? .22 : i === 0 || i === w - 1 ? .05 : i < 3 ? .72 : .46; if (!web && j === 4) v += .25; if (!web && j === 5) v -= .25; if (web && (j === i || j === w - i)) v = .55; if (web && i === w >> 1 && y > top + 12) { b.set(x + i, y, p.water[2]); e.set(x + i, y, p.water[2], .4); continue } } else { const k = (i * 2 + y + (x & 7)) % 23; v = i === 0 || i === w - 1 ? .25 : i < w * .4 ? .74 : .5; if (k < 5) v += .24; if (k === 6) v -= .18 } b.set(x + i, y, pick(p.trim, v, x + i, y, .2)) } for (let i = 0; i < 4; i++) b.mul(x + w + i, y, .72 + i * .07) }
      } else // rond, licht van links
      for (let y = top; y < bot; y++) for (let i = 0; i < w; i++) { const t = i / (w - 1), j = (y - top) % (big ? 15 : 9); let v = .62 - Math.abs(t - .28) * .72; if (j === 0) v -= .24; else if (j === 1) v += .10; if (i === 0 || i === w - 1) v = .04; if (big && i % 3 === 2 && j > 2) v -= .10; b.set(x + i, y, pick(p.trim, v, x + i, y, .3)) }
      for (let y = top; y < bot; y++) for (let i = 0; i < 4; i++) b.mul(x + w + i, y, .72 + i * .07)
      if (st === 'marble' && bot > top) for (const y of [top + 6, bot - 9]) { b.rect(x, y, w, 2, GOLD[2]); b.rect(x, y, w >> 1, 1, GOLD[4]) }
      const cap = (y, h, g, flip) => { for (let j = 0; j < h; j++) { const o = Math.round((flip ? j : h - 1 - j) * g / (h - 1)); for (let i = -o; i < w + o; i++) { const t = (i + o) / (w + o * 2); let v = .74 - Math.abs(t - .3) * .6 - j * .05; if (i === -o || i === w + o - 1 || j === h - 1) v = .06; if (!j) v = .9; b.set(x + i, y + j, pick(p.trim, v, x + i, y + j, .2)) } } }
      cap(top - 1, big ? 8 : 5, big ? 5 : 3, false); if (bot > top) cap(bot - (big ? 7 : 5), big ? 7 : 5, big ? 4 : 3, true)
    }
    const web = (x, y, dx, s) => { for (const [a, c] of [[1, 0], [.8, .55], [.3, .95], [0, 1]]) b.line(x, y, x + dx * a * s, y + c * s, p.trim[4], .32); for (const q of [.45, .8]) { b.line(x + dx * s * q, y, x + dx * .7 * s * q, y + .55 * s * q, p.trim[4], .32); b.line(x + dx * .7 * s * q, y + .55 * s * q, x, y + s * q, p.trim[4], .32) } }
    const arch = (cx, y0, w, h, f) => { for (let y = 0; y < h; y++) for (let x = -w; x <= w; x++) { const r = y < w ? Math.sqrt(w * w - (w - y) * (w - y)) : w, d = r - Math.abs(x); if (d >= -.3) f(cx + x, y0 + y, d, y, x) } }
    const niche = (cx, f, w, h, inside) => { arch(cx, f - h - 2, w + 2, h + 3, (x, y, d) => b.set(x, y, pick(p.wall, d < 1 ? .15 : .78 - (x - cx) * .02, x, y, .2))); arch(cx, f - h, w, h, (x, y, d, j) => b.set(x, y, pick(p.rock, (j < 4 || x < cx - w + 3 ? .02 : .15), x, y, .2))); b.rect(cx - w - 3, f, w * 2 + 7, 2, p.trim[2]); b.rect(cx - w - 3, f, w * 2 + 7, 1, p.trim[3]); b.rect(cx - w - 2, f + 2, w * 2 + 5, 1, p.wall[0]); inside && inside(cx, f) }
    const windowBar = (cx, f) => { arch(cx, f - 24, 9, 25, (x, y, d) => b.set(x, y, pick(p.wall, d < 1 ? .1 : .82, x, y, .2))); arch(cx, f - 22, 7, 22, (x, y, d, j, i) => { const c = [p.bars[0] * .4, p.bars[1] * .4, p.bars[2] * .5], bar = i === -4 || i === 0 || i === 4 || j === 9 || j === 16; b.set(x, y, bar ? p.rock[1] : c); if (!bar) e.set(x, y, p.bars, d < 2 ? .12 : .20) }); b.rect(cx - 10, f, 21, 2, p.trim[2]); b.rect(cx - 10, f, 21, 1, p.trim[4]) }
    const banner = (B, cx, y, w, h, off = () => 0, em = HAT) => { B.rect(cx - w / 2 - 2, y - 2, w + 4, 2, GOLD[2]); B.rect(cx - w / 2 - 2, y - 2, w + 4, 1, GOLD[4])
      for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const tail = Math.round(h - Math.abs(i - (w - 1) / 2) * .8); if (j >= tail) continue; const o = off(j), v = .52 + Math.sin(i * 1.15 + j * .10 + o) * .16 - j * .004; let c = pick(p.cloth, v, i, j, .2); if (i === 1 || i === w - 2) c = GOLD[3]; if (i === 0 || i === w - 1) c = p.cloth[0]; if (j === tail - 1) c = GOLD[2]; B.set(cx - w / 2 + i + o, y + j, c) }
      B.spr(cx - 4 + off(h / 3), y + Math.round(h * .32), em, { 1: GOLD[1], 2: GOLD[4], 3: GOLD[5] }) }
    const chain = (B, x, y, n, c = IRON) => { for (let j = 0; j < n; j++) { if (j % 4 < 3) { B.set(x, y + j, c[j % 4 === 0 ? 3 : 2]); if (j % 4 === 1) { B.set(x - 1, y + j, c[3]); B.set(x + 1, y + j, c[1]); B.set(x, y + j, c[0]) } } else B.set(x, y + j, c[1]) } }
    const candle = (x, y, h, lane) => { b.rect(x, y - h, 3, h, BONE[3]); b.rect(x + 2, y - h, 1, h, BONE[1]); b.set(x, y - h, BONE[4]); b.set(x - 1, y - 1, BONE[2]); A.glints.push({ x: x + 1, y: y - h - 1, k: 'candle', lane }) }
    const shroom = (x, y, r, lane, h = r + 3) => { const c = p.cloth; for (let j = 0; j < h; j++) { b.set(x - 1, y - j, p.trim[4]); b.set(x, y - j, p.trim[3]); r > 3 && b.set(x + 1, y - j, p.trim[1]) } A.shrooms.push({ x, y: y - h, r, lane, ph: rnd() * 6 }); void c }
    // schachtwand en ladder
    const ladder = (x, y0, y1) => { for (let y = y0; y < y1; y++) { b.set(x - 6, y, WOOD[1]); b.set(x - 5, y, WOOD[4]); b.set(x + 5, y, WOOD[3]); b.set(x + 6, y, WOOD[1]); b.mul(x + 7, y, .7); b.mul(x - 4, y, .75) } for (let y = y0 + 3; y < y1 - 1; y += 6) { b.rect(x - 5, y, 11, 1, WOOD[4]); b.rect(x - 5, y + 1, 11, 1, WOOD[2]); b.rect(x - 4, y + 2, 9, 1, WOOD[0], .5); b.set(x - 5, y, WOOD[5]); b.set(x + 5, y, WOOD[5]) } }
    const beam = (x, y, w, h) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const g = w > h ? j / h : i / w; let v = .72 - g * .5 + (h2(w > h ? i >> 3 : i, w > h ? j : j >> 3) - .5) * .2; if (!j || !i) v += .2; if (j === h - 1 || i === w - 1) v = 0; b.set(x + i, y + j, pick(WOOD, v, x + i, y + j, .2)) } }
    ladder(52, Y0, 296)
    for (let y = Y0 + 24; y < 290; y += 34) if (!L.some(l => Math.abs(l - y) < 6)) { b.rect(36, y, 5, 3, p.rock[3]); b.rect(36, y, 5, 1, p.rock[4]) }
    beam(30, Y0, 7, 12); beam(67, Y0, 7, 12); beam(28, Y0, 13, 4); beam(63, Y0, 13, 4)
    // gangen
    for (let l = 0; l < 3; l++) {
      const f = L[l]
      const PIL = pilOf(l), TORCH = PIL.filter((x, i) => i && (454 - x) / 72 % 2 === 0 || (x === 238 && !PIL.includes(166)) )
      for (const x of PIL) pillar(x - 4, f - 32, x === 94 ? f - 34 : f, 9)
      // vakken: om en om een rustig stuk en iets om naar te kijken, ingetogen van kleur
      const order = [[0, 1, 2, 3, 4], [2, 3, 1, 0, 4], [1, 4, 0, 2, 3]][l]
      for (let c = 0; c < 5; c++) { const x = H.COLS[c], w = OPEN[name][l].includes(c) ? -1 : order[c]
        if (w < 0) continue
        if (w === 0) windowBar(x, f - 15)
        else if (w === 1) niche(x, f - 15, 8, 20, (X, F) => { if (st === 'brick') { b.spr(X - 7, F - 8, SKULL, FACE, .75); b.spr(X + 1, F - 8, SKULL, FACE, .75) } else if (st === 'cobble') { shroom(X - 3, F - 1, 4, l, 6); shroom(X + 4, F - 1, 3, l, 3) } else if (st === 'ice') { b.spr(X - 4, F - 9, URN, mapOf(p.trim), .8); b.spr(X - 4, F - 14, HAT, { 1: p.cloth[1], 2: p.cloth[2], 3: p.cloth[3] }, .9) } else if (st === 'plate') { for (let j = 0; j < 9; j++) for (let i = -7; i < 8; i++) if (h2(i + 9, j) > j * .11 - .1) { const q = p.water[j < 3 ? 3 : j < 6 ? 2 : 1]; b.set(X + i, F - 1 - (8 - j) + 0, q, .8); e.set(X + i, F - 1 - (8 - j), q, .35) } for (let i = -6; i < 8; i += 4) b.rect(X + i, F - 19, 1, 19, p.rock[0]) } else { for (let t = 0; t < 6.3; t += .1) { b.set(X + Math.cos(t) * 6, F - 9 + Math.sin(t) * 6, GOLD[3]); b.set(X + Math.cos(t) * 6 * .4, F - 9 + Math.sin(t) * 6, GOLD[2]) } b.set(X, F - 9, p.flame[3]); e.rect(X - 1, F - 10, 3, 3, p.flame[2], .7); b.rect(X - 3, F - 2, 7, 2, GOLD[1]) } })
        else if (w === 2) { banner(b, x, f - 38, 14, 22); if (l) web(x - 27, f - 38, 1, 9) }
        else if (w === 3) { // twee kettingen met iets eraan
          chain(b, x - 12, f - 42, 14); chain(b, x + 13, f - 42, 9)
          if (st === 'plate') for (const [gx, gy, r] of [[x - 3, f - 24, 9], [x + 12, f - 18, 6]]) for (let j = -r - 2; j <= r + 2; j++) for (let i = -r - 2; i <= r + 2; i++) { const d = Math.hypot(i, j), a = Math.atan2(j, i); if (d < r + (Math.cos(a * 8) > .2 ? 2 : 0) && d > r * .38) b.set(gx + i, gy + j, pick(p.wall, d > r - 1.5 ? (i + j < 0 ? .95 : .5) : d < r * .55 ? .3 : .68, gx + i, gy + j, .2)) }
          else { b.rect(x - 14, f - 28, 5, 3, IRON[2]); b.rect(x - 14, f - 28, 5, 1, IRON[3]); b.set(x - 14, f - 25, IRON[2]); b.set(x - 10, f - 25, IRON[2]) }
        } else { // muurrelief: hoed, paddenstoel, vlok, hamer of maan
          for (let j = -9; j <= 9; j++) for (let i = -9; i <= 9; i++) { const d = Math.hypot(i, j); if (d < 9.6) { let v = d > 8.2 ? (i + j < 0 ? .95 : .25) : .36; if (st === 'marble') { const q = Math.hypot(i - 3, j + 2); if (d < 7 && q > 5) v = .98 } else if (st === 'ice') { if (d < 7.5 && (Math.abs(i) < 1 || Math.abs(j) < 1 || Math.abs(Math.abs(i) - Math.abs(j)) < 1)) v = .95 } b.set(x + i, f - 27 + j, pick(p.wall, v, x + i, f - 27 + j, .2)) } }
          if (st !== 'marble' && st !== 'ice') b.spr(x - 4, f - 30, HAT, { 1: p.wall[2], 2: p.wall[4], 3: p.wall[5] })
        }
      }
      beam(70, f - 45, 21, 5); beam(459, f - 45, 29, 5)
      // lampen
      for (const x of TORCH) { const y = f - 29; A.torches.push({ x, y, lane: l })
        if (st === 'cobble') { b.rect(x - 1, y + 2, 3, 5, p.trim[3]) } else if (st === 'marble') { b.rect(x - 4, y + 5, 9, 2, GOLD[3]); b.rect(x - 4, y + 5, 9, 1, GOLD[4]); b.rect(x - 1, y + 7, 3, 4, GOLD[2]) } else { b.rect(x - 3, y + 2, 7, 3, IRON[3]); b.rect(x - 3, y + 2, 7, 1, IRON[4]); b.rect(x - 2, y + 5, 5, 2, IRON[1]); b.rect(x - 1, y + 7, 3, 5, WOOD[2]); b.rect(x - 1, y + 7, 1, 5, WOOD[4]) } }
      // vloer: dikke lichte rand
      const x1 = l === 2 ? W : 500
      for (let x = 58; x < x1; x++) { if (x < 68 || (x >= 486 && l < 2)) { const v = x % 5 === 0 ? .2 : .75; b.set(x, f, WOOD[5]); b.set(x, f + 1, pick(WOOD, v, x, 0, 0)); b.set(x, f + 2, WOOD[1]); b.mul(x, f + 3, .6); continue }
        const q = Math.floor((x + l * 9) / 19), j0 = (x + l * 9) % 19, r = h2(q, l + seed)
        for (let j = 0; j < 9; j++) { let v = j === 0 ? 1 : j === 1 ? .82 : j < 7 ? .46 + (r - .5) * .2 - j * .02 : j === 7 ? .16 : 0; if (j > 1 && j0 === 0) v = .05; else if (j > 1 && j0 === 1) v += .12; if (j === 0 && j0 === 0) v = .7; if (j === 2) v += .06; b.set(x, f + j, pick(p.floor, v, x, f + j, .2)) }
        e.set(x, f, p.floor[4], .26); e.set(x, f + 1, p.floor[3], .16)
        for (let j = 9; j < 12; j++) if (at(x, f + j) === 0) b.mul(x, f + j, .45 + (j - 9) * .18)
        if (st === 'cobble' || st === 'ice') { const n = Math.floor(Math.pow(vn(x / 3.1, l * 7 + seed), 2.4) * (st === 'ice' ? 10 : 8)); for (let j = 1; j < n; j++) b.set(x, f + j, st === 'ice' ? p.floor[j < n - 2 ? 5 : 4] : p.floor[j === 1 ? 4 : j < n - 1 ? 3 : 2]) }
        if (st === 'plate' && j0 > 5 && j0 < 14 && j0 % 2 && q % 3 === 0) for (let j = 3; j < 6; j++) { b.set(x, f + j, p.water[2]); e.set(x, f + j, p.water[2], .55) }
        if (st === 'marble' && j0 > 7 && j0 < 13) { const d = Math.abs(j0 - 10) + Math.abs(4 - 0); void d; for (let j = 2; j < 7; j++) if (Math.abs(j0 - 10) + Math.abs(j - 4) < 3) b.set(x, f + j, GOLD[Math.abs(j0 - 10) + Math.abs(j - 4) === 0 ? 5 : 3]) }
        if (st === 'brick' && r > .8 && j0 > 9) for (let j = 0; j < 2; j++) if (h2(x, j) > .6) b.set(x, f + j + 1, p.floor[2])
      }
      // gruis en kleine spullen langs de vloer, alleen bij de pilaren
      for (const px of PIL) for (let q = 0; q < 7; q++) { const s = rnd(), x = px + Math.round((rnd() - .5) * 28), z = 1 + Math.round(rnd() * 2); if (Math.abs(x - px) < 6) continue; b.rect(x, f - z, z + 1, z, p.trim[s > .5 ? 2 : 1]); b.rect(x, f - z, z, 1, p.trim[3]) }
      for (const [px, d] of PIL.filter(x => x > 94 && x < 454).filter((x, i) => i % 2 === 0).map((x, i) => [x, i ? -1 : 1])) { if (st === 'brick') { b.spr(px + d * 11 - 3, f - 8, SKULL, FACE); b.spr(px - d * 13 - 3, f - 3, BONEROW, FACE) } else if (st === 'cobble') { shroom(px + d * 10, f - 1, 5, l); shroom(px + d * 16, f - 1, 3, l) ; shroom(px - d * 11, f - 1, 4, l) } else if (st === 'ice') crystal(px + d * 11, f - 1, 7, 1, .7); else if (st === 'plate') { b.spr(px + d * 13 - 6, f - 7, ['4444444444..', '.22222222333', '...1221.....', '...1221.....', '..122221....', '.12222221...', '000000000...'], mapOf(IRON)) } else crystal(px + d * 11, f - 1, 5, 1, .8) }
      web(75, f - 38, 1, 8); if (st === 'brick') { web(475, f - 38, -1, 8); web(161, f - 38, -1, 10) }
      if (st === 'ice') for (let x = 98; x < 474; x++) { const c = laneCeil(x, l), n = Math.pow(vn(x / 2.6, l * 5), 3) * 10 | 0; for (let j = 0; j < n; j++) b.set(x, c + j, p.trim[j < n - 1 ? 4 : 5]) }
      if (st === 'cobble') for (let x = 98; x < 474; x++) { const c = laneCeil(x, l), n = vn(x / 5, l * 9) > .62 ? h2(x, l) * 12 | 0 : 0; if (x % 2) for (let j = 0; j < n; j++) b.set(x, c + j, p.floor[(j + x) % 3 ? 1 : 2]) }
      if (st === 'plate') A.falls.push({ x: 382 - l * 72 + 24, y: f - 40, h: 41, lane: l })
      A.drips.push({ x: 116 + l * 97, y: laneCeil(116 + l * 97, l), b: f, ph: rnd() * 5, lane: l }, { x: 402 - l * 60, y: laneCeil(402 - l * 60, l), b: f, ph: rnd() * 5, lane: l })
      for (let q = 0; q < 9; q++) A.glints.push({ x: 100 + rnd() * 370 | 0, y: f - 6 - rnd() * 34 | 0, k: 'glint', lane: l, ph: rnd() * 7 })
    }
    // ---------- schatzaal ----------
    { // ribben van het gewelf
      for (const q of [.55, .8]) for (let x = 490; x < 640; x++) { const t = Math.abs(x - CX) / (81 * q); if (t < 1) { const y = Math.round(178 - 66 * q * Math.pow(1 - Math.pow(t, 1.75), .72)) - Math.round((1 - q) * 8); if (at(x, y) === 3) { b.set(x, y, p.wall[5]); b.set(x, y + 1, p.wall[3]); b.set(x, y + 2, p.wall[0]) } } }
      // rozetraam
      const wy = 155, R = 27
      for (let j = -R - 5; j <= R + 5; j++) for (let i = -R - 5; i <= R + 5; i++) { const d = Math.hypot(i, j), a = Math.atan2(j, i), X = CX + i, Y = wy + j; if (d > R + 4.5) continue
        if (d > R) { const q = Math.floor((a + 3.15) * 3.82), v = .60 - (i + j) / 90 + (h2(q, 8) - .5) * .2; b.set(X, Y, pick(p.trim, d > R + 3.6 ? .05 : Math.abs((a + 3.15) * 3.82 % 1) < .13 ? .2 : d < R + 1.2 ? v - .25 : v + .1, X, Y, .2)); continue }
        const seg = (a / (Math.PI / 6) + 12.5) % 1, petal = Math.cos(a * 6), lead = d > R - 1.5 || Math.abs(d - 7) < .8 || (d > 7 && Math.abs(((a / (Math.PI / 6)) % 1 + 1) % 1 - .5) < .55 / (d * .52)) || Math.abs(d - 17 - petal * 2.4) < .75
        const id = d < 7 ? 3 : d < 17 + petal * 2.4 ? (Math.floor(a / (Math.PI / 6) + 12.5) % 2 ? 0 : 1) : (Math.floor(a / (Math.PI / 6) + 12.5) % 3 === 0 ? 2 : Math.floor(a / (Math.PI / 6) + 12.5) % 3 === 1 ? 4 : 0); void seg
        const c = p.glass[id], sh = .78 + (h2(X >> 1, Y >> 1) - .5) * .3 - (i + j) / 130; b.set(X, Y, lead ? p.rock[0] : c.map(z => z * sh)); if (!lead) e.set(X, Y, c.map(z => Math.min(255, z * sh * 1.1)), .5)
      }
      b.spr(CX - 4, wy - 3, HAT, { 1: p.rock[1], 2: p.rock[1], 3: p.rock[2] }); for (let j = 0; j < 6; j++) for (let i = 0; i < 8; i++) if (HAT[j][i] !== '.') { const k = e.i(CX - 4 + i, wy - 3 + j); e.d[k + 3] = 0 }
      // maanlicht: brede stroken naar de troon
      for (let y = wy + 14; y < 296; y++) for (let x = 500; x < 636; x++) { const t = (y - wy) / 141, cx = CX - 4 - t * 10, w = 20 + t * 24, d = (x - cx) / w; if (Math.abs(d) < 1 && at(x, y) === 3) { const s = Math.abs(d * 3 % 1) < .16 ? .3 : 1, a = (1 - Math.abs(d)) * (1 - t * .55) * .15 * s; const g = Math.floor(a * 48 + bay(x, y) * .8 + .3) / 48; if (g > 0) e.d[e.i(x, y) + 3] || e.set(x, y, p.beam, g) } }
      pillar(502, 172, 296, 13, true); pillar(630, 172, 296, 13, true)
      ladder(492, 160, 296)
      for (const f of [160, 228]) for (let x = 486; x < 502; x++) { b.set(x, f, WOOD[5]); b.set(x, f + 1, WOOD[x % 5 ? 3 : 1]); b.set(x, f + 2, WOOD[1]) }
      // troon, breder dan Gloop zodat je hem herkent
      const T = p.cloth; for (let y = 226; y < 296; y++) { const t = (y - 226) / 70, w = Math.round(y < 240 ? 15 + (y - 226) * .8 : 26); for (let i = -w; i <= w; i++) { const X = CX + i, ed = w - Math.abs(i); let c; if (ed < 1) c = GOLD[0]; else if (ed < 5) c = GOLD[ed === 1 ? 4 : ed === 4 ? 1 : i < 0 ? 3 : 2]; else { const tx = ((i + 60) % 10) - 5, ty = ((y + (Math.floor((i + 60) / 10) & 1) * 5) % 10) - 5; c = pick(T, .46 - (tx + ty) * .035 - t * .12 + (Math.abs(tx) + Math.abs(ty) > 7 ? -.15 : 0), X, y, .2); if (!tx && !ty) c = GOLD[4] } b.set(X, y, c) } }
      for (let i = -15; i <= 15; i++) { const h = Math.round(5 - Math.abs(i) * .22); for (let j = 0; j <= h; j++) b.set(CX + i, 226 - j, GOLD[j === h ? 5 : j === 0 ? 1 : 3]) }
      for (const [x, y] of [[-23, 239], [23, 239], [0, 219]]) { b.spr(CX + x - 2, y - 5, ['.030.', '03530', '03430', '02320', '.020.'], mapOf(GOLD)) }
      b.spr(CX - 1, 222, ['.3.', '343', '.1.'], { 1: T[1], 3: T[3], 4: T[4] })
      for (const s of [-1, 1]) { b.rect(CX + s * 30 - 4, 272, 9, 24, GOLD[1]); b.rect(CX + s * 30 - 3, 272, 6, 24, GOLD[2]); b.rect(CX + s * 30 - 3, 274, 2, 22, GOLD[3]); b.rect(CX + s * 30 - 5, 269, 11, 4, GOLD[3]); b.rect(CX + s * 30 - 5, 269, 11, 1, GOLD[5]); b.rect(CX + s * 30 - 5, 272, 11, 1, GOLD[0]) }
      // planken voor de hartenkisten
      for (const y of [229, 245]) { b.rect(584, y, 46, 3, WOOD[2]); b.rect(584, y, 46, 1, WOOD[5]); b.rect(584, y + 2, 46, 1, WOOD[0]); for (let i = 0; i < 46; i++) b.mul(584 + i, y + 3, .7); for (const x of [588, 624]) b.spr(x, y + 3, ['332', '32.', '2..'], mapOf(IRON)) }
      // vloer: loper en podium in het voorvlak
      for (let x = 500; x < 640; x++) { const d = Math.abs(x - CX); if (d < 56) { b.set(x, 296, T[4]); b.set(x, 297, T[3]); b.set(x, 298, T[1]); b.set(x, 299, GOLD[3]) } if (d < 34) { for (let y = 296; y < 305; y++) b.set(x, y, pick(p.trim, y === 300 || y === 296 ? 1 : y === 299 || y === 304 ? .1 : .6 - (y - 296) * .02, x, y, .2)); if (d < 16) for (let y = 296; y < 305; y++) b.set(x, y, d > 14 ? GOLD[3] : pick(T, y === 296 || y === 300 ? .95 : y === 299 || y === 304 ? .2 : .55, x, y, .2)) } }
      for (let x = 500; x < 634; x++) for (let y = 298; y < 305; y++) { const k = e.i(x, y); e.d[k + 3] = 0 }
      for (const x of [530, 602]) { const y = 203; A.torches.push({ x, y, lane: -1 }); b.rect(x - 3, y + 2, 7, 3, GOLD[2]); b.rect(x - 3, y + 2, 7, 1, GOLD[5]); b.rect(x - 2, y + 5, 5, 1, GOLD[1]); b.rect(x - 1, y + 6, 3, 5, GOLD[2]) }
      candle(516, 295, 9, -1); candle(520, 295, 6, -1); candle(524, 295, 4, -1); web(636, 176, -1, 13)
      for (let q = 0; q < 6; q++) A.glints.push({ x: 520 + rnd() * 100 | 0, y: 190 + rnd() * 50 | 0, k: 'glint', lane: -1, ph: rnd() * 7 })
    }
    A.drips.push({ x: 43, y: 100, b: 296, ph: 2, lane: -1 }, { x: 300, y: 322, b: WATER, ph: 1, lane: -1 })
    // wapperende vaandels in de zaal
    const flags = [0, 1, 2, 3].map(k => { const f = new Buf(-12, -3, 24, 46); banner(f, 0, 0, 16, 40, j => Math.round(Math.sin(k * Math.PI / 2 + j * .13) * j * .035)); return f.canvas() })
    // de achterwand is op plekken ingestort: daar kijk je de diepte in
    for (let l = 0; l < 3; l++) { const f = L[l], PX = pilOf(l), op = OPEN[name][l]; for (let y = f - 46; y < f; y++) for (let x = 74; x < 476; x++) { if (at(x, y) !== 1) continue
      const c = Math.floor((x - 94) / 72); if (!op.includes(c)) continue
      const L1 = op.includes(c - 1) && !PX.includes(94 + 72 * c) ? 99 : x - 94 - 72 * c, R1 = op.includes(c + 1) && !PX.includes(166 + 72 * c) ? 99 : 166 + 72 * c - x
      const jag = Math.floor(vn(x / 4 + 9, y / 3 + l * 9) * 2.99) * 1.5, side = Math.min(L1, R1) - 9 - jag - vn(y / 8, x < 300 ? 5 : 7) * 3, top = pl.inn[(y - Y0) * W + x] - 4.5 - vn(x / 7, l + 30) * 3, sill = f - y - 7 - Math.round(vn(x / 6, l * 4 + 60 + seed) * 5) - (Math.min(L1, R1) < 22 ? (22 - Math.min(L1, R1)) * .35 : 0), d = Math.min(side, top, sill); if (d < -3.2) continue
      const o = b.i(x, y); if (d > 0) { b.d[o + 3] = 0; e.d[e.i(x, y) + 3] = 0 } else if (d > -1.3) b.set(x, y, pick(p.wall, sill === d ? 1 : R1 < L1 ? .9 : .5, x, y, .2)); else b.mul(x, y, sill === d ? .8 : .55) } }
    // dichte gangen: ingestort, dichtgespijkerd, met een hangslot
    const open = b.canvas(), glow = e.canvas(), closed = [0, 1, 2].map(l => { const f = L[l], c = new Buf(68, f - 48, 420, 49)
      for (let y = f - 48; y < f; y++) for (let x = 68; x < 488; x++) { if (at(x, y) === 0 || (at(x, y) === 3 && x > 486)) continue; const s = b.i(x, y), ct = laneCeil(x, l), hole = !b.d[s + 3]
        c.set(x, y, hole ? p.rock[0].map(v => v * .5) : [b.d[s] * .36, b.d[s + 1] * .36, b.d[s + 2] * .44])
        const up = 9 + Math.pow(vn(x / 34, l * 3 + seed), 1.5) * 58 + vn(x / 6, l) * 5, dn = 1 + vn(x / 31, l * 7 + 50) * 12 + vn(x / 4, 3) * 3
        const seal = x < 77 || x >= 475, h = f - y
        if (seal) { const r = (y - f + 60) / 6 | 0, q = (x + (r & 1) * 5) % 10; c.set(x, y, pick(p.trim, (y - f + 60) % 6 === 0 || q === 0 ? .06 : (y - f + 60) % 6 === 1 ? .62 : .36 + (h2((x + (r & 1) * 5) / 10, r) - .5) * .2, x, y, .3)) } else if (h < up || y - ct < dn) { const g = cell(x + seed, y + l * 31, 15, 11), edge = h < up && up - h < 2 + g.id * 2; c.set(x, y, pick(p.rock, (g.e < .13 ? .02 : .40 + (g.id - .5) * .34 - (g.dx + g.dy * 1.2) * .42) * (h < up ? .62 + .38 * Math.min(1, h / up + .2) : .8) + (edge && g.e > .13 ? .20 : 0), x, y, .4)) } }
      const B2 = (x0, y0, x1, y1) => { const n = Math.abs(x1 - x0); for (let i = 0; i <= n; i++) { const X = Math.round(x0 + (x1 - x0) * i / n), Y = y0 + (y1 - y0) * i / n; for (let k = -4; k < 5; k++) { const v = k === -4 ? .9 : k === 4 ? .04 : k === 3 ? .2 : .52 - k * .04 + (vn(i / 9, k * 2.1 + x0) - .5) * .4; if ((i < 2 || i > n - 2) && Math.abs(k) > 2) continue; c.set(X, Y + k, pick(WOOD, v, X, 0, .1)) } for (let k = 5; k < 8; k++) c.mul(X, Y + k, .55) } for (const i of [4, n - 5]) { const X = x0 + Math.sign(x1 - x0) * i, Y = Math.round(y0 + (y1 - y0) * i / n); c.rect(X, Y - 1, 2, 2, IRON[4]); c.set(X + 1, Y, IRON[1]) } }
      for (const [q, x] of [[0, l === 1 ? 84 : 138], [1, l === 1 ? 304 : 364]]) { B2(x, f - 9 - q * 2, x + 92, f - 31); B2(x + 4, f - 34 + q * 3, x + 96, f - 12) }
      for (let q = 0; q < 24; q++) { const x = (l === 1 ? 180 : 246) + q * 5, y = f - 26 + Math.round(Math.sin(q / 23 * Math.PI) * 5); if (q & 1) c.rect(x, y, 5, 1, IRON[3]); else { c.rect(x, y - 1, 5, 3, IRON[3]); c.rect(x, y - 1, 5, 1, IRON[4]); c.rect(x + 1, y, 3, 1, IRON[0]) } } // ketting met slot
      const X = l === 1 ? 242 : 308, Y = f - 22; for (let i = -6; i <= 6; i++) for (let j = -9; j < 0; j++) { const d = Math.hypot(i, j * .8); if (d < 6.4 && d > 3.6) c.set(X + i, Y + j, IRON[i < 0 ? 4 : 2]) } for (let j = 0; j < 14; j++) for (let i = -9; i <= 9; i++) if (!((j === 0 || j === 13) && Math.abs(i) === 9)) c.set(X + i, Y + j, GOLD[Math.abs(i) === 9 || j === 13 ? 0 : j === 0 ? 5 : i < -4 ? 4 : i < 5 ? 3 : 2]); c.rect(X - 1, Y + 4, 3, 3, GOLD[0]); c.rect(X, Y + 6, 1, 4, GOLD[0])
      return c.canvas() })
    const fr = new Buf(0, Y0, W, HH), D = [p.rock[0].map(v => v * .8), p.rock[0], p.rock[2]]
    for (const [x, y, n] of [[26, 92, 40], [610, 92, 42]]) for (let j = 0; j < n; j++) { const X = x + Math.round(Math.sin(j / 9 + x) * 2), w = 3 - (j / n * 3 | 0); fr.rect(X, y + j, w, 1, D[0]); fr.set(X, y + j, D[2]) }
    for (let y = Y0; y < 108; y++) for (let x = 486; x < W; x++) { const h = (3 + vn(x / 11, 31) * 8) * H.clamp((x - 490) / 30, 0, 1); if (y - Y0 < h) fr.set(x, y, D[y - Y0 > h - 1.5 ? 2 : 0]) }
    // plassen op de vloer: het beeld spiegelt hierin (10-gl.js), hier alleen de glans
    A.pud = []; for (let l = 0; l < 3; l++) for (const x of [[202, 418], [130, 346], [214, 440]][l]) A.pud.push([x + (seed % 5) * 4 - 8, L[l], 15 + (x + seed) % 7])
    return { p, A, open, glow, closed, front: fr.canvas(), flags }
  }
  // ---------- losse beelden ----------
  let shared = null
  const hoards = () => [0, 1, 2, 3, 4, 5].map(s => { // munten stapelen van achter naar voren
    const w = [12, 18, 23, 28, 33, 36][s], h = [5, 12, 20, 28, 36, 44][s], b = new Buf(570, 240, 70, 57), r = H.rng(5 + s), top = x => h * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(x) / w, 1.7)), .9)
    for (let x = -w; x <= w; x++) for (let j = 0; j < top(x); j++) b.set(612 + x, 295 - j, GOLD[1])
    for (let j = h; j >= 0; j--) for (let q = 0; q < w * .8; q++) { const x = (r() * 2 - 1) * w; if (top(x) < j) continue; const X = Math.round(612 + x - 2), Y = 293 - j, lit = .5 - x / w * .4 + (vn((612 + x) / 6, j / 5 + 30) - .5) * .75 + (r() - .5) * .2, k = lit > .72 ? 1 : lit > .36 ? 0 : -1; b.spr(X, Y, r() > .3 ? ['.443.', '43332', '.110.'] : ['.4.', '343', '343', '.1.'], { 0: GOLD[0], 1: GOLD[1], 2: GOLD[2 + Math.min(0, k)], 3: GOLD[3 + Math.min(0, k)], 4: GOLD[4 + (k > 0 ? 1 : k < 0 ? -1 : 0)] }) }
    const gem = (x, y, c) => b.spr(x, y, ['.343.', '34432', '.332.', '..1..'], mapOf(ramp(c)))
    if (s > 0) gem(600, 288, '3a0a30 7a1444 d82c5c ff6f84 ffd0d0'); if (s > 1) { b.spr(616, 296 - Math.round(top(6)) - 4, ['5...5...5', '35.353.53', '354353453', '333333333', '112212211'], mapOf(GOLD)); gem(620, 286, '0c2450 144a90 2a8ae0 78ccff e0faff') }
    if (s > 2) { gem(592, 289, '0a3a2c 12704a 26b868 7cf09a e0ffd8'); b.spr(600, 296 - Math.round(top(-12)) - 6, ['45543', '34432', '.332.', '..3..', '..2..', '.232.'], mapOf(GOLD)) }
    if (s > 3) { b.line(630, 262, 622, 280, IRON[4]); b.line(631, 262, 623, 280, IRON[2]); b.line(625, 268, 633, 271, GOLD[4]); gem(606, 280, '3a1a66 6a34b0 a868f0 dcb0ff ffffff') }
    if (s > 4) { gem(612, 268, '3a0a30 7a1444 d82c5c ff6f84 ffd0d0'); gem(584, 290, '0c2450 144a90 2a8ae0 78ccff e0faff') }
    const pts = []; for (let q = 0; q < 14; q++) { const x = (r() * 2 - 1) * w * .85; pts.push([612 + x | 0, 294 - r() * top(x) * .95 | 0, r() * 9]) }
    return { c: b.canvas(), pts }
  })
  function makeShared () {
    const flames = {}
    for (const [n, f] of [...H.BIOMES.map(b => [b, P[b].flame]), ['crypt2', P.crypt.flame], ['forge2', P.forge.flame], ['frost2', P.crypt.flame], ['fungal2', ramp('c03a90 f070b8 ffb8dc fff0fa')], ['moon2', ramp('5a48e0 9a8cff d4d0ff ffffff')]]) { const orb = /fungal|moon/.test(n); flames[n] = Array.from({ length: 8 }, (_, k) => { const b = new Buf(0, 0, 13, 17)
      for (let y = 0; y < 17; y++) for (let x = 0; x < 13; x++) { let v
        if (orb) { const r = 4.6 + Math.sin(k * Math.PI / 4) * .5; v = n[0] === 'f' ? (y < 11 && y > 3 ? 1.1 - Math.hypot((x - 6) / 1.2, (y - 10) * .8) / (r + .4) : -1) : 1.1 - Math.hypot(x - 6, y - 10) / r; if (v > .08) b.set(x, y, f[v > .75 ? 3 : v > .5 ? 2 : v > .25 ? 1 : 0]) } else { const t = (15 - y) / 14, sway = Math.sin(k * Math.PI / 4 + t * 4) * t * 2.2, w = 4.6 * Math.pow(Math.max(0, 1 - t), .7) * (.55 + Math.min(1, t * 4) * .45) * (1 + Math.sin(k * 2.2 + t * 7) * .13); v = t < 0 || w <= 0 ? -1 : 1 - Math.abs(x - 6 - sway) / w - t * .35; if (v > 0) b.set(x, y, f[v > .62 ? 3 : v > .40 ? 2 : v > .18 ? 1 : 0]) } }
      return b.canvas() }) }
    const mk = (rows, m) => { const b = new Buf(0, 0, rows[0].length, rows.length); b.spr(0, 0, rows, m); return b.canvas() }
    const flip = c => { const g = H.mk(c.width, c.height); g.scale(-1, 1); g.drawImage(c, -c.width, 0); return g.canvas }
    const crit = (a, b, r) => { const m = mapOf(r), q = [mk(a, m), mk(b, m)]; return [q, q.map(flip)] }
    const ratA = ['......11..', '....122231', '0.12223342', '.0122222..', '..1..1.1..'], ratB = ['......11..', '.0..122231', '0.12223342', '..122222..', '...1..1...']
    const snA = ['...1221.4.', '..123321.4', '..1322313.', '.11233133.', '3333333333'], salA = ['.......22.', '0....23331', '.12333342.', '..1.2..1..'], salB = ['.......22.', '.0...23331', '0.2333342.', '.1..2.1...']
    shared = { flames, hoards: hoards(), chest: mk(CHEST, { ...mapOf(WOOD), 5: GOLD[3], 6: GOLD[5] }), chestX: mk(CHESTO, { 0: WOOD[0], 1: WOOD[1], 2: WOOD[2], 5: WOOD[1] }),
      crit: { crypt: crit(ratA, ratB, ramp('4a3a58 5e4a68 7e6880 a08aa0 ffd8d8')), frost: crit(ratA, ratB, ramp('7a98bc 8fb0d0 c4dcec f4fcff 28406c')), fungal: crit(snA, snA, ramp('4a2a50 7a3a70 b05a90 e8a0b0 f4f0c0')), forge: crit(salA, salB, ramp('6a1a20 a02a20 e05a24 ffa238 fff0a0')), moon: crit(ratA, ratB, ramp('5058a0 6a74bc 98a2dc d4daf8 ffffff')) } }
    { const b = new Buf(0, 0, 20, 36); for (let y = 0; y < 36; y++) for (let x = 0; x < 20; x++) { const d = Math.pow(Math.abs(x - 9.5) / 9.5, 2.4) + Math.pow(Math.abs(y - 18) / 18, 4); if (d < 1) b.set(x, y, [0, 0, 0], d < .7 ? .95 : .55) } shared.hole = b.canvas() }
    shared.caps = {}
    for (const r of [3, 4, 5, 9]) shared.caps[r] = [0, 1, 2].map(k => { // paddenstoelhoed in drie adems
      const c = P.fungal.cloth, w = r + (k > 0 ? 1 : 0), h = Math.round(r * .9) + (k === 2 ? 1 : 0), b = new Buf(-r - 2, -r - 2, r * 2 + 5, r + 5), g = new Buf(-r - 2, -r - 2, r * 2 + 5, r + 5)
      for (let y = -h; y <= 1; y++) for (let x = -w; x <= w; x++) { const d = Math.hypot(x / (w + .3), (y - 1) / (h + 1.3)); if (d <= 1) { const v = .72 - (x / w) * .28 + (-y / h) * .3 - (d > .84 ? .5 : 0); b.set(x, y, y === 1 ? P.fungal.flame[2] : pick(c, v, x, y, .3)); if (y === 1) g.set(x, y, P.fungal.flame[1], .8); else if ((x * 3 + y * 5 + 60) % 11 === 0 && d < .75) { b.set(x, y, c[4]); g.set(x, y, c[4], .7) } else g.set(x, y, pick(c, v, x, y, .3), .34) } }
      return [b.canvas(), g.canvas()] })
    // bordje met drie pijlen: aan en uit, en de hendel
    shared.sign = [0, 1].map(on => { const b = new Buf(0, 0, 25, 13); b.rect(0, 0, 25, 13, WOOD[0]); b.rect(1, 1, 23, 11, on ? rgb('17402f') : rgb('33273f')); b.rect(1, 1, 23, 1, on ? GOLD[4] : IRON[2]); b.rect(1, 11, 23, 1, on ? GOLD[2] : IRON[1]); b.rect(1, 1, 1, 11, on ? GOLD[3] : IRON[2]); b.rect(23, 1, 1, 11, on ? GOLD[2] : IRON[1]); return b.canvas() })
    shared.chev = ['8cff9a', 'e8ffd0', 'ffc23c', 'fff6c4'].map(c => mk(['11..', '111.', '.111', '..11', '.111', '111.', '11..'], { 1: rgb(c) }))
    shared.stop = mk(['11.....11', '.11...11.', '..11.11..', '...111...', '..11.11..', '.11...11.', '11.....11'], { 1: rgb('8a4356') })
  }
  // ---------- toestand ----------
  let cur = null, name = '', comp = null, compE = null, compN = -1, gate = [1, 1, 1], lever = [0, 0, 0], lastT = 0, frontDt = 0
  const compose = n => {
    compN = n; comp ||= H.mk(W, HH); compE ||= H.mk(W, HH)
    comp.clearRect(0, 0, W, HH); comp.drawImage(cur.open, 0, 0); compE.clearRect(0, 0, W, HH); compE.drawImage(cur.glow, 0, 0)
    for (let l = n; l < 3; l++) { comp.drawImage(cur.closed[l], 68, L[l] - 48 - Y0); compE.clearRect(68, L[l] - 48 - Y0, 418, 57) }
  }
  const world = b => { const c = bake(b); c.view = H.wereld?.bake(b); return c }
  const setBiome = b => { if (!P[b]) b = 'crypt'; name = b; if (!shared) makeShared(); cur = H.bakker ? H.bakker.get('dungeon', b) : world(b); cur.p = P[b]; H.wereld?.setup(b); compN = -1; const p = P[b]; H.env = { ambient: p.ambient, sky: p.sky, fog: p.fog, fogAmt: p.fogAmt, grade: p.grade, puddles: cur.A.pud } }
  const R = Math.round
  // gevaar per hoofdstuk
  const hazard = (ctx, emi, S, T) => {
    const hz = S.hazard; if (!hz) return -1
    const kind = String(hz.kind || ''), warn = typeof hz.warn === 'number' ? hz.warn > 0 : !!hz.warn, lane = hz.lane ?? (hz.slot != null ? Math.floor(hz.slot / 5) : S.route || 0), f = L[lane] || L[0], fl = Math.floor(T * 5) & 1
    if (/spore|shroom|fung/.test(kind)) {
      const q = hz.slot != null ? H.slotPos(hz.slot) : { x: 274, y: f }, k = [0, 1, 2, 1][Math.floor(T * (warn ? 9 : 5)) & 3], c = shared.caps[9][k], x = q.x - 11, y = q.y - 30 - (Math.floor(T * 5) % 6 === 0 ? 1 : 0)
      ctx.fillStyle = css(P.fungal.trim[4]); ctx.fillRect(q.x - 2, q.y - 20, 4, 20); ctx.fillStyle = css(P.fungal.trim[2]); ctx.fillRect(q.x + 1, q.y - 20, 1, 20)
      ctx.drawImage(c[0], x, y); emi.drawImage(c[1], x, y)
      emi.fillStyle = warn ? '#ffd0f0' : '#a8f7b0'; for (let i = 0; i < (warn ? 14 : 10); i++) { const a = H.hash(i + 3) * 6.28, r = (T * (warn ? 14 : 9) + H.hash(i) * 20) % 20; emi.fillRect(R(q.x + Math.cos(a) * r), R(q.y - 24 - r * .6 + Math.sin(a) * 4), 1, 1) }
      const rr = 13 + (T * 9 % 9 | 0); emi.fillStyle = css(P.fungal.glow2.map(v => v * 255 | 0), 1 - (rr - 13) / 9); for (let i = 0; i < 20; i++) emi.fillRect(R(q.x + Math.cos(i * .314) * rr), R(q.y - 23 + Math.sin(i * .314) * rr * .8), 1, 1) // rijp: klik mij
      if (warn && fl) { emi.fillStyle = '#ffb0e4'; emi.fillRect(q.x - 10, q.y - 18, 20, 1) }
      return -1
    }
    if (/lava|forge|wave/.test(kind)) {
      const w = P.forge.water
      if (warn) { // gloeiende voeg en opspattende vonken
        for (let x = 74; x < 484; x += 4) { emi.fillStyle = css(w[((x >> 2) + Math.floor(T * 10)) % 3 ? 1 : 2]); emi.fillRect(x, f + 1, 3, fl ? 3 : 2) }
        emi.fillStyle = css(w[3]); for (let i = 0; i < 22; i++) { const u = (T * .9 + H.hash(i)) % 1; emi.fillRect(80 + R(H.hash(i + 40) * 400), R(f - u * 16), 1, 2) }
        H.light(277, f - 8, 230, P.forge.glow, fl ? 1.25 : .7)
      } else {
        const x1 = hz.x != null ? hz.x : Math.min(486, 68 + Math.max(0, hz.t || 0) * 210), x0 = Math.max(68, 68 + (hz.t || 0) * 210 - 120)
        for (let x = R(x0); x < x1; x += 2) { const u = (x - x0) / Math.max(1, x1 - x0), h = R(3 + u * u * 15 + Math.sin(x * .16 - T * 12) * 2); ctx.fillStyle = emi.fillStyle = css(w[1]); emi.fillRect(x, f - h, 2, h); emi.fillStyle = css(w[2]); emi.fillRect(x, f - h, 2, Math.max(1, h >> 1)); emi.fillStyle = css(w[3]); emi.fillRect(x, f - h, 2, 1) }
        emi.fillStyle = css(w[3]); for (let i = 0; i < 9; i++) emi.fillRect(R(x1 + H.hash(i + Math.floor(T * 12)) * 12 - 6), R(f - 8 - H.hash(i * 7 + Math.floor(T * 12)) * 18), 2, 2)
        H.light(x1 - 10, f - 10, 90, P.forge.glow, 1.3)
      }
      return lane
    }
    // maan: gangen gloeien voordat ze wisselen
    for (let l = 0; l < (S.lanesOpen || 1); l++) { if (hz.lane != null && hz.lane !== l && hz.lane2 !== l) continue; const y = L[l], g = P.moon.flame, a = warn ? (fl ? .9 : .45) : .7; emi.globalAlpha = a; emi.fillStyle = css(g[1]); emi.fillRect(68, y + 1, 418, 2); emi.fillStyle = css(g[2]); for (let x = 74 + Math.floor(T * 40) % 24; x < 484; x += 24) { emi.fillRect(x, y - 2, 6, 2); emi.fillRect(x + 2, y - 4, 2, 6) } emi.fillStyle = css(g[3]); for (let i = 0; i < 16; i++) { const u = (T * .5 + H.hash(i + l * 20)) % 1; emi.fillRect(R(80 + H.hash(i * 3 + l) * 396), R(y - u * 40), 1, 2) } emi.globalAlpha = 1 }
    return -1
  }
  function drawBack (ctx, emi) {
    if (!cur) setBiome(H.biome())
    const S = H.S || {}, T = H.t, n = H.clamp(S.lanesOpen || 1, 1, 3), p = cur.p, A = cur.A, dt = H.clamp(T - lastT, 0, .1); lastT = T; frontDt = dt
    if (compN !== n) compose(n)
    if (cur.view) { H.wereld.behind(ctx, emi, cur.view, name, T, dt, S); emi.globalCompositeOperation = 'destination-out'; emi.drawImage(comp.canvas, 40, 0, 460, 212, 40, 92, 460, 212); emi.globalCompositeOperation = 'source-over' }
    ctx.drawImage(comp.canvas, 0, Y0); emi.drawImage(compE.canvas, 0, Y0)
    for (let l = n; l < 3; l++) for (let i = 0; i < 3; i++) { const u = (T * .11 + H.hash(l * 9 + i)) % 1; if (u > .55 || u % .19 < .012) continue; const x = [150, 300, 440][i] - l * 12 + R(Math.sin(T * .3 + i) * 3), y = L[l] - 30 + i * 3; emi.fillStyle = i === 1 ? '#ff8a6a' : '#ffd070'; emi.fillRect(x, y, 2, 2); emi.fillRect(x + 5, y, 2, 2) } // ogen achter de planken
    const fr = Math.floor(T * 10), ok = l => l < n
    // water of lava onderin
    emi.fillStyle = css(p.water[3], name === 'forge' ? .8 : .35)
    for (let i = 0; i < 16; i++) { const x = (H.hash(i) * 640 + T * (3 + i % 4)) % 640 | 0, y = WATER + (i * 7 % 20); if (cave(x) < WATER && cave(x + 8) < WATER) emi.fillRect(x, y, 5 + (Math.sin(T * 1.3 + i) * 3 | 0), 1) }
    // vaandels
    const fk = Math.floor(T * 3) & 3; ctx.drawImage(cur.flags[fk], 518, 146); ctx.drawImage(cur.flags[fk + 2 & 3], 590, 146)
    // paddenstoelen ademen
    for (const m of A.shrooms) if (ok(m.lane)) { const c = shared.caps[m.r][[0, 1, 2, 1][Math.floor(T * 1.8 + m.ph) & 3]]; ctx.drawImage(c[0], m.x - m.r - 2, m.y - m.r - 1); emi.drawImage(c[1], m.x - m.r - 2, m.y - m.r - 1) }
    // lavastraaltjes langs de muur
    for (const w of A.falls) if (ok(w.lane)) { emi.globalAlpha = .75; for (let j = 0; j < w.h; j += 3) { const v = Math.floor(j / 3 - T * 9) % 5; emi.fillStyle = css(p.water[v === 0 ? 3 : v === -2 ? 1 : 2]); emi.fillRect(w.x + (v === -1 ? 1 : 0), w.y + j, 2, 3) } emi.globalAlpha = 1; emi.fillStyle = css(p.water[3]); emi.fillRect(w.x - 1 - (fr & 1), w.y + w.h - 2, 4 + (fr & 1) * 2, 1) }
    // druppels
    ctx.fillStyle = css(p.trim[5]); emi.fillStyle = css(name === 'forge' ? p.water[3] : p.water[3], .7)
    for (const d of A.drips) if (d.lane < 0 || ok(d.lane)) { const u = (T + d.ph) % 4.2, y = d.y + (u < 1.4 ? 0 : (u - 1.4) * (u - 1.4) * 190); if (y < d.b - 1) emi.fillRect(d.x, y | 0, 1, u < 1.4 ? 1 : 3); else { const s = u - 1.4 - Math.sqrt((d.b - d.y) / 190); if (s < .25) { emi.fillRect(d.x - 1 - R(s * 12), d.b - 2 - R(s * 6), 1, 1); emi.fillRect(d.x + 1 + R(s * 12), d.b - 2 - R(s * 6), 1, 1) } } }
    // beestje
    { const l = n - 1, u = (T + 3) % 17, slow = name === 'fungal', c = shared.crit[name], a = 112, z = 214, k = slow ? (T * 3 % 204) / 102 : u < 4 ? u / 4 : u < 9 ? 1 : u < 13 ? 1 + (u - 9) / 4 : 2, back = k > 1, x = a + (back ? 2 - k : k) * (z - a), run = slow || (u < 4 || (u > 9 && u < 13)); ctx.drawImage(c[back ? 1 : 0][run ? Math.floor(T * (slow ? 2 : 11)) & 1 : 0], x | 0, L[l] - 5) }
    // spin aan een draad in de schacht en in de zaal
    for (const [x, y, q] of [[63, 97, 1], [548, 116, 2]]) { const d = 14 + Math.sin(T * .5 * q) * 7 | 0; ctx.fillStyle = css(p.trim[3], .5); ctx.fillRect(x, y, 1, d); ctx.fillStyle = css(p.rock[0]); ctx.fillRect(x - 1, y + d, 3, 3); const g = Math.floor(T * 4) & 1; ctx.fillRect(x - 3, y + d + g, 7, 1); ctx.fillRect(x - 2, y + d + 2 - g, 5, 1); emi.fillStyle = '#ff9a8a'; emi.fillRect(x, y + d + 1, 1, 1) }
    const lav = hazard(ctx, emi, S, T)
    // lampen
    const G = S.gloop, blow = H.wereld?.speed || 0, dk = 1 - (H.wereld?.mood.dark || 0) * .93, out = H.wereld?.mood.boss || 0
    A.torches.forEach((o, i) => { if (!(o.lane < 0 || ok(o.lane))) return
      const orb = name === 'moon' || name === 'fungal', near = G && !G.home && G.lane === o.lane ? Math.max(0, 1 - Math.abs(G.x - o.x) / 46) : 0, gust = near * Math.min(1, Math.abs(blow) / 70), im = shared.flames[o.lane >= 0 && i % 3 === 1 ? name + 2 : name][fr + i * 3 + (gust > .3 ? Math.floor(T * 22) : 0) & 7]
      emi.globalAlpha = .3 + .7 * dk
      if (gust > .15 && !orb) { const ln = Math.sign(blow) * gust * 6; for (let j = 0; j < 17; j += 2) emi.drawImage(im, 0, j, 13, 2, R(o.x - 6 + ln * Math.pow(1 - j / 17, 1.5)), o.y - 13 + j, 13, 2) } else emi.drawImage(im, o.x - 6, o.y - 13 - (gust > .15 ? 1 : 0)); emi.globalAlpha = 1
      const s = (orb ? 1 + Math.sin(T * 1.6 + i) * .06 : .94 + Math.sin(T * 9 + i * 2.1) * .05 + Math.sin(T * 23 + i) * .03) * (1 + gust * (orb ? .35 : .3 * Math.sin(T * 31))) * dk
      if (o.x !== 602 && s > .1 && (lav !== o.lane || i % 3 === 1)) H.light(o.x, o.y - 4, o.lane < 0 ? 62 : 88, i % 3 === 1 ? p.glow2 : p.glow, s * p.pw * (1 - out * .12))
      if (i % 4 === 0 || gust > .4) { const a = T * 2.3 + i; emi.fillStyle = css(p.flame[2], .6); emi.fillRect(R(o.x + Math.sin(a) * 9 + Math.sin(a * 2.7) * 4), R(o.y - 9 + Math.cos(a * 1.7) * 6), Math.floor(T * 14) & 1 ? 2 : 1, 1) } })
    ctx.fillStyle = css(IRON[0]); ctx.fillRect(60, 104, 5, 8); ctx.fillStyle = css(IRON[3]); ctx.fillRect(62, 100, 1, 4); emi.drawImage(shared.flames[name][fr + 5 & 7], 3, 6, 7, 8, 59, 104, 7, 8); H.light(61, 108, 64, p.glow, .7)
    H.light(CX, 172, 88, p.beam.map(v => v / 255), .9 * p.pw)
    // kaarsen, ijsglinster, maanstof
    for (const g of A.glints) { if (!(g.lane < 0 || ok(g.lane))) continue
      if (g.k === 'candle') { emi.fillStyle = css(p.flame[1]); emi.fillRect(g.x - 1, g.y - 2, 2, 3); emi.fillStyle = css(p.flame[3]); emi.fillRect(g.x - (fr >> 1 & 1), g.y - 3 + (fr & 1), 1, 3) } else if (name === 'frost') { const u = (T * .5 + g.ph) % 3; if (u < .4) { const s = u < .13 || u > .27 ? 0 : 1; emi.fillStyle = '#e8fbff'; emi.fillRect(g.x - s, g.y, 1 + s * 2, 1); emi.fillRect(g.x, g.y - s, 1, 1 + s * 2) } } else { const v = name === 'forge' ? 11 : 2.5, u = (T * v + g.ph * 20) % 38, base = g.lane < 0 ? 280 : L[g.lane] - 3; emi.fillStyle = css(p.flame[name === 'crypt' ? 1 : 2], name === 'crypt' ? .25 : .7); emi.fillRect(R(g.x + Math.sin(T * .8 + g.ph) * 5), R(base - u), name === 'moon' && g.ph > 4 ? 2 : 1, 1) } }
    // schat en hartenkisten
    const gold = S.gold || 0, st = gold < 40 ? 0 : gold < 120 ? 1 : gold < 260 ? 2 : gold < 500 ? 3 : gold < 900 ? 4 : 5, hd = shared.hoards[st]
    for (let i = 0, m = Math.min(6, S.maxHearts || 0); i < m; i++) { const x = 586 + i % 3 * 14, y = i < 3 ? 219 : 235, full = i < (S.hearts || 0); ctx.drawImage(full ? shared.chest : shared.chestX, x, y); if (full) { const u = (T * .7 + i * .37) % 2.5; emi.fillStyle = '#ffe28a'; emi.fillRect(x + 5, y + 5, 2, 2); if (u < .3) { emi.fillRect(x + 2, y + 2, 3, 1); emi.fillRect(x + 3, y + 1, 1, 3) } } }
    ctx.drawImage(hd.c, 570, 240)
    for (const [x, y, ph] of hd.pts) { const u = (T * .9 + ph) % 3; if (u < .45) { const s = u < .15 || u > .3 ? 0 : 1; emi.fillStyle = '#fff6c4'; emi.fillRect(x - s, y, 1 + s * 2, 1); emi.fillRect(x, y - s, 1, 1 + s * 2) } }
    H.light(608, 258, 66 + st * 4, [1, .78, .34], .6 + st * .07)
    if (S.hoard2) { // tweede goudhoop: S.hoard2 = {lane, x}
      const q = S.hoard2, X = R(q.x ?? 418), Y = L[q.lane ?? 0], leeg = q.left !== undefined && q.left <= 0, h2_ = shared.hoards[leeg ? 0 : H.clamp((q.left ?? 3) - 1, 0, 3)]; ctx.drawImage(h2_.c, X - 42, Y - 56); if (!leeg) for (const [x, y, ph] of h2_.pts) { const u = (T * .9 + ph) % 3; if (u < .45) { emi.fillStyle = '#fff6c4'; const s = u < .15 || u > .3 ? 0 : 1; emi.fillRect(X + x - 612 - s, Y + y - 296, 1 + s * 2, 1); emi.fillRect(X + x - 612, Y + y - 296 - s, 1, 1 + s * 2) } }
      if (!leeg) { emi.fillStyle = '#ffd24a'; emi.globalAlpha = .35 + .25 * Math.sin(T * 3); emi.fillRect(X - 26, Y + 1, 52, 2); emi.globalAlpha = 1; const by = Y - 40 + R(Math.sin(T * 3) * 2); for (let j = 0; j < 5; j++) emi.fillRect(X - 4 + j, by + j, 9 - j * 2, 1); H.light(X, Y - 14, 58, [1, .78, .34], .8) } }
    H.wereld?.back(ctx, emi, cur.view, p, name, T, dt, S, n)
    // eigen licht van de achtergrond mag niet door figuren heen schijnen
    const cut = () => { emi.globalCompositeOperation = 'destination-out'; for (const h of S.heroes || []) if (h.state !== 'eaten') { const big = h.boss ? 1.6 : 1, w = R(20 * big), q = R(36 * big); emi.drawImage(shared.hole, 0, 0, 20, 36, R(h.x - w / 2), R(h.y - q), w, q) } if (S.gloop) emi.drawImage(shared.hole, 0, 0, 20, 36, R(S.gloop.x - 22), R(S.gloop.y - 40), 44, 42); emi.globalCompositeOperation = 'source-over' }
    // wissel: poortje, hendel en bord per gang
    for (let l = 0; l < n; l++) { const on = l === (S.route || 0), y = L[l], pass = on || (S.heroes || []).some(h => h.lane === l && h.x < 90 && h.x > 56 && Math.abs(h.y - y) < 4)
      gate[l] += H.clamp((pass ? 0 : 1) - gate[l], -dt * 4, dt * 4); lever[l] += H.clamp((on ? 1 : 0) - lever[l], -dt * 6, dt * 6)
      const g = R(gate[l] * 32) + 6; ctx.fillStyle = css(IRON[0]); ctx.fillRect(69, y - 39, 5, g); ctx.fillStyle = css(IRON[2]); ctx.fillRect(70, y - 39, 1, g); ctx.fillStyle = css(IRON[1]); ctx.fillRect(72, y - 39, 1, g); ctx.fillStyle = css(IRON[4]); for (let j = 3; j < g; j += 6) ctx.fillRect(69, y - 39 + j, 5, 1)
      ctx.drawImage(shared.sign[+on], 76, y - 32)
      if (on) { const k = Math.floor(T * 6) % 4; for (let i = 0; i < 3; i++) emi.drawImage(shared.chev[(k === i ? 1 : 0) + p.sign * 2], 80 + i * 6, y - 29); H.light(88, y - 24, 44, p.sign ? [1, .8, .3] : [.5, 1, .55], .95) } else ctx.drawImage(shared.stop, 84, y - 29)
      const a = H.lerp(-.75, .75, lever[l]); ctx.fillStyle = css(WOOD[4]); for (let j = 0; j < 12; j++) ctx.fillRect(R(86 + Math.sin(a) * j), R(y - 3 - Math.cos(a) * j), 2, 1)
      ctx.fillStyle = css(IRON[0]); ctx.fillRect(81, y - 4, 12, 4); ctx.fillStyle = css(IRON[3]); ctx.fillRect(82, y - 4, 10, 1); ctx.fillStyle = css(IRON[2]); ctx.fillRect(82, y - 3, 10, 2)
      const kx = R(85 + Math.sin(a) * 13), ky = R(y - 5 - Math.cos(a) * 13), q = on ? emi : ctx; q.fillStyle = on ? (p.sign ? '#ffc23c' : '#6cf08a') : '#a03c50'; q.fillRect(kx, ky, 4, 4); q.fillStyle = on ? '#e8ffd0' : '#d07078'; q.fillRect(kx, ky, 2, 1) }
    cut()
  }
  function drawFront (ctx, emi) {
    if (!cur) return
    const T = H.t, p = cur.p, dk = css(p.rock[0].map(v => v * .7)), lt = css(p.rock[2])
    ctx.drawImage(cur.front, 0, Y0); if (cur.view && emi) H.wereld.front(ctx, emi, cur.view, p, T, frontDt, H.S || {})
    // slingerende kettingen hoog in de zaal
    for (const [x, len, q] of [[524, 9, 0], [612, 11, 2]]) for (let j = 0; j < len; j++) { const X = R(x + Math.sin(T * .7 + q) * j * j * .035), y = 98 + j * 4; ctx.fillStyle = dk; if (j & 1) ctx.fillRect(X, y, 1, 4); else { ctx.fillRect(X - 1, y, 3, 4); ctx.fillStyle = lt; ctx.fillRect(X, y + 1, 1, 2) } }
  }
  const ceilOf = (n, x, l) => { const o = SP; SP = SPANS[n]; const y = laneCeil(R(x), l); SP = o; return y }
  H.dungeon = { init () { makeShared() }, setBiome, drawBack, drawFront, bake: world, kit: { Buf, P, pick, vn, h2, bay, ramp, css, cell, SPANS, OPEN, L, GOLD, WOOD, IRON, SKULL, HAT, ceilOf, crit: n => shared.crit[n] } }
})()
