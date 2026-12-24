'use strict'
// H.fx: deeltjes, munten, vliegende hoeden, klappen, tekst in pixelletters. Alles uit een vaste voorraad.
;(() => {
  const MAX = 330, MAXC = 64, TAU = Math.PI * 2 // 330 deeltjes, 64 munten, 46 omgeving
  let seed = 9187
  const R = () => { seed ^= seed << 13; seed ^= seed >>> 17; seed ^= seed << 5; return (seed >>> 0) / 4294967296 }
  const RR = (a, b) => a + (b - a) * R(), RI = (a, b) => Math.floor(RR(a, b + 1)), pick = a => a[Math.floor(R() * a.length)]

  // ---- kleurverlopen: van geboorte naar einde
  const RAMP = {
    fire: ['#ffe9a0', '#ffc848', '#ff9a34', '#f6702a', '#c63a2e', '#7c2440', '#43203f'],
    spark: ['#ffffff', '#fff2a8', '#ffc24a', '#e8792c', '#8f3a33'],
    steel: ['#ffffff', '#e6f3ff', '#a9c3e0', '#6b7da6'],
    ice: ['#ffffff', '#d8fbff', '#8fe3ff', '#4fa8e8', '#3b62b8'],
    zap: ['#ffffff', '#e9f6ff', '#9ad7ff', '#6f8bff', '#5a46c8'],
    slime: ['#e9ffb0', '#b4f060', '#6fce4a', '#38974f', '#1f5d4c'],
    glue: ['#fff0a8', '#f3c650', '#d3912f', '#96592a', '#5b3428'],
    portal: ['#ffffff', '#f3c4ff', '#c774ff', '#8440dc', '#47288f'],
    magnet: ['#ffe0dc', '#ff8a7c', '#e2465a', '#8b2a58'],
    wood: ['#e3ae72', '#b87a45', '#81502f', '#52333a'],
    stone: ['#b9aec4', '#8b7f9e', '#5f5678', '#3f3956'],
    gold: ['#ffffff', '#fff0a0', '#ffd24a', '#e39a2c', '#a35c2a'],
    spore: ['#f0ffd0', '#b8f58c', '#62dba0', '#2f9c94', '#285a78'],
    soul: ['#ffffff', '#cdf5ff', '#8fd0f0', '#5c86cc', '#3d4c94'],
    moon: ['#ffffff', '#ece6ff', '#b9b2f4', '#7d78cc'],
    sweat: ['#ffffff', '#b8ecff', '#66b8ee']
  }
  const CONF = ['#ff5d6c', '#ffd24a', '#5fe08a', '#5cc8ff', '#c67cff', '#ff9a4a', '#ffffff']
  const DUST = { crypt: ['#d8cbd6', '#a797ae', '#74678a'], fungal: ['#c8d6b4', '#8fa58c', '#5a7676'], frost: ['#ffffff', '#c3dcf0', '#8aa6d2'], forge: ['#c9a596', '#8d6a6e', '#57445a'], moon: ['#e6def4', '#aca4d2', '#7770aa'],
    smoke: ['#8d8399', '#5d5470', '#3a3450'], frostm: ['#ffffff', '#c8f2ff', '#84c4ee'], sleep: ['#f2ffc8', '#9fe49a', '#4fa58c'], slimem: ['#e0ffa8', '#8fdc5c', '#469c52'], portalm: ['#f6d6ff', '#b678ea', '#6c46b4'], white: ['#ffffff', '#ece6f2', '#b6aac6'] }

  // ---- voorgerenderde beelden
  const DARK = '#160d22', strips = {}, discs = new Map()
  const strip = (w, h, n, px) => { const g = H.mk(w * n, h); for (let f = 0; f < n; f++) for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const c = px(x, y, f); if (c) { g.fillStyle = c; g.fillRect(f * w + x, y, 1, 1) } } const d = H.mk(w * n, h); d.drawImage(g.canvas, 0, 0); d.globalCompositeOperation = 'source-in'; d.fillStyle = DARK; d.fillRect(0, 0, w * n, h); return { c: g.canvas, d: d.canvas, w, h, n } }
  const BAYER = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5]
  function puff(pal, size) { // wolkje van drie bollen: licht linksboven, lost op van buiten naar binnen
    const S = size * 2 + 6, c = S / 2
    return strip(S, S, 7, (x, y, f) => {
      const g = [.5, .78, .95, 1, .98, .9, .78][f], hole = [0, 0, 0, .12, .38, .66, .9][f]
      let best = -9, sh = 0
      for (let i = 0; i < 4; i++) {
        const a = i * 2.2 + 1.1, off = i ? size * .48 * g : 0, r = (i ? size * .56 : size * .7) * g, cx = c + Math.cos(a) * off, cy = c + Math.sin(a) * off * .7 + 1, dx = x + .5 - cx, dy = y + .5 - cy, d = r - Math.hypot(dx, dy)
        if (d > best) { best = d; sh = (dx + dy) / (r * 1.4) }
      }
      if (best < 0) return null
      if ((BAYER[(y % 4) * 4 + x % 4] + .5) / 16 < hole * (1.25 - Math.min(1, best / size))) return null
      return pal[sh < -.28 ? 0 : sh < .42 ? 1 : 2]
    })
  }
  function pow(R0, cols, spikes, tw) { // klapster
    const S = R0 * 2 + 3, c = R0 + 1
    return strip(S, S, 5, (x, y, f) => {
      const dx = x - c, dy = y - c, d = Math.hypot(dx, dy), a = Math.atan2(dy, dx) + tw
      const k = Math.pow(Math.abs(Math.cos(a * spikes / 2)), 5), long = Math.cos(a * spikes / 2 * .5) > 0 ? 1 : .72
      const R1 = R0 * [.5, .85, 1, 1, .98][f], edge = R1 * (.34 + .66 * k * long), inner = [0, 0, .42, .72, .9][f] * edge
      if (d > edge || d < inner) return null
      const q = d / edge; return cols[Math.min(cols.length - 1, [0, 1, 1, 2, 3][f] + (q > .8 ? 1 : q > .5 && f > 0 ? 1 : 0))]
    })
  }
  const bmp = (frames, pal) => { const w = frames[0][0].length, h = frames[0].length; return strip(w, h, frames.length, (x, y, f) => pal[frames[f][y][x]] || null) }
  const disc = col => { // rondjes met straal 1..7 in een kleur
    let d = discs.get(col); if (d) return d
    const g = H.mk(16 * 8, 16); g.fillStyle = col
    for (let r = 1; r < 8; r++) for (let y = -r; y <= r; y++) { const w = Math.floor(Math.sqrt((r + .3) * (r + .3) - y * y)); g.fillRect(r * 16 + 8 - w, 8 + y, w * 2 + 1, 1) }
    discs.set(col, d = g.canvas); return d
  }
  function coinStrip(r) { // draaiende munt, 8 beelden
    const S = r * 2 + 3, c = r + 1
    return strip(S, S, 8, (x, y, f) => {
      const wv = Math.abs(Math.cos(f / 8 * Math.PI)), hw = Math.max(r * wv, .55), dx = (x - c) / (hw + .35), dy = (y - c) / (r + .35), d = dx * dx + dy * dy
      if (d > 1) { const ox = (x - c) / (hw + 1.3), oy = (y - c) / (r + 1.3); return ox * ox + oy * oy <= 1 ? '#6b3428' : null }
      if (wv < .3) return y < c - r * .3 ? '#fff3b0' : '#e8a432'
      const e = Math.max(Math.abs(dx), Math.abs(dy))
      if (d > .58) return dx + dy < -.2 ? '#fff6c4' : dx + dy > .7 ? '#b8702a' : '#f2b83c'
      if (r > 2 && Math.abs(x - c) < 1 && Math.abs(dy) < .5) return '#b8702a'
      return e < .3 && r < 3 ? '#ffe78c' : dx + dy < 0 ? '#ffe070' : '#f6c244'
    })
  }

  // ---- pixelletters 5x7, breedte per letter
  const F = {
    A: '01110100011000111111100011000110001', B: '11110100011000111110100011000111110', C: '01110100011000010000100001000101110', D: '11110100011000110001100011000111110', E: '11111100001000011110100001000011111', F: '11111100001000011110100001000010000', G: '01110100011000010111100011000101111', H: '10001100011000111111100011000110001', I: '111010010010010010111', J: '00111000100001000010000101001001100', K: '10001100101010011000101001001010001', L: '10000100001000010000100001000011111', M: '10001110111010110101100011000110001', N: '10001110011010110011100011000110001', O: '01110100011000110001100011000101110', P: '11110100011000111110100001000010000', Q: '01110100011000110001101011001001101', R: '11110100011000111110101001001010001', S: '01111100001000001110000010000111110', T: '11111001000010000100001000010000100', U: '10001100011000110001100011000101110', V: '10001100011000110001100010101000100', W: '10001100011000110101101011101110001', X: '10001100010101000100010101000110001', Y: '10001100010101000100001000010000100', Z: '11111000010001000100010001000011111',
    0: '01110100011001110101110011000101110', 1: '010110010010010010111', 2: '01110100010000100110010001000011111', 3: '11110000010000101110000010000111110', 4: '00010001100101010010111110001000010', 5: '11111100001111000001000011000101110', 6: '00110010001000011110100011000101110', 7: '11111000010001000010001000100001000', 8: '01110100011000101110100011000101110', 9: '01110100011000101111000010001001100',
    '+': '00000001000010011111001000010000000', '-': '000000000000111100000000000' + '0', '!': '1111101', '?': '01110100010000100110001000000000100', '.': '0000001', ',': '00000000001010', "'": '1010000', ':': '0010100', '%': '11001110010001000100010001001110011', '/': '00001000100001000100010000100010000', '&': '01100100101010001000101011001001101', '*': '00000101010111011111011101010100000'
  }
  const GL = {}
  const loadFont = () => { for (const k in F) GL[k] = { w: F[k].length / 7, b: F[k], i: 0 }; let i = 0; for (const k in GL) GL[k].i = i++; NG = i }
  let NG = 0
  const atl = new Map()
  // twee lagen: donkere vorm met rand voor de scene, kleur voor de gloedlaag
  function atlas(col, sc) {
    const key = col + sc; let a = atl.get(key); if (a) return a
    const cw = 5 * sc + 4, ch = 7 * sc + 5, g = H.mk(cw * NG, ch), s = H.mk(cw * NG, ch)
    const [hi, md, lo] = SHADE[col] || shade(col)
    for (const k in GL) { const q = GL[k], ox = q.i * cw + 1, oy = 1
      for (let p = 0; p < q.b.length; p++) if (q.b[p] === '1') { const x = ox + p % q.w * sc, yy = Math.floor(p / q.w), y = oy + yy * sc
        s.fillStyle = '#1b1030'; s.fillRect(x - 1, y - 1, sc + 2, sc + 3)
        g.fillStyle = yy < 2 ? hi : yy < 5 ? md : lo; g.fillRect(x, y, sc, sc) } }
    if (atl.size > 40) atl.delete(atl.keys().next().value)
    atl.set(key, a = { g: g.canvas, s: s.canvas, cw, ch }); return a
  }
  const SHADE = { white: ['#ffffff', '#f6efff', '#cfc4e6'], gold: ['#fffbd0', '#ffd95a', '#f29a34'], red: ['#ffd8c8', '#ff7a66', '#d23a5a'], ice: ['#ffffff', '#a6ecff', '#5aaef0'], fire: ['#fff0a0', '#ffa648', '#e8542e'], green: ['#f0ffc0', '#a2ec62', '#4cb45a'], purple: ['#ffe6ff', '#d694ff', '#8c58e6'], zap: ['#ffffff', '#b8dcff', '#7c8cff'], grey: ['#d8d0e4', '#a89cbc', '#786c92'] }
  const shade = c => [c, c, c]
  const COL = { spikes: 'white', spring: 'white', glue: 'gold', fire: 'fire', frost: 'ice', axe: 'red', mimic: 'purple', tesla: 'zap', portal: 'purple', magnet: 'red', bite: 'green', slam: 'green', spit: 'green' }
  const clean = s => String(s).toUpperCase().normalize('NFD').replace(/[^A-Z0-9+\-!?.,':%/&* ]/g, '')
  const width = (s, sc) => { let w = 0; for (let i = 0; i < s.length; i++) w += ((GL[s[i]]?.w || 3) + 1) * sc; return w - sc }

  // ---- voorraad
  const P = []; for (let i = 0; i < MAX; i++) P.push({ k: 0, x: 0, y: 0, vx: 0, vy: 0, g: 0, dr: 0, t: 0, life: 1, sz: 1, ramp: null, gl: 0, fl: 999, bn: 0, sp: null, a: 1, u: 0, v: 0, pr: 0, col: '' })
  const C = []; for (let i = 0; i < MAXC; i++) C.push({ on: false, x: 0, y: 0, vx: 0, vy: 0, t: 0, wait: 1, st: 0, sx: 0, sy: 0, tx: 0, ty: 0, cx: 0, cy: 0, d: 1, s: 0, fl: 999, ph: 0, snd: false })
  const HT = []; for (let i = 0; i < 14; i++) HT.push({ on: false, id: '', x: 0, y: 0, t: 0, d: 1, sx: 0, sy: 0, cx: 0, cy: 0, tx: 0, ty: 0, rot: 0, dir: 1, fresh: false })
  const RG = []; for (let i = 0; i < 10; i++) RG.push({ on: false, x: 0, y: 0, t: 0, d: 1, r: 10, fl: 1, ramp: null })
  const BT = []; for (let i = 0; i < 8; i++) BT.push({ on: false, x0: 0, y0: 0, x1: 0, y1: 0, t: 0, d: .2, s: 0 })
  const TX = []; for (let i = 0; i < 16; i++) TX.push({ on: false, my: 0, pr: 0, crit: false, s: '', x: 0, y: 0, vy: 0, t: 0, d: 1, col: 'white', sc: 1, big: false, uid: 0, val: 0, w: 0 })
  const LI = []; for (let i = 0; i < 6; i++) LI.push({ t: 1, d: 1, x: 0, y: 0, r: 0, p: 0, col: [1, 1, 1] })
  const Q = []; for (let i = 0; i < 24; i++) Q.push({ on: false, t: 0, kind: '', x: 0, y: 0, n: 0 }) // straks: uitgestelde uitbarstingen
  const SL = []; for (let i = 0; i < 6; i++) SL.push({ on: false, x: 0, y: 0, dir: 1, t: 0, d: .2, k: 'staal', big: false })
  let n = 0
  function put(k, x, y, vx, vy, life, pr = 0) { // geeft een deeltje, of steelt een onbelangrijk deeltje als het vol is
    let p
    if (n < MAX) p = P[n++]; else { p = null; for (let i = 0; i < 10; i++) { const q = P[Math.floor(R() * MAX)]; if (q.pr <= pr) { p = q; break } } if (!p) p = P[0] }
    p.k = k; p.x = x; p.y = y; p.vx = vx; p.vy = vy; p.life = life; p.pr = pr; p.t = 0; p.g = 0; p.dr = 0; p.sz = 1; p.gl = 0; p.fl = 999; p.bn = 0; p.a = 1; p.u = 0; p.v = 0; p.sp = null; p.ramp = RAMP.spark
    return p
  }
  const calm = () => !!H.opts.calm
  const N = m => m <= 1 ? m : Math.max(1, Math.round(m * (H.opts.calm ? .45 : H.opts.quality === 'low' ? .7 : 1))) // minder deeltjes bij rustig beeld of trage laptop
  const shake = p => H.shake(H.opts.calm ? p * .2 : p)
  const intro = () => H.S?.phase === 'intro'
  const floorAt = (x, y) => intro() ? 300 : x > H.HALL_X ? 296 : y < H.GROUND + 2 && (x < 34 || x > 70) ? H.GROUND : y <= 162 ? 160 : y <= 230 ? 228 : 296
  const light = (x, y, r, col, p, d) => { if (H.opts.calm) p *= .5; let b = LI[0], bv = 9; for (const l of LI) { const v = l.t >= l.d ? -1 : l.p * (1 - l.t / l.d); if (v < bv) { bv = v; b = l } } if (bv > p) return; b.x = x; b.y = y; b.r = r; b.col = col; b.p = p; b.d = d; b.t = 0 }
  const LC = { fire: [1, .55, .2], ice: [.5, .85, 1], zap: [.6, .75, 1], gold: [1, .8, .35], green: [.5, 1, .4], purple: [.8, .45, 1], white: [1, .95, .85], soul: [.6, .85, 1], red: [1, .35, .3] }
  const later = (t, kind, x, y, m = 0) => { for (const q of Q) if (!q.on) { q.on = true; q.t = t; q.kind = kind; q.x = x; q.y = y; q.n = m; return q } }
  const ring = (x, y, r, ramp, d = .4, fl = 1) => { let b = RG[0]; for (const q of RG) { if (!q.on) { b = q; break } if (q.t > b.t) b = q } b.on = true; b.x = x; b.y = y; b.r = r; b.ramp = RAMP[ramp]; b.d = d; b.t = 0; b.fl = fl }
  const bolt = (x0, y0, x1, y1, d = .26) => { let b = BT[0]; for (const q of BT) { if (!q.on) { b = q; break } if (q.t > b.t) b = q } b.on = true; b.x0 = x0; b.y0 = y0; b.x1 = x1; b.y1 = y1; b.t = 0; b.d = d; b.s = RI(1, 9999) }

  // ---- bouwstenen
  const dust = (x, y, m, sp = 26, sz = 4, pal) => { m = N(m); for (let i = 0; i < m; i++) { const s = m > 1 ? (i / (m - 1) * 2 - 1) : RR(-1, 1), p = put(2, x + s * 3, y - sz * .6 - R() * 2, s * sp * RR(.6, 1.2), -RR(4, 14), RR(.35, .7)); p.sp = strips['puff_' + (pal || H.biome()) + '_' + (sz > 5 ? 7 : sz > 3 ? 5 : 3)]; p.dr = 3.2; p.g = -10; p.a = .85 } }
  const sparks = (x, y, m, ramp, sp, g = 240, dirx = 0, up = .5, life = .5) => { m = N(m); const fl = floorAt(x, y); for (let i = 0; i < m; i++) { const a = R() * TAU, v = sp * RR(.35, 1), p = put(5, x, y, Math.cos(a) * v + dirx * sp * .5, Math.sin(a) * v - sp * up, life * RR(.5, 1.2)); p.ramp = RAMP[ramp]; p.g = g; p.gl = 1; p.fl = fl; p.bn = .45; p.dr = .8 } }
  const bits = (x, y, m, ramp, sp, sz = 2, gl = 0, up = .7) => { m = N(m); const fl = floorAt(x, y); for (let i = 0; i < m; i++) { const p = put(0, x + RR(-3, 3), y - R() * 3, RR(-1, 1) * sp, -RR(.3, 1) * sp * up * 1.6, RR(.45, 1)); p.ramp = RAMP[ramp]; p.g = 330; p.sz = RI(1, sz); p.gl = gl; p.fl = fl; p.bn = .4 } }
  const drops = (x, y, m, ramp, sp, sz = 3, dir = 0) => { m = N(m); const fl = floorAt(x, y); for (let i = 0; i < m; i++) { const p = put(6, x, y, (dir ? dir * RR(-.15, 1.25) : RR(-1, 1)) * sp, -RR(.2, 1) * sp * 1.2, RR(.5, 1.1)); p.ramp = RAMP[ramp]; p.g = 360; p.sz = RI(1, sz); p.gl = 0; p.fl = fl } }
  const flames = (x, y, m, spread, h, sz = 4) => { m = N(m); for (let i = 0; i < m; i++) { const p = put(1, x + RR(-spread, spread), y - R() * 4, RR(-6, 6), -h * RR(.5, 1.2), RR(.3, .6)); p.t = -R() * (m > 6 ? .26 : 0); p.ramp = RAMP.fire; p.sz = RI(2, sz); p.gl = 1; p.dr = 1; p.u = RR(-9, 9) } }
  const stars = (x, y, m, sp) => { for (let i = 0; i < m; i++) { const a = -Math.PI * (i + .5) / m + RR(-.2, .2), p = put(7, x, y, Math.cos(a) * sp * RR(.7, 1.1), Math.sin(a) * sp, RR(.5, .85), 1); p.sp = strips.star; p.g = 210; p.gl = 1; p.u = RR(0, 9) } }
  const wisps = (x, y, m, r, ramp, dir = 1, life = .7) => { for (let i = 0; i < m; i++) { const p = put(8, x, y, 0, 0, life * RR(.7, 1.15)); p.u = i / m * TAU * 2 + R() * .6; p.v = r * RR(.7, 1.1); p.ramp = RAMP[ramp]; p.gl = 1; p.sz = RI(1, 3); p.g = dir } }
  const shards = (x, y, m, sp) => { m = N(m); const fl = floorAt(x, y); for (let i = 0; i < m; i++) { const a = -R() * Math.PI, p = put(7, x, y, Math.cos(a) * sp * RR(.4, 1.1), Math.sin(a) * sp * RR(.5, 1.2), RR(.5, .95)); p.sp = strips.shard; p.g = 320; p.fl = fl; p.bn = .35; p.gl = 2; p.u = RI(0, 3) } }
  const glints = (x, y, m, w, h, ramp = 'gold') => { m = N(m); for (let i = 0; i < m; i++) { const p = put(9, x + RR(-w, w), y + RR(-h, h), 0, -RR(4, 16), RR(.35, .8)); p.t = -R() * .35; p.ramp = RAMP[ramp]; p.gl = 1; p.sz = R() < .28 ? 3 : R() < .5 ? 1 : 0 } }
  const impact = (x, y, big, kind = 'hit') => { const p = put(7, x, y, 0, 0, big > 1 ? .3 : .2, 2); p.sp = strips['pow_' + kind + '_' + (big > 1 ? 3 : big ? 2 : 1)]; p.gl = 1; p.u = -1 }
  const confetti = (x, y, m, sp, dir) => { m = N(m); for (let i = 0; i < m; i++) { const a = dir + RR(-.45, .45), v = sp * RR(.45, 1.1), p = put(3, x, y, Math.cos(a) * v, Math.sin(a) * v, RR(2.4, 4.4), 1); p.col = pick(CONF); p.g = 74; p.dr = 1.25; p.sz = RI(2, 4); p.u = R() * 9; p.v = RR(6, 13); p.gl = 1; p.fl = 303 } }
  const ghost = (x, y) => { const p = put(10, x, y - 12, 0, -20, 1.9, 2); p.sp = strips.ghost; p.gl = 1; p.u = R() * 9 }

  const KIND = {
    dust: (x, y, o) => dust(x, y, o.n || 4, o.sp || 26, o.size || 4),
    land: (x, y, o) => { dust(x, y, 6, 44, o.size || 5); bits(x, y, 4, 'stone', 45) },
    hit: (x, y, o) => { impact(x, y, o.big ? 2 : 0); sparks(x, y, o.big ? 10 : 4, 'spark', o.big ? 130 : 80) },
    stars: (x, y, o) => stars(x, y, o.n || 5, o.sp || 95),
    sparks: (x, y, o) => sparks(x, y, o.n || 10, o.ramp || 'spark', o.sp || 110),
    fire: (x, y, o) => { flames(x, y, o.n || 11, o.w || 11, o.h || 74, 4); sparks(x, y - 6, 6, 'spark', 70, -30, 0, .8, .9); light(x, y - 14, 80, LC.fire, .45, .5) },
    ice: (x, y, o) => { shards(x, y - 6, o.n || 9, 110); glints(x, y - 12, 8, 16, 12, 'ice'); dust(x, y, 3, 20, 5, 'frostm'); light(x, y - 10, 70, LC.ice, .9, .45) },
    slime: (x, y, o) => { drops(x, y, o.n || 14, 'slime', o.sp || 95, 4); dust(x, y + 2, 2, 24, 4, 'slimem') },
    zap: (x, y, o) => { sparks(x, y, o.n || 9, 'zap', 120, 60, 0, .2, .35); light(x, y, 80, LC.zap, .8, .2) },
    portal: (x, y, o) => { wisps(x, y - 12, o.n || 15, o.r || 22, 'portal', o.out ? -1 : 1); light(x, y - 12, 70, LC.purple, .45, .5) },
    gold: (x, y, o) => { glints(x, y - 8, o.n || 14, o.w || 16, 12); ring(x, y - 6, o.r || 20, 'gold', .4); light(x, y - 8, 60, LC.gold, .6, .5) },
    ghost: (x, y) => ghost(x, y),
    confetti: (x, y, o) => confetti(x, y, o.n || 50, o.sp || 260, o.dir ?? -Math.PI / 2),
    boom: (x, y, o) => { impact(x, y, 2, 'boom'); dust(x, y + 6, 6, 60, 7, 'smoke'); flames(x, y, 12, 12, 50, 6); sparks(x, y, 18, 'spark', 170); ring(x, y, o.r || 44, 'spark', .45); light(x, y, 130, LC.fire, .8, .45) },
    firework: (x, y, o) => { const c = pick(['gold', 'ice', 'magnet', 'spore', 'portal']); const m = N(26); for (let i = 0; i < m; i++) { const a = i / m * TAU, v = i % 2 ? 105 : 62, p = put(5, x, y, Math.cos(a) * v, Math.sin(a) * v, RR(.7, 1.1), 1); p.ramp = RAMP[c]; p.g = 55; p.dr = 1.7; p.gl = 1 } impact(x, y, 1); H.audio?.sfx?.('pop', { x }) },
    smoke: (x, y, o) => dust(x, y, o.n || 5, 30, 6, 'smoke'),
    spore: (x, y, o) => { dust(x, y - 4, o.n || 6, 40, 7, 'sleep'); glints(x, y - 12, 12, o.w || 24, 14, 'spore') },
    coins: (x, y, o) => coins(x, y, o.n || 1),
    build: (x, y) => { dust(x, y, 6, 50, 5); bits(x, y - 3, 8, 'wood', 70); sparks(x, y - 4, 4, 'spark', 60) }
  }
  // ---- versie 2: richting, zwaaien, slijm, dorp
  const spray = (x, y, m, ramp, sp, dir, up = .45, life = .4) => { m = N(m); const fl = floorAt(x, y); for (let i = 0; i < m; i++) { const p = put(5, x, y, dir * sp * RR(.3, 1.2), -sp * up * RR(-.35, 1), life * RR(.5, 1.2)); p.ramp = RAMP[ramp]; p.g = 260; p.gl = 1; p.fl = fl; p.bn = .4; p.dr = 1.2 } } // vonken een kant op
  const smear = (x, y, w, life = 1.6) => { const p = put(11, x, y, 0, 0, life); p.ramp = RAMP.slime; p.sz = w }
  const lines = (x, y, m, sp, ramp = 'moon', a0 = -Math.PI, a1 = 0, L = 7) => { m = N(m); for (let i = 0; i < m; i++) { const a = a0 + (a1 - a0) * (i + .5) / m, p = put(12, x + Math.cos(a) * 9, y + Math.sin(a) * 9, Math.cos(a) * sp, Math.sin(a) * sp, .3, 1); p.sz = L; p.dr = 5; p.gl = 1; p.ramp = RAMP[ramp] } }
  const gather = (x, y, m, r, ramp, d = .4) => { m = N(m); for (let i = 0; i < m; i++) { const a = i / m * TAU + R() * .5, q = r * RR(.75, 1.15), p = put(5, x + Math.cos(a) * q, y + Math.sin(a) * q * .8, -Math.cos(a) * q / d, -Math.sin(a) * q * .8 / d, d * RR(.8, 1)); p.t = -R() * .12; p.ramp = RAMP[ramp]; p.gl = 1 } } // kracht verzamelen
  const slash = (x, y, dir, k = 'staal', big = false) => { let b = SL[0]; for (const q of SL) { if (!q.on) { b = q; break } if (q.t > b.t) b = q } b.on = true; b.x = x; b.y = y; b.dir = dir < 0 ? -1 : 1; b.t = 0; b.d = big ? .26 : .2; b.k = k; b.big = big }
  const splash = (x, y, m, sp) => { m = N(m); const fl = floorAt(x, y); for (let i = 0; i < m; i++) { const s = (i + .5) / m * 2 - 1, p = put(6, x + s * 6, y - 2, s * sp * RR(.8, 1.1), -sp * (1.15 - Math.abs(s) * .75) * RR(.8, 1.1), RR(.5, .9)); p.ramp = RAMP.slime; p.g = 420; p.sz = RI(2, 4); p.fl = fl } } // kroontje
  RAMP.taart = ['#fff6e0', '#ffd9b0', '#f09a7a', '#c8505c', '#7a2c48']; RAMP.tomaat = ['#ffd0a0', '#ff6a4a', '#e03a3c', '#a4243c', '#5e1c38']; RAMP.kool = ['#f2ffc0', '#bfe87a', '#7cc05a', '#3f8a54', '#245a4c']; RAMP.stro = ['#fff2b8', '#f0cc70', '#c8964a', '#805038']
  const food = ramp => (x, y, o) => { const d = o.dir || 0, m = N(o.n || 16), fl = floorAt(x, y); for (let i = 0; i < m; i++) { const p = put(6, x, y, (d ? d * RR(-.3, 1.2) : RR(-1, 1)) * 105, -RR(.1, 1) * 120, RR(.6, 1.2)); p.ramp = RAMP[ramp]; p.g = 380; p.sz = RI(1, 4); p.fl = fl } impact(x, y, 1, ramp === 'kool' ? 'slime' : 'hit') }
  Object.assign(KIND, {
    taart: (x, y, o) => { food('taart')(x, y, o); stars(x, y - 6, 3, 80) }, tomaat: food('tomaat'), kool: (x, y, o) => { food('kool')(x, y, o); dust(x, y, 2, 24, 4) },
    hout: (x, y, o) => { bits(x, y, o.n || 14, 'wood', 115, 4); dust(x, y, 5, 50, 6); impact(x, y - 4, 1); shake(1.6) },
    stro: (x, y, o) => { bits(x, y, o.n || 14, 'stro', 90, 2, 0, 1); dust(x, y, 3, 30, 5) },
    glas: (x, y, o) => { shards(x, y, o.n || 8, 90); sparks(x, y, 6, 'gold', 90); light(x, y, 60, LC.gold, .7, .35) },
    gil: (x, y, o) => { lines(x, y, o.n || 7, 120, 'moon', o.dir ? (o.dir > 0 ? -.8 : -Math.PI - .5) : -Math.PI + .25, o.dir ? (o.dir > 0 ? .5 : -Math.PI + .8) : -.25); for (let i = 0; i < 3; i++) { const p = put(0, x, y, RR(-40, 40), -RR(40, 80), .5); p.ramp = RAMP.sweat; p.g = 240; p.sz = 2; p.gl = 1 } },
    schrik: (x, y) => { const p = put(7, x, y, 0, -10, .6, 2); p.sp = strips.uitroep; p.gl = 1; p.u = -1; lines(x, y + 4, 5, 70, 'gold', -2.6, -.5, 5) },
    fakkel: (x, y, o) => { flames(x, y, o.n || 5, 3, 34, 3); if (R() < .4) sparks(x, y - 5, 1, 'spark', 40, -30, 0, 1, .9) },
    plof: (x, y, o) => { dust(x, y, o.n || 6, 48, 7, 'white'); impact(x, y - 6, 1); ring(x, y - 6, 24, 'moon', .3, .7) },
    ren: (x, y, o) => dust(x - 5 * (o.dir || 1), y, 1, 14, 3),
    munt: (x, y) => { glints(x, y, 6, 8, 8); sparks(x, y, 4, 'gold', 70) },
    brul: (x, y, o) => { const d = o.dir || H.S?.gloop?.dir || 1; lines(x, y, 11, 210, 'slime', d > 0 ? -.75 : -Math.PI - .55, d > 0 ? .55 : -Math.PI + .75, 13); ring(x, y, 34, 'slime', .35); drops(x, y, 9, 'slime', 130, 3, d); shake(3) },
    zwaai: (x, y, o) => slash(x, y, o.dir || 1, o.hit ? 'raak' : 'staal', o.big), druip: (x, y, o) => splash(x, y, o.n || 9, 90), spoor: (x, y, o) => smear(x, y, o.w || 9),
    // druipen: 'plas' zakt in de vloer, 'lek' lekt uit het plafond eronder, 'wel' borrelt op uit de vloer
    lek: (x, y) => { const fl = y + 46; for (let i = 0; i < N(7); i++) { const p = put(6, x + RR(-11, 11), y + 2, 0, RR(10, 50), .7); p.t = -R() * .1; p.ramp = RAMP.slime; p.g = 520; p.sz = RI(2, 4); p.fl = fl } bits(x, y + 4, 3, 'stone', 20, 2, 0, .1) },
    wel: (x, y) => { splash(x, y, 7, 80); ring(x, y - 1, 18, 'slime', .25, .3) }
  })
  const NONE = {}
  const burst = (kind, x, y, o = NONE) => (KIND[kind] || KIND.hit)(x, y, o)

  // een munt is een munt: 1 tot en met 10 goud zijn losse munten, daarna wisselen we voor grotere
  function coin(x, y, s, i, m) {
    let c = null; for (const q of C) if (!q.on) { c = q; break } if (!c) return
    c.on = true; c.st = 0; c.t = 0; c.x = x + RR(-3, 3); c.y = y - RR(4, 12); c.vx = RR(-1, 1) * 62; c.vy = -RR(110, 200); c.wait = .62 + i * Math.min(.075, .8 / m) + R() * .05; c.s = s; c.fl = floorAt(x, y) - s - 2; c.ph = R() * 8
  }
  function coins(x, y, m) {
    m = Math.round(m); if (!(m > 0)) return
    let b = 0, md = 0, sm = m; if (m > 10) { md = Math.floor((m - 5) / 5); sm = m - md * 5 } if (md > 8) { b = Math.floor((md - 3) / 5); md -= b * 5 } if (b > 16) b = 16
    const tot = b + md + sm; let i = 0; for (let k = 0; k < b; k++) coin(x, y, 2, i++, tot); for (let k = 0; k < md; k++) coin(x, y, 1, i++, tot); for (let k = 0; k < sm; k++) coin(x, y, 0, i++, tot)
    glints(x, y - 10, 4, 8, 8)
  }
  const tower = () => { const g = H.S?.gloop, p = g && H.gloopart?.hatTop?.(g); return p || { x: g?.x ?? H.GLOOP.x, y: (g?.y ?? H.GLOOP.y) - 30 - (g?.level || 1) * 2 - Math.min(12, (g?.hats?.length || 0)) * 6 } }
  function hat(id, x, y, fresh) {
    let h = HT[0]; for (const q of HT) { if (!q.on) { h = q; break } if (q.t > h.t) h = q }
    const T = tower(); h.on = true; h.id = id; h.sx = x; h.sy = y - 18; h.tx = T.x; h.ty = T.y; h.t = 0; h.d = 1.05 + Math.abs(T.x - x) / 900; h.cx = x + (T.x - x) * .3; h.cy = Math.min(h.sy, h.ty) - 74; h.dir = T.x < x ? -1 : 1; h.fresh = fresh; h.x = x; h.y = h.sy
  }
  // Tekst: y is de bovenkant. Boven y 130 tussen x 160 en 480 staat de uitleg van de UI, daar blijven we onder.
  // Grote tekst hangt in de rotsstrook onder een gang (y 163 of 231), zo dekt hij geen helden af. Er is er hooguit een.
  function text(x, y, s, col = 'white', big = false, uid = 0, val = 0, sc = 2, pr = big === true ? 3 : 1) {
    let large = !!big && sc > 1
    if (large) for (const p of TX) if (p.on && p.sc > 1) { if (p.pr > pr && p.t < p.d * .7) large = false; else p.on = false }
    let q = null; for (const p of TX) if (!p.on) { q = p; break } if (!q) { q = TX[0]; for (const p of TX) if (p.sc < 2 && p.t / p.d > q.t / q.d) q = p }
    s = clean(s); q.on = true; q.s = s; q.col = col; q.big = large && big === true; q.sc = large ? sc : 1; while ((q.w = width(s, q.sc)) > 400 && q.sc > 1) q.sc--
    q.x = H.clamp(x, q.w / 2 + 5, 635 - q.w / 2); q.my = q.x + q.w / 2 > 158 && q.x - q.w / 2 < 482 ? 132 : 12
    if (q.big && !intro()) y = y < 186 ? 163 - (q.sc > 2 ? 1 : 0) : 231 - (q.sc > 2 ? 1 : 0)
    q.y = H.clamp(y, q.my + (q.big ? 3 : 0), 290); q.t = 0; q.d = q.big ? 1.5 : .8; q.vy = q.big ? 0 : -30; q.uid = uid; q.val = val; q.pr = large ? pr : 0; q.crit = false
    return q
  }
  function number(h, dmg, by, crit) {
    dmg = Math.round(dmg * 10) / 10; if (dmg >= 1) dmg = Math.round(dmg); if (!(dmg > 0)) return
    let m = 0; for (const q of TX) if (q.on) { m++; if (q.uid === h.uid && q.uid && q.t < .42) { q.val = Math.round((q.val + dmg) * 10) / 10; q.s = String(q.val); if (crit && !q.crit) { q.crit = true; q.col = 'gold' } q.w = width(q.s, q.sc); q.t = Math.min(q.t, .1); return } }
    if (m > 5 && !crit && dmg < (h.maxHp || 0) * .2) return // druk: kleine tikken krijgen geen cijfer
    const q = text(h.x + RR(-4, 4), h.y - (h.boss ? 56 : 43), dmg, crit ? 'gold' : COL[by] || 'white', crit && m < 4 ? 2 : false, h.uid, dmg, 2, 0); q.crit = !!crit; q.d = m > 4 ? .5 : crit ? .9 : .7
  }
  // kort stilvallen: het beeld houdt d seconden de adem in en loopt dan soepel door. Hooguit eens per halve seconde.
  let stopT = -1, lastStop = -9
  const stop = (d, force) => { if (H.opts.calm) d *= .5; if (!force && H.t - lastStop < .5) return; stopT = H.t + d; lastStop = H.t; H.camera.slow = .04 }
  const slow = v => { H.camera.slow = Math.min(H.camera.slow, v) }
  const RC = []; for (let i = 0; i < 8; i++) RC.push({ uid: 0, t: -9, d: 1, p: 4 }) // terugslag per held
  const kick = (h, dir, p = 5) => { let b = RC[0]; for (const q of RC) { if (q.uid === h.uid) { b = q; break } if (q.t < b.t) b = q } b.uid = h.uid; b.t = H.t; b.d = dir; b.p = h.boss ? p * .5 : p }
  const flash = (v, col) => { if (H.opts.calm) return; H.camera.flash = Math.max(H.camera.flash, v); H.camera.flashCol = col }
  const WV = { x: 0, y: 0, t: 0 }, wave = (x, y) => { WV.x = x; WV.y = y; WV.t = 0; if (!H.opts.calm) H.camera.wave = WV }

  // ---- val gaat af
  const TF = {
    spikes: (x, y) => { sparks(x, y - 8, 7, 'steel', 95); bits(x, y, 5, 'stone', 60) },
    spring: (x, y) => { dust(x, y, 5, 46, 5); ring(x, y - 3, 22, 'gold', .3, .4); sparks(x, y - 6, 5, 'steel', 110, 240, 0, 1) },
    glue: (x, y) => { drops(x, y - 6, 18, 'glue', 78, 4) },
    fire: (x, y) => { KIND.fire(x, y, NONE); later(.09, 'fire', x, y) },
    frost: (x, y) => { KIND.ice(x, y, NONE); ring(x, y - 3, 30, 'ice', .35, .4) },
    axe: (x, y) => { for (let i = 0; i < 9; i++) { const a = Math.PI * (.12 + i / 8 * .76), p = put(5, x + Math.cos(a) * 25, y - 44 + Math.sin(a) * 38, -Math.sin(a) * 90, Math.cos(a) * 60, .28); p.ramp = RAMP.steel; p.gl = 1; p.sz = 2 } sparks(x, y - 3, 9, 'spark', 120, 240, -.6); dust(x, y, 3, 36, 4); shake(1.5) },
    mimic: (x, y) => { bits(x, y - 6, 9, 'wood', 85); stars(x, y - 14, 3, 80); dust(x, y, 3, 30, 4) },
    tesla: (x, y, h) => {
      let fx = x, fy = y - 26, m = 0; const S = H.S
      if (S) for (const q of S.heroes) if (m < 3 && q.state !== 'dying' && q.state !== 'eaten' && Math.abs(q.y - y) < 6 && Math.abs(q.x - x) < 130) { bolt(fx, fy, q.x, q.y - 12); KIND.zap(q.x, q.y - 12, { n: 5 }); fx = q.x; fy = q.y - 12; m++ }
      if (!m) bolt(fx, fy, h ? h.x : x + RR(-20, 20), y - 4); KIND.zap(x, y - 26, NONE); flash(.1, LC.zap)
    },
    portal: (x, y) => { KIND.portal(x, y, NONE) },
    magnet: (x, y) => { for (let i = 0; i < 16; i++) { const a = R() * TAU, r = RR(26, 40), p = put(8, x, y - 20, 0, 0, RR(.3, .55)); p.u = a; p.v = r; p.ramp = i % 3 ? RAMP.magnet : RAMP.steel; p.gl = 1; p.g = .25; p.sz = RI(1, 2) } sparks(x, y - 20, 5, 'steel', 80) }
  }
  KIND.portalOut = (x, y) => KIND.portal(x, y, { out: 1 })
  KIND.death = (x, y) => { dust(x, y - 6, 6, 46, 7, 'white'); impact(x, y - 11, 1) }
  KIND.rubble = (x, y) => { dust(x, y + 5, 2, 12, 4); bits(x, y, 5, 'stone', 14, 3, 0, .1) }
  KIND.lava = (x, y) => { flames(x, y, 7, 14, 46, 6); sparks(x, y - 4, 4, 'spark', 90, 60, 0, 1, 1); light(x, y - 8, 80, LC.fire, .9, .5) }

  const on = () => {
    const E = H.on
    E('heroSpawn', ({ h }) => { if (h) dust(h.x, h.y, 3, 22, 4) })
    E('heroHit', ({ h, dmg, by, crit }) => {
      if (!h) return; const x = h.x + RR(-3, 3), y = h.y - (h.boss ? 20 : 13), dot = by === 'burn' || by === 'fire' && dmg < 2
      number(h, dmg || 0, by, crit)
      if (dot) { flames(x, y + 4, 2, 4, 30, 3); return }
      const kind = by === 'frost' ? 'ice' : by === 'tesla' ? 'zap' : by === 'bite' || by === 'spit' || by === 'slam' ? 'slime' : 'hit'
      impact(x, y, by === 'bite' ? 0 : crit ? 2 : h.boss ? 1 : 0, kind); if (by === 'frost') shards(x, y, 4, 80); else if (kind === 'slime') drops(x, y, 6, 'slime', 80, 3); else sparks(x, y, crit ? 9 : 3, kind === 'zap' ? 'zap' : 'spark', crit ? 130 : 75)
      const own = by === 'bite' || by === 'slam' || by === 'spit', dir = own ? Math.sign(h.x - (H.S?.gloop?.x ?? x)) || (H.S?.gloop?.dir || -1) : -(h.dir || 1); kick(h, dir, own ? 7 : crit ? 5 : 3)
      if (own) spray(x, y, 5, 'spark', 130, dir)
      if (crit) { stars(x, y - 4, 3, 85); shake(2) } else shake(h.boss ? 1 : .5)
    })
    E('heroDeath', ({ h, by }) => {
      if (!h) return; const x = h.x, y = h.y
      if (by === 'bite') { drops(x, y - 10, 12, 'slime', 110, 4, H.S?.gloop?.dir || -1); stars(x, y - 16, 3, 80) } else { KIND.death(x, y); stars(x, y - 14, 5, 100); later(.22, 'ghost', x, y) }
      if (by === 'fire' || by === 'burn') dust(x, y - 8, 4, 22, 6, 'smoke'); if (by === 'frost') shards(x, y - 10, 12, 130)
      light(x, y - 12, 60, LC.white, .5, .3); if (!h.boss) shake(1.8)
    })
    E('gold', ({ x, y, n }) => { if (n > 0 && x != null) coins(x, y ?? 296, n) })
    E('heroDodge', ({ h }) => { if (!h) return; dust(h.x - 6 * (h.dir || 1), h.y, 3, 24, 4); text(h.x, h.y - 34, H.T('MIS', 'MISS'), 'grey') })
    E('heroEscape', ({ h }) => { if (!h) return; dust(h.x, h.y, 6, 50, 5); for (let i = 0; i < 7; i++) { const p = put(0, h.x, h.y - 18, RR(-50, 50), -RR(40, 90), .5); p.ramp = RAMP.sweat; p.g = 260; p.sz = 2; p.gl = 1 } })
    E('heroSteal', ({ h }) => { if (!h) return; for (let i = 0; i < 9; i++) { const p = put(7, H.HOARD.x + RR(-10, 10), H.HOARD.y - 10, 0, 0, RR(.4, .6), 1); p.vx = (h.x - p.x) / p.life; p.vy = -110; p.g = 2 * (h.y - 14 - p.y - p.vy * p.life) / (p.life * p.life); p.sp = strips.coin1; p.gl = 2; p.u = R() * 8 } shake(2) })
    E('trapFire', ({ tr, h }) => { if (!tr) return; const s = H.slotPos(tr.slot); TF[tr.type]?.(s.x, s.y, h); if (tr.lvl > 2) sparks(s.x, s.y - 12, 5, 'gold', 90) })
    E('portal', ({ x, y, h }) => { KIND.portal(x, y, { n: 14, r: 16 }); later(.08, 'portalOut', h && h.dir < 0 ? 478 : 80, y) })
    E('heroBlock', ({ h }) => { if (!h) return; const p = h.y - (h.boss ? 20 : 12); ring(h.x, p, h.boss ? 30 : 18, 'moon', .3); sparks(h.x, p, 6, 'steel', 90); text(h.x, h.y - (h.boss ? 50 : 34), H.T('SCHILD', 'BLOCK'), 'ice') })
    E('heroHeal', ({ h }) => { if (!h) return; for (let i = 0; i < 6; i++) { const p = put(9, h.x + RR(-9, 9), h.y - RR(2, 14), 0, -RR(16, 34), RR(.5, .9)); p.t = -i * .06; p.ramp = RAMP.slime; p.gl = 1; p.sz = 2 } })
    E('heroBlink', ({ h }) => { if (h) { wisps(h.x, h.y - 12, 14, 18, 'portal', -1, .45); dust(h.x, h.y, 3, 26, 4, 'portalm') } })
    E('armorOff', ({ h }) => { if (h) { bits(h.x, h.y - 12, 9, 'steel', 95, 3); sparks(h.x, h.y - 12, 6, 'steel', 110); shake(1.5) } })
    E('photo', ({ h }) => { if (h) { impact(h.x + 9 * (h.dir || 1), h.y - 14, 2); light(h.x + 9 * (h.dir || 1), h.y - 14, 90, LC.white, 1.2, .2) } })
    E('bossTrick', ({ h, kind, slot }) => {
      if (!h) return; const y = h.y - 20
      if (kind === 'freeze' && slot != null) { const s = H.slotPos(slot); KIND.ice(s.x, s.y, NONE); for (let i = 0; i < 12; i++) { const u = i / 12, p = put(9, H.lerp(h.x, s.x, u), H.lerp(y, s.y - 10, u), 0, 6, .4); p.t = -u * .15; p.ramp = RAMP.ice; p.gl = 1; p.sz = 2 } }
      else if (kind === 'rage') { flames(h.x, h.y, 22, 14, 80, 6); ring(h.x, y, 46, 'fire', .45); light(h.x, y, 100, LC.fire, .9, .6); shake(4) }
      else if (kind === 'phase') { const T = BOSS[h.type] || BOSS.kingpip; ring(h.x, y, 70, T.r, .5); gather(h.x, y, 16, 50, T.r, .4); impact(h.x, y, 2, T.p); stars(h.x, y - 14, 6, 110); light(h.x, y, 120, T.l, .8, .5); shake(4); stop(.08) }
      else if (kind === 'shield') { ring(h.x, y, 30, 'portal', .5); glints(h.x, y, 14, 18, 20, 'moon') }
      else if (kind === 'summon') { ring(h.x, h.y - 3, 60, 'gold', .5, .3); dust(h.x, h.y, 6, 60, 5); stars(h.x, y - 12, 5, 90) }
      else if (kind !== 'blink') { dust(h.x, h.y - 30, 5, 34, 5, 'white'); stars(h.x, h.y - 38, 4, 80) }
    })
    E('achieve', () => { for (let i = 0; i < 3; i++) later(i * .22, 'firework', 240 + i * 80, 60 + (i & 1) * 26) })
    E('trapPlace', ({ tr }) => { const s = H.slotPos(tr.slot); KIND.build(s.x, s.y); shake(1.2) })
    E('trapUpgrade', ({ tr }) => { const s = H.slotPos(tr.slot); KIND.gold(s.x, s.y, { n: 22, w: 22, r: 30 }); sparks(s.x, s.y - 14, 12, 'gold', 110, 120, 0, .9, .8); stars(s.x, s.y - 16, tr.lvl || 2, 90) })
    E('trapSell', ({ slot }) => { const s = H.slotPos(slot); dust(s.x, s.y, 6, 44, 5); bits(s.x, s.y - 4, 7, 'wood', 60) })
    E('bite', ({ hit, auto }) => {
      const g = H.S?.gloop || H.GLOOP, d = g.dir || -1, k = auto ? 22 : 24, x = g.x + d * k, y = g.y - 13
      if (!hit) { slash(g.x + d * 16, y, d, 'slijm'); drops(x, y, 4, 'slime', 70, 3, d); return }
      slash(g.x + d * 16, y + 1, d, 'slijm'); impact(x + d * 4, y - 1, 1, 'slime'); drops(x, y, 14, 'slime', 135, 4, d); spray(x, y, 7, 'spark', 190, d); shake(2.6); light(x, y, 70, LC.green, .5, .25); if (!auto) stop(.075)
    })
    E('spit', ({ x, y }) => {
      const g = H.S?.gloop || H.GLOOP; if (x == null) return; const d = x < g.x ? -1 : 1, sx = g.x + 14 * d, sy = g.y - 20, T = .22
      spray(sx, sy, 5, 'slime', 110, d, .3, .25)
      for (let i = 0; i < 12; i++) { const p = put(6, sx, sy, 0, 0, T, 2); p.t = -i * .012; p.vx = (x - sx) / T; p.vy = (y - 8 - sy) / T - 90 * T * 2; p.g = 360; p.ramp = RAMP.slime; p.sz = i ? Math.max(2, 7 - (i >> 1)) : 9; p.gl = 2; p.u = 1 }
    })
    E('spitHit', ({ x, y, n: m }) => { const fl = floorAt(x, y); splash(x, y - 4, 10, 95); impact(x, y - 6, m ? 2 : 1, 'slime'); ring(x, y - 4, 30, 'slime', .3, .5); for (let i = -1; i < 2; i++) smear(x + i * 11, fl, 9 - Math.abs(i) * 3, 2.2); if (m) shake(1.6) })
    E('slam', () => {
      const g = H.S?.gloop || H.GLOOP; wave(g.x, g.y - 6); if (calm()) H.camera.shake = Math.min(H.camera.shake, 1.2); else shake(5.5)
      ring(g.x, g.y - 3, 105, 'slime', .42, .16); ring(g.x, g.y - 3, 62, 'gold', .3, .2); splash(g.x, g.y, 14, 150); dust(g.x, g.y, 8, 150, 7); light(g.x, g.y - 8, 120, LC.green, .7, .35); stop(.06)
      for (let i = 1; i < 5; i++) { later(i * .045, 'golf', g.x - i * 24, g.y); later(i * .045, 'golf', g.x + i * 24, g.y) } // schokgolf loopt over de vloer
      for (let i = 0; i < 5; i++) later(.08 + i * .05, 'rubble', H.clamp(g.x + RR(-100, 100), 74, 632), g.x > H.HALL_X ? 112 : g.y - 44)
    })
    E('nightStart', () => { for (let i = 0; i < 4; i++) dust(H.SHAFT_X, 100 + i * 45, 2, 14, 6, 'smoke') })
    E('nightEnd', ({ win, stars: st }) => { if (!win) return; confetti(120, 296, 60, 470, -1.2); confetti(500, 296, 60, 470, -1.94); for (let i = 0; i < 50; i++) { confetti(RR(0, 640), -8, 1, 40, Math.PI / 2); P[n - 1].t = -R() * 1.8 } flash(.22, LC.gold); for (let i = 0; i < (st || 0); i++) later(.35 + i * .35, 'firework', 200 + i * 120, 62 - (i % 2) * 22) })
    E('bossSpawn', () => { shake(5); flash(.18, LC.red); for (let i = 0; i < 12; i++) later(i * .07, 'rubble', RR(80, 620), pick([114, 182, 250])) })
    E('bossDeath', ({ h }) => {
      const x = h?.x ?? 300, y = (h?.y ?? 228) - 18; slow(calm() ? .6 : .22); shake(8); flash(.35, LC.white); wave(x, y); KIND.boom(x, y, { r: 80 }); stars(x, y, 9, 150); confetti(x, y, 40, 230, -Math.PI / 2)
      later(.12, 'boom', x - 16, y + 8); later(.24, 'boom', x + 17, y - 8); later(.36, 'boom', x - 4, y - 16); later(.5, 'ghost', x, y + 14)
    })
    E('hatGet', ({ id, x, y, fresh }) => hat(id, x ?? 300, y ?? 228, fresh))
    E('relicPick', () => { glints(320, 170, 30, 90, 50); confetti(320, 200, 16, 170, -Math.PI / 2) })
    E('ooze', ({ x, y }) => { // zakt weg: plas trekt dicht, slijm lekt aan de andere kant naar buiten
      const o = H.S?.gloop?.ooze, y1 = o ? o.y1 : y, x1 = o ? o.x1 : x; gather(x, y - 2, 9, 26, 'slime', .2); splash(x, y, 6, 60); smear(x, y, 26, .9); light(x, y - 6, 60, LC.green, .5, .3)
      later(.06, y1 > y ? 'lek' : 'wel', x1, y1 > y ? y1 - H.CEIL : y1)
    })
    E('oozed', ({ x, y }) => { splash(x, y, 12, 115); ring(x, y - 2, 34, 'slime', .3, .25); dust(x, y, 4, 60, 4); smear(x, y, 30, 1.3); light(x, y - 8, 70, LC.green, .6, .3); shake(.9) })
    E('hatGrab', ({ x, y }) => { gather(x, y - 8, 8, 22, 'gold', .2); ring(x, y - 7, 20, 'gold', .28, .7); glints(x, y - 10, 7, 12, 9); light(x, y - 8, 55, LC.gold, .6, .3) })
    E('hatBack', ({ x, y }) => { ring(x, y - 2, 18, 'slime', .28, .7); drops(x, y, 6, 'slime', 60, 3); glints(x, y - 6, 4, 9, 7, 'slime') })
    E('heroWind', ({ h }) => { if (!h) return; const f = h.face || h.dir || 1; gather(h.x + f * 10, h.y - (h.boss ? 26 : 15), h.boss ? 9 : 5, h.boss ? 26 : 16, 'magnet', .28); if (h.boss) dust(h.x, h.y, 2, 20, 5) })
    E('heroSwing', ({ h, hit }) => {
      if (!h) return; const f = h.face || h.dir || 1, y = h.y - (h.boss ? 20 : 12); slash(h.x + f * (h.boss ? 20 : 14), y, f, hit ? 'raak' : 'staal', h.boss); dust(h.x + f * (h.boss ? 34 : 24), h.y, h.boss ? 5 : 2, 36, h.boss ? 6 : 3)
      if (h.boss) { bits(h.x + f * 34, h.y, 6, 'stone', 80, 3); shake(2) } if (!hit) text(h.x + f * 26, h.y - 30, H.T('MIS', 'MISS'), 'grey')
    })
    E('gloopHit', ({ h, x, y }) => {
      const d = h ? Math.sign(x - h.x) || 1 : 1; impact(x - d * 11, y - 13, 1, 'hit'); drops(x, y - 12, 18, 'slime', 165, 4, d); drops(x, y - 14, 5, 'slime', 70, 3); spray(x, y - 12, 8, 'spark', 200, d, .6); stars(x, y - 22, 4, 100); ring(x, y - 12, 38, 'magnet', .3)
      for (let i = 1; i < 4; i++) smear(x + d * i * 14, y, 11 - i * 2, 1.8); light(x, y - 14, 90, LC.red, .55, .35); shake(4.5); flash(.08, LC.gold); stop(.11, true); text(x, y - 44, H.T('AU', 'OUCH'), 'red', 2, 0, 0, 2, 2)
    })
    E('heroShot', ({ s }) => { if (!s) return; const d = Math.sign(s.vx || 1), k = shotKind(s.kind); if (k === 'pijl') { lines(s.x, s.y, 4, 70, 'steel', d > 0 ? -.6 : -Math.PI - .4, d > 0 ? .6 : -Math.PI + .8, 5); return } impact(s.x, s.y, 1, k === 'ijs' ? 'ice' : k === 'magie' ? 'zap' : 'hit'); spray(s.x, s.y, 6, SHOT[k], 110, d); if (k === 'kogel') dust(s.x, s.y + 4, 3, 30, 5, 'smoke'); light(s.x, s.y, 60, SHOTL[k], .8, .2) })
    let lastKlap = -9
    E('guard', ({ x, y }) => { ring(x, y - 14, 30, 'ice', .4); ring(x, y - 14, 22, 'moon', .3); sparks(x, y - 14, 9, 'steel', 130); light(x, y - 14, 80, LC.ice, .7, .35); shake(1.5); stop(.06) }) // klap afgeweerd
    E('heartBack', ({ x, y }) => { const p = put(7, x, y, 0, -26, 1.3, 2); p.sp = strips.hart; p.gl = 1; p.u = -1; ring(x, y, 26, 'magnet', .4); glints(x, y, 8, 14, 12) })
    E('heroDizzy', ({ h }) => { if (!h) return; stars(h.x, h.y - 26, 4, 70); dust(h.x, h.y, 3, 30, 4) })
    E('heroLured', ({ h }) => { if (!h) return; const p = put(7, h.x, h.y - 40, 0, -8, .7, 2); p.sp = strips.uitroep; p.gl = 1; p.u = -1; glints(h.x, h.y - 30, 3, 8, 5) })
    E('crownThief', ({ h }) => { if (!h) return; glints(h.x, h.y - 28, 8, 12, 8); ring(h.x, h.y - 20, 30, 'gold', .4); light(h.x, h.y - 20, 70, LC.gold, .6, .5) })
    E('heroCharge', ({ h }) => { if (!h) return; const d = h.face || h.dir || 1; lines(h.x - d * 8, h.y - 12, 5, 120, 'moon', d > 0 ? Math.PI - .5 : -.5, d > 0 ? Math.PI + .5 : .5, 10); dust(h.x - d * 6, h.y, 4, 44, 5) })
    // baas: 'warn' = kracht verzamelen, 'go' = de klap, 'end' = uitblazen, bossOpen = nu slaan
    E('bossMove', ({ h, kind = '', phase, x, y }) => {
      const T = BOSS[h?.type] || BOSS.kingpip, bx = x ?? h?.x ?? 300, by = y ?? h?.y ?? 228, hx = h?.x ?? bx, hy = h?.y ?? by, d = h?.face || h?.dir || 1, k = String(kind).toLowerCase()
      if (phase === 'warn') { gather(hx, hy - 22, 14, 46, T.r, .45); ring(hx, hy - 2, 34, T.r, .5, .25); light(hx, hy - 20, 90, T.l, .55, .7); if (x != null && Math.abs(bx - hx) > 20) { glints(bx, by - 8, 8, 20, 8, T.r); ring(bx, by - 2, 30, 'magnet', .5, .22) } return }
      if (phase === 'end') { dust(hx, hy, 4, 34, 6); for (let i = 0; i < 3; i++) { const p = put(2, hx + d * 8, hy - 34, d * RR(6, 20), -12, .7); p.t = -i * .12; p.sp = strips.puff_white_3; p.a = .8 } return } // hijgen
      light(bx, by - 14, 120, T.l, .9, .4)
      if (/charge|dash|rush/.test(k)) { for (let i = 0; i < 6; i++) later(i * .06, 'golf', hx + d * i * 16, hy); lines(hx - d * 14, hy - 18, 6, 150, T.r, d > 0 ? Math.PI - .5 : -.5, d > 0 ? Math.PI + .5 : .5, 14); shake(2.5); return }
      if (/throw|shoot|shot/.test(k)) { spray(hx + d * 16, hy - 24, 12, T.r, 190, d); impact(hx + d * 18, hy - 24, 1, T.p); lines(hx + d * 14, hy - 24, 5, 120, T.r, d > 0 ? -.6 : -Math.PI - .6, d > 0 ? .6 : -Math.PI + .6, 9); shake(1.5); return }
      if (/summon|horn/.test(k)) { lines(hx + d * 8, hy - 36, 9, 130, T.r, -Math.PI + .2, -.2, 11); ring(hx, hy - 28, 44, T.r, .4); return }
      if (/blink|swap|hat/.test(k)) { wisps(hx, hy - 20, N(18), 30, T.r, -1, .5); KIND.plof(hx, hy - 14, NONE); return }
      impact(bx, by - 8, 2, T.p); ring(bx, by - 2, 74, T.r, .4, .2); for (let i = 1; i < 4; i++) { later(i * .05, 'golf', bx - i * 22, by); later(i * .05, 'golf', bx + i * 22, by) } bits(bx, by, 12, 'stone', 120, 4); T.x?.(bx, by); const snel = H.t - lastKlap < .45; lastKlap = H.t; shake(snel ? 1.8 : 5); if (!snel) stop(.05)
    })
    E('bossOpen', ({ h }) => { if (!h) return; ring(h.x, h.y - 20, 44, 'gold', .45); gather(h.x, h.y - 20, 12, 44, 'gold', .35); stars(h.x, h.y - 40, 6, 100); light(h.x, h.y - 20, 100, LC.gold, .8, .7); text(h.x, h.y, H.T('NU HAPPEN!', 'BITE NOW!'), 'gold', true, 0, 0, 2, 5) })
    E('introEnd', () => { H.fx.clear(); for (let i = 0; i < 4; i++) later(.1 + i * .16, 'gold', H.HOARD.x - 40 + i * 14, 290 - (i & 1) * 10); later(.05, 'plof', H.GLOOP.x, H.GLOOP.y) })
    E('unlock', () => glints(320, 170, 24, 90, 50, 'portal'))
    E('route', ({ lane }) => { const y = H.LANES[lane]; if (y) { dust(72, y, 4, 34, 5); glints(84, y - 16, 8, 14, 12) } })
    E('combo', ({ n, x, y, name }) => {
      n = n || 2; x = x ?? 300; y = y ?? 200; const c = n >= 6 ? 'purple' : n >= 4 ? 'red' : 'gold'
      if (name) text(x, y, name, c, true, 0, 0, n >= 5 && name.length < 15 ? 3 : 2, 4)
      ring(x, y - 10, 24 + Math.min(8, n) * 6, n >= 4 ? 'magnet' : 'gold', .38, .5); sparks(x, y - 14, 6 + n * 2, 'gold', 120); light(x, y - 14, 60 + Math.min(8, n) * 6, LC.gold, .55, .4); shake(Math.min(4.5, 1 + n * .6)); if (n >= 4) { stop(.09); flash(.1, LC.gold) }
    })
    E('hazard', ({ kind, slot, lane, warn }) => {
      const s = slot != null ? H.slotPos(slot) : null, y = s ? s.y : H.LANES[lane ?? 1]
      if (warn > 0 || warn === true) { if (s) glints(s.x, y - 10, 8, 18, 10, kind === 'spore' ? 'spore' : 'spark'); else for (let i = 0; i < 7; i++) if (/lava/.test(kind)) flames(90 + i * 60, y, 2, 10, 26, 3); else glints(90 + i * 60, y - 20, 2, 26, 14, 'moon'); if (kind !== 'spore') shake(1); return }
      if (/spor/.test(kind)) { const x = s ? s.x : 274; KIND.spore(x, y, { n: 9, w: 34 }); later(.15, 'spore', x - 20, y); later(.2, 'spore', x + 20, y); light(x, y - 12, 90, LC.green, .8, .8) }
      else if (/lava|forge/.test(kind)) { shake(3.5); for (let i = 0; i < 14; i++) later(i * .055, 'lava', 78 + i * 29, y) }
      else if (/ic|ijs|frost/.test(kind)) { for (let i = 0; i < 6; i++) later(i * .05, 'ice', 100 + i * 66, y) }
      else if (/moon|maan|swap/.test(kind)) { flash(.2, LC.soul); for (const l of H.LANES) { glints(277, l - 22, 12, 190, 16, 'moon') } wave(320, 60) }
    })
    E('win', () => {  for (let i = 0; i < 12; i++) later(i * .3, 'firework', RR(90, 550), RR(40, 150)); for (let i = 0; i < 60; i++) { confetti(RR(0, 640), -8, 1, 40, Math.PI / 2); P[n - 1].t = -1.5 - R() * 3 } })
    E('over', () => { shake(4); flash(.2, LC.red); dust(H.HOARD.x, H.HOARD.y, 9, 60, 7, 'smoke') })
  }

  // ---- omgeving per hoofdstuk: rekensom op de tijd, kost geen voorraad
  const NA = 46, AM = []; for (let i = 0; i < NA; i++) AM.push([H.hash(i), H.hash(i + 77), H.hash(i + 191), H.hash(i + 333)])
  const mod = (a, m) => ((a % m) + m) % m
  const inHall = (x, y) => y > 112 && y < 296 && (x > 488 || x > 68 && (y < 160 || y > 180 && y < 228 || y > 248))
  function ambient(ctx, emi) {
    const t = H.t, b = intro() ? (H.audio?.song?.() === 'jacht' ? 'jacht' : 'dorp') : H.biome()
    for (let i = 0; i < NA; i++) {
      if (H.opts.calm && i & 1) continue
      const a = AM[i], d = .4 + a[2] * .8, tw = Math.sin(t * (1 + a[3] * 2) + i * 2.4); let x, y
      if (b === 'dorp') { if (i > 15) break; x = mod(a[0] * 640 + Math.sin(t * .5 * d + i) * 26, 640); y = 190 + a[1] * 95 + Math.sin(t * .8 * d + i * 3) * 9; if (tw < .1) continue; emi.globalAlpha = tw * .8; emi.fillStyle = '#ffe28a'; emi.fillRect(x | 0, y | 0, 1, 1) } // vuurvliegjes
      else if (b === 'jacht') { if (i > 29) break; x = mod(a[0] * 640 + Math.sin(t * 1.3 * d + i) * 9 + t * 11, 640); y = 300 - mod(a[1] * 260 + t * 34 * d, 260); emi.globalAlpha = (.3 + .4 * Math.abs(tw)) * Math.min(1, (y - 40) / 90); emi.fillStyle = i % 3 ? '#ff8c3a' : '#ffd27a'; emi.fillRect(x | 0, y | 0, 1, i % 4 ? 1 : 2) } // vonken van fakkels
      else if (b === 'crypt') { x = mod(a[0] * 640 + t * 3 * d + Math.sin(t * .4 + i) * 9, 640); y = mod(a[1] * 296 + Math.sin(t * .3 + i * 3) * 12 - t * 1.6 * d, 296); if (tw > -.2) { ctx.globalAlpha = .34 + tw * .3; ctx.fillStyle = '#fff0cc'; ctx.fillRect(x | 0, y | 0, 1, 1) } }
      else if (b === 'fungal') { x = mod(a[0] * 640 + Math.sin(t * .5 * d + i) * 16, 640); y = mod(a[1] * 230 - t * 7 * d, 230) + 80; if (!inHall(x, y) && i % 3) continue; emi.globalAlpha = .35 + .35 * tw; emi.fillStyle = i % 4 ? '#8df0a4' : '#6fd8e8'; const s = i % 5 ? 1 : 2; emi.fillRect(x | 0, y | 0, s, s) }
      else if (b === 'frost') { const out = i < 32; x = mod(a[0] * 640 - t * 14 * d + Math.sin(t * d + i) * 10, 640); y = out ? mod(a[1] * 92 + t * 17 * d, 92) : 112 + mod(a[1] * 184 + t * 5 * d, 184); if (out) { ctx.globalAlpha = .85; ctx.fillStyle = i % 3 ? '#ffffff' : '#b8d4f4'; const s = i % 4 ? 1 : 2; ctx.fillRect(x | 0, y | 0, s, s) } else if (inHall(x, y) && tw > .3) { emi.globalAlpha = tw * .6; emi.fillStyle = '#bff0ff'; emi.fillRect(x | 0, y | 0, 1, 1) } }
      else if (b === 'forge') { if (i < 26) { x = mod(a[0] * 640 + Math.sin(t * 1.3 * d + i) * 9 + t * 4, 640); y = 300 - mod(a[1] * 300 + t * 20 * d, 300); emi.globalAlpha = (.35 + .4 * Math.abs(tw)) * Math.min(1, y / 80); emi.fillStyle = i % 3 ? '#ff8c3a' : '#ffd27a'; emi.fillRect(x | 0, y | 0, 1, i % 4 ? 1 : 2) } else { x = mod(a[0] * 640 + t * 8 * d, 640); y = mod(a[1] * 92 + t * 9 * d, 92); ctx.globalAlpha = .7; ctx.fillStyle = '#b6a4ac'; ctx.fillRect(x | 0, y | 0, i % 2 + 1, 1) } }
      else { x = mod(a[0] * 640 + t * 2.4 * d, 640); y = mod(a[1] * 296 + Math.sin(t * .35 + i) * 10 - t * 2 * d, 296); if (tw < 0) continue; emi.globalAlpha = tw * .6; emi.fillStyle = i % 3 ? '#d8d4ff' : '#fff0c4'; x |= 0; y |= 0; emi.fillRect(x, y, 1, 1); if (tw > .93 && i % 4 === 0) { emi.globalAlpha = .35; emi.fillRect(x - 1, y, 3, 1); emi.fillRect(x, y - 1, 1, 3) } }
    }
    ctx.globalAlpha = emi.globalAlpha = 1
  }

  // ---- helden: stof bij stappen, landen, vuur, ijs, sterretjes
  const HU = new Int32Array(64), HW = new Int32Array(64), HS = new Array(64).fill(''), HF = new Uint8Array(64)
  function heroes(dt) {
    const S = H.S; if (!S?.heroes) return
    for (const h of S.heroes) {
      const i = h.uid & 63, st = h.st || NONE, w = Math.floor((h.walk || 0) / 13), dead = h.state === 'dying' || h.state === 'eaten'
      if (HU[i] !== h.uid) { HU[i] = h.uid; HW[i] = w; HS[i] = h.state; HF[i] = 0 }
      if (HS[i] !== h.state) { if ((HS[i] === 'shaft' || HS[i] === 'ladder') && (h.state === 'lane' || h.state === 'hall')) { dust(h.x, h.y, 4, 38, h.boss ? 7 : 4); if (h.boss) shake(3); H.audio?.sfx?.('land', { x: h.x, vol: .5 }) } HS[i] = h.state }
      if (dead || h.phase && h.type === 'ghost') continue
      if (HW[i] !== w && !(st.fly > 0)) { HW[i] = w; if (h.state !== 'shaft' && h.state !== 'ladder') { if (h.boss) { dust(h.x - h.dir * 6, h.y, 2, 24, 5); shake(1); bits(h.x, h.y, 2, 'stone', 26) } else if (w & 1) { const p = put(2, h.x - h.dir * 6, h.y - 2, -h.dir * 9, -5, .38); p.sp = strips['puff_' + H.biome() + '_3']; p.a = .55; p.dr = 2 } H.audio?.sfx?.('step', { x: h.x, vol: h.boss ? 1 : .45, pitch: h.boss ? -9 : 0 }) } }
      if (HF[i] && !(st.fly > 0)) { dust(h.x, h.y, 5, 48, 5); stars(h.x, h.y - 8, 3, 70); H.audio?.sfx?.('land', { x: h.x }) } HF[i] = st.fly > 0 ? 1 : 0
      if (st.burn > 0 && R() < dt * 22) flames(h.x, h.y - 4, 1, h.boss ? 11 : 6, 34, h.boss ? 5 : 3)
      if (st.burn > 0 && R() < dt * 5) { const p = put(2, h.x, h.y - 24, RR(-5, 5), -20, .7); p.sp = strips.puff_smoke_3; p.a = .6 }
      if (st.freeze > 0 && R() < dt * 9) glints(h.x, h.y - 12, 1, 9, 12, 'ice')
      if (st.fly > 0 && R() < dt * 26) { const p = put(2, h.x, h.y - 10, 0, 0, .3); p.sp = strips.puff_white_3; p.a = .6 }
      if (st.slow > 0 && !(st.freeze > 0) && R() < dt * 6) drops(h.x + RR(-6, 6), h.y - 5, 1, 'glue', 20, 2)
    }
  }

  // ---- Gloop zelf: slijmstappen, spoor, val die klaar is, schoten die ergens op klappen
  KIND.golf = (x, y) => { if (x < 70 || x > 636) return; bits(x, y, 3, 'stone', 46, 3, 0, 1.3); dust(x, y, 1, 10, 5) }
  let gw = -1, gu = 0, boostT = 0, boostK = -1, wasCd = 0
  const SH = []
  const BOSS = { kingpip: { r: 'gold', p: 'hit', l: LC.gold }, frostqueen: { r: 'ice', p: 'ice', l: LC.ice, x: (x, y) => shards(x, y - 4, 10, 130) }, baronember: { r: 'fire', p: 'boom', l: LC.fire, x: (x, y) => flames(x, y, 12, 26, 60, 5) }, archmage: { r: 'portal', p: 'zap', l: LC.purple, x: (x, y) => wisps(x, y - 8, 12, 30, 'portal', -1, .5) }, hatmaker: { r: 'magnet', p: 'hit', l: LC.red, x: (x, y) => stars(x, y - 8, 5, 110) } }
  const SHOT = { pijl: 'steel', vuur: 'fire', ijs: 'ice', magie: 'portal', kogel: 'spark', tomaat: 'tomaat', munt: 'gold' }, SHOTL = { pijl: LC.white, vuur: LC.fire, ijs: LC.ice, magie: LC.purple, kogel: LC.fire, tomaat: LC.red, munt: LC.gold }
  const SK = {}, shotKind = k => SK[k] ||= (k => /arrow|pijl|bolt|dart/.test(k) ? 'pijl' : /fire|vuur|flame|ember|lava/.test(k) ? 'vuur' : /ice|ijs|frost|snow/.test(k) ? 'ijs' : /coin|munt|gold|goud/.test(k) ? 'munt' : /tomat|tomaat|food/.test(k) ? 'tomaat' : /cannon|kogel|bomb|iron|rock/.test(k) ? 'kogel' : 'magie')(String(k || '').toLowerCase())
  function gloop(dt) {
    const S = H.S, g = S?.gloop; if (!g) return
    const w = g.walk || 0; if (gw < 0 || w < gw || w - gw > 90) gw = w
    if (w - gw > 15 && !g.ooze) { gw = w; gu ^= 1; const d = g.dir || 1; smear(g.x - d * 10, g.y, 10 + (gu ? 3 : 0)); drops(g.x - d * 11, g.y - 3, 2, 'slime', 34, 2, -d); H.audio?.sfx?.('slijm', { x: g.x, pitch: gu ? 2 : -1, vol: .7 }) }
    // val naast Gloop
    const b = g.boost ?? -1, tr = b >= 0 && S.phase === 'night' ? S.traps?.[b] : null
    if (b !== boostK) { boostK = b; boostT = 0; wasCd = tr ? tr.cd : 0 }
    if (tr) { boostT += dt; if (wasCd > 0 && !(tr.cd > 0)) { const s = H.slotPos(b); ring(s.x, s.y - 2, 30, 'gold', .35, .3); glints(s.x, s.y - 12, 9, 20, 12); sparks(s.x, s.y - 4, 5, 'gold', 80, 60, 0, 1.2); light(s.x, s.y - 8, 70, LC.gold, .75, .45); H.audio?.sfx?.('klaar', { x: s.x }) } wasCd = tr.cd }
    // schoten die weg zijn: laat zien waar ze op klapten
    const A = S.shots; for (let i = SH.length - 1; i >= 0; i--) { const q = SH[i]; if (!A || !A.includes(q.s)) { SH[i] = SH[SH.length - 1]; SH.length--; const k = shotKind(q.s.kind); if (q.x > 60 && q.x < 640) { if (k === 'pijl') { bits(q.x, q.y, 4, 'wood', 70); sparks(q.x, q.y, 3, 'steel', 80) } else { impact(q.x, q.y, 1, k === 'ijs' ? 'ice' : k === 'magie' ? 'zap' : 'hit'); sparks(q.x, q.y, 8, SHOT[k], 120); if (k === 'ijs') shards(q.x, q.y, 5, 90) } } } else { q.x = q.s.x; q.y = q.s.y } }
    if (A) for (const s of A) { let on = false; for (const q of SH) if (q.s === s) { on = true; break } if (!on && SH.length < 24) SH.push({ s, x: s.x, y: s.y }) }
  }
  function update(dt) {
    if (stopT > 0) { if (H.t < stopT) H.camera.slow = .04; else { stopT = -1; H.camera.slow = Math.max(H.camera.slow, .55) } }
    if (H.opts.calm) { const c = H.camera; c.flash = 0; c.wave = null; if (c.shake > 1.2) c.shake = 1.2 } // rustig beeld geldt ook voor wat anderen aanvragen
    if (!(dt > 0)) return
    gloop(dt)
    for (const q of Q) if (q.on && (q.t -= dt) <= 0) { q.on = false; if (KIND[q.kind]) KIND[q.kind](q.x, q.y, q.n ? { n: q.n } : NONE) }
    heroes(dt)
    for (let i = n - 1; i >= 0; i--) {
      const p = P[i]; p.t += dt; if (p.t < 0) continue
      if (p.t >= p.life) { P[i] = P[--n]; P[n] = p; continue }
      if (p.k === 8) continue
      p.vy += p.g * dt; if (p.dr) { const k = Math.max(0, 1 - p.dr * dt); p.vx *= k; p.vy *= k }
      p.x += p.vx * dt; p.y += p.vy * dt
      if (p.y > p.fl && p.vy > 0) { if (p.bn) { p.y = p.fl; p.vy *= -p.bn; p.vx *= .6; if (p.vy > -18) { p.vy = 0; p.g = 0; p.vx = 0 } } else if (p.k === 6 || p.k === 3) { p.y = p.fl; p.vx = p.vy = p.g = 0; p.fl = 998; if (p.k === 6) p.v = 1 } }
    }
    for (const c of C) if (c.on) {
      c.t += dt
      if (c.st === 0) {
        c.vy += 520 * dt; c.x += c.vx * dt; c.y += c.vy * dt; if (c.x < 40) { c.x = 40; c.vx *= -1 } if (c.x > 632) { c.x = 632; c.vx *= -1 }
        if (c.y > c.fl) { c.y = c.fl; if (c.vy > 60) { c.vy *= -.48; if (R() < .3) H.audio?.sfx?.('clink', { x: c.x, vol: .3 }) } else c.vy = 0; c.vx *= .62 }
        if (c.t > c.wait) { c.st = 1; c.t = 0; c.sx = c.x; c.sy = c.y; c.tx = H.HOARD.x + RR(-13, 13); c.ty = H.HOARD.y - RR(10, 18); const L = Math.abs(c.tx - c.x); c.d = .42 + L / 1100; c.cx = c.x + (c.tx - c.x) * .35; c.cy = Math.min(c.y, c.ty) - 34 - L * .14 }
      } else {
        const u = c.t / c.d; if (u >= 1) { c.on = false; H.audio?.sfx?.('coin', { x: c.tx }); const p = put(9, c.tx, c.ty, 0, -8, .32); p.ramp = RAMP.gold; p.gl = 1; p.sz = 2 + c.s; if (c.s) sparks(c.tx, c.ty, 2 + c.s * 2, 'gold', 60); continue }
        const e = u * u * (1.6 - .6 * u), v = 1 - e, ox = c.x, oy = c.y; c.x = v * v * c.sx + 2 * v * e * c.cx + e * e * c.tx; c.y = v * v * c.sy + 2 * v * e * c.cy + e * e * c.ty
        if (R() < dt * 26) { const p = put(0, ox + RR(-1, 1), oy, 0, 6, .3); p.ramp = RAMP.gold; p.gl = 1; p.sz = 1 + (c.s > 1 ? 1 : 0) }
      }
    }
    for (const h of HT) if (h.on) {
      h.t += dt; const u = h.t / h.d; if (u >= 1) { h.on = false; const s = tower(); dust(s.x, s.y + 2, 4, 30, 4, 'white'); if (h.fresh) { KIND.gold(s.x, s.y, { n: 16 }); stars(s.x, s.y - 4, 5, 90) } else glints(s.x, s.y - 4, 5, 9, 6); H.audio?.sfx?.('hatland', { x: s.x }); continue }
      // eerst recht omhoog springen en tollen, dan in een boog naar de toren
      if (u < .3) { const k = u / .3; h.x = h.sx + (h.cx - h.sx) * .12 * k; h.y = h.sy - Math.sin(k * Math.PI * .5) * 30; h.rot = h.dir * k * TAU } else {
        const T = tower(); h.tx = T.x; h.ty = T.y; const k = (u - .3) / .7, e = k * k * (3 - 2 * k), v = 1 - e, ax = h.sx + (h.cx - h.sx) * .12, ay = h.sy - 30; h.x = v * v * ax + 2 * v * e * h.cx + e * e * h.tx; h.y = v * v * ay + 2 * v * e * h.cy + e * e * h.ty; h.rot = h.dir * TAU * (1 + e * 1) }
      if (R() < dt * (h.fresh ? 34 : 14)) glints(h.x, h.y - 5, 1, 6, 5, h.fresh ? 'gold' : 'soul')
    }
    for (const r of RG) if (r.on && (r.t += dt) >= r.d) r.on = false
    for (const b of BT) if (b.on && (b.t += dt) >= b.d) b.on = false
    for (const q of TX) if (q.on) { q.t += dt; q.y = Math.max(q.my, q.y + q.vy * dt * Math.max(0, 1 - q.t / q.d * 1.1)); if (q.t >= q.d) q.on = false }
    for (const q of SL) if (q.on && (q.t += dt) >= q.d) q.on = false
    for (const l of LI) if (l.t < l.d) l.t += dt
  }

  const blit = (g, s, f, x, y) => g.drawImage(s.c, f * s.w, 0, s.w, s.h, Math.round(x - s.w / 2), Math.round(y - s.h / 2), s.w, s.h)
  // ---- rechtstreeks uit de toestand getekend, zonder voorraad
  function vein(emi) { // druipen: groene aders in de rots tussen de twee vloeren
    const o = H.S?.gloop?.ooze; if (!o) return
    const u = Math.min(1, o.t / .34), a = u * 1.5 - .5, y0 = o.y0, y1 = o.y1; emi.fillStyle = '#8fe85c'
    for (let i = 0; i < 5; i++) for (let j = 0; j < 9; j++) { const k = a + j / 9 * .5; if (k < 0 || k > 1) continue; const x = o.x0 + (o.x1 - o.x0) * k + (i - 2) * 4 + Math.sin(k * 9 + i * 2) * 3, y = y0 + (y1 - y0) * k; emi.globalAlpha = .2 + .07 * j; emi.fillRect(Math.round(x), Math.round(y), i & 1 ? 1 : 2, 4) }
    emi.globalAlpha = 1
  }
  function boost(ctx, emi) { // energie stroomt van Gloop de val in; balk op de vloer loopt vol
    const S = H.S, g = S?.gloop, b = g?.boost ?? -1, tr = b >= 0 && S.phase === 'night' ? S.traps?.[b] : null; if (!tr) return
    const x = H.COLS[b % 5], y = H.LANES[b / 5 | 0], a = Math.min(1, boostT * 5), t = H.t
    if (!(tr.cd > 0)) { const q = .3 + .14 * Math.sin(t * 5); emi.globalAlpha = q * a; emi.fillStyle = '#ffe27a'; emi.fillRect(x - 21, y - 1, 42, 1); emi.fillRect(x - 21, y - 4, 1, 3); emi.fillRect(x + 20, y - 4, 1, 3); emi.globalAlpha = 1; H.light(x, y - 6, 44, LC.gold, .22 * a); return }
    const k = H.clamp(1 - tr.cd / (tr.cdMax || 1), 0, 1), w = Math.round(42 * k), sx = g.x, sy = g.y - 13, side = sx < x ? -1 : 1, far = Math.abs(sx - x) < 12 ? 16 : 0
    ctx.globalAlpha = a; ctx.fillStyle = '#1d3a2c'; ctx.fillRect(x - 21, y - 1, 42, 2); ctx.globalAlpha = 1
    emi.globalAlpha = .85 * a; emi.fillStyle = '#6fce4a'; emi.fillRect(x - 21, y - 1, w, 2); emi.fillStyle = '#f0ffb8'; emi.fillRect(x - 21 + Math.max(0, w - 2), y - 1, 2, 2)
    const m = H.opts.calm ? 4 : 8
    for (let i = 0; i < m; i++) { // parels in een boog, elk met een staartje
      const u = (t * 1.5 + i / m) % 1, s = i & 1 ? 1 : -1
      for (let j = 0; j < 3; j++) { const v = u - j * .045; if (v < 0) continue; const e = v * v * (3 - 2 * v), px = sx + (x - sx) * e + s * far * Math.sin(v * Math.PI), py = sy + (y - 3 - sy) * e - Math.sin(v * Math.PI) * 17; emi.globalAlpha = a * (j ? .45 - j * .12 : .95); emi.fillStyle = u > .65 ? '#fff0a0' : u > .3 ? '#c8f470' : '#7fdc54'; const q = j > 1 ? 1 : j ? 2 : 3; if (!j) { ctx.fillStyle = '#143022'; ctx.fillRect(Math.round(px) - 1, Math.round(py) - 1, 5, 5) } emi.fillRect(Math.round(px), Math.round(py), q, q) }
    }
    emi.globalAlpha = 1; H.light(x, y - 8, 46, LC.green, (.2 + .16 * k) * a)
  }
  function wind(ctx, emi) { // held haalt uit: uitroepteken naast het hoofd, en een blikkering vlak voor de klap
    const S = H.S; if (!S?.heroes) return
    for (const h of S.heroes) { if (!(h.wind > 0) || h.state === 'dying' || h.state === 'eaten') continue
      const k = 1 - h.wind / (h.windMax || 1), f = h.face || h.dir || 1, up = h.boss ? 40 : 25, s = strips.uitroep, y = h.y - up - Math.round(Math.max(0, 1 - k * 6) * -6); under(ctx, s, 0, h.x - f * (h.boss ? 20 : 13), y); blit(emi, s, k > .7 && !H.opts.calm && (H.t * 16 & 1) ? 1 : 0, h.x - f * (h.boss ? 20 : 13), y)
      if (k > .62) { const q = Math.sin((k - .62) / .38 * Math.PI), L = Math.round((h.boss ? 9 : 6) * q), x = Math.round(h.x + f * (h.boss ? 16 : 10)), yy = Math.round(h.y - (h.boss ? 34 : 21)); emi.fillStyle = '#ffffff'; emi.fillRect(x - L, yy, L * 2 + 1, 1); emi.fillRect(x, yy - L, 1, L * 2 + 1); if (L > 3) emi.fillRect(x - 1, yy - 1, 3, 3) } }
  }
  function trail(ctx, emi) { // plakkend spoor (vaardigheid): bobbelend slijm op de vloer
    const A = H.S?.trail; if (!A?.length || H.S.phase !== 'night') return
    for (let i = Math.max(0, A.length - 30); i < A.length; i++) { const q = A[i], k = Math.min(1, q.t / .8), w = Math.round(20 * k), x = Math.round(q.x), y = H.LANES[q.lane] ?? q.y, b = (H.t * 1.7 + i * .37) % 1; ctx.fillStyle = '#1f5d4c'; ctx.fillRect(x - (w >> 1), y, w, 2); ctx.fillStyle = '#6fce4a'; ctx.fillRect(x - (w >> 1) + 1, y - 1, Math.max(1, w - 2), 1); if (b < .5 && w > 8) { ctx.fillStyle = '#b4f060'; ctx.fillRect(x + (i * 5 % 9) - 4, y - 2, 2, 1) } emi.globalAlpha = .3 * k; emi.fillStyle = '#6fce4a'; emi.fillRect(x - (w >> 1), y - 1, w, 1) } emi.globalAlpha = 1
  }
  function shots(ctx, emi) { // ballen en pijlen met spoor en licht
    const A = H.S?.shots; if (!A) return; let lit = 0
    for (const s of A) {
      const k = shotKind(s.kind), r = RAMP[SHOT[k]], v = Math.hypot(s.vx || 1, s.vy || 0) || 1, dx = (s.vx || 1) / v, dy = (s.vy || 0) / v, x = s.x, y = s.y
      if (k === 'pijl') {
        emi.fillStyle = '#ffffff'; for (let j = 12; j < 30; j += 1) { emi.globalAlpha = .5 * (1 - (j - 12) / 18); emi.fillRect(Math.round(x - dx * j), Math.round(y - dy * j), 1, 1) } emi.globalAlpha = 1
        ctx.fillStyle = DARK; for (let j = -1; j < 13; j++) ctx.fillRect(Math.round(x - dx * j) - 1, Math.round(y - dy * j) - 1, 3, 3)
        for (let j = 0; j < 12; j++) { const c = j < 3 ? '#f4faff' : j > 8 ? '#e2465a' : '#c98c50', o = j > 8 || j === 1 || j === 2 ? 1 : 0; ctx.fillStyle = c; ctx.fillRect(Math.round(x - dx * j), Math.round(y - dy * j) - o, 1, o * 2 + 1); emi.globalAlpha = j < 3 ? .9 : .4; emi.fillStyle = c; emi.fillRect(Math.round(x - dx * j), Math.round(y - dy * j) - o, 1, o * 2 + 1) } emi.globalAlpha = 1; continue
      }
      const solid = k === 'kogel' || k === 'tomaat' || k === 'munt', R0 = k === 'munt' || k === 'tomaat' ? 3 : 4, m = H.opts.calm ? 4 : 7
      for (let j = m; j > 0; j--) { const q = Math.max(1, Math.round((R0 - 1) * (1 - j / (m + 1)))), wob = Math.sin(H.t * 22 - j * 1.1) * j * .35, X = Math.round(x - dx * j * 3.4 - dy * wob), Y = Math.round(y - dy * j * 3.4 + dx * wob), G = solid ? ctx : emi; G.globalAlpha = .62 - j * .07; G.drawImage(disc(k === 'kogel' ? '#8d8399' : r[Math.min(r.length - 1, 2 + (j >> 1))]), q * 16, 0, 16, 16, X - 8, Y - 8, 16, 16) } emi.globalAlpha = ctx.globalAlpha = 1
      const X = Math.round(x) - 8, Y = Math.round(y) - 8; ctx.drawImage(disc(DARK), Math.min(7, R0 + 1) * 16, 0, 16, 16, X, Y, 16, 16)
      if (k === 'munt') { blit(ctx, strips.coin2, H.t * 18 & 7, x, y); emi.globalAlpha = .7; blit(emi, strips.coin2, H.t * 18 & 7, x, y); emi.globalAlpha = 1 }
      else if (k === 'kogel') { ctx.drawImage(disc('#4b4560'), R0 * 16, 0, 16, 16, X, Y, 16, 16); ctx.drawImage(disc('#8d86a8'), (R0 - 2) * 16, 0, 16, 16, X - 1, Y - 1, 16, 16); emi.fillStyle = '#ffd890'; emi.fillRect(X + 6, Y + 5, 2, 2) }
      else { const g = solid ? ctx : emi; g.drawImage(disc(r[3]), R0 * 16, 0, 16, 16, X, Y, 16, 16); g.drawImage(disc(r[2]), (R0 - 1) * 16, 0, 16, 16, X, Y, 16, 16); if (R0 > 3) g.drawImage(disc(r[0]), (R0 - 3) * 16, 0, 16, 16, X + Math.round(dx), Y - 1, 16, 16); if (solid) { emi.globalAlpha = .4; emi.drawImage(disc(r[2]), R0 * 16, 0, 16, 16, X, Y, 16, 16); emi.globalAlpha = 1 } }
      if (lit++ < 4) H.light(x, y, 52, SHOTL[k], k === 'tomaat' ? .25 : .6)
    }
  }
  function draw(ctx, emi) {
    ambient(ctx, emi); trail(ctx, emi); vein(emi); boost(ctx, emi)
    let m = 0; for (const l of LI) if (l.t < l.d && m++ < 6) { const k = 1 - l.t / l.d; H.light(l.x, l.y, l.r, l.col, l.p * k) }
    for (let pass = 0; pass < 2; pass++) for (let i = 0; i < n; i++) { // eerst wolkjes, dan wat gloeit
      const p = P[i]; if (p.t < 0 || (p.k === 2) !== (pass === 0)) continue
      const u = p.t / p.life, g = p.gl ? emi : ctx, r = p.ramp, x = Math.round(p.x), y = Math.round(p.y)
      switch (p.k) {
        case 0: { const s = u > .7 ? 1 : p.sz; g.fillStyle = r[Math.min(r.length - 1, u * r.length | 0)]; g.fillRect(x, y - s, s, s); break }
        case 1: { const s = Math.max(1, Math.round(p.sz * (u < .2 ? .6 + u * 2 : 1.15 - u))), xx = x + Math.round(Math.sin(p.t * 14 + p.u) * 1.6), c = r[Math.min(r.length - 1, u * r.length | 0)]; ctx.globalAlpha = .8; ctx.drawImage(disc(DARK), s * 16, 0, 16, 16, xx - 8, y - 8, 16, 16); ctx.globalAlpha = 1; g.drawImage(disc(c), s * 16, 0, 16, 16, xx - 8, y - 8, 16, 16); g.fillStyle = c; const sw = Math.sin(p.t * 19 + p.u) > 0 ? 1 : -1; g.fillRect(xx - s + 1, y - s, s * 2 - 1, 2); g.fillRect(xx - (s >> 1), y - s - 2, s, 2); if (s > 1) { g.fillRect(xx - (s >> 2) + (sw > 0 ? 1 : 0), y - s - 4, Math.max(1, s >> 1), 2); g.fillRect(xx + sw, y - s - 6, 1, 2) } if (s > 2 && u < .6) g.drawImage(disc(r[Math.max(0, (u * r.length | 0) - 1)]), (s - 2) * 16, 0, 16, 16, xx - 8, y - 7, 16, 16); break }
        case 2: g.globalAlpha = p.a; blit(g, p.sp, Math.min(p.sp.n - 1, u * p.sp.n | 0), x, y); g.globalAlpha = 1; break
        case 3: { const c = Math.cos(p.t * p.v + p.u), w = Math.max(1, Math.round(p.sz * Math.abs(c))); if (u > .85 && (p.t * 20 & 1)) break; const wob = p.g ? Math.round(Math.sin(p.t * 4 + p.u) * 2) : 0; ctx.fillStyle = DARK; ctx.fillRect(x + wob, y, p.sz, w); emi.fillStyle = p.col; emi.globalAlpha = c > 0 ? .95 : .6; emi.fillRect(x + wob, y, p.sz, w); emi.globalAlpha = 1; break }
        case 5: { const v = Math.hypot(p.vx, p.vy), len = Math.min(5, v * .03) | 0, dx = v ? p.vx / v : 0, dy = v ? p.vy / v : 0, ci = Math.min(r.length - 1, u * r.length | 0); for (let j = len; j >= 0; j--) { g.fillStyle = r[Math.min(r.length - 1, ci + (j >> 1))]; g.fillRect(Math.round(p.x - dx * j), Math.round(p.y - dy * j) - 1, j ? 1 : p.sz, j ? 1 : p.sz) } break }
        case 6: { // druppel, wordt plasje op de grond
          if (p.v) { g.fillStyle = r[3]; const w = p.sz + 2; ctx.globalAlpha = 1 - u * .6; ctx.fillStyle = r[3]; ctx.fillRect(x - (w >> 1), y - 1, w, 1); ctx.fillStyle = r[1]; ctx.fillRect(x - (w >> 2), y - 1, 1, 1); ctx.globalAlpha = 1; break }
          const s = p.sz; if (s > 2) { const k = s >> 1; if (p.gl) ctx.drawImage(disc(DARK), (k + 2) * 16, 0, 16, 16, x - 8, y - 8, 16, 16); else emi.globalAlpha = .14; for (let z = p.gl ? 1 : 0; z < 2; z++) { const q = z ? emi : ctx; q.drawImage(disc(r[3]), (k + 1) * 16, 0, 16, 16, x - 8, y - 8, 16, 16); q.drawImage(disc(r[2]), k * 16, 0, 16, 16, x - 8, y - 8, 16, 16); q.fillStyle = r[0]; q.fillRect(x - 1, y - 1, 1, 1) } emi.globalAlpha = 1 } else { ctx.fillStyle = r[2]; ctx.fillRect(x, y - s, s, s + (p.vy > 60 ? 1 : 0)); ctx.fillStyle = r[0]; ctx.fillRect(x, y - s, 1, 1) } break }
        case 7: { const f = p.u < 0 ? Math.min(p.sp.n - 1, u * p.sp.n | 0) : (p.u + p.t * 11 | 0) % p.sp.n; if (u > .8 && p.u >= 0 && (p.t * 24 & 1)) break; if (p.gl === 1) under(ctx, p.sp, f, x, y); else blit(ctx, p.sp, f, x, y); if (p.gl) { emi.globalAlpha = p.gl === 2 ? .55 : 1; blit(emi, p.sp, f, x, y); emi.globalAlpha = 1 } break }
        case 8: { // spiraal naar binnen (g>0) of naar buiten
          const k = p.g > 0 ? 1 - u : u, d = p.v * k, a = p.u + p.t * 7 * (Math.abs(p.g) < 1 ? .3 : 1); for (let j = 0; j < 4; j++) { const aa = a - j * .22 * (Math.abs(p.g) < 1 ? .2 : 1), rr = d + (p.g > 0 ? j * 1.2 : -j * 1.2); if (rr < 0) break; g.fillStyle = r[Math.min(r.length - 1, (p.g > 0 ? 1 - k * .6 : u) * r.length * .6 + j | 0)]; const s = j ? 1 : p.sz; g.fillRect(Math.round(p.x + Math.cos(aa) * rr), Math.round(p.y + Math.sin(aa) * rr * .8), s, s) } break }
        case 9: { const s = Math.round(p.sz * Math.sin(u * Math.PI) * 1.3), c = r[1 + (u * 2 | 0)]; g.fillStyle = c; g.fillRect(x, y, 1, 1); if (s > 0) { g.fillRect(x - s, y, s * 2 + 1, 1); g.fillRect(x, y - s, 1, s * 2 + 1); g.fillStyle = r[0]; g.fillRect(x, y, 1, 1) } break }
        case 11: { // slijmspoor op de vloer: krimpt en droogt op
          const w = Math.max(1, Math.round(p.sz * (1 - u * u))), a = u > .6 ? (1 - u) / .4 : 1; ctx.globalAlpha = a; ctx.fillStyle = r[4]; ctx.fillRect(x - (w >> 1), y, w, 1); ctx.fillStyle = r[2]; ctx.fillRect(x - (w >> 1) + 1, y - 1, Math.max(1, w - 2), 1); if (w > 4) { ctx.fillStyle = r[0]; ctx.fillRect(x - (w >> 2), y - 1, 1, 1) } emi.globalAlpha = .22 * a; emi.fillStyle = r[2]; emi.fillRect(x - (w >> 1) + 1, y - 1, Math.max(1, w - 2), 1); ctx.globalAlpha = emi.globalAlpha = 1; break }
        case 12: { // streep die van je af schiet: schreeuw, schrik, wind
          const v = Math.hypot(p.vx, p.vy) || 1, L = p.sz * (1 - u), dx = p.vx / v, dy = p.vy / v; g.fillStyle = r[Math.min(r.length - 1, u * r.length | 0)]; for (let j = 0; j < L; j++) g.fillRect(Math.round(p.x + dx * j), Math.round(p.y + dy * j), 1, 1); break }
        case 10: { const k = u < .12 ? u / .12 : u > .6 ? (1 - u) / .4 : 1; const f = (p.t * 5 | 0) % 2, xx = p.x + Math.sin(p.t * 3.4 + p.u) * 5; ctx.globalAlpha = .7 * k; under(ctx, p.sp, f, xx, p.y); emi.globalAlpha = .55 * k; blit(emi, p.sp, f, xx, p.y); ctx.globalAlpha = emi.globalAlpha = 1; break }
      }
    }
    for (const q of SL) if (q.on) { const sp = strips['zwaai_' + q.k + (q.big ? 2 : 1) + (q.dir > 0 ? 'r' : 'l')], f = Math.min(sp.n - 1, q.t / q.d * sp.n | 0); under(ctx, sp, f, q.x, q.y); emi.globalAlpha = .72; blit(emi, sp, f, q.x, q.y); emi.globalAlpha = 1 }
    shots(ctx, emi)
    for (const r of RG) if (r.on) { const u = r.t / r.d, e = 1 - (1 - u) * (1 - u), rad = r.r * (.38 + .62 * e), c = r.ramp[Math.min(r.ramp.length - 1, 1 + u * (r.ramp.length - 1) | 0)], st = Math.max(10, rad * (u < .3 ? 3.4 : 4) | 0), s = u < .3 && r.r > 24 ? 2 : 1; emi.fillStyle = c; for (let i = 0; i < st; i++) { if (u > .5 && (i + (r.t * 30 | 0)) % 4 < (u - .5) * 6) continue; const a = i / st * TAU; emi.fillRect(Math.round(r.x + Math.cos(a) * rad), Math.round(r.y + Math.sin(a) * rad * r.fl), s, s) } }
    for (const b of BT) if (b.on) zig(emi, b)
    for (const c of C) if (c.on) { const s = strips['coin' + c.s], f = (c.ph + H.t * (c.st ? 16 : c.vy ? 11 : 0)) & 7; blit(ctx, s, f, c.x, c.y); emi.globalAlpha = .6; blit(emi, s, f, c.x, c.y); emi.globalAlpha = 1 }
    for (const h of HT) if (h.on) { if (H.hatart?.draw) { opt.rot = Math.round(h.rot / (TAU / 16)) * (TAU / 16); opt.flip = h.dir < 0; H.hatart.draw(ctx, h.id, Math.round(h.x), Math.round(h.y), opt); emi.globalAlpha = .28; H.hatart.draw(emi, h.id, Math.round(h.x), Math.round(h.y), opt); emi.globalAlpha = 1 } else { const f = Math.abs(Math.round(h.rot / (TAU / 4))) & 3; blit(ctx, strips.hat, f, h.x, h.y - 4); emi.globalAlpha = .4; blit(emi, strips.hat, f, h.x, h.y - 4); emi.globalAlpha = 1 } }
    stun(emi); wind(ctx, emi)
    for (const q of TX) if (q.on) write(ctx, emi, q)
  }
  const under = (g, s, f, x, y) => g.drawImage(s.d, f * s.w, 0, s.w, s.h, Math.round(x - s.w / 2), Math.round(y - s.h / 2), s.w, s.h)
  const opt = { flip: false, rot: 0 }
  function stun(emi) { const S = H.S; if (S?.heroes) for (const h of S.heroes) if (h.st?.stun > 0 && h.state !== 'dying' && h.state !== 'eaten') for (let i = 0; i < 3; i++) { const a = H.t * 5 + i * TAU / 3, s = Math.sin(a); blit(emi, s > 0 ? strips.star : strips.mini, s > 0 ? (H.t * 8 + i | 0) % strips.star.n : 0, h.x + Math.cos(a) * (h.boss ? 16 : 10), h.y - (h.boss ? 46 : 29) + s * 3) } }
  function zig(g, b) { // bliksem met vertakking, springt elke 40 ms
    const fr = b.t / (H.opts.calm ? .3 : .045) | 0, L = Math.hypot(b.x1 - b.x0, b.y1 - b.y0), m = Math.max(3, L / 9 | 0), nx = -(b.y1 - b.y0) / (L || 1), ny = (b.x1 - b.x0) / (L || 1), u = b.t / b.d
    for (let w = u < .5 ? 0 : 1; w < 2; w++) { let px = b.x0, py = b.y0
      for (let i = 1; i <= m; i++) { const k = i / m, j = i === m ? 0 : (H.hash(b.s + i * 7.3 + fr * 31) - .5) * 15, x = b.x0 + (b.x1 - b.x0) * k + nx * j, y = b.y0 + (b.y1 - b.y0) * k + ny * j; g.fillStyle = w ? (u < .6 ? '#ffffff' : '#a8d4ff') : '#5a6cff'; seg(g, px, py, x, y, w ? 1 : 3)
        if (w && i % 3 === 1 && u < .7) { g.fillStyle = '#8fb8ff'; seg(g, x, y, x + (H.hash(b.s + i + fr) - .5) * 18, y + H.hash(b.s + i * 3 + fr) * 12, 1) } px = x; py = y } }
  }
  function seg(g, x0, y0, x1, y1, w) { const m = Math.max(1, Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)) | 0), o = w >> 1; for (let i = 0; i <= m; i++) g.fillRect(Math.round(x0 + (x1 - x0) * i / m) - o, Math.round(y0 + (y1 - y0) * i / m) - o, w, w) }
  function write(ctx, emi, q) {
    const a = atlas(q.col, q.sc), wh = q.big && q.t < .07 ? atlas('white', q.sc) : a, u = q.t / q.d, len = q.s.length; let x = q.x - q.w / 2
    const al = u > .78 ? Math.max(0, (1 - u) / .22) : 1, pop = q.t < .1 ? -Math.round(Math.sin(q.t / .1 * Math.PI) * 3 * q.sc) : 0; if (al < 1) ctx.globalAlpha = emi.globalAlpha = al
    for (let i = 0; i < len; i++) { const c = GL[q.s[i]]; if (!c) { x += 4 * q.sc; continue }
      let dy = pop; if (q.big) { const t = q.t - i * .006; if (t < 0) { x += (c.w + 1) * q.sc; continue } dy = t < .14 ? Math.round(Math.cos(t / .14 * 4.2) * 5 * (1 - t / .14)) : H.opts.calm ? 0 : Math.round(Math.sin(q.t * 8 - i * .7) * 1.2 * (1 - u)) }
      const X = Math.round(x) - 1, Y = Math.round(q.y) - 1 + dy; ctx.drawImage(a.s, c.i * a.cw, 0, a.cw, a.ch, X, Y, a.cw, a.ch); emi.drawImage(wh.g, c.i * a.cw, 0, a.cw, a.ch, X, Y, a.cw, a.ch); x += (c.w + 1) * q.sc }
    ctx.globalAlpha = emi.globalAlpha = 1
  }

  H.fx = {
    init() {
      loadFont()
      for (const k in DUST) for (const s of [3, 5, 7]) strips['puff_' + k + '_' + s] = puff(DUST[k], s)
      const HK = { hit: ['#ffffff', '#fff3b4', '#ffc85a', '#f07c3c', '#a83c4c'], ice: ['#ffffff', '#d4f8ff', '#86dcff', '#4a96e4', '#3c58b0'], zap: ['#ffffff', '#dcecff', '#9cbcff', '#6c74f4', '#5038b0'], slime: ['#ffffff', '#ecffb4', '#a8ea5c', '#4cb050', '#24705c'], boom: ['#ffffff', '#ffeaa0', '#ffae48', '#e85a34', '#7c2c50'] }
      for (const k in HK) { strips['pow_' + k + '_1'] = pow(7, HK[k], 6, .3); strips['pow_' + k + '_2'] = pow(12, HK[k], 8, .2); strips['pow_' + k + '_3'] = pow(20, HK[k], 10, .1) }
      const ZW = { staal: ['#ffffff', '#cfe4ff', '#7f97cc'], raak: ['#ffffff', '#ffe08a', '#f0603c'], slijm: ['#f4ffc8', '#a8ea5c', '#3f9a54'] } // zwaai: sikkel die van boven naar voren veegt
      const zwaai = (R0, cols, dir) => { const S = R0 * 2 + 5, c = S / 2; return strip(S, S, 5, (x, y, f) => {
        const dx = (x + .5 - c) * dir, dy = y + .5 - c, d = Math.hypot(dx, dy) / R0, a = Math.atan2(dy, dx), head = [-.9, .1, .75, .95, 1][f], tail = [-1.9, -1.8, -1.2, -.3, .35][f]; if (a > head || a < tail || d > 1) return null
        const u = (a - tail) / (head - tail), th = [.3, .42, .38, .22, .1][f] * Math.sin(Math.min(1, u * 1.15) * Math.PI * .62 + .15); if (d < 1 - th) return null
        const e = (1 - d) / th; return e < .3 ? cols[1] : e < .72 && u > .3 ? cols[0] : u < .25 ? cols[2] : cols[1] }) }
      for (const k in ZW) for (const [z, r0] of [[1, 19], [2, 30]]) { strips['zwaai_' + k + z + 'r'] = zwaai(r0, ZW[k], 1); strips['zwaai_' + k + z + 'l'] = zwaai(r0, ZW[k], -1) }
      strips.hart = bmp([['.oo.oo.', 'orrorro', 'orwrrro', 'orrrrro', '.orrro.', '..oro..', '...o...']], { o: '#5a1230', r: '#ff5a6c', w: '#fff0e0' })
      strips.uitroep = bmp([['.rrr.', 'rwyyr', 'rwyyr', 'rwyyr', '.ryr.', '.ryr.', '.rrr.', '.ryr.', '.rrr.'], ['.rrr.', 'rwwwr', 'rwwwr', 'rwwwr', '.rwr.', '.rwr.', '.rrr.', '.rwr.', '.rrr.']], { r: '#c22a40', w: '#fff6d0', y: '#ffb43c' })
      strips.coin0 = coinStrip(2); strips.coin1 = coinStrip(3); strips.coin2 = coinStrip(5)
      const Y = { o: '#a8541c', y: '#ffd84a', w: '#fffbd8', d: '#f0a032' }
      strips.star = bmp([['...o...', '..owo..', 'ooowyoo', 'owyyydo', '.oyydo.', '.oydyo.', '.oo.oo.'], ['..oo...', '..owoo.', 'oowyydo', 'owyyyo.', '.oyydo.', '..oydo.', '...oo..'], ['.oo....', '.owoooo', '.owyydo', 'owyyyo.', 'oodydo.', '..oddo.', '..ooo..'], ['....oo.', 'oooowo.', 'oyywdo.', '.oyyydo', '.oydooo', '.oddo..', '..ooo..']], Y)
      strips.mini = bmp([['.y.', 'ydy', '.y.']], { y: '#c88a3a', d: '#ffd84a' })
      const I = { b: '#3d6cc0', c: '#8fe3ff', w: '#ffffff', m: '#5ab0ee' }
      strips.shard = bmp([['...b...', '..bwb..', '..bcb..', '..bcmb.', '..bmb..', '...b...', '.......'], ['.......', '.bbb...', '.bwcb..', '..bcmb.', '...bmb.', '....bb.', '.......'], ['.......', '.......', '.bbbb..', 'bwccmb.', '.bbbbb.', '.......', '.......'], ['.......', '....bb.', '...bwb.', '..bcmb.', '.bcmb..', '.bbb...', '.......']], I)
      const G = { l: '#ffe69a', o: '#4a62b0', w: '#f4fdff', b: '#c2e8fa', s: '#86b4e0', e: '#2c3470', p: '#f0a8c8' }
      strips.ghost = bmp([['...lllll...', '..l.....l..', '...lllll...', '...ooooo...', '..owwwwbo..', '.owwwwwbbo.', '.owewwewbo.', '.owewwewbo.', '.opwwwwpbo.', '.owwweewbo.', 'owwwwwwbbso', 'owwwwwwbbso', '.owwbwwbso.', '..oo.oo.oo.', '...........'], ['...lllll...', '..l.....l..', '...lllll...', '...ooooo...', '..owwwwbo..', '.owwwwwbbo.', '.owewwewbo.', '.owewwewbo.', '.opwwwwpbo.', '.owwweewbo.', '.owwwwwbbo.', 'owwwwwwbbso', 'owwwbwwbbso', '.obwoowbso.', '..oo..oo...']], G)
      const K = { o: '#3a2038', r: '#b8485a', h: '#e88a7c', b: '#f0c050' }
      strips.hat = bmp([['....ooo....', '...ohrro...', '..ohrrrro..', '..obbbbbo..', '.ohrrrrrro.', 'ohhrrrrrrro', '.ooooooooo.'], ['.....oo....', '....ohho...', '.oooorho...', 'orrrbrho...', 'orrrbrho...', '.oooorho...', '.....oo....'], ['.ooooooooo.', 'orrrrrrrhho', '.orrrrrrho.', '..obbbbbo..', '..orrrrho..', '...orrho...', '....ooo....'], ['....oo.....', '...ohho....', '...ohroooo.', '...ohrbrrro', '...ohrbrrro', '...ohroooo.', '....oo.....']], K)
      for (const k in RAMP) for (const c of RAMP[k]) disc(c); for (const c in SHADE) { atlas(c, 1); atlas(c, 2); if (c === 'red' || c === 'purple' || c === 'white') atlas(c, 3) }
      on()
    },
    update, draw, burst, text, coins, hat, confetti,
    scroll(dx) { for (let i = 0; i < n; i++) P[i].x -= dx; for (const l of [RG, SL, TX, LI, Q]) for (const q of l) q.x -= dx; for (const c of C) { c.x -= dx; c.sx -= dx } }, // camera schoof dx naar rechts (dorp)
    stop, slash, recoil: h => { for (const q of RC) if (q.uid === h.uid) { const t = H.t - q.t; return t < .2 ? Math.round(q.d * q.p * (t < .04 ? 1 : 1 - (t - .04) / .16)) : 0 } return 0 }, // zoveel px opzij tekenen na een klap
    hatsInAir: () => { let m = 0; for (const h of HT) if (h.on) m++; return m }, // gloopart kan zoveel bovenste hoeden nog verbergen
    clear() { n = 0; SH.length = 0; stopT = -1; for (const l of [C, HT, RG, BT, TX, Q, SL]) for (const q of l) q.on = false; for (const l of LI) l.t = l.d },
    stats: () => ({ n, coins: C.filter(c => c.on).length, text: TX.filter(c => c.on).length, groot: TX.filter(c => c.on && c.sc > 1).length, teksten: TX.filter(c => c.on).map(c => ({ s: c.s, x: c.x - c.w / 2, x1: c.x + c.w / 2, y: c.y, sc: c.sc })) }), RAMP
  }
})()
