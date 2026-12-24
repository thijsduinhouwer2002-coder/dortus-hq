'use strict'
/*WERKER*/
// De tien vallen in pixelkunst. Alles wordt bij het laden een keer getekend (beelden per val, niveau en stand), daarna alleen gekopieerd.
;(() => {
  const PI = Math.PI, sin = Math.sin, cos = Math.cos, abs = Math.abs, min = Math.min, max = Math.max, floor = Math.floor, hyp = Math.hypot, cl = H.clamp, lerp = H.lerp
  // kleurverloop per materiaal: omlijning, donker .. glans. Schaduw schuift naar koel, licht naar warm
  const R = {}
  const ramp = (n, s) => { R[n] = s.split(' ').map(h => [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4), 16)]) }
  ramp('wood', '2a1524 4c2a2e 734432 9c663b c68f50 ecc27c'); ramp('iron', '1b1a30 373850 555a74 7c8399 a9b2bd dfe5e2')
  ramp('steel', '18203c 33456c 54729a 84a6c2 bcd8e4 f6ffff'); ramp('copper', '34141f 6c2c28 a04c2d d07639 f2a558 ffdc9c')
  ramp('gold', '3c1a26 7e4322 bb761f eeae2c ffdc5a fffac0'); ramp('violet', '1b0f38 392070 5f39a8 8f5fe2 c49aff f3e2ff')
  ramp('stone', '181729 2e2e46 484a65 686c84 8f95a4 bcc2c5'); ramp('red', '2e0b22 66142c a4222f de413a fa7c53 ffc996')
  ramp('goo', '0f2a24 1b5c37 319843 64cb3f aef255 f3ffb4'); ramp('ice', '16264f 2b5c9e 459cd6 7fd4f2 bff2fd ffffff')
  ramp('bone', '33223a 7a6474 b49c92 dcc8a8 f5ebcd ffffff'); ramp('dark', '0b0818 120d24 1c1433 2a1e48 3b2b60 503c7c')
  ramp('rope', '2f1c22 5b3d32 85603f ab8453 cfab72 efd7a0'); ramp('flesh', '3a0a2a 74173e b02c54 e0506c ff8b8f ffc9bd')
  ramp('flame', '5c1236 a81f35 ea4a1e ff9322 ffd845 fffcd6'); ramp('volt', '1c2c80 2c5ee0 3ca4ff 74e2ff baf8ff ffffff')
  ramp('magic', '34107a 6520cc 9c44fa cf7cff f0b8ff ffffff'); ramp('amber', '4a1c20 8c3a1c d06a1c ffa834 ffd870 fff6cc')
  ramp('hexf', '40106c 8a1c9c e0307c ff7a3a ffd24a ffffe0'); ramp('smoke', '1c1a30 2c2a44 403e5a 585672 74738c 9694a8')
  ramp('mist', '2c5a98 3f7cb8 5fa4d4 8cccec bcecfa f0ffff')
  // per niveau: a = romp, b = beslag, m = snijdend metaal, g = gloed
  const LV = [null, { a: 'wood', b: 'iron', m: 'iron', g: 'amber' }, { a: 'steel', b: 'copper', m: 'steel', g: 'volt' }, { a: 'gold', b: 'violet', m: 'gold', g: 'magic' }]
  const LX = -.52, LY = -.68, LZ = .52, W = 84, HH = 68, OX = 42, OY = 58

  // Tekenaar: vormen met echte belichting, afgerond op 5 tinten, met gekleurde rand
  class G {
    constructor (w = W, h = HH, ox = OX, oy = OY) { this.w = w; this.h = h; this.ox = ox; this.oy = oy; this.d = new Uint8ClampedArray(w * h * 4); this.e = new Uint8ClampedArray(w * h * 4); this.has = 0; this.m = new Uint8Array(w * h); this.tf = null }
    rot (a, cx, cy, sx = 1, sy = 1) { this.tf = a === undefined ? null : { c: cos(a), s: sin(a), cx, cy, sx, sy }; return this }
    set (i, c, e) { const d = this.d, j = i * 4; d[j] = c[0]; d[j + 1] = c[1]; d[j + 2] = c[2]; d[j + 3] = 255; const q = this.e; if (e) { this.has = 1; q[j] = c[0]; q[j + 1] = c[1]; q[j + 2] = c[2]; q[j + 3] = 255 * e } else q[j + 3] = 0 }
    // f(x,y) geeft tint 1..5 of -1; o: 0 zonder rand
    fill (x0, y0, x1, y1, rn, f, o = 1, e = 0) {
      const { w, h, ox, oy, m, tf } = this, r = R[rn], hit = []
      if (tf) { let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (const X of [x0, x1]) for (const Y of [y0, y1]) { const u = (X - tf.cx) * tf.sx, v = (Y - tf.cy) * tf.sy, p = tf.cx + u * tf.c - v * tf.s, q = tf.cy + u * tf.s + v * tf.c; a = min(a, p); c = max(c, p); b = min(b, q); d = max(d, q) } x0 = a - 1; y0 = b - 1; x1 = c + 1; y1 = d + 1 }
      x0 = max(0, floor(x0 + ox) - 1); y0 = max(0, floor(y0 + oy) - 1); x1 = min(w - 1, floor(x1 + ox) + 1); y1 = min(h - 1, floor(y1 + oy) + 1)
      for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
        let lx = x - ox + .5, ly = y - oy + .5
        if (tf) { const dx = lx - tf.cx, dy = ly - tf.cy; lx = tf.cx + (dx * tf.c + dy * tf.s) / tf.sx; ly = tf.cy + (dy * tf.c - dx * tf.s) / tf.sy }
        const s = f(lx, ly); if (s >= 0) { const i = y * w + x; m[i] = 1; hit.push(i, s) }
      }
      for (let k = 0; k < hit.length; k += 2) {
        const i = hit[k]; this.set(i, r[cl(Math.round(hit[k + 1]), 0, 5)], e)
        if (o) { const x = i % w; if (x && !m[i - 1]) this.set(i - 1, r[0], 0); if (x < w - 1 && !m[i + 1]) this.set(i + 1, r[0], 0); if (i >= w && !m[i - w]) this.set(i - w, r[0], 0); if (i < w * (h - 1) && !m[i + w]) this.set(i + w, r[0], 0) }
      }
      for (let k = 0; k < hit.length; k += 2) m[hit[k]] = 0
      return this
    }
    lit (nx, ny, nz) { const d = nx * LX + ny * LY + nz * LZ; return d > .93 ? 5 : 1 + max(0, d * .5 + .42) * 3.5 }
    ell (cx, cy, rx, ry, r, o = 1, e = 0, b = 0) { return this.fill(cx - rx, cy - ry, cx + rx, cy + ry, r, (x, y) => { const a = (x - cx) / rx, c = (y - cy) / ry, q = a * a + c * c; return q > 1 ? -1 : cl(this.lit(a, c, Math.sqrt(1 - q)) + b, 1, 5) }, o, e) }
    flat (cx, cy, rx, ry, r, s, o = 0, e = 0) { return this.fill(cx - rx, cy - ry, cx + rx, cy + ry, r, (x, y) => ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 > 1 ? -1 : s, o, e) }
    ring (cx, cy, rad, t, r, o = 1, e = 0, b = 0) { return this.fill(cx - rad - t, cy - rad - t, cx + rad + t, cy + rad + t, r, (x, y) => { const dx = x - cx, dy = y - cy, l = hyp(dx, dy), q = (l - rad) / t; return abs(q) > 1 ? -1 : cl(this.lit(dx / l * q, dy / l * q, Math.sqrt(1 - q * q)) + b, 1, 5) }, o, e) }
    tube (x0, y0, x1, y1, r0, r1, r, o = 1, e = 0, b = 0) {
      const dx = x1 - x0, dy = y1 - y0, L = dx * dx + dy * dy || 1, q = max(r0, r1)
      return this.fill(min(x0, x1) - q, min(y0, y1) - q, max(x0, x1) + q, max(y0, y1) + q, r, (x, y) => { const t = cl(((x - x0) * dx + (y - y0) * dy) / L, 0, 1), a = x - x0 - dx * t, c = y - y0 - dy * t, w = r0 + (r1 - r0) * t, l = hyp(a, c); return l > w ? -1 : cl(this.lit(a / w, c / w, Math.sqrt(1 - (l / w) ** 2)) + b, 1, 5) }, o, e)
    }
    path (p, r0, r1, r, o = 1, e = 0) { // slang door punten, in een keer belicht
      const n = p.length / 2 - 1, q = max(r0, r1); let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (let i = 0; i <= n; i++) { a = min(a, p[i * 2]); c = max(c, p[i * 2]); b = min(b, p[i * 2 + 1]); d = max(d, p[i * 2 + 1]) }
      return this.fill(a - q, b - q, c + q, d + q, r, (x, y) => { let best = 9, nx = 0, ny = 0; for (let i = 0; i < n; i++) { const x0 = p[i * 2], y0 = p[i * 2 + 1], dx = p[i * 2 + 2] - x0, dy = p[i * 2 + 3] - y0, t = cl(((x - x0) * dx + (y - y0) * dy) / (dx * dx + dy * dy || 1), 0, 1), u = x - x0 - dx * t, v = y - y0 - dy * t, w = lerp(r0, r1, (i + t) / n), l = hyp(u, v) / w; if (l < best) { best = l; nx = u / w; ny = v / w } } return best > 1 ? -1 : cl(this.lit(nx, ny, Math.sqrt(1 - best * best)), 1, 5) }, o, e)
    }
    poly (p, r, s, o = 1, e = 0) {
      let a = 1e9, b = 1e9, c = -1e9, d = -1e9; const n = p.length; for (let i = 0; i < n; i += 2) { a = min(a, p[i]); c = max(c, p[i]); b = min(b, p[i + 1]); d = max(d, p[i + 1]) }
      const f = typeof s === 'function' ? s : () => s
      return this.fill(a, b, c, d, r, (x, y) => { let q = false; for (let i = 0, j = n - 2; i < n; j = i, i += 2) { const yi = p[i + 1], yj = p[j + 1]; if (yi > y !== yj > y && x < (p[j] - p[i]) * (y - yi) / (yj - yi) + p[i]) q = !q } return q ? f(x, y) : -1 }, o, e)
    }
    box (x, y, w, h, r, s = 3, o = 1, e = 0) { return this.fill(x, y, x + w, y + h, r, (a, b) => { if (a < x || b < y || a >= x + w || b >= y + h) return -1; const i = floor(a - x), j = floor(b - y); return !j ? s + 1 : j >= h - 1 ? s - 1 : !i ? s + 1 : i >= w - 1 ? s - 1 : s }, o, e) }
    cyl (x, y, w, h, r, o = 1) { return this.fill(x, y, x + w, y + h, r, (a, b) => { if (a < x || b < y || a >= x + w || b >= y + h) return -1; const q = ((a - x) / w * 2 - 1); return cl(this.lit(q, -.25, Math.sqrt(1 - q * q * .98)), 1, 5) }, o) }
    dot (x, y, r, s = 5, e = 0, w = 1, h = 1) { return this.fill(x, y, x + w, y + h, r, (a, b) => a >= x && b >= y && a < x + w && b < y + h ? s : -1, 0, e) }
    // warmteveld: bolletjes [x,y,r,kracht] die samenvloeien
    field (bl, r, thr = .25, gain = 5, o = 0, e = 0, a = 1) {
      const { w, h, ox, oy } = this, f = new Float32Array(w * h)
      for (const [x, y, q, p] of bl) { const x0 = max(0, floor(x - q + ox)), x1 = min(w - 1, floor(x + q + ox)), y0 = max(0, floor(y - q + oy)), y1 = min(h - 1, floor(y + q + oy)); for (let j = y0; j <= y1; j++) for (let i = x0; i <= x1; i++) { const d = ((i - ox + .5 - x) ** 2 + (j - oy + .5 - y) ** 2) / (q * q); if (d < 1) f[j * w + i] += p * (1 - d) * (1 - d) } }
      return this.fill(-ox, -oy, w - ox, h - oy, r, (x, y) => { const v = f[floor(y + oy) * w + floor(x + ox)]; return v < thr ? -1 : a + (v - thr) * gain }, o, e)
    }
    // alles gloeit een tikje mee, zodat kleuren ook in het donker leesbaar blijven; echte gloed wordt getemd tegen uitbijten
    glow (e) { const d = this.d, q = this.e; for (let i = 0; i < d.length; i += 4) { if (d[i + 3] < 255) continue; if (q[i + 3]) q[i + 3] *= .55; else { q[i] = d[i]; q[i + 1] = d[i + 1]; q[i + 2] = d[i + 2] } q[i + 3] = max(q[i + 3], 255 * e) } this.has = 1; return this }
    shade (cx, cy, rx, ry, a) { const { w, h, ox, oy, d } = this; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = (y * w + x) * 4 + 3; if (!d[i] && ((x - ox + .5 - cx) / rx) ** 2 + ((y - oy + .5 - cy) / ry) ** 2 < 1) { d[i - 3] = 8; d[i - 2] = 5; d[i - 1] = 20; d[i] = 255 * a } } return this }
    bake (e = .15) { if (e) this.glow(e); const o = { c: null, e: null, ox: this.ox, oy: this.oy }, m = d => { const g = H.mk(this.w, this.h); g.putImageData(new ImageData(d, this.w, this.h), 0, 0); return g.canvas }; o.c = m(this.d); if (this.has) o.e = m(this.e); return o }
  }
  let DIMP = 0 // 1: de val herlaadt, dus dof en zonder eigen licht
  const dimOf = f => { const g = H.mk(f.c.width, f.c.height); g.drawImage(f.c, 0, 0); g.globalCompositeOperation = 'source-atop'; g.fillStyle = 'rgba(30,22,60,.56)'; g.fillRect(0, 0, f.c.width, f.c.height); return g.canvas }
  const put = (g, em, f, x, y, a = 1) => { if (!f) return; x -= f.ox; y -= f.oy; if (DIMP) { if (a < 1) g.globalAlpha = a; g.drawImage(f.dim ||= dimOf(f), x, y); g.globalAlpha = 1; return } if (a < 1) { g.globalAlpha = a; em.globalAlpha = a } g.drawImage(f.c, x, y); if (f.e) em.drawImage(f.e, x, y); if (a < 1) { g.globalAlpha = 1; em.globalAlpha = 1 } }

  // runen: 3 breed, 4 hoog
  const RUN = ['101111010010', '111100110001', '010101111010', '110011010111', '101010101111', '011110010110']
  const rune = (p, x, y, n, r, s = 4, e = .9) => { const b = RUN[n % 6]; for (let i = 0; i < 12; i++) if (b[i] === '1') p.dot(x + i % 3, y + floor(i / 3), r, s, e) }
  const rivet = (p, x, y, r) => { p.dot(x, y, r, 5); p.dot(x + 1, y, r, 3); p.dot(x, y + 1, r, 2); p.dot(x + 1, y + 1, r, 0) }
  const chain = (p, x0, y0, x1, y1, r) => { const n = max(1, Math.round(hyp(x1 - x0, y1 - y0) / 3)); for (let i = 0; i <= n; i++) { const x = floor(lerp(x0, x1, i / n)), y = floor(lerp(y0, y1, i / n)); if (i % 2) { p.dot(x, y - 1, r, 4); p.dot(x, y, r, 3); p.dot(x, y + 1, r, 1) } else { p.dot(x - 1, y - 1, r, 4, 0, 3, 1); p.dot(x - 1, y, r, 3); p.dot(x + 1, y, r, 1); p.dot(x - 1, y + 1, r, 2, 0, 3, 1) } } }
  const grain = (p, x, y, w, h, seed) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const n = H.hash(seed + j * 7 + floor(i / 5) * 3.3); if (n > .72) p.dot(x + i, y + j, 'wood', n > .9 ? 4 : 2) } }
  // vloerplaat waar de meeste vallen op staan
  const slab = (p, x, w, l, o = {}) => {
    const { a, b, g } = LV[l]; p.shade(x + w / 2, 3, w / 2 + 3, 3, .4)
    p.box(x, -3, w, 3, a, 4); p.box(x, 0, w, 4, a, 2); p.dot(x, 0, a, 0, 0, w, 1); p.dot(x, -3, a, 5, 0, w * .4, 1)
    if (l === 1) { grain(p, x + 1, -2, w - 2, 2, x + 5); grain(p, x + 1, 1, w - 2, 2, x + 9); for (let i = x + 11; i < x + w - 4; i += 13) p.dot(i, -3, a, 1, 0, 1, 7) }
    for (const q of [x, x + w - 6]) { p.box(q, -4, 6, 8, b, 3); rivet(p, q + 2, -2, b); if (l > 1) p.dot(q + 1, 2, b, 5, 0, 4, 1) }
    if (l === 2) for (let i = x + 9; i < x + w - 8; i += 6) p.dot(i, 1, b, 4)
    if (l === 3) for (let i = 0, n = floor((w - 30) / 12); i < n; i++) { rune(p, x + 9 + i * 6, 0, i + x + 60, g, 4, .7); rune(p, x + w - 12 - i * 6, 0, i + x + 63, g, 4, .7) }
  }

  // ------------------------------------------------------------ de vallen
  const A = {} // A[type](l) => { deel: [beelden] }
  const many = (n, f) => Array.from({ length: n }, (_, i) => { const p = new G(); f(p, i); return p.bake() })

  // 1 spikes
  const spike = (p, x, foot, len, hgt, hw, l) => {
    const m = LV[l].m, top = foot - hgt; if (hgt < 1) return
    p.fill(x - hw - 1, top, x + hw + 1, foot, m, (a, b) => { if (b >= foot || b < top) return -1; const t = (b - top) / len, w = l === 1 ? min(hw, .6 + t * hw * 1.5) : l === 2 ? min(hw, .6 + t * hw * 2) : t < .3 ? .6 + t / .3 * hw : t < .42 ? hw * (1 - (t - .3) * 3.6) : min(hw * .75, hw * .56 + (t - .42)), d = (a - x) / w; return abs(d) > 1 ? -1 : d < -.35 ? 5 - t : d < .25 ? 4 - t * 1.2 : 1.6 }, 1)
    if (l === 2 && hgt > 14) { p.dot(x - 2, top + 11, 'copper', 4, 0, 4, 1); p.dot(x - 2, top + 12, 'copper', 2, 0, 4, 1) }
    if (l === 3 && hgt > 6) { p.dot(x, top + 3, 'magic', 5, .9, 1, min(6, hgt - 5)); if (hgt > 20) p.dot(x - 2, top + 13, 'violet', 4, 0, 4, 2) }
  }
  A.spikes = l => {
    const len = [0, 25, 29, 33][l], hw = [0, 2.9, 3.2, 3.9][l], bx = [0, [-18, -9, 0, 9, 18], [-20, -12, -4, 4, 12, 20], [-20, -10, 0, 10, 20]][l], fx = [0, [-13, -4, 5, 14], [-16, -8, 0, 8, 16], [-15, -5, 5, 15]][l]
    return {
      back: many(13, (p, i) => { slab(p, -28, 56, l); for (const x of bx) { p.dot(x - 3, -2, 'dark', 1, 0, 7, 1); spike(p, x + .5, -1, len, i / 10 * len * (.86 + H.hash(x) * .14), hw, l) } }),
      front: many(13, (p, i) => { for (const x of fx) { p.dot(x - 3, 0, 'dark', 1, 0, 7, 1); spike(p, x + .5, 1, len, i / 10 * len * (.5 + H.hash(x + 3) * .14), hw, l) } })
    }
  }
  // 2 veer met bokshandschoen, slaat naar links
  const glove = (p, x, y, l, dr) => {
    const c = l === 3 ? 'violet' : 'red', t = LV[l]
    p.rot(dr, x + 9, y)
    p.poly([x + 4, y - 4.5, x + 11, y - 6, x + 11, y + 6, x + 4, y + 4.5], l === 3 ? 'gold' : 'bone', (a, b) => (b < y - 3 ? 5 : b > y + 3 ? 2 : 4) - (floor(a) === floor(x + 8) ? 1.6 : 0))
    p.fill(x - 11, y - 8, x + 7, y + 8, c, (a, b) => { const q = (a - x + 2) / 9, z = (b - y) / 7.6, d = q ** 4 * .6 + q * q * .4 + z * z; if (d > 1) return -1; return p.lit(q * .9, z, Math.sqrt(max(0, 1 - q * q * .8 - z * z))) - (q < -.72 ? .4 : 0) })
    p.tube(x + 3.5, y + 2.4, x - 4, y + 1.6, 2.6, 2.5, c, 1, 0, .4)
    p.dot(x - 7, y - 5, c, 5, 0, 5, 1); p.dot(x - 8, y - 4, c, 5, 0, 2, 1)
    if (l === 1) { p.dot(x - 1, y - 4, 'rope', 4, 0, 4, 3); p.dot(x - 1, y - 2, 'rope', 2, 0, 4, 1) }
    if (l === 2) for (let i = 0; i < 3; i++) p.ell(x - 10.2, y - 4 + i * 3.7, 2.2, 1.8, 'steel')
    if (l === 3) { for (let i = 0; i < 3; i++) p.poly([x - 9, y - 6 + i * 3.8, x - 15, y - 4 + i * 3.8, x - 9, y - 2 + i * 3.8], 'gold', i ? 3 : 4); for (const [a, b] of [[0, -4], [-1, -3], [0, -3], [1, -3], [-2, -2], [-1, -2], [0, -2], [1, -2], [2, -2], [-1, -1], [0, -1], [1, -1], [-1, 0], [1, 0]]) p.dot(x + a, y + b - 2, 'gold', 5, .5) }
    p.rot()
  }
  A.spring = l => {
    const t = LV[l], hx = 14
    const gx = i => 1 - (i - 2) * 2.3 // i 0..14, 2 = rust
    return {
      base: many(1, p => { slab(p, -6, 34, l); p.box(12, -26, 16, 22, t.a, 3); if (l === 1) { grain(p, 13, -25, 14, 20, 3); p.dot(12, -15, t.a, 1, 0, 16, 1) } p.box(11, -27, 18, 3, t.b, 3); p.box(11, -7, 18, 3, t.b, 3); if (l > 1) { p.box(11, -24, 3, 17, t.b, 3); p.box(26, -24, 3, 17, t.b, 2) } if (l === 3) { rune(p, 16, -23, 1, t.g); rune(p, 21, -23, 4, t.g); p.poly([14, -28, 14, -34, 17, -31, 20, -36, 23, -31, 26, -34, 26, -28], 'gold', (x, y) => 5 + (y + 28) * -.1 - (x - 14) * .2); p.dot(19, -31, 'magic', 5, .9, 2, 2) } if (l === 2) { p.cyl(17, -33, 6, 6, 'copper'); p.dot(16, -34, 'copper', 4, 0, 8, 2) } }),
      crank: many(4, (p, i) => { p.ell(20, -13, 4.5, 4.5, t.b); const a = i * PI / 4; for (let k = 0; k < 8; k++) { const q = k * PI / 4 + a / 2; p.dot(floor(20 + cos(q) * 5.4), floor(-13 + sin(q) * 5.4), t.b, 3) } p.flat(20, -13, 2.4, 2.4, t.b, 1); p.tube(20, -13, 20 + cos(a * 2) * 5, -13 + sin(a * 2) * 5, 1, 1, t.a, 1); p.ell(20 + cos(a * 2) * 5, -13 + sin(a * 2) * 5, 1.6, 1.6, l === 3 ? 'violet' : 'red') }),
      arm: many(30, (p, k) => {
        const lim = k >= 15 ? 1 : 0, i = k % 15, x = gx(i), y = -15 + lim * min(6, i * .5), n = l === 3 ? 6 : 5, x0 = x + 9, sp = (hx - x0) / n; // spiraal
        for (let q = 0; q < n; q++) { const a = x0 + sp * q, yy = lerp(y, -15, (q + .5) / n); p.tube(a + sp * .7, yy - 4.4, a + sp * .2, yy + 4.4, .7, .7, t.b, 1, 0, -1.4) }
        for (let q = 0; q < n; q++) { const a = x0 + sp * q, yy = lerp(y, -15, (q + .5) / n); p.tube(a + sp * .2, yy - 4.6, a + sp * .9, yy + 4.6, 1.2, 1.2, l === 2 ? 'copper' : l === 3 ? 'gold' : 'iron', 1, 0, .5) }
        glove(p, x, y, l, lim * -.5)
      }),
      gx
    }
  }
  // 3 lijm
  const pot = (p, l) => {
    const t = LV[l]
    p.tube(-27, -2, -21, -24, 1.4, 1.2, t.a); p.tube(-9, -2, -15, -26, 1.4, 1.2, t.a); p.tube(-26, -26, -11, -26, 1.2, 1.2, t.b)
    p.rot(.5, -18, -24)
    if (l === 1) { p.fill(-28, -33, -8, -14, 'wood', (x, y) => { const w = 8.6 - (y + 33) * .1; if (y < -33 || y > -15 || abs(x + 18) > w) return -1; const q = (x + 18) / w, s = p.lit(q, -.2, Math.sqrt(1 - q * q)); return floor(x + 40) % 4 === 0 ? s - 1.4 : s }); for (const y of [-29, -19]) p.fill(-28, y, -8, y + 2, 'iron', (x, b) => { const w = 9.4 - (b + 33) * .1, q = (x + 18) / w; return b < y || b >= y + 2 || abs(q) > 1 ? -1 : p.lit(q, -.2, Math.sqrt(1 - q * q)) }) }
    else { p.ell(-18, -23, 10.5, 9.5, l === 2 ? 'copper' : 'gold'); p.box(-27, -33, 18, 3, l === 2 ? 'steel' : 'violet', 3); if (l === 2) for (let i = -25; i < -10; i += 4) rivet(p, i, -29, 'copper'); if (l === 3) { p.dot(-26, -23, 'violet', 2, 0, 17, 1); rune(p, -24, -27, 0, 'magic'); rune(p, -19, -27, 2, 'magic'); rune(p, -14, -27, 5, 'magic') } }
    p.flat(-18, -33, l === 1 ? 7 : 8, 1.8, 'goo', 3, 1, l > 1 ? .4 : .2)
    p.rot()
  }
  A.glue = l => {
    const N = 10, eg = [0, .22, .36, .55][l], pud = (s, i, fr) => { // plas met bellen
      const b = [], w = [9, 15, 21, 26][s]; for (let k = 0; k < 13; k++) { const u = k / 12 * 2 - 1; b.push([u * w, 1 + sin(k * 2.1 + i / N * 2 * PI) * .5, 6.5 - abs(u) * 2, .8]) }
      return b.filter(q => true).map(q => [q[0], q[1] + (fr ? 1 : 0), q[2] * .8, q[3]])
    }
    const pd = (p, s, i) => { const w = [11, 18, 25, 29][s], r = 3.8 + l * .2; p.fill(-w, -4, w, 6, 'goo', (x, y) => { const e = 1 + .1 * sin(x * .5 + i / N * 2 * PI) + .07 * sin(x * 1.1), a = x / w, c = (y - .6) / r, q = (a * a + c * c) * e; return q > 1 ? -1 : c < -.45 && q > .55 ? 4.6 : c > .5 ? 1.8 : 3 + .55 * sin(x * .45 + c * 3 - i / N * 2 * PI) }, 1, eg); p.dot(floor(-w * .6), -1, 'goo', 5, eg, 4, 1); p.dot(floor(w * .3), 0, 'goo', 5, eg, 3, 1); if (l === 3) for (let k = 0; k < 4; k++) if ((k * 3 + i) % N < 5) p.dot(floor((H.hash(k + 5) - .5) * w * 1.6), floor(H.hash(k) * 3), 'gold', 5, .9) }
    const bub = (p, s, i) => { const w = [7, 13, 18, 22][s]; for (let k = 0; k < 3 + l; k++) { const ph = (i / N + H.hash(k * 3 + 1)) % 1, x = (H.hash(k + 20) * 2 - 1) * w, r = ph < .8 ? 1 + ph * (2.2 + H.hash(k) * 1.6) : 0; if (r) { p.ell(x, .5 - r * .6, r, r, 'goo', 1, eg); p.dot(floor(x - r * .4), floor(-r), 'goo', 5, eg) } else for (const q of [-3, -1, 1, 3]) p.dot(floor(x + q), floor(-3 - (3 - abs(q)) - (ph - .8) * 8), 'goo', 4, eg) } }
    return {
      loop: many(N * 4, (p, n) => {
        const i = n % N, s = floor(n / N); p.shade(0, 2, 30, 4, .35); pot(p, l)
        const pour = [.7, 1.2, 1.7, 1.7][s]; p.fill(-12, -29, 2, 1, 'goo', (x, y) => { if (y < -28.5 || y > 1) return -1; const cx = -8 + min(4.5, (y + 28.5) * .75), w = pour + .5 * sin(y * .5 - i / N * 2 * PI) + (y > -4 ? (y + 4) * .5 : 0), d = (x - cx) / w; return abs(d) > 1 ? -1 : d < -.2 ? 4.4 : d < .4 ? 3 : 2 }, 1, eg)
        pd(p, s, i); bub(p, s, i)
      }),
      grab: many(16, (p, n) => { // slierten omhoog: 0..7 achter, 8..15 voor
        const fr = n >= 8, i = n % 8, hh = [10, 24, 30, 27, 25, 19, 11, 4][i], N2 = l + (fr ? 2 : 3), w = 17
        for (let k = 0; k < N2; k++) {
          const u = N2 === 1 ? 0 : k / (N2 - 1) * 2 - 1, x = u * w + (fr ? 2 : -1), q = [], h = hh * (.6 + H.hash(k + (fr ? 9 : 0)) * .45) * (fr ? .62 : 1)
          for (let j = 0; j <= 6; j++) { const v = j / 6; q.push(x - u * v * v * 11 + sin(v * 4 + i * 1.1 + k * 2) * 2 * v, 1 - h * v) }
          p.path(q, 3.4, 1.1, 'goo', 1, eg); p.ell(q[12], q[13], 2.2, 2, 'goo', 1, eg); p.dot(floor(q[4]) - 1, floor(q[5]), 'goo', 5, eg, 1, 3)
        }
        if (fr) { p.field(pud(3, i, 1), 'goo', .5, 1.6, 1, eg, 2); if (i < 4) for (let k = 0; k < 7; k++) { const a = -PI * (k + .5) / 7, d = 8 + i * 6; p.dot(floor(cos(a) * d * 1.3), floor(sin(a) * d + i * i), 'goo', 4, eg, i < 2 ? 2 : 1, 2) } }
      })
    }
  }
  // 4 vuur: drakenkop aan de muur rechtsboven, spuwt schuin naar beneden
  A.fire = l => {
    const t = LV[l], c = [0, 'iron', 'copper', 'gold'][l], hot = l === 3 ? 'hexf' : 'flame'
    const head = (p, open, glow) => {
      // schild aan de muur
      p.poly([13, -45, 30, -45, 30, -22, 21.5, -13, 13, -22], t.a, (x, y) => x < 15 || y < -43 ? 4 : x > 28 ? 2 : 3); if (l === 1) grain(p, 14, -44, 15, 22, 8); if (l === 3) { rune(p, 20, -21, 3, 'hexf'); p.dot(15, -43, 'violet', 3, 0, 13, 1) } for (const [x, y] of [[14, -44], [27, -44], [20, -17]]) rivet(p, x, y, t.b)
      // hoorns en kam
      const hn = l === 1 ? 'bone' : l === 2 ? 'steel' : 'violet'
      if (l > 1) for (let i = 0; i < 4; i++) p.poly([14 + i * 3, -38 + i * 3, 19 + i * 3.2, -43 + i * 3.4, 19 + i * 2, -33 + i * 3], hn, 3 - i * .3)
      p.path([14, -38, 19, -42, 24, -43, 28 + l, -41 - l, 30 + l, -45 - l], 2.6, .7, hn)
      p.tube(24, -29, 15, -33, 7, 6.5, c); for (let i = 0; i < 4; i++) p.dot(18 + i * 2, -34 + i, c, 1, 0, 1, 5)
      // onderkaak
      const jy = open * 2.4; p.tube(13, -28, 3 + open * .6, -26 + jy, 3.4, 2, c); if (open) { p.poly([14, -31, 1, -30, 3, -27 + jy, 12, -26 + jy * .4], 'dark', 1, 0); p.poly([13, -29, 4, -28 + jy * .5, 5, -27 + jy, 12, -27 + jy * .4], 'flesh', 2, 0) }
      if (glow) { p.flat(9, -28.4 + jy * .4, 2 + glow, 1 + open * .5, hot, 3 + glow * .5, 0, 1); p.flat(9.5, -28.4 + jy * .4, 1 + glow * .4, .8 + open * .2, hot, 5, 0, 1) }
      for (const x of [4, 7]) p.poly([x + open * .4, -27 + jy * .8, x + 1.2, -30.5 + jy * .8, x + 2.4, -27 + jy * .8], 'bone', 4, 0)
      // schedel en snuit
      p.ell(13, -35, 7.6, 6, c); p.tube(12, -34, 0, -31.5, 4.6, 3, c, 0); p.tube(12, -34, 0, -31.5, 4.6, 3, c, 1); p.ell(13, -35.4, 7, 5.6, c, 0); p.ell(-.8, -33, 2.8, 2.5, c, 0)
      p.dot(-2, -34, c, 0, 0, 2, 1); p.dot(1, -36, c, 5, 0, 7, 1); p.tube(5, -37.4, 14, -40, 1.3, 1.6, c, 1)
      for (const x of [-1, 3, 7]) p.poly([x, -29.4, x + 1.3, -25.8, x + 2.6, -29.4], 'bone', 4, 0)
      for (let i = 0; i < 5; i++) p.dot(3 + i * 3, -31 + (i % 2) - (i > 2 ? 1 : 0), c, 2, 0, 2, 1)
      p.flat(9, -36, 2.4, 1.6, hot, glow > 1 ? 5 : 4, 1, glow ? 1 : .5); p.dot(8, -37, 'dark', 1, 0, 1, 3)
      if (l > 1) p.path([4, -27 + jy, 6, -22 + jy, 9, -21 + jy], 1, .5, hn, 1) // baardje
    }
    return {
      head: many(12, (p, n) => { p.shade(-4, 3, 26, 3, .4); p.box(-25, -2, 36, 4, t.b, 2); for (let i = -23; i < 10; i += 4) p.dot(i, -1, 'dark', 1, 0, 2, 2); if (l === 3) p.dot(-25, -2, 'gold', 4, 0, 36, 1); head(p, floor(n / 3), n % 3) }),
      jet: many(14, (p, i) => {
        const b = [], n = 70, T = i / 13, mx = 3, my = -25; // straal uit de bek
        for (let k = 0; k < n; k++) { const born = k / n * .66 - .04, age = (T - born) * 4.4; if (age <= 0 || age > 1) continue; const r1 = H.hash(k + 1) - .5, r2 = H.hash(k + 40) - .5; let x = mx - age * 34 + r1 * age * 14, y = my + age * 32 + r2 * age * 14; if (x < -27) continue; if (y > -3) { x += (y + 3) * r1 * 2.4; y = -3 - (y + 3) * .55 } y -= max(0, age - .6) * 22; b.push([x, y, 2.6 + age * 7, (1.1 - age * .85) * (.62 + r2 * .5)]) }
        for (let k = 0; k < 16; k++) { const a = min(1, T * 2.4) * min(1, (1 - T) * 3.2), x = -26 + k * 2.1, hh = (6 + 11 * H.hash(k + i * .37 | 0) * (.6 + .4 * sin(i * 2.3 + k * 1.7))) * a; if (T > .1) for (let j = 0; j < 4; j++) b.push([x + sin(i * 1.3 + j + k), -j * hh / 3.2, 4.6 * a * (1 - j * .2), .7 - j * .1]) }
        p.field(b, hot, .24, 1.75, 0, 1, 1); for (let k = 0; k < 12; k++) { const a = T * 1.6 - k * .05; if (a > .1 && a < 1) p.dot(floor(-26 + H.hash(k * 5) * 38 + sin(a * 9 + k) * 2), floor(-8 - a * 36 * (.5 + H.hash(k))), hot, 4 - a * 2, 1) }
      }),
      smoke: many(8, (p, i) => { const b = []; for (let k = 0; k < 4; k++) { const a = (i / 8 + k / 4) % 1; b.push([-2 - a * 3 + sin(a * 5 + k) * 2, -36 - a * 13, 1.4 + a * 2.6, 1 - a * .75]) } p.field(b, 'smoke', .22, 4) })
    }
  }
  // 5 vorst
  const cryst = (p, x, y, len, w, a, e, b = 0) => { p.rot(a, x, y); p.fill(x - w, y - len, x + w, y + 1, 'ice', (q, r) => { const t = (y - r) / len; if (t < 0 || t > 1) return -1; const ww = t > .68 ? w * (1 - (t - .68) / .34) : w * (.72 + t * .42), d = (q - x) / ww; if (abs(d) > 1) return -1; if (t > .68) return b + (d < -.1 ? 5 : d < .4 ? 3.6 : 2.4); return b + (d < -.45 ? 4 : d < .15 ? 3 - (1 - t) * .8 : d < .3 ? 4 : 1.8) }, 1, e); p.rot() }
  A.frost = l => {
    const t = LV[l], set = [0, [[0, 22, 4.2, 0], [-6, 14, 3, -.42], [6, 15, 3, .4]], [[0, 27, 5, 0], [-6, 19, 3.4, -.36], [7, 20, 3.6, .34], [-10, 11, 2.4, -.8], [11, 11, 2.4, .8]], [[0, 31, 6.4, 0]]][l]
    return {
      base: many(1, p => {
        slab(p, -20, 40, l)
        if (l === 1) { p.poly([-12, -11, 12, -11, 8, -4, -8, -4], 'wood', (x, y) => x < -6 ? 4 : x > 5 ? 2 : 3); p.box(-13, -12, 26, 3, 'iron', 3); p.dot(-4, -9, 'iron', 2, 0, 2, 6); p.dot(4, -9, 'iron', 2, 0, 2, 6) }
        if (l === 2) { p.poly([-13, -10, 13, -10, 7, -3, -7, -3], 'steel', (x, y) => x < -7 ? 5 : x > 6 ? 2 : 3); p.box(-15, -12, 30, 3, 'copper', 3); for (const s of [-1, 1]) p.path([s * 14, -11, s * 18, -17, s * 16, -24, s * 12, -27], 1.7, .8, 'copper') }
        if (l === 3) { p.poly([-10, -7, 10, -7, 14, -3, -14, -3], 'gold', (x, y) => x < -5 ? 4 : x > 7 ? 2 : 3); p.box(-11, -8, 22, 2, 'violet', 3); for (const s of [-1, 1]) { p.path([s * 12, -4, s * 19, -12, s * 20, -22, s * 14, -31], 2.1, .8, 'gold'); p.ell(s * 19.5, -13, 1.9, 1.9, 'violet'); p.dot(s * 19.5 - 1, -14, 'magic', 5, .8) } }
      }),
      cr: many(16, (p, n) => { const f = n >= 8, k = (n % 8) / 7, z = .3 + k * .7, e = f ? .9 : [0, .22, .3, .4][l]; const y = l === 3 ? -9 : -10
        for (const [x, len, w, a] of [...set].reverse()) cryst(p, x * (.6 + .4 * z), y, len * z, max(1.4, w * z), a, e, f ? 1.6 : k < .6 ? -.5 : 0)
        if (l === 3) { p.poly([-6.4 * z, y - .5, 6.4 * z, y - .5, 0, y + 5 * z], 'ice', (x) => x < 0 ? 3 : 1.6, 1, e); if (k > .5) { rune(p, -2, -24, 4, 'volt', 5, 1); rune(p, -2, -18, 1, 'volt', 5, 1) } }
        if (l < 3) { p.dot(-9, -11, 'ice', 5, .3, 5, 2); p.dot(2, -11, 'ice', 4, .3, 7, 2) } }),
      orbit: many(12, (p, i) => { for (let k = 0; k < 3; k++) { const a = i / 12 * 2 * PI / 3 + k * 2 * PI / 3, x = cos(a) * 15, y = -22 + sin(a) * 4; p.poly([x, y - 3, x + 2, y, x, y + 3, x - 2, y], 'ice', sin(a) > 0 ? 4 : 2.4, 1, .5) } }),
      mist: many(12, (p, i) => { const b = []; for (let k = 0; k < 11; k++) { const a = (i / 12 + H.hash(k + 2)) % 1, s = k % 2 ? 1 : -1; for (let q = 0; q < 3; q++) b.push([s * (4 + a * 24) + (q - 1) * 3.4, -6 * (1 - a) - .5 + sin(k + q) * 1.2, 2.6 + a * 1.2 + (q === 1 ? .8 : 0), sin(a * PI) * .8]) } p.field(b, 'mist', .3, 2.4, 0, .25) }),
      burst: many(16, (p, n) => {
        const fr = n >= 8, i = n % 8, g = [.45, 1.12, 1, 1, 1, .92, .6, .25][i], c = fr ? [-23, -13, -4, 7, 17, 25] : [-27, -18, -9, 1, 11, 21, 28]
        for (const [k, x] of c.entries()) cryst(p, x, fr ? 3 : 0, (fr ? 9 : 17 + l * 2) * g * (.75 + H.hash(k + n * 0 + (fr ? 7 : 0)) * .5), 2.6 + l * .35, x * .016, i < 2 ? .9 : .4, i < 1 ? 1.5 : 0)
        if (fr) { if (i < 5) for (let k = 0; k < 14; k++) { const a = -PI * (k + .5) / 14, d = 10 + i * 6; p.dot(floor(cos(a) * d * 1.1), floor(-14 + sin(a) * d * .75 + i * i * .5), 'ice', 5, 1, i < 2 ? 2 : 1, i < 2 ? 2 : 1) } }
      }),
      nova: many(4, (p, i) => { const q = 9 + i * 7; p.fill(-42, -58, 42, 9, 'mist', (x, y) => { const d = hyp(x, (y + 18) * 1.15) / q; return d > 1 || d < .86 - (3 - i) * .06 || y > 2 ? -1 : (floor(x) + floor(y)) % 2 && i > 1 ? -1 : 5 - i * .7 }, 0, .8) })
    }
  }
  // 6 bijl aan een slinger
  const AN = 14, DEG = PI / 180, AST = 4
  A.axe = l => {
    const t = LV[l], c = LV[l].m
    const one = (p, a, ch) => {
      const px = 0, py = -46; if (ch) { const s = 24, x = px + -sin(a) * s, y = py + cos(a) * s; chain(p, -28, -46, x, y, l === 3 ? 'gold' : 'iron') }
      p.rot(a, px, py)
      p.tube(0, -46, 0, -14, l === 3 ? 2.2 : 1.9, l === 3 ? 2.2 : 1.9, l === 1 ? 'wood' : l === 2 ? 'copper' : 'violet')
      if (l === 1) for (let y = -40; y < -24; y += 6) { p.dot(-2, y, 'rope', 4, 0, 4, 1); p.dot(-2, y + 1, 'rope', 2, 0, 4, 1) }
      if (l > 1) for (let y = -41; y < -22; y += l === 2 ? 7 : 5) p.box(-3, y, 6, 2, l === 2 ? 'steel' : 'gold', 3)
      // blad: brede sikkel, snede onder
      const w = [0, 14, 15.5, 17][l], top = -20, r = w * 1.06
      p.fill(-w - 1, top - 6, w + 1, 0, c, (x, y) => {
        const cy = -5.5 - r + (l - 1) * .8, d = hyp(x, y - cy); if (d > r) return -1
        const up = -19 - (x * x) / (w * 2.6) + (abs(x) < 4 ? -3 : 0), ed = -11.5 - (w - abs(x)) * .0 - (abs(x) / w) ** 2 * 7
        if (y < ed - 7 + abs(x) * .12 && abs(x) > 4) return -1; if (y < up) return -1
        if (l === 1 && ((abs(x - 7) < 1.2 && d > r - 1.6) || (abs(x + 9) < 1 && d > r - 1.2))) return -1
        const e = r - d; return e < 1.1 ? 5 : e < 2.6 ? 4 : e < 3.4 ? 2 : (x < 0 ? 3.4 : 2.4) + (e > 8 ? -.4 : 0)
      })
      if (l === 1) { for (const [x, y] of [[-7, -14], [-6, -13], [5, -12], [8, -15], [6, -13]]) p.dot(x, y, 'copper', 2) } // roest
      if (l === 2) { p.dot(-9, -14, 'copper', 4, 0, 5, 1); p.dot(4, -14, 'copper', 3, 0, 5, 1); p.poly([-3, -22, 3, -22, 4, -14, 0, -10, -4, -14], 'copper', (x) => x < 0 ? 4 : 2) }
      if (l === 3) { p.poly([-3, -24, 3, -24, 5, -15, 0, -10, -5, -15], 'violet', (x) => x < 0 ? 4 : 2); p.flat(0, -16, 2, 2.6, 'magic', 4, 0, 1); p.dot(-1, -18, 'magic', 5, 1, 1, 2); rune(p, -10, -15, 2, 'magic', 4, 1); rune(p, 8, -15, 4, 'magic', 4, 1); for (const s of [-1, 1]) p.poly([s * 3, -22, s * 10, -27, s * 6, -20], 'gold', s < 0 ? 4 : 2) }
      if (l === 1) { p.box(-4, -21, 8, 7, 'iron', 3); rivet(p, -1, -19, 'iron') }
      p.rot()
    }
    const swing = f => f < .13 ? lerp(-44, 54, (f / .13) ** 1.4) : null
    return {
      mount: many(1, p => { p.box(-9, -50, 18, 5, t.a, 3); if (l === 1) grain(p, -8, -49, 16, 3, 2); for (const x of [-9, 6]) p.box(x, -50, 3, 6, t.b, 3); p.box(-31, -50, 7, 5, t.b, 3); if (l === 3) { rune(p, -5, -50, 1, 'magic', 4, .6); rune(p, 2, -50, 5, 'magic', 4, .6) } }),
      hub: many(1, p => { p.ell(0, -45, 4, 4, t.b); p.ell(0, -45, 1.7, 1.7, l === 3 ? 'magic' : t.a, 1, l === 3 ? .8 : 0) }),
      a: many(AN * 2 + 1, (p, i) => one(p, -(i - AN) * AST * DEG, 0)),
      ch: many(AN + 1, (p, i) => one(p, -(i - AN) * AST * DEG, 1)),
      trail: many(6, (p, i) => {
        const a1 = i < 4 ? swing(min(.129, (i + .8) * .033)) : 54, a0 = i < 4 ? swing(max(0, i * .033 - .09)) - 6 : [0, 0, 0, 0, -22, 14][i]
        p.fill(-42, -46, 42, 6, l === 3 ? 'magic' : 'mist', (x, y) => { const d = hyp(x, y + 46), a = Math.atan2(x, y + 46) / DEG; if (d > 41.5 || d < 22 || a < a0 || a > a1) return -1; const u = (a - a0) / (a1 - a0 + .01), q = (d - 22) / 19.5; if (q < .82 - u * .8 || (i > 4 && (floor(x) + floor(y)) % 2)) return -1; return .6 + u * 2 + q * 2.4 - (i > 3 ? 1 : 0) }, 0, .6)
      }), swing
    }
  }
  // 7 mimic
  A.mimic = l => {
    const wd = [0, 'wood', 'steel', 'violet'][l], b = [0, 'iron', 'copper', 'gold'][l], w = 17, ey = [0, 'amber', 'amber', 'magic'][l]
    const eye = (p, x, y, r, m) => { if (m === 1) { p.dot(floor(x - r), floor(y), 'flesh', 1, 0, r * 2, 1); return } if (m === 3) { for (let k = -2; k <= 2; k++) p.dot(floor(x + k), floor(y - 1 + abs(k) * .7), ey, 4, .9); return } p.ell(x, y, r, r, ey, 1, .75, 1); p.dot(floor(x), floor(y - r * .5), 'dark', 1, 0, 1, max(2, Math.round(r * 1.2))); if (m === 2) { const q = x < 0 ? 1 : -1; p.tube(x - q * (r + 1), y - r - 1.5, x + q * (r + 1), y - r * .3, 1.3, 1.5, b, 1, 0, -.6) } }
    const lid = (p, o, m) => {
      const gap = 1 + o * 2.1, by = -15 - gap, hh = 9 - o * .25
      if (o) { p.fill(-w + 1, by - 1, w - 1, -13, 'flesh', (x, y) => abs(x) > w - 1.5 || y < by || y > -13 ? -1 : y > -17 ? 1 : 1.2 + (abs(x) < 8 && y < by + 3 ? .8 : 0), 1); p.flat(0, -14, 9, gap * .5 + 1, 'dark', 1); if (o > 4) p.ell(0, by + 6, 2, 3, 'flesh', 0) }
      // gewelfd deksel
      p.fill(-w - 1, by - hh, w + 1, by, wd, (x, y) => { const v = (by - y) / hh; if (v < 0 || v > 1) return -1; const ww = w + .5 - (v > .55 ? ((v - .55) / .45) ** 2 * 5 : 0); return abs(x) > ww ? -1 : (v > .8 ? 4.6 : v > .5 ? 3.7 : v > .2 ? 3 : 2) - (x > 10 ? .8 : 0) - (floor(v * hh) % 3 === 0 ? .6 : 0) })
      for (const x of [-w, -3, w - 5]) p.fill(x, by - hh - 1, x + 5, by, b, (a, y) => { const v = (by - y) / hh, ins = x === -3 ? 0 : v > .55 ? ((v - .55) / .45) ** 2 * 5 : 0; if (y >= by || v > 1.08 || a < x + (x < -3 ? ins : 0) || a >= x + 5 - (x > 0 ? ins : 0)) return -1; return (v > .8 ? 5 : v > .4 ? 4 : 2.6) - (a > x + 3.6 ? 1.4 : 0) })
      p.box(-w - 1, by - 2, w * 2 + 2, 2, b, 3)
      if (l === 3) { p.poly([-6, by - hh, -7, by - hh - 6, -3, by - hh - 3, 0, by - hh - 8, 3, by - hh - 3, 7, by - hh - 6, 6, by - hh], 'gold', (x) => x < 0 ? 5 : 3); p.dot(-1, by - hh - 4, 'magic', 5, .9, 2, 2) }
      if (l === 2) for (const s of [-1, 1]) p.path([s * 14, by - hh + 3, s * 18, by - hh - 1, s * 17, by - hh - 6], 2, .6, 'copper')
      if (o) for (let k = 0; k < 7; k++) { const x = -15 + k * 4.4, q = o > 3 ? min(gap - 1, k % 2 ? 4 : 6) : 2; p.poly([x, by, x + 3.6, by, x + 1.8, by + q], 'bone', (a) => a < x + 1.8 ? 5 : 3, 0) }
      // ogen: gluren door de spleet, of groot op het deksel
      if (m === 3) { eye(p, -8, by - hh * .5, 3, 3); eye(p, 8, by - hh * .5, 3, 3) } else if (o > 3) { eye(p, -8, by - hh * .55, 4, m); eye(p, 8, by - hh * .55, 4, m); if (l > 1) eye(p, 0, by - hh * .55, 2.8, 0) } else if (o) for (const s of [-1, 1]) if (m) p.dot(s * 8 - 2, -18, 'flesh', 3, 0, 4, 1); else { p.fill(s * 8 - 3, by, s * 8 + 3, -16, ey, (x, y) => hyp((x - s * 8) / 3.6, (y + 19.3) / 3) > 1 || y < by ? -1 : hyp((x - s * 8) / 3.6, (y + 19.3) / 3) < .75 ? 5 : 3, 0, .9); p.dot(s * 8 - 1, -21, 'dark', 0, 0, 2, 3) }
    }
    return {
      back: many(36, (p, n) => { p.shade(0, 2, 23, 3, .45); lid(p, n % 9, floor(n / 9)) }),
      front: many(24, (p, n) => { // 0..5 rust met tong, 6..11 dicht, 12..17 wijd met tong uit, 18..23 klauwen uit
        const v = floor(n / 6), i = n % 6
        for (const s of [-1, 1]) { p.ell(s * 13, 0, 5, 2.7, wd === 'steel' ? 'copper' : wd); for (let k = -1; k < 2; k++) p.dot(floor(s * 13 + k * 3), 1, 'bone', 5, 0, 1, 2) }
        if (v >= 2) for (let k = 0; k < 6; k++) { const x = -14 + k * 5; p.poly([x, -14, x + 4, -14, x + 2, -20 + (k % 2) * 2], 'bone', (a) => a < x + 2 ? 5 : 3) }
        p.fill(-w, -15, w, -1, wd, (x, y) => abs(x) > w || y < -15 || y > -1 ? -1 : (y < -13 ? 4 : y > -3 ? 2 : 3) + (x < -13 ? .5 : x > 10 ? -.8 : 0) - (floor(y + 20) % 5 === 0 ? 1.2 : 0)); if (l === 1) grain(p, -16, -13, 32, 10, 12)
        for (const x of [-w, w - 5]) { p.box(x, -15, 5, 14, b, 3); rivet(p, x + 1, -12, b); rivet(p, x + 1, -5, b) }
        p.box(-w - 1, -16, w * 2 + 2, 3, b, 3)
        if (l === 3) { rune(p, -10, -9, 0, 'magic'); rune(p, 8, -9, 3, 'magic') }
        if (v === 0 || v === 2) { const s = sin(i / 6 * 2 * PI), L = v ? 13 : 7; p.path(v ? [-1, -16, -3, -13, -4 + s, -8, -7 + s * 2, -4, -12 + s * 2, -2 - s] : [3, -15, 4, -13, 4 + s * .4, -10, 5 + s * .8, -15 + L], v ? 3.4 : 2.6, v ? 2 : 2.4, 'flesh'); if (v) p.dot(-4, -13, 'flesh', 5, 0, 1, 5); else { p.dot(4, -13, 'flesh', 1, 0, 1, 4); if (i > 1) p.dot(6, -7 + i, 'ice', 4) } } else { p.box(-4, -16, 8, 8, b, 4); p.dot(-1, -13, 'dark', 1, 0, 2, 3) }
      })
    }
  }
  // 8 tesla
  A.tesla = l => {
    const t = LV[l], top = [0, -33, -36, -37][l], n = [0, 5, 6, 7][l], cw = l === 3 ? 'gold' : 'copper', hot = l === 3 ? 'magic' : 'volt'
    const turn = (p, x, y, r, on) => { p.fill(x - r, y - 1.5, x + r, y + 1.5, on > 1 ? hot : cw, (a, b) => { const q = (a - x) / r; if (abs(q) > 1 || abs(b - y - (1 - q * q) * .8 + .4) > 1.5) return -1; return on > 1 ? 3.4 + (q < 0 ? 1.4 : 0) : p.lit(q, (b - y) * .4, Math.sqrt(1 - q * q)) }, 1, on > 1 ? .7 : 0); if (on === 1) { const n = floor(r * 1.3); p.dot(floor(x - n / 2), floor(y), hot, 3, .9, n, 1); p.dot(floor(x - n / 2) + 1, floor(y), hot, 5, .9, max(1, n >> 1), 1) } }
    return { top,
      body: many(n + 2, (p, i) => {
        const on = i > n ? n : i, fl = i > n; slab(p, -18, 36, l)
        p.poly([-11, -9, 11, -9, 14, -3, -14, -3], t.a, (x) => x < -7 ? 4 : x > 7 ? 2 : 3); if (l === 1) grain(p, -10, -8, 20, 4, 4); p.box(-11, -11, 22, 3, t.b, 3)
        if (l > 1) for (const s of [-1, 1]) { p.cyl(s * 17 - 2, -15, 4, 12, t.a); for (let k = 0; k < 3; k++) turn(p, s * 17, -13 + k * 3.4, 3, fl ? 2 : on > k * 2 ? 1 : 0); p.ell(s * 17, -18, 2.6, 2.6, l === 3 ? 'violet' : 'steel'); if (on === n) p.dot(s * 17 - 1, -20, hot, 5, .9, 2, 1) }
        p.cyl(-3.5, top + 4, 7, -top - 14, l === 1 ? 'wood' : 'dark')
        for (let k = 0; k < n; k++) turn(p, 0, -13 - k * ((-top - 17) / (n - 1)), 7.6 - k * .45, fl ? 2 : k < on ? 1 : 0)
        if (l === 1) { p.box(-5, top + 3, 10, 2, 'iron', 3); p.ell(0, top - 1, 5.6, 5.6, 'iron', 1, 0, fl ? 1.5 : 0) }
        if (l === 2) { p.ell(0, top + 2, 12, 3.8, 'steel', 1, 0, fl ? 1 : 0); p.ell(0, top - 4, 4.8, 4.8, 'copper', 1, 0, fl ? 1 : 0); p.dot(-8, top, 'steel', 5, 0, 6, 1) }
        if (l === 3) { p.ell(0, top + 4, 9, 2.6, 'gold'); for (const s of [-1, 1]) p.path([s * 6, top + 4, s * 10, top - 1, s * 9, top - 7, s * 6, top - 10], 1.8, .7, 'gold'); p.ell(0, top - 3, 6, 6, 'magic', 1, on < n ? .3 : .85, on < n ? -1.4 : fl ? 2 : .2) }
      })
    }
  }
  // 9 portaal
  const PR = [3, 6, 9, 12, 15, 18, 21]
  A.portal = l => {
    const t = LV[l], cy = -24, sr = [0, 'magic', 'magic', 'magic'][l]
    return { cy,
      ring: many(2, (p, lit) => {
        const fr = [0, 'stone', 'steel', 'gold'][l]; p.shade(0, 3, 24, 3, .45); p.fill(-20, -44, 20, -4, 'dark', (x, y) => hyp(x, y - cy) < 17 ? 1 : -1, 0)
        if (l === 1) { p.box(-22, -5, 44, 8, 'wood', 3); grain(p, -21, -4, 42, 6, 6); for (const s of [-1, 1]) p.poly([s * 21, -2, s * 13, -2, s * 19, -20, s * 24, -18], 'wood', s < 0 ? 4 : 2) } else { p.poly([-20, -7, 20, -7, 25, 3, -25, 3], t.a, (x, y) => (y < -5 ? 5 : x < -14 ? 4 : x > 13 ? 2 : 3)); p.box(-26, 1, 52, 3, t.b, 3) }
        p.fill(-24, -48, 24, 2, fr, (x, y) => { const d = hyp(x, y - cy), a = Math.atan2(y - cy, x); if (d < 16.4 || d > 21.6) return -1; const q = (d - 19) / 2.8, s = p.lit(cos(a) * q, sin(a) * q, Math.sqrt(max(0, 1 - q * q))); const seg = ((a / PI * 6 + 12.5) % 1); return l === 1 ? (seg < .09 ? 0 : s - (H.hash(floor(a / PI * 6 + 12.5)) * 1.1)) : l === 2 ? (seg < .07 ? 1 : s) : s + .3 })
        const n = l === 1 ? 6 : 8; for (let k = 0; k < n; k++) { const a = -PI / 2 + k / n * 2 * PI, x = cos(a) * 19, y = cy + sin(a) * 19; if (l > 1) p.ell(x, y, 3.3, 3.3, t.b); rune(p, Math.round(x - 1.5), Math.round(y - 2), k, 'magic', lit ? 5 : l === 1 ? 2 : 3, lit ? 1 : .35 + l * .1) }
        if (l > 1) for (const s of [-1, 1]) p.path([s * 21, -3, s * 27, -14, s * 26, -26, s * 21, -33], 2.2, .8, t.b)
        if (l === 3) for (const [x, y, a] of [[-15, -41, -.7], [15, -41, .7], [0, -46, 0]]) { p.rot(a, x, y); p.poly([x - 2.6, y, x, y - 5, x + 2.6, y], 'violet', (q) => q < x ? 5 : 3, 1, .3); p.rot() }
      }),
      sw: many(PR.length * 12, (p, n) => {
        const r0 = PR[floor(n / 12)], ph = n % 12 / 12 * 2 * PI, big = r0 > 15
        p.fill(-r0 - 5, cy - r0 - 5, r0 + 5, cy + r0 + 5, sr, (x, y) => { const dx = x, dy = y - cy, d = hyp(dx, dy), a = Math.atan2(dy, dx), arm = cos(3 * a + 7 * Math.log(d + 1.5) + ph), lim = r0 + (big ? arm * 2.5 : arm * .6); if (d > lim) return -1; const u = d / r0; if (u < .2) return big ? 5 : u < .12 ? 5 : 4; return arm > .72 ? 4.4 - u * .6 : arm > .25 ? 3.2 - u * .5 : arm > -.4 ? (u > .8 ? 2.4 : 1.6) : u > .86 ? 2.6 : .4 }, 0, .7)
        for (let k = 0; k < 5; k++) { const d = r0 * (.35 + H.hash(k) * .55), a = -ph / 3 - k * 2.4; p.dot(floor(cos(a) * d), floor(cy + sin(a) * d), l === 3 ? 'gold' : 'magic', 5, 1) }
      }),
      flare: many(5, (p, i) => { const q = 17 + i * 5; p.fill(-42, -58, 42, 9, 'magic', (x, y) => { const d = hyp(x, y - cy), a = Math.atan2(y - cy, x), th = [5, 4, 2.6, 1.6, 1][i]; return abs(d - q - cos(a * 8 + i) * 1.2) > th / 2 || y > 3 || (i > 2 && (floor(x) + floor(y)) % 2) ? -1 : 5 - i * .8 }, 0, .9); for (let k = 0; k < 12; k++) { const a = k * 2.399, d = 14 + i * 5 * (.6 + H.hash(k) * .7); p.dot(floor(cos(a) * d), floor(cy + sin(a) * d), 'magic', 5, 1, i < 2 ? 2 : 1, i < 2 ? 2 : 1) } })
    }
  }
  // 10 magneet: poten naar beneden
  A.magnet = l => {
    const t = LV[l], c = l === 3 ? 'violet' : 'red', tip = l === 3 ? 'gold' : l === 2 ? 'steel' : 'iron', r = [0, 10, 11, 11.5][l], th = [0, 4, 4.4, 4.8][l]
    const junk = [[-r, 3, 0], [r, 3, 1], [-r + 5, 5, 2], [r - 6, 4, 3]]
    return {
      mount: many(1, p => { p.box(-14, -50, 28, 5, t.a, 3); if (l === 1) grain(p, -13, -49, 26, 3, 5); for (const x of [-14, 10]) { p.box(x, -50, 4, 6, t.b, 3); rivet(p, x + 1, -48, t.b) } if (l === 3) { rune(p, -8, -50, 2, 'magic', 4, .6); rune(p, 6, -50, 4, 'magic', 4, .6) } }),
      m: many(50, (p, n) => { // zakstand 0..4 x rommel 0..4 x (uit, aan)
        const on = n >= 25, d = floor(n % 25 / 5) * 2, jn = n % 5, y0 = -30 + d
        for (const x of l === 1 ? [0] : [-4, 4]) chain(p, x, -45, x, y0 - r - 2, l === 3 ? 'gold' : 'iron')
        p.box(-4, y0 - r - th - 1, 8, 4, t.b, 3)
        const g = (x, y) => { if (y < y0) { const L = hyp(x, y - y0), q = (L - r) / th; return [q, x / (L || 1) * q, (y - y0) / (L || 1) * q] } const q = (abs(x) - r) / th; return [q, q * (x < 0 ? -1 : 1), 0] }
        p.fill(-r - th, y0 - r - th, r + th, y0 + 15, c, (x, y) => { const [q, a, b] = g(x, y); return abs(q) > 1 || y > y0 + 9 ? -1 : p.lit(a, b, Math.sqrt(1 - q * q)) + (l === 1 && H.hash(floor(x / 2) * 3 + floor(y / 2) * 17) > .9 ? -1.2 : 0) })
        p.fill(-r - th, y0 + 3, r + th, y0 + 10, on ? t.g : tip, (x, y) => { const [q, a] = g(x, y); return abs(q) > 1 || y < y0 + 3 || y > y0 + 10 ? -1 : on ? 4 + (q < 0 ? .8 : 0) : p.lit(a, -.1, Math.sqrt(1 - q * q)) + .4 }, 1, on ? .9 : l === 3 ? .15 : 0)
        if (l === 2) for (const s of [-1, 1]) for (let k = 0; k < 4; k++) p.fill(s * r - th - 1, y0 - 6 + k * 2, s * r + th + 1, y0 - 4 + k * 2, 'copper', (x, y) => { const q = (x - s * r) / (th + .8); return abs(q) > 1 || y < y0 - 6 + k * 2 || y >= y0 - 4 + k * 2 ? -1 : (y < y0 - 5 + k * 2 ? 4.4 : 2.4) - (q > .4 ? 1 : 0) }, k === 0 ? 1 : 0)
        if (l === 3) { rune(p, floor(-r) - 1, y0 - 3, 0, 'magic', 5, .9); rune(p, floor(r) - 1, y0 - 3, 3, 'magic', 5, .9); p.ell(0, y0 - r, 3.4, 3.4, 'gold'); p.flat(0, y0 - r, 1.7, 1.7, 'magic', 5, 0, 1) }
        for (let k = 0; k < jn; k++) { const [x, y, q] = junk[k], yy = y0 + 9 + y; if (q === 0) { p.box(x - 1, yy - 4, 2, 7, 'steel', 4); p.box(x - 3, yy - 5, 6, 2, 'steel', 3) } if (q === 1) { p.ell(x, yy - 2, 3, 3, 'copper'); p.dot(floor(x) - 1, yy - 3, 'dark', 1, 0, 2, 2) } if (q === 2) { p.poly([x - 1, yy - 5, x + 2, yy - 5, x + 5, yy + 4, x + 3, yy + 3], 'steel', 4); p.dot(x - 1, yy - 6, 'wood', 4, 0, 3, 3) } if (q === 3) { p.ring(x, yy - 2, 2.6, 1, 'iron') } }
      }),
      fld: many(16, (p, n) => { const st = n >= 8, i = n % 8, y0 = -20; for (let k = 0; k < (st ? 3 : 2); k++) { const s = 1 + ((k + i / 8) % (st ? 3 : 2)), rx = r - 3 + s * (st ? 5 : 3), ry = 3 + s * (st ? 5.4 : 4); p.fill(-rx - 1, y0, rx + 1, y0 + ry + 1, t.g, (x, y) => { const d = hyp(x / rx, (y - y0) / ry); return y < y0 || y > -3 || abs(d - 1) * min(rx, ry) > (st ? .95 : .55) || (!st && floor((x + 60) / 3 + i / 2) % 2) ? -1 : (st ? 4.6 : 3.2) - s * .5 }, 0, st ? .85 : .4) } })
    }
  }

  // ------------------------------------------------------------ gedeeld: metertje en glans
  const SP = {}, ART = {}, IC = {}
  const shared = () => {
    SP.bar = [1, 2, 3].map(l => many(7, (p, i) => { p.box(-6, 0, 12, 3, 'dark', 1); for (let k = 0; k < 5; k++) p.dot(-5 + k * 2, 1, i > k ? LV[l].g : 'dark', i > 5 ? 4 : 3, i > k ? .45 : 0, k < 4 ? 1 : 2, 1) }))
    { const p = new G(); for (const [x, len, w, a] of [[-20, 24, 6, -.12], [20, 26, 6, .1], [-9, 38, 8, -.04], [9, 34, 8, .06], [0, 28, 9, 0]]) cryst(p, x, 1, len, w, a, .12); SP.ijs = p.bake(.1) }
    { const p = new G(); p.poly([0, -9, 10, 8, -10, 8], 'red', (x, y) => y > 5 ? 2 : 3.6, 1, .8); p.poly([0, -4, 6, 6, -6, 6], 'gold', 4, 0, .9); p.dot(-1, -2, 'dark', 0, 0, 2, 4); p.dot(-1, 3, 'dark', 0, 0, 2, 2); SP.stuk = p.bake(.3) }
    SP.gl = many(5, (p, i) => { const s = [1, 2, 4, 2, 1][i]; for (let k = -s; k <= s; k++) { p.dot(k, 0, 'ice', 5 - abs(k) * .4, 1); p.dot(0, k, 'ice', 5 - abs(k) * .4, 1) } if (i === 2) for (const [a, b] of [[-1, -1], [1, 1], [-1, 1], [1, -1]]) p.dot(a, b, 'ice', 4, 1) })
  }
  const BAR = { spikes: [0, 0], spring: [4, 0], glue: null, fire: [-7, -1], frost: [0, 0], axe: [0, -50], mimic: [0, 0], tesla: [0, 0], portal: [0, 1], magnet: [0, -50] }
  const GL = { spikes: [-9, -5], spring: [-5, -20], glue: [-22, -30], fire: [16, -40], frost: [-3, -28], axe: [-26, -16], mimic: [-14, -24], tesla: [-3, -38], portal: [-13, -38], magnet: [-9, -38] }

  // stand van een val: f = sec sinds afgaan, k = hoe ver herladen
  const st = tr => { const f = H.t - (tr.fired ?? -9), cd = tr.cd || 0, p = H.slotPos(tr.slot); return { f: f < 0 ? 99 : f, cd, rdy: cd <= 0, k: cd > 0 ? cl(1 - cd / (tr.cdMax || cd), 0, 1) : 1, x: p.x, y: p.y, t: H.t + tr.slot * .73, l: cl(tr.lvl || 1, 1, 3) } }
  const loop = (a, t, fps) => a[floor(t * fps) % a.length]
  // meter op de vloerrand, voor elke val op dezelfde plek: donker en oranje = laden, vol en helder = klaar
  const was = Array(15).fill(true), since = Array(15).fill(-9), RC = ['#38c8f0', '#d8fbff']
  const bad = tr => (tr.cd || 0) <= 0 ? '' : tr.frozen > (tr.fired ?? -9) && tr.frozen >= (tr.broken || 0) ? 'ijs' : tr.broken > (tr.fired ?? -9) ? 'stuk' : ''
  const meter = (g, em, tr, s) => {
    const i = tr.slot, x = s.x - 23, y = s.y + (i > 9 ? -4 : 4), S = H.S, help = S?.gloop?.boost === i && !s.rdy && S.phase === 'night', b = bad(tr), T = H.t
    if (s.rdy !== was[i]) { was[i] = s.rdy; since[i] = s.rdy ? T : -9 }
    g.fillStyle = '#0d0920'; g.fillRect(x - 1, y - 1, 48, 6); em.globalCompositeOperation = 'destination-out'; em.fillStyle = '#000'; em.fillRect(x - 1, y - 1, 48, 6); em.globalCompositeOperation = 'source-over'
    if (s.rdy) { const c = RC, p = cl(1 - (T - since[i]) / .45, 0, 1); em.fillStyle = c[0]; em.globalAlpha = .8 + .2 * sin(T * 3 + i); em.fillRect(x, y + 1, 46, 2); em.fillStyle = c[1]; em.fillRect(x, y, 3, 4); em.fillRect(x + 43, y, 3, 4); em.fillRect(x + 3, y + 1, 40, 1); em.globalAlpha = 1
      if (p > 0) { em.fillStyle = '#ffffff'; em.globalAlpha = p; em.fillRect(x - 1, y - 1, 48, 6); const w = Math.round((1 - p) * 12); for (const k of [-1, 1]) for (let j = 0; j < 4; j++) em.fillRect(s.x + k * (24 + w) - 1, s.y - 4 - j * 9 - w, 2, 3); em.globalAlpha = 1; light(s, 0, -16, 60, GC[s.l], p) } return }
    const w = Math.round(46 * s.k), c = b === 'ijs' ? ['#3f7ed8', '#c8f0ff'] : b === 'stuk' ? ['#c23030', '#ff9a78'] : help ? ['#3fd25a', '#e6ffb0'] : ['#a8501c', '#ff9a3a']
    g.fillStyle = '#2c2148'; g.fillRect(x, y, 46, 4); em.fillStyle = c[0]; em.fillRect(x, y, w, 4); em.fillStyle = c[1]; em.fillRect(x, y, w, 1); em.fillRect(x + max(0, w - 2), y, 2, 4)
    g.fillStyle = '#0d0920'; for (let k = 11; k < 46; k += 12) g.fillRect(x + k, y, 1, 4)
    if (help) { const o = floor(T * 40) % 8; em.fillStyle = '#e6ffb0'; for (let k = o; k < w - 3; k += 8) { em.fillRect(x + k, y + 1, 2, 2) } // Gloop helpt: slijm stroomt naar de val
      const G = S.gloop; for (let k = 0; k < 7; k++) { const u = (T * 1.7 + k / 7) % 1, X = lerp(G.x, s.x, u), Y = lerp(G.y - 12, s.y - 16, u) - sin(u * PI) * 13; em.fillStyle = k & 1 ? '#7dff6a' : '#e6ffb0'; em.fillRect(floor(X), floor(Y), 2, 2) } light(s, 0, -14, 46, [.45, 1, .4], .55 + .2 * sin(T * 12)) }
    if (b === 'ijs') { put(g, em, SP.ijs, s.x, s.y, .82); light(s, 0, -16, 40, [.45, .8, 1], .4) }
    if (b === 'stuk') { put(g, em, SP.stuk, s.x, s.y - 46 + Math.round(sin(T * 5) * 1.5)); const q = floor(T * 12); if (H.hash(q + i) > .45) { em.fillStyle = '#ffe28a'; for (let k = 0; k < 4; k++) em.fillRect(floor(s.x + (H.hash(q + k * 7) - .5) * 34), floor(s.y - 6 - H.hash(q * 3 + k) * 22), 1, 2) } }
  }
  const extras = (g, em, tr, s) => {
    if (s.rdy && s.f > .8) { const c = s.t % 2.6; if (c < .4) { const q = GL[tr.type]; put(g, em, SP.gl[floor(c / .08)], s.x + q[0] + (tr.type === 'spikes' ? floor(s.t / 2.6) % 3 * 9 : 0), s.y + q[1]) } }
  }
  const light = (s, dx, dy, r, c, p) => H.light(s.x + dx, s.y + dy, r, c, p)
  const GC = [null, [1, .65, .3], [.4, .75, 1], [.75, .4, 1]]
  // bliksem: elke keer anders
  const bolt = (g, em, x0, y0, x1, y1, r, c, w, amp) => { const n = max(2, floor(hyp(x1 - x0, y1 - y0) / 5)); let px = x0, py = y0; em.fillStyle = g.fillStyle = c; for (let i = 1; i <= n; i++) { const k = i / n, j = i < n ? amp : 0, qx = lerp(x0, x1, k) + (r() - .5) * j, qy = lerp(y0, y1, k) + (r() - .5) * j, m = max(1, Math.round(max(abs(qx - px), abs(qy - py)))); for (let q = 0; q < m; q++) { const X = floor(lerp(px, qx, q / m)), Y = floor(lerp(py, qy, q / m)); em.fillRect(X, Y, w > 2 ? 1 : w, w); g.fillRect(X, Y, w, w) }; px = qx; py = qy } }

  const spikeH = s => { const f = s.f; if (f < .035) return 7; if (f < .1) return 12; if (f < .15) return 11; if (f < .38) return 10; if (f < .7) return Math.round(lerp(10, 0, H.ease((f - .38) / .32))); if (!s.rdy) return s.k > .8 ? 1 : 0; return s.t % 1.8 < .9 ? 2 : 3 }
  const axeA = (s, q) => { const f = s.f, rest = -44 + sin(s.t * 1.7) * 1.8; if (f > 30) return s.rdy ? rest : lerp(0, -44, H.ease(s.k)); const w = q.swing(f); if (w !== null) return w; const u = f - .13, d = Math.exp(-u * 2.6); return (s.rdy ? rest : lerp(0, -44, H.ease(s.k))) * (1 - d) + 54 * cos(u * 6.2) * d }
  const mimicO = s => { const f = s.f; if (f < .1) return [f < .035 ? 5 : 8, 2, f < .035 ? 0 : -5]; if (f < .15) return [0, 1, -2]; if (f < .8) { const c = floor((f - .15) / .09) % 2; return [c, 3, f < .22 ? 1 : c ? -1 : 0] } if (!s.rdy) return [s.t % 1.3 < .5 ? 0 : 1, 3, 0]; return [s.t % 3.4 > 2.8 ? 2 : 3, s.t % 3.1 < .14 ? 1 : 0, 0] }

  const grabI = f => f < .03 ? 0 : f < .07 ? 1 : f < .13 ? 2 : f < .22 ? 3 : f < .5 ? 3 + floor(f * 8) % 2 : f < .6 ? 5 : f < .7 ? 6 : 7
  const DR = {
    spikes (g, em, s, q) { put(g, em, q.back[spikeH(s)], s.x, s.y); if (s.l === 3 && s.f < .4) light(s, 0, -14, 44, GC[3], 1 - s.f) },
    spring (g, em, s, q) { put(g, em, q.base[0], s.x, s.y); if (s.f > .7) { put(g, em, q.arm[springI(s)], s.x, s.y) } put(g, em, q.crank[s.rdy ? 0 : floor(s.t * 9) % 4], s.x, s.y); if (s.l === 3 && s.f < .3) light(s, -14, -15, 40, GC[3], 1) },
    glue (g, em, s, q) { const sz = s.f < .8 ? 3 : s.rdy ? 3 : min(2, floor(s.k * 3)); put(g, em, q.loop[sz * 10 + floor(s.t * 8) % 10], s.x, s.y); if (s.f < .8) put(g, em, q.grab[grabI(s.f)], s.x, s.y); if (s.l === 3) light(s, 0, -6, 36, [.5, 1, .35], .5) },
    fire (g, em, s, q) { const op = s.f < .62 ? 3 : s.f < .8 ? 2 : s.rdy ? 1 : 0, gl = s.f < .62 ? 2 : s.rdy ? 1 + (sin(s.t * 11) + sin(s.t * 17) > .4 ? 1 : 0) : s.k > .6 ? 1 : 0; put(g, em, q.head[op * 3 + (op ? gl : 0)], s.x + (s.f < .5 ? floor(s.f * 40) % 2 : 0), s.y); if (!s.rdy && s.f > .6) put(g, em, loop(q.smoke, s.t, 9), s.x, s.y, .8); if (s.f < .75) light(s, -10, -14, 92, s.l === 3 ? [1, .45, .55] : [1, .55, .2], 1.6 * (1 - s.f)); else if (s.rdy) light(s, 6, -26, 26, [1, .55, .2], .55 + .1 * sin(s.t * 9)) },
    frost (g, em, s, q) {
      put(g, em, q.base[0], s.x, s.y); if (s.f < .8) put(g, em, q.burst[floor(s.f * 10)], s.x, s.y)
      const bob = s.l === 3 ? Math.round(sin(s.t * 2) * 1.4) - (s.f < .15 ? 3 : 0) : 0, gr = s.f < .14 ? 15 : s.rdy ? 7 : floor(s.k * 6.9)
      if (s.l === 3) put(g, em, loop(q.orbit, s.t, s.f < .8 ? 30 : 7), s.x, s.y + bob); put(g, em, q.cr[gr], s.x, s.y + bob); if (s.rdy || s.f < .8) light(s, 0, -20, s.f < .5 ? 74 : 34, [.45, .8, 1], s.f < .5 ? .9 - s.f : .5)
    },
    axe (g, em, s, q) { put(g, em, q.mount[0], s.x, s.y) },
    mimic (g, em, s, q) { const [o, m, dy] = mimicO(s); put(g, em, q.back[m * 9 + o], s.x, s.y + dy); if (s.f > .8) put(g, em, q.front[s.rdy ? floor(s.t * 5) % 6 : 6], s.x, s.y + dy) },
    tesla (g, em, s, q) {
      const n = q.body.length - 2, i = s.f < .3 ? (floor(s.f * 24) % 2 ? n : n + 1) : s.rdy ? n : floor(s.k * n); put(g, em, q.body[i], s.x, s.y)
      if (s.rdy && s.f > .5) { const b = floor(s.t * 14); if (b % 5 < 3) { const r = H.rng(b * 31 + s.x), a = r() * 6.3, c = s.l === 3 ? '#f0b8ff' : '#baf8ff'; for (let k = 0; k < s.l; k++) { const u = a + k * 2.1; bolt(g, em, s.x + cos(u) * 5, s.y + q.top - 2 + sin(u) * 5, s.x + cos(u + .7) * 13, s.y + q.top - 2 + sin(u + .7) * 9, r, c, 1, 5) } } light(s, 0, q.top, 34, GC[s.l === 3 ? 3 : 2], .5) }
      if (s.f < .5) light(s, 0, q.top + 8, 96, GC[s.l === 3 ? 3 : 2], (floor(s.f * 30) % 3 ? .95 : .5) * (1 - s.f * 1.6))
    },
    portal (g, em, s, q) { put(g, em, q.ring[s.f < .5 || (s.rdy && s.t % 2 < .25) ? 1 : 0], s.x, s.y); const f = s.f, z = f < .05 ? 5 : f < .35 ? 6 : f < .7 ? 6 - floor((f - .35) / .055) : s.rdy ? 4 : min(4, floor(s.k * 5)); if (f > .7) put(g, em, q.sw[max(0, z) * 12 + floor(s.t * 11) % 12], s.x, s.y); light(s, 0, -24, f < .4 ? 80 : 20 + max(0, z) * 5, [.68, .35, 1], f < .4 ? .9 : .6) },
    magnet (g, em, s, q) {
      const f = s.f, d = f < .04 ? 2 : f < .12 ? 4 : f < .5 ? 3 : f < .8 ? 2 : s.rdy ? (sin(s.t * 1.6) > .55 ? 1 : 0) : s.k < .5 ? 1 : 0, j = f < .1 ? 0 : f < .16 ? 2 : f < .8 ? 4 : s.rdy ? 0 : cl(4 - floor(s.k * 5), 0, 4), on = f < .5 || (s.rdy && s.t % 1.6 < .12)
      put(g, em, q.m[(on ? 25 : 0) + d * 5 + j], s.x + (f < .4 ? floor(f * 40) % 2 : 0), s.y); put(g, em, q.mount[0], s.x, s.y)
      if (s.rdy && f > .8) put(g, em, loop(q.fld, s.t, 7.999) && q.fld[floor(s.t * 7) % 8], s.x, s.y + d * 2); if (f < .5) light(s, 0, -18, 60, GC[s.l], 1.3 - f * 2)
    }
  }
  const springI = s => { const f = s.f; if (f < .03) return 7; if (f < .07) return 14; if (f < .12) return 13; if (f < .17) return 14; if (f < .32) return 12; if (f < .7) return 15 + Math.round(lerp(12, 10, (f - .32) / .38)); if (!s.rdy) return s.k > .85 ? 1 : 15 + Math.round(lerp(10, 1, s.k / .85)); return s.t % 1.1 < .55 ? 2 : 3 }
  const FR = {
    spikes (g, em, s, q) { put(g, em, q.front[spikeH(s)], s.x, s.y) },
    spring (g, em, s, q) { if (s.f <= .7) put(g, em, q.arm[springI(s)], s.x, s.y) },
    glue (g, em, s, q) { if (s.f < .8) put(g, em, q.grab[8 + grabI(s.f)], s.x, s.y) },
    fire (g, em, s, q) { if (s.f < .75) put(g, em, q.jet[min(13, floor(s.f / .75 * 14))], s.x, s.y) },
    frost (g, em, s, q) { if (s.f < .16) put(g, em, q.nova[floor(s.f / .04)], s.x, s.y); if (s.f < .8) put(g, em, q.burst[8 + floor(s.f * 10)], s.x, s.y); put(g, em, loop(q.mist, s.t, 7), s.x, s.y, s.rdy ? .55 : .25) },
    axe (g, em, s, q) { const a = axeA(s, q), i = cl(Math.round(a / AST) + AN, 0, AN * 2), f = s.f; if (f < .2) put(g, em, q.trail[floor(f / .0334)], s.x, s.y, .75); put(g, em, f > .8 && i <= AN ? q.ch[i] : q.a[i], s.x, s.y); put(g, em, q.hub[0], s.x, s.y); if (s.l === 3 && f < .3) light(s, 0, -14, 60, GC[3], 1.2) },
    mimic (g, em, s, q) { if (s.f > .8) return; const [o, m, dy] = mimicO(s); if (s.f >= .1) put(g, em, q.back[m * 9 + o], s.x, s.y + dy); put(g, em, q.front[(s.f < .1 ? 12 : 6) + floor(s.f * 30) % 6], s.x, s.y + dy) },
    tesla (g, em, s, q) {
      if (s.f > .42) return; const b = floor(s.f * 26), r = H.rng(b * 977 + floor(s.x * 13 + (H.t - s.f) * 1000)), m = s.l === 3, y = s.y + q.top - 2
      for (let k = 0; k < 2 + s.l; k++) { const d = k % 2 ? 1 : -1, x1 = s.x + d * (10 + r() * 22), y1 = r() < .7 ? s.y - 1 : s.y - 10 - r() * 30, z = r() * 1e6 | 0; if (s.f < .3) bolt(g, em, s.x, y, x1, y1, H.rng(z), m ? '#8a30ff' : '#2c5ee0', 3, 11); bolt(g, em, s.x, y, x1, y1, H.rng(z), m ? '#f0b8ff' : '#baf8ff', s.f < .3 ? 2 : 1, 11); em.fillStyle = '#fff'; em.fillRect(floor(x1) - 1, floor(y1), 3, 1) }
    },
    portal (g, em, s, q) { const f = s.f; if (f > .7) return; const z = f < .05 ? 5 : f < .35 ? 6 : max(0, 6 - floor((f - .35) / .055)); put(g, em, q.sw[z * 12 + floor(s.t * 34) % 12], s.x, s.y, .86); if (f < .25) put(g, em, q.flare[floor(f / .05)], s.x, s.y) },
    magnet (g, em, s, q) { if (s.f < .5) put(g, em, q.fld[8 + (7 - floor(s.f * 22) % 8)], s.x, s.y + 4) }
  }

  // ------------------------------------------------------------ iconen 24x24
  const icon = (type, l) => {
    const p = new G(24, 24, 12, 12), t = LV[l], rim = [0, 'copper', 'steel', 'gold'][l]
    p.fill(-12, -12, 12, 12, 'dark', (x, y) => { const c = abs(x) + abs(y); return c > 21.5 ? -1 : 2.4 - y * .13 }, 0)
    const I = {
      spikes () { for (const [x, h] of [[-6, 11], [6, 11], [0, 16]]) spike(p, x, 7, h * 1.1, h, 3.4, l); p.box(-9, 5, 18, 3, t.a, 3) },
      spring () { const c = l === 3 ? 'violet' : 'red', m = l === 1 ? 'iron' : l === 2 ? 'copper' : 'gold'; for (let i = 0; i < 4; i++) p.tube(-6 + i * 1.6 - 1, 5.5 - i * 1.3 - 2 + 3, -6 + i * 1.6 + 2, 9 - i * 1.3 - 2 - 3 + 4, 1, 1, m); p.rot(-.65, 0, 0); p.box(-4, 1, 8, 4, l === 3 ? 'gold' : 'bone', 4); p.fill(-7, -10, 7, 2, c, (x, y) => { const q = x / 6.4, z = (y + 3.6) / 5.2, d = q * q + z ** 4 * .5 + z * z * .5; return d > 1 ? -1 : p.lit(q, z * .8, Math.sqrt(max(0, 1 - d))) }); p.tube(3.6, .4, 3.8, -4, 2.1, 2, c, 1, 0, .4); p.rot() },
      glue () { p.ell(0, 0, 8, 7.4, l === 1 ? 'iron' : l === 2 ? 'copper' : 'gold'); p.box(-7, -8, 14, 3, t.b, 3); p.flat(0, -7.5, 6, 1.4, 'goo', 4, 1, .5); p.path([-5, -7, -6, -2, -6, 5], 1.4, 2, 'goo', 1, .5); p.path([1, -7, 1, -1], 1.2, 1.7, 'goo', 1, .5); p.path([5, -7, 6, -4], 1.2, 1.4, 'goo', 1, .5) },
      fire () { const h = l === 3 ? 'hexf' : 'flame'; p.poly([0, -10, 4, -5, 5, -7, 8, 0, 7, 6, 3, 9, -3, 9, -7, 6, -8, 0, -5, -5, -3, -3], h, 2.4, 1, .8); p.poly([0, -4, 3, 0, 5, 1, 4, 7, 0, 9, -4, 7, -5, 2, -2, 1], h, 3.4, 0, .8); p.poly([0, 1, 3, 5, 1, 8, -1, 8, -3, 5], h, 5, 0, .8) },
      frost () { cryst(p, -4, 7, 11, 2.6, -.5, .3); cryst(p, 4, 7, 11, 2.6, .5, .3); cryst(p, 0, 8, 17, 3.8, 0, .3); p.box(-7, 6, 14, 3, l === 1 ? 'iron' : l === 2 ? 'copper' : 'gold', 3) },
      axe () { p.rot(.6, 0, 0); p.tube(0, -10, 0, 8, 1.3, 1.3, l === 1 ? 'wood' : l === 2 ? 'copper' : 'violet'); p.fill(-10, -9, 10, 6, t.m, (x, y) => { const d = hyp(x, y + 5); return d > 10 || y < -4 + abs(x) * -.3 + 3 || abs(x) > 9.4 ? -1 : d > 8.8 ? 5 : d > 7.4 ? 4 : x < 0 ? 3 : 2 }); if (l === 3) p.flat(0, 1.5, 1.6, 1.6, 'magic', 5, 0, .9); p.rot() },
      mimic () { const c = [0, 'wood', 'steel', 'violet'][l], b = [0, 'iron', 'copper', 'gold'][l], e = l === 3 ? 'magic' : 'amber'; p.box(-8, -5, 16, 9, 'dark', 1); p.fill(-9, -10, 9, -5, c, (x, y) => y < -9.5 || y > -5 || abs(x) > 9 - max(0, -7.5 - y) ? -1 : y < -8 ? 4.5 : 3); for (const x of [-9, 6]) p.dot(x, -8, b, 4, 0, 3, 3); p.box(-9, -5, 18, 1, b, 4); for (const s of [-1, 1]) { p.flat(s * 4.5, -1.5, 3, 2.6, e, 4, 0, .9); p.dot(s < 0 ? -5 : 4, -3, 'dark', 0, 0, 1, 3) } p.box(-9, 3, 18, 6, c, 3); for (const x of [-9, 6]) p.box(x, 3, 3, 6, b, 3); for (let i = -8; i < 7; i += 4) p.poly([i, 3, i + 3.4, 3, i + 1.7, .4], 'bone', 5, 0); p.path([1, 3, 1, 5, 2, 7], 1.9, 1.7, 'flesh') },
      tesla () { p.box(-7, 6, 14, 3, t.a, 3); for (let i = 0; i < 4; i++) p.tube(-4.6 + i * .5, 5 - i * 2.4, 4.6 - i * .5, 5.6 - i * 2.4, 1, 1, l === 3 ? 'gold' : 'copper'); p.ell(0, -5.5, 4, 4, l === 3 ? 'magic' : 'steel', 1, l === 3 ? .7 : 0); const b = l === 3 ? 'magic' : 'volt'; for (const s of [-1, 1]) { let q = [[5, -6], [6, -7], [7, -6], [7, -5], [8, -4], [7, -3], [7, -2], [8, -1], [9, 0]]; for (const [x, y] of q) p.dot(s < 0 ? -x - 1 : x, y, b, 5, 1, 1, 1) } },
      portal () { const f = [0, 'stone', 'steel', 'gold'][l]; p.fill(-8, -8, 8, 8, 'magic', (x, y) => { const d = hyp(x, y), a = cos(2 * Math.atan2(y, x) + 5 * Math.log(d + 1)); return d > 7 ? -1 : d < 1.4 ? 5 : a > .5 ? 4 : a > -.2 ? 2.4 : .5 }, 0, .7); p.ring(0, 0, 8, 1.8, f); for (let i = 0; i < 4; i++) p.ell(cos(i * PI / 2) * 8, sin(i * PI / 2) * 8, 1.6, 1.6, l === 1 ? 'magic' : t.b, 1, l === 1 ? .6 : 0) },
      magnet () { const c = l === 3 ? 'violet' : 'red'; p.fill(-9, -10, 9, 7, c, (x, y) => { const L = y < -1 ? hyp(x, y + 1) : abs(x), q = (L - 5.8) / 2.7; return abs(q) > 1 || y > 6 ? -1 : y > 2 ? -1 : p.lit(x / 9 * abs(q) , y < -1 ? (y + 1) / 9 : 0, Math.sqrt(1 - q * q)) }); for (const x of [-9, 3]) p.box(x + .2 | 0, 2, 6, 4, l === 3 ? 'gold' : 'steel', 4); for (const x of [-6, 5]) { p.dot(x, 8, t.g, 5, .8, 2, 1) } p.dot(-1, 5, t.g, 5, .8, 2, 1); p.dot(-1, 1, t.g, 4, .8, 2, 1) }
    }
    I[type]?.()
    p.fill(-12, -12, 12, 12, rim, (x, y) => { const c = abs(x) + abs(y), m = max(abs(x), abs(y)); if (c > 21.5) return -1; const ed = m > 11 || c > 20.2, i2 = m > 10 || c > 18.8; return ed ? (x + y < 0 ? 4.6 : 2.4) : i2 ? (l === 3 ? (x + y < 0 ? 3 : 1.4) : 0) : -1 }, 0)
    for (let i = 0; i < l; i++) { const x = Math.round(i * 4 - l * 2 + .5); p.dot(x, 9, rim, 0, 0, 4, 3); p.dot(x + 1, 10, rim, 5, 0, 2, 1); p.dot(x + 1, 9, rim, 5, 0, 2, 1) }
    return p.bake(0).c
  }

  const get = (type, l) => A[type] && (ART[type + l] ||= H.bakker ? H.bakker.get('trap', type + l) : A[type](l))
  H.trapart = {
    init () { // 32-bakker.js maakt alles op een eigen draad; wat na 5 s nog mist (geen draad) komt hier in stukjes
      shared(); if (H.q.has('manual')) return
      const todo = []; for (let l = 1; l < 4; l++) for (const t of H.TRAPS) todo.push([t, l])
      const next = () => { let q; do q = todo.shift(); while (q && (ART[q[0] + q[1]] || H.bakker?.has('trap', q[0] + q[1]))); if (!q) return; get(...q); setTimeout(next, 60) }; const wait = () => H.bakker?.info.bezig ? setTimeout(wait, 1000) : next(); setTimeout(wait, H.bakker ? 5000 : 50)
    },
    bake (k) { return A[k.slice(0, -1)](+k.slice(-1)) },
    draw (g, em, tr) { if (!SP.bar) shared(); const s = st(tr), q = get(tr.type, s.l); if (!q) return; DIMP = !s.rdy && s.f > .8 ? 1 : 0; try { DR[tr.type](g, em, s, q); if (tr.type !== 'axe' && !(s.f < .8 && tr.type === 'mimic')) extras(g, em, tr, s) } finally { DIMP = 0 } },
    drawFront (g, em, tr) { const s = st(tr), q = get(tr.type, s.l); if (!q) return; DIMP = !s.rdy && s.f > .8 ? 1 : 0; try { FR[tr.type]?.(g, em, s, q); if (tr.type === 'axe') extras(g, em, tr, s) } finally { DIMP = 0 } meter(g, em, tr, s) },
    icon (type, lvl = 1) { const l = cl(lvl | 0, 1, 3); return IC[type + l] ||= icon(type, l) }
  }
})()
