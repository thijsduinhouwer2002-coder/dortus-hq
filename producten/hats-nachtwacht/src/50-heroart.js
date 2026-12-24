'use strict'
// Helden en bazen: elk beeld wordt een keer opgebouwd uit losse lichaamsdelen en daarna bewaard.
// Oorsprong van elke sprite = midden tussen de voeten, y omhoog is negatief, kijkrichting rechts.
;(() => {
  const { abs, round, floor, sin, cos, PI, max, min, hypot } = Math
  const TAU = PI * 2
  // ---------- kleur ----------
  const hx = s => parseInt(s.length < 5 ? s.replace(/[^#]/g, '$&$&').slice(1) : s.slice(1), 16)
  const mix = (a, b, k) => { const r = (a >> 16 & 255) * (1 - k) + (b >> 16 & 255) * k, g = (a >> 8 & 255) * (1 - k) + (b >> 8 & 255) * k, q = (a & 255) * (1 - k) + (b & 255) * k; return round(r) << 16 | round(g) << 8 | round(q) }
  const COOL = 0x1c1346, WARM = 0xfff0b8, INK = 0x130b26
  const ramps = {}
  const R = h => ramps[h] ||= (b => [mix(b, COOL, .68), mix(b, COOL, .36), b, mix(b, WARM, .3), mix(b, 0xfffdf0, .62)])(hx(h))
  const RS = h => (b => [mix(b, 0x5a1c3c, .62), mix(b, 0x9a3a44, .34), b, mix(b, 0xfff0c8, .34), mix(b, 0xfffdf0, .6)])(hx(h)) // huid: schaduw warm rood
  const C = c => typeof c === 'string' ? hx(c) : c

  // ---------- schilder ----------
  class P {
    constructor(w, h, ox, oy) { this.w = w; this.h = h; this.ox = ox; this.oy = oy; const n = w * h; this.c = new Int32Array(n).fill(-1); this.e = new Int32Array(n).fill(-1); this.t = new Int32Array(n).fill(-1); this.te = new Int32Array(n).fill(-1); this.m = new Uint16Array(n); this.id = 0; this.dx = 0; this.dy = 0; this.lo = n; this.hi = -1 }
    i(x, y) { x = round(x) + this.ox + this.dx; y = round(y) + this.oy + this.dy; if (x < 0 || y < 0 || x >= this.w || y >= this.h) return -1; const i = y * this.w + x; if (i < this.lo) this.lo = i; if (i > this.hi) this.hi = i; return i }
    px(x, y, c) { const i = this.i(x, y); if (i >= 0) this.t[i] = C(c); return this }
    glow(x, y, c) { const i = this.i(x, y); if (i >= 0) { this.t[i] = C(c); this.te[i] = C(c) } return this }
    row(x, y, w, c) { for (let k = 0; k < w; k++) this.px(x + k, y, c); return this }
    col(x, y, h, c) { for (let k = 0; k < h; k++) this.px(x, y + k, c); return this }
    // bol met licht van linksboven
    el(cx, cy, rx, ry, r, o = 0) {
      for (let y = Math.ceil(cy - ry); y <= cy + ry; y++) for (let x = Math.ceil(cx - rx); x <= cx + rx; x++) {
        const nx = (x - cx) / (rx + .25), ny = (y - cy) / (ry + .25); if (nx * nx + ny * ny > 1) continue
        const l = -nx * .6 - ny * .75 + o; this.px(x, y, r[l > .78 ? 4 : l > .3 ? 3 : l > -.38 ? 2 : l > -.85 ? 1 : 0])
      } return this
    }
    // vlak met zachte ronding van links naar rechts
    poly(pts, r) {
      let y0 = 1e9, y1 = -1e9; for (const p of pts) { y0 = min(y0, p[1]); y1 = max(y1, p[1]) }
      y0 = round(y0); y1 = round(y1)
      for (let y = y0; y <= y1; y++) {
        const xs = [], yy = min(max(y, y0 + .01), y1 - .01)
        for (let k = 0; k < pts.length; k++) { const a = pts[k], b = pts[(k + 1) % pts.length]; if ((a[1] <= yy) !== (b[1] <= yy)) xs.push(a[0] + (yy - a[1]) / (b[1] - a[1]) * (b[0] - a[0])) }
        xs.sort((a, b) => a - b)
        for (let k = 0; k + 1 < xs.length; k += 2) { const a = round(xs[k]), b = round(xs[k + 1]), w = b - a; for (let x = a; x <= b; x++) { const q = w ? (x - a) / w : .5; this.px(x, y, r[q < .2 ? 3 : q > .92 && w > 6 ? 0 : q > .66 ? 1 : 2]) } }
      } return this
    }
    // ledemaat: dikke lijn met lichte en donkere kant
    ln(x0, y0, x1, y1, w, r) {
      const id = ++this.id, n = max(1, round(max(abs(x1 - x0), abs(y1 - y0)))), L = [], o = (w - 1) / 2
      for (let k = 0; k <= n; k++) { const x = round(x0 + (x1 - x0) * k / n - o), y = round(y0 + (y1 - y0) * k / n - o); for (let a = 0; a < w; a++) for (let b = 0; b < w; b++) { if (w > 3 && (a === 0 || a === w - 1) && (b === 0 || b === w - 1)) continue; const i = this.i(x + a, y + b); if (i >= 0 && this.m[i] !== id) { this.m[i] = id; L.push(i) } } }
      const steep = abs(y1 - y0) >= abs(x1 - x0)
      for (const i of L) { const a = this.m[steep ? i - 1 : i - this.w] !== id, b = this.m[steep ? i + 1 : i + this.w] !== id; this.t[i] = r[w === 1 ? 2 : a && !b ? 3 : b && !a ? 1 : 2] } return this
    }
    limb(a, k, b, w, r) { return this.ln(a[0], a[1], k[0], k[1], w, r).ln(k[0], k[1], b[0], b[1], w, r) }
    map(x, y, rows, pal, flip) { rows.forEach((s, j) => { for (let k = 0; k < s.length; k++) { const c = pal[s[flip ? s.length - 1 - k : k]]; if (c !== undefined) { if (Array.isArray(c)) this.glow(x + k, y + j, c[0]); else this.px(x + k, y + j, c) } } }); return this }
    // legt het getekende deel op het lijf, met een zachte scheidslijn eromheen
    cut(dark = 0, sep = .5) {
      const { t, c, w, te, e } = this, n = min(t.length, this.hi + w + 2), z = max(0, this.lo - w - 1); this.lo = t.length; this.hi = -1 // alleen waar getekend is
      if (sep) for (let i = z; i < n; i++) if (t[i] < 0 && c[i] >= 0 && (t[i - 1] >= 0 || t[i + 1] >= 0 || t[i - w] >= 0 || t[i + w] >= 0)) { c[i] = mix(c[i], COOL, sep); if (e[i] >= 0) e[i] = -1 }
      for (let i = z; i < n; i++) if (t[i] >= 0) { c[i] = dark ? mix(t[i], COOL, dark) : t[i]; e[i] = te[i]; t[i] = -1; te[i] = -1 }
      return this
    }
    outline(k = .8) {
      const { c, w } = this, n = c.length, o = c.slice()
      for (let i = 0; i < n; i++) if (c[i] < 0) { const x = i % w, a = x ? c[i - 1] : -1, b = x < w - 1 ? c[i + 1] : -1, u = c[i - w], d = c[i + w], q = d >= 0 ? d : b >= 0 ? b : a >= 0 ? a : u; if (q >= 0) o[i] = mix(q, INK, k) }
      this.c = o; return this
    }
    rim(col, em) { // felle rand rond het hele figuur: hier gaat iets gebeuren
      const { c, w } = this, o = c.slice(); for (let i = w; i < c.length - w; i++) if (c[i] < 0 && (c[i - 1] >= 0 || c[i + 1] >= 0 || c[i - w] >= 0 || c[i + w] >= 0)) { o[i] = col; if (em) this.e[i] = col } this.c = o; return this
    }
    grow(k) { // k keer groter met nette randen (twee keer Scale2x, dan bemonsteren); e volgt c. Rekent alleen in het vak waar iets staat
      const { w, h, c, e, ox, oy } = this, n = new P(Math.ceil(w * k), Math.ceil(h * k), round(ox * k), round(oy * k)); let x0 = w, x1 = 0, y0 = h, y1 = 0
      for (let i = 0; i < c.length; i++) if (c[i] >= 0) { const x = i % w, y = i / w | 0; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y }
      if (x1 < x0) return n
      const bw = x1 - x0 + 1, bh = y1 - y0 + 1; let I = new Int32Array(bw * bh); for (let y = 0; y < bh; y++) for (let x = 0; x < bw; x++) I[y * bw + x] = (y + y0) * w + x + x0
      for (let r = 0, a = bw, b = bh; r < 2; r++, a *= 2, b *= 2) {
        const W = a * 2, O = new Int32Array(W * b * 2)
        for (let y = 0; y < b; y++) for (let x = 0; x < a; x++) {
          const i = y * a + x, E = I[i], u = y ? I[i - a] : -1, d = x ? I[i - 1] : -1, f = x < a - 1 ? I[i + 1] : -1, g = y < b - 1 ? I[i + a] : -1, U = u < 0 ? -1 : c[u], L = d < 0 ? -1 : c[d], F = f < 0 ? -1 : c[f], G = g < 0 ? -1 : c[g], j = y * 2 * W + x * 2, ok = U !== G && L !== F
          O[j] = ok && L === U ? d : E; O[j + 1] = ok && U === F ? f : E; O[j + W] = ok && L === G ? d : E; O[j + W + 1] = ok && G === F ? f : E
        } I = O
      }
      const Y0 = max(0, floor((y0 - oy) * k + n.oy) - 1), Y1 = min(n.h - 1, Math.ceil((y1 + 1 - oy) * k + n.oy)), X0 = max(0, floor((x0 - ox) * k + n.ox) - 1), X1 = min(n.w - 1, Math.ceil((x1 + 1 - ox) * k + n.ox))
      for (let y = Y0; y <= Y1; y++) { const Y = floor(((y + .5 - n.oy) / k + oy - y0) * 4); if (Y < 0 || Y >= bh * 4) continue; for (let x = X0; x <= X1; x++) { const X = floor(((x + .5 - n.ox) / k + ox - x0) * 4); if (X < 0 || X >= bw * 4) continue; const i = I[Y * bw * 4 + X]; if (i >= 0) { n.c[y * n.w + x] = c[i]; n.e[y * n.w + x] = e[i] } } }
      return n
    }
    canvas(buf = this.c, alpha = 255) {
      const g = H.mk(this.w, this.h), im = g.createImageData(this.w, this.h), d = im.data; let any = 0
      for (let i = 0; i < buf.length; i++) if (buf[i] >= 0) { any = 1; const v = buf[i]; d[i * 4] = v >> 16 & 255; d[i * 4 + 1] = v >> 8 & 255; d[i * 4 + 2] = v & 255; d[i * 4 + 3] = alpha }
      if (!any) return null
      g.putImageData(im, 0, 0); return g.canvas
    }
  }

  // ---------- houding ----------
  const N = { walk: 12, idle: 4, climb: 4, jump: 2, carry: 12, panic: 12, haul: 12, grab: 2, stun: 2, wind: 5, swing: 4, flinch: 2 }
  const GAIT = /^(walk|carry|panic|haul|charge)$/ // twaalf beelden per dubbele stap; mantels en mutsen rekenen in zessen
  // houdingen voor dorp, verhaal en bazen; worden pas gebakken als iemand ze gebruikt
  const ACT = { dance: 8, wave: 4, freeze: 2, scream: 4, hide: 4, cower: 2, throw: 4, cheer: 4, talk: 4, cast: 4, charge: 12, tired: 4, laugh: 4 }
  const FACE = { freeze: 'shock', scream: 'scream', hide: 'shock', cower: 'cry', cheer: 'joy', dance: 'joy', wave: 'joy', throw: 'angry', wind: 'angry', swing: 'angry', cast: 'angry', charge: 'angry', tired: 'tired', laugh: 'joy', flinch: 'shock' }
  const leg = (q, s, up) => { q = ((q % 1) + 1) % 1; if (q < .5) return [s - 4 * s * q, 0]; const k = (q - .5) * 2; return [-s * cos(k ** 1.35 * PI), sin(k ** .85 * PI) * up * 1.3] }
  function pose(T, anim, f, angry, civ) {
    const q = f / (N[anim] || ACT[anim]), F0 = f; if (GAIT.test(anim)) f >>= 1
    let hip = T.hip || 6, th = T.th || 7; const hr = T.hr || 5, run = anim === 'panic' || anim === 'haul' || anim === 'charge', low = anim === 'cower' || anim === 'hide'
    if (low) { hip = max(3, round(hip * (T.robe || T.boss ? .6 : .45))); th -= 1 } // op de hurken
    const s = run ? (T.run || (T.s || 4) + 1.5) : T.s || 4, moving = run || anim === 'walk' || anim === 'carry'
    const p = { anim, f, q, T, angry, run, moving, back: anim === 'climb', face: angry ? 'angry' : 'normal', arms: anim, free: !civ && (anim === 'walk' || anim === 'idle' || anim === 'jump' || anim === 'stun'), hop: 0 }
    p.hold = p.free && (!angry || T.boss || T.keep); p.big = p.free && !p.hold && anim !== 'stun'
    let a = [T.fw || 2, 0], b = [-(T.fw || 2), 0], bob = 0, lean = T.lean || 0
    if (moving) { a = leg(q, s, run ? 4 : T.lift || 2.4); b = leg(q + .5, s, run ? 4 : T.lift || 2.4); bob = (T.bounce ? [0, 2, 1] : [0, 1, 1])[f % 3]; if (run) { bob = [0, 2, 1][f % 3]; lean += T.robe ? 1 : 2 } if (anim === 'carry') { bob = f % 3 ? 0 : -1; lean -= 0 } }
    else if (anim === 'idle') bob = f === 1 || f === 2 ? 0 : -1 + (f === 3 ? 0 : 1) * 0
    else if (anim === 'jump') { a = [4, 4 - f]; b = [-4, 2 + f * 2]; bob = 3; lean += 1 }
    else if (anim === 'climb') { const u = [0, 2, 4, 2][f], v = [4, 2, 0, 2][f]; a = [3, u]; b = [-3, v]; lean = 0; bob = 1; p.u = u; p.v = v }
    else if (anim === 'grab') { lean += 3; bob = f ? -2 : -1; a = [3, 0]; b = [-3, 0] }
    else if (anim === 'stun') { lean += f ? -1 : 1; bob = -1; p.face = 'stun' }
    else if (anim === 'wind') { const h = f > 2; lean -= f ? (h ? 4 : 3) : 1; bob = f ? 1 : -1; a = [h ? 5 : 4, h ? 2 : 0]; b = [-5, 0] }
    else if (anim === 'swing') { lean += [3, 5, 5, 2][f]; bob = [0, -2, -2, -1][f]; a = [f < 3 ? 7 : 4, 0]; b = [f < 3 ? -6 : -4, 0] }
    else if (anim === 'flinch') { p.hop = f ? 3 : 7; a = [5, f ? 0 : 1]; b = [-5, f ? 0 : 2]; lean -= 3; bob = 1 }
    else if (anim === 'dance') { const d = f < 4 ? 1 : -1, u = f % 4; p.hop = [0, 3, 4, 1][u]; lean += d * [1, 2, 2, 1][u]; a = d > 0 ? [3, 0] : [5, [1, 4, 4, 1][u]]; b = d > 0 ? [-5, [1, 4, 4, 1][u]] : [-3, 0]; bob = [-1, 0, 1, 0][u]; p.d = d }
    else if (anim === 'wave') { bob = f % 2; lean += 1 }
    else if (anim === 'freeze') { a = [1, 0]; b = [-2, 0]; bob = 1; lean -= 1 + f }
    else if (anim === 'scream') { p.hop = [0, 2, 0, 1][f]; a = [3, 0]; b = [-4, 0]; bob = f % 2 ? 1 : 0; lean -= 1 }
    else if (low) { a = [4, 0]; b = [-3, 0]; lean += anim === 'cower' ? 3 : 1 }
    else if (anim === 'throw') { lean += [-3, -5, 5, 3][f]; a = [[3, 5, 6, 5][f], [1, 3, 0, 0][f]]; b = [[-4, -5, -6, -4][f], 0]; bob = [0, 0, -1, 0][f] }
    else if (anim === 'cheer') { p.hop = [0, 4, 6, 2][f]; a = [3, [0, 1, 3, 0][f]]; b = [-3, [0, 2, 3, 0][f]]; bob = f ? 1 : -1 }
    else if (anim === 'talk') { bob = [0, 0, 1, 0][f]; lean += f % 2 }
    else if (anim === 'cast') { lean -= 1; bob = f % 2 + 1; a = [4, 0]; b = [-4, 0] }
    else if (anim === 'tired') { lean += T.boss ? 6 : 4; bob = -3 - [0, 1, 1, 0][f]; a = [4, 0]; b = [-5, 0] }
    else if (anim === 'laugh') { lean -= 3; bob = [0, 1, 0, 1][f] }
    if (run) p.face = 'panic'
    if (FACE[anim]) p.face = FACE[anim]
    p.talk = anim === 'talk' && f % 2 === 0; p.mouthy = run || p.talk || /^(scream|cry|joy|tired|shock)$/.test(p.face)
    if (anim === 'jump') p.face = angry ? 'angry' : 'wow'
    p.a = [round(a[0]) + (T.fx || 0), -round(a[1])]; p.b = [round(b[0]) + (T.fx || 0), -round(b[1])]; p.bob = bob; p.lean = lean
    p.hipx = round(lean * .2); p.hipy = -hip - bob; p.tx = round(lean * .6); p.ty = p.hipy - th; p.hx = round(lean) + (T.hx || 0); p.hy = p.ty - hr + 1 + (T.hdy || 0)
    if (anim === 'grab') { p.hy += 2; p.hx += 1 }
    p.sw = moving ? round(cos(q * TAU) * (T.sw || 3)) : 0
    // handen: n = dichtbij, v = ver weg
    const sy = p.ty + 2, L = T.al || 6
    p.sn = [p.tx - (T.aw || 3), sy]; p.sv = [p.tx + (T.aw || 3), sy]
    p.n = [p.sn[0] - p.sw, sy + L - 1 - (abs(p.sw) > 1 ? 1 : 0)]; p.v = [p.sv[0] + p.sw, sy + L - 1 - (abs(p.sw) > 1 ? 1 : 0)]
    if (anim === 'panic') { const w = f % 2 ? 1 : -1; p.n = [p.sn[0] - 4 + w, p.ty - 7 + (f % 3)]; p.v = [p.sv[0] + 5 + w, p.ty - 8 + ((f + 1) % 3)] }
    if (anim === 'climb') { p.n = [-7, p.ty - 1 - [4, 2, 0, 2][f]]; p.v = [7, p.ty - 1 - [0, 2, 4, 2][f]]; p.sn = [-3, sy]; p.sv = [3, sy] }
    if (anim === 'carry' || anim === 'haul') { p.n = [p.tx - 5, p.ty + 1]; p.v = [p.tx - 1, p.ty] }
    if (anim === 'grab') { p.n = [p.tx + 6, p.ty + 7 - f * 2]; p.v = [p.tx + 8, p.ty + 6 - f * 2] }
    if (anim === 'jump') { p.n = [p.sn[0] - 4, p.ty + (f ? 1 : 3)]; p.v = [p.sv[0] + 5, p.ty - 1 + f] }
    if (anim === 'stun') { p.n = [p.sn[0] - 1, sy + L]; p.v = [p.sv[0] + 1, sy + L] }
    const g2 = f % 2, tw = T.boss ? 1.6 : 1, X = (a, b) => [p.tx + round(a * tw), p.ty + round(b * tw)]
    if (anim === 'wind') { if (T.wp === 'bow') { p.v = f ? X(10, 1) : X(8, 4); p.n = f ? X(f > 2 ? -6 : -4, 1) : X(2, 4) } else { p.n = f ? [p.hx - (T.boss ? 9 : 7) - (f > 2 ? 1 : 0), p.hy - 3] : [p.hx + 6, p.hy + 1]; p.v = f ? [p.hx - 3, p.hy - 6] : [p.hx + 7, p.hy + 3] } }
    if (anim === 'swing') { if (T.wp === 'bow') { p.v = X(10, 1); p.n = X(-7, 0) } else { p.n = [X(9, 2), X(9, 7), X(9, 7), X(7, 5)][f]; p.v = [p.n[0] + 2, p.n[1] - 1] } }
    if (anim === 'flinch') { p.n = X(-9, -4 - g2); p.v = X(9, -5 + g2) }
    if (anim === 'dance') { const u = [0, 1, 2, 1][f % 4]; p.n = p.d > 0 ? X(-6, -6 - u) : X(-4, 5); p.v = p.d > 0 ? X(5, 5) : X(7, -6 - u) }
    if (anim === 'wave') { p.v = X([6, 9, 10, 8][f], [-8, -7, -5, -7][f]); p.n = X(-5, 5) }
    if (anim === 'freeze') { p.n = X(-7, 4 + f); p.v = X(7, 4 + f) }
    if (anim === 'scream') { p.n = X([-6, -8, -5, -8][f], [-9, -8, -10, -7][f]); p.v = X([8, 6, 9, 6][f], [-8, -10, -9, -10][f]) }
    if (anim === 'cower') { p.n = [p.hx - 6, p.hy - 1 - f]; p.v = [p.hx + 6, p.hy - 2 + f] }
    if (anim === 'hide') { p.n = f < 2 ? [p.hx + 1, p.hy + f] : [p.hx, p.hy + 4]; p.v = f < 2 ? [p.hx + 5, p.hy] : [p.hx + 5, p.hy + 4] }
    if (anim === 'throw') { p.n = [[p.hx - 7, p.hy + 1], [p.hx - 8, p.hy - 4], X(11, -1), X(8, 6)][f]; p.v = [X(8, 0), X(9, -2), X(2, 7), X(3, 6)][f] }
    if (anim === 'cheer') { p.n = X(-6 - g2, -9 + (f === 0 ? 3 : 0)); p.v = X(7 + g2, -9 + (f === 0 ? 3 : 0)) }
    if (anim === 'talk') { p.v = [X(7, 4), X(9, 1), X(8, 0), X(9, 3)][f]; p.n = X(-4, 6) }
    if (anim === 'cast') { p.n = X(-9, -5 - g2); p.v = X(9, -6 + g2) }
    if (anim === 'charge') { p.n = X(4, 5); p.v = X(9, 4) }
    if (anim === 'tired') { p.n = [p.hipx + 1, p.hipy + 1]; p.v = [p.hipx + 6, p.hipy + 1] }
    if (anim === 'laugh') { p.n = X(1, 6 + g2); p.v = X(6, 6 - g2) }
    if (T.arm && p.free) T.arm(p)
    if (T.act) T.act(p)
    p.kn = [(p.sn[0] + p.n[0]) / 2 - (anim === 'panic' ? 1 : .6), (p.sn[1] + p.n[1]) / 2 + .5]; p.kv = [(p.sv[0] + p.v[0]) / 2 - .4, (p.sv[1] + p.v[1]) / 2 + .5]
    return p
  }

  // ---------- losse lichaamsdelen ----------
  function legs(g, p, r, boot, w = 3, o = {}) {
    for (const far of [1, 0]) {
      const f = far ? p.b : p.a, hp = [p.hipx + (far ? 1 : -1) * (o.sp || 1) + (far ? 0 : 0), p.hipy], lift = -f[1], tilt = lift > 1 && p.moving
      if (o.peg && !far) { g.ln(hp[0], hp[1], (hp[0] + f[0]) / 2, (hp[1] + f[1]) / 2 - 1, w, r).ln((hp[0] + f[0]) / 2, (hp[1] + f[1]) / 2, f[0], f[1] - 1, 1, R('#c98d4e')).cut(); continue }
      g.limb([hp[0], hp[1]], [(hp[0] + f[0]) / 2 + (lift > 0 ? 1.3 : .3), (hp[1] + f[1]) / 2], [f[0], f[1] - 2], w, r)
      if (o.sock) g.row(f[0] - 1, f[1] - 3, 3, '#f4efe2').row(f[0] - 1, f[1] - 2, 3, '#d5cfd0')
      const b = boot
      if (p.back) { g.row(f[0] - 1, f[1] - 2, 3, b[2]).row(f[0] - 1, f[1] - 1, 3, b[1]) }
      else if (tilt) { g.row(f[0] - 2, f[1] - 3, 3, b[3]).row(f[0] - 2, f[1] - 2, 4, b[2]).row(f[0] - 1, f[1] - 1, 4, b[1]) }
      else { g.row(f[0] - 1, f[1] - 3, 3, o.sock ? '#d5cfd0' : b[3]).row(f[0] - 1, f[1] - 2, 4, b[2]).px(f[0] - 1, f[1] - 2, b[3]).row(f[0] - 1, f[1] - 1, o.big ? 5 : 4, b[1]) }
      g.cut(far ? .34 : 0)
    }
  }
  function arm(g, p, far, sl, hand, w = 2, o = {}) {
    const s = far ? p.sv : p.sn, k = far ? p.kv : p.kn, h = far ? p.v : p.n
    g.limb(s, k, h, w, sl)
    if (o.puff) g.el(s[0], s[1], 2.5, 2.2, sl)
    const x = round(h[0]), y = round(h[1])
    if (o.cuff) g.row(x - 1, y - 1, 3, o.cuff)
    g.px(x, y, hand[3]).px(x + 1, y, hand[2]).px(x, y + 1, hand[2]).px(x + 1, y + 1, hand[1])
    if (o.big) g.px(x - 1, y, hand[3]).px(x - 1, y + 1, hand[2]).px(x, y - 1, hand[4]).px(x + 1, y - 1, hand[3])
    g.cut(far ? .34 : 0)
  }
  function torso(g, p, r, sw = 4, hw = 3, o = {}) {
    g.poly([[p.tx - sw + 1, p.ty], [p.tx + sw - 1, p.ty], [p.tx + sw, p.ty + 2], [p.hipx + hw, p.hipy], [p.hipx - hw, p.hipy], [p.tx - sw, p.ty + 2]], r)
    if (o.belt) { g.row(p.hipx - hw, p.hipy - 1, hw * 2 + 1, o.belt[1]).row(p.hipx - hw, p.hipy - 1, 2, o.belt[2]); if (!p.back) g.px(p.hipx + 1, p.hipy - 1, '#ffd65a').px(p.hipx + 2, p.hipy - 1, '#c98a2c') }
  }
  // mantel of jurk tot op de grond, zoom volgt de voeten
  function robe(g, p, r, boot, sw, hw, trim) {
    if (!p.back) for (const f of [p.b, p.a]) { g.row(f[0] - 1, f[1] - 2, 4, boot[2]).row(f[0] - 1, f[1] - 1, 4, boot[1]) } g.cut(.1)
    const l = min(p.a[0], p.b[0]), m = max(p.a[0], p.b[0]), hem = p.moving && p.f % 3 ? -3 : -2
    g.poly([[p.tx - sw + 1, p.ty], [p.tx + sw - 1, p.ty], [p.tx + sw, p.ty + 2], [p.hipx + hw * .8, p.hipy], [max(m, hw - 1) + 1, hem], [min(l, 1 - hw) - 1, hem], [p.hipx - hw * .8, p.hipy], [p.tx - sw, p.ty + 2]], r)
    // plooien
    const n = p.sw > 0 ? 1 : p.sw < 0 ? -1 : 0
    g.ln(p.hipx - 1, p.hipy + 1, -2 + n, hem, 1, [0, 0, r[1]]).ln(p.hipx + 2, p.hipy + 2, 3 + n, hem, 1, [0, 0, r[0]])
    if (trim) { const a = min(l, 1 - hw) - 1, b = max(m, hw - 1) + 1; for (let x = a; x <= b; x++) g.px(x, hem, trim[x < 0 ? 3 : x > b - 3 ? 1 : 2]) }
  }
  function head(g, p, skin, hair, o = {}) {
    const x = p.hx, y = p.hy, rx = o.rx || 5.4, ry = o.ry || 5
    if (p.back) { g.el(x, y, rx, ry, hair || skin); if (hair) g.px(x - 2, y + 2, hair[1]).px(x + 1, y + 1, hair[1]).px(x, y + 3, hair[1]); g.cut(); return }
    g.el(x, y, rx, ry, skin, .12)
    if (hair) { // achterhoofd en kruin
      const w = floor(rx)
      for (let j = -w; j <= w; j++) for (let i = -w; i <= w; i++) { if ((i / (rx + .25)) ** 2 + (j / (ry + .25)) ** 2 > 1) continue; if (o.tonsure ? i < -1 && j > -3 && j < 2 : (j < -2 || i < (o.hl || -2) - (j > 1 ? 1 : 0)) && j < (o.hb || 3)) g.px(x + i, y + j, hair[i + j < -6 ? 3 : i + j > -2 && j > 0 ? 1 : 2]) }
    }
    if (!o.noear) g.px(x - 2, y + 1, skin[3]).px(x - 2, y + 2, skin[1])
    g.cut()
  }
  // gezicht in 3/4: ogen op rij y..y+1, neus steekt uit
  function face(g, p, skin, o = {}) {
    if (p.back) return
    const x = p.hx, y = p.hy, F = o.face || p.face, W = o.white || 0xfffaf0, D = o.dark || 0x22163a, e1 = x + (o.e1 ?? 0), e2 = x + (o.e2 ?? 3)
    if (o.under) o.under()
    for (const e of [e1, e2]) {
      const inn = e === e1
      if (F === 'normal') { if (o.closed) g.px(e, y, D).px(e + 1, y, D).px(inn ? e - 1 : e + 2, y + 1, skin[1]); else g.px(e, y, W).px(e, y + 1, W).px(e + 1, y, D).px(e + 1, y + 1, D) }
      else if (F === 'wow') g.px(e, y, W).px(e, y + 1, W).px(e + 1, y, W).px(e + 1, y + 1, D)
      else if (F === 'shock' || F === 'scream') { const k = inn ? e - 1 : e; for (let j = -1; j < 2; j++) g.row(k, y + j, 3, W); g.px(k + 1, y, D) }
      else if (F === 'joy' || F === 'cry') { const k = inn ? e - 1 : e, u = F === 'joy' ? 1 : 0; g.px(k, y + u, D).px(k + 1, y + 1 - u, D).px(k + 2, y + u, D); if (!u) g.px(k + (inn ? 0 : 2), y + 2, 0x8fe0ff).px(k + (inn ? 0 : 2), y + 3, 0xc9f4ff) }
      else if (F === 'tired') g.row(e, y, 2, skin[1]).px(e, y + 1, W).px(e + 1, y + 1, D)
      else if (F === 'panic') g.px(e, y - 1, W).px(e + 1, y - 1, W).px(e, y, W).px(e + 1, y, D).px(e, y + 1, W).px(e + 1, y + 1, W)
      else if (F === 'angry') { const b = o.brow || 0x3a1420; g.px(e, y + 1, W).px(e + 1, y + 1, 0xb3172a); if (inn) g.px(e - 1, y - 1, b).px(e, y - 1, b).px(e, y, b).px(e + 1, y, b); else g.px(e, y, b).px(e + 1, y, b).px(e + 1, y - 1, b).px(e + 2, y - 1, b) }
      else g.px(e, y, D).px(e + 1, y + 1, D).px(e + 1, y, W).px(e, y + 1, W)
    }
    if (o.brows && F !== 'angry') g.row(e1 - (F === 'panic' ? 1 : 0), y - 2 + (F === 'normal' ? 1 : 0), 2, o.brows).row(e2, y - 2 + (F === 'normal' ? 1 : 0), 2, o.brows)
    const n = o.nose ?? 1; if (n) { g.px(x + 5, y + 2, skin[3]).px(x + 6, y + 2, skin[2]); if (n > 1) g.px(x + 5, y + 1, skin[4]).px(x + 6, y + 1, skin[3]).px(x + 5, y + 3, skin[1]).px(x + 6, y + 3, skin[1]).px(x + 7, y + 2, skin[2]) }
    if (!o.nomouth || p.mouthy) { if (F === 'scream') g.row(x + 1, y + 3, 4, 0x4a0e20).row(x + 1, y + 4, 4, 0x5a1226).row(x + 1, y + 5, 4, 0xc4405a).row(x + 2, y + 6, 2, 0x5a1226); else if (F === 'shock') g.row(x + 2, y + 3, 2, 0x4a0e20).row(x + 2, y + 4, 2, 0x8a1c34); else if (F === 'joy' && !p.talk) g.row(x, y + 3, 5, 0x5a1226).row(x + 1, y + 4, 3, 0xc4405a).row(x + 1, y + 3, 3, 0xfffaf0); else if (F === 'cry') g.px(x + 1, y + 4, 0x5a1226).row(x + 2, y + 3, 2, 0x5a1226).px(x + 4, y + 4, 0x5a1226); else if (F === 'tired') g.row(x + 1, y + 3, 4, 0x5a1226).row(x + 2, y + 4, 2, 0xff8a9c).row(x + 2, y + 5 + p.f % 2, 2, 0xe0607a).px(x + 3, y + 5, 0xe0607a); else if (p.talk) g.row(x + 1, y + 3, 4, 0x5a1226).row(x + 2, y + 4, 2, 0xc4405a); else if (F === 'panic' || F === 'wow' || o.sing) g.row(x + 2, y + 3, 2, 0x5a1226).row(x + 2, y + 4, 2, 0xc4405a); else if (F === 'angry') g.row(x + 1, y + 4, 3, 0x5a1a2c).px(x + 4, y + 3, 0x5a1a2c); else if (F === 'stun') g.px(x + 1, y + 4, 0x5a1a2c).px(x + 2, y + 3, 0x5a1a2c).px(x + 3, y + 4, 0x5a1a2c); else g.row(x + 2, y + 4, 2, 0x7c2b36).px(x + 4, y + 3, 0x7c2b36) }
    if (p.angry) { g.px(x - 1, y + 2, 0xfff6e0).px(x, y + 3, 0xf0d9b8).px(x - 1, y + 4, 0xfff6e0).px(x - 2, y + 3, 0xfff6e0).px(x - 1, y + 3, 0xd84a4a) } // pleister
    g.cut(0, 0)
  }
  function sack(g, p) { const x = p.tx - 8, y = p.ty + 3 + (p.f % 3 ? 0 : 1), r = R('#b98a52'); g.el(x, y, 6.2, 6, r).px(x - 1, y - 1, r[1]).px(x, y - 2, '#ffd34d').px(x, y - 1, '#ffd34d').px(x + 1, y - 1, '#ffd34d').px(x - 1, y - 1, '#ffd34d').px(x, y, '#ffd34d').px(x - 1, y + 1, '#d99a2a').px(x, y + 1, '#d99a2a').px(x + 1, y + 1, '#d99a2a').row(x + 2, y - 7, 3, '#ffcf45').glow(x + 3, y - 8, '#ffe98a').cut(); g.ln(x + 2, y - 5, p.tx - 4, p.ty + 1, 2, R('#7d5330')).cut() }
  const cape = (g, p, r, len, w = 5) => { const s = p.moving ? [0, 1, 2, 1, 0, 1][p.f] : p.f % 2, run = p.run ? 3 : 0, y1 = p.ty + len - (p.moving ? s : 0) - run; if (p.back) g.poly([[p.tx - 4, p.ty], [p.tx + 4, p.ty], [p.tx + 5, y1], [p.tx - 5, y1]], r); else g.poly([[p.tx - 2, p.ty], [p.tx + 1, p.ty], [p.tx, y1 - 2], [p.tx - w - s - run, y1], [p.tx - w - run + 1, p.ty + len * .5]], r); }

  // ---------- wapens: greep op x,y, hoek a (0 = vooruit, PI/2 = omhoog), k = grootte ----------
  const WLEN = { fork: 24, dagger: 13, sword: 24, staff: 22, lute: 18, mace: 22, hammer: 21, bow: 9, axe: 20, ball: 16, sabre: 22, flask: 12, katana: 24, umbrella: 20, roller: 18, cabbage: 12, broom: 22, torch: 18, sceptre: 20, lance: 30, flame: 32, orb: 9, scissors: 26 }
  const ICE = R('#c4f1ff'), STEEL = R('#c3cbdc'), WOOD = R('#a8713c'), GOLD = R('#ffc23d')
  const one = c => [c, c, c, c, c]
  function weapon(g, kind, x, y, a, k = 1, hot = 0) {
    const co = cos(a), si = sin(a), p = (u, v) => [x + (co * u + si * v) * k, y + (-si * u + co * v) * k], th = w => max(1, round(w * min(k, 1.5)))
    const L = (u, v, q, w, t, r) => { const m = p(u, v), n = p(q, w); g.ln(m[0], m[1], n[0], n[1], th(t), r) }, Q = (pts, r) => g.poly(pts.map(n => p(n[0], n[1])), r), E = (u, v, rx, r) => { const m = p(u, v); g.el(m[0], m[1], rx * k, rx * k, r) }, G = (u, v, c) => { const m = p(u, v); g.glow(m[0], m[1], c) }
    const orb = (u, r, cs) => { const m = p(u, 0), n = r * k; for (let j = -Math.ceil(n); j <= n; j++) for (let i = -Math.ceil(n); i <= n; i++) { const d = hypot(i, j) / n; if (d <= 1.08) g.glow(m[0] + i, m[1] + j, cs[d < .4 ? 0 : d < .75 ? 1 : 2]) } }
    if (kind === 'fork') { L(-8, 0, 15, 0, 2, WOOD); L(15, -4, 15, 4, 2, STEEL); for (const v of [-4, 0, 4]) L(15, v, 23, v, 1, one(STEEL[v < 0 ? 4 : 3])) }
    else if (kind === 'sword') { Q([[2, -2], [20, -2], [24, 0], [20, 2], [2, 2]], R('#dbe6f5')); L(5, 0, 19, 0, 1, one(0xffffff)); L(2, -4, 2, 4, 2, GOLD); L(-3, 0, 1, 0, 2, WOOD) }
    else if (kind === 'dagger') { Q([[2, -2], [9, -2], [13, 0], [9, 2], [2, 2]], R('#e6eefa')); L(1, -3, 1, 3, 2, GOLD); L(-2, 0, 0, 0, 2, WOOD) }
    else if (kind === 'katana') { L(3, 0, 12, 0, 2, STEEL); L(12, 0, 24, 2, 2, [STEEL[1], STEEL[2], STEEL[3], 0xffffff, 0xffffff]); L(2, -3, 2, 3, 1, GOLD); L(-4, 0, 1, 0, 2, R('#c23b4e')) }
    else if (kind === 'sabre') { L(3, -1, 10, -2, 3, STEEL); L(10, -2, 17, 0, 3, STEEL); L(17, 0, 22, 4, 2, [0, STEEL[2], STEEL[3], 0xffffff]); L(2, -3, 2, 4, 2, GOLD); L(-2, 0, 1, 0, 2, WOOD) }
    else if (kind === 'axe') { L(-8, 0, 20, 0, 2, WOOD); Q([[11, 1], [8, 8], [14, 10], [20, 8], [18, 1]], STEEL); Q([[11, -1], [9, -7], [14, -9], [19, -7], [18, -1]], STEEL); L(9, 9, 19, 9, 1, one(0xffffff)) }
    else if (kind === 'hammer') { L(-6, 0, 14, 0, 2, WOOD); Q([[12, -7], [20, -7], [20, 7], [12, 7]], R('#9aa6be')); L(12, -7, 20, -7, 1, one(STEEL[4])); L(12, 7, 20, 7, 1, one(STEEL[0])); L(16, -3, 16, 3, 2, GOLD) }
    else if (kind === 'staff') { L(-10, 0, 16, 0, 2, WOOD); L(16, -3, 18, 0, 1, WOOD); L(16, 3, 18, 0, 1, WOOD); orb(20, hot ? 5.4 : 3.2, ['#ffffff', '#8ef0ff', '#4ab4f5']) }
    else if (kind === 'mace') { L(-9, 0, 15, 0, 2, GOLD); orb(19, hot ? 4.6 : 3.4, ['#fffbe0', '#ffe27a', '#ffb52e']); for (let i = 0; i < 8; i++) G(19 + cos(i * PI / 4) * 6, sin(i * PI / 4) * 6, '#ffd34d') }
    else if (kind === 'bow') { const w = R('#c98d4e'); for (let v = -12; v <= 12; v++) { const u = 5 * cos(v / 12 * PI / 2) - 2; L(u, v, u, v, 2, w) } const d = hot < 0 ? 0 : hot ? 12 : 9; L(-2, -12, -d, 0, 1, one(0xfff4dc)); L(-2, 12, -d, 0, 1, one(0xfff4dc)); if (hot >= 0) { L(-d, 0, 10, 0, 1, one(0xffe9b0)); Q([[9, -3], [14, 0], [9, 3]], STEEL); G(13, 0, '#ffffff') } }
    else if (kind === 'flask') { orb(7, hot ? 6 : 5, ['#f0ffc0', '#a8ff5a', '#4fd04a']); L(0, 0, 2, 0, 3, R('#a8713c')); G(9, -2, '#ffffff') }
    else if (kind === 'lute') { const w = R('#d98a3d'); L(-2, 0, 9, 0, 2, R('#7b4a28')); E(14, 0, 5, w); E(14, 0, 1.6, [1, 1, 1, 1, 1].map(() => 0x40203a)) }
    else if (kind === 'ball') { for (let u = 0; u < 11; u += 2) L(u, u % 4 ? 1 : 0, u, u % 4 ? 1 : 0, 2, R('#8fa0bd')); E(14, 0, 4.6, R('#5f7496')) }
    else if (kind === 'umbrella') { L(-3, 0, 4, 0, 2, WOOD); Q([[4, -3], [8, -4], [21, 0], [8, 4], [4, 3]], R('#e8508c')); L(9, -1, 18, 0, 1, one(0xfff4dc)) }
    else if (kind === 'roller') { const w = R('#e0ac6c'); L(-3, 0, 1, 0, 2, R('#8a4a34')); Q([[2, -4], [15, -4], [15, 4], [2, 4]], w); L(3, -3, 14, -3, 1, one(w[4])); L(3, 3, 14, 3, 1, one(w[1])); L(16, 0, 19, 0, 2, R('#8a4a34')) }
    else if (kind === 'cabbage') { const c = R('#6fb83f'), l = R('#a8dc6a'); E(7, 0, 6.8, c); for (const [u, v] of [[2, -5], [2, 5], [11, -5], [12, 4], [14, 0]]) E(u, v, 2.4, c); E(8, -1, 4.6, l); const rib = one(0xeaffc4); L(1, 0, 12, 0, 1, rib); L(4, 0, 8, -5, 1, rib); L(4, 0, 8, 5, 1, rib); L(8, 0, 11, -3, 1, rib); L(8, 0, 11, 3, 1, rib) }
    else if (kind === 'broom') { L(-9, 0, 12, 0, 2, WOOD); Q([[12, -2], [21, -5], [22, 5], [12, 2]], R('#e8c65a')); L(13, -2, 13, 2, 1, one(0xd2404a)) }
    else if (kind === 'torch') { L(-6, 0, 10, 0, 2, WOOD); const m = p(13, 0); for (let j = 3; j > -9; j--) { const w = (j > 0 ? 3 : 3.6 * (1 + j / 9)) * k; for (let i = -round(w); i <= w; i++) g.glow(m[0] + i, m[1] + j * k, abs(i) < w * .4 && j > -4 ? '#fff4b0' : abs(i) < w * .8 ? '#ffb52e' : '#ff6a1f') } }
    else if (kind === 'sceptre') { L(-4, 0, 14, 0, 2, GOLD); L(12, -3, 12, 3, 2, GOLD); orb(17, 4, ['#ffe0e8', '#ff7a98', '#d8324f']) }
    else if (kind === 'lance') { L(-12, 0, 12, 0, 2, ICE); Q([[11, -4], [15, -3], [30, 0], [15, 3], [11, 4]], ICE); for (let i = 13; i < 30; i += 2) G(i, 0, '#ffffff'); for (const v of [-6, 6]) { L(11, 0, 15, v, 2, ICE); G(15, v, '#e8fcff') } }
    else if (kind === 'flame') { L(-5, 0, 2, 0, 2, WOOD); for (let u = 4; u < 32; u += .5) { const w = u > 27 ? (32 - u) * .7 : 2.6 + sin(u * .8) * .9 + (hot ? 1 : 0); for (let v = -w; v <= w; v += .5) G(u, v, abs(v) < w * .35 ? '#fffbd8' : abs(v) < w * .7 ? '#ffc23d' : '#ff6a1f') } L(3, -6, 3, 6, 2, GOLD) }
    else if (kind === 'orb') orb(6, hot ? 8 : 5, ['#ffffff', '#e6a8ff', '#a04aff'])
    else if (kind === 'scissors') { const s = STEEL; for (const d of [-1, 1]) { L(4, d * 1, 9, d * -1, 2, s); Q([[8, 0], [10, d * 5], [27, d * (hot ? 7 : 4)], [12, d * 1]], s); E(0, d * 4, 3.2, R('#d2404a')); E(0, d * 4, 1.2, one(0, 0, 0).map(() => 0x3a1430)) } G(9, 0, '#ffe27a') }
    if (g.oy) for (let i = (g.oy + g.dy) * g.w; i < g.t.length; i++) g.t[i] = g.te[i] = -1 // niet door de vloer
    return g.cut()
  }
  // zwaaistreep: maan van licht, dik bij het wapen en dun bij het begin; schrijft direct in kleur en gloed
  function smear(g, cx, cy, r, a0, a1, cs, thick, thin) {
    const n = Math.ceil(abs(a1 - a0) * r * 1.6)
    for (let i = 0; i <= n; i++) { const u = i / n, a = a0 + (a1 - a0) * u, w = thick * Math.pow(u, .8); if (w < .7) continue
      for (let d = 0; d <= w; d += .6) { if (thin && d > w * .45) break; const Y = cy - sin(a) * (r - d); if (Y > -1) continue; const q = g.i(cx + cos(a) * (r - d), Y); if (q >= 0) { const v = C(cs[d < w * .3 ? 0 : d < w * .62 ? 1 : 2]); g.c[q] = v; g.e[q] = mix(v, 0, .5) } } }
  }

  const SK = { a: RS('#f2b48a'), b: RS('#e09a72'), c: RS('#c9825c'), d: RS('#8d5a45'), e: RS('#ffc9a3'), pale: RS('#dfe3f2') }
  // ---------- de veertien helden ----------
  const T = {}
  T.peasant = { wp: 'fork', sk: SK.a,
    s: 4, bounce: 1, hat: '#e3b34c', bg: '#6d8f4e',
    arm(p) { p.v = [p.tx + 7, p.ty + 4 + (p.f % 3 ? 0 : 1)] },
    draw(g, p) {
      const top = R('#e8d3a4'), ov = R('#4e78b8'), bt = R('#7b4d30'), sk = SK.a, hr = R('#b9662c')
      if (p.hold) { const x = round(p.v[0]) + 1, y = p.bob * -1; g.ln(x - 1, y - 1, x + 1, y - 21, 1, R('#a8713c')); const s = R('#c3cbdc'); g.row(x - 1, y - 22, 5, s[2]).px(x - 1, y - 22, s[3]); for (const k of [-1, 1, 3]) g.col(x + k, y - 27, 5, s[k < 0 ? 4 : k > 2 ? 2 : 3]); g.cut() }
      arm(g, p, 1, top, sk); legs(g, p, ov, bt, 3)
      torso(g, p, top, 4, 4)
      const b = [p.tx - 3, p.ty + 3]; g.poly([[p.tx - 2, p.ty + 2], [p.tx + 3, p.ty + 2], [p.hipx + 4, p.hipy], [p.hipx - 4, p.hipy]], ov); if (!p.back) g.px(p.tx - 2, p.ty, ov[2]).px(p.tx - 2, p.ty + 1, ov[2]).px(p.tx + 3, p.ty + 1, ov[1]).px(p.tx + 3, p.ty, ov[1]).px(p.tx - 2, p.ty + 2, '#ffd65a').px(p.tx + 3, p.ty + 2, '#ffd65a').row(p.hipx, p.hipy - 2, 2, '#e0785a').row(p.hipx, p.hipy - 1, 2, '#b9523f'); g.cut(0, .3)
      head(g, p, sk, hr); face(g, p, sk, { nose: 2, under: () => p.back || (g.px(p.hx - 1, p.hy + 3, '#e8826a').px(p.hx, p.hy + 3, '#e8826a')) })
      if (!p.back && !p.angry && p.free) g.ln(p.hx + 4, p.hy + 4, p.hx + 8, p.hy + 3, 1, R('#e8c65a')).cut(0, 0) // strootje
      arm(g, p, 0, top, sk, 3)
    } }
  T.thief = { wp: 'dagger', sk: SK.e, ca: .5,
    s: 5, lean: 3, hip: 5, th: 6, lift: 3, hat: '#3b3350', bg: '#4c3d6e',
    arm(p) { if (p.anim === 'walk' || p.anim === 'idle') { const w = p.f % 3 ? 0 : 1; p.n = [p.tx + 4, p.ty + 4 + w]; p.v = [p.tx + 8, p.ty + 3 - w] } },
    draw(g, p) {
      const w = R('#ece6ee'), k = R('#5a4688'), sk = SK.e, bt = R('#4a4274'), gl = R('#8d70c4')
      arm(g, p, 1, k, gl); legs(g, p, R('#6a5a9c'), bt, 2)
      torso(g, p, w, 4, 3); for (let j = 0; j < 7; j += 2) for (let x = -5; x <= 5; x++) { const i = g.i(p.tx + x, p.ty + j); if (i >= 0 && g.t[i] >= 0) g.t[i] = k[x < -1 ? 2 : 1] } g.cut()
      if (!p.back) g.poly([[p.tx - 2, p.ty - 1], [p.tx + 4, p.ty - 1], [p.tx + 1, p.ty + 2]], R('#d9455f')).cut()
      const fl = p.run ? 1 : 0; if (!p.back) g.ln(p.tx - 3, p.ty, p.tx - 7, p.ty + (p.f % 2) - fl, 2, R('#d9455f')).cut()
      head(g, p, sk, R('#54391f'))
      face(g, p, sk, { nose: 1, brow: '#1a1230', under: () => g.row(p.hx - 5, p.hy, 11, k[1]).row(p.hx - 5, p.hy + 1, 11, k[0]).row(p.hx - 1, p.hy - 1, 6, k[1]) })
      if (p.hold) { const h = p.v; g.ln(h[0] + 2, h[1], h[0] + 6, h[1] - 3, 1, R('#dfe9f7')).px(h[0] + 6, h[1] - 3, '#ffffff').cut() }
      arm(g, p, 0, w, gl); if (p.free) g.px((p.sn[0] + p.n[0]) / 2, (p.sn[1] + p.n[1]) / 2, k[2]).cut(0, 0)
    } }
  T.knight = { wp: 'sword', sk: SK.a, ca: 1.2,
    s: 3, th: 8, aw: 5, fw: 2, hat: '#aab6cc', bg: '#3f5f96',
    arm(p) { p.v = [p.tx + 8, p.ty + 5]; p.n = [p.tx + 1, p.ty + 6] },
    draw(g, p) {
      const st = R('#a9b8d2'), bl = R('#3f6fd1'), sk = SK.a, d = R('#6f7f9e')
      if (p.hold) { const x = p.v[0], y = p.v[1]; g.ln(x + 1, y - 2, x + 4, y - 15, 2, R('#dbe6f5')).px(x + 5, y - 17, '#fff').ln(x - 1, y - 2, x + 3, y - 1, 1, R('#ffc94a')).cut() }
      arm(g, p, 1, d, st, 3); legs(g, p, d, st, 3, { sp: 2 })
      torso(g, p, st, 6, 4); g.poly([[p.tx - 2, p.ty], [p.tx + 3, p.ty], [p.hipx + 3, p.hipy + 2], [p.hipx - 3, p.hipy + 2]], bl); if (!p.back) g.row(p.tx, p.ty + 3, 3, '#ffd65a').col(p.tx + 1, p.ty + 2, 4, '#ffd65a'); g.row(p.hipx - 4, p.hipy - 1, 9, '#6b4326').cut(0, .35)
      head(g, p, sk, R('#7c4a2a'))
      face(g, p, sk, { nose: 1, nomouth: 1, brows: '#7c4a2a' }); if (!p.back) { const m = R('#a9632e'); g.row(p.hx + 1, p.hy + 3, 6, m[2]).row(p.hx, p.hy + 4, 2, m[1]).px(p.hx - 1, p.hy + 3, m[3]).px(p.hx + 6, p.hy + 4, m[1]).px(p.hx + 7, p.hy + 3, m[2]).row(p.hx + 1, p.hy + 3, 2, m[3]).cut(0, 0) }
      g.el(p.tx - 5, p.ty + 1, 3, 2.6, st).cut(); g.el(p.tx + 6, p.ty + 1, 2.4, 2.3, st).cut(.1)
      arm(g, p, 0, d, st, 3)
      if (p.hold) { const x = p.tx - 1, y = p.ty + 3; g.map(x, y, ['LLLLLLS', 'LbbBbbS', 'LbBYBbS', 'LbYYYbS', 'LbBYBbS', 'SbBYbbS', '.SbbbS.', '..SSS..'], { L: st[4], S: st[1], b: bl[2], B: bl[3], Y: '#ffd65a' }).cut() }
    } }
  T.knightbare = { wp: 'sword', sk: SK.a, ca: 1.2, // magneet heeft het pantser gepakt: hansop met hartjes
    s: 4, th: 8, aw: 4, hat: '#aab6cc', bg: '#3f5f96',
    draw(g, p) {
      const w = R('#f3e4d8'), sk = SK.a, m = R('#a9632e'), ht = '#ff5a7a'
      arm(g, p, 1, w, sk, 2); legs(g, p, w, sk, 3, { sp: 1.5 }); torso(g, p, w, 4, 4)
      for (const [a, b] of [[-2, 2], [2, 4], [-1, 7]]) g.px(p.tx + a, p.ty + b, ht).px(p.tx + a + 1, p.ty + b, ht).px(p.tx + a, p.ty + b + 1, '#d93a5e'); g.cut()
      head(g, p, sk, R('#7c4a2a')); face(g, p, sk, { nose: 1, nomouth: 1, brows: '#7c4a2a', face: p.face === 'normal' ? 'wow' : p.face, under: () => g.row(p.hx - 1, p.hy + 3, 2, '#ff7a6a') }); if (!p.back) g.row(p.hx + 1, p.hy + 3, 6, m[2]).row(p.hx, p.hy + 4, 2, m[1]).px(p.hx + 6, p.hy + 4, m[1]).row(p.hx + 1, p.hy + 3, 2, m[3]).cut(0, 0)
      arm(g, p, 0, w, sk, 2)
    } }
  T.mage = { wp: 'staff', sk: SK.e, tr: ['#ffffff', '#8ef0ff', '#4a8af0'],
    s: 3, robe: 1, th: 8, hat: '#5b49c9', bg: '#3c3488', orb: 1,
    arm(p) { p.v = [p.tx + 8, p.ty + 3 + (p.f % 3 ? 0 : 1)]; p.n = [p.tx + 1, p.ty + 5] },
    draw(g, p) {
      const r = R('#5a4fd6'), sk = SK.e, wh = R('#e8e6f6'), w = R('#96643c')
      if (p.hold) { const x = p.v[0] + 1, y = p.v[1]; g.ln(x, -1, x, y - 10, 1, w).px(x - 1, y - 11, w[2]).px(x + 2, y - 12, w[2]).px(x + 1, y - 10, w[1]).px(x - 2, y - 12, w[3]).cut(); for (const [a, b, c] of [[0, -13, '#e6fbff'], [1, -13, '#8ef0ff'], [-1, -13, '#b9f6ff'], [0, -14, '#c9f8ff'], [0, -12, '#5fd0ff'], [1, -14, '#8ef0ff'], [1, -12, '#4ab4f5'], [-1, -12, '#5fd0ff'], [-1, -14, '#e6fbff'], [0, -15, '#8ef0ff'], [2, -13, '#4ab4f5'], [-2, -13, '#8ef0ff']]) g.glow(x + a, y + b, c); g.cut(0, 0) }
      arm(g, p, 1, r, sk, 3)
      robe(g, p, r, R('#8c5a34'), 4, 5, R('#ffc94a')); if (!p.back) g.px(p.hipx - 3, p.hipy + 3, '#ffe27a').px(p.hipx + 3, p.hipy + 1, '#ffe27a').px(p.hipx - 1, p.hipy + 1, '#ffe27a'); g.cut()
      head(g, p, sk, wh)
      const s = p.sw > 0 ? 1 : p.sw < 0 ? -1 : 0
      if (!p.back) g.poly([[p.hx - 2, p.hy + 3], [p.hx + 5, p.hy + 3], [p.hx + 5, p.hy + 6], [p.hx + 2 - s, p.hy + 13], [p.hx, p.hy + 9]], wh).ln(p.hx + 2, p.hy + 5, p.hx + 2, p.hy + 9, 1, [0, 0, wh[1]]).cut(0, .35)
      face(g, p, sk, { nose: 2, nomouth: !p.run, brows: wh[4], brow: wh[1] }); if (!p.back) g.row(p.hx + 1, p.hy + 3, 5, wh[4]).px(p.hx, p.hy + 4, wh[3]).cut(0, 0)
      arm(g, p, 0, r, sk, 3, { cuff: '#ffc94a' })
    } }
  T.bard = { wp: 'lute', keep: 1, sk: SK.e,
    s: 4, bounce: 1, lift: 3.4, hat: '#d24fa0', bg: '#a8417c',
    arm(p) { p.n = [p.tx + 2 + (p.f % 2), p.ty + 5]; p.v = [p.tx + 9, p.ty + 1] },
    draw(g, p) {
      const m = R('#e0529f'), t = R('#2fb7ad'), sk = SK.e, h = R('#f3cf58')
      cape(g, p, R('#7a3fa8'), 9, 4); g.cut(.12)
      arm(g, p, 1, t, sk, 2, { puff: 1 }); legs(g, p, t, R('#8a3c78'), 2)
      torso(g, p, m, 4, 3, { belt: R('#f0c24a') }); g.poly([[p.hipx - 4, p.hipy], [p.hipx + 4, p.hipy], [p.hipx + 3, p.hipy + 2], [p.hipx - 3, p.hipy + 2]], m); if (!p.back) g.col(p.tx + 1, p.ty + 1, 4, '#ffd3ec'); g.cut()
      g.row(p.tx - 3, p.ty - 1, 7, '#fff4dc').row(p.tx - 4, p.ty, 9, '#dccbd8').cut()
      head(g, p, sk, h, { hb: 5 }); if (!p.back) g.el(p.hx - 4, p.hy + 4, 2.5, 2.3, h).cut(0, 0)
      face(g, p, sk, { nose: 1, sing: p.anim === 'walk' && p.f % 3 !== 0 && !p.angry, closed: p.anim === 'walk' && p.f % 3 !== 0, under: () => g.px(p.hx, p.hy + 3, '#f58f8f') })
      if (p.free) { const w = R('#d98a3d'), x = p.tx + 1, y = p.ty + 6; g.ln(x + 3, y - 1, x + 9, y - 6, 1, R('#7b4a28')).ln(x + 4, y - 1, x + 9, y - 5, 1, R('#7b4a28')).px(x + 10, y - 7, '#f5d98f').px(x + 10, y - 5, '#f5d98f').el(x, y, 4, 3.4, w).px(x + 1, y, '#40203a').px(x + 1, y - 1, '#40203a').px(x, y, '#40203a').ln(x - 2, y + 1, x + 4, y - 3, 1, R('#ffe9b0')).cut() }
      arm(g, p, 0, m, sk, 2, { puff: 1 })
    } }
  T.priest = { wp: 'mace', sk: SK.b, tr: ['#fffbe0', '#ffd34d', '#e09a2a'],
    s: 3, robe: 1, th: 8, hat: '#f2ead0', bg: '#c39a4a', aw: 4,
    arm(p) { p.v = [p.tx + 8, p.ty + 4]; p.n = [p.tx + 3, p.ty + 5] },
    draw(g, p) {
      const r = R('#f0e9da'), go = R('#ffc94a'), sk = SK.b, h = R('#8b6a4c')
      if (p.hold) { const x = p.v[0] + 2, y = p.v[1]; g.ln(x, -1, x, y - 9, 1, go).cut(); for (let k = 0; k < 8; k++) g.glow(x + round(cos(k * PI / 4) * 3), y - 13 + round(sin(k * PI / 4) * 3), k % 2 ? '#ffd34d' : '#fff0a8'); g.glow(x, y - 13, '#fffbe0').glow(x + 1, y - 13, '#ffe27a').glow(x - 1, y - 13, '#ffe27a').glow(x, y - 14, '#ffe27a').glow(x, y - 12, '#ffe27a').cut(0, 0) }
      arm(g, p, 1, r, sk, 3)
      robe(g, p, r, R('#8c5a34'), 5, 6, go); g.el(p.hipx + 1, p.hipy - 1, 6, 4.6, r).cut()
      if (!p.back) g.ln(p.tx, p.ty, p.hipx + 1, -4, 2, R('#c23b4e')).ln(p.tx + 4, p.ty, p.hipx + 5, -4, 2, R('#c23b4e')).px(p.hipx + 1, -5, '#ffd65a').px(p.hipx + 5, -5, '#ffd65a').row(p.hipx - 5, p.hipy + 1, 12, go[1]).row(p.hipx - 5, p.hipy + 1, 5, go[2]).cut(0, .25)
      g.el(p.hx + 1, p.hy + 5, 4.5, 2, sk).cut()
      head(g, p, sk, h, { tonsure: 1 }); face(g, p, sk, { nose: 2, closed: 1, under: () => g.row(p.hx - 1, p.hy + 3, 2, '#e4705c') })
      if (p.hold) { const x = p.n[0], y = p.n[1]; g.map(x - 2, y - 3, ['rrrrrr', 'rRgRrw', 'rgggrw', 'rRgRrw', 'rrrrrw'], { r: '#a32f45', R: '#c94a5a', g: '#ffd65a', w: '#fff4dc' }).cut() }
      arm(g, p, 0, r, sk, 3, { cuff: '#ffc94a' })
    } }
  T.dwarf = { wp: 'hammer', sk: SK.b,
    s: 3.5, hip: 5, th: 6, aw: 6, hdy: 1, sp: 2, hat: '#c78a3a', bg: '#9a5a30', al: 5,
    arm(p) { p.v = [p.tx + 9, p.ty + 4]; p.n = [p.tx - 6 - p.sw, p.ty + 6] },
    draw(g, p) {
      const r = R('#a33b44'), sk = SK.b, b = R('#f0863a'), br = R('#7a4c2e'), st = R('#b6c2d6')
      if (p.hold) weapon(g, 'hammer', p.v[0] + 1, p.v[1], 1.5, .8)
      arm(g, p, 1, r, sk, 3, { big: 1 }); legs(g, p, br, R('#5c3a2c'), 3, { sp: 3, big: 1 })
      torso(g, p, r, 7, 6); g.row(p.hipx - 6, p.hipy - 1, 13, br[1]).row(p.hipx + 1, p.hipy - 2, 4, '#ffd65a').row(p.hipx + 1, p.hipy, 4, '#c98a2c').cut()
      head(g, p, sk, b, { rx: 5.8, ry: 4.6 })
      if (!p.back) { const s = p.moving ? [0, 1, 0, 0, -1, 0][p.f] : 0; g.poly([[p.hx - 5, p.hy + 1], [p.hx + 6, p.hy + 2], [p.hx + 7, p.hy + 5], [p.hx + 5 + s, p.hy + 9], [p.hx + 1 + s, p.hy + 11], [p.hx - 3 + s, p.hy + 9], [p.hx - 6, p.hy + 5]], b); for (const k of [-3, 0, 3]) g.ln(p.hx + k, p.hy + 4, p.hx + k * .7 + 1 + s, p.hy + 8, 1, [0, 0, b[1]]); g.px(p.hx - 4, p.hy + 4, b[4]).px(p.hx - 1, p.hy + 6, b[3]).row(p.hx - 3 + s, p.hy + 8, 2, '#ffd65a').row(p.hx + 4 + s, p.hy + 8, 2, '#ffd65a').cut(0, .3) }
      face(g, p, sk, { nose: 2, nomouth: !p.run, brows: b[1], brow: b[0] }); if (!p.back) g.row(p.hx, p.hy + 3, 7, b[3]).px(p.hx - 1, p.hy + 4, b[3]).px(p.hx + 7, p.hy + 4, b[2]).cut(0, 0)
      arm(g, p, 0, r, sk, 3, { big: 1, cuff: br[2] })
    } }
  T.ranger = { wp: 'bow', sk: SK.a, ca: 0,
    s: 5, hip: 8, th: 7, lean: 1, hat: '#4d9a4a', bg: '#2f6e4a',
    arm(p) { p.v = [p.tx + 8, p.ty + 3]; p.n = [p.sn[0] - p.sw * .7, p.ty + 6] },
    draw(g, p) {
      const r = R('#58a94e'), cl = R('#2f7a55'), le = R('#96643c'), sk = SK.a, h = R('#d8582e')
      if (!p.back) { const x = p.tx - 5, y = p.ty; g.ln(x + 3, y + 6, x - 1, y - 2, 3, le).px(x - 2, y - 5, '#ff6a5a').px(x - 3, y - 4, '#ff6a5a').px(x, y - 6, '#fff4dc').px(x - 1, y - 5, '#fff4dc').px(x - 2, y - 3, '#d9b98a').px(x - 1, y - 4, '#d9b98a').cut() }
      cape(g, p, cl, 12, 5); g.cut(.05)
      arm(g, p, 1, r, le, 2); legs(g, p, R('#7a5a3c'), R('#4c6a3c'), 2)
      torso(g, p, r, 4, 3, { belt: le }); g.poly([[p.hipx - 4, p.hipy], [p.hipx + 4, p.hipy], [p.hipx + 4, p.hipy + 2], [p.hipx - 4, p.hipy + 2]], r); if (!p.back) g.ln(p.tx - 3, p.ty + 1, p.tx + 3, p.ty + 5, 1, le); g.cut()
      if (p.back) { cape(g, p, cl, 12); g.cut() } else g.poly([[p.tx - 4, p.ty - 1], [p.tx + 4, p.ty - 1], [p.tx + 1, p.ty + 2], [p.tx - 5, p.ty + 2]], cl).px(p.tx + 2, p.ty + 1, '#ffd65a').cut()
      head(g, p, sk, h); if (!p.back) { const s = p.moving ? p.f % 2 : 0; g.ln(p.hx - 5, p.hy + 2, p.hx - 6 - (p.run ? 3 : 0), p.hy + 8 - s - (p.run ? 4 : 0), 3, h).px(p.hx - 6 - (p.run ? 3 : 0), p.hy + 9 - s - (p.run ? 4 : 0), '#58a94e').cut() }
      face(g, p, sk, { nose: 1, brows: h[1], under: () => g.px(p.hx, p.hy + 3, '#d98a62').px(p.hx + 4, p.hy + 3, '#d98a62') })
      if (p.hold) { const x = p.v[0] + 1, y = p.v[1] + 1, w = R('#c98d4e'); for (let k = -8; k <= 8; k++) { const o = round(3 * cos(k / 8 * PI / 2)); g.px(x + o, y + k, w[k < -2 ? 3 : k > 4 ? 1 : 2]).px(x + o - 1, y + k, abs(k) < 7 ? w[1] : w[2]) } for (let k = -7; k <= 7; k++) g.px(x - 1, y + k, '#efe9da'); g.cut(0, .2) }
      arm(g, p, 0, r, le, 2)
    } }
  T.barbarian = { wp: 'axe', sk: SK.b, wk: 1.15,
    s: 4.5, hip: 8, th: 9, aw: 7, al: 8, hx: 2, hdy: 1, lean: 1, sp: 2, hat: '#8a5a3a', bg: '#a8443a',
    arm(p) { p.v = [p.tx + 11, p.ty + 7]; p.n = [p.tx - 9 - p.sw, p.ty + 9] },
    draw(g, p) {
      const sk = RS('#d98d62'), fu = R('#8a5c3e'), h = R('#c23a2c'), st = R('#c3cbdc')
      if (p.hold) { const x = p.v[0] + 1, y = p.v[1]; g.ln(x, y + 7, x, y - 15, 2, R('#8a5a34')).cut(); g.map(x - 6, y - 17, ['.LL......LL..', 'LMML.LL.LMMD.', 'LMMMMDDMMMMD.', 'LMMMMDDMMMMD.', 'LMMMMDDMMMMD.', 'LMMD.DD.MMMD.', '.DD......DD..'], { L: st[4], M: st[2], D: st[1] }).cut() }
      arm(g, p, 1, sk, sk, 4, { big: 1 }); legs(g, p, sk, fu, 3, { sp: 3 })
      g.poly([[p.tx - 7, p.ty], [p.tx + 6, p.ty], [p.tx + 8, p.ty + 3], [p.tx + 6, p.ty + 6], [p.hipx + 4, p.hipy], [p.hipx - 4, p.hipy], [p.tx - 7, p.ty + 6], [p.tx - 9, p.ty + 3]], sk)
      if (!p.back) { g.row(p.tx - 3, p.ty + 5, 4, sk[1]).row(p.tx + 2, p.ty + 5, 4, sk[1]).col(p.tx + 1, p.ty + 2, 6, sk[1]).px(p.tx - 1, p.ty + 7, sk[1]).px(p.tx + 3, p.ty + 7, sk[1]).ln(p.tx - 7, p.ty + 1, p.tx + 4, p.ty + 8, 2, R('#6b4326')).px(p.tx - 1, p.ty + 4, '#ffd65a') } g.cut()
      const a = p.sw > 0 ? 1 : 0; g.poly([[p.hipx - 5, p.hipy - 2], [p.hipx + 5, p.hipy - 2], [p.hipx + 6, p.hipy + 1], [p.hipx - 6, p.hipy + 1]], fu); for (let k = -5; k <= 5; k += 2) g.px(p.hipx + k + a, p.hipy + 2, fu[1]); g.row(p.hipx - 5, p.hipy - 2, 11, '#e0b96a').cut()
      head(g, p, sk, h, { rx: 4.8, ry: 4.6 }); if (!p.back) g.ln(p.hx - 4, p.hy, p.hx - 6 - (p.run ? 2 : 0), p.hy + 7, 3, h).cut()
      if (!p.back) g.poly([[p.hx - 1, p.hy + 3], [p.hx + 5, p.hy + 3], [p.hx + 4, p.hy + 6], [p.hx, p.hy + 6]], h).cut(0, 0)
      face(g, p, sk, { nose: 1, face: p.face === 'normal' ? 'normal' : p.face, brows: h[1], nomouth: !p.run, under: () => g.row(p.hx - 1, p.hy + 2, 6, '#3f7fd1') }); if (!p.back && !p.run) g.row(p.hx + 1, p.hy + 4, 4, '#fff4dc').cut(0, 0)
      g.el(p.tx - 7, p.ty + 2, 3.8, 3, fu).px(p.tx - 9, p.ty + 5, fu[1]).px(p.tx - 7, p.ty + 5, fu[2]).px(p.tx - 5, p.ty + 5, fu[1]).cut()
      arm(g, p, 0, sk, sk, 4, { big: 1, cuff: '#6b4326' }); g.el(p.tx - 7, p.ty + 1, 3.6, 2.4, fu).cut()
    } }
  T.ghost = { wp: 'ball', keep: 1,
    s: 4, hip: 7, th: 7, hat: '#9fe8f2', bg: '#2f7f94', ghost: 1,
    draw(g, p) {
      const r = R('#a9ecf5'), q = p.q * TAU, k = p.moving || p.anim === 'idle' ? q : p.f, b = p.bob, x = p.hx, y = p.hy, up = p.anim === 'panic' || p.anim === 'climb'
      const tail = i => round(sin(k + i * .7) * (i > 3 ? 2 : 1)), fl = p.run ? 1.6 : 1
      for (let j = 0; j <= 17; j++) { const w = j < 8 ? 6 : 6.4 - (j - 8) * .55, cx = x - max(0, j - 7) * .55 * fl + tail(j / 3); for (let i = -round(w); i <= round(w); i++) { const u = i / w; g.px(cx + i, y + j, r[u < -.6 ? 4 : u < -.1 ? 3 : u > .7 ? 1 : 2]) } }
      g.el(x, y, 6.2, 6, r); for (const i of [-3, 1, 4]) g.col(x + i - 1, y + 9, 4, r[1]); g.cut()
      const hy = up ? y - 4 - p.f % 2 : y + 6 + (p.f % 2)
      if (p.anim === 'carry' || p.anim === 'haul') g.el(x - 5, y + 5, 2.4, 2, r).cut(); else g.el(x + 8, hy, 2.6, 2, r).cut().el(x - 6, hy + 1, 2.6, 2, r).cut()
      if (!p.back) {
        const F = p.face, d = 0x0b1c3e
        for (const e of [x, x + 4]) { if (F === 'angry') { g.col(e, y, 3, d).px(e + 1, y + 1, d).px(e + 1, y + 2, d); g.glow(e + (e === x ? 0 : 1), y + 1, '#ff5a6a').px(e + (e === x ? 1 : 0), y, d) } else if (F === 'stun') g.px(e, y, d).px(e + 1, y + 1, d).px(e + 1, y, d); else { g.col(e, y - 1, F === 'panic' ? 4 : 3, d).col(e + 1, y - 1, F === 'panic' ? 4 : 3, d); g.glow(e, y - 1, '#f4ffff') } }
        if (F === 'angry') g.row(x + 1, y + 5, 4, d); else g.row(x + 2, y + 4, 2, d).row(x + 2, y + 5, 2, d), F !== 'normal' && g.row(x + 1, y + 6, 4, d); g.px(x - 1, y + 3, '#f5b9dc').px(x + 6, y + 3, '#f5b9dc').cut(0, 0)
        if (p.angry) g.px(x - 3, y + 1, 0xd84a4a).px(x - 4, y, 0xffffff).px(x - 2, y + 2, 0xffffff).px(x - 4, y + 2, 0xffffff).px(x - 2, y, 0xffffff).cut(0, 0)
      }
      if (p.free) { const a = R('#6f86a8'); for (let i = 0; i < 4; i++) g.px(x - 8 - i, hy + 3 + i, a[i % 2 ? 3 : 1]); g.el(x - 12, hy + 8, 2.6, 2.6, a).cut() } // bal aan ketting
    } }
  T.pirate = { wp: 'sabre', sk: SK.c, ca: 1.1,
    s: 4, aw: 4, hat: '#3a3358', bg: '#2c5a86',
    arm(p) { p.v = [p.tx + 8, p.ty + 4]; },
    draw(g, p) {
      const r = R('#3556a0'), rd = R('#d2404a'), go = '#ffd65a', sk = SK.c, b = R('#4a3040')
      if (p.hold) { const x = p.v[0] + 1, y = p.v[1], s = R('#dbe6f5'); g.ln(x + 1, y - 2, x + 5, y - 7, 2, s).ln(x + 5, y - 7, x + 6, y - 13, 2, s).px(x + 6, y - 14, '#fff').row(x - 1, y - 1, 4, go).px(x + 2, y, go).cut() }
      arm(g, p, 1, r, sk, 3, { cuff: go }); legs(g, p, R('#e8dcc0'), R('#3a2c40'), 3, { peg: 1, sp: 1.5 })
      torso(g, p, rd, 4, 3)
      if (!p.back) g.row(p.tx - 1, p.ty + 2, 5, '#f4ead4').row(p.tx - 1, p.ty + 4, 5, '#f4ead4'); g.cut()
      const s = p.sw > 0 ? 1 : p.sw < 0 ? -1 : 0
      if (p.back) g.poly([[p.tx - 5, p.ty], [p.tx + 5, p.ty], [p.hipx + 5, p.hipy + 4], [p.hipx - 5, p.hipy + 4]], r); else { g.poly([[p.tx - 5, p.ty], [p.tx, p.ty], [p.tx - 1, p.hipy - 1], [p.hipx - 1 - s, p.hipy + 4], [p.hipx - 7 - s, p.hipy + 4], [p.tx - 5, p.ty + 3]], r).poly([[p.tx + 4, p.ty], [p.tx + 5, p.ty], [p.hipx + 6 - s, p.hipy + 3], [p.hipx + 4 - s, p.hipy + 3]], r); g.col(p.tx - 1, p.ty + 1, 6, go).row(p.hipx - 7 - s, p.hipy + 4, 6, go) } g.cut()
      if (!p.back) g.row(p.hipx - 1, p.hipy - 1, 6, '#6b4326').row(p.hipx + 2, p.hipy - 1, 2, go).cut(0, 0)
      head(g, p, sk, b, { hb: 5 })
      if (!p.back) g.poly([[p.hx - 3, p.hy + 2], [p.hx + 5, p.hy + 3], [p.hx + 6, p.hy + 5], [p.hx + 3, p.hy + 8], [p.hx - 2, p.hy + 6]], b).px(p.hx + 5, p.hy + 7, b[2]).cut(0, 0)
      face(g, p, sk, { nose: 2, nomouth: !p.run, brow: '#1e1428' }); if (!p.back) { g.row(p.hx - 5, p.hy - 1, 11, '#251a30').map(p.hx + 3, p.hy, ['kkk', 'kkk', '.k.'], { k: '#251a30' }); if (!p.run) g.row(p.hx + 2, p.hy + 4, 3, '#fff4dc').px(p.hx + 3, p.hy + 4, go); g.px(p.hx - 3, p.hy + 3, go).cut(0, 0) }
      arm(g, p, 0, r, R('#c3cbdc'), 3, { cuff: go }); if (p.free) { const x = round(p.n[0]), y = round(p.n[1]); g.px(x, y + 2, '#c3cbdc').px(x + 1, y + 3, '#c3cbdc').px(x + 2, y + 3, '#8fa0bd').px(x + 3, y + 2, '#8fa0bd').cut() }
      if (!p.back && p.free) { const x = p.tx - 9, y = p.ty - 7 + (p.f % 3 ? 0 : 1); g.map(x, y, ['.gGg..', 'ggwkyy', 'ggggy.', 'rgGgg.', 'brgGg.', 'b.rgg.', 'b..o..'], { g: '#3fb552', G: '#7fe06a', w: '#fff', k: '#1a1230', y: '#ffc23d', r: '#e0463e', b: '#3a7ae0', o: '#d99a2a' }).cut() }
    } }
  T.alchemist = { wp: 'flask', sk: SK.e, ca: 1.3,
    s: 3, lean: 2, hat: '#7a9a3a', bg: '#7d8a2e', aw: 3,
    arm(p) { p.v = [p.tx + 8, p.ty + 2 + (p.f % 3 ? 0 : 1)]; p.n = [p.tx + 1 - p.sw, p.ty + 6] },
    draw(g, p) {
      const co = R('#f0dfa0'), gl = R('#3f8f78'), br = R('#8a5a3a'), sk = SK.e, h = R('#dfe3f2')
      const flask = (x, y, big) => { const L = big ? ['..ccc..', '..gwg..', '.gwg.g.', 'gwAAAAg', 'gAABAAg', 'gABAACg', '.gCCCg.'] : ['.cc.', '.gg.', 'gwAg', 'gABg', '.gg.']; g.map(x, y, L, { c: '#a8713c', g: '#bfe8ea', w: '#ffffff', A: ['#8dff4d'], B: ['#e4ffa0'], C: ['#3fce4a'] }) }
      if (p.anim !== 'carry' && p.anim !== 'haul') { const x = p.tx - 11, y = p.ty; if (p.back) g.poly([[-4, y], [4, y], [4, y + 6], [-4, y + 6]], br).cut(); else { g.ln(x + 2, y - 3, x + 4, y - 5, 1, R('#d9a24a')).ln(x + 4, y - 5, x + 7, y - 2, 1, R('#d9a24a')); flask(x, y - 2, 1); g.row(x, y + 5, 7, br[2]).row(x, y + 6, 7, br[1]).cut() } }
      arm(g, p, 1, co, gl, 2, { cuff: gl[3] }); legs(g, p, R('#5e6a4a'), br, 2)
      torso(g, p, co, 4, 4); const s = p.sw > 0 ? 1 : 0; g.poly([[p.hipx - 4, p.hipy - 1], [p.hipx + 4, p.hipy - 1], [p.hipx + 5, p.hipy + 3], [p.hipx - 6 - s, p.hipy + 3]], co); if (!p.back) g.poly([[p.tx, p.ty + 2], [p.tx + 4, p.ty + 2], [p.hipx + 4, p.hipy + 2], [p.hipx - 1, p.hipy + 2]], br).px(p.hipx + 1, p.hipy, '#8dff4d').px(p.hipx + 3, p.hipy - 2, '#e0529f').row(p.tx - 3, p.ty + 3, 9, br[1]); g.cut()
      head(g, p, sk, h, { hb: 4 }); if (!p.back) g.px(p.hx - 6, p.hy, h[3]).px(p.hx - 7, p.hy - 1, h[3]).px(p.hx - 6, p.hy + 2, h[2]).px(p.hx - 7, p.hy + 3, h[1]).cut(0, 0)
      face(g, p, sk, { nose: 2, face: p.face === 'normal' ? 'none' : p.face })
      if (!p.back) { const F = p.face, w = F === 'angry' ? '#ff8a6a' : '#a8f5ff', x = p.hx, y = p.hy; g.row(x - 5, y, 5, '#6b4326').map(x - 1, y - 1, ['ooo.oo', 'oWwoWw', 'owkowk', 'ooo.oo'], { o: '#c98a2c', W: '#ffffff', w, k: '#1f4a5a' }); if (F === 'angry') g.row(x - 1, y - 1, 3, '#4a2412').row(x + 3, y - 1, 2, '#4a2412').px(x + 1, y, '#4a2412').px(x + 3, y, '#4a2412'); g.cut(0, 0) }
      if (p.hold) { flask(p.v[0] - 1, p.v[1] - 5); g.cut() }
      arm(g, p, 0, co, gl, 2, { cuff: gl[3], big: 1 })
    } }
  T.ninja = { wp: 'katana', sk: SK.a, ca: 2.7, near: 1,
    s: 6, lean: 4, hip: 5, th: 6, lift: 3, run: 7, hat: '#2c3560', bg: '#8c2f42',
    arm(p) { if (p.anim === 'walk') { p.n = [p.tx - 8, p.ty + 2 + p.f % 2]; p.v = [p.tx - 6, p.ty + 5 - p.f % 2] } else if (p.anim === 'idle') { p.n = [p.tx + 3, p.ty + 2]; p.v = [p.tx + 5, p.ty + 1] } },
    draw(g, p) {
      const r = R('#41508f'), d = R('#2f3a70'), rd = R('#f04050'), sk = SK.a, w = R('#c9d0e6')
      if (!p.back) { const s = R('#dfe9f7'); g.ln(p.tx - 7, p.ty + 6, p.tx + 0, p.ty - 3, 2, R('#5a3548')).ln(p.tx - 1, p.ty - 3, p.tx - 4, p.ty - 7, 2, R('#c23b4e')).row(p.tx - 3, p.ty - 3, 4, '#ffd65a').cut() }
      arm(g, p, 1, r, w, 2); legs(g, p, r, w, 2)
      torso(g, p, r, 4, 3); if (!p.back) g.ln(p.tx - 2, p.ty, p.tx + 2, p.ty + 4, 1, [0, 0, d[1]]); g.row(p.hipx - 3, p.hipy - 1, 7, rd[2]).row(p.hipx + 1, p.hipy - 1, 3, rd[1]).cut()
      head(g, p, r, r); if (!p.back) { g.row(p.hx - 1, p.hy, 7, sk[3]).row(p.hx - 1, p.hy + 1, 7, sk[2]).cut(0, 0); face(g, p, sk, { nose: 0, nomouth: 1, brow: d[0] }); if (p.angry) g.ln(p.hx - 3, p.hy - 1, p.hx - 1, p.hy + 3, 1, R('#fff4dc')).cut(0, 0) }
      const f = p.f, v = p.moving ? 1 : 0, y = p.ty; g.row(p.tx - 3, y - 1, 7, rd[3]).row(p.tx - 3, y, 7, rd[1]).cut() // sjaal wappert
      if (!p.back) { const o = i => round(sin(p.q * TAU * (v ? 1 : 1) - i * .8) * (v ? 1.6 : 1)); for (let i = 0; i < 12; i++) { const X = p.tx - 4 - i, Y = y - 1 + o(i) + (v ? 0 : round(i * .5)); g.px(X, Y, rd[3]).px(X, Y + 1, i > 9 ? rd[1] : rd[2]); if (i < 8) g.px(X, Y + 2, rd[1]) } g.cut() }
      arm(g, p, 0, r, w, 2)
    } }
  T.tourist = { wp: 'umbrella', keep: 1, sk: SK.a,
    s: 3.5, bounce: 1, aw: 5, th: 7, hip: 7, hat: '#f4e2b0', bg: '#3fa6b8',
    arm(p) { const snap = p.anim === 'idle'; p.v = snap ? [p.hx + 6, p.hy + 4] : [p.tx + 7, p.ty + 4]; p.n = snap ? [p.hx + 2, p.hy + 4] : [p.tx - 5 - p.sw, p.ty + 5] },
    draw(g, p) {
      const r = R('#ff6a4d'), kh = R('#d9c08a'), sk = RS('#ffb08e'), bp = R('#3f9e6a')
      if (!p.back) { if (p.anim !== 'carry' && p.anim !== 'haul') g.poly([[p.tx - 10, p.ty + 1], [p.tx - 4, p.ty], [p.tx - 4, p.hipy], [p.tx - 9, p.hipy]], bp).row(p.tx - 9, p.ty + 4, 4, bp[1]).row(p.tx - 10, p.ty - 2, 6, '#e8a8c8').row(p.tx - 10, p.ty - 1, 6, '#b8749c').px(p.tx - 9, p.ty - 2, '#ffd3e6').cut() }
      arm(g, p, 1, sk, sk, 2); legs(g, p, sk, R('#8a5a3a'), 2, { sock: 1, sp: 2 })
      g.poly([[p.hipx - 5, p.hipy - 1], [p.hipx + 5, p.hipy - 1], [p.hipx + 5, p.hipy + 2], [p.hipx - 5, p.hipy + 2]], kh).cut()
      torso(g, p, r, 5, 5); g.el(p.hipx + 2, p.hipy - 3, 5, 3.6, r); const fl = [[-3, 2], [1, 1], [-1, 5], [4, 5], [-4, 6], [2, 7]]; for (const [a, b] of fl) g.px(p.tx + a, p.ty + b, '#ffe27a').px(p.tx + a + 1, p.ty + b, '#fff4dc').px(p.tx + a, p.ty + b + 1, '#ffd0a8'); g.cut()
      if (p.back) g.poly([[-4, p.ty], [4, p.ty], [4, p.hipy], [-4, p.hipy]], bp).row(-3, p.ty + 4, 7, bp[1]).cut()
      head(g, p, sk, R('#e8c65a')); const F = p.face
      face(g, p, sk, { nose: 2, face: F === 'normal' ? 'none' : F, sing: 0, under: () => g.px(p.hx - 1, p.hy + 3, '#ff6a5a').px(p.hx, p.hy + 3, '#ff6a5a') })
      if (!p.back) { if (F === 'normal') g.map(p.hx - 1, p.hy - 1, ['kkkkkkk', 'kbBkbBk', '.kk.kk.'], { k: '#2a1c3c', b: '#5a4a8a', B: '#ffb04d' }); g.px(p.hx + 5, p.hy + 2, '#ff5a4a').px(p.hx + 6, p.hy + 2, '#e0402f').cut(0, 0) }
      if (!p.back && !p.run) { const snap = p.anim === 'idle' || p.anim === 'jump', x = snap ? p.hx + 3 : p.tx + 1, y = snap ? p.hy + 2 : p.ty + 3; if (!snap) g.ln(p.tx - 3, p.ty, x + 1, y, 1, R('#5a3a34')).ln(p.tx + 4, p.ty, x + 4, y, 1, R('#5a3a34')); g.map(x, y, ['.ss..rr', 'gggggg.', 'ggoOog.', 'ggOwOg.', 'ggoOog.'], { s: '#8f9ab5', r: '#ff5a4a', g: '#4a5070', o: '#8f9ab5', O: '#3f7fd1', w: '#d8f4ff' }).cut(); if (p.anim === 'idle' && p.f === 2) { g.glow(x + 3, y - 1, '#ffffff').glow(x + 2, y - 2, '#fff7c0').glow(x + 4, y - 2, '#fff7c0').glow(x + 3, y - 3, '#ffffff').cut(0, 0) } }
      arm(g, p, 0, r, sk, 3); if (p.free) g.px(p.n[0], p.n[1] - 1, sk[3]).cut(0, 0)
    } }

  // ---------- bazen ----------
  const HATS5 = [['#e0463e', '#ffd65a'], ['#3f8fd1', '#fff4dc'], ['#8a4fc0', '#8dff4d'], ['#3fa66a', '#ffb04d'], ['#f0c24a', '#c23b4e']]
  const tinyHat = (g, x, y, k, st = k % 3) => { const [a, b] = HATS5[((k % 5) + 5) % 5], r = R(a); if (st === 0) g.row(x - 5, y, 11, r[2]).row(x - 5, y, 3, r[3]).poly([[x - 3, y - 5], [x + 3, y - 5], [x + 3, y - 1], [x - 3, y - 1]], r).row(x - 3, y - 1, 7, b); else if (st === 1) g.row(x - 5, y, 11, r[1]).poly([[x - 1, y - 7], [x + 1, y - 7], [x + 4, y - 1], [x - 4, y - 1]], r).row(x - 4, y - 1, 9, b); else g.el(x, y - 1, 4.4, 3.6, r).row(x - 5, y + 1, 11, r[1]).row(x - 4, y, 9, b); g.cut() }
  const B = {}
  B.kingpip = { act(p) { if (/^(wind|swing|throw|charge)$/.test(p.anim)) { p.n[0] += 1; p.n[1] += p.anim === 'throw' && p.f < 2 || p.anim === 'wind' ? -1 : 5; if (p.anim === 'throw' && p.f < 2) p.n[0] -= 6 } }, wp: 'sceptre',
    boss: 1, s: 4, hat: '#ffc94a', bg: '#8c2f5a', hip: 23, th: 6, light: [18, 60, [1, .75, .35], .3], hw: 24,
    draw(g, p) {
      const v = R('#8f3fb8'), go = R('#ffc23d'), rd = R('#c8324a'), sk = SK.e, w = R('#f6f0ea'), y0 = p.anim === 'tired' ? 4 + (p.f % 3 ? 1 : 0) : /^(cower|hide)$/.test(p.anim) ? 5 : -(p.moving ? [0, 1, 1][p.f % 3] : p.anim === 'idle' ? (p.f > 1 ? 1 : 0) : 0), x0 = 0
      const porter = (x, off, far) => { // drager
        const s = 4, a = p.moving ? leg(p.q + off, p.run ? 5.5 : s, 3) : [2, 0], b = p.moving ? leg(p.q + off + .5, p.run ? 5.5 : s, 3) : [-2, 0], r = R(off ? '#3f8f8a' : '#4a78c0'), up = p.anim === 'tired' || p.anim === 'cower' || p.anim === 'hide' ? -4 : p.moving && round(p.q * 6 + off * 6) % 3 ? 1 : 0
        const q = { a: [x + round(a[0]), -round(a[1])], b: [x + round(b[0]), -round(b[1])], hipx: x, hipy: -5 - up, moving: p.moving, back: p.back }
        g.ln(x + 2, -10 - up, x + 3, -14 + y0, 2, r).cut(.3); legs(g, q, R('#e8d3a4'), R('#7b4d30'), 2)
        g.poly([[x - 3, -11 - up], [x + 3, -11 - up], [x + 4, -5 - up], [x - 4, -5 - up]], r).row(x - 4, -6 - up, 9, '#ffc23d').cut()
        const h = { hx: x + 1, hy: -14 - up, back: p.back, face: p.anim === 'charge' ? 'angry' : p.run ? 'panic' : p.anim === 'stun' ? 'stun' : p.anim === 'tired' ? 'tired' : /^(scream|freeze|flinch)$/.test(p.anim) ? 'shock' : 'normal' }
        head(g, h, SK.b, R(off ? '#b9662c' : '#54391f'), { rx: 4.4, ry: 4 }); face(g, h, SK.b, { e1: 0, e2: 2, nose: 0, nomouth: 1 }); if (!p.back) g.px(x + 5, -13 - up, SK.b[3]).px(x + 2, -11 - up, '#7c2b36').px(x + 3, -11 - up, '#7c2b36').cut(0, 0)
        g.poly([[x - 4, -19 - up], [x + 4, -19 - up], [x + 5, -17 - up], [x - 4, -17 - up]], rd).row(x - 4, -16 - up, 9, go[2]).cut()
      }
      const po = R('#a8713c')
      g.ln(-26, -14 + y0, 26, -14 + y0, 2, po).cut(.3)
      porter(-19, 0); porter(18, .5)
      // stoel
      g.poly([[-13, -39 + y0], [-9, -42 + y0], [-3, -40 + y0], [0, -38 + y0], [0, -17 + y0], [-13, -17 + y0]], go).cut(); g.poly([[-11, -37 + y0], [-3, -37 + y0], [-3, -18 + y0], [-11, -18 + y0]], rd); for (const [a, b] of [[-9, -34], [-5, -34], [-7, -31], [-9, -28], [-5, -28]]) g.px(a, b + y0, go[3]); g.cut(0, .3)
      g.el(-13, -42 + y0, 2, 2, go).cut(); g.el(0, -40 + y0, 2, 2, go).cut()
      g.poly([[-13, -18 + y0], [13, -18 + y0], [11, -11 + y0], [-11, -11 + y0]], rd).row(-13, -18 + y0, 27, go[3]).row(-13, -17 + y0, 27, go[1]); for (let k = -10; k <= 10; k += 4) g.col(k, -11 + y0, 2, go[2]).px(k, -9 + y0, go[1]); g.cut()
      // koninkje met veel te grote mantel
      const kx = 1, ky = -30 + y0 + (p.anim === 'stun' ? 1 : 0), hop = p.run && p.anim !== 'charge' ? p.f % 2 : p.anim === 'grab' ? -p.f * 2 : 0
      g.poly([[kx - 5, ky + 4], [kx + 4, ky + 4], [kx + 9, ky + 12], [kx + 12, ky + 14], [kx + 12, ky + 17], [kx - 15, ky + 22], [kx - 15, ky + 16], [kx - 9, ky + 11]], v)
      for (const [a, b] of [[-6, 9], [-9, 14], [-3, 13], [-12, 18]]) g.px(kx + a, ky + b, v[4]); for (let k = 0; k < 27; k++) { const Y = ky + 22 - round(k * 5 / 27); g.px(kx - 15 + k, Y, w[k < 9 ? 4 : 3]).px(kx - 15 + k, Y - 1, k % 5 === 2 ? 0x2a1c3c : w[2]) } g.cut()
      if (!p.back) g.poly([[kx, ky + 5], [kx + 5, ky + 5], [kx + 8, ky + 12], [kx + 2, ky + 13]], R('#5fa8e8')).col(kx + 4, ky + 6, 6, go[3]).row(kx + 6, ky + 13, 4, '#7b4d30').row(kx + 6, ky + 14, 5, '#5a3524').cut()
      g.el(kx, ky + 5, 6.4, 2.6, w).px(kx - 3, ky + 5, 0x2a1c3c).px(kx + 1, ky + 6, 0x2a1c3c).px(kx + 4, ky + 5, 0x2a1c3c).cut()
      const q = { ...p, hx: kx + 1, hy: ky - 1 - hop }; p.hx = q.hx; p.hy = q.hy
      head(g, q, sk, R('#e08a3a'), { rx: 6, ry: 5.4 }); face(g, q, sk, { nose: 2, brows: '#b9602a', under: () => g.row(q.hx - 1, q.hy + 3, 2, '#f07a72') }); if (!p.back) g.row(q.hx + 2, q.hy + 3, 5, '#e08a3a').px(q.hx + 1, q.hy + 2, '#e08a3a').px(q.hx + 7, q.hy + 2, '#b9602a').cut(0, 0)
      if (p.anim === 'wind' || p.anim === 'swing' || p.anim === 'charge' || p.anim === 'throw') { const h = p.n; g.ln(kx + (h[0] > kx ? 4 : -4), ky + 7, h[0], h[1], 3, v).el(h[0], h[1], 1.8, 1.8, sk).cut() }
      else if (p.anim === 'tired') { g.ln(kx + 5, ky + 8, kx + 9, ky + 14, 3, v).el(kx + 9, ky + 15, 1.6, 1.6, sk).cut() }
      else if (p.run || /^(scream|cheer|cast|dance|flinch|freeze|wave)$/.test(p.anim)) { for (const a of [-1, 1]) g.ln(kx + a * 5, ky + 6, kx + a * 10, ky - 3 + (p.f % 2) * a, 3, v).el(kx + a * 10, ky - 5 + (p.f % 2) * a, 1.6, 1.6, sk).cut() }
      else { g.ln(kx + 4, ky + 7, kx + 11, ky + 5, 3, v).cut(); const a = kx + 13, b = ky + 5; g.ln(a, b + 4, a, b - 7, 1, go).cut(); g.el(a, b - 9, 2.2, 2.2, R('#ff5a7a')).glow(a - 1, b - 10, '#ffd0dc').glow(a, b - 9, '#ff7a98').glow(a, b - 10, '#ffa8bc').row(a - 1, b - 6, 3, go[3]).cut(); g.el(a, b, 1.6, 1.6, sk).cut() }
      g.ln(-26, -13 + y0, -13, -13 + y0, 2, po).ln(13, -13 + y0, 27, -13 + y0, 2, po).cut()
      for (const x of [-17, 20]) g.el(x, -13 + y0, 1.6, 1.6, SK.b).cut()
    } }
  B.frostqueen = { wp: 'lance', tr: ['#ffffff', '#a8ecff', '#4a9af0'],
    boss: 1, s: 4, hip: 20, th: 9, hr: 5, robe: 1, hat: '#bff4ff', bg: '#3f78b8', light: [30, 70, [.35, .65, 1], .3], hw: 15,
    draw(g, p) {
      const r = R('#6fb8f0'), ic = R('#c4f1ff'), sk = R('#d8dcf8'), h = R('#f2f4ff'), dk = R('#4a78d0'), x = p.tx, y = p.ty, s = p.moving ? round(sin(p.q * TAU) * 1.4) : 0, hem = -1
      // haar en ijskraag
      const hp = p.back ? 0 : 1
      if (!p.back) g.poly([[p.hx - 6, p.hy - 2], [p.hx, p.hy - 3], [x - 3, y + 6], [x - 7 - s - (p.run ? 4 : 0), y + 16 - (p.run ? 4 : 0)], [x - 10 - s - (p.run ? 4 : 0), y + 14 - (p.run ? 4 : 0)], [p.hx - 8, p.hy + 6]], h).ln(p.hx - 5, p.hy + 4, x - 8 - s, y + 12, 1, [0, 0, h[1]]).cut()
      for (const [a, b] of [[-10, -5], [-7, -10], [7, -8], [10, -3]]) { g.poly([[x + a * .35 - 1, y + 2], [x + a, y + b], [x + a * .35 + 2, y + 2]], ic).glow(x + a, y + b + 1, '#e8fcff') } g.cut()
      // japon
      const l = -13 - s, m = 12 - s
      g.poly([[x - 3, p.hipy - 1], [x + 3, p.hipy - 1], [x + 7, p.hipy + 7], [m, hem], [l - 3, hem], [x - 8, p.hipy + 8]], r)
      g.poly([[x + 1, p.hipy + 1], [x + 3, p.hipy + 5], [7 - s, hem], [-1 - s, hem]], ic)
      for (let k = 0; k < 6; k++) { const a = l - 2 + k * 5; g.poly([[a, hem - 1], [a + 2, hem - 5 - k % 2 * 2], [a + 4, hem - 1]], k % 2 ? ic : dk) }
      g.ln(x - 3, p.hipy + 3, l + 4, hem - 6, 1, [0, 0, dk[2]]).ln(x - 1, p.hipy + 5, -5 - s, hem - 5, 1, [0, 0, r[4]]).ln(x + 5, p.hipy + 6, 9 - s, hem - 6, 1, [0, 0, dk[1]])
      for (const [a, b] of [[-6, 9], [-9, 15], [4, 11], [1, 7], [6, 15], [-4, 14]]) g.glow(x + a - round(s * .5), p.hipy + b, '#ffffff'); g.cut()
      const sl = dk, H1 = p.free ? [x + 11, y + 6] : p.v, N1 = p.free ? [x - 8, y + 7 + (p.f % 2)] : p.n
      g.limb([x + 3, y + 2], [(x + 3 + H1[0]) / 2, (y + 2 + H1[1]) / 2 + 1], H1, 2, sl).el(H1[0], H1[1], 1.3, 1.3, sk).cut(.15)
      g.poly([[x - 4, y], [x + 4, y], [x + 5, y + 3], [x + 3, p.hipy], [x - 3, p.hipy], [x - 5, y + 3]], dk); if (!p.back) g.poly([[x - 1, y + 1], [x + 4, y + 1], [x + 2, y + 6]], sk).glow(x + 2, y + 6, '#bff8ff').ln(x, p.hipy - 1, x + 2, y + 6, 1, [0, 0, ic[3]]); g.cut()
      if (p.free) { const a = H1[0] + 1, b = H1[1]; g.ln(a, hem - 2, a, b - 9, 1, ic).cut(); for (let k = 0; k < 6; k++) for (const q of [1, 2, 3, 4]) if (q !== 2 || k % 1 === 0) g.glow(a + round(cos(k * PI / 3 + PI / 6) * q), b - 14 + round(sin(k * PI / 3 + PI / 6) * q), q > 3 ? '#7fdcff' : '#d8faff'); g.glow(a, b - 14, '#ffffff').cut(0, 0) }
      const q = { ...p }; head(g, q, sk, h, { rx: 5.2, ry: 5, hb: 6 })
      face(g, q, sk, { nose: 1, brow: '#3a3f8a', dark: '#2a58c0', nomouth: p.face === 'normal', under: () => p.back || g.row(q.hx - 1, q.hy - 1, 3, '#3a58a8').row(q.hx + 3, q.hy - 1, 3, '#3a58a8') }); if (!p.back) { if (p.face === 'normal') g.row(q.hx + 2, q.hy + 4, 2, '#4a58c8').px(q.hx + 4, q.hy + 3, '#4a58c8'); g.px(q.hx - 3, q.hy + 3, '#bff8ff').cut(0, 0) }
      g.limb([x - 4, y + 2], [(x - 5 + N1[0]) / 2 - 1, (y + 2 + N1[1]) / 2 + 1], N1, 2, sl).poly([[N1[0] - 2, N1[1] - 2], [N1[0] + 1, N1[1] - 2], [N1[0] - 3, N1[1] + 6]], ic).el(N1[0], N1[1], 1.3, 1.3, sk).cut()
    } }
  B.baronember = { wp: 'flame', tr: ['#fffbd8', '#ffb03a', '#e0381c'],
    boss: 1, s: 5, hip: 11, th: 16, hr: 6, hx: 3, hdy: 2, aw: 10, al: 13, lift: 3, hat: '#d2502a', bg: '#7a2320', light: [26, 80, [1, .45, .15], .24], hw: 17,
    arm(p) { p.v = [p.tx + 16, p.ty + 9 + (p.f % 3 ? 0 : 1)]; p.n = [p.tx - 11 - p.sw, p.ty + 14] },
    draw(g, p) {
      const a = R('#5a4660'), rd = R('#a82c34'), sk = RS('#c95a3c'), go = R('#f0a03a'), x = p.tx, y = p.ty, L = ['#fff2a0', '#ffc23d', '#ff7a1f', '#e0381c']
      const flame = (cx, cy, w, hh, sd) => { for (let i = -w; i <= w; i++) { const t = hh * (1 - abs(i) / (w + 1)) * (.65 + .45 * abs(sin(i * 1.7 + sd * 2.1))); for (let j = 0; j <= t; j++) { const k = j / max(1, t) + abs(i) / w * .35; g.glow(cx + i, cy - j, L[k < .3 ? 0 : k < .6 ? 1 : k < .9 ? 2 : 3]) } } }
      const s = p.moving ? [0, 1, 2, 1, 0, 1][p.f] : p.f % 2
      if (!p.back) { g.poly([[x - 6, y + 1], [x + 2, y + 1], [x, -8], [x - 13 - s - (p.run ? 4 : 0), -4 - s], [x - 15 - s, y + 12]], rd); for (let k = 0; k < 5; k++) g.glow(x - 13 - s + k * 3, -4 - s - (k > 2 ? 2 : 0) - round(k * .5), L[2 + k % 2]); g.ln(x - 7, y + 6, x - 9 - s, -8, 1, [0, 0, rd[0]]).cut() }
      if (p.free) { // vlammend zwaard
        const X = p.v[0] + 1, Y = p.v[1]; g.ln(X, Y + 5, X, Y - 2, 2, R('#6b4326')).cut(); for (let j = 0; j < 27; j++) { const u = j / 26, wv = sin(j * .75 - p.f * 1.05), l = u > .85 ? 1 : wv > .2 ? 2 : 1, q = u > .85 ? 1 : wv < -.2 ? 2 : 1; if (j > 23) { if (j < 26) g.glow(X - 1, Y - 4 - j, L[1]).glow(X + 1, Y - 4 - j, L[2]); g.glow(X, Y - 4 - j, j < 26 ? '#fffbd8' : L[1]); continue } for (let k = 1; k <= l; k++) g.glow(X - 1 - k, Y - 4 - j, k > 1 ? L[3] : L[2]); for (let k = 1; k <= q; k++) g.glow(X + 1 + k, Y - 4 - j, k > 1 ? L[3] : L[2]); if (j < 25) g.glow(X - 1, Y - 4 - j, u > .9 ? L[1] : '#ffe07a').glow(X, Y - 4 - j, '#fffbd8').glow(X + 1, Y - 4 - j, L[1]) } g.row(X - 5, Y - 3, 12, go[2]).row(X - 5, Y - 3, 4, go[4]).row(X - 5, Y - 2, 12, go[1]).cut(0, 0)
      }
      g.limb(p.sv, p.kv, p.v, 4, a).el(p.v[0], p.v[1], 3, 3, a).cut(.25)
      const big = { ...p }; for (const far of [1, 0]) { const f = far ? p.b : p.a, X = p.hipx + (far ? 4 : -4); g.ln(X, p.hipy, (X + f[0]) / 2 + (f[1] < 0 ? 2 : 1), (p.hipy + f[1]) / 2, 5, a).ln((X + f[0]) / 2 + 1, (p.hipy + f[1]) / 2, f[0], f[1] - 3, 5, a).poly([[f[0] - 3, f[1] - 4], [f[0] + 3, f[1] - 4], [f[0] + 5, f[1] - 1], [f[0] - 3, f[1] - 1]], a).row(f[0] - 3, f[1] - 4, 7, go[1]).cut(far ? .35 : 0) }
      g.poly([[x - 9, y], [x + 9, y], [x + 12, y + 6], [x + 10, y + 12], [p.hipx + 8, p.hipy + 1], [p.hipx - 8, p.hipy + 1], [x - 11, y + 12], [x - 12, y + 6]], a)
      if (!p.back) for (const [u, v, k] of [[1, 3, 0], [1, 4, 1], [2, 5, 0], [2, 6, 1], [1, 7, 1], [0, 8, 1], [1, 9, 2], [3, 6, 1], [4, 7, 2], [5, 7, 2], [6, 8, 3], [-1, 8, 2], [-2, 9, 2], [-3, 9, 3], [-5, 5, 2], [-4, 4, 1], [-4, 5, 2], [-6, 6, 3], [7, 4, 2], [8, 5, 3]]) g.glow(x + u, y + v + 2, L[k])
      g.row(p.hipx - 8, p.hipy - 1, 17, go[1]).row(p.hipx - 8, p.hipy - 2, 17, go[2]).row(p.hipx - 1, p.hipy - 3, 5, go[4]).row(p.hipx - 1, p.hipy, 5, go[1]).cut()
      g.poly([[p.hipx - 3, p.hipy + 1], [p.hipx + 5, p.hipy + 1], [p.hipx + 4, p.hipy + 7], [p.hipx + 1, p.hipy + 9], [p.hipx - 2, p.hipy + 7]], rd).cut()
      g.el(p.hx, p.hy, 6.2, 5.8, p.back ? a : sk).cut()
      if (!p.back) { flame(p.hx - 5, p.hy + 4, 3, 9, p.f); for (let i = -4; i <= 8; i++) { const t = 7 - abs(i - 2) * .55 + sin(i * 2.3 + p.f * 1.7) * 1.8; for (let j = 0; j < t; j++) g.glow(p.hx + i, p.hy + 3 + j, L[j < 1 ? 1 : j < t * .45 ? 0 : j < t * .75 ? 1 : j < t - 1 ? 2 : 3]) } g.cut(0, .2); face(g, p, sk, { nose: 2, nomouth: 1, white: '#fff2a0', dark: '#a81c1c', brow: '#ff7a1f', brows: '#ff7a1f' }); g.row(p.hx + 1, p.hy + 4, 4, p.run ? '#5a1226' : '#7a1c1c').cut(0, 0) }
      const pad = (X, Y, d) => { g.poly([[X - 1, Y - 3], [X - 3, Y - 8], [X + 2, Y - 3]], go).el(X, Y, 5.4, 4.2, a).row(X - 4, Y + 3, 9, go[1]).glow(X, Y - 1, L[1]).glow(X + 1, Y, L[2]).glow(X - 1, Y + 1, L[2]).cut(d) }
      pad(x + 10, y + 2, .1)
      g.limb(p.sn, p.kn, p.n, 5, a).el(p.n[0], p.n[1], 3.4, 3.2, a).row(p.n[0] - 3, p.n[1] - 3, 7, go[2]).cut(); pad(x - 9, y + 2, 0)
    } }
  B.archmage = { wp: 'orb', tr: ['#ffffff', '#d890ff', '#7a2ae0'],
    boss: 1, s: 5, hip: 16, th: 12, hr: 6, float: 5, hat: '#7a3fd0', bg: '#4a2a8c', light: [28, 78, [.6, .36, 1], .34], hw: 15,
    draw(g, p) {
      const r = R('#7b45d8'), dk = R('#432b8f'), go = R('#ffc94a'), sk = R('#c9b0e8'), w = R('#ece8fb'), x = p.tx, y = p.ty, k = p.q * TAU, up = p.run || p.anim === 'climb'
      // zwevende sleep
      const o = i => sin(k - i * .5) * (i / 5)
      for (let j = 0; j < 24; j++) { const W = j < 5 ? 5 + j * .5 : j < 14 ? 7.5 : 7.5 - (j - 14) * .7, cx = x - (p.run ? j * .5 : j * .22) + o(j) * .8; for (let i = -round(W); i <= round(W); i++) { const u = i / W; g.px(cx + i, y + 8 + j, r[u < -.6 ? 3 : u > .75 ? 0 : u > .3 ? 1 : 2]) } if (j > 2) g.px(cx - W * .3, y + 8 + j, r[1]).px(cx + W * .25, y + 8 + j, r[0]) }
      for (const [a, b] of [[-5, 13], [2, 17], [-3, 21], [4, 12], [-6, 18]]) g.glow(x + a - 1, y + b, '#ffe27a').px(x + a, y + b, '#c98ae8'); g.cut()
      const sl = (a, b, h, d) => { g.poly([[a - 2, b - 1], [a + 2, b - 1], [h[0] + (h[0] > a ? 1 : 3), h[1] - 2], [h[0], h[1] + 7], [h[0] - (h[0] > a ? 4 : 0), h[1] + 4], [a, b + 5]], r).ln(h[0], h[1] - 2, h[0], h[1] + 6, 1, go).cut(d); g.el(h[0] + (h[0] > a ? 1 : -1), h[1], 1.8, 1.6, sk).cut(d) }
      const fl = p.f === 1 || p.f === 2 ? 1 : 0, V = up ? [x + 11, y - 8 + p.f % 2 * 2] : p.free ? [x + 13, y + 2 - fl] : p.v, M = up ? [x - 11, y - 7 - p.f % 2 * 2] : p.free ? [x - 12, y + 4 + fl] : p.n
      sl(x + 4, y + 3, V, .15)
      g.poly([[x - 5, y], [x + 5, y], [x + 7, y + 4], [x + 6, y + 12], [x - 6, y + 12], [x - 7, y + 4]], r).cut(); g.poly([[x - 7, y - 1], [x + 7, y - 1], [x + 9, y + 3], [x + 2, y + 5], [x - 9, y + 3]], dk).row(x - 8, y + 3, 6, go[2]).row(x + 3, y + 3, 6, go[1]).cut()
      head(g, p, sk, w, { rx: 5.8, ry: 5.6, hb: 6 })
      if (!p.back) { const b = round(o(14)); g.poly([[p.hx - 3, p.hy + 3], [p.hx + 6, p.hy + 3], [p.hx + 7, p.hy + 8], [p.hx + 4 + b, p.hy + 18], [p.hx + 1 + b * 2, p.hy + 24], [p.hx - b, p.hy + 17], [p.hx - 3, p.hy + 9]], w); for (const a of [-1, 2, 5]) g.ln(p.hx + a, p.hy + 6, p.hx + 1 + a * .3 + b, p.hy + 17, 1, [0, 0, w[1]]); g.row(p.hx + b, p.hy + 16, 4, go[2]).cut(0, .35) }
      face(g, p, sk, { nose: 2, nomouth: !p.run, brows: w[4], brow: w[1], dark: '#5a1ac0' }); if (!p.back) { for (const e of [0, 3]) if (p.face === 'normal') g.glow(p.hx + e, p.hy, '#f0c8ff').glow(p.hx + e + 1, p.hy, '#c05aff').glow(p.hx + e, p.hy + 1, '#d890ff').glow(p.hx + e + 1, p.hy + 1, '#8a2ae0'); g.row(p.hx + 1, p.hy + 3, 6, w[4]).px(p.hx, p.hy + 4, w[3]).px(p.hx + 7, p.hy + 4, w[2]).px(p.hx - 1, p.hy - 2, w[3]).row(p.hx, p.hy - 2, 2, w[4]).row(p.hx + 4, p.hy - 2, 3, w[3]).cut(0, 0) }
      sl(x - 5, y + 3, M, 0)
      if (p.free) { const X = V[0] + 3, Y = V[1] - 5; for (let j = -3; j <= 3; j++) for (let i = -3; i <= 3; i++) { const d = hypot(i, j); if (d < 3.4) g.glow(X + i, Y + j, d < 1.2 ? '#ffffff' : d < 2.4 ? '#e6a8ff' : (i + j + p.f) % 2 ? '#a04aff' : '#c878ff') } g.cut(0, 0) }
    } }
  B.hatmaker = { wp: 'scissors',
    boss: 1, s: 6, hip: 15, th: 11, hr: 6, hx: 2, lean: 1, lift: 4, hat: '#2f6f6a', bg: '#255a58', light: [30, 70, [.5, 1, .7], .28], hw: 18,
    draw(g, p) {
      const co = R('#24807c'), pl = R('#7a3563'), sk = R('#ece2d0'), go = '#ffd65a', x = p.tx, y = p.ty, bl = R('#3a2f4e'), b = p.f % 3 ? 0 : 1
      const legw = far => { const f = far ? p.b : p.a, X = p.hipx + (far ? 2 : -2), kx = (X + f[0]) / 2 + (f[1] < 0 ? 4 : 2), ky = (p.hipy + f[1]) / 2 - 1; g.limb([X, p.hipy], [kx, ky], [f[0], f[1] - 3], 3, R('#e8dcc8')); for (let j = p.hipy; j < f[1] - 2; j += 1) for (let i = -9; i < 14; i++) { const q = g.i(i, j); if (q >= 0 && g.t[q] >= 0 && ((j - p.hipy) % 4 + 4) % 4 < 2) g.t[q] = pl[i < X ? 3 : 2] } g.row(f[0] - 1, f[1] - 3, 4, bl[3]).row(f[0] - 1, f[1] - 2, 7, bl[2]).row(f[0] - 1, f[1] - 1, 8, bl[1]).px(f[0] + 7, f[1] - 3, bl[2]).cut(far ? .35 : 0) }
      const spec = /^(wind|swing|throw|charge|tired|laugh|cower|hide|talk|wave|cast)$/.test(p.anim), hold = p.free || p.anim === 'carry' || p.anim === 'haul' || p.anim === 'laugh' || p.anim === 'talk', wide = p.run && !spec || /^(scream|cheer|dance|flinch|freeze)$/.test(p.anim)
      const A = (s, h, d) => { const kx = (s[0] + h[0]) / 2 + (h[0] > s[0] ? 1 : -1), ky = max(s[1], h[1]) + 2; g.limb(s, [kx, ky], h, 2, co).row(h[0] - 1, h[1] + 1, 3, '#fff4dc').el(h[0], h[1] - 1, 1.6, 1.5, sk).cut(d) }
      const back = p.back
      // achterste armen
      const h1 = spec ? p.v : wide ? [x + 13, y - 8 + b * 2] : back ? [6, y - 4 + b * 3] : p.anim === 'grab' ? [x + 13, y + 14] : [x + 15, y + 1 - b], h2 = wide ? [x + 16, y + 3 - b] : [x + 14, y + 11 + b]
      A([x + 4, y + 3], h1, .25); if (!back) A([x + 4, y + 6], h2, .25); if (hold && !back) { tinyHat(g, h1[0], h1[1] - 3, 0); tinyHat(g, h1[0] + b, h1[1] - 8, 1, 2); tinyHat(g, h2[0], h2[1] - 3, 3, 0) }
      legw(1); legw(0)
      const s = p.sw > 0 ? 1 : p.sw < 0 ? -1 : 0
      g.poly([[x - 5, p.hipy - 4], [x + 1, p.hipy - 4], [x - 2, p.hipy + 2], [x - 7 - s, p.hipy + 11], [x - 9 - s - (p.run ? 3 : 0), p.hipy + 9]], co).cut(.1)
      g.poly([[x - 5, y], [x + 5, y], [x + 6, y + 3], [p.hipx + 4, p.hipy], [p.hipx - 4, p.hipy], [x - 6, y + 3]], co); if (!back) { g.poly([[x, y + 1], [x + 4, y + 1], [p.hipx + 3, p.hipy], [p.hipx + 1, p.hipy]], pl).px(x + 2, y + 5, go).px(x + 2, y + 8, go) } g.cut()
      if (!back) { g.ln(x - 3, y, x - 2, y + 9, 2, R('#ffd65a')).ln(x + 5, y, x + 5, y + 7 + b, 2, R('#ffd65a')); for (let j = 2; j < 9; j += 2) g.px(x - 3, y + j, '#7a4a1c').px(x + 5, y + j - 1, '#7a4a1c'); g.poly([[x + 1, y - 1], [x + 5, y - 2], [x + 5, y + 2]], R('#d9455f')).poly([[x + 1, y - 1], [x - 2, y - 2], [x - 2, y + 2]], R('#d9455f')).cut() }
      head(g, p, sk, R('#5a4a72'), { rx: 5.8, ry: 6, hb: 3 })
      if (!back) { // te brede glimlach
        const X = p.hx, Y = p.hy, F = p.face; for (const e of [X - 1, X + 3]) { const an = F === 'angry'; g.map(e, Y - 1, F === 'stun' ? ['k.k', '.k.', 'k.k'] : F === 'joy' ? ['...', '.k.', 'k.k'] : F === 'tired' ? ['...', 'kkk', 'gKg'] : ['kkk', 'GgG', 'GKG', 'ggg'], { k: '#2a1c3c', G: ['#e8ff9a'], g: ['#a8f05a'], K: an ? ['#ff3a3a'] : 0x1c1030 }); }
        g.ln(X + 6, Y + 1, X + 9, Y + 2, 2, sk).cut(0, .3); const o = p.run ? 1 : 0
        g.row(X - 2, Y + 3, 9, '#5a1226').px(X - 3, Y + 2, '#5a1226').px(X + 7, Y + 2, '#5a1226').row(X - 1, Y + 4, 7, '#fffbe8').px(X + 1, Y + 4, '#c9b89a').px(X + 3, Y + 4, '#c9b89a').px(X + 5, Y + 4, '#c9b89a').row(X, Y + 5, 5, '#5a1226'); if (o) g.row(X, Y + 5, 5, '#8a1c34').row(X + 1, Y + 6, 3, '#5a1226'); g.px(X - 3, Y + 3, '#e8a0a0').cut(0, 0)
        if (p.angry) g.ln(X - 4, Y - 1, X - 3, Y + 4, 1, R('#c23b4e')).cut(0, 0)
      }
      const h3 = spec ? p.n : wide ? [x - 13, y - 9 - b * 2] : back ? [-6, y - 1 - b * 3] : p.anim === 'grab' ? [x + 9, y + 15] : p.anim === 'carry' ? [x - 9, y + 2] : [x - 14, y + 2 + b], h4 = wide ? [x - 15, y + 3 + b] : [x - 12, y + 12 - b]
      A([x - 4, y + 3], h3, 0); if (!back) A([x - 4, y + 6], h4, 0); if (hold && !back) { if (p.anim !== 'carry' && p.anim !== 'haul') { tinyHat(g, h3[0], h3[1] - 3, 2, 1); tinyHat(g, h3[0] - b, h3[1] - 9, 4, 0) } tinyHat(g, h4[0], h4[1] - 3, 8, 2) }
      if (p.anim === 'haul' || p.anim === 'carry') 0
    } }
  // ---------- dorpelingen ----------
  // schort, rok, buik: gewone mensen uit losse delen
  const skirt = (g, p, r, hw, len, trim) => { const y1 = p.hipy + len, s = p.sw > 0 ? 1 : p.sw < 0 ? -1 : 0, l = min(p.a[0], p.b[0], -2), m = max(p.a[0], p.b[0], 2), k = p.moving || p.d ? .5 : .25; g.poly([[p.hipx - 3, p.hipy - 1], [p.hipx + 3, p.hipy - 1], [hw + m * k, y1], [l * k - hw, y1]], r); for (let x = -hw; x <= hw; x += 3) g.px(x + s, y1 - 1, r[1]).px(x + s, y1 - 2, r[1]); if (trim) for (let x = round(l * k - hw); x <= hw + m * k; x++) g.px(x, y1, trim) }
  const FO = {}
  FO.look0 = { // timmerman: groen hemd, hoofddoek om de nek
    s: 4, bounce: 1, hat: '#8a5a34', bg: '#5a7a4a', wp: 'torch', sk: SK.a,
    draw(g, p) { const t = R('#5a9a4a'), sk = SK.a, h = R('#7a4a28'), v = R('#a8683a')
      arm(g, p, 1, t, sk, 3); legs(g, p, R('#8a6a4a'), R('#5a3a2c'), 3); torso(g, p, t, 4, 4, { belt: R('#5a3524') })
      if (!p.back) { g.poly([[p.tx - 4, p.ty], [p.tx - 1, p.ty], [p.hipx - 2, p.hipy - 1], [p.hipx - 4, p.hipy - 1]], v).poly([[p.tx + 3, p.ty], [p.tx + 4, p.ty], [p.hipx + 4, p.hipy - 1], [p.hipx + 3, p.hipy - 1]], v) } g.cut(0, .3)
      if (!p.back) g.row(p.tx - 2, p.ty - 1, 6, '#e8b03a').row(p.tx, p.ty, 4, '#c9802a').cut()
      head(g, p, sk, h); face(g, p, sk, { nose: 2, brows: h[1] }); arm(g, p, 0, t, sk, 3) } }
  FO.look1 = { // bakkersvrouw: rode jurk, wit schort, blonde knot
    s: 3.5, hat: '#d2404a', bg: '#a84a4a', wp: 'broom', sk: SK.e,
    draw(g, p) { const r = R('#c8414f'), w = R('#f4ece0'), sk = SK.e, h = R('#e8b84a')
      arm(g, p, 1, r, sk, 2, { puff: 1 }); legs(g, p, sk, R('#6b3a2c'), 2); skirt(g, p, r, 5, max(1, min(5, -p.hipy - 1)), r[1]); g.cut(); torso(g, p, r, 4, 3)
      if (!p.back) g.poly([[p.tx, p.ty + 2], [p.tx + 4, p.ty + 2], [p.hipx + 3, p.hipy], [p.hipx + 6, p.hipy + 3], [p.hipx - 1, p.hipy + 3], [p.hipx, p.hipy]], w); g.row(p.hipx - 3, p.hipy - 1, 7, w[1]).cut(0, .3)
      head(g, p, sk, h, { hb: 4 }); g.el(p.hx - 5, p.hy - 3, 2.6, 2.6, h).cut(); face(g, p, sk, { nose: 1, brows: h[0], under: () => g.row(p.hx - 1, p.hy + 3, 2, '#f58f8f') }); arm(g, p, 0, r, sk, 2, { puff: 1 }) } }
  FO.look2 = { // opa met baard en bretels
    s: 3, lean: 2, hat: '#6a6a7a', bg: '#5a5a78', wp: 'torch', sk: SK.b,
    draw(g, p) { const t = R('#e8ddc8'), v = R('#6a5a8a'), sk = SK.b, h = R('#dcdce8')
      if (p.anim === 'walk' || p.anim === 'idle') { const x = p.v[0] + 1, y = p.v[1]; g.ln(x, y - 1, x + 1, -1, 1, WOOD).row(x - 2, y - 2, 3, WOOD[3]).cut() }
      arm(g, p, 1, t, sk, 2); legs(g, p, v, R('#4a3a40'), 3); torso(g, p, t, 4, 4); if (!p.back) g.ln(p.tx - 2, p.ty, p.hipx - 2, p.hipy - 1, 1, [0, 0, v[2]]).ln(p.tx + 3, p.ty, p.hipx + 3, p.hipy - 1, 1, [0, 0, v[1]]); g.row(p.hipx - 4, p.hipy - 1, 9, v[1]).cut(0, .3)
      head(g, p, sk, h, { tonsure: 1 }); if (!p.back) g.poly([[p.hx - 2, p.hy + 3], [p.hx + 5, p.hy + 3], [p.hx + 5, p.hy + 6], [p.hx + 2, p.hy + 9], [p.hx - 1, p.hy + 6]], h).cut(0, .3)
      face(g, p, sk, { nose: 2, nomouth: 1, brows: h[4] }); if (!p.back && !p.mouthy) g.row(p.hx + 1, p.hy + 3, 5, h[4]).cut(0, 0); arm(g, p, 0, t, sk, 2) } }
  FO.look3 = { // kind: klein, gestreept truitje, wilde haren
    s: 3.5, bounce: 1, hip: 4, th: 5, hr: 5, al: 4, aw: 2, lift: 3, hat: '#e8b03a', bg: '#3f8aa8', wp: 'dagger', sk: SK.e,
    draw(g, p) { const a = R('#f0b83a'), sk = SK.e, h = R('#c8552a')
      arm(g, p, 1, a, sk, 2); legs(g, p, R('#4a6aa8'), R('#8a3a34'), 2); torso(g, p, a, 3, 3); for (let j = 1; j < 6; j += 2) for (let x = -5; x <= 5; x++) { const i = g.i(p.tx + x, p.ty + j); if (i >= 0 && g.t[i] >= 0) g.t[i] = R('#d8503a')[x < -1 ? 2 : 1] } g.cut()
      head(g, p, sk, h, { ry: 5.2 }); g.px(p.hx - 3, p.hy - 6, h[3]).px(p.hx - 1, p.hy - 6, h[2]).px(p.hx - 1, p.hy - 7, h[3]).px(p.hx + 2, p.hy - 6, h[2]).px(p.hx - 6, p.hy - 2, h[2]).cut(0, 0)
      face(g, p, sk, { nose: 1, under: () => g.px(p.hx - 1, p.hy + 3, '#e88a5a').px(p.hx + 1, p.hy + 2, '#e88a5a') }); arm(g, p, 0, a, sk, 2) } }
  FO.look4 = { // herbergier: buik, wit hemd, snor
    s: 3.5, aw: 5, hip: 6, th: 8, hat: '#3a3358', bg: '#8a6a3a', wp: 'broom', sk: SK.c,
    draw(g, p) { const w = R('#f0e8dc'), sk = SK.c, h = R('#33263a'), b = R('#5a7ab8')
      arm(g, p, 1, w, sk, 3); legs(g, p, R('#5a4a5a'), R('#3a2c34'), 3, { sp: 2 }); torso(g, p, w, 5, 5); g.el(p.hipx + 2, p.hipy - 3, 5.6, 4.6, w).cut(0, .2)
      if (!p.back) g.poly([[p.hipx - 3, p.hipy - 3], [p.hipx + 7, p.hipy - 3], [p.hipx + 6, p.hipy + 3], [p.hipx - 3, p.hipy + 3]], b); g.row(p.hipx - 5, p.hipy - 3, 12, b[1]).cut(0, .25)
      head(g, p, sk, h); face(g, p, sk, { nose: 2, brows: h[1], nomouth: 1 }); if (!p.back) g.row(p.hx + (p.mouthy ? 0 : 1), p.hy + (p.mouthy ? 2 : 3), 6, h[2]).px(p.hx, p.hy + (p.mouthy ? 1 : 2), h[2]).px(p.hx + 7, p.hy + 2, h[2]).cut(0, 0); arm(g, p, 0, w, sk, 3) } }
  FO.look5 = { // feestjurk, donkere huid, lange vlecht
    s: 4, bounce: 1, hat: '#d24fa0', bg: '#2f7a8a', wp: 'umbrella', sk: SK.d,
    draw(g, p) { const r = R('#2fa8a8'), y = R('#ffd04c'), sk = SK.d, h = R('#33243a'), s = p.moving || p.d ? round(sin(p.q * TAU)) : 0
      if (!p.back) g.ln(p.hx - 4, p.hy + 2, p.tx - 6 - s, p.ty + 6, 3, h).px(p.tx - 7 - s, p.ty + 8, '#ff7ab0').px(p.tx - 6 - s, p.ty + 8, '#ff7ab0').cut()
      arm(g, p, 1, sk, sk, 2); legs(g, p, sk, R('#d24fa0'), 2); skirt(g, p, r, 6, max(1, min(4, -p.hipy - 1)), y[2]); g.cut(); torso(g, p, r, 4, 3); g.row(p.hipx - 3, p.hipy - 1, 7, y[2]); if (!p.back) g.row(p.tx - 1, p.ty, 4, sk[2]).px(p.tx + 1, p.ty + 1, '#ffd04c'); g.cut()
      head(g, p, sk, h, { hb: 4 }); if (!p.back) g.el(p.hx - 4, p.hy - 3, 1.6, 1.5, R('#ff7ab0')).cut(0, 0); face(g, p, sk, { nose: 1, under: () => g.px(p.hx - 2, p.hy + 4, '#ffd04c') }); arm(g, p, 0, sk, sk, 2) } }
  // de vijf uit het dorp die terugkomen (H.CAST)
  FO.c_truus = {
    s: 3.5, aw: 5, hip: 6, th: 8, hat: '#e3b34c', bg: '#b85a7a', wp: 'roller', wk: 1, sk: SK.e, ca: 1.2, bust: 'truus',
    arm(p) { if (p.anim !== 'stun') { p.v = [p.tx + 9, p.ty + 4]; p.n = [p.tx - 6 - round(p.sw * .6), p.ty + 5] } },
    draw(g, p) { const r = R('#b0508a'), w = R('#fbf4ea'), sk = SK.e, h = R('#a8a4b8')
      if (p.hold) weapon(g, 'roller', p.v[0], p.v[1], 1.2, .85)
      arm(g, p, 1, r, sk, 3); legs(g, p, R('#e8dcd0'), R('#5a3a44'), 3, { sp: 2 }); skirt(g, p, r, 7, max(1, min(5, -p.hipy - 1)), r[0]); g.cut(); torso(g, p, r, 6, 5); g.el(p.tx + 2, p.ty + 3, 4, 2.6, r).cut(0, .15)
      if (!p.back) g.poly([[p.tx - 2, p.ty + 2], [p.tx + 5, p.ty + 2], [p.hipx + 6, p.hipy], [p.hipx + 8, p.hipy + 4], [p.hipx - 3, p.hipy + 4], [p.hipx - 2, p.hipy]], w).px(p.hipx + 2, p.hipy + 1, '#e0607a').px(p.hipx + 4, p.hipy + 2, '#8a4a6a').row(p.hipx + 1, p.hipy + 3, 3, w[1]); g.row(p.hipx - 5, p.hipy - 1, 11, w[1]).cut(0, .3)
      head(g, p, sk, h, { hb: 4, rx: 5.6 }); g.el(p.hx - 5, p.hy - 4, 3, 2.8, h).px(p.hx - 5, p.hy - 5, h[4]).cut()
      face(g, p, sk, { nose: 2, brows: h[1], brow: 0x5a3a5a, under: () => g.row(p.hx - 1, p.hy + 2, 2, '#f0788a').row(p.hx - 1, p.hy + 3, 3, '#f0788a') }); arm(g, p, 0, r, sk, 3, { big: 1, cuff: w[3] }) } }
  FO.c_harm = {
    s: 3, aw: 7, hip: 5, th: 10, hdy: 2, sp: 3, al: 6, hat: '#e3b34c', bg: '#5a8a3a', wp: 'cabbage', wk: 1.15, sk: SK.b, ca: 1.57, bust: 'harm', item: (g, x, y) => weapon(g, 'cabbage', x, y, PI / 2, .75),
    arm(p) { if (p.anim !== 'stun') { p.v = [p.tx + 10, p.ty + 6]; p.n = [p.tx - 8 - round(p.sw * .6), p.ty + 7] } },
    draw(g, p) { const v = R('#6f8f3a'), t = R('#e8d8b0'), sk = SK.b, h = R('#8a6a4a')
      arm(g, p, 1, t, sk, 3); legs(g, p, R('#7a5a44'), R('#4a3a34'), 3, { sp: 3, big: 1 })
      torso(g, p, t, 7, 7); g.el(p.hipx + 1, p.hipy - 4, 9, 6.6, v).cut(0, .2); if (!p.back) g.poly([[p.tx - 1, p.ty + 1], [p.tx + 6, p.ty + 1], [p.hipx + 7, p.hipy - 1], [p.hipx + 2, p.hipy + 1]], t).px(p.hipx + 4, p.hipy - 6, v[0]).px(p.hipx + 4, p.hipy - 3, v[0]); g.row(p.hipx - 6, p.hipy + 1, 13, '#5a3a24').row(p.hipx + 2, p.hipy + 1, 3, '#ffd65a').cut(0, .25)
      if (p.hold) weapon(g, 'cabbage', p.v[0] - 1, p.v[1] + 1, 1.57, .8)
      g.el(p.hx + 1, p.hy + 5, 5.4, 2.6, sk).cut(); head(g, p, sk, h, { tonsure: 1, rx: 6, ry: 5 }); face(g, p, sk, { nose: 2, brows: h[1], under: () => g.row(p.hx - 2, p.hy + 3, 3, '#e4604c') }); if (!p.back) g.px(p.hx + 6, p.hy + 2, '#e8503c').px(p.hx + 7, p.hy + 2, '#c83a34').px(p.hx + 6, p.hy + 3, '#c83a34').px(p.hx + 6, p.hy + 1, '#ff8a70').cut(0, 0)
      arm(g, p, 0, t, sk, 4, { big: 1 }) } }
  FO.c_ben = {
    s: 3, th: 8, aw: 5, hat: '#aab6cc', bg: '#7a6a5a', wp: 'sword', sk: SK.a, ca: 1.2, bust: 'ben',
    arm(p) { if (p.anim !== 'stun') { p.v = [p.tx + 8, p.ty + 5]; p.n = [p.tx + 1, p.ty + 6] } },
    draw(g, p) { const st = R('#b8b4b0'), ru = '#b8683a', rd = '#8a4428', d = R('#7d7888'), sk = SK.a, m = R('#e08a2c')
      if (p.hold) weapon(g, 'sword', p.v[0] + 1, p.v[1], 1.2, .8)
      arm(g, p, 1, d, st, 3); legs(g, p, d, st, 3, { sp: 2 })
      g.poly([[p.tx - 6, p.ty], [p.tx + 6, p.ty], [p.hipx + 5, p.hipy + 2], [p.hipx - 5, p.hipy + 2]], st); if (!p.back) g.row(p.tx - 5, p.ty + 2, 11, st[1]).row(p.tx - 5, p.hipy - 2, 11, st[1]).px(p.tx - 4, p.ty + 1, st[4]).px(p.tx + 4, p.ty + 1, st[4]).px(p.tx - 4, p.hipy, st[4]).px(p.tx + 3, p.hipy, st[4]).row(p.tx + 2, p.ty + 5, 3, ru).px(p.tx + 3, p.ty + 6, rd).px(p.tx - 3, p.hipy + 1, ru); g.cut() // regenton als harnas
      head(g, p, sk, R('#e08a2c')); face(g, p, sk, { nose: 2, nomouth: 1, brows: m[1] })
      if (!p.back) { const y = p.hy + (p.mouthy ? 2 : 3); g.row(p.hx - 1, y, 9, m[2]).row(p.hx - 1, y, 3, m[3]).row(p.hx - 2, y + 1, 3, m[1]).row(p.hx + 6, y + 1, 3, m[1]).px(p.hx - 3, y, m[3]).px(p.hx + 9, y, m[2]).cut(0, .3) }
      g.el(p.tx - 5, p.ty + 1, 3, 2.6, st).cut(); arm(g, p, 0, d, st, 3)
      if (p.free || p.anim === 'swing') { const x = p.tx + 1, y = p.ty + 7; g.el(x, y, 4.6, 4.6, R('#c97a4a')).el(x, y, 2.6, 2.6, R('#b0603a')).px(x, y, '#3a2430').px(x + 1, y, '#3a2430').px(x - 2, y - 3, '#ffe0b8').cut() } } } // koperen pannendeksel
  FO.c_mira = {
    s: 5, lean: 2, hip: 6, th: 6, lift: 3, hat: '#3b3350', bg: '#2f6a6a', wp: 'dagger', wk: 1.15, sk: SK.d, ca: .5, bust: 'mira',
    arm(p) { if (p.anim === 'walk' || p.anim === 'idle') { const w = p.f % 3 ? 0 : 1; p.n = [p.tx + 3, p.ty + 4 + w]; p.v = [p.tx + 8, p.ty + 3 - w] } },
    draw(g, p) { const t = R('#2f8f88'), k = R('#3a4468'), sk = SK.d, h = R('#8a2f3a'), le = R('#96643c')
      cape(g, p, t, 11, 5); g.cut(.1); arm(g, p, 1, k, le, 2); legs(g, p, k, R('#5a3a34'), 2); torso(g, p, k, 4, 3, { belt: le }); if (!p.back) g.ln(p.tx - 3, p.ty + 1, p.tx + 3, p.ty + 5, 1, le); g.cut()
      if (p.back) { cape(g, p, t, 11); g.cut() }
      head(g, p, sk, h); if (!p.back) { const s = p.moving ? p.f % 2 : 0, r = p.run ? 4 : 0; g.ln(p.hx - 4, p.hy + 2, p.hx - 7 - r, p.hy + 9 - s - r, 3, h).px(p.hx - 7 - r, p.hy + 11 - s - r, '#ffd04c').px(p.hx - 6 - r, p.hy + 11 - s - r, '#ffd04c').cut() }
      g.row(p.tx - 4, p.ty - 1, 9, t[3]).row(p.tx - 4, p.ty, 9, t[1]).cut()
      face(g, p, sk, { nose: 1, brow: '#1a1230', under: () => p.back || (g.row(p.hx - 5, p.hy, 11, t[1]).row(p.hx - 5, p.hy + 1, 11, t[0]).row(p.hx - 1, p.hy - 1, 6, t[2])) })
      if (p.hold) weapon(g, 'dagger', p.v[0] + 1, p.v[1], .5, .7)
      arm(g, p, 0, k, le, 2) } }
  FO.c_bas = {
    s: 3, robe: 1, th: 8, aw: 5, hat: '#f2ead0', bg: '#8a6a3a', wp: 'mace', sk: SK.b, tr: ['#fffbe0', '#ffd34d', '#e09a2a'], bust: 'bas',
    arm(p) { if (p.anim !== 'stun') { p.v = [p.tx + 9, p.ty + 4]; p.n = [p.tx + 2, p.ty + 6] } },
    draw(g, p) { const r = R('#8a5a34'), sk = SK.b, h = R('#5a3a28'), w = R('#e6cf9a')
      if (p.hold) { const x = p.v[0] + 1, y = p.v[1]; g.poly([[x - 1, y - 7], [x + 1, y - 7], [x + 1, y + 3], [x - 1, y + 3]], w).row(x - 2, y + 2, 5, '#ffc94a').cut(); for (const [a, b, c] of [[0, -8, '#fff4b0'], [0, -9, '#fff4b0'], [1, -9, '#ffb52e'], [-1, -9, '#ffb52e'], [0, -10, '#ffb52e'], [0, -11, '#ff7a1f'], [-1, -8, '#ff7a1f'], [1, -8, '#ff7a1f']]) g.glow(x + a, y + b, c); g.cut(0, 0) }
      arm(g, p, 1, r, sk, 3); robe(g, p, r, R('#6b4326'), 5, 7); g.el(p.hipx + 2, p.hipy - 1, 7, 5.4, r).cut(0, .2); if (!p.back) g.row(p.hipx - 5, p.hipy + 1, 14, w[2]).row(p.hipx - 5, p.hipy + 2, 14, w[0]).col(p.hipx + 6, p.hipy + 3, 2, w[1]); g.cut(0, .2)
      g.el(p.tx, p.ty, 6, 2.4, r).el(p.hx + 1, p.hy + 5, 5, 2.2, sk).cut(); head(g, p, sk, h, { tonsure: 1, rx: 5.8 }); face(g, p, sk, { nose: 2, closed: p.anim !== 'idle', under: () => g.row(p.hx - 1, p.hy + 3, 3, '#e4705c') }); arm(g, p, 0, r, sk, 3, { cuff: r[1] }) } }
  Object.assign(T, FO)
  const ALL = { ...T, ...B }
  for (const k in ALL) ALL[k].id = k

  // ---------- beelden bewaren ----------
  const cache = new Map()
  function bones(g, p) { // rontgen bij stroom
    const c = g.c, w = [0, 0xbfe8ff, 0xf4fdff, 0xffffff]; for (let i = 0; i < c.length; i++) if (c[i] >= 0) c[i] = 0x1a2f78
    const x = p.hx, y = p.hy; g.map(x - 4, y - 4, ['.wwwwww.', 'wwwwwwww', 'wkkwwkkw', 'wkkwwkkw', 'wwwkkwww', '.wwwwww.', '.wkwkwk.'], { w: 0xf4fdff, k: 0x1a2f78 })
    g.ln(p.tx, p.ty, p.hipx, p.hipy, 1, w); for (let k = 1; k < p.hipy - p.ty - 1; k += 2) g.row(p.tx - 3, p.ty + k, 7, 0xd8f4ff)
    g.ln(p.hipx, p.hipy, p.a[0], p.a[1] - 1, 1, w).ln(p.hipx, p.hipy, p.b[0], p.b[1] - 1, 1, w).limb(p.sn, p.kn, p.n, 1, w).limb(p.sv, p.kv, p.v, 1, w)
    for (let i = 0; i < g.t.length; i++) if (g.t[i] >= 0) g.te[i] = g.t[i]; g.cut(0, 0)
  }
  const BIG = 1.25 // bazen zijn een kwart groter dan getekend
  const ITEM = { kingpip: (g, x, y) => sackBag(g, x, y), frostqueen: (g, x, y) => weapon(g, 'lance', x - 4, y + 2, .5, .6), baronember: (g, x, y) => { for (let j = -5; j < 6; j++) for (let i = -5; i < 6; i++) { const d = hypot(i, j) + (i * 3 + j) % 3 * .5; if (d < 5.6) g.glow(x + i, y - 5 + j, d < 2 ? '#fff2a0' : d < 3.6 ? '#ffb03a' : '#e0481c') } g.cut() }, archmage: (g, x, y) => weapon(g, 'orb', x, y, PI / 2, 1), hatmaker: (g, x, y) => tinyHat(g, x, y - 3, 1, 0) }
  const sackBag = (g, x, y) => { const r = R('#b98a52'); g.el(x, y - 5, 5.4, 5, r).row(x - 1, y - 11, 3, r[3]).px(x, y - 6, '#ffd34d').px(x - 1, y - 5, '#ffd34d').px(x + 1, y - 5, '#ffd34d').px(x, y - 4, '#ffd34d').cut() }
  const tomato = (g, x, y) => g.el(x, y - 2, 2.6, 2.4, R('#e8402f')).px(x, y - 5, '#4fae3a').px(x + 1, y - 4, '#4fae3a').cut()
  function build(type, anim, f, angry, v) {
    const D = ALL[type], b = D.boss, fight = anim === 'wind' || anim === 'swing' || anim === 'charge', S = b ? BIG : 1
    let g = b ? new P(fight ? 156 : 124, fight ? 116 : 100, fight ? 72 : 62, fight ? 100 : 88) : fight ? new P(112, 78, 50, 66) : new P(68, 62, 34, 52)
    const p = pose(D, anim, f, angry, v === 'civ'), wk = (D.wk || 1) * (b ? 1.15 : 1.12) * (angry && !b ? 1.18 : 1); g.dy = -p.hop
    if (!b && (anim === 'carry' || anim === 'haul')) sack(g, p)
    let tip = null
    if (anim === 'wind') { // omhoog en naar achteren; de heldere stand trilt
      const bow = D.wp === 'bow', a = bow ? (f ? .1 : -.5) : [1.3, 2.05, 2.13, 2.24, 2.34][f], h = bow ? p.v : p.n, L = WLEN[D.wp] * wk
      weapon(g, D.wp, h[0], h[1], a, wk, f > 2 ? 1 : 0); tip = [h[0] + cos(a) * L, h[1] - sin(a) * L]
    } else if (anim === 'swing') {
      const bow = D.wp === 'bow', h = bow ? p.v : p.n, fl = max(-.7, Math.asin(H.clamp((h[1] + 3 + ({ hammer: 7, axe: 8, ball: 4, cabbage: 6, lute: 4, mace: 4, staff: 3, sceptre: 3, orb: 4, roller: 3, fork: 2 }[D.wp] || 0) * wk) / (WLEN[D.wp] * wk), -1, .3))), a = bow ? .06 : [.45, fl, fl, .5][f]; tip = [h[0] + cos(a) * WLEN[D.wp] * wk]
      if (D.wp !== 'flask' || f > 2) weapon(g, D.wp, h[0], h[1], a, wk * (D.wp === 'flask' ? .7 : 1), bow ? -1 : 0)
    } else if (anim === 'charge') weapon(g, D.wp, p.n[0], p.n[1], .08, wk, 1)
    else if (anim === 'tired') { if (b && D.wp !== 'orb') weapon(g, D.wp, p.tx + 14, -3, .06, .9) } // wapen ligt op de grond
    else if (anim === 'cast') { if (b) weapon(g, D.wp, p.v[0], p.v[1], 1.35, 1, 1) }
    else if (anim === 'throw' && f < 2) (ITEM[type] || D.item || tomato)(g, round(p.n[0]), round(p.n[1]) - 1)
    else if (p.big && D.wp) { const h = D.near ? p.n : p.v; weapon(g, D.wp, h[0] + 1, h[1], D.ca ?? 1.45, 1.3 * (D.wk || 1)) }
    D.draw(g, p)
    const sk = D.sk
    if (sk && anim === 'hide' && f < 2) g.el(p.hx + 5, p.hy + 1, 1.6, 1.5, sk).cut() // handen voor de ogen
    if (sk && anim === 'cower') for (const h of [p.n, p.v]) g.el(h[0], h[1], 1.6, 1.5, sk).cut()
    if (angry && !p.back && !D.ghost) grudgeMarks(g, p, D)
    if (b && (anim === 'carry' || anim === 'haul')) { sack(g, D.hw > 20 ? { tx: -13, ty: -22, f: p.f } : { tx: p.tx - 6, ty: p.ty + 3, f: p.f }) }
    if (v === 'bones') bones(g, p)
    for (let i = (g.oy + g.dy + (D.float || (D.ghost ? 3 : 0))) * g.w; i < g.c.length; i++) g.c[i] = g.e[i] = -1 // niets steekt door de vloer
    if (b) g = g.grow(BIG)
    const hotW = anim === 'wind' && f > 2
    g.outline(); if (hotW) g.rim(0xff4a30, 1)
    g.dy = round(-p.hop * S)
    if (hotW && tip) for (let k = -5; k <= 5; k++) for (const q of [g.i(tip[0] * S + k, tip[1] * S), g.i(tip[0] * S, tip[1] * S + k)]) if (q >= 0) g.c[q] = g.e[q] = abs(k) > 3 ? 0xffd34d : 0xffffff // flits op de punt
    if (anim === 'swing' && f < 2) {
      const cs = D.tr || ['#ffffff', '#ffe9b0', '#ff9a4a'], cx = (p.tx + 2) * S, cy = (p.ty + 2) * S, r = (13 + WLEN[D.wp] * wk) * S
      if (D.wp === 'bow') { for (let i = 0; i < (f ? 16 : 34); i++) for (const j of i > (f ? 11 : 27) ? [-1, 0, 1] : [0]) { const q = g.i(p.v[0] + (f ? 28 : 6) + i, p.v[1] - 1 + j); if (q >= 0) g.c[q] = g.e[q] = i > (f ? 6 : 20) ? 0xffffff : 0xffd98a } }
      else smear(g, cx, cy, min(r, 46 * S), f ? 1.5 : 2.3, f ? -.42 : .25, cs, (f ? 5 : 9) * S, f)
    }
    if (anim === 'swing' && (f === 1 || f === 2)) { // klap op de vloer
      const X = round((D.wp === 'flask' ? 30 : tip[0]) * S), cs = D.tr || ['#ffffff', '#ffe9b0', '#ff9a4a']; g.dy = 0
      if (D.wp !== 'bow') for (const [a, n] of [[.35, 9], [.9, 8], [1.57, 10], [2.2, 8], [2.8, 9]]) for (let k = f > 1 ? n * .6 : 3; k < n * (f > 1 ? 1.15 : 1); k++) { const q = g.i(X + cos(a) * k * S, -1 - sin(a) * k * S); if (q >= 0) g.c[q] = g.e[q] = C(cs[f > 1 ? 2 : k < 6 ? 0 : 1]) }
    }
    if (v === 'white') { for (let i = 0; i < g.c.length; i++) if (g.c[i] >= 0) g.c[i] = 0xfff8ec }
    if (v === 'char') for (let i = 0; i < g.c.length; i++) if (g.c[i] >= 0) { const q = g.c[i], l = ((q >> 16 & 255) * .4 + (q >> 8 & 255) * .45 + (q & 255) * .15) / 255; g.e[i] = -1; g.c[i] = mix(0x140f1a, 0x6a5a62, l * .8); if (H.hash(i * 1.7) < .07) { g.c[i] = 0xff7a2a; g.e[i] = 0xff5a1a } }
    if (v === 'char') { const X = round(p.hx * S), Y = round(p.hy * S); for (const e of [X, X + 3]) for (let k = 0; k < 4; k++) g.c[g.i(e + k % 2, Y + (k >> 1))] = k === 3 ? 0x140f1a : 0xffffff }
    const lag = (p.moving ? (p.f % 3 === 1 ? 0 : p.f % 3 === 2 ? -1 : 0) : 0) + ({ jump: -2, flinch: f ? -2 : -5, scream: -1 - f % 2, freeze: -2 - f, cheer: [0, 0, -2, -3][f], dance: [0, 0, -1, -2][f % 4], swing: [-2, 1, 0, 0][f], laugh: -(f % 2) }[anim] || 0)
    return { c: g.canvas(), e: g.canvas(g.e), ox: g.ox, oy: g.oy, w: g.w, h: g.h, hx: round(p.hx * S), hy: round((p.hy - 1 - p.hop) * S) + (anim === 'panic' ? lag * 2 - 1 : lag), top: p.hy }
  }
  // wie nog iets met Gloop te vereffenen heeft: verband om de arm (pleister en wenkbrauwen zitten in het gezicht)
  function grudgeMarks(g, p, D) {
    if (D.boss) return
    if (p.anim !== 'wind') { const m = p.kn; g.row(m[0] - 1, m[1], 3, 0xfff6e6).row(m[0] - 1, m[1] + 1, 3, 0xd8cfe0) }
    g.cut(0, 0)
  }
  function frame(type, anim, f, angry = false, v = '') {
    const k = type + anim + f + (angry ? '!' : '') + v; let q = cache.get(k)
    if (!q) cache.set(k, q = build(type, anim, f, angry, v)); return q
  }

  // ---------- losse effecten, vooraf getekend ----------
  const FX = {}
  function fxInit() {
    FX.flame = [0, 1, 2, 3].map(f => { // tong met zwaaiende punt
      const g = new P(13, 18, 6, 16), top = [13, 11, 14, 10][f]
      for (let j = 0; j <= top; j++) { const u = j / top, W = 3.6 * Math.pow(1 - u, .7) * (j === 0 ? .7 : 1), cx = sin(u * 3.4 + f * PI / 2) * 1.9 * u; for (let i = Math.ceil(cx - W); i <= cx + W; i++) { const k = u * .75 + abs(i - cx) / (W + .6) * .42; g.px(i, -j, k < .3 ? '#fff4b0' : k < .52 ? '#ffc83a' : k < .78 ? '#ff8424' : '#e0401c') } }
      g.px(f % 2 ? 3 : -3, -top + 1, '#ff8424'); g.cut().outline(.62); return g.canvas() })
    FX.star = [['..y..', '.yYy.', 'yYwYy', '.yYy.', '..y..'], ['.....', '..Y..', '.YwY.', '..Y..', '.....']].map(m => { const g = new P(5, 5, 0, 0); g.map(0, 0, m, { y: '#ffb52e', Y: '#ffe26a', w: '#ffffff' }).cut(); return g.canvas() })
    FX.sweat = (() => { const g = new P(4, 6, 0, 0); g.map(0, 0, ['.b..', '.bb.', 'bwbb', 'bbbd', '.dd.'], { b: '#8fe0ff', w: '#ffffff', d: '#4aa8f0' }).cut(); return g.canvas() })()
    FX.bang = (() => { const g = new P(8, 15, 0, 0); g.map(2, 1, ['WRRr', 'WRRr', 'RRRr', 'RRRr', 'RRRr', '.RR.', '.RR.', '.Rr.', '....', '.WR.', '.Rr.'], { R: '#ff3b3b', r: '#c41c34', W: '#ffc0b0' }).cut().outline(.85); return g.canvas() })()
    FX.breath = [0, 1, 2].map(f => { const g = new P(13, 11, 6, 6), r = [0xaab4da, 0xc6cdec, 0xdde2f7, 0xf2f5ff, 0xffffff]; g.el(-1, 0, 2 + f, 1.6 + f * .8, r); if (f) g.el(2, -1, 1.6 + f * .7, 1.4 + f * .6, r); g.cut(); return g.canvas() })
    FX.soul = [0, 1].map(f => { const g = new P(17, 17, 0, 0); g.map(1, 1, ['....yyyyy......', '...y.....y.....', '....yyyyy......', '.....www.......', '....wwwww......', '...wwkwkww.....', f ? 'll.wwwwwww.ll..' : '...wwwwwww.....', f ? 'lllwwkkkwwlll..' : '.llwwkkkwwll...', f ? '...wwwwwww.....' : 'lllwwwwwwwlll..', f ? '...wwwwwbb.....' : 'l..wwwwwbb..l..', '....wwwwb......', '.....wwb.......', f ? '......wb.......' : '.....wb........'], { y: '#ffe26a', w: '#f4fbff', b: '#b8d4f4', k: '#3a4a7a', l: '#d8ecff' }).cut().outline(.55); return g.canvas() })
    FX.eek = (() => { const g = new P(8, 11, 0, 0); g.map(2, 1, ['WWWy', 'WWWy', 'WWWy', '.Wy.', '.Wy.', '....', '.WW.', '.Wy.'], { W: '#ffffff', y: '#ffe26a' }).cut().outline(.85); return g.canvas() })()
    FX.grudge = [0, 1, 2].map(f => { const g = new P(17, 13, 0, 0), r = R('#6a5688'); g.el(5, 5, 3.4, 2.8, r).el(9, 4, 4, 3.4, r).el(12, 6, 2.8, 2.4, r).row(3, 7, 11, r[1]).cut(); g.row(6, 4, 2, '#2a1840').row(10, 4, 2, '#2a1840').px(7, 5, '#ff5a5a').px(10, 5, '#ff5a5a').cut(0, 0); if (f) g.px(8, 8, '#ffe26a').px(f > 1 ? 9 : 7, 9, '#ffe26a').px(8, 10, '#fff6c0').px(f > 1 ? 7 : 9, 11, '#ffe26a').cut(0, 0); g.outline(.8); return g.canvas() })
    // ijsblok en bel, half doorzichtig
    const ice = (w, h) => { const g = H.mk(w, h); g.fillStyle = 'rgba(120,200,255,.42)'; g.fillRect(1, 2, w - 2, h - 2); g.fillRect(3, 0, w - 7, 2); g.fillStyle = 'rgba(235,252,255,.85)'; g.fillRect(3, 0, w - 7, 1); g.fillRect(0, 3, 1, h - 6); g.fillRect(1, 1, 2, 2); g.fillRect(3, 4, 2, floor(h * .4)); g.fillRect(6, 4, 1, floor(h * .2)); for (let k = 0; k < 7; k++) { g.fillRect(w - 6 - k, h * .35 + k | 0, 1, 1); g.fillRect(w - 10 + (k >> 1), h * .6 + k | 0, 1, 1) } g.fillStyle = 'rgba(52,104,196,.75)'; g.fillRect(w - 1, 3, 1, h - 4); g.fillRect(2, h - 1, w - 4, 1); g.fillRect(w - 3, 1, 2, 2); g.fillStyle = 'rgba(74,140,230,.45)'; g.fillRect(w - 5, 5, 4, h - 7); g.fillRect(3, h - 5, w - 8, 4); g.fillStyle = 'rgba(200,244,255,.9)'; g.fillRect(0, h - 3, 3, 3); g.fillRect(w - 5, h - 2, 5, 2); g.fillRect(6, h - 2, 4, 2); return g.canvas }
    FX.ice = [ice(24, 27), ice(56, 56), ice(72, 60)]
    const bub = (rx, ry) => { const g = H.mk(rx * 2 + 3, ry * 2 + 3); for (let y = -ry; y <= ry; y++) for (let x = -rx; x <= rx; x++) { const d = hypot(x / (rx + .4), y / (ry + .4)), a = Math.atan2(y, x); if (d > 1.0) continue; let c; if (d > 1 - 1.3 / rx) c = a < -1.2 && a > -2.9 ? 'rgba(240,255,255,.95)' : 'rgba(120,190,255,.75)'; else if (d > .72 && d < .86 && a < -1.9 && a > -2.8) c = 'rgba(255,255,255,.85)'; else if (d > .75 && a > .3 && a < 1.3) c = 'rgba(200,150,255,.35)'; else c = 'rgba(110,170,255,.13)'; g.fillStyle = c; g.fillRect(x + rx + 1, y + ry + 1, 1, 1) } return g.canvas }
    FX.bub = [bub(15, 17), bub(30, 33), bub(40, 34)]
    FX.goo = [0, 1].map(f => { const g = new P(26, 9, 13, 7), r = R('#8fd43a'), v = R('#a04fd0'); g.el(0, 0, 11, 2, r).el(-6, -1, 3, 2, r).el(5, -1, 4, 2.4, r).px(-7, -2, r[4]).px(4, -3, r[4]).row(-3, 1, 7, v[2]).px(8, 0, v[3]).px(-9, 0, v[2]); g.col(-3 + f * 4, -4 + f, 4, r[3]).cut().outline(.7); return g.canvas() })
    FX.puff = [0, 1, 2, 3].map(f => { const g = new P(38, 28, 19, 22), r = R('#d8d0e4'); if (f < 2) g.el(0, -5, 6 - f * 2, 5 - f * 2, r).cut(); [[-1, -.1, 1], [-.75, -.65, .8], [-.2, -1, 1], [.45, -.85, .7], [.95, -.45, 1], [.8, .05, .75], [-.35, .08, .7], [.25, .1, .85]].forEach(([a, b, q], i) => { const d = [6, 9.5, 12, 14][f], z = [4.8, 4, 2.7, 1.3][f] * q; if (z > .7) g.el(a * d, -5 + b * d * .75 + (b > 0 ? 1 : 0), z, z, r).cut() }); g.outline(.45); return g.canvas() })
    FX.slim = (() => { const g = new P(22, 8, 11, 6), r = R('#6fd04a'); g.el(0, 0, 9, 2.4, r).el(-4, -1, 3, 2, r).px(-5, -2, r[4]).cut().outline(.7); return g.canvas() })()
  }

  // ---------- tekenen ----------
  const mem = new WeakMap(), HOPT = { flip: false, rot: 0 }
  function hat(ctx, id, x, y, flip, col) {
    if (!id) return
    if (H.hatart?.draw) { HOPT.flip = flip; HOPT.rot = 0; H.hatart.draw(ctx, id, x, y, HOPT); return }
    const r = R(col || '#d2404a'); const f = (a, b, w, h, c) => { ctx.fillStyle = '#' + c.toString(16).padStart(6, '0'); ctx.fillRect(x + a, y + b, w, h) }
    f(-8, -3, 16, 3, mix(r[0], INK, .5)); f(-5, -10, 10, 8, mix(r[0], INK, .5)); f(-7, -3, 14, 2, r[1]); f(-7, -3, 6, 1, r[3]); f(-4, -9, 8, 6, r[2]); f(-4, -9, 2, 6, r[3]); f(2, -9, 2, 6, r[1]); f(-4, -4, 8, 1, 0xffd65a)
  }
  // hoed van een baas: ook een kwart groter, vier tijdstappen vooraf (sommige hoeden branden of draaien)
  const bigHats = new Map()
  function hatBig(ctx, id, x, y, flip, col) {
    if (!id) return
    const f = floor(H.t * 6) % 4, k = id + (flip ? '<' : '') + f; let c = bigHats.get(k)
    if (!c || c.real !== !!H.hatart) {
      const n = 48, s = H.mk(n, n), t = H.t; H.t = f / 6 + .01; hat(s, id, 24, 40, flip, col); H.t = t
      const a = s.getImageData(0, 0, n, n).data; let g = new P(n, n, 24, 40); for (let i = 0; i < n * n; i++) if (a[i * 4 + 3] > 127) g.c[i] = a[i * 4] << 16 | a[i * 4 + 1] << 8 | a[i * 4 + 2]
      g = g.grow(BIG); c = { c: g.canvas(), ox: g.ox, oy: g.oy, real: !!H.hatart }; bigHats.set(k, c)
    }
    if (c.c) ctx.drawImage(c.c, x - c.ox, y - c.oy)
  }
  const hatFor = (D, ctx, id, x, y, flip) => (D.boss ? hatBig : hat)(ctx, id, x, y, flip, D.hat)
  // sprite met voeten op x,y
  function put(ctx, img, q, x, y, flip) { if (!img) return; if (flip) { ctx.save(); ctx.translate(x, 0); ctx.scale(-1, 1); ctx.drawImage(img, -q.ox - 1, y - q.oy); ctx.restore() } else ctx.drawImage(img, x - q.ox, y - q.oy) }
  function putS(ctx, img, q, x, y, flip, sx, sy) { if (!img) return; ctx.save(); ctx.translate(x, y); ctx.scale(flip ? -sx : sx, sy); ctx.drawImage(img, -q.ox - (flip ? 1 : 0), -q.oy); ctx.restore() }

  const kind = h => { if (h.type === 'knight' && h.armor === false) return 'knightbare'; const c = h.vill || h.cast; if (c && ALL['c_' + c]) return 'c_' + c; return h.look != null && ALL['look' + h.look] ? 'look' + h.look : h.type }
  function die(ctx, emi, h, D, m, x, y, flip) {
    const type = kind(h), t = h.dieT || 0, by = h.state === 'eaten' ? 'bite' : h.dieBy || '', an = h.visits > 0 || !!h.cast, b = D.boss, k = b ? 1.6 : 1, sz = b ? 1.7 : 1
    const showHat = h.state === 'dying' && t <= .1 || h.state === 'eaten' && t <= .1
    if (by === 'bite' || by === 'mimic') { // naar de bek getrokken en krimpend
      const u = min(1, t / (.42 * k)), e = u * u, q = frame(type, 'panic', floor(t * 30) % 12, an), gx = by === 'bite' ? (H.S?.gloop?.x ?? H.GLOOP.x) : x, gy = by === 'bite' ? (H.S?.gloop?.y ?? H.GLOOP.y) - 14 : y
      if (u >= 1) return
      const s = 1 - e * .85, X = round(x + (gx - x) * e), Y = round(y + (gy - y) * e - sin(u * PI) * 12); putS(ctx, q.c, q, X, Y, flip, s * (1 + e * .5), s); if (q.e) putS(emi, q.e, q, X, Y, flip, s * (1 + e * .5), s)
      if (showHat) hatFor(D, ctx, h.hat, X + (flip ? -q.hx : q.hx), Y + q.hy, flip); return
    }
    if (by === 'frost') {
      const c = FX.ice[b ? D.hw > 20 ? 2 : 1 : 0], w = c.width, hh = c.height, q = frame(type, 'panic', 1, an)
      if (t < .22 * k) { const j = t > .1 ? (floor(t * 40) % 2 ? 1 : -1) : 0; put(ctx, q.c, q, x + j, y, flip); ctx.drawImage(c, x - (w >> 1) + j, y - hh + 1); if (showHat) hatFor(D, ctx, h.hat, x + (flip ? -q.hx : q.hx), y + q.hy, flip); return }
      const u = (t - .22 * k) / .5; if (u >= 1) return // blok breekt in stukken
      ctx.globalAlpha = 1 - u * u; for (let i = 0; i < 9; i++) { const a = i % 3, d = i / 3 | 0, sx = floor(a * w / 3), sy = floor(d * hh / 3), sw = floor(w / 3), sh = floor(hh / 3), X = round(x - w / 2 + sx + (a - 1) * u * 24 * sz + (H.hash(i) - .5) * 9 * u), Y = round(min(y - sh * .5, y - hh + sy - sin(u * 2.4) * (13 - d * 3) + u * u * 34)); ctx.drawImage(q.c, q.ox - (w >> 1) + sx, q.oy - hh + sy, sw, sh, X, Y, sw, sh); ctx.drawImage(c, sx, sy, sw, sh, X, Y, sw, sh) } ctx.globalAlpha = 1; return
    }
    if (by === 'fire' || by === 'tesla') {
      const zap = by === 'tesla' ? .32 : 0, q = frame(type, t < zap ? 'panic' : 'idle', 0, an, t < zap && !D.boss && !D.ghost && floor(t * 22) % 2 === 0 ? 'bones' : t < zap && floor(t * 22) % 2 ? 'white' : 'char'), u = (t - zap - .35) / (.4 * k)
      if (u < 0) { const j = floor(t * 30) % 2; put(ctx, q.c, q, x + (t < zap ? j : 0), y, flip); put(emi, q.e, q, x + (t < zap ? j : 0), y, flip); if (showHat) hatFor(D, ctx, h.hat, x + (flip ? -q.hx : q.hx), y + q.hy, flip); return }
      if (u >= 1) { // de ogen snappen het nog niet
        const w = round(6 * sz + 4); ctx.fillStyle = '#2a2230'; ctx.fillRect(x - w, y - 2, w * 2, 2); ctx.fillStyle = '#4a3c4c'; ctx.fillRect(x - w + 2, y - 4, w * 2 - 5, 2); if (floor(t * 9) % 4) for (const e of [-4, 1]) { ctx.fillStyle = '#ffffff'; ctx.fillRect(x + e, y - 7, 3, 3); ctx.fillStyle = '#140f1a'; ctx.fillRect(x + e + 1, y - 6, 1, 1) } return }
      for (let i = 0; i < 12; i++) { const H0 = floor(q.h / 12), s = min(1, max(0, u * 1.7 - i * .06)), dy = round(s * s * (q.oy - i * H0)); if (dy > q.oy - (i + 1) * H0) continue; ctx.globalAlpha = 1 - s * .6; ctx.drawImage(q.c, 0, i * H0, q.w, H0, x - q.ox + round(sin(i * 2 + t * 18) * s * 3), y - q.oy + i * H0 + dy, q.w, H0) } ctx.globalAlpha = 1
      ctx.fillStyle = '#2a2230'; const w = round(6 * sz + u * 4); ctx.fillRect(x - w, y - 2, w * 2, 2); ctx.fillStyle = '#4a3c4c'; ctx.fillRect(x - w + 2, y - 3, w * 2 - 5, 1); return
    }
    if (by === 'spit' || by === 'glue') { // lost op in slijm
      const u = min(1, t / (.6 * k)), q = frame(type, 'stun', floor(t * 8) % 2, an); if (u >= 1) return
      putS(ctx, q.c, q, x, y, flip, 1 + u * .5, 1 - u * .93); ctx.drawImage(FX.slim, x - round(11 * sz), y - round(6 * sz), round(22 * sz), round(8 * sz)); if (showHat) hatFor(D, ctx, h.hat, x + (flip ? -q.hx : q.hx), y + q.hy, flip); return
    }
    const kk = t / k, at0 = showHat && (() => hatFor(D, ctx, h.hat, x + (flip ? -q0.hx : q0.hx), y + q0.hy, flip)), q0 = frame(type, 'stun', 0, an), s1 = flip ? -1 : 1
    const poof = (X, Y, u, z = 1) => { const f = floor(u * 4); if (f >= 0 && f < 4) ctx.drawImage(FX.puff[f], X - round(19 * sz * z), Y - round(22 * sz * z), round(38 * sz * z), round(28 * sz * z)) }
    const spin = (q, X, Y, a, s, sy = s) => { ctx.save(); ctx.translate(round(X), round(Y)); ctx.rotate(a); ctx.scale(flip ? -s : s, sy); ctx.drawImage(q.c, -q.ox, -q.oy + 11 * (b ? 1.6 : 1)); ctx.restore() }
    if (by === 'axe') { // de benen rennen nog even door, de rest kijkt verbaasd toe
      const q = frame(type, 'panic', floor(t * 34) % 12, an), top = frame(type, 'freeze', floor(t * 16) % 2, an), cut = top.oy - round(9 * sz)
      if (kk < .06) { put(ctx, frame(type, 'stun', 0, an, 'white').c, q0, x, y, flip); if (at0) at0(); return }
      if (kk < .62) { const lx = x + s1 * round(max(0, kk - .1) * 70), cl = q.oy - round(9 * sz); ctx.save(); ctx.translate(lx, 0); ctx.scale(s1, 1); ctx.drawImage(q.c, 0, cl, q.w, q.h - cl, -q.ox, y - q.oy + cl, q.w, q.h - cl); ctx.restore() } else poof(x + s1 * round(36), y, (kk - .62) / .24, .7)
      const u = max(0, kk - .16), fall = min(round(9 * sz), round(u * u * 160)); if (kk < .68) { ctx.save(); ctx.translate(x, 0); ctx.scale(s1, 1); ctx.drawImage(top.c, 0, 0, top.w, cut, -top.ox, y - top.oy + fall, top.w, cut); ctx.restore() } else poof(x, y, (kk - .68) / .22)
      if (at0) at0(); return
    }
    if (by === 'spikes') { // lek geprikt: leeglopende ballon
      if (kk < .1) { putS(ctx, q0.c, q0, x, y - round(kk * 90), flip, 1 + kk * 3, 1 + kk * 2); if (at0) at0(); return }
      const u = min(1, (kk - .1) / .68), P1 = v => [x + sin(v * 15) * (24 - v * 6) * s1, y - 20 - sin(v * PI * .9) * 16 - v * 6]; if (u >= 1) { poof(...P1(1).map(round), (kk - .78) / .12, .4); return }
      for (let i = 1; i < 5; i++) { const v = u - i * .045; if (v < 0) continue; const [X, Y] = P1(v); ctx.globalAlpha = .75 - i * .15; ctx.drawImage(FX.breath[min(2, i >> 1)], round(X) - 6, round(Y) - 6) } ctx.globalAlpha = 1
      const [X, Y] = P1(u); spin(frame(type, 'freeze', floor(t * 16) % 2, an), X, Y, u * 21, 1 - u * .8, (1 - u * .8) * (1 + sin(t * 60) * .15)); return
    }
    if (by === 'slam') { // plat als papier, dwarrelt nog even
      if (kk < .1) { putS(ctx, q0.c, q0, x, y, flip, 1 + kk * 5, max(.14, 1 - kk * 9)); if (at0) at0(); return }
      const u = (kk - .1) / .56; if (u >= 1) { poof(x, y, (kk - .66) / .2, .8); return }
      const a = sin(u * 11) * .42, Y = y - 4 - sin(min(1, u * 1.05) * PI) * 26; ctx.save(); ctx.translate(round(x + sin(u * 11) * 9), round(Y)); ctx.rotate(a); ctx.scale(s1 * 1.35, .34); ctx.drawImage(q0.c, -q0.ox, -q0.oy + 12); ctx.restore(); return
    }
    if (by === 'spring') { // tegen het plafond, blijft plakken, laat los
      const top = b ? 58 : 45; if (kk < .13) { const u = kk / .13; spin(frame(type, 'panic', 2, an), x, y - 11 - (top - 13) * u, u * 6.2 * s1, 1, 1.2); return }
      if (kk < .46) { const w = kk < .24 ? 1 + sin(kk * 90) * .1 : 1, sl = max(0, kk - .36) * 26; ctx.save(); ctx.translate(x, y - top + round(sl)); ctx.scale(s1 * 1.5 * w, -.26 / w - sl * .04); ctx.drawImage(q0.c, -q0.ox, -q0.oy); ctx.restore(); return }
      const u = (kk - .46) / .2; if (u < 1) { spin(frame(type, 'flinch', 0, an), x, y - 11 - (top - 14) * (1 - u * u), 0, 1); return } poof(x, y, (u - 1) * .9); return
    }
    if (by === 'portal' || by === 'magnet') { const u = min(1, kk / .62); if (u < 1) spin(frame(type, 'panic', floor(t * 30) % 12, an), x + sin(u * 12) * 10 * (1 - u), y - 14 + cos(u * 12) * 6 * (1 - u), u * u * 16, 1 - u * .95); else poof(x, y - 4, (kk - .62) / .2, .6); return }
    // trekharmonica: plat, veert twee keer terug, poef
    const q = frame(type, 'stun', floor(t * 14) % 2, an, t < .06 ? 'white' : ''), s = t < .06 ? 1 : kk < .16 ? max(.16, 1 - (t - .06) * 12) : .16 + abs(sin((kk - .16) * 13)) * .62 * max(0, 1 - (kk - .16) * 1.6)
    if (kk < .52) putS(ctx, q.c, q, x, y, flip, 1 + (1 - s) * .6, s); else poof(x, y, (kk - .52) / .3)
    if (at0) at0()
  }
  // zieltje: zwaait en gaat, hoort bij elke sterfscène behalve opgegeten worden
  function soul(ctx, emi, h, x, y, u) {
    if (u <= 0 || u >= 1) return
    const c = FX.soul[floor(H.t * 9) % 2], X = x + round(sin(u * 7 + (h.uid || 0)) * 4) - 8, Y = y - 16 - round(u * 26) - 8; ctx.globalAlpha = emi.globalAlpha = u < .7 ? .92 : (1 - u) * 3; ctx.drawImage(c, X, Y); emi.globalAlpha *= .35; emi.drawImage(c, X, Y); ctx.globalAlpha = emi.globalAlpha = 1
  }

  function bar(ctx, emi, h, x, y, w) {
    const k = H.clamp(h.hp / h.maxHp, 0, 1), n = max(1, round((w - 2) * k)), X = x - (w >> 1), c = k > .55 ? '#7be04a' : k > .28 ? '#ffc23d' : '#ff4a4a', d = k > .55 ? '#3f9a3a' : k > .28 ? '#c9802a' : '#b0243a'
    ctx.fillStyle = '#1a1030'; ctx.fillRect(X, y, w, 4); ctx.fillStyle = '#4a3a62'; ctx.fillRect(X + 1, y + 1, w - 2, 2)
    ctx.fillStyle = c; ctx.fillRect(X + 1, y + 1, n, 1); ctx.fillStyle = d; ctx.fillRect(X + 1, y + 2, n, 1)
    emi.globalAlpha = .55; emi.fillStyle = c; emi.fillRect(X + 1, y + 1, n, 1); emi.fillStyle = d; emi.fillRect(X + 1, y + 2, n, 1); emi.globalAlpha = 1
  }

  const b0 = D => D.boss ? 1.6 : 1
  function draw(ctx, emi, h) {
    const type = kind(h), D = ALL[type]; if (!D) return
    let m = mem.get(h); if (!m) mem.set(h, m = { t0: H.t, walk: -1, moveT: -9, fly: 0, fright: -9, act: '', actT0: H.t, px: h.x, back: false, fr: null })
    const st = h.st || {}, b = D.boss, an = h.visits > 0, mad = an || !!h.enraged || !!h.cast && !h.vill, w = h.walk ?? h.x, seed = (h.uid || 0) * 1.37
    if (w !== m.walk) { m.walk = w; m.moveT = H.t }
    let x = round(h.x), y = round(h.y), flip = h.dir < 0
    if (h.state === 'dying' || h.state === 'eaten') { die(ctx, emi, h, D, m, x, y, flip); if (h.state === 'dying' && h.dieBy !== 'mimic' && h.dieBy !== 'bite' && !D.ghost) soul(ctx, emi, h, x, y, ((h.dieT || 0) / (b0(D)) - .4) / .5); return }
    const frozen = st.freeze > 0, stun = st.stun > 0, fly = st.fly > 0, climb = (h.state === 'shaft' || h.state === 'ladder') && !fly
    const act = !frozen && !stun && !fly && h.act || '', P0 = h.pose, sw = H.t - (h.swing ?? -9), civ = !!(h.act !== undefined || h.vill) && !D.keep
    if (act !== m.act) { m.act = act; m.actT0 = H.t }
    const at = h.actT ?? H.t - m.actT0
    let anim, f = 0, rot = 0, shiver = 0
    const cyc = s => floor((w / (4 * s) % 1 + 1) % 1 * 12)
    if (fly) {
      if (st.fly > m.fly + .001 || !m.fly) { m.flyMax = st.fly; m.back = false } if (abs(h.x - m.px) > .05) m.back = (h.x - m.px) * h.dir < 0
      m.fly = st.fly; const u = 1 - st.fly / m.flyMax; anim = 'jump'; f = u > .5 ? 1 : 0
      if (abs(h.y - (H.LANES[h.lane] ?? h.y)) < 1) y -= round(sin(u * PI) * (m.back ? 16 : 12))
      if (m.back) { rot = floor(u * 7.9) % 4; anim = 'panic' }
    } else if (!frozen && !stun && h.wind > 0) { // uithalen: eerst omhoog, dan trillen, dan rood
      const k = 1 - h.wind / (h.windMax || h.wind); anim = 'wind'; f = k < .14 ? 0 : (k > .58 ? 3 : 1) + floor(H.t * 20) % 2; if (k > .3) shiver = floor(H.t * 24) % 2; flip = (h.face || h.dir) < 0; m.fly = 0
    } else if (!frozen && !stun && sw >= 0 && sw < .42) { anim = 'swing'; f = sw < .07 ? 0 : sw < .15 ? 1 : sw < .29 ? 2 : 3; flip = (h.face || h.dir) < 0; m.fly = 0 }
    else if (!frozen && !stun && (h.open > 0 || P0 && P0.kind)) { // bazen
      const kd = h.open > 0 ? 'tired' : P0.kind, u = P0?.d > 0 ? H.clamp((P0.t || 0) / P0.d, 0, 1) : 0; m.fly = 0; if (h.face && kd !== 'tired') flip = h.face < 0
      if (kd === 'throw') { anim = 'throw'; f = u < .18 ? 0 : u < .56 ? 1 : u < .78 ? 2 : 3; if (f === 1) shiver = floor(H.t * 24) % 2 }
      else if (kd === 'charge') { anim = 'charge'; f = floor(H.t * 26) % 12 }
      else if (kd === 'wind') { anim = 'wind'; f = u < .14 ? 0 : (u > .58 ? 3 : 1) + floor(H.t * 20) % 2 }
      else if (kd === 'swing') { anim = 'swing'; f = min(3, floor(u * 4)) }
      else { anim = ACT[kd] ? kd : 'cast'; f = floor(H.t * ({ tired: 5, laugh: 10 }[anim] || 8)) % ACT[anim] }
    } else if (act && act !== 'idle' && act !== 'walk') { // dorp en verhaal
      m.fly = 0
      if (act === 'run') { anim = 'panic'; f = H.t - m.moveT < .12 ? cyc(D.run || (D.s || 4) + 1.5) : floor(H.t * 20) % 12 }
      else if (act === 'throw') { f = at < .14 ? 0 : at < .3 ? 1 : at < .42 ? 2 : 3; anim = at < .7 ? 'throw' : 'idle'; if (anim === 'idle') f = floor(H.t * 2.6 + seed) % 4 }
      else if (act === 'hide') { anim = 'hide'; const u = (at + seed) % 2.6; f = u < 1.9 ? floor(H.t * 14) % 2 : 2 + (u > 2.2 ? 1 : 0) }
      else { anim = ACT[act] ? act : 'idle'; const sp = { dance: 9, wave: 7, freeze: 16, scream: 11, cower: 13, cheer: 8, talk: 6 }[act] || 2.6; f = floor((act === 'dance' ? H.t : at) * sp + (act === 'dance' ? (h.uid || h.look || 0) % 2 * 4 : 0)) % (ACT[act] || 4) }
    } else if (H.t - m.fright < .5 && !frozen && !stun && !climb) { anim = 'flinch'; f = H.t - m.fright < .3 ? 0 : 1; m.fly = 0 // Gloop komt vlakbij uit de vloer
    } else {
      m.fly = 0
      const mv = H.t - m.moveT < .12
      if (climb) { anim = 'climb'; f = floor(((h.y / 4) % 4 + 4) % 4) }
      else if (stun) { anim = 'stun'; f = floor(H.t * 4 + seed) % 2 }
      else if (h.state === 'steal') { anim = 'grab'; f = floor(H.t * 6 + seed) % 2 }
      else if (h.loot) { anim = h.state === 'flee' ? 'haul' : 'carry'; f = cyc(anim === 'haul' ? D.run || (D.s || 4) + 1.5 : D.s || 4) }
      else if (h.state === 'flee') { anim = 'panic'; f = mv ? cyc(D.run || (D.s || 4) + 1.5) : floor(H.t * 20) % 12 }
      else if (mv) { anim = 'walk'; f = cyc(D.s || 4) }
      else { anim = 'idle'; f = floor(H.t * 2.6 + seed) % 4 }
    }
    m.px = h.x
    if (frozen && m.fr) { [anim, f] = m.fr } else if (m.fr) { m.fr[0] = anim; m.fr[1] = f } else m.fr = [anim, f]
    if (D.ghost) y -= 2 + round(sin(H.t * 3 + seed) * 1.5); if (D.float && !climb && anim !== 'tired') y -= D.float + round(sin(H.t * 2.2) * 1.6)
    const since = H.t - (h.hit ?? -9), hit = since >= 0 && since < .1, q = frame(type, anim, f, mad, hit ? 'white' : civ ? 'civ' : '')
    if (hit) x -= h.dir < 0 ? -1 : 1
    x += shiver
    const HX = x + (flip ? -q.hx : q.hx), HY = y + q.hy, al = D.ghost ? (h.phase !== false ? .72 : .94) : 1
    if (D.light) H.light(x, y - round(D.light[0] * BIG), D.light[1], D.light[2], D.light[3])
    if (st.slow > 0) ctx.drawImage(FX.goo[floor(H.t * 3) % 2], x - 13, y - 6)
    ctx.globalAlpha = al
    if (rot) { ctx.save(); ctx.translate(x, y - 12); ctx.rotate(rot * PI / 2 * (flip ? 1 : -1)); put(ctx, q.c, q, 0, 12, flip); hatFor(D, ctx, h.hat, flip ? -q.hx : q.hx, 12 + q.hy, flip); ctx.restore() }
    else { put(ctx, q.c, q, x, y, flip); hatFor(D, ctx, h.hat, HX, HY, flip) }
    ctx.globalAlpha = 1
    if (!rot && !hit) { if (D.ghost) { emi.globalAlpha = h.phase !== false ? .1 : .04; put(emi, q.c, q, x, y, flip); emi.globalAlpha = 1 } put(emi, q.e, q, x, y, flip) }
    else if (hit && !rot) { emi.globalAlpha = .5; put(emi, q.c, q, x, y, flip); emi.globalAlpha = 1 }
    if (h.type === 'archmage') for (let i = 0; i < 5; i++) { const a = H.t * 1.5 + i * TAU / 5, X = round(x + cos(a) * 22), Y = round(y - 20 + sin(a) * 6); if (sin(a) > -.3 || abs(cos(a)) > .6) { emi.fillStyle = i % 2 ? '#c878ff' : '#ffd65a'; emi.fillRect(X - 1, Y, 3, 1); emi.fillRect(X, Y - 1, 1, 3); emi.fillStyle = '#fff'; emi.fillRect(X, Y, 1, 1) } }
    const hw = b ? D.hw * BIG : 9, tall = b ? 2 : 1
    // toestanden
    if (st.burn > 0) for (let i = 0; i < (b ? 5 : 3); i++) { const c = FX.flame[(floor(H.t * 11) + i * 2) % 4], X = x + round((i - (b ? 2 : 1)) * hw * (b ? .42 : .6)) - 6, Y = y - 15 - (i % 2) * (b ? 15 : 3); ctx.drawImage(c, X, Y); emi.globalAlpha = .5; emi.drawImage(c, X, Y); emi.globalAlpha = 1 }
    if (st.slow > 0) { ctx.fillStyle = '#a4e84a'; const k = floor(H.t * 5) % 5; ctx.fillRect(x - 5, y - 5 + min(3, k), 1, 3); ctx.fillStyle = '#b060e0'; ctx.fillRect(x + 4, y - 7 + min(4, (k + 2) % 5), 1, 3) }
    if (frozen) { const c = FX.ice[b ? D.hw > 20 ? 2 : 1 : 0]; ctx.drawImage(c, x - (c.width >> 1), y - c.height + 1); emi.fillStyle = '#e8fcff'; const k = floor(H.t * 3) % 4; emi.fillRect(x - (c.width >> 1) + 4 + k * 4, y - c.height + 6 + k * 3, 1, 1) }
    if (h.shield > 0) { const c = FX.bub[b ? D.hw > 20 ? 2 : 1 : 0], Y = y - (b ? 28 : 13) - (c.height >> 1); ctx.drawImage(c, x - (c.width >> 1), Y); emi.globalAlpha = .4 + .1 * sin(H.t * 5); emi.drawImage(c, x - (c.width >> 1), Y); emi.globalAlpha = 1 }
    if (stun) for (let i = 0; i < 3; i++) { const a = H.t * 5 + i * TAU / 3, X = round(HX + cos(a) * 9) - 2, Y = round(HY - (h.hat ? b ? 17 : 13 : 7) + sin(a) * 3) - 2; emi.drawImage(FX.star[sin(a) > 0 ? 0 : 1], X, Y); ctx.drawImage(FX.star[sin(a) > 0 ? 0 : 1], X, Y) }
    if (anim === 'tired') { // uitgeput: zweet in het rond, sterretjes, hijgwolkjes
      for (let i = 0; i < 4; i++) { const u = (H.t * 1.3 + i * .25) % 1, d = i % 2 ? 1 : -1; ctx.drawImage(FX.sweat, HX + round(d * (8 + u * 12)) - 2, HY - 4 - round(sin(u * PI) * 9) + round(u * 8)) }
      for (let i = 0; i < 3; i++) { const a = H.t * 3.4 + i * TAU / 3, X = round(HX + cos(a) * 14) - 2, Y = round(HY - (h.hat ? 20 : 9) + sin(a) * 4) - 2, c = FX.star[sin(a) > 0 ? 0 : 1]; emi.drawImage(c, X, Y); ctx.drawImage(c, X, Y) }
      const u = H.t * 1.25 % 1; if (u < .75) { const c = FX.breath[floor(u * 4)]; ctx.globalAlpha = .85 - u * .7; ctx.drawImage(c, HX + (flip ? -1 : 1) * round(12 + u * 14) - 6, HY + 3 - round(u * 5)); ctx.globalAlpha = 1 }
    }
    if (anim === 'laugh' && b) for (let i = 0; i < 3; i++) { const u = (H.t * 2.4 + i / 3) % 1, a = -.5 + i * .5, d = 13 + u * 11, X = HX + (flip ? -1 : 1) * round(cos(a) * d), Y = HY + 2 - round(sin(a) * d * .9); emi.fillStyle = ctx.fillStyle = u < .5 ? '#ffffff' : '#ffd98a'; for (const g of [ctx, emi]) { g.fillRect(X - 1, Y, 3, 1); g.fillRect(X, Y - 1, 1, 3) } }
    if (anim === 'flinch') { const Y = HY - (h.hat ? 27 : 20); ctx.drawImage(FX.eek, HX - 4, Y); emi.globalAlpha = .7; emi.drawImage(FX.eek, HX - 4, Y); emi.globalAlpha = 1 }
    if ((h.state === 'flee' || act === 'run' || act === 'cower' || act === 'hide') && !climb) for (let i = 0; i < 2; i++) { const u = (H.t * 2.2 + i * .5 + seed) % 1, d = i ? 1 : -1; ctx.drawImage(FX.sweat, HX + round(d * (7 + u * 6)) - 2, HY - round(sin(u * PI) * 7)) }
    // wrok
    const topY = HY - (h.hat ? b ? 18 : 14 : 5)
    let over = topY - 5
    if (an) {
      const age = H.t - m.t0
      if (age < 1.8) { const Y = topY - (h.hp < h.maxHp ? 21 : 17) - round(abs(sin(min(age, 1.2) * 7.8)) * 5 * max(0, 1 - age)); if (age < 1.5 || floor(H.t * 16) % 2) { ctx.drawImage(FX.bang, HX - 4, Y); emi.drawImage(FX.bang, HX - 4, Y) } }
      else { const u = (H.t + seed) % 3.4, g = FX.grudge[u < .12 ? 1 : u < .24 ? 2 : u > .34 && u < .44 ? 1 : 0], X = HX - (flip ? -2 : 19) + round(sin(H.t * 1.7 + seed)), Y = topY - 3; ctx.drawImage(g, X, Y); emi.globalAlpha = g === FX.grudge[0] ? .25 : .7; emi.drawImage(g, X, Y); emi.globalAlpha = 1 }
    }
    if (h.hp < h.maxHp && h.hp > 0) bar(ctx, emi, h, HX, min(over, y - (b ? 62 : 38)), b ? 40 : 16)
  }

  // ---------- portretten ----------
  // Groter gezicht (17 px), eigen trekken per soort. Hoed 1,5 keer groter met randen die netjes blijven.
  function hat15(id, col) {
    const n = 40, s = H.mk(n, n); hat(s, id, 20, 32, false, col); const a = new Uint32Array(s.getImageData(0, 0, n, n).data.buffer), A = (x, y) => x < 0 || y < 0 || x >= n || y >= n ? 0 : a[y * n + x]
    const o = H.mk(60, 60), im = o.createImageData(60, 60), d = new Uint32Array(im.data.buffer)
    for (let y = 0; y < 60; y++) for (let x = 0; x < 60; x++) { // Scale3x, daarna elke tweede pixel
      const X = x * 2 + 1, Y = y * 2 + 1, sx = X / 3 | 0, sy = Y / 3 | 0, i = X % 3, j = Y % 3, E = A(sx, sy), Bq = A(sx, sy - 1), Dq = A(sx - 1, sy), F = A(sx + 1, sy), Hh = A(sx, sy + 1); let v = E
      if (Bq !== Hh && Dq !== F) { if (i === 0 && j === 0 && Dq === Bq) v = Dq; else if (i === 2 && j === 0 && Bq === F) v = F; else if (i === 0 && j === 2 && Dq === Hh) v = Dq; else if (i === 2 && j === 2 && Hh === F) v = F }
      d[y * 60 + x] = v
    } o.putImageData(im, 0, 0); return o.canvas // anker op 30,48
  }
  const ports = new Map()
  function portrait(type, hatId) {
    const D = ALL[type] || T.peasant, key = type + '|' + hatId; if (ports.has(key) && (!!H.hatart === ports.get(key).real)) return ports.get(key).c
    const o = H.mk(32, 32), bg = R(D.bg), css = v => '#' + v.toString(16).padStart(6, '0')
    for (let y = 0; y < 32; y++) for (let x = 0; x < 32; x++) { const d = hypot(x - 12, y - 11) + ((x + y) & 1) * 1.6; o.fillStyle = css(d < 11 ? mix(bg[2], bg[3], .35) : d < 18 ? bg[2] : d < 24 ? mix(bg[2], bg[1], .6) : bg[1]); o.fillRect(x, y, 1, 1) }
    const g = new P(32, 32, 0, 0), W = 0xfffaf0, K = 0x22163a, cx = 16, cy = 20
    const sh = (r, w = 11, y = 26) => { g.poly([[cx - w + 3, y], [cx + w - 3, y], [cx + w, y + 3], [cx + w, 32], [cx - w, 32], [cx - w, y + 3]], r) }
    const hd = (sk, hr, rx = 7.6, ry = 7.2) => { g.el(cx, cy, rx, ry, sk, .12); if (hr) for (let j = -8; j <= 8; j++) for (let i = -8; i <= 8; i++) if ((i / (rx + .25)) ** 2 + (j / (ry + .25)) ** 2 <= 1 && (j < -3 || i < -4 - (j > 2 ? 1 : 0)) && j < 5) g.px(cx + i, cy + j, hr[i + j < -8 ? 3 : i + j > -3 ? 1 : 2]); g.cut(); g.px(cx - 5, cy, sk[3]).px(cx - 5, cy + 1, sk[3]).px(cx - 4, cy, sk[3]).px(cx - 4, cy + 1, sk[1]).px(cx - 4, cy + 2, sk[1]).px(cx - 5, cy + 2, sk[2]).cut(0, 0) }
    const eyes = (o = {}) => { const { t = 'n', iris = K, w = W, brow, y = 18 } = o; for (const [e, inn] of [[14, 1], [20, 0]]) { if (t === 'n') g.map(e, y, ['www', 'wII', 'wIk'], { w: o.w ?? W, I: iris, k: K }); if (t === 'c') g.map(e, y + 1, ['kkk', '...'], { k: K }).px(e - 1, y + 2, K).px(e + 3, y + 2, K); if (t === 'm') g.map(e, y, ['kkk', 'wII', 'wIk'], { w: o.w ?? W, I: iris, k: K }); if (brow !== undefined) { const b = C(brow), s = o.slant || 0; for (let k = 0; k < 4; k++) { const q = inn ? k : 3 - k; g.px(e - (inn ? 1 : 0) + k, y - 2 + (s > 0 ? q >> 1 : s < 0 ? -(q >> 1) + 0 : 0), b) } } } g.cut(0, 0) }
    const nose = (sk, big, c) => { const r = c || sk; g.px(23, 21, r[4]).px(24, 21, r[2]).px(23, 22, r[2]).px(24, 22, r[1]); if (big) g.px(25, 21, r[2]).px(25, 22, r[1]).px(24, 20, r[3]).px(23, 20, r[4]).row(23, 23, 2, r[1]); g.cut(0, .25) }
    const mouth = m => { const c = '#6a1c30'; if (m === 'smile') g.row(17, 25, 4, c).px(16, 24, c).px(21, 24, c); if (m === 'grin') g.row(16, 24, 6, c).row(17, 25, 4, W).row(17, 26, 4, c); if (m === 'open') g.row(17, 24, 4, c).row(16, 25, 5, '#8a1c34').row(17, 26, 3, '#e0607a'); if (m === 'flat') g.row(17, 25, 4, c); if (m === 'smirk') g.row(17, 25, 3, c).px(20, 24, c).px(21, 23, c); if (m === 'pout') g.row(18, 24, 3, c).px(17, 25, c).px(21, 25, c); g.cut(0, 0) }
    const blush = c => g.row(14, 22, 3, c).row(21, 23, 2, c).cut(0, 0)
    const F = {
      peasant() { const s = SK.a; sh(R('#e8d3a4')); const v = R('#4e78b8'); g.poly([[11, 28], [21, 28], [22, 32], [10, 32]], v).col(11, 26, 3, v[2]).col(21, 26, 3, v[1]).px(11, 28, '#ffd65a').px(21, 28, '#ffd65a').cut(); hd(s, R('#b9662c')); blush('#e8826a'); eyes({ iris: '#5a8a3a', brow: '#8a481c' }); nose(s, 1, R('#ee9a7a')); mouth('smile'); g.ln(21, 24, 28, 22, 1, R('#ffe27a')).px(28, 21, '#ffe27a').px(29, 22, '#e3b34c').cut(0, 0) },
      thief() { const s = SK.e, k = R('#4a3d68'); sh(R('#ece6ee')); for (const y of [27, 30]) for (let x = 0; x < 32; x++) if (g.t[y * 32 + x] >= 0) g.t[y * 32 + x] = k[2]; g.cut(); g.poly([[10, 25], [22, 25], [17, 30]], R('#d9455f')).cut(); hd(s, R('#54391f')); g.row(8, 18, 17, k[2]).row(8, 19, 17, k[1]).row(9, 20, 16, k[1]).row(12, 17, 12, k[2]).row(13, 21, 4, k[0]).row(20, 21, 4, k[0]).cut(0, 0); eyes({ iris: '#7b4ac0', t: 'm' }); nose(s); mouth('smirk') },
      knight() { const s = SK.a, st = R('#a9b8d2'), m = R('#a9632e'); sh(R('#3f6fd1')); g.cut(); g.el(5, 29, 5, 4, st).cut().el(27, 29, 5, 4, st).cut(); g.row(10, 26, 13, st[3]).row(10, 27, 13, st[1]).cut(); hd(s, R('#7c4a2a')); eyes({ iris: '#3f6fd1', brow: '#7c4a2a' }); nose(s, 1); g.row(15, 24, 10, m[2]).row(15, 24, 4, m[3]).row(14, 25, 4, m[1]).row(22, 25, 4, m[1]).px(13, 24, m[2]).px(12, 23, m[3]).px(26, 24, m[2]).px(27, 23, m[2]).cut(0, .3); g.row(18, 26, 3, '#6a1c30').cut(0, 0) },
      mage() { const s = SK.e, w = R('#e8e6f6'); sh(R('#5a4fd6')); g.px(8, 29, '#ffe27a').px(25, 30, '#ffe27a').cut(); hd(s, w); g.poly([[10, 23], [24, 23], [25, 28], [20, 32], [12, 32]], w).ln(15, 26, 15, 31, 1, [0, 0, w[1]]).ln(20, 26, 19, 31, 1, [0, 0, w[1]]).cut(0, .3); eyes({ iris: '#4a7ae8', brow: w[4], slant: -1 }); nose(s, 1); g.row(15, 24, 4, w[4]).row(20, 24, 5, w[4]).px(14, 25, w[4]).px(25, 25, w[3]).cut(0, .25) },
      bard() { const s = SK.e, h = R('#f3cf58'); sh(R('#e0529f')); g.cut(); g.el(5, 29, 5, 4, R('#2fb7ad')).cut(); g.row(9, 26, 15, '#fff4dc').row(10, 27, 13, '#dccbd8').cut(); g.el(9, 24, 3.4, 4, h).cut(); hd(s, h); blush('#f58f8f'); eyes({ t: 'c', brow: '#c98a2c' }); nose(s); mouth('open') },
      priest() { const s = SK.b; sh(R('#f0e9da')); g.col(12, 26, 6, '#c23b4e').col(13, 26, 6, '#c23b4e').col(20, 26, 6, '#a32f45').col(21, 26, 6, '#a32f45').cut(); g.el(17, 26, 6.5, 2.6, s).cut(); hd(s, 0); g.el(9, 19, 2, 4, R('#8b6a4c')).cut(0, .2); blush('#e4705c'); eyes({ t: 'c' }); nose(s, 1); mouth('smile') },
      dwarf() { const s = SK.b, b = R('#f0863a'); sh(R('#a33b44'), 14); g.cut(); hd(s, b, 8, 7); g.poly([[8, 21], [25, 22], [27, 27], [24, 32], [9, 32], [6, 27]], b); for (const x of [11, 15, 19, 23]) g.ln(x, 26, x + (17 - x) * .15, 31, 1, [0, 0, b[1]]); g.px(9, 25, b[4]).px(13, 28, b[3]).cut(0, .3); eyes({ iris: '#6a4a2a', brow: b[0], slant: 1 }); nose(s, 1, R('#ee8a6a')); g.row(14, 24, 11, b[3]).row(13, 25, 3, b[3]).row(24, 25, 3, b[2]).cut(0, .3) },
      ranger() { const s = SK.a, h = R('#d8582e'); g.ln(3, 24, 6, 31, 3, R('#96643c')).px(2, 21, '#ff6a5a').px(4, 20, '#fff4dc').px(2, 22, '#d9b98a').px(4, 21, '#d9b98a').cut(); sh(R('#2f7a55')); g.row(15, 28, 3, '#ffd65a').cut(); g.ln(8, 22, 7, 30, 4, h).row(6, 29, 4, '#58a94e').cut(); hd(s, h); for (const [a, b] of [[15, 22], [17, 23], [22, 23], [20, 22]]) g.px(a, b, '#d98a62'); g.cut(0, 0); eyes({ iris: '#2f9a55', t: 'm', brow: '#a83c1c', slant: 1 }); nose(s); mouth('smirk') },
      barbarian() { const s = RS('#d98d62'), h = R('#c23a2c'), f = R('#8a5c3e'); sh(s, 15); g.cut(); g.el(4, 29, 5, 4, f).cut().el(28, 29, 5, 4, f).cut(); g.ln(8, 20, 7, 28, 4, h).cut(); hd(s, h); g.row(12, 21, 12, '#3f7fd1').row(13, 22, 10, '#2f5fb0').cut(0, 0); eyes({ iris: '#8a2a1c', brow: '#8a2418', slant: 1 }); nose(s, 1); g.poly([[11, 24], [23, 24], [21, 30], [13, 30]], h).row(15, 25, 7, W).row(16, 26, 5, W).px(17, 25, '#c9b89a').px(19, 25, '#c9b89a').px(16, 24, '#6a1c30').cut(0, .3) },
      ghost() { const r = R('#a9ecf5'); g.poly([[8, 20], [24, 20], [26, 32], [5, 32]], r).cut(); g.el(16, 19, 8.6, 8.2, r).cut(); g.el(27, 28, 3, 2.4, r).cut().el(5, 28, 3, 2.4, r).cut(); const d = 0x173a5c; for (const e of [14, 20]) g.map(e, 17, ['.dd', 'ddd', 'ddd', 'ddd', 'dd.'], { d }).px(e, 18, 0xffffff).px(e + 1, 17, 0xffffff); g.map(17, 24, ['ddd', 'ddd', '.d.'], { d }).row(12, 22, 2, '#f5b9dc').row(23, 22, 2, '#f5b9dc').cut(0, 0) },
      pirate() { const s = SK.c, b = R('#4a3040'), v = R('#3556a0'); sh(R('#d2404a')); g.row(12, 28, 9, '#f4ead4').row(12, 31, 9, '#f4ead4').cut(); g.poly([[4, 27], [11, 25], [12, 32], [3, 32]], v).col(12, 27, 5, '#ffd65a').cut().poly([[22, 26], [28, 28], [29, 32], [21, 32]], v).col(21, 27, 5, '#ffd65a').cut(); hd(s, b); g.poly([[10, 22], [24, 23], [25, 27], [18, 31], [11, 27]], b).cut(0, 0); eyes({ iris: '#3a7a5a', brow: '#251a30', slant: 1 }); g.row(9, 16, 15, '#251a30').map(19, 17, ['kKkkk', 'kkkkk', 'kkkkk', '.kkk.'], { k: '#251a30', K: '#5a4a72' }).cut(0, 0); nose(s, 1); g.row(16, 25, 6, W).px(18, 25, '#ffd65a').row(17, 26, 4, '#6a1c30').px(10, 24, '#ffd65a').px(10, 25, '#ffd65a').cut(0, 0) },
      alchemist() { const s = SK.e, h = R('#dfe3f2'); sh(R('#f0dfa0')); g.poly([[12, 28], [22, 28], [22, 32], [12, 32]], R('#8a5a3a')).cut(); hd(s, h); g.ln(8, 18, 4, 15, 2, h).ln(8, 22, 4, 23, 2, h).ln(9, 24, 6, 27, 2, h).cut(0, 0); g.row(8, 19, 6, '#6b4326').map(12, 16, ['.ooo..ooo.', 'oWWwooWwwo', 'oWkwooWkwo', 'owkkoowkko', '.ooo..ooo.'], { o: '#c98a2c', W: 0xffffff, w: '#a8f5ff', k: '#1f4a5a' }).cut(0, .3); nose(s, 1); mouth('grin'); g.map(25, 23, ['.cc.', '.gg.', 'gAAg', 'gABg', 'gAAg', '.gg.'], { c: '#a8713c', g: '#d8f8fa', A: '#8dff4d', B: '#f0ffc0' }).cut() },
      ninja() { const r = R('#41508f'), s = SK.a, d = R('#f04050'); g.ln(3, 32, 9, 22, 2, R('#c23b4e')).cut(); sh(r); g.cut(); g.poly([[8, 25], [24, 25], [23, 29], [9, 29]], d).ln(8, 27, 1, 25, 3, d).cut(); hd(r, r); g.row(12, 17, 12, s[3]).row(11, 18, 13, s[3]).row(11, 19, 13, s[2]).row(12, 20, 12, s[2]).cut(0, .3); eyes({ iris: '#d0243a', t: 'm', y: 18, brow: r[0], slant: 1 }) },
      tourist() { const s = RS('#ffb08e'); sh(R('#ff6a4d')); for (const [a, b] of [[7, 28], [12, 30], [22, 29], [26, 31], [8, 31]]) g.px(a, b, '#ffe27a').px(a + 1, b, '#fff4dc').px(a, b + 1, '#ffe27a').px(a - 1, b, '#fff4dc'); g.cut(); hd(s, R('#e8c65a')); blush('#ff6a5a'); g.row(9, 18, 4, '#2a1c3c').map(12, 17, ['kkkkkkkkkkkk', 'kbbBkk.kbbBk', 'kbBOkk.kbBOk', '.kkk....kkk.'], { k: '#2a1c3c', b: '#5a4a8a', B: '#c0608a', O: '#ffb04d' }).cut(0, 0); nose(s, 1, R('#ff5a4a')); mouth('grin'); g.map(13, 28, ['.ss....', 'ggggggg', 'ggoOogg', 'ggOwOgg'], { s: '#8f9ab5', g: '#4a5070', o: '#8f9ab5', O: '#3f7fd1', w: '#d8f4ff' }).cut() },
      kingpip() { const s = SK.e, w = R('#f6f0ea'), h = '#e08a3a'; sh(R('#8f3fb8'), 15); g.cut(); g.poly([[4, 26], [27, 26], [29, 30], [3, 30]], w); for (const [a, b] of [[7, 28], [12, 27], [18, 29], [24, 28]]) g.px(a, b, K).px(a, b + 1, K); g.cut(); hd(s, R(h), 8, 7); blush('#f07a72'); eyes({ iris: '#3f8fd1', brow: '#b9602a', slant: 1 }); nose(s, 1); g.row(16, 24, 8, h).px(15, 23, h).px(24, 23, h).cut(0, 0); g.row(18, 26, 3, '#6a1c30').px(17, 27, '#6a1c30').cut(0, 0) },
      frostqueen() { const s = R('#d8dcf8'), h = R('#f2f4ff'), i = R('#c4f1ff'); for (const [a, b] of [[1, 17], [5, 12], [27, 12], [31, 18]]) g.poly([[16 + (a - 16) * .6, 31], [a, b], [16 + (a - 16) * .6 + 4, 31]], i); g.cut(); g.poly([[8, 14], [14, 14], [11, 32], [3, 32]], h).cut(); sh(R('#4a78d0'), 9); g.poly([[13, 26], [21, 26], [17, 31]], s).px(17, 30, '#bff8ff').cut(); hd(s, h, 7, 7.2); g.row(13, 17, 4, '#3a58a8').row(20, 17, 4, '#3a58a8').cut(0, 0); eyes({ iris: '#3a9aff', t: 'm', brow: '#8fa8e8', slant: 1 }); nose(s); g.row(18, 25, 3, '#4a58c8').px(21, 24, '#4a58c8').px(11, 24, '#7fe8ff').px(11, 25, '#c4f1ff').cut(0, 0) },
      baronember() { const s = RS('#c95a3c'), a = R('#5a4660'), L = ['#fff2a0', '#ffc23d', '#ff7a1f', '#e0381c']; sh(a, 16, 25); g.cut(); g.el(4, 28, 5, 4, a).row(0, 31, 9, '#f0a03a').cut().el(28, 28, 5, 4, a).row(24, 31, 8, '#f0a03a').cut(); hd(s, 0, 8, 7.4); for (let i = 7; i <= 26; i++) { const t0 = i < 12 ? 16 + abs(i - 9) : 23, t = i < 12 ? 27 : 31 - abs(i - 18) * .55 + sin(i * 2.2) * 1.6; for (let y = t0; y <= t; y++) { const k = (y - t0) / (t - t0); g.px(i, y, L[k < .15 ? 1 : k < .45 ? 0 : k < .7 ? 1 : k < .9 ? 2 : 3]) } } g.cut(0, .2); eyes({ iris: '#c01c1c', w: 0xfff2a0, brow: '#ff7a1f', slant: 1 }); nose(s, 1); g.row(16, 25, 6, '#7a1c1c').cut(0, 0) },
      archmage() { const s = R('#c9b0e8'), w = R('#ece8fb'); sh(R('#432b8f'), 14); g.row(2, 30, 11, '#ffc94a').row(20, 30, 11, '#c9882c').cut(); hd(s, w); g.poly([[10, 23], [25, 23], [26, 28], [21, 32], [12, 32]], w).ln(15, 26, 15, 31, 1, [0, 0, w[1]]).ln(20, 26, 19, 31, 1, [0, 0, w[1]]).cut(0, .3); eyes({ iris: '#a03aff', w: 0xf0c8ff, brow: w[4], slant: 1 }); nose(s, 1); g.row(15, 24, 4, w[4]).row(20, 24, 5, w[4]).cut(0, .25) },
      hatmaker() { const s = R('#ece2d0'), y = R('#ffd65a'); sh(R('#24807c'), 10); g.col(9, 27, 5, y[2]).col(10, 27, 5, y[1]).col(22, 27, 5, y[2]).col(23, 27, 5, y[1]).px(9, 28, '#7a4a1c').px(9, 30, '#7a4a1c').px(22, 29, '#7a4a1c').poly([[16, 28], [21, 26], [21, 31]], R('#d9455f')).poly([[16, 28], [11, 26], [11, 31]], R('#d9455f')).cut(); hd(s, R('#5a4a72'), 7.6, 8); for (const e of [13, 19]) g.map(e, 16, ['.kkk.', 'kGGGk', 'kGKGk', 'kgggk', '.kkk.'], { k: '#2a1c3c', G: '#e8ff9a', g: '#a8f05a', K: '#1c1030' }); g.cut(0, 0); g.ln(23, 21, 28, 22, 2, s).cut(0, .3); g.row(12, 23, 12, '#5a1226').px(11, 22, '#5a1226').px(24, 22, '#5a1226').row(13, 24, 10, W).row(14, 25, 8, W).row(14, 26, 8, '#5a1226').px(13, 25, '#5a1226').px(22, 25, '#5a1226'); for (const x of [15, 17, 19, 21]) g.col(x, 24, 2, '#c9b89a'); g.cut(0, 0) }
    }
    ;(F[type] || F.peasant)(); g.outline(.78); o.drawImage(g.canvas(), 0, 0)
    if (hatId) o.drawImage(hat15(hatId, D.hat), 16 - 30, (type === 'hatmaker' ? 16 : 18) - 48)
    ports.set(key, { c: o.canvas, real: !!H.hatart }); return o.canvas
  }

  // ---------- busten voor gesprekken: 64x64 ----------
  // vast raster: hoofdmidden 33,39 (straal 14), ogen op 39, neus 45, mond 49, hoed rust op y 31, schouders vanaf 54
  const busts = new Map(), hats2 = new Map()
  function hat2(id, col) { // hoed twee keer zo groot, anker op ox,oy
    let c = hats2.get(id); if (c && c.real === !!H.hatart) return c
    const n = 48, s = H.mk(n, n); hat(s, id, 24, 40, false, col); const a = s.getImageData(0, 0, n, n).data; let g = new P(n, n, 24, 40)
    for (let i = 0; i < n * n; i++) if (a[i * 4 + 3] > 127) g.c[i] = a[i * 4] << 16 | a[i * 4 + 1] << 8 | a[i * 4 + 2]
    g = g.grow(2); hats2.set(id, c = { c: g.canvas(), ox: g.ox, oy: g.oy, real: !!H.hatart }); return c
  }
  const K0 = 0x22163a, W0 = 0xfffaf0, LIP = 0x5a1226
  // per figuur: kleuren en vormen; body/pre/post tekenen het eigene
  const strands = (g, r, xs, y0, y1, k = .2) => { for (const x of xs) g.ln(x, y0, x + (33 - x) * k, y1, 1, [0, 0, r[1]]) }
  const beardLong = (g, r, w = 12) => { g.poly([[33 - w, 45], [34 + w, 45], [33 + w, 54], [27 + w, 64], [40 - w, 64], [33 - w, 54]], r); strands(g, r, [25, 30, 36, 41], 52, 64); g.px(24, 48, r[4]).px(25, 49, r[4]).ln(28, 54, 29, 60, 1, [0, 0, r[4]]).cut(0, .3) }
  const beardFull = (g, r, d = 0) => { for (let j = 3; j <= 17 + d; j++) for (let i = -16; i <= 16; i++) { const e = (i / 15.4) ** 2 + (j / (16.5 + d)) ** 2; if (e > 1 || i > -9 && i < 14 && j < 6 || i <= -9 && j < 5 - (i + 9) * .3) continue; g.px(33 + i, 39 + j, r[i + j < -2 ? 3 : e > .82 && i > 0 ? 0 : (i * 3 + j) % 7 === 0 ? 1 : 2]) } g.cut(0, .2) }
  const mous = (g, r, w = 8, y = 46, curl = 1) => { for (const d of [-1, 1]) { g.el(38 + d * w * .5, y, w * .56, 2.1, r); if (curl) g.ln(38 + d * w, y, 38 + d * (w + 2), y - 2, 2, r).px(38 + d * (w + 2), y - 3, r[3]) } g.row(30, y + 1, 4, r[1]).row(41, y + 1, 4, r[1]).px(38, y - 1, r[1]).px(38, y, r[0]).cut(0, .35) }
  const mask = (g, r) => { for (let j = -5; j <= 5; j++) for (let i = -15; i <= 14; i++) if ((i / 14.4) ** 2 + (j / 14.4) ** 2 <= 1) g.px(33 + i, 39 + j, r[j === -5 ? 3 : j > 3 ? 0 : i < -8 ? 2 : 1]); g.cut(0, .2) }
  const vest = (g, r, l, m) => g.poly([[l, 56], [l + 7, 54], [l + 9, 64], [l - 3, 64]], r).poly([[m, 54], [m + 7, 56], [m + 10, 64], [m - 2, 64]], r).cut(0, .3)
  const fur = (g, r, y = 53, spots = 1) => { for (let x = 12; x <= 54; x += 5) g.el(x, y + 3 + abs(x - 33) * .13, 4.4, 4, r); if (spots) for (const [a, b] of [[15, 58], [23, 55], [32, 57], [42, 55], [50, 59]]) g.col(a, b, 3, K0); g.cut() }
  const chin = (g, s) => g.el(35, 53, 11, 5, s).cut()
  const F64 = {
    peasant: { skin: SK.a, hair: R('#b9662c'), top: R('#e8d3a4'), iris: '#5a8a3a', brow: '#8a481c', nose: 1, blush: '#e8826a', body: g => { const v = R('#4e78b8'); g.poly([[22, 59], [45, 59], [47, 64], [20, 64]], v).poly([[21, 53], [25, 53], [25, 60], [21, 60]], v).poly([[42, 53], [46, 53], [46, 60], [42, 60]], v).el(23, 60, 1.6, 1.6, GOLD).el(44, 60, 1.6, 1.6, GOLD).cut() }, post: g => g.ln(43, 49, 57, 45, 1, R('#ffe27a')).px(57, 44, '#ffe27a').px(58, 46, '#e3b34c').px(56, 46, '#e3b34c').cut(0, 0), m0: 'smile' },
    thief: { skin: SK.e, hair: R('#54391f'), top: R('#ece6ee'), iris: '#8a5ad8', nose: 0, pre: g => mask(g, R('#4a3d68')), body: g => { const k = R('#5a4688'); for (let y = 56; y < 64; y += 4) for (let x = 0; x < 64; x++) for (const q of [0, 1]) if (g.c[(y + q) * 64 + x] >= 0) g.px(x, y + q, k[x < 20 ? 2 : 1]); g.cut(0, 0); g.poly([[19, 53], [47, 53], [40, 57], [33, 62], [26, 57]], R('#d9455f')).cut() }, m0: 'smirk' },
    knight: { skin: SK.a, hair: R('#7c4a2a'), top: R('#3f6fd1'), iris: '#3f6fd1', brow: '#7c4a2a', nose: 1, body: g => { const s = R('#a9b8d2'); g.col(33, 57, 7, '#ffd65a').col(34, 57, 7, '#e0a83a').cut(0, 0); for (const x of [10, 55]) g.el(x, 60, 10, 7.5, s).el(x, 57, 5, 2.4, [s[3], s[3], s[4], s[4], s[4]]).px(x, 63, s[0]).cut(); g.poly([[20, 52], [47, 52], [46, 57], [21, 57]], s).row(20, 52, 28, s[4]).row(21, 56, 26, s[1]).cut() }, over: g => mous(g, R('#a9632e'), 8) },
    mage: { skin: SK.e, hair: R('#e8e6f6'), top: R('#5a4fd6'), iris: '#4a7ae8', brow: '#ffffff', thick: 1, nose: 1, body: g => { for (const [a, b] of [[12, 60], [52, 58], [56, 62], [8, 63]]) g.px(a, b, '#ffe27a').px(a - 1, b, '#c9882c').px(a + 1, b, '#c9882c').px(a, b - 1, '#c9882c').px(a, b + 1, '#c9882c'); g.cut(0, 0) }, pre: g => beardLong(g, R('#e8e6f6')), over: g => mous(g, R('#ffffff'), 8, 46, 0) },
    bard: { skin: SK.e, hair: R('#f3cf58'), top: R('#e0529f'), iris: '#2f9a95', brow: '#c98a2c', closed: 1, blush: '#f58f8f', back: g => g.el(20, 44, 7, 10, R('#f3cf58')).el(18, 50, 5, 5, R('#f3cf58')).cut(), body: g => { const t = R('#2fb7ad'); g.el(10, 60, 9, 7, t).el(56, 60, 9, 7, t).cut(); for (let x = 17; x < 50; x += 5) g.el(x + 1, 55, 3.4, 3, R('#fff4dc')); g.cut() }, m0: 'open' },
    priest: { skin: SK.b, hair: R('#8b6a4c'), tonsure: 1, top: R('#f0e9da'), iris: '#6a4a2a', brow: '#6a4a34', closed: 1, nose: 1, blush: '#e4705c', body: g => { const r = R('#c23b4e'); g.poly([[20, 55], [25, 55], [24, 64], [17, 64]], r).poly([[42, 55], [47, 55], [50, 64], [43, 64]], r).cut(); g.col(20, 60, 4, '#ffd65a').row(19, 61, 3, '#ffd65a').col(46, 60, 4, '#ffd65a').row(45, 61, 3, '#ffd65a').cut(0, 0); chin(g, SK.b) }, m0: 'smile' },
    dwarf: { skin: SK.b, hair: R('#f0863a'), top: R('#a33b44'), iris: '#6a4a2a', brow: '#8a2f2a', thick: 1, nose: 1, noseC: R('#ee8a6a'), sw: 27, pre: g => { const b = R('#f0863a'); beardFull(g, b, 3); g.poly([[20, 53], [47, 53], [45, 60], [38, 64], [28, 64], [21, 60]], b); strands(g, b, [24, 29, 38, 43], 53, 63); g.row(25, 60, 4, '#ffd65a').row(25, 61, 4, '#c98a2c').row(38, 60, 4, '#ffd65a').row(38, 61, 4, '#c98a2c').cut(0, .2) }, over: g => mous(g, R('#ffa04a'), 9, 46, 0) },
    ranger: { skin: SK.a, hair: R('#d8582e'), top: R('#2f7a55'), iris: '#2f9a55', brow: '#a83c1c', nose: 0, back: g => { g.ln(7, 52, 13, 64, 7, WOOD).cut(); for (const [x, c] of [[4, '#ff6a5a'], [8, '#fff4dc'], [11, '#ff6a5a']]) g.ln(x, 42, x + 3, 53, 1, [0, 0, 0xd9b98a]).ln(x - 1, 42, x + 1, 46, 3, R(c)); g.cut() }, body: g => { g.poly([[15, 55], [50, 55], [40, 61], [24, 61]], R('#3f9a68')).el(35, 60, 2.4, 2.4, GOLD).cut() }, post: g => { for (const [a, b] of [[27, 45], [30, 46], [33, 45], [42, 45], [44, 46]]) g.px(a, b, '#d98a62'); g.ln(20, 44, 17, 60, 5, R('#d8582e')).row(15, 59, 6, '#58a94e').row(15, 60, 6, '#3a7a3a').cut() }, m0: 'smirk' },
    barbarian: { skin: RS('#d98d62'), hair: R('#c23a2c'), top: RS('#d98d62'), iris: '#8a2a1c', brow: '#8a2418', thick: 1, nose: 1, sw: 30, body: g => { const f = R('#8a5c3e'); g.ln(14, 56, 40, 64, 4, R('#6b4326')).cut(); for (const x of [8, 57]) { g.el(x, 59, 10, 6.4, f); for (let k = -8; k < 9; k += 3) g.ln(x + k, 62, x + k - 1, 64, 1, [0, 0, f[k < 0 ? 3 : 0]]); g.cut() } }, pre: g => { beardFull(g, R('#c23a2c'), 2); g.row(22, 43, 25, '#3f7fd1').row(23, 44, 23, '#2f5fb0').cut(0, 0) }, post: g => g.ln(20, 44, 16, 60, 5, R('#c23a2c')).row(14, 58, 6, '#e0b96a').cut(), m0: 'teeth' },
    ghost: { ghost: 1 },
    pirate: { skin: SK.c, hair: R('#4a3040'), top: R('#d2404a'), iris: '#3a7a5a', brow: '#251a30', nose: 1, body: g => { for (const y of [58, 62]) g.row(20, y, 28, '#f4ead4').row(20, y + 1, 28, '#d8c8b8'); g.cut(0, 0); vest(g, R('#3556a0'), 14, 45); g.ln(23, 55, 25, 64, 1, GOLD).ln(45, 55, 43, 64, 1, GOLD).cut(0, 0) }, pre: g => beardFull(g, R('#4a3040')), post: g => { g.ln(18, 34, 48, 36, 1, [0, 0, 0x251a30]).el(42, 39, 4.4, 4.6, R('#352844')).px(40, 37, '#6a5a82').px(41, 37, '#6a5a82').cut(0, .3); g.el(22, 47, 1.8, 2, GOLD).cut(0, .3) }, m0: 'teeth' },
    alchemist: { skin: SK.e, hair: R('#dfe3f2'), top: R('#f0dfa0'), iris: '#1f6a7a', nose: 1, back: g => { const h = R('#dfe3f2'); for (const [a, b] of [[8, 30], [6, 38], [9, 46], [12, 25]]) g.ln(22, 39, a, b, 4, h); g.cut() }, body: g => g.poly([[23, 58], [44, 58], [45, 64], [22, 64]], R('#8a5a3a')).px(26, 61, '#8dff4d').px(39, 62, '#e0529f').cut(), post: (g, M) => { for (const x of [30, 42]) for (let a = 0; a < 40; a++) { const q = a / 40 * TAU; g.px(x + cos(q) * 5.4, 39 + sin(q) * 5.6, sin(q) + cos(q) < -.5 ? '#ffd98a' : sin(q) > .4 ? '#7a4a1c' : '#c98a2c') } g.row(18, 39, 7, '#6b4326').row(18, 40, 7, '#4a2c1c').row(35, 39, 2, '#c98a2c').px(28, 36, 0xffffff).px(27, 37, 0xffffff).px(40, 36, 0xffffff).cut(0, 0); g.map(50, 45, ['..ccc..', '..ccc..', '..gWg..', '.gWg.g.', '.gA.Ag.', 'gAABAAg', 'gABAAAg', 'gAAABCg', '.gCCCg.'], { c: '#a8713c', g: '#bfe8ea', W: W0, '.': undefined, A: '#8dff4d', B: '#f0ffc0', C: '#3fce4a' }).cut() }, m0: 'grin' },
    ninja: { skin: SK.a, hair: null, top: R('#41508f'), iris: '#d0243a', brow: '#1f2a58', cloth: R('#41508f'), nomouth: 1, back: g => { g.ln(4, 64, 16, 44, 4, R('#5a3548')).el(16, 43, 3.4, 2, GOLD).cut() }, body: g => { const d = R('#f04050'); g.poly([[18, 52], [48, 52], [46, 60], [20, 60]], d).ln(20, 56, 4, 52, 6, d).ln(6, 54, 1, 60, 5, d).ln(22, 56, 44, 57, 1, [0, 0, d[0]]).cut() } },
    tourist: { skin: RS('#ffb08e'), hair: R('#e8c65a'), top: R('#ff6a4d'), iris: '#5a3a2a', brow: '#b98a2c', nose: 1, noseC: R('#ff5a4a'), blush: '#ff6a5a', body: g => { for (const [a, b] of [[14, 60], [24, 57], [47, 58], [54, 62], [19, 63]]) for (let k = 0; k < 5; k++) g.px(a + round(cos(k * TAU / 5) * 2), b + round(sin(k * TAU / 5) * 2), k % 2 ? '#fff4dc' : '#ffe27a').px(a, b, '#ffb04d'); g.cut(0, 0); g.ln(21, 54, 28, 60, 1, R('#5a3a34')).ln(46, 54, 40, 60, 1, R('#5a3a34')).poly([[24, 58], [45, 58], [45, 64], [24, 64]], R('#4a5070')).el(34, 62, 4.4, 4.4, R('#8f9ab5')).el(34, 62, 2.8, 2.8, R('#3f7fd1')).px(33, 60, 0xffffff).row(26, 56, 5, '#8f9ab5').px(42, 60, '#ff5a4a').cut() }, post: (g, M) => { if (M === 'scared') return; for (const x of [30, 42]) { g.poly([[x - 5, 35], [x + 5, 35], [x + 4, 41], [x + 1, 43], [x - 2, 43], [x - 5, 40]], R('#4a3a72')); for (let k = 0; k < 5; k++) g.px(x - 3 + k, 40 - k, '#ffb04d').px(x - 2 + k, 40 - k, '#e0709a'); g.row(x - 5, 35, 11, K0) } g.row(19, 36, 7, K0).row(35, 36, 3, K0).cut(0, .25) }, m0: 'grin' },
    kingpip: { skin: SK.e, hair: R('#e08a3a'), top: R('#8f3fb8'), iris: '#3f8fd1', brow: '#b9602a', thick: 1, nose: 1, blush: '#f07a72', sw: 28, body: g => fur(g, R('#f6f0ea')), pre: g => { g.ln(21, 42, 22, 49, 5, R('#e08a3a')).cut(0, .2) }, over: g => mous(g, R('#e08a3a'), 9, 46), m0: 'pout' },
    frostqueen: { skin: R('#d8dcf8'), hair: R('#f2f4ff'), top: R('#4a78d0'), iris: '#3a9aff', brow: '#8fa8e8', lash: 1, lip: 0x4a58c8, back: g => { const i = ICE; for (const [a, b] of [[4, 34], [12, 22], [54, 22], [61, 36]]) g.poly([[33 + (a - 33) * .5 - 3, 62], [a, b], [33 + (a - 33) * .5 + 5, 62]], i); g.cut(); g.poly([[17, 28], [30, 26], [22, 64], [6, 64]], R('#f2f4ff')); strands(g, R('#f2f4ff'), [15, 19], 40, 63, -.1); g.cut() }, body: g => { g.poly([[26, 54], [42, 54], [34, 63]], R('#d8dcf8')).cut(); for (const [a, b] of [[34, 62], [33, 61], [35, 61], [34, 60]]) g.px(a, b, '#bff8ff'); g.row(9, 58, 6, ICE[3]).row(51, 58, 7, ICE[1]).cut(0, 0) }, post: g => { for (let k = 0; k < 4; k++) g.px(21, 46 + k, k % 2 ? '#ffffff' : '#7fe8ff'); g.px(20, 47, '#7fe8ff').px(22, 47, '#c4f1ff').cut(0, 0) } },
    baronember: { skin: RS('#c95a3c'), hair: null, top: R('#5a4660'), iris: '#c01c1c', white: 0xfff2a0, brow: '#ff7a1f', thick: 1, nose: 1, sw: 31, d0: 'angry', body: g => { for (const x of [7, 58]) { g.el(x, 58, 11, 9, R('#5a4660')).cut(); g.poly([[x - 3, 51], [x - 5, 42], [x + 3, 51]], GOLD).row(x - 9, 63, 19, '#f0a03a').cut() } for (const [a, b, c] of [[33, 57, '#fff2a0'], [34, 58, '#ffc23d'], [32, 59, '#ffc23d'], [35, 60, '#ff7a1f'], [31, 61, '#ff7a1f'], [30, 62, '#e0381c'], [36, 61, '#ff7a1f'], [38, 62, '#e0381c']]) g.px(a, b, c).px(a + 1, b, c); g.cut(0, 0) }, pre: g => { const L = ['#fff2a0', '#ffc23d', '#ff7a1f', '#e0381c']; for (let i = 16; i <= 50; i++) { const s = i < 22, t0 = s ? 32 + abs(i - 19) * 2 : i > 46 ? 44 : 46, t1 = s ? 56 : 62 - abs(i - 34) * .55 + sin(i * 1.7) * 3.4; for (let y = t0; y <= t1; y++) { const k = (y - t0) / (t1 - t0); g.px(i, y, L[k < .1 ? 1 : k < .4 ? 0 : k < .66 ? 1 : k < .87 ? 2 : 3]) } } g.cut(0, .25) } },
    archmage: { skin: R('#c9b0e8'), hair: R('#ece8fb'), top: R('#432b8f'), iris: '#a03aff', white: 0xf4d8ff, brow: '#ffffff', thick: 1, nose: 1, sw: 27, dy: 6, body: g => { g.row(8, 60, 16, '#ffc94a').row(8, 61, 16, '#c9882c').row(44, 60, 15, '#ffc94a').row(44, 61, 15, '#c9882c').cut(0, 0) }, pre: g => beardLong(g, R('#ece8fb'), 13), over: g => mous(g, R('#ffffff'), 9, 46) },
    hatmaker: { skin: R('#ece2d0'), hair: R('#5a4a72'), top: R('#24807c'), brow: '#4a3a62', sw: 19, dy: 3, own: 1, body: g => { const y = R('#ffd65a'); for (const x of [21, 44]) { g.poly([[x - 2, 53], [x + 2, 53], [x + 2, 64], [x - 2, 64]], y); for (let k = 55; k < 64; k += 3) g.row(x - 2, k, k % 2 ? 2 : 3, '#7a4a1c') } g.cut(); g.poly([[33, 58], [43, 54], [43, 63]], R('#d9455f')).poly([[33, 58], [24, 54], [24, 63]], R('#d9455f')).el(33, 58, 2, 2, R('#b0304a')).cut() } },
    look0: { skin: SK.a, hair: R('#7a4a28'), top: R('#5a9a4a'), iris: '#6a4a2a', brow: '#4a2c1c', nose: 1, body: g => { vest(g, R('#a8683a'), 16, 43); g.poly([[21, 53], [46, 53], [38, 59], [30, 59]], R('#e8b03a')).cut() }, m0: 'smile' },
    look1: { skin: SK.e, hair: R('#e8b84a'), top: R('#c8414f'), iris: '#3f7ab0', brow: '#a8782c', blush: '#f58f8f', lash: 1, back: g => g.el(17, 30, 6, 6, R('#e8b84a')).cut(), body: g => { g.poly([[24, 58], [43, 58], [44, 64], [23, 64]], R('#f4ece0')).ln(24, 59, 20, 54, 3, R('#f4ece0')).ln(43, 59, 46, 54, 3, R('#f4ece0')).cut() }, m0: 'smile' },
    look2: { skin: SK.b, hair: R('#dcdce8'), tonsure: 1, top: R('#e8ddc8'), iris: '#5a6a8a', brow: '#ffffff', thick: 1, nose: 1, body: g => { g.poly([[20, 54], [24, 54], [24, 64], [20, 64]], R('#6a5a8a')).poly([[43, 54], [47, 54], [47, 64], [43, 64]], R('#6a5a8a')).cut() }, pre: g => beardFull(g, R('#dcdce8'), 4), over: g => mous(g, R('#ffffff'), 8, 46, 0) },
    look3: { skin: SK.e, hair: R('#c8552a'), top: R('#f0b83a'), iris: '#3f8a4a', brow: '#8a3a1c', sw: 16, back: g => { const h = R('#c8552a'); for (const [a, b] of [[18, 20], [25, 18], [33, 19], [40, 21], [14, 28]]) g.ln(30, 32, a, b, 4, h); g.cut() }, body: g => { for (const y of [57, 61]) for (let x = 0; x < 64; x++) for (const q of [0, 1]) if (g.c[(y + q) * 64 + x] >= 0) g.px(x, y + q, '#d8503a'); g.cut(0, 0) }, post: g => { for (const [a, b] of [[26, 45], [29, 46], [31, 44], [42, 45], [44, 44]]) g.px(a, b, '#e88a5a'); g.cut(0, 0) }, m0: 'grin' },
    look4: { skin: SK.c, hair: R('#33263a'), top: R('#f0e8dc'), iris: '#4a2c1c', brow: '#1e1428', thick: 1, nose: 1, sw: 26, body: g => { g.poly([[22, 59], [46, 59], [48, 64], [20, 64]], R('#5a7ab8')).cut(); chin(g, SK.c) }, over: g => mous(g, R('#33263a'), 9, 46) },
    look5: { skin: SK.d, hair: R('#33243a'), top: R('#2fa8a8'), iris: '#3a2014', brow: '#1e1428', lash: 1, lip: 0xb03a5a, back: g => { g.ln(19, 42, 12, 62, 8, R('#33243a')).cut() }, body: g => { g.poly([[24, 53], [44, 53], [36, 59], [31, 59]], SK.d).cut(); g.row(22, 57, 5, '#ffd04c').row(41, 57, 5, '#ffd04c').cut(0, 0); for (let k = 0; k < 7; k++) g.el(26 + k * 2.6, 55 + sin(k / 6 * PI) * 3, 1, 1, GOLD); g.cut(0, 0) }, post: g => { g.el(20, 33, 4, 3.6, R('#ff7ab0')).px(20, 33, '#ffe27a').cut(); g.el(22, 49, 1.4, 2, GOLD).cut(0, 0) }, m0: 'smile' },
    c_truus: { skin: SK.e, hair: R('#a8a4b8'), top: R('#b0508a'), iris: '#6a5a9a', brow: '#6a5a7a', nose: 1, blush: '#f0788a', sw: 27, rx: 15, back: g => g.el(16, 27, 8, 7.4, R('#a8a4b8')).ln(12, 24, 19, 31, 1, [0, 0, R('#a8a4b8')[1]]).cut(), body: g => { const w = R('#fbf4ea'); g.poly([[22, 58], [45, 58], [47, 64], [20, 64]], w).ln(23, 59, 17, 54, 4, w).ln(44, 59, 49, 54, 4, w).px(30, 61, '#e0607a').px(31, 61, '#e0607a').px(38, 62, '#e0607a').cut(); chin(g, SK.e) }, post: g => { g.px(24, 42, '#d98a72').px(23, 41, '#d98a72').px(24, 40, '#d98a72'); const w = R('#e0ac6c'); g.ln(53, 62, 60, 40, 6, w).ln(60, 40, 61, 35, 3, R('#8a4a34')).cut() } },
    c_harm: { skin: SK.b, hair: R('#8a6a4a'), tonsure: 1, top: R('#e8d8b0'), iris: '#5a7a3a', brow: '#5a3f2c', thick: 1, nose: 1, noseC: R('#ee5a44'), bigNose: 1, blush: '#e4604c', sw: 30, rx: 16.5, body: g => { vest(g, R('#6f8f3a'), 12, 46); g.el(35, 54, 13, 6, SK.b).cut() }, post: g => { for (const [a, b] of [[24, 49], [26, 51], [29, 53], [43, 51], [45, 49], [40, 53], [34, 54]]) g.px(a, b, '#a8705a'); g.cut(0, 0); weapon(g, 'cabbage', 55, 64, PI / 2, 1.3) } },
    c_ben: { skin: SK.a, hair: R('#e08a2c'), top: R('#b8b4b0'), iris: '#4a7a8a', brow: '#b9602a', thick: 1, nose: 1, sw: 24, body: g => { const s = R('#b8b4b0'); g.row(9, 58, 48, s[1]).row(9, 57, 48, s[4]); for (let x = 13; x < 56; x += 7) g.px(x, 61, s[4]).px(x + 1, 62, s[0]); g.row(42, 60, 6, '#b8683a').row(43, 61, 6, '#8a4428').row(44, 62, 3, '#b8683a').row(16, 63, 4, '#b8683a').cut(0, 0); g.poly([[21, 52], [46, 52], [45, 56], [22, 56]], s).row(21, 52, 26, s[4]).cut() }, over: g => mous(g, R('#e08a2c'), 11, 46) },
    c_mira: { skin: SK.d, hair: R('#8a2f3a'), top: R('#2f8f88'), iris: '#ffb04d', brow: '#1a1230', pre: g => mask(g, R('#2f8f88')), body: g => { const t = R('#3fa89e'); g.poly([[12, 56], [54, 56], [44, 62], [22, 62]], t).ln(16, 58, 30, 61, 1, [0, 0, t[1]]).cut() }, post: g => { const h = R('#8a2f3a'); for (let k = 0; k < 5; k++) g.el(19 - k * .8, 45 + k * 4, 3.4, 2.8, h); g.row(13, 62, 6, '#ffd04c').cut() }, m0: 'smirk' },
    c_bas: { skin: SK.b, hair: R('#5a3a28'), tonsure: 1, top: R('#8a5a34'), iris: '#5a3a24', brow: '#4a2c1c', nose: 1, blush: '#e4705c', sw: 28, rx: 15, body: g => { const r = R('#a06a3e'); g.poly([[14, 55], [52, 55], [46, 62], [20, 62]], r).ln(20, 58, 46, 58, 1, [0, 0, r[0]]).cut(); g.col(34, 60, 4, '#ffd65a').row(33, 61, 3, '#ffd65a').cut(0, 0); g.el(35, 54, 12, 5, SK.b).cut() }, m0: 'smile' }
  }
  function bust(type, hatId, o = {}) {
    const id = o.cast && F64['c_' + o.cast] ? 'c_' + o.cast : o.look != null && F64['look' + o.look] ? 'look' + o.look : F64[type] ? type : 'peasant'
    const key = id + '|' + hatId + '|' + (o.mood || '') + (o.talk ? 't' : '') + (o.grudge ? 'g' : '') + (o.bg === false ? 'x' : ''), had = busts.get(key); if (had && had.real === !!H.hatart) return had.c
    const Q = F64[id], D = ALL[id] || ALL[type] || T.peasant, M = o.mood || Q.d0 || '', G0 = H.mk(64, 64), css = v => '#' + v.toString(16).padStart(6, '0')
    if (o.bg !== false) { const bg = R(M === 'angry' ? css(mix(hx(D.bg), 0xb02a34, .4)) : M === 'scared' ? css(mix(hx(D.bg), 0x4a4a9a, .5)) : D.bg); for (let y = 0; y < 64; y++) for (let x = 0; x < 64; x++) { const d = hypot(x - 26, y - 24) + ((x + y) & 1) * 2.4; G0.fillStyle = css(d < 20 ? mix(bg[2], bg[3], .4) : d < 32 ? bg[2] : d < 44 ? mix(bg[2], bg[1], .55) : bg[1]); G0.fillRect(x, y, 1, 1) } }
    let g = new P(64, 64, 0, 0); const cx = 33, cy = 39, S = Q.skin, rx = Q.rx || 14, ry = 14, lip = Q.lip || LIP
    const brows = c => { for (const [e, inn] of [[30, 1], [42, 0]]) { const a = { angry: [-3, 2], sad: [1, -3], scared: [-3, -4], happy: [-2, -2] }[M] || [0, 0], l = inn ? a[0] : a[1], r = inn ? a[1] : a[0], w = Q.thick ? 3 : 2; g.ln(e - 4, 33 + l, e + (inn ? 4 : 3), 33 + r, w, R(c)) } g.cut(0, 0) }
    if (Q.ghost) {
      const r = R('#a9ecf5'), d = 0x173a5c; g.poly([[17, 38], [49, 38], [54, 64], [10, 64]], r).el(33, 37, 16.5, 16, r); for (const x of [22, 32, 43]) g.ln(x, 56, x - 1, 64, 1, [0, 0, r[1]]); g.cut(); g.el(54, 57, 5, 4, r).el(9, 57, 5, 4, r).cut()
      const y = 38, z = M === 'scared' ? 6.4 : 5; if (M === 'happy') for (const e of [30, 42]) g.ln(e - 3, y + 1, e, y - 2, 2, [d, d, d, d, d]).ln(e, y - 2, e + 3, y + 1, 2, [d, d, d, d, d]); else for (const e of [30, 42]) { g.el(e, y, 3, z, [d, d, d, d, d]).px(e - 1, y - 3, W0).px(e, y - 3, W0).px(e - 1, y - 2, W0); if (M === 'angry') g.px(e, y + 1, '#ff5a6a').px(e + 1, y + 1, '#ff5a6a').px(e, y + 2, '#ff5a6a') } g.cut(0, 0)
      if (M === 'angry' || M === 'sad') brows('#2f6f86'); g.el(24, 46, 2.6, 1.6, R('#f5b9dc')).el(47, 46, 2, 1.6, R('#f5b9dc')).cut(0, 0)
      if (o.talk || M === 'scared') g.el(37, 49, 3, 4, [d, d, d, d, d]); else if (M === 'happy') g.row(32, 47, 10, d).row(33, 48, 8, d).row(34, 49, 6, 0xc4607a).row(35, 50, 4, d); else if (M === 'sad') g.ln(33, 51, 37, 48, 1, [d, d, d]).ln(37, 48, 41, 51, 1, [d, d, d]).ln(26, 44, 25, 49, 2, R('#8fe0ff')); else if (M === 'angry') { g.row(32, 48, 10, d).row(32, 49, 10, W0).row(32, 50, 10, d); for (const x of [34, 37, 40]) g.px(x, 49, d) } else g.el(37, 48, 2.4, 2.4, [d, d, d, d, d]); g.cut(0, 0)
    } else {
      if (Q.back) Q.back(g); const sw = Q.sw || 23
      g.poly([[cx - sw + 7, 54], [cx + sw - 7, 54], [cx + sw - 1, 58], [cx + sw, 64], [cx - sw, 64], [cx - sw + 1, 58]], Q.top).cut()
      g.poly([[27, 48], [40, 48], [41, 56], [26, 56]], S).cut(.18, .3); if (Q.body) Q.body(g)
      // hoofd
      if (Q.cloth) { g.el(cx, cy, rx, ry, Q.cloth).cut(); for (let j = -4; j <= 5; j++) for (let i = -9; i <= 13; i++) if ((i / 14) ** 2 + (j / 13) ** 2 < 1) g.px(cx + i, cy + j, S[j < -2 ? 1 : j < 2 ? 3 : 2]); g.cut(0, .4) }
      else {
        g.el(cx, cy, rx, ry, S, .1); const h = Q.hair
        if (h) for (let j = -15; j <= 9; j++) for (let i = -18; i <= 18; i++) { if ((i / (rx + .3)) ** 2 + (j / (ry + .3)) ** 2 > 1) continue; if (Q.tonsure ? i < 6 - rx && j > -7 && j < 8 : j < -7 + (i > 6 ? 1 : 0) || i < 5 - rx - (j > 4 ? 2 : 0) + (j < -3 ? 2 : 0)) g.px(cx + i, cy + j, h[i + j < -15 ? 3 : (i * 2 - j) % 7 === 0 ? 1 : i + j > -6 && j > 0 ? 1 : 2]) }
        g.cut(); g.el(cx - rx + 6, cy + 2, 2.6, 3.4, S).px(cx - rx + 6, cy + 2, S[1]).px(cx - rx + 7, cy + 3, S[1]).px(cx - rx + 6, cy + 3, S[1]).px(cx - rx + 7, cy + 1, S[1]).cut(0, .35)
      }
      if (Q.blush || M === 'angry' && !Q.cloth) { const c = Q.blush || '#d8605a'; g.el(26, 46, 3, 1.6, [c, c, c, c, c].map(C)).el(45, 45, 1.6, 1.4, [c, c, c, c, c].map(C)); for (let i = 0; i < g.t.length; i++) if (g.t[i] >= 0 && g.c[i] >= 0) g.t[i] = mix(g.c[i], g.t[i], .6); g.cut(0, 0) }
      if (Q.pre) Q.pre(g, M)
      if (Q.own) { // hoedenmaker: ronde lichtende ogen, naald als neus, veel te brede lach
        for (const e of [29, 42]) { const z = M === 'scared' ? 6.6 : 5.6; g.el(e, 39, z, z, [K0, K0, K0, K0, K0]).el(e, 39, z - 1.3, z - 1.3, R('#c8ff7a')).el(e + 1, 39, M === 'scared' ? 1 : 1.8, M === 'scared' ? 1 : 2.4, M === 'angry' ? [0xc0142c, 0xc0142c, 0xe0243c, 0xff3a3a, 0xff3a3a] : [K0, K0, K0, K0, K0]).px(e - 2, 37, W0); if (M === 'happy') g.row(e - 5, 42, 11, S[1]).row(e - 4, 43, 9, S[2]) } g.cut(0, .2)
        g.ln(46, 44, 60, 46, 2, STEEL).px(61, 47, 0xffffff).cut(0, .3); brows(Q.brow)
        const up = M === 'sad' || M === 'scared' ? -1 : 1, y0 = 48; for (let i = -11; i <= 10; i++) { const y = y0 - up * round((i / 11) ** 2 * 4) + (up < 0 ? -1 : 0), t = o.talk ? 5 : 3; g.px(35 + i, y - 1, LIP); for (let k = 0; k < t; k++) g.px(35 + i, y + k, k === 3 || k === 4 ? 0x8a1c34 : i % 3 === 0 ? 0xc9b89a : W0); g.px(35 + i, y + t, LIP) } g.cut(0, .2)
      } else {
        // ogen
        for (const [e, inn] of [[30, 1], [42, 0]]) {
          const w = inn ? 3.4 : 2.9, W = Q.white || W0, I = C(Q.iris || '#5a3a2a'), y = 39
          if (M === 'happy' || Q.closed && !M) { const u = M === 'happy' ? 1 : -1, k = [K0, K0, K0, K0, K0]; g.ln(e - 3, y + u, e - 1, y - u, 1, k).row(e - 1, y - u, 3, K0).ln(e + 1, y - u, e + 3, y + u, 1, k).row(e - 2, y + (u > 0 ? 0 : 1), 1, K0).px(e + 2, y + (u > 0 ? 0 : 1), K0); continue }
          const z = M === 'scared' ? 4.4 : 3.4; g.el(e, y, w, z, [W, W, W, W, W]).row(e - 2, y + round(z) - 1, 4, mix(W, 0x8a7ab0, .35))
          if (M === 'scared') g.px(e + 1, y, K0).px(e, y, I).px(e + 1, y + 1, I).px(e, y + 1, K0); else { g.el(e + 1, y + (M === 'sad' ? .6 : 0), 1.6, 2.4, [I, I, I, I, I]).px(e + 1, y, K0).px(e + 2, y, K0).px(e + 1, y + 1, K0).px(e + 2, y + 1, K0).px(e, y - 1, 0xffffff) }
          for (let i = -4; i <= 4; i++) { const cut = M === 'angry' ? y - 2 + (inn ? i : -i) * .55 : M === 'sad' ? y - 2 - (inn ? i : -i) * .5 : y - z + .6 + (i * i) * .07; for (let j = y - 6; j < cut; j++) { const q = g.i(e + i, j); if (q >= 0 && g.t[q] >= 0) g.t[q] = M === 'scared' ? g.t[q] : -1 } if (abs(i) <= w) g.px(e + i, min(cut, y), K0) } // bovenlid
          if (Q.lash) g.px(e + (inn ? -4 : 4), y - 3, K0).px(e + (inn ? -5 : 4), y - 4, K0)
        }
        g.cut(0, 0); if (Q.brow) brows(Q.brow)
        // mond
        const m = o.talk ? 'talk' : ({ angry: 'grit', happy: 'laugh', scared: 'eek', sad: 'down' }[M] || Q.m0 || 'flat'), y = 49, L = C(lip)
        if (!Q.nomouth) {
          if (m === 'talk') g.el(37, y, 4, 3, [L, L, L, L, L]).row(35, y - 2, 5, W0).row(35, y + 1, 4, 0xe0607a)
          else if (m === 'grit') { g.row(32, y - 1, 10, L).row(31, y, 12, L).row(32, y, 10, W0).row(31, y + 1, 12, L).row(32, y + 1, 10, 0xe6dcd0).row(32, y + 2, 10, L); for (const x of [34, 37, 40]) g.col(x, y, 2, L) }
          else if (m === 'laugh') g.row(31, y - 2, 12, L).row(31, y - 1, 12, W0).row(32, y, 10, 0x8a1c34).row(33, y + 1, 8, 0xe0607a).row(34, y + 2, 6, L).px(30, y - 3, L).px(43, y - 3, L)
          else if (m === 'eek') { g.el(37, y, 5.4, 4, [L, L, L, L, L]).row(34, y - 2, 7, W0).row(34, y + 2, 6, 0xe0607a); for (let x = 34; x < 41; x += 2) g.px(x, y - 1, W0) }
          else if (m === 'down') g.ln(32, y + 1, 35, y - 1, 1, [L, L, L]).row(35, y - 1, 5, L).ln(39, y - 1, 42, y + 1, 1, [L, L, L]).row(35, y + 1, 4, S[1])
          else if (m === 'smile') g.row(33, y, 8, L).px(32, y - 1, L).px(41, y - 1, L).px(31, y - 2, L).px(42, y - 2, L).row(35, y + 2, 4, S[1])
          else if (m === 'grin') g.row(31, y - 2, 12, L).row(32, y - 1, 10, W0).row(33, y, 8, 0xe6dcd0).row(33, y + 1, 8, L)
          else if (m === 'teeth') g.row(32, y - 1, 10, L).row(33, y, 8, W0).row(33, y + 1, 8, L).px(36, y, 0xffd65a).px(37, y, 0xffd65a)
          else if (m === 'open') g.el(37, y, 4, 3, [L, L, L, L, L]).row(35, y + 1, 5, 0xe0607a).row(35, y - 2, 4, W0)
          else if (m === 'smirk') g.row(33, y, 6, L).px(39, y - 1, L).px(40, y - 1, L).px(41, y - 2, L).px(42, y - 3, L)
          else if (m === 'pout') g.row(34, y + 1, 6, L).px(33, y + 2, L).px(40, y + 2, L).row(35, y + 3, 4, S[1])
          else g.row(33, y, 8, L).row(35, y + 2, 4, S[1]); g.cut(0, 0)
        }
        if (Q.over) Q.over(g, M)
        if (!Q.cloth) { const n = Q.noseC || S, big = Q.bigNose ? 4.6 : Q.nose ? 3.6 : 2.4; g.el(cx + 12 + (big > 3 ? 1 : 0), 44, big, big * .86, n, .1).px(cx + 11, 42, n[4]).px(cx + 12, 46, n[1]).cut(0, .4) }
        if (Q.post) Q.post(g, M)
        if (M === 'sad') g.ln(26, 43, 25, 47, 2, R('#8fe0ff')).px(25, 45, 0xffffff).cut(0, 0)
        if (M === 'scared') g.ln(49, 32, 50, 36, 2, R('#8fe0ff')).px(49, 35, 0xffffff).cut(0, 0)
      }
      if (o.grudge) g.ln(23, 44, 29, 50, 3, R('#f0c49a')).ln(29, 44, 23, 50, 3, R('#f0c49a')).el(26, 47, 1.2, 1.2, one(0xfff6e6)).cut(0, .75)
    }
    g.outline(.78); const dy = Q.dy || 0; G0.drawImage(g.canvas(), 0, dy)
    if (hatId) { const h = hat2(hatId, D.hat); G0.drawImage(h.c, 32 - h.ox, (Q.own ? 30 : 32) + dy - h.oy) }
    busts.set(key, { c: G0.canvas, real: !!H.hatart }); return G0.canvas
  }

  // API voor dorp en verhaal:
  //  draw(ctx,emi,{type,hat,x,y,dir,state:'lane',walk,look:0..5,vill:'truus'|..,act,actT}) act = dance|wave|freeze|scream|run|hide|throw|cower|cheer|talk, actT = seconden sinds het begin van de act (mag weg)
  //  bust(type,hat,{cast,look,mood:'angry'|'happy'|'scared'|'sad',talk:bool,bg:false}) -> canvas 64x64, bewaard: gerust elk beeld aanroepen
  //  actT mag weg; zonder actT loopt de klok vanaf het moment dat act verandert. throw laat los op 0,3 s (0,7 s totaal). act '' of 'walk' = gewoon lopen of staan, zonder wapen. warm([{type,look,vill}]) bakt vooruit.
  //  bazen: h.pose = {kind:'throw'|'cast'|'charge'|'tired'|'laugh'|'wind'|'swing', t: verstreken seconden, d: duur}; throw laat los op 56% van d. h.open > 0 = uitgeput.
  H.heroart = { init() { fxInit() }, draw, portrait, bust, _all: ALL, _N: N, _ACT: ACT, _frame: frame, _FX: FX }
  // schrik: wie vlakbij staat als Gloop uit de vloer komt, springt op
  H.on('oozed', d => { for (const h of H.S?.heroes || []) { if (h.state === 'dying' || h.state === 'eaten' || h.boss || abs(h.x - d.x) > 72 || abs(h.y - d.y) > 14) continue; let m = mem.get(h); if (m && H.t - m.fright > 2) m.fright = H.t + H.hash(h.uid || 0) * .1 } })
  // beelden klaarzetten zodra bekend is wie er komt, een paar per keer zodat niets hapert
  const todo = [], done = new Set()
  const queue = (h, acts) => { const t = kind(h), a = h.visits > 0 || !!h.cast && !h.vill, v = acts ? 'civ' : '', k = t + a + v; if (!ALL[t] || done.has(k)) return; done.add(k); const idle = !todo.length, D = ALL[t]; for (const n in N) if (!acts || n === 'walk' || n === 'idle' || n === 'panic') for (let f = 0; f < N[n]; f++) todo.push([t, n, f, a, D.keep ? '' : v]); if (D.boss) for (const n of ['throw', 'cast', 'charge', 'tired', 'laugh']) for (let f = 0; f < ACT[n]; f++) todo.push([t, n, f, a, v]); if (acts) for (const n of acts) if (ACT[n]) for (let f = 0; f < ACT[n]; f++) todo.push([t, n, f, a, D.keep ? '' : v]); if (idle) setTimeout(work, 0) }
  const work = () => { const t = performance.now(); while (todo.length && performance.now() - t < 2) frame(...todo.shift()); if (todo.length) setTimeout(work, 16) } // hooguit 2 ms per keer
  H.on('heroSpawn', d => d.h && queue(d.h))
  H.on('nightStart', () => { for (const p of H.S?.preview || []) queue(p) })
  H.heroart.warm = list => { for (const h of list) { if (h.vill) setTimeout(() => queue({ type: h.type, cast: h.vill }), 3000); queue(h, ['dance', 'wave', 'freeze', 'scream', 'hide', 'cower', 'throw', 'cheer', 'talk']) } } // dorp: roep aan bij het begin van de intro
})()
