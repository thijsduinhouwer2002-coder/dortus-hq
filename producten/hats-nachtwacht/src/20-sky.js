'use strict'
/*WERKER*/
// De bovenwereld (y 0..~100). Alles wordt bij setBiome een keer gebakken; per beeld alleen kopieren en kleine bewegende dingen.
// H.sky.drawFront(ctx) tekent de rafelrand van gras/sneeuw/as opnieuw over de aarde heen (aanroepen na dungeon.drawBack).
;(() => {
  const W = 640, HH = 104, G = 92, TAU = Math.PI * 2, { sin, cos, floor, abs, sqrt, max, min, round } = Math
  // ---------- pixelgereedschap (Uint32-lagen, 0xAABBGGRR) ----------
  const cache = {}
  const C = h => cache[h] ??= (255 << 24 | parseInt(h.slice(5, 7), 16) << 16 | parseInt(h.slice(3, 5), 16) << 8 | parseInt(h.slice(1, 3), 16)) >>> 0
  const R = s => s.split(' ').map(h => C('#' + h))
  const mix = (a, b, k) => {
    const f = s => { const p = a >>> s & 255, q = b >>> s & 255; return round(p + (q - p) * k) }
    return (255 << 24 | f(16) << 16 | f(8) << 8 | f(0)) >>> 0
  }
  const alpha = (c, a) => ((c & 0xffffff) | (round(a * 255) << 24)) >>> 0
  const B = [0, 32, 8, 40, 2, 34, 10, 42, 48, 16, 56, 24, 50, 18, 58, 26, 12, 44, 4, 36, 14, 46, 6, 38, 60, 28, 52, 20, 62, 30, 54, 22, 3, 35, 11, 43, 1, 33, 9, 41, 51, 19, 59, 27, 49, 17, 57, 25, 15, 47, 7, 39, 13, 45, 5, 37, 63, 31, 55, 23, 61, 29, 53, 21].map(v => (v + .5) / 64)
  const bay = (x, y) => B[(y & 7) << 3 | x & 7]
  const pick = (r, v, x, y, amp = .7) => r[max(0, min(r.length - 1, floor(v + .5 + (bay(x, y) - .5) * amp)))]
  const hs = (x, y) => { let n = Math.imul(x, 374761393) + Math.imul(y, 668265263) | 0; n = Math.imul(n ^ n >>> 13, 1274126177); return ((n ^ n >>> 16) >>> 0) / 4294967296 }
  const n1 = (x, s = 0) => { const i = floor(x), f = x - i, k = f * f * (3 - 2 * f); return hs(i, s) * (1 - k) + hs(i + 1, s) * k }
  const n2 = (x, y, s = 0) => { const j = floor(y), f = y - j, k = f * f * (3 - 2 * f); return n1(x, j * 57 + s) * (1 - k) + n1(x, j * 57 + 57 + s) * k }
  let P, E, PW, PH, bb // huidige laag, licht-laag, maat, omvang van het laatste ding
  const EMI = .5 // de scene zelf is al helder; emi geeft alleen de gloed erbij
  const lay = (w = W, h = HH) => new Uint32Array(w * h)
  const px = (x, y, c) => {
    x |= 0; y |= 0; if (x < 0 || y < 0 || x >= PW || y >= PH) return
    const i = y * PW + x; P[i] = c; if (E) E[i] = 0
    if (bb) { if (x < bb[0]) bb[0] = x; if (x > bb[2]) bb[2] = x; if (y < bb[1]) bb[1] = y; if (y > bb[3]) bb[3] = y }
  }
  const glow = (x, y, c, e = .6) => { px(x, y, c); x |= 0; y |= 0; if (x >= 0 && y >= 0 && x < PW && y < PH && E) E[y * PW + x] = mix(0xff000000, c, e * EMI) }
  const rect = (x, y, w, h, c) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) px(x + i, y + j, c) }
  let DIM = 1 // per hoofdstuk iets donkerder bakken, zodat de lichtlaag ruimte houdt en wit niet dichtslaat
  const toC = (d, w = PW, h = PH) => { if (DIM < 1) d = d.map(c => c >>> 24 ? (c & 0xff000000 | (c >>> 16 & 255) * (DIM + .03) << 16 | (c >>> 8 & 255) * DIM << 8 | (c & 255) * DIM) >>> 0 : c); const g = H.mk(w, h), im = g.createImageData(w, h); new Uint32Array(im.data.buffer).set(d); g.putImageData(im, 0, 0); return g.canvas }
  const sprite = (w, h, fn) => { const o = [P, E, PW, PH, bb]; PW = w; PH = h; bb = null; const p = P = lay(w, h), e = E = lay(w, h); fn(); const c = toC(p), D0 = DIM; DIM = 1; const r = { c, e: toC(e), w, h }; DIM = D0;[P, E, PW, PH, bb] = o; return r }
  // teken een ding los, geef het een lichtrand aan de maankant, en plak het in de laag
  let moon = { x: 0, y: 0 }
  const obj = (fn, rim, side, rk = .72) => {
    const oP = P, oE = E, ob = bb, t = P = lay(PW, PH), te = E = lay(PW, PH); bb = [9999, 9999, -1, -1]; fn(); const [x0, y0, x1, y1] = bb; bb = ob; if (ob && x1 >= 0) { ob[0] = min(ob[0], x0); ob[1] = min(ob[1], y0); ob[2] = max(ob[2], x1); ob[3] = max(ob[3], y1) } P = oP; E = oE
    const d = side || ((moon.x > (x0 + x1) / 2) ? 1 : -1), at = (x, y) => x >= 0 && y >= 0 && x < PW && y < PH && t[y * PW + x]
    for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
      const i = y * PW + x; if (!t[i]) continue
      const e = te[i]; P[i] = !e && rim && (!at(x + d, y) || !at(x, y - 1) && !at(x + d, y - 1)) ? mix(t[i], rim, rk) : t[i]; if (E) E[i] = e
    }
  }
  // ---------- lucht ----------
  const sky = o => {
    for (let y = 0; y < HH; y++) for (let x = 0; x < W; x++) {
      const d = sqrt((x - moon.x) ** 2 + ((y - moon.y) * 1.15) ** 2)
      let v = Math.pow(y / o.horizon, o.pow || 1.15) * (o.ramp.length - 1) + (n2(x * .012, y * .05, 3) - .5) * .9
      v += o.halo * max(0, 1 - d / o.haloR) ** 1.6
      if (o.milky) {
        const u = y - 58 + x * .12 + (n1(x * .02, 9) - .5) * 26, band = Math.exp(-(u * u) / 260), nn = n2(x * .05, y * .1, 21) * .6 + n2(x * .16, y * .25, 22) * .4
        v += band * (nn * 3.6 - .5) * o.milky; if (abs(u) < 5 && nn < .5) v -= 1.1 * band * o.milky
      }
      px(x, y, pick(o.ramp, v, x, y, .5))
    }
    const r = H.rng(o.seed || 7)
    for (let i = 0; i < o.stars; i++) { const x = r() * W, y = r() ** 1.5 * 66; if (hypot(x - moon.x, y - moon.y) > moon.r + 6) px(x, y, mix(P[(y | 0) * W + (x | 0)], C(o.starCol || '#e8e4ff'), .25 + r() * .6)) }
  }
  const hypot = Math.hypot
  const drawMoon = (o, e = .3) => {
    const { x: mx, y: my, r } = moon, rr = H.rng(o.seed || 5), cr = []
    for (let i = 0; i < o.craters; i++) { const a = rr() * TAU, d = sqrt(rr()) * r * .88; cr.push([mx + cos(a) * d, my + sin(a) * d, (.05 + rr() ** 2 * .17) * r + .8]) }
    for (let y = floor(my - r); y <= my + r; y++) for (let x = floor(mx - r); x <= mx + r; x++) {
      const dx = (x + .5 - mx) / r, dy = (y + .5 - my) / r, q = dx * dx + dy * dy; if (q > 1 || y < 0) continue
      if (o.crescent && hypot(dx - .62, dy + .3) < .84) continue
      let v = o.ramp.length - 1.2 - max(0, (dx * .55 + dy * .75) + .15) * 2.1 - q * q * .5
      v -= max(0, n2(x * 3.2 / r, y * 3.2 / r, o.seed + 4) - .5) * 5.5 + (n2(x * 9 / r, y * 9 / r, 77) - .5) * .8
      for (const c of cr) { const ex = (x - c[0]) / c[2], ey = (y - c[1]) / c[2], k = ex * ex + ey * ey; if (k < 1) v += k > .5 ? (ex + ey > 0 ? .9 : -1) : (ex + ey) * .5 - .5; else if (k < 1.7 && ex + ey < 0) v += .4 }
      glow(x, y, pick(o.ramp, v, x, y, .6), e)
    }
  }
  // wolken op een tegel die rondloopt; elk pixel weet welke bol voor ligt
  const clouds = o => {
    const oP = P, oE = E, t = P = lay(); E = null; const r = H.rng(o.seed), sd = new Float32Array(W * HH).fill(-9)
    for (let n = 0; n < o.n; n++) {
      const cx = (n + r() * .8) / o.n * W, by = o.y0 + r() * (o.y1 - o.y0), w = (o.w || 60) * (.5 + r()), k = 7 + r() * 6 | 0, cs = []
      for (let i = 0; i < k; i++) { const u = (i + .5) / k * 2 - 1, ry = (1 - u * u * .85) * (o.h || 9) * (.55 + r() * .6) + 1.2; cs.push([cx + u * w / 2 + r() * 4, by - ry * .35 - (1 - u * u) * r() * (o.h || 9) * .6, ry * (1.7 + r() * .8), ry]) }
      const lx = (moon.x > cx ? .5 : -.5)
      for (let y = floor(by - 28); y <= by + 2; y++) for (let x = floor(cx - w); x < cx + w; x++) {
        let bz = 0, v = -1
        for (const c of cs) { const dx = (x - c[0]) / c[2], dy = (y - c[1]) / c[3], q = 1 - dx * dx - dy * dy; if (q > 0 && q * c[3] > bz) { bz = q * c[3]; v = dx * lx - dy * .75 } }
        if (v === -1 || y < 0) continue
        if (y > by - n1(x * .14, n) * 3) continue
        const i = y * W + ((x % W) + W) % W; t[i] = pick(o.ramp, (v + .62) * (o.ramp.length - 1) * .8 - max(0, y - by + 4) * .3, x, y, .55); sd[i] = lx
      }
      for (let j = 0; j < 3; j++) { const y = by - 3 - j * 2 + r() * 2 | 0, l = w * (.5 + r() * .5), x0 = cx - l * r() - 6; if (y > 0) for (let i = 0; i < l; i++) { const q = y * W + ((floor(x0 + i) % W) + W) % W; if (!t[q]) t[q] = o.ramp[1] } }
    }
    const out = t.slice()
    for (let y = 1; y < HH; y++) for (let x = 0; x < W; x++) { const i = y * W + x; if (t[i] && sd[i] > -9 && !t[i - W] && t[i + W] && t[i + 2 * W] && (o.rimAll || abs(x - moon.x) < 230 || bay(x, y) > .6)) out[i] = o.rim }
    if (o.a) for (let i = 0; i < out.length; i++) if (out[i]) out[i] = alpha(out[i], o.a)
    P = oP; E = oE; return toC(out, W, HH)
  }
  const mist = (o) => { // zachte nevelbanen in vaste doorzichtige stappen
    const t = lay()
    for (let y = o.y0; y < o.y1; y++) for (let x = 0; x < W; x++) {
      const k = min(1, min(x, W - x) / 60), nn = n2(x * .022, y * .13, o.seed) * k + n2((x + W) * .022, y * .13, o.seed + 5) * (1 - k), f = sin((y - o.y0) / (o.y1 - o.y0) * Math.PI)
      const a = floor(max(0, nn * 1.7 - .55) * f * 5 + bay(x, y) * .9) / 5; if (a > 0) t[y * W + x] = alpha(o.col, min(1, a) * o.a)
    }
    return toC(t, W, HH)
  }
  // ---------- landschap ----------
  const fogAt = (c, fog, k, x, y) => k <= 0 ? c : mix(c, fog, min(1, floor(k * 6 + bay(x, y)) / 6))
  const mount = o => {
    const [hl, lit, mid, dark, deep] = o.cols, L = o.side || -1
    for (const [cx, top, sl, sr] of o.peaks) for (let y = top; y < HH; y++) {
      const t = y - top, w = .8 + n1(y * .13 + cx, 1) * .4, xl = cx - t * sl * w - n1(y * .7, cx) * 2, xr = cx + t * sr * (.8 + n1(y * .13, cx + 2) * .4) + n1(y * .7, cx + 9) * 2
      const rg = cx + (n1(y * .22 + cx, 4) - .5) * t * .55 + (n1(y * .9, cx) - .5) * 2
      for (let x = floor(xl); x <= xr; x++) {
        const left = x < rg, on = left === (L < 0), u = left ? (rg - x) / (rg - xl + 1) : (x - rg) / (xr - rg + 1)
        const nn = n2(u * 6 + cx, y * .09 + u * 2, left ? 31 : 32) * .7 + hs(x, y) * .06 + n2(u * 15, y * .2, cx) * .24
        let c = on ? (nn > .62 ? mid : nn < .34 ? hl : lit) : (nn > .6 ? mid : nn < .36 ? deep || dark : dark)
        if (o.snow && t < o.snowD * (.35 + n1(u * 9 + (left ? 0 : 40), cx) * 1.1)) c = on ? (nn > .66 ? o.snow[1] : o.snow[0]) : (nn > .55 ? o.snow[1] : o.snow[2])
        px(x, y, fogAt(c, o.fog, (y - o.fogY) / (o.fogH || 26), x, y))
      }
    }
  }
  const hill = (fn, cols, o = {}) => {
    for (let x = 0; x < W; x++) { const t = fn(x), sl = fn(x + 2) - fn(x - 2); for (let y = floor(t); y < HH; y++) {
      const d = y - t, v = d < 1 ? 3 : 2.4 - d * (o.f || .16) + (n2(x * .06 + y * .1, y * .3, o.s || 5) - .5) * 1.8 + sl * -.25 * (o.side || -1) * -1
      px(x, y, o.fog ? fogAt(pick(cols, v, x, y, .6), o.fog, (y - o.fogY) / (o.fogH || 14), x, y) : pick(cols, v, x, y, .6))
    } }
  }
  const pine = (x, b, h, cols, snow, L = -1) => {
    const p = max(3, h / 6.5), w = h * .24
    for (let i = 0; i < h; i++) {
      const f = (i % p) / p, half = i / h * w * (.6 + .6 * f) + .4, y = b - h + i, jl = hs(x + i, b) * 1.4, jr = hs(x - i, b) * 1.4
      for (let dx = -floor(half + jl); dx <= half + jr; dx++) {
        const q = dx / (half + 1) * -L; let c = q < -.25 ? cols[2] : q > .3 ? cols[0] : cols[1]
        if (f < .22 && i > p) c = cols[2]
        if (snow && f > .45 && (q > -.35 || f > .8) && hs(x + dx, y) > .22) c = q > .1 ? snow[0] : q > -.4 ? snow[1] : snow[2]
        if (snow && i < 3) c = snow[0]
        px(x + dx, y, c)
      }
    }
    rect(x, b - 1, h > 16 ? 2 : 1, 3, cols[2])
  }
  const forest = (o) => { const r = H.rng(o.seed); for (let x = -4; x < W + 6; x += o.gap * (.5 + r())) { if (o.skip?.(x)) continue; const b = o.base(x) + 2, h = (o.h0 + r() * o.h1) * (.6 + n1(x * .02, o.seed) * .8); pine(x | 0, b | 0, h | 0, o.cols, o.snow, moon.x > x ? 1 : -1) } }
  const branch = (x, y, a, len, th, r, cols, d = 0) => {
    const n = len | 0, side = moon.x > x ? 1 : -1; let cx = x, cy = y, w = th
    for (let i = 0; i < n; i++) {
      a += (r() - .5) * .42; cx += cos(a); cy += sin(a); w = th * (1 - i / n * .55); const h = max(0, (w - 1) / 2)
      for (let k = -h; k <= h + .01; k += .5) { const hx = cx + k * abs(sin(a)), hy = cy + k * abs(cos(a)) * .7; px(hx, hy, k * side > h * .3 && w > 2 ? cols[0] : k * side < -h * .3 ? cols[2] : cols[1]) }
      if (d < 5 && i > n * .35 && r() < .1 + d * .05 && w > .9) branch(cx, cy, a + (r() < .5 ? -1 : 1) * (.5 + r() * .6), len * (.4 + r() * .3), w * .68, r, cols, d + 1)
    }
    if (d < 5 && len > 4) { branch(cx, cy, a - .3 - r() * .5, len * .62, w * .85, r, cols, d + 1); branch(cx, cy, a + .3 + r() * .5, len * .55, w * .8, r, cols, d + 1) }
  }
  const deadTree = (x, b, h, cols, rim, seed) => obj(() => {
    const r = H.rng(seed), th = h * .15 + 1.4
    branch(x, b + 1, -Math.PI / 2 + (r() - .5) * .25, h * .42, th, r, cols)
    for (const s of [-1, 1]) for (let i = 0; i < th * 1.3; i++) rect(x + s * (th * .3 + i * .8), b - 3 + min(3, i * .8), 1, 5 - min(3, i * .8), cols[s > 0 === moon.x > x ? 1 : 2])
  }, rim, 0, .38)
  // ---------- bouwsels ----------
  const LIT = R('ffe9a0 ffc45a f08a30')
  const win = (x, y, w, h, c = LIT) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) glow(x + i, y + j, c[min(2, j + (i ? 0 : 0))], .62) }
  const house = (x, b, w, h, cl, snow, r) => {
    const rh = round(w * .62), L = moon.x > x ? 1 : -1
    if (r() < .6) { const cxx = x + (r() < .5 ? 2 : w - 4); rect(cxx, b - h - rh + 1, 2, rh, cl.wall[2]); if (snow) rect(cxx, b - h - rh, 2, 1, snow[0]) }
    rect(x + 1, b - h, w - 2, h, cl.wall[1]); rect(L > 0 ? x + w - 3 : x + 1, b - h, 2, h, cl.wall[0]); rect(x + 1, b - h, w - 2, 1, cl.wall[2])
    for (let i = 0; i <= rh; i++) { const hw = i / rh * w / 2 + .5; for (let k = -floor(hw); k < hw; k++) { const on = k * L > 0; px(x + w / 2 + k, b - h - rh + i, snow && (i < 2 || abs(k) > hw - 2 || hs(x + k, i) > .4) ? snow[on ? 0 : 1] : on ? cl.roof[(i + (k & 3 ? 0 : 1)) % 3 ? 0 : 1] : cl.roof[i % 3 ? 1 : 2]) } }
    const ww = w > 9 ? 2 : 1; if (w > 9) { win(x + 3, b - h + 2, ww, 2); win(x + w - 5, b - h + 2, ww, 2); rect(x + w / 2 - 1, b - 3, 2, 3, cl.wall[2]); if (r() < .7) win(x + w / 2 - 1, b - h - rh / 2 + 1, 1, 2) } else win(x + w / 2 - (r() < .5 ? 1 : 0), b - h + 1, 2, 2)
  }
  const tower = (x, b, w, h, cl, o = {}) => { // o.roof hoogte kegel, anders kantelen
    const L = moon.x > x + w / 2 ? 1 : -1, y0 = b - h
    for (let j = 0; j < h + 4; j++) for (let i = 0; i < w; i++) {
      let q = (L > 0 ? i + .5 : w - i - .5) / w, v = q * 2.7 + (hs(x + (i + (j / 3 & 1) * 2 >> 2), b + (j / 3 | 0)) - .5) * .9; if (j < 3) v -= .9; px(x + i, y0 + j, pick(cl.wall, 3.1 - v, x + i, y0 + j, .45))
    }
    const cw = w + 2; rect(x - 1, y0 - 2, cw, 2, cl.wall[1]); rect(L > 0 ? x + cw - 3 : x - 1, y0 - 2, 2, 2, cl.wall[0]); rect(x - 1, y0, cw, 1, cl.wall[3])
    if (o.roof) { const rh = o.roof; for (let i = 0; i <= rh; i++) { const hw = Math.pow(i / rh, 1.15) * (cw / 2 + 1) + .4; for (let k = -floor(hw); k < hw; k++) { const q = k * L / hw; px(x + w / 2 + k, y0 - 2 - rh + i, cl.roof[q > .35 ? 0 : q > -.25 ? (i % 4 ? 1 : 2) : 2]) } } rect(x + w / 2, y0 - rh - 5, 1, 4, cl.wall[2]) } else for (let i = 0; i < cw; i += 3) rect(x - 1 + i, y0 - 4, 2, 2, L > 0 === i > cw / 2 ? cl.wall[0] : cl.wall[1])
    if (o.win) for (const [dx, dy, ww = 1, hh = 2] of o.win) win(x + dx, y0 + dy, ww, hh)
  }
  const shroom = (x, b, h, cw, ch, o) => { // reuzenpaddenstoel met lichtgevende lamellen
    const L = moon.x > x ? 1 : -1, bend = (hs(x, b) - .5) * h * .22, sw = max(1.5, cw * .2), top = b - h
    const X = y => x + bend * sin((b - y) / h * 1.9)
    for (let y = top + ch - 1; y <= b; y++) { const k = (y - top) / h, w = sw * (.75 + k * k * .65); for (let i = -w; i <= w; i++) { const q = i / w * L; px(X(y) + i, y, pick(o.stem, .95 - q * 1.25 + (hs(floor(i), y >> 2) - .5) * .5, floor(X(y) + i), y, .5)) } }
    const ry = top + ch + max(3, h * .12) | 0; if (cw > 8) for (let i = -sw - 2; i <= sw + 2; i++) { px(X(ry) + i, ry, o.stem[0]); px(X(ry) + i, ry + 1, o.stem[1]); if (floor(i) % 2) px(X(ry) + i, ry + 2, o.stem[2]) }
    const cx = X(top + ch), gh = max(1, ch * .32)
    for (let j = 0; j < gh; j++) { const hw = cw * sqrt(1 - (j / gh) ** 2) * .9; for (let i = -floor(hw); i <= hw; i++) { const gl = (floor(i / (1 + abs(i) / cw)) & 1) === 0; if (gl) (o.far ? px : glow)(cx + i, top + ch + j, o.gill[j > gh * .5 ? 1 : 0], .5); else px(cx + i, top + ch + j, o.gill[2]) } }
    const r = H.rng(x * 7 + b), sp = []; for (let i = 0; i < 4 + cw / 4; i++) sp.push([(r() * 2 - 1) * .85, r() * .8 + .1, r() * .09 + .07])
    for (let j = 0; j <= ch; j++) { const q = 1 - j / ch, hw = cw * Math.pow(1 - Math.pow(q, 1.9), .5); for (let i = -floor(hw); i <= hw; i++) {
      const u = i / cw; let v = 3.3 - (1 - q) * 1.9 + u * L * 1.4 - (j >= ch - 1 ? 1 : 0), s = 0
      for (const p of sp) { const d = ((u - p[0] * sqrt(1 - q * q * .7)) / p[2]) ** 2 + ((j / ch - p[1]) / (p[2] * cw / ch * .8)) ** 2; if (d < 1) s = d < .4 || u * L > p[0] * L ? 1 : 2 }
      px(cx + i, top + j, s ? o.spot[s - 1] : pick(o.cap, v, floor(cx + i), top + j, .5))
    } }
    if (o.drip && cw > 12) for (let i = -cw + 3; i < cw - 2; i += 3) if (hs(floor(i), x) > .5) { const l = hs(x, floor(i)) * 8 + 2; for (let j = 0; j < l; j++) px(cx + i, top + ch + 1 + j, o.stem[1]); glow(cx + i, top + ch + 1 + l, o.gill[0], .7) }
  }
  const crystal = (x, b, h, w, tilt, c, e = .45) => { for (let i = 0; i < h; i++) { const k = i / h, hw = (k > .72 ? (1 - k) / .28 : .75 + k * .3) * w / 2, cx = x + tilt * i; for (let d = -floor(hw); d <= hw; d++) glow(cx + d, b - i, d < -hw * .2 ? c[0] : d < hw * .4 ? c[1] : c[2], e * (.35 + k * .6)) } }
  const tomb = (x, b, w, h, k, c) => {
    if (k === 1) { rect(x + w / 2 - 1, b - h - 3, 2, h + 3, c[1]); rect(x + w / 2 - 1, b - h - 3, 1, h + 3, c[0]); rect(x + w / 2 - 3, b - h, 6, 2, c[1]); rect(x + w / 2 - 3, b - h, 6, 1, c[0]); rect(x, b - 2, w, 2, c[2]); return }
    for (let j = 0; j < h; j++) { const cut = k === 2 ? 0 : j === 0 ? 2 : j === 1 ? 1 : 0; for (let i = cut; i < w - cut; i++) px(x + i, b - h + j, i < cut + 1 || j === 0 ? c[0] : i > w - cut - 3 ? c[2] : c[1]) }
    if (w > 6) { rect(x + 2, b - h + 3, w - 4, 1, c[2]); rect(x + 3, b - h + 5, w - 6, 1, c[2]) } rect(x - 1, b - 1, w + 2, 2, c[2]); if (k === 3) { px(x + 3, b - h + 1, c[2]); px(x + 4, b - h + 2, c[2]); px(x + 3, b - h + 3, c[2]) }
  }
  const fence = (x0, x1, b, c) => { for (let x = x0; x < x1; x++) { const gone = hs(x >> 4, 3) > .82; if (!gone) { px(x, b - 7, c[1]); px(x, b - 3, c[1]) } if (x % 4 === 0 && !(gone && x % 8)) { rect(x, b - 9 - (x % 16 === 0 ? 2 : 0), 1, 10, c[1]); px(x, b - 10 - (x % 16 === 0 ? 2 : 0), c[0]) } } }
  const lamp = (x, b, c) => { rect(x, b - 15, 1, 15, c[1]); rect(x - 1, b - 1, 3, 1, c[1]); rect(x, b - 16, 5, 1, c[1]); px(x + 1, b - 15, c[1]); rect(x + 3, b - 15, 3, 1, c[2]); win(x + 3, b - 14, 3, 3); rect(x + 3, b - 11, 3, 1, c[2]) }
  const path = (pts, c) => { for (let i = 1; i < pts.length; i++) { const [x0, y0, w0] = pts[i - 1], [x1, y1, w1] = pts[i]; for (let y = y0; y <= y1; y++) { const k = (y - y0) / (y1 - y0), kk = k * k * (3 - 2 * k), x = x0 + (x1 - x0) * kk, w = w0 + (w1 - w0) * k; for (let d = -w; d <= w; d++) px(x + d, y, c[hs(floor(x + d), y) > .7 ? 1 : 0]) } } }
  // ---------- de poort (x 20..90, opening 36..68) ----------
  const gate = (b) => {
    const s = b.stone
    const stone = (x, y, u, v, dk = 0) => { // baksteenverband
      const row = floor(v / 6), off = row & 1 ? 4 : 0, ux = ((u + off) % 9 + 9) % 9, vy = ((v % 6) + 6) % 6, id = hs(floor((u + off) / 9) + row * 13, row)
      let c = 1.6 + (id - .5) * 1.5 - dk; if (vy === 0) c -= 1; if (vy === 5 || ux === 8) c = 3.9; else if (ux === 0) c -= .5; if (hs(x, y) > .93) c += .8
      px(x, y, s[max(0, min(4, round(c)))])
    }
    // de poort zit in een rotsige heuvel: dit is het hol van Gloop, zelfde plek als in het dorpsverhaal
    obj(() => {
      const top = x => 27 + ((x - 50) / 47) ** 2 * 34 + (n1(x * .13, 41) - .5) * 9 + (n1(x * .5, 6) - .5) * 3 + (x > 96 ? (x - 96) * 1.2 : 0), g = b.grass, L = moon.x > 50 ? 1 : -1
      for (let x = 0; x < 122; x++) { const t = top(x); for (let y = max(0, floor(t)); y < 93; y++) { const d = y - t, cx = x + n1(y * .2, 3) * 6, cy = y + n1(x * .15, 8) * 5, X = floor(cx / 13 + (floor(cy / 9) & 1) * .5), Y = floor(cy / 9), fx = cx / 13 + (Y & 1) * .5 - X, fy = cy / 9 - Y, id = hs(X, Y)
        if (d < 3 + n1(x * .6, 2) * 3) { px(x, y, pick(g, 3.4 - d * .7 + (hs(x, y) - .5), x, y, .5)); continue }
        let v = 2.7 + (id - .5) * 1.1 - (fx - .5) * L * -1.1 * -1 + (fy - .5) * 1.1 + (d < 8 ? .8 : 0); if (fx < .1 || fy < .13) v = 4; px(x, y, s[max(1, min(4, round(v)))]) } if (hs(x, 77) > .62) { const h = 2 + hs(x, 5) * 4; for (let j = 0; j < h; j++) px(x + (hs(x, 9) - .5) * j * .6, t - j, g[min(g.length - 1, 1 + (j > h * .6 ? 2 : 1))]) } }
      for (const [x, y, q] of [[8, 80, 8], [98, 84, 7], [109, 88, 5], [17, 87, 6]]) for (let j = -q; j <= q; j++) for (let i = -q * 1.3; i <= q * 1.3; i++) if ((i / 1.3) ** 2 + j * j < q * q && y + j < 93) px(x + i, y + j, pick(s, 2 + j / q * 1.6 - i / q * L * .7, x + i, y + j, .5))
    }, b.rim, 0, .5)
    obj(() => {
      // binnenkant: trap het donker in, met gloed van onder
      for (let y = 40; y < 94; y++) for (let x = 35; x < 70; x++) { const dy = 58 - y, dx = x + .5 - 52.5; if (dy > 0 && dx * dx + dy * dy > 18 * 18) continue; const q = hypot(dx, (y - 96) * .8); px(x, y, pick(b.inner, 4 - q / 11 + (abs(dx) > 11 ? -.6 : 0), x, y, .5)) }
      for (let k = 0; k < 4; k++) { const y = 91 - k * 3, w = 14 - k * 2; for (let x = -w; x <= w; x++) { px(52 + x, y, b.inner[min(4, 4 - (k >> 1))]); px(52 + x, y + 1, b.inner[0]) } }
      for (const [a, z] of [[23, 36], [69, 82]]) {
        for (let y = 46; y < 94; y++) for (let x = a; x < z; x++) stone(x, y, x - a, y - 46, (x - a < 3 ? .7 : x > z - 4 ? -.9 : 0))
        rect(a - 2, 87, z - a + 4, 6, s[2]); rect(a - 2, 87, z - a + 4, 1, s[0]); rect(a - 2, 92, z - a + 4, 1, s[4]) // voet
        rect(a - 2, 43, z - a + 4, 4, s[1]); rect(a - 2, 43, z - a + 4, 1, s[0]); rect(a - 2, 46, z - a + 4, 1, s[4]) // kraag
        for (let i = 0; i < 9; i++) { const hw = i * .85 + .5; for (let d = -floor(hw); d <= hw; d++) px((a + z) / 2 + d, 34 + i, d < 0 ? b.roof[i % 3 ? 0 : 1] : b.roof[i % 3 ? 1 : 2]) } // puntdak
        rect((a + z) / 2, 16, 1, 19, s[3])
      }
      for (let y = 26; y < 60; y++) for (let x = 24; x < 81; x++) { // boog van wigstenen
        const dx = x + .5 - 52.5, dy = 58 - y, d = hypot(dx, dy); if (dy < 0 || d < 17 || d > 28) continue
        const a = Math.atan2(dy, dx) / Math.PI * 11, f = a - floor(a), id = hs(floor(a), 5); let c = 1.5 + (id - .5) * 1.4 + (d < 18.2 ? 1.6 : 0) - (d > 26.8 ? 1.1 : 0) + (dx > 12 ? .8 : dx < -8 ? -.5 : 0); if (f < .13) c = 4; px(x, y, s[max(0, min(4, round(c)))])
      }
      // sluitsteen: schedel met hoed
      const sk = ['....hhhhhh....', '....hHHHHh....', '....hHHHHh....', '....rrrrrr....', '..hhhhhhhhhh..', '...wwwwwwww...', '..wwwwwwwwwd..', '..weewwweewd..', '..weewwweewd..', '..wwwwddwwdd..', '...wwwwwwdd...', '...wdwdwdw....', '...wdwdwdw....']
      const m = { h: C(b.hat[1]), H: C(b.hat[0]), r: C(b.hat[2]), w: C(b.bone[0]), d: C(b.bone[1]) }
      sk.forEach((l, j) => [...l].forEach((ch, i) => { if (ch === 'e') glow(45 + i, 24 + j, C(b.eye), .8); else if (m[ch]) px(45 + i, 24 + j, m[ch]) }))
      b.deco?.()
      rect(82, 50, 17, 2, C('#6b4630')); rect(82, 50, 17, 1, C('#9a6a42')); for (let i = 0; i < 6; i++) px(83 + i, 57 - i, C('#4a2f26')) // arm voor het bord
      for (const x of [29, 75]) { rect(x - 1, 60, 4, 2, C('#3a2c38')); rect(x, 57, 2, 8, C('#7a4e30')); rect(x - 1, 56, 4, 1, C('#574450')); rect(x - 1, 59, 1, 1, C('#574450')) }
    }, b.rim)
  }
  const signSprite = b => sprite(17, 21, () => {
    const w = R('b98552 94623c 6d4430 452a28'); for (const x of [2, 14]) for (let y = 0; y < 5; y++) px(x, y, C(y & 1 ? '#5a5266' : '#8f879c'))
    for (let y = 5; y < 20; y++) for (let x = 0; x < 17; x++) { if ((y === 5 || y === 19) && (x === 0 || x === 16)) continue; let c = y === 5 ? w[0] : y === 19 || x === 16 ? w[3] : (y - 5) % 5 === 4 ? w[2] : hs(x >> 2, y) > .75 ? w[2] : w[1]; px(x, y, c) }
    const g = ['...hhhhh...', '...hhhhh...', '...rrrrr...', '.hhhhhhhhh.', '...........', '.....y.....', '.....y.....', '...yyyyy...', '....yyy....', '.....y.....']
    g.forEach((l, j) => [...l].forEach((c, i) => { if (c === 'h') px(3 + i, 7 + j, C('#2a1a2c')); if (c === 'r') px(3 + i, 7 + j, C('#c8443c')); if (c === 'y') px(3 + i, 7 + j, C('#ffd873')) }))
    b.snowSign && rect(0, 4, 17, 2, C('#e8f4ff'))
  })
  const flameSprites = cols => Array.from({ length: 8 }, (_, f) => sprite(11, 17, () => {
    const a = f / 8 * TAU
    for (let y = 0; y < 16; y++) for (let x = 0; x < 11; x++) {
      const k = (16 - y) / 16, cx = 5 + sin(a + k * 5) * k * 1.9, hw = (k < .28 ? .55 + k * 1.7 : (1 - k) * 1.42) * 3.7 * (1 + .16 * sin(a * 2 + k * 9)), d = abs(x - cx) / max(.1, hw)
      if (d < 1 && k < .84 + .15 * sin(a * 2)) { const v = (1 - d) * 1.5 + (1 - k) * 1.5; glow(x, y, cols[v > 1.75 ? 0 : v > 1.2 ? 1 : v > .65 ? 2 : 3], .85) }
    }
    const sy = 7 - ((f * 1.3) % 7) | 0; px(5 + (f & 2), sy, cols[2])
  }))
  const flagSprites = cols => Array.from({ length: 8 }, (_, f) => sprite(17, 12, () => {
    for (let x = 0; x < 16; x++) { const o = sin(x * .55 - f / 8 * TAU) * x * .13, h = 7 - x * .16, sh = cos(x * .55 - f / 8 * TAU); for (let y = 0; y < h; y++) { if (x > 12 && abs(y - h / 2) < (x - 12) * .8) continue; px(x, 2 + o + y + x * .08, abs(y - 3) < 1 && x > 1 && x < 11 ? cols[3] : cols[sh > .35 ? 0 : sh > -.4 ? 1 : 2]) } }
  }))
  // ---------- grond en wuivend gras ----------
  const ground = b => {
    const c = b.grass
    for (let x = 0; x < W; x++) {
      const inShaft = x >= 36 && x < 69, dep = inShaft ? 0 : 95 + n1(x * .11, 5) * 4 + (hs(x, 1) ** 2) * (b.fr ?? 4.5)
      if (inShaft) { rect(x, 93, 1, HH - 93, C(b.inner0)); continue }
      for (let y = 91; y < HH; y++) {
        const d = y - 91; if (y > dep) { px(x, y, y > dep + 1 ? C(b.earth) : C(b.earthD)); continue }
        let v = 3.6 - d * .42 + (n2(x * .22, y * .5, 8) - .5) * 2 + (hs(x, y >> 1) - .5) * .7; if (y > dep - 1.3) v = min(v, 1); px(x, y, pick(c, v, x, y, .5))
      }
    }
    // rand die over de schacht hangt
    for (const [x0, d] of [[36, 1], [68, -1]]) for (let i = 0; i < 4; i++) rect(x0 + i * d, 91, 1, 5 - i, c[max(0, 2 - i)])
  }
  const grassFrames = b => {
    const r = H.rng(b.gs || 11), bl = []
    for (let x = 0; x < W; x++) {
      if (x > 34 && x < 70) continue; const den = n1(x * .06, 71); if (r() > b.dens * (.35 + den)) continue
      bl.push({ x, h: b.gh * (.35 + den * .55 + r() * .5), c: r() < .3 ? 3 : r() < .6 ? 2 : 1, l: (r() - .5) * .8, f: r() < b.fl && den > .32 ? 1 + floor(r() * b.flower.length) : 0, p: r() })
    }
    bl.sort((a, c) => a.c - c.c)
    return Array.from({ length: 12 }, (_, f) => sprite(W, 26, () => {
      for (const q of bl) {
        const wv = sin(f / 12 * TAU - q.x * .055) * .6 + sin(f / 12 * TAU * 2 - q.x * .13 + q.p * 2) * .28, h = q.f ? q.h + 2.5 : q.h; let lx = q.x, ly = 22
        for (let j = 0; j < h; j++) { const k = j / max(4, h); lx = q.x + (q.l + wv) * k * k * h * .5; ly = 22 - j; px(lx, ly, b.grass[min(b.grass.length - 1, q.c + (k > .6 ? 1 : 0))]) }
        if (q.f) { const F = b.flower[q.f - 1], put = b.flowerGlow ? (x, y, c) => glow(x, y, c, .55) : px; if (F[2]) { put(lx, ly - 1, F[0]); put(lx - 1, ly - 1, F[1]); put(lx + 1, ly - 1, F[1]); put(lx, ly - 2, F[1]); px(lx, ly, F[2]) } else { put(lx, ly - 1, F[0]); put(lx, ly - 2, F[1]) } }
      }
    }))
  }
  const aurora = () => Array.from({ length: 12 }, (_, f) => {
    const a = f / 12 * TAU, t = lay(W, 74), cg = [C('#a0ffc0'), C('#58f0a4'), C('#35c9b0'), C('#3b86c9'), C('#6a56c8'), C('#8a3fa8')]
    for (const [b0, amp, len, s, pw] of [[34, 9, 30, 1, .62], [54, 8, 36, 2, 1]]) for (let x = 60; x < W; x++) {
      const yb = b0 + sin(x * .013 + s * 2 + sin(a) * .35) * amp + sin(x * .034 + s + cos(a) * .5) * amp * .45 + sin(a + x * .02) * 1.5
      const st = .35 + .65 * n1(x * .11 + sin(a + x * .01) * 1.4, s * 3) * (.6 + .4 * n1(x * .45 + cos(a) * .9, s * 5)), env = min(1, (x - 60) / 110) * min(1, (W - x) / 90) * (.45 + .55 * sin(x * .0125 + s * 1.7 + sin(a) * .4) ** 2), L = len * (.55 + st * .7)
      for (let y = max(0, floor(yb - L)); y < min(74, yb + 3); y++) {
        const k = (yb - y) / L, v = (k < 0 ? 1 + k * 7 : Math.pow(1 - k, 1.25)) * st * env * pw * 1.5, al = floor(v * 7 + bay(x, y) * .95) / 7; if (al <= 0) continue
        const i = y * W + x, ci = k * 5.2 + (bay(x, y) - .5) * .7; if (!t[i] || (t[i] >>> 24) < al * 200) t[i] = alpha(cg[max(0, min(5, floor(ci + .3)))], min(.85, al * .85))
      }
    }
    return toC(t, W, 74)
  })
  // ---------- kleine beesten ----------
  const BAT = [['#.....#', '##.#.##', '.#####.', '...#...'], ['.......', '.#.#.#.', '#######', '#..#..#'], ['.......', '..###..', '.#####.', '#..#..#']]
  const BIRD = [['#...#', '.#.#.', '..#..'], ['.....', '##.##', '..#..'], ['.....', '.###.', '#...#']]
  const beast = (fr, col) => fr.map(f => sprite(f[0].length, f.length, () => f.forEach((l, y) => [...l].forEach((c, x) => c === '#' && px(x, y, C(col))))).c)
  // ---------- hoofdstukken ----------
  let D = null // alles wat gebakken is
  const village = (b, base, seed, x0 = 128, x1 = 226) => {
    const r = H.rng(seed), hs2 = []; for (let x = x0; x < x1;) { const w = 7 + r() * 6 | 0; hs2.push([x, w, 4 + r() * 3 | 0]); x += w + (r() < .3 ? 5 : -1) }
    obj(() => { for (const [x, w, h] of hs2) house(x, round(base(x + w / 2)) + 1, w, h, b.town, b.snowT, r) }, b.townRim)
    const cx = floor((x0 + x1) / 2) + 6, by = round(base(cx)) + 1; obj(() => { tower(cx, by, 7, 15, { wall: [b.town.wall[0], b.town.wall[0], b.town.wall[1], b.town.wall[2]], roof: b.snowT || b.town.roof }, { roof: 12, win: [[3, 3, 1, 3], [2, 9, 2, 2]] }) }, b.townRim)
    return { x: cx + 3, y: by - 32, hs2 }
  }
  const BI = {
    crypt: {
      dim: 0.9, moon: { x: 446, y: 31, r: 24 }, stone: R('b9a4c4 8f7aa6 6a5788 4a3b6a 2c2148'), roof: R('8a5a92 5e3b78 3c2658'), inner: R('0c0718 160c26 28123a 4a1e46 8a3a3e'), inner0: '#0c0718', rim: C('#ffd9c4'), hat: ['#5a3f8c', '#3a2766', '#d84a58'], bone: ['#efe2d2', '#b498a8'], eye: '#ffb03c',
      grass: R('231a44 35275e 4c3a7a 6a559a 9a82c0'), dens: .55, gh: 5, fl: .1, flower: [[C('#ffe08a'), C('#f3a0c8'), C('#8b6ac0')], [C('#fff4d8'), C('#c8b8ff'), C('#8b6ac0')], [C('#e85a72'), C('#b03a62')]], earth: '#1d1430', earthD: '#130c22', flag: R('d8485a a82e50 701f48 ffd27a'),
      town: { wall: R('8d6a9c 5f4682 3c2b60'), roof: R('8f4a78 60305f 3e2250') }, townRim: C('#ffc9b0'), light: [1, .82, .72],
      build() {
        sky({ ramp: R('17123c 221950 34246a 4f3084 733f94 a0529a cd6c94 ef9490 ffc49c'), horizon: 74, halo: 2.6, haloR: 120, stars: 150 })
        drawMoon({ ramp: R('b8707e d08c84 e6ac90 f4cca4 fce4bc'), craters: 15, seed: 5 }, .06)
        D.sky = toC(P); D.clouds = [[clouds({ seed: 3, n: 6, y0: 14, y1: 34, w: 95, h: 8, ramp: R('4a2f7c 63398a 844a96 ac5f9a'), rim: C('#ffd2b4') }), 1.6], [clouds({ seed: 8, n: 5, y0: 44, y1: 60, w: 120, h: 6, ramp: R('7a4592 9c5498 c46c98 e88f94'), rim: C('#ffe0bc') }), 3.2]]
        P = lay()
        const fog = C('#d98098')
        mount({ peaks: [[60, 44, 1.5, 1.4], [130, 50, 1.6, 1.7], [215, 38, 1.4, 1.5], [300, 46, 1.6, 1.4], [372, 40, 1.4, 1.7], [540, 42, 1.5, 1.4], [612, 36, 1.4, 1.5]], cols: R('d98aa6 b96a9e 9a5698 7f4790 7f4790'), side: 1, fog, fogY: 56, fogH: 24 })
        mount({ peaks: [[10, 52, 1.5, 1.5], [100, 58, 1.8, 1.6], [180, 60, 1.6, 1.8], [262, 52, 1.5, 1.5], [340, 60, 1.7, 1.7], [410, 62, 1.9, 1.7], [580, 54, 1.6, 1.6], [640, 58, 1.5, 1.5]], cols: R('a8629e 844a92 6a3c86 543078 4a2a70'), side: 1, fog: C('#b0608f'), fogY: 68, fogH: 22 })
        D.far = toC(P); D.mist = [[mist({ y0: 60, y1: 84, seed: 3, col: C('#f0a0a8'), a: .6 }), 4]]
        P = lay()
        const h1 = x => 76 + sin(x * .021 + 1) * 3 + sin(x * .05) * 1.5 - 5 * Math.exp(-(((x - 176) / 50) ** 2))
        hill(h1, R('3f2a66 50367a 664490 8a5aa2'), { fog: C('#8a4e90'), fogY: 86, s: 4 })
        forest({ seed: 5, gap: 5, h0: 7, h1: 7, base: h1, cols: R('7a4e98 553a80 3c2a66'), skip: x => x > 112 && x < 244 })
        D.vil = village(this, h1, 21); path([[176, 76, .5], [196, 81, 1], [150, 87, 2], [106, 93, 4]], R('a074a8 7e5894'))
        const h2 = x => 84 + sin(x * .03) * 2 - 21 * Math.exp(-(((x - 505) / 46) ** 4)) - 5 * Math.exp(-(((x - 505) / 90) ** 2))
        hill(h2, R('241a48 31235c 43306f 5f4688'), { f: .1, s: 9 })
        // kasteel voor de maan
        const cl = { wall: R('8a68a8 5e4688 40306a 2a1f50'), roof: R('8c4c84 5a3068 38204e') }, b = 64
        obj(() => { tower(497, b - 6, 15, 34, cl, { roof: 14, win: [[4, 6, 2, 3], [9, 6, 2, 3], [6, 15, 2, 4], [11, 21, 1, 3]] }) }, C('#ffcfb8'))
        obj(() => { tower(519, b - 4, 10, 25, cl, { roof: 12, win: [[3, 5, 2, 3], [6, 13]] }); tower(484, b - 4, 9, 27, cl, { roof: 11, win: [[4, 5, 1, 3], [2, 13], [5, 19]] }) }, C('#ffcfb8'))
        obj(() => { tower(490, b, 34, 14, cl, { win: [[6, 4], [11, 4], [16, 4], [27, 4]] }); for (let j = 0; j < 7; j++) rect(504, b - 7 + j, 7, 1, C('#160e30')); win(506, b - 5, 3, 5) }, C('#ffcfb8'))
        obj(() => { tower(464, b + 3, 10, 21, cl, { roof: 9, win: [[4, 5, 2, 2], [6, 12]] }); tower(532, b + 3, 11, 17, cl, { win: [[4, 4, 2, 2], [6, 10]] }); rect(474, b - 6, 16, 11, cl.wall[2]); for (let x = 474; x < 490; x += 3) rect(x, b - 8, 2, 2, cl.wall[1]); win(480, b - 3, 1, 2); win(485, b - 3, 1, 2); rect(526, b - 3, 7, 9, cl.wall[2]) }, C('#ffcfb8'))
        path([[507, 65, 1], [520, 72, 1.5], [488, 79, 2], [530, 90, 3]], R('6b5092 4e3a78'))
        forest({ seed: 9, gap: 6, h0: 8, h1: 10, base: h2, cols: R('4d387c 33265c 211842'), skip: x => x < 238 || x > 440 && x < 572 })
        const tr = R('4a3674 2c2052 1a1238'), rim = C('#ffb9ac')
        deadTree(254, 92, 58, tr, rim, 14); deadTree(604, 92, 66, tr, rim, 5); deadTree(382, 91, 34, tr, rim, 23); deadTree(113, 91, 38, tr, rim, 8)
        const ts = R('cdb8d4 8a76ac 54427c'), ir = R('8a74aa 35285c 1c1438')
        obj(() => fence(284, 372, 92, ir)); obj(() => fence(404, 470, 92, ir))
        for (const [x, w, h, k] of [[292, 8, 9, 0], [308, 7, 7, 1], [322, 9, 11, 3], [340, 7, 8, 0], [356, 8, 9, 1], [408, 9, 10, 0], [424, 7, 7, 2], [440, 8, 10, 1], [456, 8, 8, 0], [556, 9, 10, 3], [572, 7, 8, 1]]) obj(() => tomb(x, 92, w + 1, h + 4, k, ts), rim)
        obj(() => lamp(394, 92, ir)); obj(() => lamp(232, 92, ir)); obj(() => lamp(540, 92, ir))
      },
      fly: ['bat', '#1c1236'], wisps: [[300, 80], [346, 78], [430, 80], [566, 79]]
    },
    fungal: {
      dim: 0.86, moon: { x: 236, y: 22, r: 12 }, stone: R('9cc8b0 6a9c92 467a78 2c5660 153840'), roof: R('d86a8a a03f72 642a58'), inner: R('03121c 06202a 0b343a 125850 2fa07a'), inner0: '#03121c', rim: C('#c8ffe0'), hat: ['#d0487a', '#96305e', '#ffe48a'], bone: ['#e4f4dc', '#8fbcae'], eye: '#7dffc0',
      grass: R('07303a 0c4a4c 14695c 2c9270 6fd08c'), dens: .8, gh: 7, fl: .2, flowerGlow: true, flower: [[C('#eaffd0'), C('#62f0c0')], [C('#ffd0f0'), C('#e070d0'), C('#8a3f9a')], [C('#fff4a0'), C('#8cf0a0')]], earth: '#0a2228', earthD: '#051619', flag: R('e86aa0 b8427e 782a62 9dffd0'),
      town: { wall: R('bfe0c0 7fb09c 487a74'), roof: R('e87a8c b04a74 6e2e5c') }, townRim: C('#d8ffe0'), light: [.55, 1, .85],
      build() {
        sky({ ramp: R('0b0d2c 0c1a3c 0a2c4a 0c4456 126064 1f8074 40a288 78c6a0 b8e6b8'), horizon: 80, halo: 2.4, haloR: 95, stars: 90, starCol: '#d0fff0' })
        drawMoon({ ramp: R('7cc8a0 a8e4b4 d4f8c8 f0ffdc'), craters: 5, seed: 8, crescent: true }, .2)
        D.sky = toC(P); D.clouds = [[clouds({ seed: 13, n: 6, y0: 12, y1: 34, w: 110, h: 6, ramp: R('123250 164860 1e6470 2f8680'), rim: C('#9ae8bc') }), 1.4]]
        P = lay()
        // verre reuzen, bijna opgelost in de nevel
        const giants = (seed, n, b, h0, h1, o) => { const r = H.rng(seed); for (let i = 0; i < n; i++) { const x = (i + .15 + r() * .7) / n * W | 0, h = h0 + r() * h1 | 0, cw = h * (.3 + r() * .22) | 0; if (o.skip?.(x)) continue; obj(() => shroom(x, b, h, cw, max(4, cw * .62 | 0), o), o.rim) } }
        giants(3, 13, 92, 34, 26, { cap: R('4fb096 5cbc9e 6cc6a4 80d0ac'), stem: R('7accaa 60bb9e 54b098'), gill: R('b0f0c4 80d8b0 5cb89c'), spot: R('94dcb4 80d0ac'), rim: C('#b8f0c4'), far: 1 })
        for (let y = 60; y < HH; y++) for (let x = 0; x < W; x++) if (P[y * W + x]) P[y * W + x] = fogAt(P[y * W + x], C('#8ed2aa'), (y - 58) / 26, x, y)
        giants(17, 11, 94, 36, 24, { cap: R('1f7c74 2a8c7e 3c9f88 58b494'), stem: R('5cb498 3a9684 2a8076'), gill: R('8ce8b8 58c4a0 2c8a7c'), spot: R('86d8ac 5cb898'), rim: C('#a0f0c0'), drip: 1, far: 1 })
        for (let y = 64; y < HH; y++) for (let x = 0; x < W; x++) if (P[y * W + x]) P[y * W + x] = fogAt(P[y * W + x], C('#5ab896'), (y - 66) / 34, x, y)
        D.far = toC(P); D.mist = [[mist({ y0: 48, y1: 88, seed: 13, col: C('#a8f0c8'), a: .55 }), 5]]
        P = lay()
        const h1 = x => 78 + sin(x * .024 + 2) * 3 + sin(x * .06) * 1.2 - 4 * Math.exp(-(((x - 180) / 46) ** 2))
        hill(h1, R('0f5050 176560 257f70 48a284'), { fog: C('#2c8a78'), fogY: 86, s: 14 })
        // dorp van paddenstoelhuisjes
        const r = H.rng(5), cap = [R('8a2f66 b84a78 e0708a ffa89a'), R('7a5a28 b08838 dcb850 f8e48a'), R('2f5a96 4682b8 6cb0d4 a8e0e4')], v = []
        for (let x = 134; x < 228; x += 9 + r() * 8) v.push(x | 0)
        v.forEach((x, i) => obj(() => { const b = round(h1(x)) + 2, h = 11 + (i % 3) * 4 + (i === 3 ? 9 : 0), cw = 6 + (i % 2) * 2 + (i === 3 ? 2 : 0); shroom(x, b, h, cw, 5, { cap: cap[i % 3], stem: R('dff0cc a4cdb0 6a9c90'), gill: R('fff0b8 e0b070 805848'), spot: R('fff8dc e8d8b8') }); win(x - 1, b - 5, 2, 2); rect(x - 2, b - 2, 0, 0, 0) }, C('#e8ffe0')))
        D.vil = { x: 178, y: 48 }; path([[182, 78, .5], [200, 82, 1], [152, 88, 2], [106, 93, 4]], R('72b494 4a9480'))
        const h2 = x => 87 + sin(x * .04 + 1) * 2 + sin(x * .013) * 1.5
        hill(h2, R('07343c 0b464a 125c56 23806a'), { s: 24 })
        const st = R('b8e4c0 6aa898 35706e'), gl = R('d8ffd8 6cf0c0 1d6a68'), K = [R('4a1a52 7a2c6c b04884 e88098'), R('123f6a 1f6490 3a94b4 80d4d0'), R('5a3a1c 8f6428 cc9a40 f4d878')]
        const big = (x, h, cw, ch, k, b = 93) => obj(() => shroom(x, b, h, cw, ch, { cap: K[k], stem: st, gill: k === 2 ? R('fffad0 ffc860 7a5430') : k === 0 ? R('ffd8f4 f078d0 6a2a68') : gl, spot: k === 0 ? R('ffdce0 e8a0b8') : k === 1 ? R('d4fff0 90d8e0') : R('fffbe0 f4d8a0'), drip: 1 }), C('#c8ffe0'))
        big(300, 46, 19, 12, 1); big(330, 30, 12, 8, 0); big(405, 72, 36, 21, 0); big(368, 38, 15, 10, 2); big(447, 40, 17, 10, 1); big(470, 22, 9, 6, 0)
        big(545, 60, 28, 16, 1); big(586, 38, 17, 10, 0); big(618, 70, 30, 19, 2); big(514, 28, 12, 7, 2); big(112, 26, 11, 7, 0); big(255, 24, 10, 6, 2)
        for (const [x, h, w] of [[276, 9, 4], [284, 6, 3], [348, 8, 4], [386, 7, 3], [428, 9, 4], [492, 8, 4], [499, 12, 5], [566, 8, 4], [600, 9, 4], [240, 7, 3], [100, 9, 4]]) big(x, h, w, 3, x % 3)
      },
      fly: ['bird', '#0a3a40']
    },
    frost: {
      dim: 0.8, moon: { x: 566, y: 20, r: 11 }, stone: R('d4e6f4 98b4d0 6a86ae 465e8a 25365e'), roof: R('f4fbff c0d8ee 7f9cc4'), inner: R('050a1c 0a142e 122448 1f4270 4a90b0'), inner0: '#050a1c', rim: C('#f0faff'), hat: ['#3f72b8', '#28508c', '#f2f8ff'], bone: ['#f4f8ff', '#a0b8d4'], eye: '#7de8ff', snowSign: 1,
      grass: R('4a6aa0 7a9cc8 a8c8e6 d4e8f8 ffffff'), dens: .16, gh: 5, fl: .16, flower: [[C('#e0405a'), C('#ff8090')], [C('#ffffff'), C('#a8d8ff'), C('#5a8ac0')]], earth: '#16203c', earthD: '#0d1428', fr: 5, flag: R('5aa8e8 3478bc 214e88 ffffff'),
      town: { wall: R('a87860 74504c 4a3444'), roof: R('5a6a98 3e4a78 2a325a') }, snowT: R('ffffff b8d2ee 86a4cc'), townRim: C('#e8f6ff'), light: [.75, .9, 1],
      build() {
        sky({ ramp: R('050a24 081236 0d1f4a 143260 1e4c78 306c90 5492a8 8cbcc4 cce4dc'), horizon: 80, pow: 1.4, halo: 1.6, haloR: 80, stars: 230 })
        drawMoon({ ramp: R('86a8c8 a8c8dc cce4ec ecf8f8'), craters: 9, seed: 9 }, .08)
        D.sky = toC(P); D.aurora = aurora(); D.clouds = [[clouds({ seed: 31, n: 4, y0: 50, y1: 62, w: 120, h: 5, ramp: R('2a5a80 3f7894 6a9eb0 9cc6cc'), rim: C('#f0fff8') }), 2]]
        P = lay()
        const S = R('d8f0ec a8ccdc 5c86b0'), fog = C('#9cc8cc')
        mount({ peaks: [[30, 40, 1.3, 1.2], [92, 48, 1.4, 1.4], [160, 34, 1.2, 1.4], [240, 44, 1.3, 1.3], [312, 28, 1.2, 1.2], [372, 40, 1.3, 1.3], [452, 24, 1.2, 1.3], [520, 40, 1.2, 1.3], [598, 34, 1.2, 1.4]], cols: R('80acc0 6090b0 4c7aa0 3f6a94 386090'), side: 1, snow: S, snowD: 24, fog, fogY: 58, fogH: 28 })
        mount({ peaks: [[0, 50, 1.3, 1.4], [118, 58, 1.5, 1.4], [204, 56, 1.5, 1.4], [272, 46, 1.3, 1.4], [350, 56, 1.4, 1.4], [412, 48, 1.3, 1.5], [490, 54, 1.4, 1.4], [560, 46, 1.4, 1.3], [636, 50, 1.4, 1.4]], cols: R('5c88b0 426c9c 34588a 28487a 213e6e'), side: 1, snow: R('f8ffff b4d0e8 6088ba'), snowD: 20, fog: C('#7eaac4'), fogY: 68, fogH: 26 })
        D.far = toC(P); D.mist = [[mist({ y0: 62, y1: 86, seed: 23, col: C('#dcf4f8'), a: .5 }), 7]]
        P = lay()
        const h0 = x => 75 + sin(x * .017 + 4) * 3 + sin(x * .05) * 1.4
        hill(h0, R('4f7eac 6a9ac2 90bada b8dcec'), { s: 40 })
        forest({ seed: 15, gap: 4, h0: 9, h1: 8, base: h0, cols: R('4a7a9c 2f5c84 234a72'), snow: R('cce8f0 90bcd4 5c8cb4'), skip: x => x > 116 && x < 240 })
        const h1 = x => 80 + sin(x * .023 + 1) * 3 - 4 * Math.exp(-(((x - 178) / 50) ** 2))
        hill(h1, R('6e94c4 98bade c4dcf2 f0f9ff'), { s: 34 })
        D.vil = village(this, h1, 33); path([[180, 78, .5], [200, 82, 1], [152, 88, 2], [106, 93, 4]], R('86a8d2 7090be'))
        forest({ seed: 25, gap: 8, h0: 14, h1: 12, base: h1, cols: R('2f6078 1d4460 14304c'), snow: R('f4fcff b0d0ea 6c94c4'), skip: x => x > 100 && x < 246 || x > 392 && x < 470 })
        // bevroren meer met spiegeling
        const h2 = x => 88 + sin(x * .035 + 2) * 1.6; hill(h2, R('7ea2d0 a8c6e6 d4e8f8 ffffff'), { s: 44 })
        for (let y = 85; y < 91; y++) for (let x = 398; x < 466; x++) { const q = ((x - 432) / 34) ** 2 + ((y - 87.5) / 3) ** 2; if (q < 1) px(x, y, q > .72 ? C('#ffffff') : pick(R('1c3c70 28588c 3c86a4 6cc8b4'), n2(x * .07, y * 1.6, 4) * 3.4 - .7, x, y)) }
        const pc = R('2a5a70 183c56 0e2440'), sn = R('ffffff c0daf0 7a9ecc')
        for (const [x, h] of [[262, 58], [282, 40], [340, 34], [362, 50], [478, 36], [500, 62], [522, 44], [590, 52], [612, 72], [634, 48], [112, 34], [244, 30]]) obj(() => pine(x, 92, h, pc, sn, moon.x > x ? 1 : -1))
        // sneeuwpop met hoed
        obj(() => { const c = R('ffffff d0e4f6 94b4da'); for (const [cy, r] of [[88, 5], [80, 3.6], [74.5, 2.7]]) for (let y = -r; y <= r; y++) for (let x = -r; x <= r; x++) if (x * x + y * y <= r * r) px(312 + x, cy + y, x > r * .2 ? c[0] : x > -r * .4 ? c[1] : c[2]); rect(308, 71, 9, 1, C('#1c2444')); rect(310, 66, 5, 5, C('#2c3868')); rect(310, 69, 5, 1, C('#e0405a')); px(312, 74, C('#1c2444')); px(314, 74, C('#1c2444')); rect(313, 75, 4, 1, C('#ff9a40')); rect(309, 78, 7, 1, C('#e0405a')); rect(309, 79, 2, 4, C('#b02c4c')); for (let i = 0; i < 5; i++) { px(317 + i, 80 - i, C('#5a4048')); px(307 - i, 80 - (i >> 1), C('#5a4048')) } })
        const ir = R('b0c8e4 2c3c64 1a2444'); obj(() => lamp(296, 92, ir)); obj(() => lamp(486, 92, ir)); obj(() => lamp(576, 92, ir))
        const ic = R('f4ffff 9ce4f8 4c9cd0'); for (const [x, h, w, t] of [[380, 13, 5, -.2], [386, 19, 6, .05], [392, 11, 4, .3], [546, 12, 5, -.15], [552, 17, 5, .12]]) obj(() => crystal(x, 92, h, w, t, ic, .3))
      },
      fly: ['bird', '#1c3a60']
    },
    forge: {
      dim: 0.95, moon: { x: 226, y: 22, r: 14 }, stone: R('b08078 80545a 5c3a48 3e2438 210f22'), roof: R('7a3a40 4e2234 30142a'), inner: R('12040c 240810 4a1014 9a2c14 ff8a2c'), inner0: '#12040c', rim: C('#ff9a58'), hat: ['#4a3444', '#2e1e30', '#ff7a30'], bone: ['#f0d0b8', '#a87870'], eye: '#ffd23c',
      grass: R('241222 38202e 54323a 7a4c4a a87460'), dens: .34, gh: 5, fl: .2, flowerGlow: true, flower: [[C('#fff0a0'), C('#ff8a30')], [C('#ffb040'), C('#e8481c'), C('#6a2020')]], earth: '#1c0c18', earthD: '#110610', flag: R('ff8a30 d0481c 7e2418 2a1018'),
      town: { wall: R('8a5450 5c3440 38202e'), roof: R('5a3038 3e1f2e 281422') }, townRim: C('#ff9c60'), light: [1, .5, .25],
      build() {
        const VX = 440
        const m = moon; moon = { x: VX, y: 30, r: 0 }; sky({ ramp: R('16071a 280a1e 440e20 681620 902420 bb3c20 e06026 f68e36 ffc05c'), horizon: 78, pow: 1.1, halo: 3, haloR: 150, stars: 60, starCol: '#ffc890' }); moon = m
        drawMoon({ ramp: R('7a1c20 a83426 d0582e ee8844 ffb868'), craters: 8, seed: 12 }, .3)
        moon = { x: VX, y: 30, r: 0 }
        D.sky = toC(P); D.clouds = [[clouds({ seed: 41, n: 7, y0: 10, y1: 30, w: 120, h: 9, ramp: R('260c1e 3a1222 561a24 82281f'), rim: C('#f0702c') }), 2], [clouds({ seed: 48, n: 4, y0: 44, y1: 58, w: 120, h: 5, ramp: R('561a24 7c2822 ac4022 d8602a'), rim: C('#ffb050') }), 3.6]]
        P = lay()
        mount({ peaks: [[24, 44, 1.2, 1.1], [92, 52, 1.2, 1.4], [170, 44, 1.1, 1.2], [252, 48, 1.3, 1.1], [318, 54, 1.2, 1.2], [560, 46, 1.2, 1.1], [622, 40, 1.1, 1.2]], cols: R('dc5e30 b84628 963426 7a2a26 702626'), side: 1, fog: C('#e87434'), fogY: 58, fogH: 26 })
        // vulkaan
        const lava = [], top = 27, hw = y => 11 + (y - top) * .62 + ((y - top) / 9) ** 2, vc = R('a44430 742c2c 522028 381624 240e1e')
        for (let y = top; y < HH; y++) { const w = hw(y) + (n1(y * .6, 3) - .5) * 3; for (let x = floor(VX - w); x <= VX + w; x++) {
          const u = (x - VX) / w, rim = y < top + 3 + n1(x * .5, 6) * 3 - 3 * (1 - u * u); if (rim && y < top + 4 * (1 - u * u) + n1(x * .5, 6) * 2) continue
          const nn = n2(u * 9, y * .07 + abs(u) * 2, 61) * .7 + n2(u * 24, y * .2, 62) * .3; let v = 4.2 - nn * 3 - (1 - abs(u + .15)) * .8 - (y - top) * .012; px(x, y, fogAt(pick(vc, 4 - v + 1, x, y, .5), C('#c04c28'), (y - 72) / 34, x, y))
        } }
        const st = (x, y, w, n, s, d) => { let cx = x; for (let i = 0; i < n; i++) { cx += (n1((y + i) * .35, s) - .5) * 1.9 + d; const ww = w * (.7 + n1(i * .3, s + 1) * .6) * (1 - i / n * .3); for (let k = -ww; k <= ww; k += .5) { const X = floor(cx + k); lava.push([X, y + i, abs(k) / ww, i + s * 5]) } if (w > 1 && hs(i, s) > .88 && i > 6) st(cx, y + i, w * .55, (n - i) * .7 | 0, s + i, d + (hs(s, i) > .5 ? .55 : -.55)) } }
        for (let x = -9; x <= 9; x++) for (let j = 0; j < 3; j++) lava.push([VX + x, top + 3 + j + (1 - (x / 10) ** 2) * 1.5 | 0, .4, x * .8])
        st(VX - 2, top + 4, 2.2, 62, 3, -.12); st(VX + 6, top + 4, 1.4, 58, 7, .38); st(VX - 8, top + 5, 1, 44, 12, -.5)
        D.far = toC(P); D.mist = [[mist({ y0: 58, y1: 86, seed: 43, col: C('#ff9a50'), a: .42 }), 6]]
        const farE = E; P = lay()
        const h0 = x => 75 + sin(x * .02 + 1) * 3 + (n1(x * .13, 8) - .5) * 5
        hill(h0, R('58202a 742c2c 983c2c c4582e'), { s: 50, fog: C('#a83e28'), fogY: 84 })
        const h1 = x => 79 + sin(x * .023) * 3 + (n1(x * .09, 9) - .5) * 3 - 4 * Math.exp(-(((x - 180) / 48) ** 2))
        hill(h1, R('38161f 4c1f28 662c30 8e4034'), { s: 51 })
        D.vil = village(this, h1, 45); path([[180, 78, .5], [200, 82, 1], [152, 88, 2], [106, 93, 4]], R('8e4a40 6c3436'))
        // smeltovens met schoorstenen
        const cl = { wall: R('8a4a42 5c2e36 40202c 281222'), roof: R('6e3436 44202c 2a1422') }
        obj(() => { tower(548, 88, 11, 42, cl, { win: [[4, 8], [6, 20], [3, 30, 2, 2]] }); tower(530, 88, 9, 28, cl, { win: [[3, 7], [5, 17]] }); tower(562, 88, 20, 20, cl, { win: [[4, 5, 3, 2], [12, 5, 3, 2]] }); for (let y = 0; y < 8; y++) { const w = y < 3 ? 2 + y : 5; for (let x = -w; x <= w; x++) glow(572 + x, 80 + y, LIT[y < 3 ? 2 : y < 6 ? 1 : 0], .7) } }, C('#ff9a58'))
        D.stacks = [[553, 40], [534, 54]]
        const h2 = x => 87 + sin(x * .035) * 1.8 + (n1(x * .2, 14) - .5) * 2; hill(h2, R('1e0e1c 2c1624 42222c 643436'), { s: 52 })
        // lavarivier op de voorgrond
        for (let x = 262; x < 470; x++) { const cy = 88.5 + sin(x * .05) * 1.2, w = 1.6 * sin((x - 262) / 208 * Math.PI) + .3; for (let y = floor(cy - w - 1); y <= cy + w + 1; y++) { const d = abs(y - cy) / (w + .01); if (d > 1) px(x, y, C('#1a0a18')); else lava.push([x, y, d, x * .35, 1]) } }
        const tr = R('6a3a40 3c2030 1e0e1c'), rim = C('#ff8a4c'); deadTree(272, 92, 46, tr, rim, 31); deadTree(612, 92, 60, tr, rim, 44); deadTree(352, 92, 30, tr, rim, 37); deadTree(112, 91, 34, tr, rim, 8); deadTree(506, 92, 38, tr, rim, 52)
        // basaltzuilen
        for (const [x0, n] of [[312, 6], [398, 5], [482, 4], [586, 5], [240, 4]]) obj(() => { for (let i = 0; i < n; i++) { const h = 5 + hs(i, x0) * 13 | 0, x = x0 + i * 4; rect(x, 92 - h, 4, h + 1, C('#4a2832')); rect(x + (VX > x ? 3 : 0), 92 - h, 1, h, C('#7a4040')); rect(x + (VX > x ? 0 : 3), 92 - h, 1, h, C('#28121f')); rect(x, 92 - h, 4, 1, C('#a05a4c')) } }, rim)
        // aambeeld met zwaard
        obj(() => { const a = R('a08088 645060 3c2c40'); rect(376, 85, 14, 3, a[1]); rect(374, 85, 16, 1, a[0]); rect(380, 88, 6, 2, a[2]); rect(377, 90, 12, 3, a[1]); rect(377, 90, 12, 1, a[0]); rect(371, 83, 5, 1, a[0]); rect(372, 84, 4, 1, a[1]); rect(380, 82, 9, 2, C('#ffb040')); rect(380, 82, 4, 2, C('#ffe8a0')); rect(389, 82, 4, 2, a[2]) }, rim)
        // lava in 8 fasen
        const bm = P; D.lava = Array.from({ length: 8 }, (_, f) => sprite(W, HH, () => { const lc = R('fff0a0 ffc040 ff8020 e04414 9c2414'); for (const [x, y, d, s, near] of lava) { if (x < 0 || x >= W || y >= HH || (!near && bm[y * W + x])) continue; const n = sin(s * .55 - f / 8 * TAU) * .5 + n2(x * .4, y * .3, 9) * 1.4; glow(x, y, lc[max(0, min(4, floor(d * 2.6 + n * 1.1)))], .6) } }))
        moon = m
      },
      fly: ['bird', '#1c0a18']
    },
    moon: {
      dim: 0.86, moon: { x: 404, y: 50, r: 60 }, stone: R('d0c8f0 9c94d0 6e68ac 4a4686 282654'), roof: R('7ad0e0 4890c0 305a94'), inner: R('060618 0c0c2a 181848 303078 6a70d0'), inner0: '#060618', rim: C('#fff4ff'), hat: ['#6a5ac8', '#44389a', '#ffe07a'], bone: ['#fbf4ff', '#a8a0d0'], eye: '#a0f0ff',
      grass: R('26265c 3a3f86 5660b0 7c90d4 b8d0f8'), dens: .6, gh: 6, fl: .16, flowerGlow: true, flower: [[C('#ffffff'), C('#9ae8ff')], [C('#fff2b0'), C('#ffd060'), C('#8a70c0')], [C('#ffd8ff'), C('#c890ff')]], earth: '#15143a', earthD: '#0c0b26', flag: R('8a7cf0 5e50c0 3c3488 ffe07a'),
      town: { wall: R('b0a8e0 746cb0 46427e'), roof: R('60b0d0 3c78ac 284c80') }, townRim: C('#fff0ff'), light: [.85, .85, 1],
      build() {
        sky({ ramp: R('04041a 080926 0f1038 1a184e 2a2268 403086 5e44a2 8662ba b68cd0'), horizon: 92, pow: 1.3, halo: 2.6, haloR: 135, stars: 420, milky: 1.1 })
        drawMoon({ ramp: R('5c56a0 7a72b8 9a90cc bab0de d8cef0 f0e8fa'), craters: 40, seed: 15 }, .03)
        D.sky = toC(P); D.clouds = [[clouds({ seed: 63, n: 5, y0: 56, y1: 72, w: 130, h: 5, ramp: R('3a3080 50449c 7462b8 a48cd4'), rim: C('#ffffff') }), 2.4]]
        P = lay()
        const fog = C('#8c74c4'), spires = (seed, n, h0, h1, cols, fy) => { const r = H.rng(seed), ps = []; for (let i = 0; i < n; i++) ps.push([(i + r() * .9) / n * W | 0, 92 - h0 - r() ** 2 * h1 | 0, .22 + r() * .4, .22 + r() * .4]); mount({ peaks: ps, cols, side: 1, fog, fogY: fy, fogH: 26 }) }
        spires(6, 34, 18, 30, R('8c7cc8 7264b8 5e50a6 4e4296 463a8c'), 60); spires(26, 26, 11, 20, R('7468ba 584ea2 463e8e 38327c 302a70'), 72)
        D.far = toC(P); D.mist = [[mist({ y0: 62, y1: 88, seed: 63, col: C('#c8b0f0'), a: .5 }), 3]]
        P = lay()
        const h1 = x => 80 + sin(x * .021 + 1) * 3 - 4 * Math.exp(-(((x - 180) / 48) ** 2))
        hill(h1, R('38388a 5050a4 7474c4 a8a4e4'), { s: 60 })
        // kraters
        for (const [x, w] of [[262, 10], [318, 14], [470, 12], [560, 16], [380, 8]]) { const y0 = round(h1(x)) + 3; for (let y = -2; y <= 2; y++) for (let i = -w; i <= w; i++) { const q = (i / w) ** 2 + (y / 2.4) ** 2; if (q < 1) px(x + i, y0 + y, q > .6 ? C(y < 0 ? '#2c2c74' : '#c4c0f0') : C('#3c3c8c')) } }
        D.vil = village(this, h1, 65); path([[180, 78, .5], [200, 82, 1], [152, 88, 2], [106, 93, 4]], R('8c88d0 6a68b4'))
        // sterrenwacht
        obj(() => { const c = R('e0dcfa 9c94d0 645ca4 423c80'), x0 = 584, b = 86; tower(x0 - 13, b, 26, 14, { wall: c, roof: c }, { win: [[4, 5, 2, 3], [12, 5, 2, 3], [20, 5, 2, 3]] }); for (let j = 0; j < 13; j++) { const w = sqrt(1 - ((12 - j) / 13) ** 2) * 14; for (let i = -floor(w); i <= w; i++) px(x0 + i, b - 29 + j, i < -w * .4 ? C('#80e0ec') : i < w * .2 ? C('#4aa0cc') : i < w * .7 ? C('#3470a8') : C('#264c80')) } rect(x0 - 5, b - 29, 4, 13, C('#161640')); for (let i = 0; i < 17; i++) { rect(x0 - 3 - i, b - 24 - i * .62, 2, 4, i % 6 === 5 ? C('#ffe08a') : C('#c8c0f0')); px(x0 - 2 - i, b - 21 - i * .62 | 0, C('#645ca4')) } glow(x0 - 20, b - 34, C('#c0ffff'), .8); glow(x0 - 20, b - 33, C('#c0ffff'), .8) }, C('#ffffff'))
        const h2 = x => 88 + sin(x * .03 + 2) * 1.7; hill(h2, R('24245e 32337a 484a9a 7074c4'), { s: 64 })
        // zilverbomen en kristallen
        const tr = R('d8d4fa 8c88c8 4a4888'), leaf = (x, b, h, s) => obj(() => { deadTree(x, b, h, tr, C('#ffffff'), s); const r = H.rng(s); const lc = R('f0fcff 9ce0f8 6a9ce8 5a64c8'), t = P.slice(); for (let y = 0; y < b - h * .3; y++) for (let q = max(1, x - h); q < min(W - 1, x + h); q++) if (t[y * W + q] && y > b - h * 1.3 && y < b - h * .42 && r() < .34) { const c = lc[floor(r() * 4)], dx = r() * 3 - 1, dy = r() * 3 - 1; px(q + dx, y + dy, c); px(q + dx + 1, y + dy, c); if (r() < .06) glow(q + dx, y + dy, C('#ffffff'), .7) } })
        leaf(256, 92, 48, 72); leaf(622, 92, 52, 5); leaf(112, 91, 32, 8); leaf(500, 92, 36, 14)
        const kc = [R('e8ffff 80e0f8 3c8cd0'), R('ffe8ff d490f8 7c50c0')]; for (const [x, h, w, t, k] of [[292, 12, 5, -.25, 0], [298, 21, 6, .02, 0], [305, 13, 5, .28, 0], [352, 10, 4, -.2, 1], [357, 16, 5, .1, 1], [436, 11, 5, -.3, 0], [443, 24, 7, -.04, 0], [451, 14, 5, .25, 0], [534, 15, 5, -.12, 1], [540, 10, 4, .22, 1]]) obj(() => crystal(x, 92, h, w, t, kc[k], .42))
        // zwevende eilanden
        const isl = (w, h, seed, top) => sprite(w + 8, h + 60, () => {
          const cx = (w + 8) / 2, by = 46, r = R('a49cdc 746cb8 504a94 343072 222054'), g = R('4a62b0 6c90d0 a4d0f0 e4fcff')
          obj(() => { for (let x = 0; x < w; x++) { const u = (x - w / 2) / (w / 2), d = (1 - abs(u) ** 1.6) * h * (.55 + n1(x * .28, seed) * .6) + 2; for (let y = 0; y < d; y++) { const nn = n2(x * .3, y * .13, seed + 2); px(4 + x, by + y, pick(r, 1 + u * -1.1 * 1 + nn * 2.4 + y / h * 1.2 - .6, x, y, .5)) } const gd = 2 + hs(x, seed) * 3; for (let y = -1; y < gd && y < d; y++) px(4 + x, by + y, g[y < 0 ? 3 : y < 1 ? 2 : y < 2 ? 1 : 0]) } }, C('#f0ecff'), 1)
          const om = moon; moon = { x: 999, y: 20, r: 0 }; top(cx | 0, by); moon = om
        })
        const T = this.town, rr = H.rng(3)
        D.isl = [
          { s: isl(66, 24, 3, (c, b) => { obj(() => { tower(c - 5, b, 11, 17, { wall: R('d8d0f8 9c94d0 645ca4 423c80'), roof: R('70d0e8 4490c0 2c5c94') }, { roof: 10, win: [[4, 3, 2, 3], [6, 10, 2, 3]] }); house(c - 23, b, 11, 5, T, null, rr); house(c + 10, b, 10, 5, T, null, rr) }, C('#ffffff')) }), x: 268, y: 37, a: 2, p: 0, fall: [16, 32] },
          { s: isl(38, 15, 8, (c, b) => { pine(c - 8, b, 17, R('9cdcf0 5c9cd0 3c68a8'), null, 1); pine(c + 2, b, 22, R('9cdcf0 5c9cd0 3c68a8'), null, 1); pine(c + 11, b, 12, R('9cdcf0 5c9cd0 3c68a8'), null, 1) }), x: 344, y: 47, a: 1.5, p: 2 },
          { s: isl(52, 19, 14, (c, b) => { obj(() => { for (let i = 0; i < 4; i++) { rect(c - 15 + i * 9, b - 14 + (i === 2 ? 5 : 0), 3, 14 - (i === 2 ? 5 : 0), C('#c0b8ec')); rect(c - 15 + i * 9, b - 14 + (i === 2 ? 5 : 0), 1, 14 - (i === 2 ? 5 : 0), C('#7870b8')) } rect(c - 17, b - 16, 16, 3, C('#d8d0f8')); rect(c - 17, b - 14, 16, 1, C('#7870b8')) }, C('#ffffff')); crystal(c + 2, b, 11, 5, 0, R('e8ffff 80e0f8 3c8cd0'), .6) }), x: 494, y: 24, a: 2.2, p: 4, fall: [38, 34] },
          { s: isl(26, 12, 22, (c, b) => { house(c - 6, b, 11, 5, T, null, rr) }), x: 566, y: 38, a: 1.4, p: 1 },
          { s: isl(18, 9, 31, (c, b) => { pine(c, b, 12, R('9cdcf0 5c9cd0 3c68a8'), null, 1) }), x: 132, y: 36, a: 1.6, p: 3 },
          { s: isl(13, 7, 37, () => {}), x: 440, y: 52, a: 1.2, p: 5 }]
      },
      fly: ['bird', '#2c2866']
    }
  }
  for (const k of ['frost']) BI[k].deco = () => { const s = R('ffffff c8e0f4 8cb0dc'); for (let x = 21; x < 84; x++) { const a = abs(x - 52.5); if (a > 14 && a < 18) continue; const y = a < 27 ? 58 - sqrt(max(0, 28 * 28 - a * a)) : 43, d = 2 + hs(x, 2) * 2.5; if (a > 7) for (let j = -1; j < d; j++) px(x, max(28, y) + j, j < 1 ? s[0] : j < 2 ? s[1] : s[2]) } for (let x = 38; x < 67; x += 3) { const a = x - 52.5, y = 58 - sqrt(17 * 17 - min(288, a * a)), l = 2 + hs(x, 8) * 6; for (let j = 0; j < l; j++) px(x, y + j, j < l * .6 ? C('#a8e0f8') : C('#e8ffff')) } rect(48, 23, 8, 2, s[0]) }
  const moss = (cols, drip) => () => { for (let x = 21; x < 84; x++) { const a = abs(x - 52.5); if (n1(x * .2, 6) < .42 || a < 8) continue; const y = a < 27 ? 58 - sqrt(max(0, 28 * 28 - a * a)) : 43; const d = 1 + hs(x, 3) ** 2 * drip; for (let j = 0; j < d; j++) if (y > 25) px(x, (a > 14 && a < 27 ? max(y, 40) : y) + j, cols[j < 1 ? 0 : j < 3 ? 1 : 2]) } }
  BI.crypt.deco = moss(R('7a8a7c 54687a 3a4a68'), 11); BI.moon.deco = moss(R('c8f0ff 7cb0e8 5070c0'), 9)
  BI.fungal.deco = () => { moss(R('8ce08c 3f9c74 1f6c5c'), 15)(); const o = { cap: R('8a2f66 c0507c f08c94 ffc0a8'), stem: R('dff0cc a4cdb0 6a9c90'), gill: R('eaffd8 70f0c0 206c60'), spot: R('fff8dc e8d8b8') }; shroom(25, 45, 9, 5, 4, o); shroom(80, 45, 12, 6, 4, o); shroom(20, 93, 12, 6, 4, o); shroom(86, 93, 15, 7, 5, o) }
  BI.forge.deco = () => { for (let i = 0; i < 2; i++) for (let y = 48; y < 92; y++) { const x = [31, 77][i] + (n1(y * .4, i) - .5) * 9; if (n1(y * .25, i + 4) > .45) glow(x, y, C(hs(y, i) > .5 ? '#ffa03c' : '#e0501c'), .6) } }
  const smokeSprites = (cols) => [3, 5, 7, 9, 11].map((r, n) => sprite(r * 2 + 4, r * 2 + 4, () => { const c = r + 2, bs = [[0, 0, r * .8], [-r * .45, r * .25, r * .55], [r * .45, r * .2, r * .55], [r * .1, -r * .4, r * .55]]; for (let y = 0; y < c * 2; y++) for (let x = 0; x < c * 2; x++) { let bz = 0, v = 0; for (const [a, b, q] of bs) { const dx = (x - c - a) / q, dy = (y - c - b) / q, z = 1 - dx * dx - dy * dy; if (z > bz) { bz = z; v = dy * .8 - dx * .1 } } if (bz > 0 && bay(x, y) > n * .05 - .08) px(x, y, pick(cols, 1.4 + v * 1.6, x, y, .6)) } }).c)
  // ---------- buitenkant ----------
  let ready = '', parts = []
  const bake = name => {
    const b = BI[name]; D = { b, name }; moon = b.moon; DIM = b.dim; PW = W; PH = HH; bb = null; P = lay(); E = lay()
    b.build(); moon = b.moon
    ground(b); gate(b)
    // wat er na de boog nog over de voet hangt
    D.near = toC(P); DIM = 1; D.emi = toC(E); DIM = b.dim
    D.grass = grassFrames(b); D.flame = flameSprites(R(name === 'fungal' ? 'd8ffb0 60f0a0 20b880 14806c' : name === 'frost' ? 'd0f8ff 58c4ff 2484e8 1c50b4' : name === 'moon' ? 'f0d8ff b484ff 7a50f0 4a34b8' : 'fff6c0 ffd050 ff8c28 d8401c')); D.flag = flagSprites(b.flag); D.sign = signSprite(b)
    D.beast = beast(b.fly[0] === 'bat' ? BAT : BIRD, b.fly[1])
    D.smoke = smokeSprites(name === 'forge' ? R('220c18 38121e 5c1e22 9a3c26') : name === 'frost' ? R('5c86ac 7ea6c4 a4c8d8 c8e4e8') : name === 'moon' ? R('4a409a 6256b0 8070c4 a494dc') : name === 'fungal' ? R('2c7c74 3c9484 5cb498 88d0ac') : R('5c3a80 744a90 9860a0 bc78a4'))
    const r = H.rng(99); D.tw = Array.from({ length: name === 'moon' ? 46 : 30 }, () => ({ x: r() * W | 0, y: r() ** 1.4 * 50 | 0, s: .8 + r() * 2.4, p: r() * TAU, big: r() < .3 })).filter(s => hypot(s.x - moon.x, s.y - moon.y) > moon.r + 5)
    const np = { crypt: 16, fungal: 44, frost: 110, forge: 80, moon: 34 }[name]; D.p = Array.from({ length: np }, () => ({ x: r() * W, y: r(), s: r(), p: r() * TAU, z: r() }))
    if (name === 'crypt') D.trail = sprite(180, 40, () => { // nacht 1: het vluchtspoor uit het dorp, met de kleur van Gloop
      const c = R('c8ffc0 6cf0a8 2cc088 14806a'); for (let x = 0; x < 172; x++) { const w = 2.4 + n1(x * .17, 3) * 2.8 + (x < 40 ? 1.2 : 0); if (n1(x * .11, 9) < .26) continue; for (let j = 0; j < w; j++) (j < 1 ? glow : px)(x, 10 + j, c[j < 1 ? (hs(x, 1) > .8 ? 0 : 1) : j > w - 1.2 ? 3 : 2], .5) }
      for (const [x, y, q] of [[34, 9, 4], [69, 9, 5], [104, 9, 4], [138, 9, 4], [166, 9, 3]]) for (let j = -q; j <= 1; j++) for (let i = -q * 1.6; i <= q * 1.6; i++) if ((i / 1.6) ** 2 + j * j <= q * q) px(x + i, y + j + 1, c[j < -q * .5 ? 0 : i < 0 ? 1 : 2])
      for (const [x, l] of [[1, 24], [5, 15], [11, 8], [15, 19], [21, 10]]) { for (let j = 0; j < l; j++) px(x, 12 + j, c[j < 3 ? 1 : 2]); rect(x - 1, 12 + l, 3, 2, c[1]); px(x - 1, 12 + l, c[0]) }
    })
    D.straal = name === 'forge' ? { x: 440, y: 30 } : { x: b.moon.x, y: b.moon.y }; ready = name; P = E = null; DIM = 1
  }
  const TC = { fungal: [.45, 1, .7], frost: [.45, .8, 1], moon: [.75, .6, 1] }
  const mod = (a, n) => ((a % n) + n) % n
  const particles = (c, e, t) => {
    const n = D.name
    if (n === 'frost') { for (const p of D.p) { const sp = 7 + p.z * 13, y = mod(p.y * 100 + t * sp, 100), x = mod(p.x + sin(t * .7 + p.p) * 5 + t * (4 + p.z * 8), W); c.fillStyle = p.z > .7 ? '#ffffff' : p.z > .35 ? '#c8e0f4' : '#8cb4d8'; const s = p.z > .96 ? 2 : 1; if (y < 92) c.fillRect(x | 0, y | 0, s, s) } return }
    if (n === 'forge') { for (const p of D.p) {
      if (p.s < .5) { const y = mod(p.y * 96 + t * (4 + p.z * 6), 96), x = mod(p.x + sin(t * .5 + p.p) * 8 - t * 5, W); c.fillStyle = p.z > .5 ? '#a07070' : '#5c3640'; c.fillRect(x | 0, y | 0, 1, 1) } else {
        const k = mod(p.y + t * (.09 + p.z * .16), 1), src = p.s > .72, x = (src ? 440 + (p.x / W - .5) * (14 + k * 110) : p.x) + sin(t * 1.6 + p.p) * 4 * k, y = src ? 30 - sin(k * 2.4) * 30 + k * k * 34 : 92 - k * 60; if (k > .85) continue; const col = k < .3 ? '#ffe080' : k < .6 ? '#ff9030' : '#c8401c'; c.fillStyle = col; c.fillRect(x | 0, y | 0, 1, 1); e.fillStyle = col; e.fillRect(x | 0, y | 0, 1, 1) } } return }
    for (const p of D.p) { // glimwormen, sporen, stofjes
      const a = sin(t * (.8 + p.s) + p.p), x = mod(p.x + sin(t * .31 + p.p) * 14 + t * (p.z - .5) * 3, W) | 0, y = 40 + p.y * 48 + sin(t * .47 + p.p * 2) * 6 | 0; if (a < -.1) continue
      const col = n === 'fungal' ? (p.s > .5 ? '#d8ff90' : '#70ffd0') : n === 'crypt' ? '#ffd890' : p.s > .5 ? '#b8f4ff' : '#e8c8ff'
      c.fillStyle = col; c.fillRect(x, y, 1, 1); if (a > .4) { e.fillStyle = col; e.fillRect(x, y, 1, 1) }
      if (a > .8 && p.z > .6) { c.globalAlpha = .35; c.fillRect(x - 1, y, 3, 1); c.fillRect(x, y - 1, 1, 3); c.globalAlpha = 1 }
    }
  }
  const flock = (c, t) => { const T = 26, k = mod(t + 9, T) / T, n = floor((t + 9) / T), dir = n & 1 ? -1 : 1, y0 = 12 + H.hash(n) * 26, cnt = 3 + floor(H.hash(n + 9) * 5); if (k > .62) return; const X = dir > 0 ? -60 + k / .62 * 760 : 700 - k / .62 * 760; for (let i = 0; i < cnt; i++) { const f = D.beast[[0, 1, 2, 1][floor(t * (D.b.fly[0] === 'bat' ? 11 : 6) + i * 1.7) & 3]]; c.drawImage(f, X - dir * (i * 11 + H.hash(i + n) * 6) | 0, y0 + (i & 1 ? i * 3 : -i * 2) + sin(t * 2.2 + i * 1.3) * 3 | 0) } }
  const comet = (c, e, t) => { const T = D.name === 'moon' ? 1.7 : D.name === 'frost' ? 11 : 0; if (!T) return; for (let q = 0; q < (T < 3 ? 2 : 1); q++) { const tt = t + q * .9 + 3, n = floor(tt / T) + q * 50, k = mod(tt, T) / .75; if (k > 1) continue; const x0 = H.hash(n) * 600 + 60, y0 = H.hash(n + 3) * 22, x = x0 - k * 74, y = y0 + k * 30; for (let i = 0; i < 16; i++) { const X = x + i * 1.5 | 0, Y = y - i * .61 | 0; if (i / 16 > 1 - k * .6) break; const col = i < 2 ? '#ffffff' : i < 6 ? '#c0dcff' : i < 11 ? '#8094e0' : '#5058a8'; c.fillStyle = col; c.fillRect(X, Y, i < 2 ? 2 : 1, 1); if (i < 6) { e.fillStyle = col; e.fillRect(X, Y, 1, 1) } } } }
  const loop = (c, im, off) => { const x = floor(mod(off, W)); c.drawImage(im, x, 0); if (x) c.drawImage(im, x - W, 0) }
  const puff = (c, x, y, t, o) => { for (let i = 0; i < o.n; i++) { const k = mod(t * o.sp + i / o.n, 1), s = D.smoke[min(4, floor(o.s0 + k * o.s1))]; c.globalAlpha = k > .8 ? .3 : k > .6 ? .6 : o.a; c.drawImage(s, x + k * o.dx + sin(k * 7 + i * 2) * o.w * k - s.width / 2 | 0, y - k * o.dy - s.height / 2 | 0) } c.globalAlpha = 1 }
  H.sky = {
    init() { },
    setBiome(b) { if (!BI[b]) b = 'crypt'; if (!H.bakker) return bake(b); D = H.bakker.get('sky', b); D.b = BI[b]; ready = b },
    bake(b) { const o = D, r = ready; bake(b); const n = D; D = o; ready = r; return n },
    draw(c, e) {
      if (!ready) bake('crypt'); const t = H.t, d = D, n = d.name; c.globalAlpha = 1
      if (!H.dungeon) { c.fillStyle = d.b.earth; c.fillRect(0, HH, W, H.H - HH) }
      c.drawImage(d.sky, 0, 0); e.drawImage(d.emi, 0, 0)
      for (const s of d.tw) { const a = sin(t * s.s + s.p); if (a < 0) continue; c.fillStyle = a > .6 ? '#ffffff' : n === 'forge' ? '#ffb070' : '#b8b4e8'; c.fillRect(s.x, s.y, 1, 1); if (s.big && a > .75) { c.globalAlpha = .55; c.fillRect(s.x - 1, s.y, 3, 1); c.fillRect(s.x, s.y - 1, 1, 3); c.globalAlpha = 1 } }
      if (d.aurora) { const f = mod(t * 1.1, 12), i = floor(f), k = f - i, A = d.aurora[i], Bn = d.aurora[(i + 1) % 12]; c.globalAlpha = 1 - k * .5; c.drawImage(A, 0, 0); c.globalAlpha = k; c.drawImage(Bn, 0, 0); e.globalAlpha = .3; e.drawImage(k < .5 ? A : Bn, 0, 0); e.globalAlpha = c.globalAlpha = 1 }
      comet(c, e, t)
      if (n === 'forge') puff(c, 440, 27, t, { n: 18, sp: .035, s0: 1.4, s1: 4, dx: 95, dy: 34, w: 6, a: 1 })
      for (const [im, v] of d.clouds) loop(c, im, t * v)
      flock(c, t)
      c.drawImage(d.far, 0, 0)
      if (d.lava) { const L = d.lava[floor(t * 5) & 7]; c.drawImage(L.c, 0, 0); e.drawImage(L.e, 0, 0) }
      for (const [im, v] of d.mist) loop(c, im, t * v)
      if (d.isl) for (const o of d.isl) { const y = round(o.y + sin(t * .5 + o.p) * o.a) - 46; c.drawImage(o.s.c, o.x - o.s.w / 2 | 0, y); e.drawImage(o.s.e, o.x - o.s.w / 2 | 0, y); if (o.fall) { const X = (o.x - o.s.w / 2 | 0) + o.fall[0]; for (let i = 0; i < o.fall[1]; i++) { const k = i / o.fall[1]; if (k > .55 && (i + floor(t * 14)) % 4 < k * 4 - 1.6) continue; c.fillStyle = (i - floor(t * 18)) % 5 === 0 ? '#ffffff' : k < .5 ? '#a8e4ff' : '#8cb4f0'; c.fillRect(X + (k > .7 ? (i * 7 + floor(t * 9)) % 3 - 1 : 0), y + 47 + i, k < .5 ? 2 : 1, 1) } } }
      if (d.stacks) for (const [x, y] of d.stacks) puff(c, x, y, t, { n: 6, sp: .09, s0: 0, s1: 3, dx: 26, dy: 26, w: 3, a: .9 })
      else puff(c, d.vil.x + 14, d.vil.y + 18, t, { n: 6, sp: .07, s0: 0, s1: 1.4, dx: 13, dy: 20, w: 1.5, a: .6 })
      c.drawImage(d.near, 0, 0)
      if (d.lava) c.drawImage(d.lava[floor(t * 5) & 7].c, 250, 84, 230, 8, 250, 84, 230, 8)
      // dwaallichten op het kerkhof
      if (d.b.wisps) for (const [i, w] of d.b.wisps.entries()) { const a = sin(t * .6 + i * 1.9); if (a > 0) { const x = w[0] + sin(t * .9 + i) * 7 | 0, y = w[1] + sin(t * 1.3 + i * 2) * 3 | 0; c.fillStyle = e.fillStyle = '#5ce0c8'; c.fillRect(x - 1, y, 3, 2); c.fillRect(x, y - 2 - (t * 6 & 1), 1, 5); e.globalAlpha = a * .7; e.fillRect(x - 1, y, 3, 2); e.globalAlpha = 1; c.fillStyle = '#e8fff0'; c.fillRect(x, y, 1, 1) } }
      // poort: vlaggen, bord, fakkels
      const ff = d.flag[floor(t * 9) & 7].c, f2 = d.flag[floor(t * 9 + 3) & 7].c; c.drawImage(ff, 30, 14); c.drawImage(f2, 76, 14)
      c.drawImage(d.sign.c, 82 + round(sin(t * 1.4) * .7), 52)
      for (const [i, x] of [29, 75].entries()) { const F = d.flame[floor(t * 11 + i * 3) & 7]; c.drawImage(F.c, x - 4, 41); e.drawImage(F.e, x - 4, 41) }
      const g = d.grass[floor(mod(t * 7, 12))]; c.drawImage(g.c, 0, 70); if (d.b.flowerGlow) e.drawImage(g.e, 0, 70)
      const S = H.S; if (d.trail && S?.night === 1 && (S.phase === 'prep' || S.phase === 'night')) { c.drawImage(d.trail.c, 66, 80); e.drawImage(d.trail.e, 66, 80); if (H.hatart) for (const [id, x, y, q] of [['h_pirate', 118, 92, -.15], ['h_bard', 151, 92, .3], ['h_peasant', 186, 92, 0], ['h_tourist', 221, 91, .25]]) H.hatart.draw(c, id, x, y, { rot: q }) }
      particles(c, e, t)
      const fl = .9 + .1 * sin(t * 13) * sin(t * 7.3), tc = TC[n] || [1, .62, .28]
      H.env.moon = d.straal; H.light(30, 52, 60, tc, fl * .42); H.light(76, 52, 60, tc, fl * .42)
      const m = n === 'forge' ? { x: 440, y: 30 } : d.b.moon; H.light(m.x, m.y, 130, d.b.light, .14)
      H.light(180, 74, 50, [1, .75, .45], .2)
    },
    // rafelrand over de aarde; de schacht met balken (29..77) blijft vrij
    drawFront(c) { if (!D) return; c.drawImage(D.near, 0, 91, 29, 9, 0, 91, 29, 9); c.drawImage(D.near, 77, 91, W - 77, 9, 77, 91, W - 77, 9) }
  }
})()
