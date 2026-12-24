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
    constructor(w, h, ox, oy) { this.w = w; this.h = h; this.ox = ox; this.oy = oy; const n = w * h; this.c = new Int32Array(n).fill(-1); this.e = new Int32Array(n).fill(-1); this.t = new Int32Array(n).fill(-1); this.te = new Int32Array(n).fill(-1); this.m = new Uint16Array(n); this.id = 0; this.dx = 0; this.dy = 0 }
    i(x, y) { x = round(x) + this.ox + this.dx; y = round(y) + this.oy + this.dy; return x < 0 || y < 0 || x >= this.w || y >= this.h ? -1 : y * this.w + x }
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
      const { t, c, w, te, e } = this, n = t.length
      if (sep) for (let i = 0; i < n; i++) if (t[i] < 0 && c[i] >= 0 && (t[i - 1] >= 0 || t[i + 1] >= 0 || t[i - w] >= 0 || t[i + w] >= 0)) { c[i] = mix(c[i], COOL, sep); if (e[i] >= 0) e[i] = -1 }
      for (let i = 0; i < n; i++) if (t[i] >= 0) { c[i] = dark ? mix(t[i], COOL, dark) : t[i]; e[i] = te[i]; t[i] = -1; te[i] = -1 }
      return this
    }
    outline(k = .8) {
      const { c, w } = this, n = c.length, o = c.slice()
      for (let i = 0; i < n; i++) if (c[i] < 0) { const x = i % w, a = x ? c[i - 1] : -1, b = x < w - 1 ? c[i + 1] : -1, u = c[i - w], d = c[i + w], q = d >= 0 ? d : b >= 0 ? b : a >= 0 ? a : u; if (q >= 0) o[i] = mix(q, INK, k) }
      this.c = o; return this
    }
    canvas(buf = this.c, alpha = 255) {
      const g = H.mk(this.w, this.h), im = g.createImageData(this.w, this.h), d = im.data; let any = 0
      for (let i = 0; i < buf.length; i++) if (buf[i] >= 0) { any = 1; const v = buf[i]; d[i * 4] = v >> 16 & 255; d[i * 4 + 1] = v >> 8 & 255; d[i * 4 + 2] = v & 255; d[i * 4 + 3] = alpha }
      if (!any) return null
      g.putImageData(im, 0, 0); return g.canvas
    }
  }

  // ---------- houding ----------
  const N = { walk: 6, idle: 4, climb: 4, jump: 2, carry: 6, panic: 6, haul: 6, grab: 2, stun: 2 }
  const leg = (q, s, up) => { q = ((q % 1) + 1) % 1; if (q < .5) return [s - 4 * s * q, 0]; const k = (q - .5) * 2; return [-s * cos(k ** 1.35 * PI), sin(k ** .85 * PI) * up * 1.3] }
  function pose(T, anim, f, angry) {
    const hip = T.hip || 6, th = T.th || 7, hr = T.hr || 5, run = anim === 'panic' || anim === 'haul'
    const s = run ? (T.run || (T.s || 4) + 1.5) : T.s || 4, q = f / N[anim], moving = run || anim === 'walk' || anim === 'carry'
    const p = { anim, f, q, T, angry, run, moving, back: anim === 'climb', face: angry ? 'angry' : 'normal', arms: anim, free: anim === 'walk' || anim === 'idle' || anim === 'jump' || anim === 'stun' }
    let a = [T.fw || 2, 0], b = [-(T.fw || 2), 0], bob = 0, lean = T.lean || 0
    if (moving) { a = leg(q, s, run ? 4 : T.lift || 2.4); b = leg(q + .5, s, run ? 4 : T.lift || 2.4); bob = (T.bounce ? [0, 2, 1] : [0, 1, 1])[f % 3]; if (run) { bob = [0, 2, 1][f % 3]; lean += T.robe ? 1 : 2 } if (anim === 'carry') { bob = f % 3 ? 0 : -1; lean -= 0 } }
    else if (anim === 'idle') bob = f === 1 || f === 2 ? 0 : -1 + (f === 3 ? 0 : 1) * 0
    else if (anim === 'jump') { a = [4, 4 - f]; b = [-4, 2 + f * 2]; bob = 3; lean += 1 }
    else if (anim === 'climb') { const u = [0, 2, 4, 2][f], v = [4, 2, 0, 2][f]; a = [3, u]; b = [-3, v]; lean = 0; bob = 1; p.u = u; p.v = v }
    else if (anim === 'grab') { lean += 3; bob = f ? -2 : -1; a = [3, 0]; b = [-3, 0] }
    else if (anim === 'stun') { lean += f ? -1 : 1; bob = -1; p.face = 'stun' }
    if (run) p.face = 'panic'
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
    if (T.arm && p.free) T.arm(p)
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
      else if (F === 'panic') g.px(e, y - 1, W).px(e + 1, y - 1, W).px(e, y, W).px(e + 1, y, D).px(e, y + 1, W).px(e + 1, y + 1, W)
      else if (F === 'angry') { const b = o.brow || 0x3a1420; g.px(e, y + 1, W).px(e + 1, y + 1, 0xb3172a); if (inn) g.px(e - 1, y - 1, b).px(e, y - 1, b).px(e, y, b).px(e + 1, y, b); else g.px(e, y, b).px(e + 1, y, b).px(e + 1, y - 1, b).px(e + 2, y - 1, b) }
      else g.px(e, y, D).px(e + 1, y + 1, D).px(e + 1, y, W).px(e, y + 1, W)
    }
    if (o.brows && F !== 'angry') g.row(e1 - (F === 'panic' ? 1 : 0), y - 2 + (F === 'normal' ? 1 : 0), 2, o.brows).row(e2, y - 2 + (F === 'normal' ? 1 : 0), 2, o.brows)
    const n = o.nose ?? 1; if (n) { g.px(x + 5, y + 2, skin[3]).px(x + 6, y + 2, skin[2]); if (n > 1) g.px(x + 5, y + 1, skin[4]).px(x + 6, y + 1, skin[3]).px(x + 5, y + 3, skin[1]).px(x + 6, y + 3, skin[1]).px(x + 7, y + 2, skin[2]) }
    if (!o.nomouth) { if (F === 'panic' || F === 'wow' || o.sing) g.row(x + 2, y + 3, 2, 0x5a1226).row(x + 2, y + 4, 2, 0xc4405a); else if (F === 'angry') g.row(x + 1, y + 4, 3, 0x5a1a2c).px(x + 4, y + 3, 0x5a1a2c); else if (F === 'stun') g.px(x + 1, y + 4, 0x5a1a2c).px(x + 2, y + 3, 0x5a1a2c).px(x + 3, y + 4, 0x5a1a2c); else g.row(x + 2, y + 4, 2, 0x7c2b36).px(x + 4, y + 3, 0x7c2b36) }
    if (p.angry) { g.px(x - 1, y + 2, 0xfff6e0).px(x, y + 3, 0xf0d9b8).px(x - 1, y + 4, 0xfff6e0).px(x - 2, y + 3, 0xfff6e0).px(x - 1, y + 3, 0xd84a4a) } // pleister
    g.cut(0, 0)
  }
  function sack(g, p) { const x = p.tx - 8, y = p.ty + 3 + (p.f % 3 ? 0 : 1), r = R('#b98a52'); g.el(x, y, 6.2, 6, r).px(x - 1, y - 1, r[1]).px(x, y - 2, '#ffd34d').px(x, y - 1, '#ffd34d').px(x + 1, y - 1, '#ffd34d').px(x - 1, y - 1, '#ffd34d').px(x, y, '#ffd34d').px(x - 1, y + 1, '#d99a2a').px(x, y + 1, '#d99a2a').px(x + 1, y + 1, '#d99a2a').row(x + 2, y - 7, 3, '#ffcf45').glow(x + 3, y - 8, '#ffe98a').cut(); g.ln(x + 2, y - 5, p.tx - 4, p.ty + 1, 2, R('#7d5330')).cut() }
  const cape = (g, p, r, len, w = 5) => { const s = p.moving ? [0, 1, 2, 1, 0, 1][p.f] : p.f % 2, run = p.run ? 3 : 0, y1 = p.ty + len - (p.moving ? s : 0) - run; if (p.back) g.poly([[p.tx - 4, p.ty], [p.tx + 4, p.ty], [p.tx + 5, y1], [p.tx - 5, y1]], r); else g.poly([[p.tx - 2, p.ty], [p.tx + 1, p.ty], [p.tx, y1 - 2], [p.tx - w - s - run, y1], [p.tx - w - run + 1, p.ty + len * .5]], r); }

  const SK = { a: RS('#f2b48a'), b: RS('#e09a72'), c: RS('#c9825c'), d: RS('#8d5a45'), e: RS('#ffc9a3'), pale: RS('#dfe3f2') }
  // ---------- de veertien helden ----------
  const T = {}
  T.peasant = {
    s: 4, bounce: 1, hat: '#e3b34c', bg: '#6d8f4e',
    arm(p) { p.v = [p.tx + 7, p.ty + 4 + (p.f % 3 ? 0 : 1)] },
    draw(g, p) {
      const top = R('#e8d3a4'), ov = R('#4e78b8'), bt = R('#7b4d30'), sk = SK.a, hr = R('#b9662c')
      if (p.free) { const x = round(p.v[0]) + 1, y = p.bob * -1; g.ln(x - 1, y - 1, x + 1, y - 21, 1, R('#a8713c')); const s = R('#c3cbdc'); g.row(x - 1, y - 22, 5, s[2]).px(x - 1, y - 22, s[3]); for (const k of [-1, 1, 3]) g.col(x + k, y - 27, 5, s[k < 0 ? 4 : k > 2 ? 2 : 3]); g.cut() }
      arm(g, p, 1, top, sk); legs(g, p, ov, bt, 3)
      torso(g, p, top, 4, 4)
      const b = [p.tx - 3, p.ty + 3]; g.poly([[p.tx - 2, p.ty + 2], [p.tx + 3, p.ty + 2], [p.hipx + 4, p.hipy], [p.hipx - 4, p.hipy]], ov); if (!p.back) g.px(p.tx - 2, p.ty, ov[2]).px(p.tx - 2, p.ty + 1, ov[2]).px(p.tx + 3, p.ty + 1, ov[1]).px(p.tx + 3, p.ty, ov[1]).px(p.tx - 2, p.ty + 2, '#ffd65a').px(p.tx + 3, p.ty + 2, '#ffd65a').row(p.hipx, p.hipy - 2, 2, '#e0785a').row(p.hipx, p.hipy - 1, 2, '#b9523f'); g.cut(0, .3)
      head(g, p, sk, hr); face(g, p, sk, { nose: 2, under: () => p.back || (g.px(p.hx - 1, p.hy + 3, '#e8826a').px(p.hx, p.hy + 3, '#e8826a')) })
      if (!p.back && !p.angry && p.free) g.ln(p.hx + 4, p.hy + 4, p.hx + 8, p.hy + 3, 1, R('#e8c65a')).cut(0, 0) // strootje
      arm(g, p, 0, top, sk, 3)
    } }
  T.thief = {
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
      if (p.free) { const h = p.v; g.ln(h[0] + 2, h[1], h[0] + 6, h[1] - 3, 1, R('#dfe9f7')).px(h[0] + 6, h[1] - 3, '#ffffff').cut() }
      arm(g, p, 0, w, gl); if (p.free) g.px((p.sn[0] + p.n[0]) / 2, (p.sn[1] + p.n[1]) / 2, k[2]).cut(0, 0)
    } }
  T.knight = {
    s: 3, th: 8, aw: 5, fw: 2, hat: '#aab6cc', bg: '#3f5f96',
    arm(p) { p.v = [p.tx + 8, p.ty + 5]; p.n = [p.tx + 1, p.ty + 6] },
    draw(g, p) {
      const st = R('#a9b8d2'), bl = R('#3f6fd1'), sk = SK.a, d = R('#6f7f9e')
      if (p.free) { const x = p.v[0], y = p.v[1]; g.ln(x + 1, y - 2, x + 4, y - 15, 2, R('#dbe6f5')).px(x + 5, y - 17, '#fff').ln(x - 1, y - 2, x + 3, y - 1, 1, R('#ffc94a')).cut() }
      arm(g, p, 1, d, st, 3); legs(g, p, d, st, 3, { sp: 2 })
      torso(g, p, st, 6, 4); g.poly([[p.tx - 2, p.ty], [p.tx + 3, p.ty], [p.hipx + 3, p.hipy + 2], [p.hipx - 3, p.hipy + 2]], bl); if (!p.back) g.row(p.tx, p.ty + 3, 3, '#ffd65a').col(p.tx + 1, p.ty + 2, 4, '#ffd65a'); g.row(p.hipx - 4, p.hipy - 1, 9, '#6b4326').cut(0, .35)
      head(g, p, sk, R('#7c4a2a'))
      face(g, p, sk, { nose: 1, nomouth: 1, brows: '#7c4a2a' }); if (!p.back) { const m = R('#a9632e'); g.row(p.hx + 1, p.hy + 3, 6, m[2]).row(p.hx, p.hy + 4, 2, m[1]).px(p.hx - 1, p.hy + 3, m[3]).px(p.hx + 6, p.hy + 4, m[1]).px(p.hx + 7, p.hy + 3, m[2]).row(p.hx + 1, p.hy + 3, 2, m[3]).cut(0, 0) }
      g.el(p.tx - 5, p.ty + 1, 3, 2.6, st).cut(); g.el(p.tx + 6, p.ty + 1, 2.4, 2.3, st).cut(.1)
      arm(g, p, 0, d, st, 3)
      if (p.free) { const x = p.tx - 1, y = p.ty + 3; g.map(x, y, ['LLLLLLS', 'LbbBbbS', 'LbBYBbS', 'LbYYYbS', 'LbBYBbS', 'SbBYbbS', '.SbbbS.', '..SSS..'], { L: st[4], S: st[1], b: bl[2], B: bl[3], Y: '#ffd65a' }).cut() }
    } }
  T.knightbare = { // magneet heeft het pantser gepakt: hansop met hartjes
    s: 4, th: 8, aw: 4, hat: '#aab6cc', bg: '#3f5f96',
    draw(g, p) {
      const w = R('#f3e4d8'), sk = SK.a, m = R('#a9632e'), ht = '#ff5a7a'
      arm(g, p, 1, w, sk, 2); legs(g, p, w, sk, 3, { sp: 1.5 }); torso(g, p, w, 4, 4)
      for (const [a, b] of [[-2, 2], [2, 4], [-1, 7]]) g.px(p.tx + a, p.ty + b, ht).px(p.tx + a + 1, p.ty + b, ht).px(p.tx + a, p.ty + b + 1, '#d93a5e'); g.cut()
      head(g, p, sk, R('#7c4a2a')); face(g, p, sk, { nose: 1, nomouth: 1, brows: '#7c4a2a', face: p.face === 'normal' ? 'wow' : p.face, under: () => g.row(p.hx - 1, p.hy + 3, 2, '#ff7a6a') }); if (!p.back) g.row(p.hx + 1, p.hy + 3, 6, m[2]).row(p.hx, p.hy + 4, 2, m[1]).px(p.hx + 6, p.hy + 4, m[1]).row(p.hx + 1, p.hy + 3, 2, m[3]).cut(0, 0)
      arm(g, p, 0, w, sk, 2)
    } }
  T.mage = {
    s: 3, robe: 1, th: 8, hat: '#5b49c9', bg: '#3c3488', orb: 1,
    arm(p) { p.v = [p.tx + 8, p.ty + 3 + (p.f % 3 ? 0 : 1)]; p.n = [p.tx + 1, p.ty + 5] },
    draw(g, p) {
      const r = R('#5a4fd6'), sk = SK.e, wh = R('#e8e6f6'), w = R('#96643c')
      if (p.free) { const x = p.v[0] + 1, y = p.v[1]; g.ln(x, -1, x, y - 10, 1, w).px(x - 1, y - 11, w[2]).px(x + 2, y - 12, w[2]).px(x + 1, y - 10, w[1]).px(x - 2, y - 12, w[3]).cut(); for (const [a, b, c] of [[0, -13, '#e6fbff'], [1, -13, '#8ef0ff'], [-1, -13, '#b9f6ff'], [0, -14, '#c9f8ff'], [0, -12, '#5fd0ff'], [1, -14, '#8ef0ff'], [1, -12, '#4ab4f5'], [-1, -12, '#5fd0ff'], [-1, -14, '#e6fbff'], [0, -15, '#8ef0ff'], [2, -13, '#4ab4f5'], [-2, -13, '#8ef0ff']]) g.glow(x + a, y + b, c); g.cut(0, 0) }
      arm(g, p, 1, r, sk, 3)
      robe(g, p, r, R('#8c5a34'), 4, 5, R('#ffc94a')); if (!p.back) g.px(p.hipx - 3, p.hipy + 3, '#ffe27a').px(p.hipx + 3, p.hipy + 1, '#ffe27a').px(p.hipx - 1, p.hipy + 1, '#ffe27a'); g.cut()
      head(g, p, sk, wh)
      const s = p.sw > 0 ? 1 : p.sw < 0 ? -1 : 0
      if (!p.back) g.poly([[p.hx - 2, p.hy + 3], [p.hx + 5, p.hy + 3], [p.hx + 5, p.hy + 6], [p.hx + 2 - s, p.hy + 13], [p.hx, p.hy + 9]], wh).ln(p.hx + 2, p.hy + 5, p.hx + 2, p.hy + 9, 1, [0, 0, wh[1]]).cut(0, .35)
      face(g, p, sk, { nose: 2, nomouth: !p.run, brows: wh[4], brow: wh[1] }); if (!p.back) g.row(p.hx + 1, p.hy + 3, 5, wh[4]).px(p.hx, p.hy + 4, wh[3]).cut(0, 0)
      arm(g, p, 0, r, sk, 3, { cuff: '#ffc94a' })
    } }
  T.bard = {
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
  T.priest = {
    s: 3, robe: 1, th: 8, hat: '#f2ead0', bg: '#c39a4a', aw: 4,
    arm(p) { p.v = [p.tx + 8, p.ty + 4]; p.n = [p.tx + 3, p.ty + 5] },
    draw(g, p) {
      const r = R('#f0e9da'), go = R('#ffc94a'), sk = SK.b, h = R('#8b6a4c')
      if (p.free) { const x = p.v[0] + 2, y = p.v[1]; g.ln(x, -1, x, y - 9, 1, go).cut(); for (let k = 0; k < 8; k++) g.glow(x + round(cos(k * PI / 4) * 3), y - 13 + round(sin(k * PI / 4) * 3), k % 2 ? '#ffd34d' : '#fff0a8'); g.glow(x, y - 13, '#fffbe0').glow(x + 1, y - 13, '#ffe27a').glow(x - 1, y - 13, '#ffe27a').glow(x, y - 14, '#ffe27a').glow(x, y - 12, '#ffe27a').cut(0, 0) }
      arm(g, p, 1, r, sk, 3)
      robe(g, p, r, R('#8c5a34'), 5, 6, go); g.el(p.hipx + 1, p.hipy - 1, 6, 4.6, r).cut()
      if (!p.back) g.ln(p.tx, p.ty, p.hipx + 1, -4, 2, R('#c23b4e')).ln(p.tx + 4, p.ty, p.hipx + 5, -4, 2, R('#c23b4e')).px(p.hipx + 1, -5, '#ffd65a').px(p.hipx + 5, -5, '#ffd65a').row(p.hipx - 5, p.hipy + 1, 12, go[1]).row(p.hipx - 5, p.hipy + 1, 5, go[2]).cut(0, .25)
      g.el(p.hx + 1, p.hy + 5, 4.5, 2, sk).cut()
      head(g, p, sk, h, { tonsure: 1 }); face(g, p, sk, { nose: 2, closed: 1, under: () => g.row(p.hx - 1, p.hy + 3, 2, '#e4705c') })
      if (p.free) { const x = p.n[0], y = p.n[1]; g.map(x - 2, y - 3, ['rrrrrr', 'rRgRrw', 'rgggrw', 'rRgRrw', 'rrrrrw'], { r: '#a32f45', R: '#c94a5a', g: '#ffd65a', w: '#fff4dc' }).cut() }
      arm(g, p, 0, r, sk, 3, { cuff: '#ffc94a' })
    } }
  T.dwarf = {
    s: 3.5, hip: 5, th: 6, aw: 6, hdy: 1, sp: 2, hat: '#c78a3a', bg: '#9a5a30', al: 5,
    arm(p) { p.v = [p.tx + 9, p.ty + 4]; p.n = [p.tx - 6 - p.sw, p.ty + 6] },
    draw(g, p) {
      const r = R('#a33b44'), sk = SK.b, b = R('#f0863a'), br = R('#7a4c2e'), st = R('#b6c2d6')
      if (p.free) { const x = p.v[0] + 1, y = p.v[1]; g.ln(x, y + 5, x, y - 10, 2, R('#a8713c')).cut(); g.map(x - 6, y - 14, ['...LLLLLL....', '.LLMMMMMMMM..', 'LMMDDMMDDMMMD', 'MD...DD....DD', 'D...........D'], { L: st[4], M: st[2], D: st[1] }).cut() }
      arm(g, p, 1, r, sk, 3, { big: 1 }); legs(g, p, br, R('#5c3a2c'), 3, { sp: 3, big: 1 })
      torso(g, p, r, 7, 6); g.row(p.hipx - 6, p.hipy - 1, 13, br[1]).row(p.hipx + 1, p.hipy - 2, 4, '#ffd65a').row(p.hipx + 1, p.hipy, 4, '#c98a2c').cut()
      head(g, p, sk, b, { rx: 5.8, ry: 4.6 })
      if (!p.back) { const s = p.moving ? [0, 1, 0, 0, -1, 0][p.f] : 0; g.poly([[p.hx - 5, p.hy + 1], [p.hx + 6, p.hy + 2], [p.hx + 7, p.hy + 5], [p.hx + 5 + s, p.hy + 9], [p.hx + 1 + s, p.hy + 11], [p.hx - 3 + s, p.hy + 9], [p.hx - 6, p.hy + 5]], b); for (const k of [-3, 0, 3]) g.ln(p.hx + k, p.hy + 4, p.hx + k * .7 + 1 + s, p.hy + 8, 1, [0, 0, b[1]]); g.px(p.hx - 4, p.hy + 4, b[4]).px(p.hx - 1, p.hy + 6, b[3]).row(p.hx - 3 + s, p.hy + 8, 2, '#ffd65a').row(p.hx + 4 + s, p.hy + 8, 2, '#ffd65a').cut(0, .3) }
      face(g, p, sk, { nose: 2, nomouth: !p.run, brows: b[1], brow: b[0] }); if (!p.back) g.row(p.hx, p.hy + 3, 7, b[3]).px(p.hx - 1, p.hy + 4, b[3]).px(p.hx + 7, p.hy + 4, b[2]).cut(0, 0)
      arm(g, p, 0, r, sk, 3, { big: 1, cuff: br[2] })
    } }
  T.ranger = {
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
      if (p.free) { const x = p.v[0] + 1, y = p.v[1] + 1, w = R('#c98d4e'); for (let k = -8; k <= 8; k++) { const o = round(3 * cos(k / 8 * PI / 2)); g.px(x + o, y + k, w[k < -2 ? 3 : k > 4 ? 1 : 2]).px(x + o - 1, y + k, abs(k) < 7 ? w[1] : w[2]) } for (let k = -7; k <= 7; k++) g.px(x - 1, y + k, '#efe9da'); g.cut(0, .2) }
      arm(g, p, 0, r, le, 2)
    } }
  T.barbarian = {
    s: 4.5, hip: 8, th: 9, aw: 7, al: 8, hx: 2, hdy: 1, lean: 1, sp: 2, hat: '#8a5a3a', bg: '#a8443a',
    arm(p) { p.v = [p.tx + 11, p.ty + 7]; p.n = [p.tx - 9 - p.sw, p.ty + 9] },
    draw(g, p) {
      const sk = RS('#d98d62'), fu = R('#8a5c3e'), h = R('#c23a2c'), st = R('#c3cbdc')
      if (p.free) { const x = p.v[0] + 1, y = p.v[1]; g.ln(x, y + 7, x, y - 15, 2, R('#8a5a34')).cut(); g.map(x - 6, y - 17, ['.LL......LL..', 'LMML.LL.LMMD.', 'LMMMMDDMMMMD.', 'LMMMMDDMMMMD.', 'LMMMMDDMMMMD.', 'LMMD.DD.MMMD.', '.DD......DD..'], { L: st[4], M: st[2], D: st[1] }).cut() }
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
  T.ghost = {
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
  T.pirate = {
    s: 4, aw: 4, hat: '#3a3358', bg: '#2c5a86',
    arm(p) { p.v = [p.tx + 8, p.ty + 4]; },
    draw(g, p) {
      const r = R('#3556a0'), rd = R('#d2404a'), go = '#ffd65a', sk = SK.c, b = R('#4a3040')
      if (p.free) { const x = p.v[0] + 1, y = p.v[1], s = R('#dbe6f5'); g.ln(x + 1, y - 2, x + 5, y - 7, 2, s).ln(x + 5, y - 7, x + 6, y - 13, 2, s).px(x + 6, y - 14, '#fff').row(x - 1, y - 1, 4, go).px(x + 2, y, go).cut() }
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
  T.alchemist = {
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
      if (p.free) { flask(p.v[0] - 1, p.v[1] - 5); g.cut() }
      arm(g, p, 0, co, gl, 2, { cuff: gl[3], big: 1 })
    } }
  T.ninja = {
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
  T.tourist = {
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
  B.kingpip = {
    boss: 1, s: 4, hat: '#ffc94a', bg: '#8c2f5a', hip: 23, th: 6, light: [18, 60, [1, .75, .35], .3], hw: 24,
    draw(g, p) {
      const v = R('#8f3fb8'), go = R('#ffc23d'), rd = R('#c8324a'), sk = SK.e, w = R('#f6f0ea'), y0 = -(p.moving ? [0, 1, 1][p.f % 3] : p.anim === 'idle' ? (p.f > 1 ? 1 : 0) : 0), x0 = 0
      const porter = (x, off, far) => { // drager
        const s = 4, a = p.moving ? leg(p.q + off, p.run ? 5.5 : s, 3) : [2, 0], b = p.moving ? leg(p.q + off + .5, p.run ? 5.5 : s, 3) : [-2, 0], r = R(off ? '#3f8f8a' : '#4a78c0'), up = p.moving && round(p.q * 6 + off * 6) % 3 ? 1 : 0
        const q = { a: [x + round(a[0]), -round(a[1])], b: [x + round(b[0]), -round(b[1])], hipx: x, hipy: -5 - up, moving: p.moving, back: p.back }
        g.ln(x + 2, -10 - up, x + 3, -14 + y0, 2, r).cut(.3); legs(g, q, R('#e8d3a4'), R('#7b4d30'), 2)
        g.poly([[x - 3, -11 - up], [x + 3, -11 - up], [x + 4, -5 - up], [x - 4, -5 - up]], r).row(x - 4, -6 - up, 9, '#ffc23d').cut()
        const h = { hx: x + 1, hy: -14 - up, back: p.back, face: p.run ? 'panic' : p.anim === 'stun' ? 'stun' : 'normal' }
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
      const kx = 1, ky = -30 + y0 + (p.anim === 'stun' ? 1 : 0), hop = p.run ? p.f % 2 : p.anim === 'grab' ? -p.f * 2 : 0
      g.poly([[kx - 5, ky + 4], [kx + 4, ky + 4], [kx + 9, ky + 12], [kx + 12, ky + 14], [kx + 12, ky + 17], [kx - 15, ky + 22], [kx - 15, ky + 16], [kx - 9, ky + 11]], v)
      for (const [a, b] of [[-6, 9], [-9, 14], [-3, 13], [-12, 18]]) g.px(kx + a, ky + b, v[4]); for (let k = 0; k < 27; k++) { const Y = ky + 22 - round(k * 5 / 27); g.px(kx - 15 + k, Y, w[k < 9 ? 4 : 3]).px(kx - 15 + k, Y - 1, k % 5 === 2 ? 0x2a1c3c : w[2]) } g.cut()
      if (!p.back) g.poly([[kx, ky + 5], [kx + 5, ky + 5], [kx + 8, ky + 12], [kx + 2, ky + 13]], R('#5fa8e8')).col(kx + 4, ky + 6, 6, go[3]).row(kx + 6, ky + 13, 4, '#7b4d30').row(kx + 6, ky + 14, 5, '#5a3524').cut()
      g.el(kx, ky + 5, 6.4, 2.6, w).px(kx - 3, ky + 5, 0x2a1c3c).px(kx + 1, ky + 6, 0x2a1c3c).px(kx + 4, ky + 5, 0x2a1c3c).cut()
      const q = { ...p, hx: kx + 1, hy: ky - 1 - hop }; p.hx = q.hx; p.hy = q.hy
      head(g, q, sk, R('#e08a3a'), { rx: 6, ry: 5.4 }); face(g, q, sk, { nose: 2, brows: '#b9602a', under: () => g.row(q.hx - 1, q.hy + 3, 2, '#f07a72') }); if (!p.back) g.row(q.hx + 2, q.hy + 3, 5, '#e08a3a').px(q.hx + 1, q.hy + 2, '#e08a3a').px(q.hx + 7, q.hy + 2, '#b9602a').cut(0, 0)
      if (p.run) { for (const a of [-1, 1]) g.ln(kx + a * 5, ky + 6, kx + a * 10, ky - 3 + (p.f % 2) * a, 3, v).el(kx + a * 10, ky - 5 + (p.f % 2) * a, 1.6, 1.6, sk).cut() }
      else { g.ln(kx + 4, ky + 7, kx + 11, ky + 5, 3, v).cut(); const a = kx + 13, b = ky + 5; g.ln(a, b + 4, a, b - 7, 1, go).cut(); g.el(a, b - 9, 2.2, 2.2, R('#ff5a7a')).glow(a - 1, b - 10, '#ffd0dc').glow(a, b - 9, '#ff7a98').glow(a, b - 10, '#ffa8bc').row(a - 1, b - 6, 3, go[3]).cut(); g.el(a, b, 1.6, 1.6, sk).cut() }
      g.ln(-26, -13 + y0, -13, -13 + y0, 2, po).ln(13, -13 + y0, 27, -13 + y0, 2, po).cut()
      for (const x of [-17, 20]) g.el(x, -13 + y0, 1.6, 1.6, SK.b).cut()
    } }
  B.frostqueen = {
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
  B.baronember = {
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
  B.archmage = {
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
  B.hatmaker = {
    boss: 1, s: 6, hip: 15, th: 11, hr: 6, hx: 2, lean: 1, lift: 4, hat: '#2f6f6a', bg: '#255a58', light: [30, 70, [.5, 1, .7], .28], hw: 18,
    draw(g, p) {
      const co = R('#24807c'), pl = R('#7a3563'), sk = R('#ece2d0'), go = '#ffd65a', x = p.tx, y = p.ty, bl = R('#3a2f4e'), b = p.f % 3 ? 0 : 1
      const legw = far => { const f = far ? p.b : p.a, X = p.hipx + (far ? 2 : -2), kx = (X + f[0]) / 2 + (f[1] < 0 ? 4 : 2), ky = (p.hipy + f[1]) / 2 - 1; g.limb([X, p.hipy], [kx, ky], [f[0], f[1] - 3], 3, R('#e8dcc8')); for (let j = p.hipy; j < f[1] - 2; j += 1) for (let i = -9; i < 14; i++) { const q = g.i(i, j); if (q >= 0 && g.t[q] >= 0 && ((j - p.hipy) % 4 + 4) % 4 < 2) g.t[q] = pl[i < X ? 3 : 2] } g.row(f[0] - 1, f[1] - 3, 4, bl[3]).row(f[0] - 1, f[1] - 2, 7, bl[2]).row(f[0] - 1, f[1] - 1, 8, bl[1]).px(f[0] + 7, f[1] - 3, bl[2]).cut(far ? .35 : 0) }
      const hold = p.free || p.anim === 'carry' || p.anim === 'haul', wide = p.run
      const A = (s, h, d) => { const kx = (s[0] + h[0]) / 2 + (h[0] > s[0] ? 1 : -1), ky = max(s[1], h[1]) + 2; g.limb(s, [kx, ky], h, 2, co).row(h[0] - 1, h[1] + 1, 3, '#fff4dc').el(h[0], h[1] - 1, 1.6, 1.5, sk).cut(d) }
      const back = p.back
      // achterste armen
      const h1 = wide ? [x + 13, y - 8 + b * 2] : back ? [6, y - 4 + b * 3] : p.anim === 'grab' ? [x + 13, y + 14] : [x + 15, y + 1 - b], h2 = wide ? [x + 16, y + 3 - b] : [x + 14, y + 11 + b]
      A([x + 4, y + 3], h1, .25); if (!back) A([x + 4, y + 6], h2, .25); if (hold && !back) { tinyHat(g, h1[0], h1[1] - 3, 0); tinyHat(g, h1[0] + b, h1[1] - 8, 1, 2); tinyHat(g, h2[0], h2[1] - 3, 3, 0) }
      legw(1); legw(0)
      const s = p.sw > 0 ? 1 : p.sw < 0 ? -1 : 0
      g.poly([[x - 5, p.hipy - 4], [x + 1, p.hipy - 4], [x - 2, p.hipy + 2], [x - 7 - s, p.hipy + 11], [x - 9 - s - (p.run ? 3 : 0), p.hipy + 9]], co).cut(.1)
      g.poly([[x - 5, y], [x + 5, y], [x + 6, y + 3], [p.hipx + 4, p.hipy], [p.hipx - 4, p.hipy], [x - 6, y + 3]], co); if (!back) { g.poly([[x, y + 1], [x + 4, y + 1], [p.hipx + 3, p.hipy], [p.hipx + 1, p.hipy]], pl).px(x + 2, y + 5, go).px(x + 2, y + 8, go) } g.cut()
      if (!back) { g.ln(x - 3, y, x - 2, y + 9, 2, R('#ffd65a')).ln(x + 5, y, x + 5, y + 7 + b, 2, R('#ffd65a')); for (let j = 2; j < 9; j += 2) g.px(x - 3, y + j, '#7a4a1c').px(x + 5, y + j - 1, '#7a4a1c'); g.poly([[x + 1, y - 1], [x + 5, y - 2], [x + 5, y + 2]], R('#d9455f')).poly([[x + 1, y - 1], [x - 2, y - 2], [x - 2, y + 2]], R('#d9455f')).cut() }
      head(g, p, sk, R('#5a4a72'), { rx: 5.8, ry: 6, hb: 3 })
      if (!back) { // te brede glimlach
        const X = p.hx, Y = p.hy, F = p.face; for (const e of [X - 1, X + 3]) { const an = F === 'angry'; g.map(e, Y - 1, F === 'stun' ? ['k.k', '.k.', 'k.k'] : ['kkk', 'GgG', 'GKG', 'ggg'], { k: '#2a1c3c', G: ['#e8ff9a'], g: ['#a8f05a'], K: an ? ['#ff3a3a'] : 0x1c1030 }); }
        g.ln(X + 6, Y + 1, X + 9, Y + 2, 2, sk).cut(0, .3); const o = p.run ? 1 : 0
        g.row(X - 2, Y + 3, 9, '#5a1226').px(X - 3, Y + 2, '#5a1226').px(X + 7, Y + 2, '#5a1226').row(X - 1, Y + 4, 7, '#fffbe8').px(X + 1, Y + 4, '#c9b89a').px(X + 3, Y + 4, '#c9b89a').px(X + 5, Y + 4, '#c9b89a').row(X, Y + 5, 5, '#5a1226'); if (o) g.row(X, Y + 5, 5, '#8a1c34').row(X + 1, Y + 6, 3, '#5a1226'); g.px(X - 3, Y + 3, '#e8a0a0').cut(0, 0)
        if (p.angry) g.ln(X - 4, Y - 1, X - 3, Y + 4, 1, R('#c23b4e')).cut(0, 0)
      }
      const h3 = wide ? [x - 13, y - 9 - b * 2] : back ? [-6, y - 1 - b * 3] : p.anim === 'grab' ? [x + 9, y + 15] : p.anim === 'carry' ? [x - 9, y + 2] : [x - 14, y + 2 + b], h4 = wide ? [x - 15, y + 3 + b] : [x - 12, y + 12 - b]
      A([x - 4, y + 3], h3, 0); if (!back) A([x - 4, y + 6], h4, 0); if (hold && !back) { if (p.anim !== 'carry' && p.anim !== 'haul') { tinyHat(g, h3[0], h3[1] - 3, 2, 1); tinyHat(g, h3[0] - b, h3[1] - 9, 4, 0) } tinyHat(g, h4[0], h4[1] - 3, 8, 2) }
      if (p.anim === 'haul' || p.anim === 'carry') 0
    } }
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
  function build(type, anim, f, angry, v) {
    const D = ALL[type], b = D.boss, g = b ? new P(112, 92, 56, 82) : new P(64, 60, 32, 50), p = pose(D, anim, f, angry)
    if (!b && (anim === 'carry' || anim === 'haul')) sack(g, p)
    D.draw(g, p)
    if (b && (anim === 'carry' || anim === 'haul')) { sack(g, D.hw > 20 ? { tx: -13, ty: -22, f: p.f } : { tx: p.tx - 6, ty: p.ty + 3, f: p.f }) }
    if (v === 'bones') bones(g, p)
    g.outline()
    if (v === 'white') { for (let i = 0; i < g.c.length; i++) if (g.c[i] >= 0) g.c[i] = 0xfff8ec }
    if (v === 'char') for (let i = 0; i < g.c.length; i++) if (g.c[i] >= 0) { const q = g.c[i], l = ((q >> 16 & 255) * .4 + (q >> 8 & 255) * .45 + (q & 255) * .15) / 255; g.e[i] = -1; g.c[i] = mix(0x140f1a, 0x6a5a62, l * .8); if (H.hash(i * 1.7) < .07) { g.c[i] = 0xff7a2a; g.e[i] = 0xff5a1a } }
    if (v === 'char') { const X = p.hx, Y = p.hy; for (const e of [X, X + 3]) for (let k = 0; k < 4; k++) g.c[g.i(e + k % 2, Y + (k >> 1))] = k === 3 ? 0x140f1a : 0xffffff }
    const lag = p.moving ? (p.f % 3 === 1 ? 0 : p.f % 3 === 2 ? -1 : 0) : anim === 'jump' ? -2 : 0
    return { c: g.canvas(), e: g.canvas(g.e), ox: g.ox, oy: g.oy, w: g.w, h: g.h, hx: p.hx, hy: p.hy - 1 + (anim === 'panic' ? lag * 2 - 1 : lag), top: p.hy }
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
    FX.grudge = [0, 1, 2].map(f => { const g = new P(17, 13, 0, 0), r = R('#6a5688'); g.el(5, 5, 3.4, 2.8, r).el(9, 4, 4, 3.4, r).el(12, 6, 2.8, 2.4, r).row(3, 7, 11, r[1]).cut(); g.row(6, 4, 2, '#2a1840').row(10, 4, 2, '#2a1840').px(7, 5, '#ff5a5a').px(10, 5, '#ff5a5a').cut(0, 0); if (f) g.px(8, 8, '#ffe26a').px(f > 1 ? 9 : 7, 9, '#ffe26a').px(8, 10, '#fff6c0').px(f > 1 ? 7 : 9, 11, '#ffe26a').cut(0, 0); g.outline(.8); return g.canvas() })
    // ijsblok en bel, half doorzichtig
    const ice = (w, h) => { const g = H.mk(w, h); g.fillStyle = 'rgba(120,200,255,.42)'; g.fillRect(1, 2, w - 2, h - 2); g.fillRect(3, 0, w - 7, 2); g.fillStyle = 'rgba(235,252,255,.85)'; g.fillRect(3, 0, w - 7, 1); g.fillRect(0, 3, 1, h - 6); g.fillRect(1, 1, 2, 2); g.fillRect(3, 4, 2, floor(h * .4)); g.fillRect(6, 4, 1, floor(h * .2)); for (let k = 0; k < 7; k++) { g.fillRect(w - 6 - k, h * .35 + k | 0, 1, 1); g.fillRect(w - 10 + (k >> 1), h * .6 + k | 0, 1, 1) } g.fillStyle = 'rgba(52,104,196,.75)'; g.fillRect(w - 1, 3, 1, h - 4); g.fillRect(2, h - 1, w - 4, 1); g.fillRect(w - 3, 1, 2, 2); g.fillStyle = 'rgba(74,140,230,.45)'; g.fillRect(w - 5, 5, 4, h - 7); g.fillRect(3, h - 5, w - 8, 4); g.fillStyle = 'rgba(200,244,255,.9)'; g.fillRect(0, h - 3, 3, 3); g.fillRect(w - 5, h - 2, 5, 2); g.fillRect(6, h - 2, 4, 2); return g.canvas }
    FX.ice = [ice(24, 27), ice(46, 45), ice(58, 48)]
    const bub = (rx, ry) => { const g = H.mk(rx * 2 + 3, ry * 2 + 3); for (let y = -ry; y <= ry; y++) for (let x = -rx; x <= rx; x++) { const d = hypot(x / (rx + .4), y / (ry + .4)), a = Math.atan2(y, x); if (d > 1.0) continue; let c; if (d > 1 - 1.3 / rx) c = a < -1.2 && a > -2.9 ? 'rgba(240,255,255,.95)' : 'rgba(120,190,255,.75)'; else if (d > .72 && d < .86 && a < -1.9 && a > -2.8) c = 'rgba(255,255,255,.85)'; else if (d > .75 && a > .3 && a < 1.3) c = 'rgba(200,150,255,.35)'; else c = 'rgba(110,170,255,.13)'; g.fillStyle = c; g.fillRect(x + rx + 1, y + ry + 1, 1, 1) } return g.canvas }
    FX.bub = [bub(15, 17), bub(25, 27), bub(33, 28)]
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
  // sprite met voeten op x,y
  function put(ctx, img, q, x, y, flip) { if (!img) return; if (flip) { ctx.save(); ctx.translate(x, 0); ctx.scale(-1, 1); ctx.drawImage(img, -q.ox - 1, y - q.oy); ctx.restore() } else ctx.drawImage(img, x - q.ox, y - q.oy) }
  function putS(ctx, img, q, x, y, flip, sx, sy) { if (!img) return; ctx.save(); ctx.translate(x, y); ctx.scale(flip ? -sx : sx, sy); ctx.drawImage(img, -q.ox - (flip ? 1 : 0), -q.oy); ctx.restore() }

  const kind = h => h.type === 'knight' && h.armor === false ? 'knightbare' : h.type
  function die(ctx, emi, h, D, m, x, y, flip) {
    const type = kind(h), t = h.dieT || 0, by = h.state === 'eaten' ? 'bite' : h.dieBy || '', an = h.visits > 0, b = D.boss, k = b ? 1.6 : 1, sz = b ? 1.7 : 1
    const showHat = h.state === 'dying' && t <= .1 || h.state === 'eaten' && t <= .1
    const puff = (u) => { const f = floor(u * 4); if (f >= 0 && f < 4) { const c = FX.puff[f]; ctx.drawImage(c, x - round(19 * sz), y - round(22 * sz), round(38 * sz), round(28 * sz)) } }
    if (by === 'bite' || by === 'mimic') { // naar de bek getrokken en krimpend
      const u = min(1, t / (.42 * k)), e = u * u, q = frame(type, 'panic', floor(t * 20) % 6, an), gx = by === 'bite' ? (H.S?.gloop?.x ?? H.GLOOP.x) : x, gy = by === 'bite' ? (H.S?.gloop?.y ?? H.GLOOP.y) - 14 : y
      if (u >= 1) return
      const s = 1 - e * .85, X = round(x + (gx - x) * e), Y = round(y + (gy - y) * e - sin(u * PI) * 12); putS(ctx, q.c, q, X, Y, flip, s * (1 + e * .5), s); if (q.e) putS(emi, q.e, q, X, Y, flip, s * (1 + e * .5), s)
      if (showHat) hat(ctx, h.hat, X + (flip ? -q.hx : q.hx), Y + q.hy, flip, D.hat); return
    }
    if (by === 'frost') {
      const c = FX.ice[b ? D.hw > 20 ? 2 : 1 : 0], w = c.width, hh = c.height, q = frame(type, 'panic', 1, an)
      if (t < .22 * k) { const j = t > .1 ? (floor(t * 40) % 2 ? 1 : -1) : 0; put(ctx, q.c, q, x + j, y, flip); ctx.drawImage(c, x - (w >> 1) + j, y - hh + 1); if (showHat) hat(ctx, h.hat, x + (flip ? -q.hx : q.hx), y + q.hy, flip, D.hat); return }
      const u = (t - .22 * k) / .5; if (u >= 1) return // blok breekt in stukken
      ctx.globalAlpha = 1 - u * u; for (let i = 0; i < 9; i++) { const a = i % 3, d = i / 3 | 0, sx = floor(a * w / 3), sy = floor(d * hh / 3), sw = floor(w / 3), sh = floor(hh / 3), X = round(x - w / 2 + sx + (a - 1) * u * 24 * sz + (H.hash(i) - .5) * 9 * u), Y = round(min(y - sh * .5, y - hh + sy - sin(u * 2.4) * (13 - d * 3) + u * u * 34)); ctx.drawImage(q.c, q.ox - (w >> 1) + sx, q.oy - hh + sy, sw, sh, X, Y, sw, sh); ctx.drawImage(c, sx, sy, sw, sh, X, Y, sw, sh) } ctx.globalAlpha = 1; return
    }
    if (by === 'fire' || by === 'tesla') {
      const zap = by === 'tesla' ? .32 : 0, q = frame(type, t < zap ? 'panic' : 'idle', 0, an, t < zap && !D.boss && !D.ghost && floor(t * 22) % 2 === 0 ? 'bones' : t < zap && floor(t * 22) % 2 ? 'white' : 'char'), u = (t - zap - .35) / (.4 * k)
      if (u < 0) { const j = floor(t * 30) % 2; put(ctx, q.c, q, x + (t < zap ? j : 0), y, flip); put(emi, q.e, q, x + (t < zap ? j : 0), y, flip); if (showHat) hat(ctx, h.hat, x + (flip ? -q.hx : q.hx), y + q.hy, flip, D.hat); return }
      if (u >= 1) return // zakt in tot as
      for (let i = 0; i < 12; i++) { const H0 = floor(q.h / 12), s = min(1, max(0, u * 1.7 - i * .06)), dy = round(s * s * (q.oy - i * H0)); if (dy > q.oy - (i + 1) * H0) continue; ctx.globalAlpha = 1 - s * .6; ctx.drawImage(q.c, 0, i * H0, q.w, H0, x - q.ox + round(sin(i * 2 + t * 18) * s * 3), y - q.oy + i * H0 + dy, q.w, H0) } ctx.globalAlpha = 1
      ctx.fillStyle = '#2a2230'; const w = round(6 * sz + u * 4); ctx.fillRect(x - w, y - 2, w * 2, 2); ctx.fillStyle = '#4a3c4c'; ctx.fillRect(x - w + 2, y - 3, w * 2 - 5, 1); return
    }
    if (by === 'spit' || by === 'glue') { // lost op in slijm
      const u = min(1, t / (.6 * k)), q = frame(type, 'stun', floor(t * 8) % 2, an); if (u >= 1) return
      putS(ctx, q.c, q, x, y, flip, 1 + u * .5, 1 - u * .93); ctx.drawImage(FX.slim, x - round(11 * sz), y - round(6 * sz), round(22 * sz), round(8 * sz)); if (showHat) hat(ctx, h.hat, x + (flip ? -q.hx : q.hx), y + q.hy, flip, D.hat); return
    }
    // platgedrukt, even liggen, poef
    const q = frame(type, 'stun', 0, an, t < .06 ? 'white' : ''), s = t < .06 ? 1 : max(.18, 1 - (t - .06) * 11), wob = t < .3 ? 1 + sin(t * 50) * .06 : 1
    if (t < .5 * k) putS(ctx, q.c, q, x, y, flip, (1 + (1 - s) * .75) * wob, s)
    if (showHat) hat(ctx, h.hat, x + (flip ? -q.hx : q.hx), y + round(q.hy * s), flip, D.hat)
    if (t > .42 * k) puff((t - .42 * k) / (.35 * k))
  }

  function bar(ctx, emi, h, x, y, w) {
    const k = H.clamp(h.hp / h.maxHp, 0, 1), n = max(1, round((w - 2) * k)), X = x - (w >> 1), c = k > .55 ? '#7be04a' : k > .28 ? '#ffc23d' : '#ff4a4a', d = k > .55 ? '#3f9a3a' : k > .28 ? '#c9802a' : '#b0243a'
    ctx.fillStyle = '#1a1030'; ctx.fillRect(X, y, w, 4); ctx.fillStyle = '#4a3a62'; ctx.fillRect(X + 1, y + 1, w - 2, 2)
    ctx.fillStyle = c; ctx.fillRect(X + 1, y + 1, n, 1); ctx.fillStyle = d; ctx.fillRect(X + 1, y + 2, n, 1)
    emi.globalAlpha = .55; emi.fillStyle = c; emi.fillRect(X + 1, y + 1, n, 1); emi.fillStyle = d; emi.fillRect(X + 1, y + 2, n, 1); emi.globalAlpha = 1
  }

  function draw(ctx, emi, h) {
    const type = kind(h), D = ALL[type]; if (!D) return
    let m = mem.get(h); if (!m) mem.set(h, m = { t0: H.t, walk: -1, moveT: -9, fly: 0, px: h.x, back: false, fr: null })
    const st = h.st || {}, b = D.boss, an = h.visits > 0, mad = an || !!h.enraged, w = h.walk ?? h.x, seed = (h.uid || 0) * 1.37
    if (w !== m.walk) { m.walk = w; m.moveT = H.t }
    let x = round(h.x), y = round(h.y), flip = h.dir < 0
    if (h.state === 'dying' || h.state === 'eaten') { die(ctx, emi, h, D, m, x, y, flip); return }
    const frozen = st.freeze > 0, stun = st.stun > 0, fly = st.fly > 0, climb = (h.state === 'shaft' || h.state === 'ladder') && !fly
    let anim, f = 0, rot = 0
    const cyc = s => floor((w / (4 * s) % 1 + 1) % 1 * 6)
    if (fly) {
      if (st.fly > m.fly + .001 || !m.fly) { m.flyMax = st.fly; m.back = false } if (abs(h.x - m.px) > .05) m.back = (h.x - m.px) * h.dir < 0
      m.fly = st.fly; const u = 1 - st.fly / m.flyMax; anim = 'jump'; f = u > .5 ? 1 : 0
      if (abs(h.y - (H.LANES[h.lane] ?? h.y)) < 1) y -= round(sin(u * PI) * (m.back ? 16 : 12))
      if (m.back) { rot = floor(u * 7.9) % 4; anim = 'panic' }
    } else {
      m.fly = 0
      const mv = H.t - m.moveT < .12
      if (climb) { anim = 'climb'; f = floor(((h.y / 4) % 4 + 4) % 4) }
      else if (stun) { anim = 'stun'; f = floor(H.t * 4 + seed) % 2 }
      else if (h.state === 'steal') { anim = 'grab'; f = floor(H.t * 6 + seed) % 2 }
      else if (h.loot) { anim = h.state === 'flee' ? 'haul' : 'carry'; f = cyc(anim === 'haul' ? D.run || (D.s || 4) + 1.5 : D.s || 4) }
      else if (h.state === 'flee') { anim = 'panic'; f = mv ? cyc(D.run || (D.s || 4) + 1.5) : floor(H.t * 10) % 6 }
      else if (mv) { anim = 'walk'; f = cyc(D.s || 4) }
      else { anim = 'idle'; f = floor(H.t * 2.6 + seed) % 4 }
    }
    m.px = h.x
    if (frozen && m.fr) { [anim, f] = m.fr } else if (m.fr) { m.fr[0] = anim; m.fr[1] = f } else m.fr = [anim, f]
    if (D.ghost) y -= 2 + round(sin(H.t * 3 + seed) * 1.5); if (D.float && !climb) y -= D.float + round(sin(H.t * 2.2) * 1.6)
    const since = H.t - (h.hit ?? -9), hit = since >= 0 && since < .1, q = frame(type, anim, f, mad, hit ? 'white' : '')
    if (hit) x -= h.dir < 0 ? -1 : 1
    const HX = x + (flip ? -q.hx : q.hx), HY = y + q.hy, al = D.ghost ? (h.phase !== false ? .72 : .94) : 1
    if (D.light) H.light(x, y - D.light[0], D.light[1], D.light[2], D.light[3])
    if (st.slow > 0) ctx.drawImage(FX.goo[floor(H.t * 3) % 2], x - 13, y - 6)
    ctx.globalAlpha = al
    if (rot) { ctx.save(); ctx.translate(x, y - 12); ctx.rotate(rot * PI / 2 * (flip ? 1 : -1)); put(ctx, q.c, q, 0, 12, flip); hat(ctx, h.hat, flip ? -q.hx : q.hx, 12 + q.hy, flip, D.hat); ctx.restore() }
    else { put(ctx, q.c, q, x, y, flip); hat(ctx, h.hat, HX, HY, flip, D.hat) }
    ctx.globalAlpha = 1
    if (!rot && !hit) { if (D.ghost) { emi.globalAlpha = h.phase !== false ? .1 : .04; put(emi, q.c, q, x, y, flip); emi.globalAlpha = 1 } put(emi, q.e, q, x, y, flip) }
    else if (hit && !rot) { emi.globalAlpha = .5; put(emi, q.c, q, x, y, flip); emi.globalAlpha = 1 }
    if (h.type === 'archmage') for (let i = 0; i < 5; i++) { const a = H.t * 1.5 + i * TAU / 5, X = round(x + cos(a) * 22), Y = round(y - 20 + sin(a) * 6); if (sin(a) > -.3 || abs(cos(a)) > .6) { emi.fillStyle = i % 2 ? '#c878ff' : '#ffd65a'; emi.fillRect(X - 1, Y, 3, 1); emi.fillRect(X, Y - 1, 1, 3); emi.fillStyle = '#fff'; emi.fillRect(X, Y, 1, 1) } }
    const hw = b ? D.hw : 9, tall = b ? 2 : 1
    // toestanden
    if (st.burn > 0) for (let i = 0; i < (b ? 5 : 3); i++) { const c = FX.flame[(floor(H.t * 11) + i * 2) % 4], X = x + round((i - (b ? 2 : 1)) * hw * (b ? .42 : .6)) - 6, Y = y - 15 - (i % 2) * (b ? 15 : 3); ctx.drawImage(c, X, Y); emi.globalAlpha = .5; emi.drawImage(c, X, Y); emi.globalAlpha = 1 }
    if (st.slow > 0) { ctx.fillStyle = '#a4e84a'; const k = floor(H.t * 5) % 5; ctx.fillRect(x - 5, y - 5 + min(3, k), 1, 3); ctx.fillStyle = '#b060e0'; ctx.fillRect(x + 4, y - 7 + min(4, (k + 2) % 5), 1, 3) }
    if (frozen) { const c = FX.ice[b ? D.hw > 20 ? 2 : 1 : 0]; ctx.drawImage(c, x - (c.width >> 1), y - c.height + 1); emi.fillStyle = '#e8fcff'; const k = floor(H.t * 3) % 4; emi.fillRect(x - (c.width >> 1) + 4 + k * 4, y - c.height + 6 + k * 3, 1, 1) }
    if (h.shield > 0) { const c = FX.bub[b ? D.hw > 20 ? 2 : 1 : 0], Y = y - (b ? 23 : 13) - (c.height >> 1); ctx.drawImage(c, x - (c.width >> 1), Y); emi.globalAlpha = .4 + .1 * sin(H.t * 5); emi.drawImage(c, x - (c.width >> 1), Y); emi.globalAlpha = 1 }
    if (stun) for (let i = 0; i < 3; i++) { const a = H.t * 5 + i * TAU / 3, X = round(HX + cos(a) * 9) - 2, Y = round(HY - (h.hat ? 13 : 7) + sin(a) * 3) - 2; emi.drawImage(FX.star[sin(a) > 0 ? 0 : 1], X, Y); ctx.drawImage(FX.star[sin(a) > 0 ? 0 : 1], X, Y) }
    if (h.state === 'flee' && !climb) for (let i = 0; i < 2; i++) { const u = (H.t * 2.2 + i * .5 + seed) % 1, d = i ? 1 : -1; ctx.drawImage(FX.sweat, HX + round(d * (7 + u * 6)) - 2, HY - round(sin(u * PI) * 7)) }
    // wrok
    const topY = HY - (h.hat ? 14 : 5)
    let over = topY - 5
    if (an) {
      const age = H.t - m.t0
      if (age < 1.8) { const Y = topY - (h.hp < h.maxHp ? 21 : 17) - round(abs(sin(min(age, 1.2) * 7.8)) * 5 * max(0, 1 - age)); if (age < 1.5 || floor(H.t * 16) % 2) { ctx.drawImage(FX.bang, HX - 4, Y); emi.drawImage(FX.bang, HX - 4, Y) } }
      else { const u = (H.t + seed) % 3.4, g = FX.grudge[u < .12 ? 1 : u < .24 ? 2 : u > .34 && u < .44 ? 1 : 0], X = HX - (flip ? -2 : 19) + round(sin(H.t * 1.7 + seed)), Y = topY - 3; ctx.drawImage(g, X, Y); emi.globalAlpha = g === FX.grudge[0] ? .25 : .7; emi.drawImage(g, X, Y); emi.globalAlpha = 1 }
    }
    if (h.hp < h.maxHp && h.hp > 0) bar(ctx, emi, h, HX, min(over, y - (b ? 50 : 38)), b ? 34 : 16)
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

  H.heroart = { init() { fxInit() }, draw, portrait, _all: ALL, _N: N, _frame: frame, _FX: FX }
  // beelden klaarzetten zodra bekend is wie er komt, een paar per keer zodat niets hapert
  const todo = [], done = new Set(), queue = (t, a) => { const k = t + a; if (ALL[t] && !done.has(k)) { done.add(k); const idle = !todo.length; for (const n in N) for (let f = 0; f < N[n]; f++) todo.push([t, n, f, a]); if (idle) setTimeout(work, 0) } }
  const work = () => { const t = performance.now(); while (todo.length && performance.now() - t < 2) frame(...todo.shift()); if (todo.length) setTimeout(work, 16) } // hooguit 2 ms per keer
  H.on('heroSpawn', d => d.h && queue(d.h.type, d.h.visits > 0))
  H.on('nightStart', () => { for (const p of H.S?.preview || []) queue(p.type, p.visits > 0) })
})()
