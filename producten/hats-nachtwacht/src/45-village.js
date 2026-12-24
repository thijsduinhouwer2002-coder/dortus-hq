'use strict'
// Klagendam in de nacht van het Hoedenfeest. Zijaanzicht, schuift mee met camX (0 .. W-640), vloer op y=300.
// props: x = MIDDEN, y = ONDERKANT, w en h = ruim vak eromheen. Namen (id) liggen vast. st.broken[id] geeft het kapotte beeld.
// spots: handige plekken voor de speelmaker. Achter de rand van de grot (x > caveLip) verdwijnt een figuur achter de rots (drawFront).
;(() => {
  const VW = 640, VH = 360, W = 2080, FL = 300
  const pr = (id, kind, x, y, w, h, o) => ({ id, kind, x, y, w, h, ...o })
  const props = [
    pr('fence1', 'fence', 306, FL, 72, 22),
    pr('house_harm', 'house', 420, FL, 128, 122, { cast: 'harm' }),
    pr('barrel1', 'barrel', 500, FL, 20, 25),
    pr('fence2', 'fence', 588, FL, 128, 22),
    pr('cabbage1', 'cabbage', 536, FL, 20, 14), pr('cabbage2', 'cabbage', 562, FL, 20, 14), pr('cabbage3', 'cabbage', 588, FL, 20, 14), pr('cabbage4', 'cabbage', 614, FL, 20, 14), pr('cabbage5', 'cabbage', 640, FL, 20, 14),
    pr('house_ben', 'house', 748, FL, 120, 140, { cast: 'ben' }),
    pr('house_truus', 'house', 1000, FL, 140, 138, { cast: 'truus' }),
    pr('house_mira', 'house', 1180, FL, 92, 160, { cast: 'mira' }),
    pr('house_pip', 'house', 1446, FL, 200, 206, { cast: 'pip' }),
    pr('house_bas', 'house', 1614, FL, 104, 200, { cast: 'bas' }),
    pr('lantern1', 'lantern', 346, FL, 18, 74), pr('lantern2', 'lantern', 674, FL, 18, 74), pr('lantern3', 'lantern', 914, FL, 18, 74),
    pr('lantern4', 'lantern', 1236, FL, 18, 74), pr('lantern5', 'lantern', 1548, FL, 18, 74), pr('lantern6', 'lantern', 1684, FL, 18, 74),
    pr('stall_hats', 'stall', 862, FL, 80, 68), pr('barrel2', 'barrel', 936, FL, 20, 25),
    pr('table_pie', 'table', 1084, FL, 48, 22), pr('pie', 'pie', 1084, FL - 21, 24, 14),
    pr('stall_fruit', 'stall', 1168, FL, 80, 68), pr('barrel3', 'barrel', 1218, FL, 20, 25),
    pr('bunting1', 'bunting', 794, 246, 240, 34), pr('bunting2', 'bunting', 1075, 246, 322, 34), pr('bunting3', 'bunting', 1392, 246, 312, 34),
    pr('well', 'well', 1290, FL, 54, 66), pr('stage', 'stage', 1430, FL, 156, 18, { top: 282 }), pr('table_feast', 'table', 1582, FL, 48, 22),
    pr('fence3', 'fence', 1728, FL, 72, 22), pr('cart', 'cart', 1790, FL, 84, 48), pr('barrel4', 'barrel', 1334, FL, 20, 25),
    pr('cave', 'cave', 1968, FL, 84, 74)
  ]

  // ---------- pixelgereedschap: lagen van Uint32 (0xAABBGGRR), P = kleur, E = eigen licht ----------
  const { sin, cos, floor, abs, sqrt, max, min, round, hypot, PI } = Math, TAU = PI * 2
  const C = h => (255 << 24 | parseInt(h.slice(4, 6), 16) << 16 | parseInt(h.slice(2, 4), 16) << 8 | parseInt(h.slice(0, 2), 16)) >>> 0
  const R = s => s.split(' ').map(C) // van donker naar licht
  const mix = (a, b, k) => { const f = s => { const p = a >>> s & 255, q = b >>> s & 255; return round(p + (q - p) * k) }; return (255 << 24 | f(16) << 16 | f(8) << 8 | f(0)) >>> 0 }
  const BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5]
  const bay = (x, y) => BAY[(y & 3) << 2 | x & 3] / 16 - .47
  const pick = (r, v, x, y, d = .45) => r[max(0, min(r.length - 1, round(v * (r.length - 1) + bay(x, y) * d)))]
  const hs = (x, y) => { let n = Math.imul(x | 0, 374761393) + Math.imul(y | 0, 668265263) | 0; n = Math.imul(n ^ n >>> 13, 1274126177); return ((n ^ n >>> 16) >>> 0) / 4294967296 }
  const n1 = (x, s = 0) => { const i = floor(x), f = x - i, k = f * f * (3 - 2 * f); return hs(i, s) * (1 - k) + hs(i + 1, s) * k }
  const n2 = (x, y, s = 0) => { const j = floor(y), f = y - j, k = f * f * (3 - 2 * f); return n1(x, j * 57 + s) * (1 - k) + n1(x, j * 57 + 57 + s) * k }
  const cell = (x, y, sx, sy, s = 0) => { // onregelmatige steen of bladpluk: id, afstand tot voeg, plek erin
    const X = floor(x / sx), Y = floor(y / sy); let f1 = 99, f2 = 99, bx = 0, by = 0, id = 0
    for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) {
      const cx = X + i, cy = Y + j, dx = x / sx - (cx + .2 + hs(cx + s, cy) * .6), dy = y / sy - (cy + .2 + hs(cx + 57, cy + 13 + s) * .6), d = hypot(dx, dy)
      if (d < f1) { f2 = f1; f1 = d; bx = dx; by = dy; id = hs(cx + 9, cy + 91 + s) } else if (d < f2) f2 = d
    }
    return { id, e: f2 - f1, dx: bx, dy: by }
  }
  let P, E, PW, PH
  const px = (x, y, c) => { x = floor(x); y = floor(y); if (x < 0 || y < 0 || x >= PW || y >= PH) return; const i = y * PW + x; P[i] = c; E[i] = 0 }
  const glow = (x, y, c, e = .5) => { x = floor(x); y = floor(y); if (x < 0 || y < 0 || x >= PW || y >= PH) return; const i = y * PW + x; P[i] = c; E[i] = mix(0xff000000, c, e) }
  const mul = (x, y, k) => { x = floor(x); y = floor(y); if (x < 0 || y < 0 || x >= PW || y >= PH) return; const i = y * PW + x, c = P[i]; if (c) P[i] = (0xff000000 | (c >>> 16 & 255) * Math.pow(k, .75) << 16 | (c >>> 8 & 255) * k << 8 | (c & 255) * k) >>> 0 }
  const rect = (x, y, w, h, c) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) px(x + i, y + j, c) }
  const line = (x0, y0, x1, y1, c, th = 1) => { const n = max(abs(x1 - x0), abs(y1 - y0), 1); for (let i = 0; i <= n; i++) for (let k = 0; k < th; k++) px(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n) + k, c) }
  const art = (x, y, rows, m) => rows.forEach((r, j) => { for (let i = 0; i < r.length; i++) if (m[r[i]]) px(x + i, y + j, m[r[i]]) })
  const toC = (d, w, h, x0 = 0, cw = w) => { const g = H.mk(cw, h), im = g.createImageData(cw, h), o = new Uint32Array(im.data.buffer); if (cw === w) o.set(d); else for (let y = 0; y < h; y++) o.set(d.subarray(y * w + x0, y * w + x0 + cw), y * cw); g.putImageData(im, 0, 0); return g.canvas }
  const canv = (w, h, fn) => { const o = [P, E, PW, PH]; PW = w; PH = h; const p = P = new Uint32Array(w * h), e = E = new Uint32Array(w * h); fn(); [P, E, PW, PH] = o; return { p, e, w, h } }
  const OUT = C('1a1030'), RIM = C('b4b4f0')
  // los ding: maanrand linksboven en een donkere omlijning
  const thing = (w, h, fn, o = {}) => {
    const b = canv(w, h, fn), { p, e } = b, q = p.slice(), at = (x, y) => x >= 0 && y >= 0 && x < w && y < h && p[y * w + x], rk = o.rim ?? .3
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = y * w + x
      if (p[i]) { if (rk && !e[i] && (!at(x, y - 1) || !at(x - 1, y) && !at(x - 1, y - 1))) q[i] = mix(p[i], RIM, rk) } else if (o.out !== 0 && (at(x - 1, y) || at(x + 1, y) || at(x, y - 1) || at(x, y + 1))) q[i] = OUT }
    b.p = q; return b
  }
  const cover = b => { const m = b.e.slice(); for (let i = 0; i < m.length; i++) if (!m[i] && b.p[i]) m[i] = 0xff000000; return m } // dekt het licht af van wat erachter staat
  const spr = (w, h, fn, o) => { const b = thing(w, h, fn, o); return { c: toC(b.p, w, h), e: toC(cover(b), w, h), w, h } }
  const stamp = (b, x, y, flip) => { for (let j = 0; j < b.h; j++) for (let i = 0; i < b.w; i++) { const k = j * b.w + (flip ? b.w - 1 - i : i), c = b.p[k]; if (c) { const X = x + i, Y = y + j; if (X < 0 || Y < 0 || X >= PW || Y >= PH) continue; P[Y * PW + X] = c; E[Y * PW + X] = b.e[k] } } }
  // ---------- kleuren ----------
  const WOOD = R('24162a 40283a 633f42 8a5a48 b07c56 d6a670'), OAK = R('1e1428 33203a 4e3240 6e4844 94664e'), PLAS = R('3d3258 5d4c70 86707f b39a90 d9c3a4 f3e3c0')
  const STONE = R('282144 3b325a 544a72 746a8c 9c92a8 c8bec4'), IRON = R('1c1832 322e4c 545272 8084a0 b8c0d0'), GOLD = R('5c2c30 9a5428 d8902c ffc648 fff0a0')
  const RED = R('3c1230 6a1c3c a02e40 d04c46 f0835c'), BLUE = R('1c1c50 2c3478 4056a4 5f84cc 9cc0ec'), GRN = R('12283c 1c4244 2e6448 528c4c 8eb85c c8dc84'), PLUM = R('2a1440 4a225c 743478 a25490 d08ca8')
  const TEAL = R('10243c 184654 22706c 44a088 94d0a8'), TILE = R('2c1838 4c2648 743850 a25256 cc7a5e eaa878'), SLATE = R('1c1c40 2a2e5a 3e4878 5a6a98 86a0c0'), THATCH = R('34223a 54383e 785440 a07a4a c4a05e e8cc88')
  const LIT = R('b04a28 e07c30 f8a840 ffd068 fff0b0'), LEAF = R('10203a 173448 204c4c 347050 5c9458 94b868'), AUT = R('2c143c 4c2046 7a304a ac4c44 d87c44 f4b45c'), BARK = R('181026 2a1c36 443044 644a50 8a6c60'), SOIL = R('1c1230 2c1c3a 402a42 5a3e48 785848')
  const CANDY = [RED, GOLD, TEAL, PLUM, BLUE]
  // ---------- bouwmateriaal ----------
  const stone = (x, y, w, h, r = STONE, o = {}) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const row = floor(j / 6), X = i + (row & 1) * 5 + floor(hs(row, 7 + w) * 3), fx = X % 11, fy = j % 6, id = hs(floor(X / 11), row + (o.s || 0))
    let v = .5 + (id - .5) * .3 - (i / w - .3) * .28; if (fy === 5 || fx === 10) v -= .3; else if (!fy || !fx) v += .13; if (hs(i, j) > .94) v -= .1; if (o.ao && j < 7) v -= (7 - j) * .045; px(x + i, y + j, pick(r, v, x + i, y + j)) } }
  const plaster = (x, y, w, h, r = PLAS, o = {}) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    let v = .66 - (i / w - .3) * .26 + (n2(i * .16, j * .22, w) - .5) * .3 - max(0, 9 - j) * .045 - max(0, j - h + 8) * .025; if (n2(i * .12, j * .15, w + 9) > .82) v -= .2; px(x + i, y + j, pick(r, v, x + i, y + j)) } }
  const beam = (x, y, w, h, r = OAK) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const a = w > h ? j / h : i / w; let v = .72 - a * .5 + (hs(w > h ? (x + i) >> 3 : x + i, w > h ? y + j : (y + j) >> 3) - .5) * .25; if (j === h - 1 || i === w - 1) v = .1; px(x + i, y + j, pick(r, v, x + i, y + j, .2)) } }
  const brace = (x0, y0, x1, y1, r = OAK) => { line(x0, y0, x1, y1, r[3]); line(x0, y0 + 1, x1, y1 + 1, r[2]); line(x0, y0 + 2, x1, y1 + 2, r[1]) }
  const shingle = (r, X, Y, u, k, kind, seed = 0) => { // kleur van een plek op een dak
    if (kind === 'riet') { const b = Y % 13, v = .56 + (n2(X * .8, Y * .07, seed) - .5) * .55 - (b > 10 ? .22 : 0) + (b === 0 ? .15 : 0) - (u - .3) * .25; return pick(r, v, X, Y, .5) }
    const row = floor(Y / 5), fy = Y - row * 5, xx = X + (row & 1) * 4, fx = ((xx % 8) + 8) % 8, id = hs(floor(xx / 8), row + seed)
    let v = .54 + (id - .5) * .3 - (u - .3) * .3 + (1 - k) * .1; if (fy === 0) v -= .26; if (fy === 4) v += .12; if (fx === 0) v -= .2; if (fy === 4 && (fx === 1 || fx === 7)) v -= .3; return pick(r, v, X, Y, .35)
  }
  const roof = (x0, x1, yt, yb, slant, r, o = {}) => { // dak van opzij, met doorgezakte nok
    const h = yb - yt, sag = o.sag ?? 3
    for (let x = x0; x <= x1; x++) { const u = (x - x0) / (x1 - x0), top = yt + round(sin(u * PI) * sag)
      for (let y = top; y < yb + (o.kind === 'riet' ? round(hs(x >> 1, 4) * 3) : 0); y++) { const k = (y - top) / h, ins = slant * (1 - k); if (x < x0 + ins || x > x1 - ins) continue
        let c = shingle(r, x, y - top, u, k, o.kind, x0); if (y < top + 3) c = pick(r, x % 7 === 0 ? .4 : .95 - (y - top) * .2, x, y); if (y >= yb - 2) c = r[y === yb - 1 ? 0 : 1]
        if (n2(x * .07, y * .12, 31 + x0) > .74 && o.moss !== 0) c = pick(GRN, .35 + hs(x, y) * .3, x, y)
        if (o.broken && hypot((x - o.broken[0]) / 1.5, y - o.broken[1]) < 7 + hs(x >> 1, y >> 1) * 4) c = hs(x, y >> 2) > .75 ? OAK[2] : OUT
        px(x, y, c) } }
  }
  const gable = (cx, yt, hw, h, r, o = {}) => { // puntgevel van voren: pleister met dikke dakrand
    const ov = o.over ?? 6, H2 = h + ov * h / hw
    for (let y = 0; y < h; y++) { const q = floor(y / h * hw); for (let x = -q; x <= q; x++) { let v = .56 - (x / hw) * .16 - max(0, 14 - (y - abs(x) * h / hw)) * .035; px(cx + x, yt + y, pick(o.wall || PLAS, v + (n2(x * .16, y * .2, 5) - .5) * .25, cx + x, yt + y)) } }
    if (o.beams !== 0) { beam(cx - 1, yt + 6, 3, h - 6); beam(cx - hw + 2, yt + h - 3, hw * 2 - 3, 3); if (hw > 30) { beam(cx - (hw >> 1), yt + (h >> 1) + 3, hw, 3); brace(cx - hw / 2 - 2 | 0, yt + h - 3, cx - 4, yt + h / 2 + 5 | 0); brace(cx + hw / 2 + 2 | 0, yt + h - 3, cx + 4, yt + h / 2 + 5 | 0) } }
    for (let x = -hw - ov; x <= hw + ov; x++) { const e = floor(abs(x) * h / hw), st = (abs(x) % 6 === 5 ? 1 : 0), L = x < 0
      for (let t = -5; t < 6; t++) { if (e + t > H2) continue; const v = t < -3 ? .95 : t < 1 ? .62 - (st ? .3 : 0) : t < 2 ? .05 : t < 5 ? -1 : -2; px(cx + x, yt + e + t, v === -2 ? OUT : v === -1 ? OAK[L ? 4 - (t - 2) : 3 - (t - 2) / 2 | 0] : pick(r, v - (L ? 0 : .22), cx + x, yt + e + t, .2)) } }
  }
  const wins = [] // ramen van het huis dat nu gebakken wordt, voor bewegende schimmen
  const pane = (x, y, w, h, o = {}) => { // ruit met warm licht
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
      if (o.arch) { const r = w / 2, dx = i + .5 - r; if (j < r && dx * dx + (r - j - .5) ** 2 > r * r) continue }
      if (o.broken) { const cr = abs((i * 1.7 + j) % 9 - 4) < 1 || abs((i - j * 1.3 + 40) % 11 - 5) < .7; px(x + i, y + j, cr ? SLATE[4] : hs(i >> 1, j >> 1) > .5 ? OUT : SLATE[1]); continue }
      const d = hypot((i + .5 - w / 2) / w, (j + .5 - h * .62) / h); let v = 1.02 - d * 1.15; if (o.curtain !== 0 && w > 7) { const cw = 1 + (1 - j / h) * w * .24; if (i < cw || i >= w - cw) { glow(x + i, y + j, pick(o.curt || RED, .62 + (i & 1) * .2, x + i, y + j, .2), .1); continue } }
      glow(x + i, y + j, pick(o.lit || LIT, v, x + i, y + j, .5), .2)
    }
  }
  const win = (x, y, w, h, o = {}) => {
    const f = o.frame || OAK, r = w / 2
    for (let j = -2; j < h + 1; j++) for (let i = -2; i < w + 2; i++) { if (o.arch && j < r) { const dx = i + .5 - r; if (dx * dx + (r - j - .5) ** 2 > (r + 2) ** 2) continue } px(x + i, y + j, f[j < -1 || i < -1 ? 4 : i > w || j >= h ? 1 : 2]) }
    pane(x, y, w, h, o)
    const put = (X, Y) => { if (X >= x && X < x + w && Y >= y && Y < y + h) px(X, Y, f[1]) }
    if (w > 5) for (let j = 0; j < h; j++) if (!o.arch || j) put(x + (w >> 1), y + j); if (h > 9) for (let i = 0; i < w; i++) if (!o.arch || i && i < w - 1) put(x + i, y + (h * .42 | 0))
    rect(x - 3, y + h + 1, w + 6, 2, f[4]); rect(x - 3, y + h + 2, w + 6, 1, f[1])
    if (o.shut) for (const [sx, k] of [[x - 7, 0], [x + w + 2, 1]]) { const dy = o.broken && k ? 4 : 0; for (let j = 0; j < h + 1; j++) for (let i = 0; i < 5; i++) px(sx + i, y + j + dy + (dy ? i >> 1 : 0), i === 0 || i === 4 || !j || j === h ? o.shut[3 - k] : j % 3 === 0 ? o.shut[1] : o.shut[2]) }
    if (o.box) { rect(x - 2, y + h + 2, w + 4, 4, WOOD[2]); rect(x - 2, y + h + 2, w + 4, 1, WOOD[4]); for (let i = -2; i < w + 2; i++) { const q = hs(x + i, 3); px(x + i, y + h + 1, GRN[3]); if (q > .3) px(x + i, y + h, GRN[4]); if (q > .55) px(x + i, y + h - 1, q > .8 ? RED[4] : GOLD[4]) } }
    if (!o.broken && w > 7) wins.push([x, y, w, h])
  }
  const door = (x, y, w, h, r, o = {}) => { // onderkant = y
    const t = y - h, q = w / 2
    for (let j = -3; j < h; j++) for (let i = -3; i < w + 3; i++) { const dx = i + .5 - q, a = o.flat ? (j < 0 && (i < 0 || i >= w) ? 0 : 1) : j < q ? dx * dx + (q - j - .5) ** 2 <= (q + 3) ** 2 : 1; if (!a) continue; const inr = i >= 0 && i < w && j >= 0 && (o.flat || j >= q || dx * dx + (q - j - .5) ** 2 <= q * q)
      let c; if (!inr) c = (floor((j + 30) / 5) + (i < q ? 0 : 1)) % 2 ? STONE[4] : STONE[3]; else if (o.broken) c = i < 3 || j < 4 ? OUT : pick(R('1a1030 2a1a40 3a2648'), .3 + j / h * .6, x + i, t + j); else { const p = i % 4; c = p === 3 ? r[0] : pick(r, .66 - i / w * .3 + (hs(i >> 2, 3) - .5) * .2 - (j < 5 ? .2 : 0), x + i, t + j) }
      px(x + i, t + j, c) }
    if (!o.broken) { for (const j of [h * .35, h * .75]) { rect(x + 1, t + j, w * .6 | 0, 2, IRON[1]); rect(x + 1, t + j, w * .6 | 0, 1, IRON[3]) } rect(x + w - 4, t + h * .55, 2, 2, GOLD[3]) } else { for (let j = 0; j < h - 6; j++) for (let i = 0; i < 9; i++) px(x + w + 1 + i, y - 1 - j - (i >> 2), i % 4 === 3 ? r[0] : r[max(1, 3 - (i >> 2))]) }
    rect(x - 4, y - 2, w + 8, 2, STONE[4]); rect(x - 4, y - 1, w + 8, 1, STONE[2])
  }
  const chimney = (x, y, w, h) => { stone(x, y, w, h, STONE, { s: 3 }); rect(x - 2, y, w + 4, 3, STONE[4]); rect(x - 2, y + 2, w + 4, 1, STONE[1]); rect(x + 1, y - 3, w - 2, 3, TILE[3]); rect(x + 1, y - 3, w - 2, 1, OUT) }
  const HAT = ['...22...', '..2332..', '..2332..', '..1111..', '22333322', '.111111.']
  const hatSign = (x, y, r) => art(x, y, HAT, { 1: r[1], 2: r[3], 3: r[4] })
  const wreath = (cx, cy) => { for (let a = 0; a < 16; a++) { const X = cx + cos(a / 16 * TAU) * 4, Y = cy + sin(a / 16 * TAU) * 4; px(X, Y, GRN[a % 3 + 2]); if (a % 4 === 0) px(X, Y, RED[4]) } }
  const ivy = (x, y, w, h, s) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) if (n2(i * .35, j * .3, s) + (j / h) * .25 - (i / w) * .4 > .5) px(x + i, y + j, pick(GRN, .3 + hs(i, j) * .45 + n2(i * .5, j * .5, s) * .2, x + i, y + j)) }
  // ---------- huizen (plek: cx midden, b onderkant) ----------
  const HOUSE = {
    house_harm: { W: 156, H: 150, stack: [118, 22], draw(cx, b, k) { // lage boerderij met rieten dak
      const x = cx - 54; chimney(cx + 34, b - 124, 13, 30); stone(x, b - 50, 108, 50, STONE); plaster(x, b - 50, 108, 38); for (const i of [0, 34, 71, 104]) beam(x + i, b - 50, 4, 40); beam(x, b - 52, 108, 4); beam(x, b - 14, 108, 3); brace(x + 4, b - 16, x + 14, b - 46); brace(x + 103, b - 16, x + 93, b - 46)
      roof(cx - 70, cx + 70, b - 112, b - 46, 26, THATCH, { kind: 'riet', sag: 4, broken: k && [cx - 26, b - 78] })
      // dakkapel
      if (!k || 1) { for (let j = 0; j < 22; j++) for (let i = -12; i <= 12; i++) { const e = abs(i) * .55 - 2; if (j > e) px(cx + 4 + i, b - 94 + j + 6, abs(i) > 10 ? OAK[2] : PLAS[2]) } for (let i = -17; i <= 17; i++) for (let t = 0; t < 6; t++) px(cx + 4 + i, b - 94 + abs(i) * .5 + t, pick(THATCH, t === 5 ? 0 : .85 - t * .12 - (i > 0 ? .2 : 0) + (hs(i, 2) - .5) * .3, i + 40, t)) ; win(cx - 2, b - 82, 12, 10, { broken: k, curt: BLUE }) }
      win(x + 10, b - 37, 18, 16, { shut: GRN, box: 1, broken: k }); win(x + 80, b - 37, 16, 16, { shut: GRN, broken: k, curt: BLUE }); door(x + 45, b, 18, 31, GRN, { broken: k }); if (!k) wreath(x + 54, b - 21)
      ivy(x, b - 46, 16, 46, 3); for (const [i, h] of [[0, 12], [6, 9]]) { rect(x + 98 + i, b - h, 2, h, WOOD[3]) } } },
    house_ben: { W: 150, H: 172, stack: [116, 16], draw(cx, b, k) { // smederij van de ridder
      const x = cx - 50; chimney(cx + 32, b - 150, 15, 62); stone(x, b - 62, 100, 62, STONE, { ao: 1 }); gable(cx, b - 128, 50, 66, SLATE, { over: 9 }); beam(x - 2, b - 64, 104, 5)
      win(cx - 7, b - 92, 14, 17, { arch: 1, broken: k }); win(cx - 20, b - 76, 1, 1); door(x + 12, b, 19, 34, BLUE, { broken: k })
      // open smidse met vuur
      for (let j = 0; j < 38; j++) for (let i = 0; i < 44; i++) { const dx = i - 21.5, r = 22; if (j < r && dx * dx + (r - j) ** 2 > r * r) continue; const e = j < r ? r - hypot(dx, r - j) : min(i, 43 - i); const d = hypot(dx * .8, j - 32); if (e < 3) px(x + 48 + i, b - 38 + j, STONE[(floor((Math.atan2(r - j, dx) + 9) * 5) & 1) + 3]); else if (k) px(x + 48 + i, b - 38 + j, pick(R('1a1030 241636 30203c'), .7 - d / 40, i, j)); else glow(x + 48 + i, b - 38 + j, pick(R('2a1430 4c1c34 86302e c85a2c f49a3c ffdc78'), 1.1 - d / 25, i, j, .6), .16) }
      rect(x + 55, b - 7, 15, 7, STONE[2]); rect(x + 55, b - 7, 15, 1, STONE[4]); art(x + 55, b - 15, ['33333333333333.', '.2222222222222.', '...22222222....', '....111111.....', '....111111.....', '...22222222....', '..2222222222...', '..1111111111...'], { 1: IRON[0], 2: IRON[1], 3: IRON[3] })
      // schild met zwaarden
      line(x + 34, b - 54, x + 48, b - 40, IRON[3], 2); line(x + 48, b - 54, x + 34, b - 40, IRON[2], 2); for (let j = 0; j < 14; j++) { const q = j < 8 ? 6 : 6 - (j - 7); for (let i = -q; i <= q; i++) px(x + 41 + i, b - 54 + j, abs(i) === q || !j ? GOLD[3] : (i < 0) === (j < 7) ? RED[3] : BLUE[3]) }
      if (!k) { rect(cx - 47, b - 62, 1, 1, OAK[1]) } } },
    house_truus: { W: 172, H: 172, stack: [36, 12], draw(cx, b, k) { // bakkerij van Truus
      const x = cx - 60; chimney(x + 10, b - 158, 14, 40); plaster(x + 4, b - 50, 112, 50, PLAS); stone(x + 4, b - 13, 112, 13); plaster(x, b - 92, 120, 42, R('4a2c50 744458 a8685e d89a74 f4c890 ffe6b4')); for (const i of [0, 28, 58, 88, 116]) beam(x + i, b - 92, 4, 42); beam(x - 3, b - 53, 126, 6); for (let i = 0; i < 11; i++) { rect(x + 2 + i * 12, b - 47, 4, 3, OAK[3]); rect(x + 2 + i * 12, b - 45, 4, 1, OAK[1]) }
      for (const [a, c] of [[4, 28], [92, 116]]) { brace(x + a, b - 56, x + c - 2, b - 88) } for (const i of [4, 112]) beam(x + i, b - 47, 4, 36)
      roof(cx - 74, cx + 74, b - 138, b - 88, 22, TILE, { broken: k && [cx + 30, b - 112] })
      win(x + 36, b - 84, 17, 20, { box: 1, broken: k, curt: TEAL }); win(x + 67, b - 84, 17, 20, { box: 1, broken: k, curt: TEAL }); win(x + 14, b - 40, 34, 20, { broken: k, curt: PLUM, box: 0 })
      if (!k) for (const [i, c] of [[4, THATCH], [13, TILE], [22, THATCH]]) for (let j = 0; j < 5; j++) for (let q = 0; q < 8; q++) if (hypot(q - 3.5, (j - 4) * 1.1) < 4.4) glow(x + 14 + i + q, b - 25 + j, c[4 - (q >> 2) - (j > 3 ? 1 : 0)], .2)
      for (let i = 0; i < 42; i++) { const q = floor(i / 6) & 1; for (let j = 0; j < 7; j++) px(x + 10 + i - (j < 5 ? 0 : 0), b - 49 + j, j === 6 && i % 6 % 5 === 0 ? OUT : (q ? PLAS : RED)[j < 2 ? 4 : j < 5 ? 3 : 2]) }
      door(x + 62, b, 19, 32, RED, { broken: k }); if (!k) wreath(x + 71, b - 21)
      // uithangbord: taart
      rect(x + 118, b - 44, 16, 2, IRON[2]); rect(x + 122, b - 42, 1, 4, IRON[3]); rect(x + 131, b - 42, 1, 4, IRON[3]); beam(x + 118, b - 38, 18, 13, WOOD); art(x + 121, b - 35, ['...3333...', '..333333..', '.33233233.', '1111111111', '.11111111.', '..111111..'], { 1: TILE[4], 2: RED[2], 3: GOLD[4] })
      win(x + 92, b - 38, 14, 16, { broken: k, shut: RED }) } },
    house_mira: { W: 122, H: 194, stack: [84, 14], draw(cx, b, k) { // smal, scheef, drie verdiepingen
      const x = cx - 34, lean = y => round(sin((b - y) / 165 * 2.6) * 4); const L0 = PW
      stone(x + 4, b - 42, 62, 42, STONE); for (let f = 0; f < 2; f++) { const y = b - 42 - (f + 1) * 38, w = 68 + f * 6, X = cx - (w >> 1) + (f ? 3 : 0); plaster(X, y, w, 38, f ? R('2e2a58 464478 6a6c98 94a0b4 c4d0cc e8f0dc') : PLAS); for (const i of [0, (w >> 1) - 2, w - 4]) beam(X + i, y, 4, 38); beam(X - 3, y + 34, w + 6, 5); brace(X + 4, y + 32, X + (w >> 1) - 3, y + 8); if (f) brace(X + w - 5, y + 32, X + (w >> 1) + 3, y + 8); for (let i = 4; i < w; i += 13) rect(X + i, y + 39, 4, 3, OAK[2]) }
      chimney(cx + 20, b - 178, 11, 40); gable(cx + 3, b - 166, 38, 48, PLUM, { over: 7 })
      win(cx - 3, b - 143, 11, 13, { arch: 1, broken: k, curt: PLUM }); win(cx - 23, b - 109, 14, 17, { broken: k, curt: PLUM }); win(cx + 14, b - 109, 14, 17, { broken: k, shut: PLUM }); win(cx + 10, b - 73, 14, 17, { broken: k, curt: PLUM, box: 1 }); door(cx + 6, b, 17, 32, PLUM, { broken: k }); win(cx - 23, b - 32, 14, 14, { broken: k })
      ivy(x + 4, b - 78, 20, 78, 11)
      // waslijn haak en touw naar beneden: hier klimt iemand
      line(cx + 38, b - 118, cx + 38, b - 58, THATCH[3]); for (let j = 0; j < 60; j += 8) px(cx + 37, b - 118 + j, THATCH[4]) } },
    house_pip: { W: 244, H: 238, stack: [196, 78], draw(cx, b, k) { // raadhuis met klokkentoren
      const x = cx - 92, RD = R('54283e 84404a b46656 dc9468 f6c488'); chimney(cx + 68, b - 152, 13, 40)
      stone(x, b - 98, 184, 98, RD, { s: 9 }); stone(x, b - 16, 184, 16, STONE); for (const i of [0, 176]) for (let j = 0; j < 98; j += 6) { const w = (j / 6 & 1) ? 12 : 8; rect(x + (i ? 184 - w : 0), b - 98 + j, w, 5, STONE[4 - (i ? 1 : 0)]); rect(x + (i ? 184 - w : 0), b - 94 + j, w, 2, STONE[2]) }
      roof(cx - 104, cx + 104, b - 146, b - 96, 30, TEAL, { sag: 2, broken: k && [cx - 56, b - 120], moss: 0 }); rect(x - 4, b - 97, 192, 4, STONE[4]); rect(x - 4, b - 94, 192, 1, STONE[1]); for (let i = 0; i < 24; i++) rect(x + i * 8, b - 93, 4, 3, STONE[3])
      beam(x, b - 54, 184, 4, STONE)
      for (const i of [14, 40, 128, 154]) { win(x + i, b - 87, 14, 26, { arch: 1, frame: STONE, broken: k, curt: RED }); win(x + i, b - 44, 14, 24, { arch: 1, frame: STONE, broken: k, curt: RED }) }
      for (const i of [31, 146]) { for (let j = 0; j < 40; j++) for (let q = 0; q < 6; q++) if (j < 38 - abs(q - 2.5)) px(x + i + q, b - 86 + j, pick(PLUM, .55 + sin(q * 1.6 + j * .12) * .2, q, j, .2)); rect(x + i - 1, b - 88, 8, 2, GOLD[3]) }
      // toren
      stone(cx - 24, b - 170, 48, 170, RD, { s: 21 }); for (const i of [-24, 19]) for (let j = 0; j < 168; j += 6) rect(cx + i, b - 168 + j, 5, (j / 6 & 1) ? 4 : 5, STONE[i < 0 ? 4 : 2]); rect(cx - 28, b - 172, 56, 5, STONE[4]); rect(cx - 28, b - 168, 56, 1, STONE[1]); rect(cx - 26, b - 118, 52, 3, STONE[4]); rect(cx - 26, b - 115, 52, 1, STONE[1])
      // klok
      for (let j = -14; j <= 14; j++) for (let i = -14; i <= 14; i++) { const d = hypot(i, j); if (d > 14.3) continue; if (d > 11.8) px(cx + i, b - 144 + j, i + j < 0 ? GOLD[4] : GOLD[2]); else { const a = (Math.atan2(j, i) / TAU * 12 + 12) % 1, tick = d > 9 && (a < .12 || a > .88); if (k) px(cx + i, b - 144 + j, tick ? OUT : abs(i - j) < 1 || abs(i + j * 2) < 1 ? SLATE[4] : SLATE[1]); else if (tick) px(cx + i, b - 144 + j, OAK[1]); else glow(cx + i, b - 144 + j, pick(R('f0a850 ffd488 fff4c8'), 1 - d / 13, i, j), .3) } }
      if (!k) { line(cx, b - 144, cx, b - 152, OAK[0]); line(cx + 1, b - 144, cx + 5, b - 141, OAK[0]) } else line(cx, b - 144, cx + 4, b - 137, OAK[0])
      win(cx - 7, b - 110, 14, 26, { arch: 1, frame: STONE, broken: k, lit: R('704090 b060a0 f09090 ffd0a0 fff0d0'), curtain: 0 })
      // open klokkenkamer en spits; klok en wijzer bewegen los
      for (const i of [-22, 16]) stone(cx + i, b - 194, 6, 22, STONE); for (let j = 0; j < 42; j++) { const q = 28 * Math.pow(j / 42, 1.25) + 1; for (let i = -q; i <= q; i++) { const u = (i + q) / (q * 2 + 1); px(cx + i, b - 236 + j, j > 39 ? TEAL[0] : pick(TEAL, .85 - u * .65 - (j % 5 === 0 ? .2 : 0), cx + i, j, .4)) } }
      door(cx - 12, b, 24, 40, PLUM, { broken: k }) } },
    house_bas: { W: 142, H: 236, stack: null, draw(cx, b, k) { // kapel van Broeder Bas
      const ST = R('2c2850 444270 686890 9498b0 c4c8cc ecece0'), x = cx - 40; stone(x, b - 74, 80, 74, ST); gable(cx, b - 124, 42, 52, SLATE, { wall: ST, over: 7, beams: 0 })
      for (const i of [-46, 38]) { stone(cx + i, b - 58, 9, 58, ST); for (let j = 0; j < 8; j++) rect(cx + i + (i < 0 ? 8 - j : 0), b - 66 + j, j + 1, 1, ST[4]) }
      // roosvenster
      for (let j = -15; j <= 15; j++) for (let i = -15; i <= 15; i++) { const d = hypot(i, j); if (d > 15) continue; const a = (Math.atan2(j, i) / TAU * 8 + 8.5), f = a % 1; if (d > 12.6) px(cx + i, b - 78 + j, i + j < 0 ? ST[5] : ST[2]); else if (f < .1 || f > .9 || abs(d - 5) < .7) px(cx + i, b - 78 + j, OAK[0]); else if (k) px(cx + i, b - 78 + j, hs(floor(a), d > 5 ? 1 : 2) > .5 ? OUT : SLATE[1]); else { const c = d < 5 ? GOLD : [PLUM, BLUE, RED, TEAL][floor(a) & 3]; glow(cx + i, b - 78 + j, c[min(3, 4 - (d / 5 | 0))], .22) } }
      for (const i of [-33, 21]) win(cx + i, b - 48, 12, 28, { arch: 1, frame: ST, broken: k, lit: R('4a50b0 7a70d0 c0a0e0 ffe0c0 fff4d8'), curtain: 0 })
      door(cx - 10, b, 20, 36, OAK.map((c, i) => WOOD[i]), { broken: k })
      // toren met klok en spits
      stone(cx - 14, b - 160, 28, 40, ST); rect(cx - 17, b - 163, 34, 4, ST[5]); rect(cx - 17, b - 160, 34, 1, ST[1]); for (let j = 0; j < 24; j++) for (let i = -8; i < 8; i++) if (j > 8 || hypot(i + .5, j - 8) < 8) px(cx + i, b - 152 + j, j > 21 ? ST[1] : OUT)
      for (let j = 0; j < 54; j++) { const q = 18 * j / 54 + .5; for (let i = -floor(q); i <= q; i++) px(cx + i, b - 216 + j, pick(SLATE, .85 - (i + q) / (q * 2 + 1) * .7 - (j % 6 === 0 ? .22 : 0), cx + i, j, .4)) }
      rect(cx, b - 230, 2, 14, GOLD[3]); rect(cx - 4, b - 226, 10, 2, GOLD[3]); rect(cx, b - 230, 1, 14, GOLD[4]); ivy(x - 4, b - 60, 26, 60, 21) } }
  }
  // ---------- kleine spullen ----------
  const kool = (cx, b, s = 1) => { for (let j = 0; j < 13 * s; j++) for (let i = -9 * s; i <= 9 * s; i++) { const dy = j - 7 * s, d = hypot(i / 9, dy / 6.5) / s; if (d > 1 + sin(i * 1.7) * .08) continue; const v = .72 - i / 26 / s - dy / 15 / s - (abs(abs(i) - 5 * s + dy * .3) < .8 ? .3 : 0) - (abs(i + dy * .2) < .7 && dy < 3 ? .22 : 0) - (d > .85 ? .2 : 0) + (d < .45 ? .12 : 0); px(cx + i, b - 13 * s + j, pick(GRN, v, cx + i, j, .3)) } }
  const wheel = (cx, cy, r) => { for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { const d = hypot(i, j), a = (Math.atan2(j, i) / TAU * 8 + 8) % 1; if (d > r + .3) continue; if (d > r - 2.2) px(cx + i, cy + j, WOOD[i + j < 0 ? 4 : 2]); else if (d < 2.4) px(cx + i, cy + j, IRON[3]); else if (min(a, 1 - a) * d < .75) px(cx + i, cy + j, WOOD[3]) } }
  const SMALL = {
    barrel: { W: 34, H: 32, draw(cx, b, k) {
      if (k) { for (const [x, y, l, d] of [[-13, 3, 13, 0], [-2, 2, 14, 1], [3, 6, 9, 0]]) { rect(cx + x, b - y, l, 3, WOOD[3 + d]); rect(cx + x, b - y + 2, l, 1, WOOD[1]) } for (let i = 0; i < 5; i++) { const h = 6 + hs(i, 3) * 9 | 0; rect(cx - 8 + i * 4, b - h, 3, h, WOOD[4 - (i >> 1)]); px(cx - 8 + i * 4, b - h - 1, WOOD[4]) } rect(cx - 9, b - 5, 19, 2, IRON[2]); for (let a = 0; a < 24; a++) px(cx + 10 + cos(a / 24 * TAU) * 5, b - 5 + sin(a / 24 * TAU) * 4, IRON[3]); return }
      for (let j = 0; j < 25; j++) { const q = 7 + sin((j + .5) / 25 * PI) * 2.6 | 0; for (let i = -q; i <= q; i++) { const u = (i + q) / (q * 2), hoop = j === 4 || j === 5 || j === 18 || j === 19; let v = .95 - abs(u - .3) * 1.05; if ((i + 20) % 4 === 0) v -= .25; px(cx + i, b - 25 + j, hoop ? pick(IRON, v + .05, i, j, .2) : pick(WOOD, v - (j === 0 ? -.2 : 0), cx + i, j, .3)) } } rect(cx - 6, b - 24, 13, 1, WOOD[1]) } },
    cabbage: { W: 28, H: 20, draw(cx, b, k) { for (let i = -10; i <= 10; i++) { const h = 3 - abs(i) * .25; for (let j = 0; j < h; j++) px(cx + i, b - 1 - j, SOIL[j > 1 ? 4 : 3]) } if (!k) return kool(cx, b - 1); art(cx - 9, b - 8, ['..3.......4..3....', '.343..3..343.43...', '..32.34322.3.2..33', '.2..2332221.22.332', '.12221211211122221'], { 1: GRN[1], 2: GRN[2], 3: GRN[3], 4: GRN[4] }) } },
    fence: { W: 0, H: 32, draw(cx, b, k, p) { const w = p.w, x0 = cx - w / 2; const F = R('302438 584456 8a7078 bca098 ecd8bc')
      for (const y of [17, 8]) for (let x = 0; x < w; x++) { const br = k && abs(x - w / 2) < 14; if (br) continue; px(x0 + x, b - y, F[3]); px(x0 + x, b - y + 1, F[2]); px(x0 + x, b - y + 2, F[0]) }
      for (let x = 2, n = 0; x < w - 4; x += 8, n++) { const br = k && abs(x + 2 - w / 2) < 15, h = br ? 4 + hs(n, 2) * 5 | 0 : 21 + (hs(n, w) * 3 | 0); for (let j = 0; j < h; j++) for (let i = 0; i < 5; i++) { if (!br && j > h - 3 && abs(i - 2) > h - 1 - j) continue; if (br && j === h - 1 && i % 2) continue; px(x0 + x + i, b - 1 - j, F[i === 4 ? 1 : i === 0 ? 4 : hs(x + i, j >> 2) > .75 ? 2 : 3]) } }
      if (k) for (const [x, y, d] of [[-14, 2, 0], [-4, 5, .3], [6, 2, -.1]]) for (let i = 0; i < 17; i++) for (let j = 0; j < 4; j++) px(cx + x + i, b - y - j + i * d * .3, F[j === 0 ? 1 : 3]) } },
    lantern: { W: 60, H: 82, draw(cx, b, k) {
      rect(cx - 5, b - 4, 11, 4, STONE[3]); rect(cx - 5, b - 4, 11, 1, STONE[5]); const top = k ? 34 : 72; for (let j = 4; j < top; j++) { px(cx - 1, b - j, IRON[3]); px(cx, b - j, IRON[2]); px(cx + 1, b - j, IRON[0]) } for (const j of [8, 30]) { rect(cx - 2, b - j, 5, 2, IRON[3]) }
      if (k) { line(cx, b - 34, cx + 16, b - 44, IRON[2], 2); line(cx + 16, b - 44, cx + 20, b - 6, IRON[1]); rect(cx + 15, b - 11, 11, 9, IRON[1]); rect(cx + 17, b - 9, 7, 5, SLATE[1]); px(cx + 19, b - 8, SLATE[4]); rect(cx + 13, b - 2, 3, 1, SLATE[4]); rect(cx + 26, b - 3, 2, 2, SLATE[3]); return }
      rect(cx - 7, b - 72, 15, 2, IRON[2]); rect(cx - 5, b - 70, 11, 1, IRON[1]); for (let j = 0; j < 5; j++) rect(cx - 1 - j, b - 77 + j, 3 + j * 2, 1, j < 2 ? GOLD[3] : IRON[3 - (j >> 2)])
      for (let j = 0; j < 14; j++) { const q = 6 - (j / 5 | 0); for (let i = -q; i <= q; i++) { if (abs(i) === q || i === 0 && j > 9) { px(cx + i, b - 69 + j, IRON[i < 0 ? 3 : 1]); continue } glow(cx + i, b - 69 + j, pick(LIT, 1.15 - hypot(i * 1.2, j - 8) / 9, i, j, .4), .8) } } rect(cx - 5, b - 55, 11, 2, IRON[2]) } },
    well: { W: 72, H: 74, draw(cx, b, k) {
      for (const i of [-20, 17]) { if (k && i > 0) { beam(cx + i, b - 34, 4, 16, WOOD); continue } beam(cx + i, b - 52, 4, 34, WOOD) }
      if (!k) { beam(cx - 18, b - 42, 37, 3, WOOD); rect(cx - 5, b - 43, 10, 5, THATCH[2]); for (let i = -5; i < 5; i += 2) rect(cx + i, b - 43, 1, 5, THATCH[4]); rect(cx, b - 38, 1, 9, THATCH[3]); rect(cx - 4, b - 29, 9, 9, WOOD[3]); rect(cx - 4, b - 29, 9, 1, IRON[3]); rect(cx - 4, b - 25, 9, 1, IRON[2]); roof(cx - 30, cx + 30, b - 68, b - 49, 13, TILE, { sag: 1, moss: 0 }) } else { for (let i = 0; i < 44; i++) for (let j = 0; j < 9; j++) px(cx - 26 + i, b - 48 + j + i * .55, shingle(TILE, i, j, .4, .5, 0)); }
      for (let j = 0; j < 24; j++) for (let i = -24; i <= 24; i++) { const lip = j < 5; if (!lip && abs(i) > 22) continue; if (j === 0 && abs(i) > 22) continue; const row = floor((j - 5) / 6), X = asinU(i / 24) * 40 + (row & 1) * 5 + 100, fx = X % 10, fy = (j - 5) % 6; let v = .72 - abs(i + 8) / 48; if (lip) v += j === 0 ? .3 : j === 4 ? -.4 : .12 - (hs(i >> 3, 1) * .2); else { v += (hs(X / 10, row) - .5) * .25; if (fx < 1.3 || fy === 5) v -= .35 } if (k && j < 6 + sin(i) * 2 && i > 4 && i < 17) continue; px(cx + i, b - 24 + j, pick(STONE, v, cx + i, j, .3)) }
      if (k) { for (const [x, s] of [[19, 5], [-30, 4], [26, 3]]) { rect(cx + x, b - s, s + 2, s, STONE[3]); rect(cx + x, b - s, s + 2, 1, STONE[5]) } } } },
    stage: { W: 176, H: 26, draw(cx, b, k) {
      const w = 156, x = cx - 78; rect(x + 2, b - 13, w - 4, 13, OUT); for (let i = 0; i < w; i++) { const u = i % 26, s = 9 + sin(u / 26 * PI) * 4; if (k && i > 60 && i < 96) continue; for (let j = 0; j < s; j++) px(x + i, b - 13 + j, j > s - 2 ? GOLD[3] : pick((i / 26 | 0) & 1 ? PLUM : RED, .6 + sin(u * .8) * .18 - j * .015, i, j, .2)) }
      for (let i = 0; i < w; i++) { if (k && i > 64 + hs(i, 1) * 5 && i < 92 - hs(i, 2) * 5) { if (i % 9 < 4) for (let j = 0; j < 6; j++) px(x + i + j, b - 12 + j + i % 3, WOOD[3]); continue } const g = i % 13 === 0; px(x + i, b - 18, g ? WOOD[2] : WOOD[5]); px(x + i, b - 17, g ? WOOD[1] : WOOD[4]); px(x + i, b - 16, g ? WOOD[1] : WOOD[3]); px(x + i, b - 15, WOOD[2]); px(x + i, b - 14, WOOD[0]) }
      for (const i of [0, w - 5]) { beam(x + i, b - 18, 5, 18, WOOD) } for (const [i, s] of [[-6, 1], [w, -1]]) { rect(x + i, b - 8, 6, 8, WOOD[2]); rect(x + i, b - 8, 6, 1, WOOD[5]) } } },
    table: { W: 78, H: 48, draw(cx, b, k, p) {
      const pie = p.id === 'table_pie'; if (k) { for (let i = 0; i < 40; i++) for (let j = 0; j < 5; j++) px(cx - 20 + i, b - 22 + j + i * .42, WOOD[4 - (j >> 1)]); for (const [x, y] of [[-17, 20], [-11, 17]]) line(cx + x, b - y, cx + x - 8, b - y + 9, WOOD[3], 2); rect(cx - 12, b - 8, 2, 8, WOOD[2]); for (let i = 0; i < 18; i++) for (let j = 0; j < 4; j++) if (hs(i, j) > .25) px(cx - 6 + i, b - 1 - j, (i >> 2) + j & 1 ? PLAS[5] : RED[3]); for (const x of [-24, 22]) art(cx + x, b - 3, ['.33.', '3443', '2332'], { 2: PLAS[2], 3: PLAS[4], 4: PLAS[5] }); return }
      for (const x of [-18, 14]) beam(cx + x, b - 17, 4, 17, WOOD); for (let i = -23; i <= 23; i++) { const s = 11 + sin(i * .5) * 1.6; for (let j = 0; j < s; j++) { const q = (floor((i + 40) / 4) + floor(j / 4)) & 1, r = pie ? RED : BLUE; px(cx + i, b - 21 + j, j === 0 ? PLAS[5] : j > s - 1.2 ? PLAS[3] : q ? r[3 - (i > 8 ? 1 : 0)] : PLAS[5 - (i > 8 ? 1 : 0) - (sin(i * .5) < -.5 ? 1 : 0)]) } }
      if (!pie) { art(cx - 20, b - 31, ['..3333.', '.344443', '3444443', '3333332', '.33332.', '..222..', '..333..', '.33333.', '.22222.', '.......'], { 2: GOLD[1], 3: GOLD[2], 4: RED[4] }); art(cx - 7, b - 29, ['...33...', '..3443..', '.344443.', '34443432', '33333322', '.222222.', '55555555', '.555555.'], { 2: TILE[2], 3: TILE[4], 4: TILE[5], 5: IRON[3] }); for (const x of [6, 13]) art(cx + x, b - 30, ['.555.', '55555', '4333.', '43334', '43334', '43334', '4333.', '2222.', '.....'], { 2: WOOD[1], 3: WOOD[3], 4: WOOD[4], 5: PLAS[5] }) } } },
    pie: { W: 40, H: 26, draw(cx, b, k) {
      for (let j = 0; j < 4; j++) for (let i = -11 + j; i <= 11 - j; i++) px(cx + i, b - 4 + j, IRON[j === 0 ? 4 : i < 0 ? 3 : 2]); if (k) { art(cx - 8, b - 7, ['...3........4...', '.2333..2...343..', '1222211211122221'], { 1: RED[2], 2: TILE[3], 3: TILE[4], 4: GOLD[4] }); return }
      for (let j = 0; j < 12; j++) { const q = 10.5 * sqrt(max(0, 1 - ((11 - j) / 12) ** 2)); for (let i = -floor(q); i <= q; i++) { const la = (i + j + 40) % 6 < 2 || (i - j + 42) % 6 < 2, c = j > 8 ? pick(THATCH, (i + 30) % 4 < 2 ? .98 : .62, i, j, 0) : la ? pick(THATCH, .92 - i / 40 - j * .01, i, j, .2) : pick(RED, .75 - i / 30 + (hs(i, j) > .7 ? .25 : 0), i, j, .2); px(cx + i, b - 15 + j, c) } } for (let i = -12; i <= 12; i++) { px(cx + i, b - 5, (i + 24) % 4 < 2 ? THATCH[5] : THATCH[3]); px(cx + i, b - 4, THATCH[2]) } rect(cx - 1, b - 18, 3, 3, RED[4]); px(cx - 1, b - 18, PLAS[5]) } },
    cart: { W: 116, H: 62, draw(cx, b, k) {
      const dy = k ? 9 : 0, t = i => k ? round((i + 34) * .16) : 0
      for (let i = -36; i <= 34; i++) { const h = 15 * sqrt(max(0, 1 - ((i + 1) / 37) ** 2)) + n1(i * .5, 3) * 4; for (let j = 0; j < h; j++) px(cx + i, b - 27 - j + t(i) , pick(THATCH, .5 + (j / h) * .35 - i / 200 + (n2(i * .7 + j * .5, j * .4, 7) - .5) * .7, i, j, .4)) }
      for (let i = -37; i <= 35; i++) for (let j = 0; j < 14; j++) { const pl = j % 5; px(cx + i, b - 28 + j + t(i), i % 18 === 0 ? WOOD[1] : i % 18 === 1 ? WOOD[4] : pl === 4 ? WOOD[1] : pl === 0 ? WOOD[4] : WOOD[3 - (hs(i >> 3, j / 5 | 0) > .6 ? 1 : 0)]) }
      line(cx - 37, b - 18, cx - 54, b - (k ? 14 : 8), WOOD[4], 2); line(cx - 37, b - 16, cx - 54, b - (k ? 12 : 6), WOOD[2])
      const pomp = (x, y, r) => { for (let j = -r; j <= r; j++) for (let i = -r - 2; i <= r + 2; i++) if (hypot(i / (r + 2), j / r) <= 1) px(cx + x + i, b - y + j, pick(TILE, .95 - (i + j) / r / 5 - (abs(i) % 4 === 2 ? .25 : 0) - .1, i, j, .3)); rect(cx + x, b - y - r - 2, 2, 3, GRN[3]) }
      if (!k) { pomp(-14, 45, 6); pomp(6, 46, 5); wheel(cx - 20, b - 11, 11); wheel(cx + 20, b - 11, 11) } else { wheel(cx - 20, b - 11, 11); pomp(-46, 6, 6); pomp(44, 5, 5); for (let i = -8; i < 42; i++) { const h = 3 + n1(i * .4, 8) * 5; for (let j = 0; j < h; j++) if (i > 24 || hs(i, j) > .4) px(cx + i, b - 1 - j, pick(THATCH, .5 + hs(i, j) * .5, i, j)) } for (let i = 0; i < 22; i++) for (let j = 0; j < 3; j++) px(cx + 26 + i, b - 3 + j - (i > 17 ? 1 : 0), WOOD[4 - j]) } } },
    stall: { W: 120, H: 86, draw(cx, b, k, p) {
      const hats = p.id === 'stall_hats', A = hats ? PLUM : TEAL, x = cx - 36
      const awn = (ax, ay, w, f) => { for (let i = 0; i < w; i++) { const s = (i / 9 | 0) & 1, r = s ? PLAS : A, m = i % 9, L = 15 + (m === 0 || m === 8 ? 0 : m < 2 || m > 6 ? 2 : 3); for (let j = 0; j < L; j++) { let v = .95 - j * .03 - i / w * .15 + (m === 0 ? -.2 : 0); if (j > 10) v -= .22; if (j === 11) v -= .15; px(ax + i + (f ? 0 : (j < 11 ? (i < w / 2 ? 1 : -1) * (11 - j) * .4 : 0)), ay + j + (f ? f(i) : 0), pick(r, v, i, j, .3)) } } }
      if (k) { for (let i = 0; i < 72; i++) for (let j = 0; j < 9; j++) px(x + i, b - 23 + j + i * .2, WOOD[j === 0 ? 5 : j % 4 === 3 ? 1 : 3]); beam(x + 2, b - 44, 4, 44, WOOD); for (let i = 0; i < 30; i++) for (let q = 0; q < 3; q++) px(x + 44 + i, b - 5 - i * .3 + q, WOOD[4 - q]); awn(x - 2, b - 47, 78, i => i * .42); for (const q of [-46, 42, 50]) { rect(cx + q, b - 2, 7, 2, WOOD[3]); rect(cx + q, b - 2, 7, 1, WOOD[4]) } if (!hats) for (const [i, c] of [[-50, RED], [-41, GOLD], [38, RED], [46, GRN]]) { rect(cx + i, b - 4, 4, 4, c[3]); px(cx + i, b - 4, c[4]) } return }
      for (const i of [0, 68]) beam(x + i, b - 62, 4, 62, WOOD); for (let j = 0; j < 30; j++) for (let i = 4; i < 68; i++) px(x + i, b - 52 + j, pick(R('1c1230 30203e 4a3048 6a4450'), .3 + j / 40 + (i % 9 === 0 ? -.3 : 0), i, j, .3))
      for (let i = -4; i < 76; i++) for (let j = 0; j < 22; j++) px(x + i, b - 22 + j, j < 4 ? WOOD[5 - j] : j === 4 ? OUT : j < 14 + sin(i * .45) * 1.5 ? pick((i + 4) / 16 & 1 ? A : PLAS, .62 + sin(i * .45) * .13 - j * .01, i, j, .2) : i % 8 === 7 ? WOOD[0] : WOOD[2])
      awn(x - 6, b - 72, 84)
      if (hats) { rect(x + 4, b - 41, 64, 2, WOOD[4]); rect(x + 4, b - 39, 64, 1, WOOD[1]) } else { for (const [i, r] of [[2, RED], [26, GOLD], [50, GRN]]) { rect(x + i, b - 29, 21, 7, WOOD[3]); rect(x + i, b - 29, 21, 1, WOOD[5]); rect(x + i, b - 26, 21, 1, WOOD[1]); for (let q = 0; q < 5; q++) for (const [a, c] of [[0, 0], [2, 4]]) if (q * 4 + a < 19) for (let j = 0; j < 4; j++) for (let u = 0; u < 4; u++) if ((j % 3 || u % 3)) px(x + i + 1 + q * 4 + a + u, b - 33 - c + j, r[min(4, 4 - (u > 1 ? 1 : 0) - (j > 1 ? 1 : 0))]) } for (const i of [12, 34, 56]) { rect(x + i, b - 57, 1, 6, OAK[3]); for (let j = 0; j < 9; j++) rect(x + i - 1 - (j > 2 && j < 7 ? 1 : 0), b - 51 + j, 3 + (j > 2 && j < 7 ? 2 : 0), 1, RED[j % 3 ? 3 : 1]) } } } }
  }
  const asinU = v => Math.asin(max(-1, min(1, v)))
  // ---------- bomen ----------
  const branch = (x, y, a, len, th, r, cols, d, tips) => { let cx = x, cy = y; const n = len | 0
    for (let i = 0; i < n; i++) { a += (r() - .5) * .34; cx += cos(a); cy += sin(a); const w = th * (1 - i / n * .45), h = max(0, (w - 1) / 2); for (let k = -h; k <= h + .01; k += .5) px(cx + k * abs(sin(a)), cy + k * abs(cos(a)), pick(cols, .62 - k / (h + .6) * .38 + (hs(cx + k, cy / 3) - .5) * .35, cx + k, cy, .3)) }
    if (d < 4 && len > 6) { branch(cx, cy, a - .35 - r() * .45, len * .68, th * .62, r, cols, d + 1, tips); branch(cx, cy, a + .35 + r() * .45, len * .64, th * .58, r, cols, d + 1, tips) } else tips.push([cx, cy]) }
  let LT = null; const leafTex = () => { LT = new Float32Array(16384); for (let y = 0; y < 128; y++) for (let x = 0; x < 128; x++) { const c = cell(x + n2(x * .21, y * .21, 6) * 7, y + n2(x * .19, y * .23, 9) * 7, 5.6, 4.4, 3); LT[y << 7 | x] = -(c.dx + c.dy) * .22 + (c.id - .5) * .2 - (c.e < .14 ? .18 : 0) } }
  const crown = (cx, cy, rx, ry, r, s) => { if (!LT) leafTex(); for (let j = -ry - 2; j <= ry + 2; j++) for (let i = -rx - 2; i <= rx + 2; i++) { const d = hypot(i / rx, j / ry) + (n2((cx + i) * .3, (cy + j) * .3, s) - .5) * .5; if (d > 1) continue; let v = .5 - i / rx * .2 - j / ry * .34 + LT[(cy + j + s * 7 & 127) << 7 | cx + i + s * 13 & 127]; if (d > .9 && j > 0) v -= .15; px(cx + i, cy + j, pick(r, v, floor(cx + i), floor(cy + j), .4)) } }
  const oak = (w, h, seed, leaf) => thing(w, h, () => { const r = H.rng(seed), tips = [], cx = w / 2, th = h * .085 + 2; branch(cx, h, -PI / 2 + (r() - .5) * .2, h * .36, th, r, BARK, 0, tips); for (const s of [-1, 1]) for (let i = 0; i < th * 1.5; i++) rect(cx + s * (th * .3 + i * .7), h - max(1, 7 - i * .8), 1, 7, BARK[s < 0 ? 3 : 1])
    tips.sort((a, b) => b[1] - a[1]); tips.forEach(([x, y], i) => { const q = h * .1 + r() * h * .06; crown(min(w - q * 1.4 - 2, max(q * 1.4 + 2, x)) | 0, max(q + 3, y) | 0, q * 1.35 | 0, q | 0, leaf, seed + i) }) }, { rim: .22 })
  const pine = (w, h, seed, r = LEAF) => thing(w, h, () => { const cx = w >> 1, p = max(9, h / 8 | 0); rect(cx - 2, h - 10, 5, 10, BARK[2]); rect(cx - 2, h - 10, 2, 10, BARK[4]); for (let y = 2; y < h - 6; y++) { const f = ((y - 2) % p) / p, half = (y / h) * w * .46 * (.62 + .5 * f) + .5, jl = hs(y, seed) * 3, jr = hs(y, seed + 1) * 3; for (let i = -floor(half + jl); i <= half + jr; i++) { const q = i / (half + 1); let v = .48 - q * .26 + (f - .3) * .3 + (n2((cx + i) * .45, y * .3, seed) - .5) * .5; if (f < .2 && y > p) v -= .3; px(cx + i, y, pick(r, v, cx + i, y, .4)) } } }, { rim: .25 })
  const bush = (w, h, seed, leaf = LEAF, berry) => thing(w, h, () => { const r = H.rng(seed), n = max(3, w / 9 | 0); for (let i = 0; i < n; i++) { const u = (i + .5) / n, q = h * (.34 + r() * .16) * (1 - abs(u - .5) * .6); crown(q * 1.3 + 2 + u * (w - q * 2.6 - 4) | 0, h - q * .8 | 0, q * 1.35 | 0, q | 0, leaf, seed + i) } if (berry) for (let i = 0; i < w / 4; i++) { const x = r() * w | 0, y = h * .3 + r() * h * .6 | 0; if (P[y * PW + x]) { px(x, y, berry[4]); px(x + 1, y, berry[3]); px(x, y + 1, berry[3]) } } }, { rim: .2 })
  // ---------- lagen ----------
  const SKY = 214, HZ = 232 // hier raakt de lucht de verste heuvels
  const MOON = { x: 178, y: 66, r: 27 }
  const skyLay = (ramp, moonR, stars, red) => canv(VW, SKY, () => {
    for (let y = 0; y < PH; y++) for (let x = 0; x < VW; x++) { const d = hypot(x - MOON.x, (y - MOON.y) * 1.1); let v = Math.pow(min(1, y / HZ), 1.25) * .95 + (n2(x * .011, y * .045, 3) - .5) * .13 + .3 * max(0, 1 - d / 130) ** 1.7; if (red) v += .22 * Math.exp(-((x - 430) ** 2) / 30000) * (y / HZ) ** 2; px(x, y, pick(ramp, v, x, y, .8)) }
    const r = H.rng(9); for (let i = 0; i < stars; i++) { const x = r() * VW | 0, y = r() ** 1.4 * 150 | 0; if (hypot(x - MOON.x, y - MOON.y) > MOON.r + 7) px(x, y, mix(P[y * VW + x], C('fff0e0'), .2 + r() * .6)) }
    const cr = []; for (let i = 0; i < 17; i++) { const a = r() * TAU, d = sqrt(r()) * MOON.r * .85; cr.push([MOON.x + cos(a) * d, MOON.y + sin(a) * d, 1.4 + r() ** 2 * 5]) }
    for (let j = -MOON.r; j <= MOON.r; j++) for (let i = -MOON.r; i <= MOON.r; i++) { const q = (i * i + j * j) / MOON.r ** 2; if (q > 1) continue; const x = MOON.x + i, y = MOON.y + j; let v = 1.05 - max(0, (i * .5 + j * .7) / MOON.r) * .55 - q * q * .12 - max(0, n2(x * .12, y * .12, 4) - .5) * 1.1; for (const c of cr) { const ex = (x - c[0]) / c[2], ey = (y - c[1]) / c[2], k = ex * ex + ey * ey; if (k < 1) v += k > .5 ? (ex + ey > 0 ? .18 : -.2) : -.1 } glow(x, y, pick(moonR, v, x, y, .7), .12) }
  })
  const cloudLay = (o) => { const w = VW, h = 170, b = canv(w, h, () => { const r = H.rng(o.seed); for (let n = 0; n < o.n; n++) { const cx = (n + r() * .7) / o.n * w, by = o.y0 + r() * (o.y1 - o.y0), cw = o.w * (.5 + r()), k = 6 + r() * 6 | 0, cs = []
    for (let i = 0; i < k; i++) { const u = (i + .5) / k * 2 - 1, ry = (1 - u * u * .85) * o.h * (.55 + r() * .6) + 1.4; cs.push([cx + u * cw / 2, by - ry * .35 - (1 - u * u) * r() * o.h * .6, ry * (1.8 + r() * .8), ry]) }
    for (let y = max(0, floor(by - 30)); y <= by + 2; y++) for (let x = floor(cx - cw); x < cx + cw; x++) { let bz = 0, v = -9; for (const c of cs) { const dx = (x - c[0]) / c[2], dy = (y - c[1]) / c[3], q = 1 - dx * dx - dy * dy; if (q > 0 && q * c[3] > bz) { bz = q * c[3]; v = -dx * .25 - dy * .75 } } if (v === -9 || y > by - n1(x * .14, n) * 3) continue; px(((x % w) + w) % w, y, pick(o.ramp, .42 + v * .55 - max(0, y - by + 4) * .06, x, y, .5)) } } })
    const q = b.p.slice(); for (let y = 1; y < h; y++) for (let x = 0; x < w; x++) { const i = y * w + x; if (b.p[i] && !b.p[i - w]) q[i] = o.rim } return toC(q, w, h) }
  const hill = (fn, r, o = {}) => { for (let x = 0; x < PW; x++) { const t = fn(x), sl = fn(x + 3) - fn(x - 3); for (let y = floor(t); y < PH; y++) { const d = y - t; let v = d < 1 ? .95 : .72 - d * (o.f || .012) + (n2(x * .05 + y * .08, y * .24, o.s || 5) - .5) * .5 + sl * .05; if (o.fog) { const k = max(0, min(1, (y - o.fogY) / o.fogH)); px(x, y, mix(pick(r, v, x, y, .5), o.fog, floor(k * 6 + bay(x, y) + .47) / 6 * .85)) } else px(x, y, pick(r, v, x, y, .5)) } } }
  const midHouse = (x, b, w, h, rh, wl, rf, r) => { // huis in de verte, w breed
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) px(x + i, b - h + j, pick(wl, .6 - i / w * .3 - (j < 4 ? .25 : 0) + (i % 11 === 0 ? -.25 : 0), x + i, j)); const g = r() < .45
    for (let j = 0; j < rh; j++) { const q = g ? j / rh * (w / 2 + 3) : w / 2 + 3 - (1 - j / rh) * rh * .55; for (let i = -floor(q); i <= q; i++) px(x + w / 2 + i, b - h - rh + j, pick(rf, .62 - i / w * .35 - (j % 4 === 0 ? .22 : 0) + (j < 1 ? .3 : 0) - (hs((x + i) >> 2, j >> 2) - .5) * .2, x + i, j, .3)) }
    if (r() < .7) { const cx = x + w * (r() < .5 ? .2 : .7) | 0; rect(cx, b - h - rh * .75 | 0, max(3, w / 9 | 0), rh * .6 | 0, wl[1]) ; rect(cx - 1, b - h - rh * .75 | 0, max(5, w / 9 + 2 | 0), 2, wl[3]) }
    const s = w > 30 ? 5 : 2, st = w > 30 ? 12 : 6; for (let y = b - h + s + 1; y < b - s - 6; y += s * 2 + 4) for (let i = st / 2 | 0; i < w - s; i += st) if (r() < .36) { for (let q = 0; q < s + (s > 3 ? 2 : 0); q++) for (let a = 0; a < s; a++) glow(x + i + a, y + q, s > 3 && (a === 2 || q === 3) ? wl[1] : LIT[min(4, 3 - (q > 3 ? 1 : 0))], .4) } }
  const strips = (b, cw = 320, lit, ly = 0, lh = 0) => { // in stukken geknipt en van boven bijgesneden; e dekt alleen licht van achteren af
    const o = [], one = (d, x, w, y0) => toC(d.subarray(y0 * b.w), b.w, b.h - y0, x, w)
    for (let x = 0; x < b.w; x += cw) { const w = min(cw, b.w - x); let y0 = 0; look: for (; y0 < b.h - 1; y0++) for (let i = x; i < x + w; i++) if (b.p[y0 * b.w + i]) break look; o.push({ x, y: y0, ly, w, c: one(b.p, x, w, y0), e: lit ? toC(lit.subarray(ly * b.w), b.w, lh, x, w) : null }) }
    return o }
  // grond en rots van de wereldlaag
  const cob = x => max(0, min(1, (x - 640) / 70)) * max(0, min(1, (1705 - x) / 70))
  const hillTop = x => { const k = max(0, min(1, (x - 1800) / 125)); return FL + 2 - (k * k * (3 - 2 * k)) * 122 - max(0, x - 1925) * .2 - n1(x * .06, 12) * 9 * k - n1(x * .23, 3) * 3 * k }
  const CX = 1968, mouth = (x, y) => { const dx = x - CX, w = 30 + n1(y * .12, dx < 0 ? 4 : 9) * 6, h = 58 + n1(x * .15, 6) * 7, j = FL - y; if (j < 0) return -1; const e = hypot(dx / w, max(0, j - 22) / (h - 22)); return 1 - e }
  const ROCK = R('181430 2a2246 40345e 5a4a78 7c6a94 a894b4'), MOSS = R('12263c 1c4048 2c5e50 4c8458 86b060')
  const ground = () => {
    for (let x = 0; x < PW; x++) { const c = cob(x), wear = n1(x * .05, 40)
      for (let y = FL - 1; y < VH; y++) { const d = y - FL
        const st = c > .02 && (c >= 1 || n2(x * .09, y * .16, 8) < c)
        if (st) { const q = cell(x + 300, 58 * Math.log(1 + max(0, d) / 30) + 40, 15, 5.8, 5); let v = .6 - d * .006 + (q.id - .5) * .24 - (q.dx * .4 + q.dy) * .2; if (q.e < .13) v = .3 - d * .003; if (d < 2) v = .82 + (d < 0 ? .12 : 0) - (q.e < .1 ? .3 : 0); if (wear > .7 && q.id > .8) v -= .15; px(x, y, pick(STONE, v, x, y, .4)) } else {
          const g = max(0, 5 + n1(x * .12, 5) * 5 - d), pth = n2(x * .03, y * .11, 60); let v = .6 - d * .007 + (n2(x * .2, y * .5, 6) - .5) * .6; const q = cell(x, y, 13, 8, 9); if (q.id > .82 && q.e > .3 && d > 6) { px(x, y, pick(STONE, .6 - (q.dx + q.dy) * .5 - d * .006, x, y)); continue }
          if (g > 0 || pth > .62) px(x, y, pick(d < 1 ? LEAF : LEAF, (d < 2 ? .9 : .66) - d * .008 + (n2(x * .5, y * .4, 2) - .5) * .5, x, y)); else px(x, y, pick(SOIL, v + .12, x, y)) } }
      if (c < .5) { const h = n1(x * .3, 21) * 5 + hs(x, 8) * 4 - 1; for (let j = 0; j < h; j++) px(x, FL - 1 - j, LEAF[min(5, 2 + (j / 2 | 0) + (hs(x, 5) > .6 ? 1 : 0))]) } }
  }
  const caveHill = () => {
    for (let x = 1796; x < PW; x++) { const t = hillTop(x), st = min(3, 1 + abs(hillTop(x + 5) - hillTop(x - 5)) / 9); for (let y = floor(t); y < FL; y++) { const d = y - t, m = mouth(x, y)
      if (m > 0) { const k = hypot((x - CX) / 34, (y - FL + 14) / 56); glow(x, y, pick(R('0c0a1e 121430 143040 1c5850 38907c 80d8a8'), .62 - k * .75 + (n2(x * .14, y * .14, 8) - .5) * .3, x, y, .7), .2); continue }
      const q = cell(x + n1(y * .1, 2) * 5, y, 17, 12, 7); let v = .56 + (q.id - .5) * .3 - (q.dx * .7 + q.dy) * .4 - d * .0012; if (q.e < .13) v -= .32; else if (q.e < .22 && q.dx + q.dy < 0) v += .12
      if (m > -.16) { v = .82 - max(0, (x - CX) / 60) + (hs(floor(Math.atan2(y - FL + 16, x - CX) * 7), 4) - .5) * .35; if (m > -.03) v = .12 }
      const gr = 5 + n1(x * .15, 3) * 9 + (n1(x * .5, 6) > .7 ? 7 : 0) + (st - 1) * (9 + n1(y * .3, 8) * 9); if (d < gr) px(x, y, pick(MOSS, d < 1.5 ? .98 : .72 - d / gr * .5 + (n2(x * .4, y * .4, 3) - .5) * .4, x, y)); else px(x, y, pick(q.id > .8 && m < -.2 ? MOSS : ROCK, v, x, y, .4)) } }
    // druipsteen als tanden
    for (const [dx, l, w] of [[-21, 9, 3], [-13, 15, 4], [-3, 9, 3], [7, 16, 4], [17, 10, 3], [25, 6, 2]]) { let y0 = FL - 1; while (y0 > 150 && mouth(CX + dx, y0) > 0) y0--; for (let j = 0; j < l; j++) { const q = w * (1 - j / l); for (let i = -q; i <= q; i++) px(CX + dx + i, y0 + j, ROCK[i < 0 ? 5 : 3]) } }
  }
  const signpost = (cx, b, rows, flip) => { beam(cx - 2, b - 44, 5, 44, WOOD); for (const [y, w, d, r] of rows) for (let j = 0; j < 12; j++) for (let i = 0; i < w; i++) { const tip = d > 0 ? w - i : i, a = abs(j - 5.5); if (tip < a) continue; px(cx - (d > 0 ? 9 : w - 9) + i, b - y + j, j === 0 ? WOOD[5] : j === 11 ? WOOD[1] : r && r(i, j) || WOOD[hs(i >> 3, j >> 1) > .7 ? 3 : 4]) } }
  // ---------- alles bakken ----------
  let D = null
  const nightRamp = '12153c 1a1c50 262666 38327e 50428f 6e529c 9264a2 b87aa4 dc98a0 f6c4a0', redRamp = '180c26 260f34 40153e 641d42 902a42 bc4038 de6636 f4964a ffd078'
  function * bake () { // in hapjes, zodat het titelscherm blijft lopen
    const d = {}, rnd = H.rng(41)
    const A = skyLay(R(nightRamp), R('c08c84 dca890 f0c8a0 fce4b8 fff8dc'), 170), B = skyLay(R(redRamp), R('a03c34 cc5c3c ec8848 fcb868 ffe0a0'), 60, 1)
    d.sky = toC(A.p, VW, SKY); { const g = H.mk(60, 60); g.drawImage(toC(A.e, VW, SKY), 30 - MOON.x, 30 - MOON.y); d.skyE = g.canvas }; d.red = toC(B.p, VW, SKY)
    d.clouds = [[cloudLay({ seed: 4, n: 5, y0: 26, y1: 74, w: 110, h: 9, ramp: R('2c2a6a 40367e 5a468e 7e5a9c a878a8'), rim: C('f0c8b4') }), 1.5, .02], [cloudLay({ seed: 12, n: 5, y0: 98, y1: 150, w: 140, h: 8, ramp: R('4a3c86 6a4c94 9262a0 bc7ea4 e0a0a0'), rim: C('ffdcb4') }), 2.6, .05]]
    d.stars = Array.from({ length: 34 }, () => ({ x: rnd() * VW | 0, y: rnd() ** 1.3 * 130 | 0, s: .8 + rnd() * 2, p: rnd() * TAU, big: rnd() < .22 }))
    yield
    // bergen (0.12) en akkers met het buurdorp en de molen (0.3)
    d.p1 = strips(canv(VW + (W - VW) * .12 | 0, 92, () => { const f = x => 62 - n1(x * .012, 3) * 42 - n1(x * .045, 4) * 14 - n1(x * .2, 9) * 3; hill(f, R('4a3a80 5a4690 6e54a0 8866aa a47eb0 c49cb4'), { f: .008, fog: C('c88cac'), fogY: 40, fogH: 70, s: 3 })
      const castle = (x, b) => { const c = R('54448a 64509a 7a62a8'); for (const [i, w, h, r] of [[0, 9, 26, 10], [12, 14, 20, 0], [27, 8, 34, 12], [36, 7, 18, 8]]) { for (let j = 0; j < h + 9; j++) for (let q = 0; q < w; q++) px(x + i + q, b - h + j, c[q < 2 ? 2 : q > w - 3 ? 0 : 1]); for (let j = 0; j < r; j++) for (let q = -j * w / r / 1.7; q <= j * w / r / 1.7; q++) px(x + i + w / 2 + q, b - h - r + j, c[q < 0 ? 2 : 0]); if (r) glow(x + i + (w >> 1), b - h + 5, LIT[3], .5) } }; castle(610, f(630) + 6) }))
    yield
    const F = x => 58 + sin(x * .011 + 1) * 11 + sin(x * .027) * 5 + n1(x * .06, 7) * 4
    d.p2F = F; d.p2 = strips(canv(VW + (W - VW) * .3 | 0, 150, () => {
      hill(x => F(x + 210) - 13, R('3a3270 4a3c80 5e4a8c 765a98 9270a0'), { fog: C('9a6aa0'), fogY: 60, fogH: 60, s: 8 }); const r = H.rng(6)
      for (let x = 4; x < PW; x += 5 + r() * 9) if (n1(x * .02, 14) > .45) { const h = 8 + r() * 11, b = F(x) + 3; for (let j = 0; j < h; j++) { const q = (j / h) * h * .26 * (.7 + (j % 4) * .13); for (let i = -q; i <= q; i++) px(x + i, b - h + j, i < -q * .2 ? C('5a4a8c') : C('3c3470')) } }
      hill(F, R('241f52 302a62 3e3672 504482 6a5690 8c70a0'), { s: 11, f: .009 })
      for (let y = 0; y < 60; y++) for (let x = 0; x < PW; x++) { const t = F(x) + 6 + y; if ((floor(x * .11 + sin(y * .1) * 2) + floor(y / 13)) % 3 === 0 && (x + y * 2) % 4 < 2 && y > 3) mul(x, t, .84) }
      const wl = R('2e2458 443268 60447a 84608c'), rf = R('281e50 3c2860 583a6e 7a5280'); for (const [a, z] of [[150, 330], [470, 640], [800, 960]]) for (let x = a; x < z;) { const w = 13 + r() * 9 | 0; midHouse(x, F(x + w / 2) + 5 | 0, w, 8 + r() * 5 | 0, 8 + r() * 5 | 0, wl, rf, r); x += w + r() * 7 | 0 }
      { const x = 556, b = F(x) + 4 | 0; for (let j = 0; j < 30; j++) for (let i = 0; i < 9; i++) px(x + i, b - 30 + j, wl[i < 3 ? 3 : i < 6 ? 2 : 1]); for (let j = 0; j < 19; j++) for (let i = -j * .32; i <= j * .32; i++) px(x + 4 + i, b - 49 + j, rf[i < 0 ? 3 : 1]); glow(x + 4, b - 22, LIT[3], .5); glow(x + 4, b - 21, LIT[2], .5) }
      for (const mx of [392]) { const b = F(mx) + 4 | 0; for (let j = 0; j < 34; j++) { const q = 6 + j * .16; for (let i = -q; i <= q; i++) px(mx + i, b - 34 + j, pick(wl, .85 - (i + q) / q * .4 - (j % 7 === 0 ? .15 : 0), mx + i, j)) } for (let j = 0; j < 9; j++) for (let i = -8 + (8 - j) * .6; i <= 8 - (8 - j) * .6; i++) px(mx + i, b - 42 + j, rf[i < 0 ? 3 : 1]); for (const j of [16, 25]) { rect(mx - 1, b - 34 + j, 3, 3, C('f8a840')); glow(mx, b - 33 + j, LIT[3], .5) } d.mill = [mx, b - 34] }
    }))
    yield
    // daken vlak achter de straat (0.6)
    const mid = canv(VW + (W - VW) * .6 | 0, 152, () => { const r = H.rng(23), wl = R('221a48 32265a 4a386e 685086 8a6c98'), rf = R('1c1642 2c2252 443064 62447a 86608e'), T = R('14183e 1c2850 2a3c62 3c5474 587488'), top = x => 120 + n1(x * .02, 5) * 12
      hill(top, R('16183e 1e244e 2a3460 3c4a72 546488'), { s: 15 })
      const zone = (x, a, z) => x > a && x < z; for (let x = -6; x < PW; x += 13 + r() * 16) { const inTown = zone(x, 300, 1010); if (inTown && r() < .72) continue; const h = 56 + r() * 62 | 0, t = r() < .6 || !inTown ? pine(h * .5 | 0, h, x + 900 | 0, T) : oak(h * .9 | 0, h, x + 500 | 0, T); stamp(t, x - t.w / 2 | 0, top(x) + 7 - h | 0) }
      for (let x = 326; x < 990;) { const w = 46 + r() * 30 | 0; midHouse(x, top(x) + 12 | 0, w, 34 + r() * 22 | 0, 24 + r() * 16 | 0, wl, rf, r); x += w + r() * 22 | 0 }
      for (let x = 0; x < PW; x++) for (let y = 104; y < PH; y++) { const k = (y - 104) / 66 * .7 + n2(x * .02, y * .08, 5) * .2 - .1, i = y * PW + x; if (P[i] && k > bay(x, y) + .47) if (!E[i]) P[i] = mix(P[i], C('54488c'), .5) } }); d.p3 = strips(mid, 320, mid.p.map(c => c ? 0xff000000 : 0), 30, 34)
    yield
    // wereld
    const trees = [], put0 = (b, x, y = FL + 1) => trees.push([b, x, y])
    { 
      for (const [x, h, s] of [[20, 236, 1], [78, 178, 2], [236, 170, 3], [666, 128, 9], [1716, 170, 5], [1768, 206, 6], [1840, 168, 8]]) { put0(pine(h * .44 | 0, h, s + 50), x); yield }
      put0(oak(190, 214, 7, LEAF), 150); yield; put0(oak(130, 150, 31, AUT), 268); yield; put0(oak(112, 132, 17, AUT), 572); yield; put0(oak(104, 142, 44, LEAF), 640); yield; put0(oak(122, 166, 61, AUT), 896); yield; put0(oak(110, 150, 71, LEAF), 1272); yield; put0(oak(120, 158, 85, AUT), 1700)
    }
    yield
    const world = canv(W, VH, () => {
      const put = (b, x, y = FL + 1) => stamp(b, x - b.w / 2 | 0, y - b.h | 0), top = x => hillTop(x) + 5
      for (const q of trees) put(...q)
      caveHill(); for (const [x, h, s] of [[1896, 70, 1], [1924, 104, 2], [1950, 60, 7], [2008, 86, 3], [2042, 128, 4], [2072, 96, 5]]) put(pine(h * .46 | 0, h, s + 70), x, top(x)); put(oak(92, 98, 93, AUT), 1978, top(1978))
      for (let x = 1890; x < W; x++) { const t = hillTop(x), h = n1(x * .3, 21) * 6; for (let j = 0; j < h; j++) px(x, t - j, MOSS[min(4, 2 + j / 2 | 0)]) }
      ground()
      put(bush(66, 30, 5), 40); put(bush(50, 22, 6, LEAF, RED), 206); put(bush(44, 20, 8), 352); put(bush(38, 20, 9, LEAF, GOLD), 684); put(bush(46, 24, 10), 812); put(bush(36, 20, 14, LEAF, RED), 1122); put(bush(44, 22, 11, LEAF, RED), 1688); put(bush(60, 28, 12), 1854); put(bush(44, 20, 15, MOSS, PLUM), 2050)
      signpost(182, FL, [[41, 52, 1, (i, j) => j > 2 && j < 9 && HAT[j - 3][i - 14] > 0 && i > 13 && i < 22 ? RED[+HAT[j - 3][i - 14] + 1] : (j === 5 || j === 6) && i > 25 && i < 44 && (i % 6 < 4) ? OAK[1] : 0]]); signpost(1872, FL, [[41, 46, 1, (i, j) => { const q = hypot(i - 24, j - 5.5); return q > 3 && q < 4.4 || q < 3 && abs(i - 24 - j + 5.5) < 1 ? RED[2] : 0 }]])
      // paddenstoelen en bloemen langs de kant
      for (let i = 0; i < 70; i++) { const x = rnd() * W | 0; if (cob(x) > .3 || x > 1925 && x < 2012) continue; const c = CANDY[i % 5]; if (i % 3) { rect(x, FL - 6, 1, 6, GRN[2]); px(x, FL - 7, GOLD[4]); for (const [a, b] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) px(x + a, FL - 7 + b, c[3]) } else { rect(x, FL - 4, 2, 4, PLAS[4]); rect(x - 2, FL - 6, 6, 2, RED[3]); rect(x - 1, FL - 7, 4, 1, RED[4]); px(x, FL - 6, PLAS[5]) } }
    })
    yield
    // schaduw op de vloer onder huizen
    for (const p of props) if (p.kind !== 'bunting' && p.kind !== 'pie' && p.kind !== 'cave') for (let y = FL; y < FL + 5; y++) for (let x = p.x - p.w / 2 | 0; x < p.x + p.w / 2; x++) { const i = y * W + x, c = world.p[i], k = .55 + (y - FL) * .09; world.p[i] = (0xff000000 | (c >>> 16 & 255) * (k + .08) << 16 | (c >>> 8 & 255) * k << 8 | (c & 255) * k) >>> 0 }
    d.world = strips(world, 260, cover(world), 170, 131)
    { const x0 = 1988, w = W - x0; d.lip = toC(canv(w, 110, () => { for (let y = 0; y < 110; y++) for (let x = 0; x < w; x++) if (FL - 110 + y < FL && mouth(x0 + x, FL - 110 + y) <= 0) P[y * w + x] = world.p[(FL - 110 + y) * W + x0 + x] }).p, w, 110); d.lipX = x0 }
    yield
    // losse dingen, heel en stuk
    d.s = {}
    for (const p of props) { const S = p.kind === 'house' ? HOUSE[p.id] : SMALL[p.kind]; if (!S) continue; if (p.kind === 'house') yield; const key = p.kind === 'house' || p.kind === 'fence' || p.kind === 'stall' || p.kind === 'table' ? p.id : p.kind; if (!d.s[key]) { const w = S.W || p.w + 14, h = S.H, o = {}; wins.length = 0; o.a = spr(w, h, () => S.draw(w >> 1, h - 1, false, p)); o.wins = wins.map(v => v.slice()); if (p.kind === 'house') yield; o.b = spr(w, h, () => S.draw(w >> 1, h - 1, true, p)); o.stack = S.stack; if (key === 'house_truus') o.stack = [43, 12]
        if (key === 'stall_hats' && H.hatart) for (const q of [o.a, o.b]) { const g = q.c.getContext('2d'), L = q === o.a ? [['h_knight', 34, 43], ['h_peasant', 54, 43], ['h_thief', 73, 43], ['h_bard', 91, 43], ['h_pirate', 38, 62], ['h_mage', 60, 62], ['h_dwarf', 84, 62]] : [['h_bard', 12, 84], ['h_pirate', 108, 84], ['h_mage', 30, 84]]; for (const [id, x, y] of L) try { H.hatart.draw(g, id, x, y, {}) } catch (e) { /* hoeden mogen ontbreken */ } }
        d.s[key] = o } p.S = d.s[key] }
    yield
    // grot: brievenbus, mat, lichtgevende paddenstoelen
    d.cave = spr(150, 90, () => { const cx = 75, b = 89; for (const [x, h, r] of [[-50, 14, 7], [-42, 8, 4], [-57, 6, 3], [47, 9, 5]]) { rect(cx + x - 1, b - h, 3, h, PLAS[4]); for (let j = 0; j < r; j++) { const q = r * sqrt(1 - ((r - j) / r) ** 2 * .9); for (let i = -q; i <= q; i++) glow(cx + x + i, b - h - r + j + 2, pick(R('1c7068 38b890 80f0b0 e0ffd8'), .62 - (i + j) / r / 2.4, i, j), .3) } }
      for (let i = -17; i < 18; i++) for (let j = 0; j < 3; j++) px(cx + i, b - 1 - j, (i + 40) % 7 < 2 ? RED[3] : THATCH[j === 2 ? 4 : 2]); beam(cx - 34, b - 17, 3, 17, WOOD); rect(cx - 39, b - 26, 13, 9, BLUE[2]); rect(cx - 38, b - 27, 11, 1, BLUE[4]); rect(cx - 39, b - 26, 1, 9, BLUE[3]); rect(cx - 36, b - 23, 7, 1, OUT); rect(cx - 26, b - 30, 1, 7, RED[3]); rect(cx - 25, b - 30, 3, 3, RED[4]) }, { rim: .15 })
    // bewegende plaatjes
    d.flag = CANDY.map(r => [0, 1, 2, 3].map(f => spr(11, 13, () => { for (let j = 0; j < 10; j++) { const q = 4 - j * .42, o = sin(f / 4 * TAU + j * .5) * j * .12; for (let i = -q; i <= q; i++) px(5 + i + o, 1 + j, r[j === 0 ? 4 : i + sin(f / 4 * TAU + j * .5) < 0 ? 3 : 2]) } }, { rim: 0 }).c))
    d.lamp = [LIT, R('7a1c2c c03838 f06848 ffa870 ffe0b0'), R('28703c 58a848 a0d860 dcf490 fcffd0'), R('5c2c8c 9850b8 d888d0 ffc0dc fff0f0')].map(r => [-1, 0, 1].map(t => spr(17, 21, () => { for (let j = 0; j < 18; j++) { const o = t * j * .16; if (j < 4) { px(8 + o, j, OAK[1]); continue } const y = j - 9.5, q = j === 4 || j === 15 ? 3 : j > 15 ? 0 : 6.2 * sqrt(max(0, 1 - (y / 6.4) ** 2)); for (let i = -floor(q); i <= q; i++) if (j === 4 || j >= 15) px(8 + o + i, j, j > 15 ? RED[3] : OAK[2]); else glow(8 + o + i, j, pick(r, 1 - hypot(i, y) / 9 - (abs(i) === 3 ? .15 : 0), i, j, .3), .42) } }, { rim: 0 })))
    d.fl = [R('c83c28 f47c2c ffc044 fff4b8')].map(r => Array.from({ length: 6 }, (_, f) => [[9, 13], [5, 7]].map(([w, h]) => spr(w, h, () => { const a = f / 6 * TAU; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const k = (h - y) / h, cx = w / 2 - .5 + sin(a + k * 5) * k * w * .16, hw = (k < .3 ? .6 + k * 1.3 : (1 - k) * 1.42) * w * .42, q = abs(x - cx) / max(.1, hw); if (q < 1 && k < .85 + .15 * sin(a * 2)) glow(x, y, r[max(0, min(3, (1 - q) * 1.8 + (1 - k) * 2.2 | 0))], .8) } }, { rim: 0, out: 0 }))))[0]
    d.puff = [2, 3, 4, 6, 8].map(r => spr(r * 2 + 3, r * 2 + 3, () => { for (let y = -r; y <= r; y++) for (let x = -r; x <= r; x++) if (hypot(x, y) + (hs(x, y + r) - .5) < r) px(r + 1 + x, r + 1 + y, pick(R('54467e 7a6498 a488ac d0b0b8'), .55 - (x + y) / r * .35, x + 9, y + 9, .5)) }, { rim: 0, out: 0 }).c)
    d.sails = Array.from({ length: 10 }, (_, f) => spr(47, 47, () => { for (let q = 0; q < 4; q++) { const a = f / 10 * PI / 2 + q * PI / 2; for (let i = 0; i < 22; i += .5) { px(23 + cos(a) * i, 23 + sin(a) * i, C('8c6c98')); if (i > 5) for (let k = 1; k < 5; k++) if (i % 4 < 3) px(23 + cos(a) * i - sin(a) * k, 23 + sin(a) * i + cos(a) * k, C(k < 3 ? 'c49cb0' : 'a07ca4')) } } }, { rim: 0, out: 0 }).c)
    d.cat = [0, 1, 2, 3].map(f => spr(20, 16, () => { art(3, 4, ['3.3.......', '3333......', '3e3e.....', '3333333...', '.33333333.', '.333333333', '.333333333', '.333333333', '.33.333.33'], { 3: C('2a1c44') }); glow(4, 6, GOLD[3], .5); glow(6, 6, GOLD[3], .5); for (let i = 0; i < 6; i++) px(12 + i * .7 + (i > 2 ? [0, 1, 2, 1][f] * .6 : 0), 11 - i * [1, 1.2, .8, .6][f], C('2a1c44')) }, { rim: .45 }))
    const bell = (w, r) => [-2, -1, 0, 1, 2].map(t => spr(w + 10, w + 5, () => { for (let j = 0; j < w; j++) { const q = j > w - 3 ? w / 2 : 1.5 + (w / 2 - 2.5) * Math.pow(j / w, .6), o = t * j * .22; for (let i = -q; i <= q; i++) px((w >> 1) + 5 + o + i, 1 + j, pick(r, .9 - (i + q) / (q * 2 + 1) * .7, i, j, .2)) } rect((w >> 1) + 4 + t * w * .3, w + 1, 2, 2, r[1]) }, { rim: 0 }).c); d.bell = [bell(11, GOLD), bell(9, GOLD)]
    yield
    // slingers: touw vast, vlaggen los; en het geknapte beeld
    for (const p of props) if (p.kind === 'bunting') { const a = p.x - p.w / 2, n = max(1, round(p.w / 156)), y = x => { const u = ((x - a) / p.w * n) % 1; return 222 + 4 * 15 * u * (1 - u) }; const G = H.mk(p.w + 2, 40); G.fillStyle = '#2a1a38'; for (let i = 0; i <= p.w; i++) G.fillRect(i, y(a + i) - 212 | 0, 1, 1); G.fillStyle = '#7a5a68'; for (let i = 0; i <= p.w; i += 3) G.fillRect(i, y(a + i) - 212 | 0, 1, 1)
      p.rope = G.canvas; p.items = []; for (let i = 8, q = 0; i < p.w - 6; i += 12, q++) p.items.push({ x: a + i, y: y(a + i) | 0, l: q % 4 === 2 ? 1 + (q >> 2) % 4 : 0, c: q % 5, ph: hs(q, p.x) * 6 })
      const S = spr(p.w + 20, 90, () => { for (const [x0, s] of [[10, 1], [p.w + 10, -1]]) { let x = x0, yy = 10; for (let i = 0; i < 78; i++) { x += s * max(0, .5 - i * .008); yy += 1; px(x, yy, C('7a5a68')); if (i % 11 === 6) { const r = CANDY[i / 11 % 5 | 0]; for (let j = 0; j < 8; j++) for (let k = 0; k < 7 - abs(j - 3) * 1.6; k++) px(x + (s > 0 ? 1 + k : -1 - k), yy + j - 3, r[k > 2 ? 2 : 3]) } } } }, { rim: 0 }); p.torn = S.c }
    yield
    // voorgrond: donker, met een maanrandje, schuift sneller
    const DK = R('0c0c20 12142c 1a1e3c 262c50 3a4268 58628a'), fw = VW + (W - VW) * 1.25 | 0
    d.front = strips(canv(fw, 64, () => { const r = H.rng(77); for (let x = 0; x < fw; x++) { const wx = x / 1.25 + 60, wild = 1 - cob(wx), h = 5 + wild * (5 + n1(x * .03, 3) * 9) + n1(x * .4, 2) * 5 * wild + (wild < .5 ? n1(x * .02, 9) * 3 : 0); for (let j = 0; j < h; j++) px(x, 63 - j, pick(DK, .15 + j / h * .45 + (hs(x, j) - .5) * .1, x, j)) }
      for (let x = 10; x < fw; x += 46 + r() * 90) { const wx = x / 1.25 + 60, wild = 1 - cob(wx); if (wild > .5) stamp(bush(50 + r() * 50 | 0, 26 + r() * 18 | 0, x | 0, DK), x | 0, 64 - 22 - r() * 6 | 0); else if (r() < .55) { const w = 44; for (let i = 0; i < w; i++) for (let j = 0; j < 10; j++) px(x + i, 54 + j, DK[j < 1 ? 5 : j < 2 ? 4 : i % 11 === 0 ? 0 : 2]); stamp(bush(w - 2, 18, x | 0, DK, x % 2 ? RED.map(c => mix(c, DK[1], .45)) : GOLD.map(c => mix(c, DK[1], .5))), x + 1 | 0, 38) } }
      for (const [a, z] of [[330, 470], [700, 800], [2120, 2230]]) { for (const y of [34, 48]) for (let x = a; x < z; x++) { px(x, y, DK[5]); px(x, y + 1, DK[3]); px(x, y + 2, DK[2]); px(x, y + 3, DK[1]) } for (let x = a + 4; x < z; x += 17) for (let j = 0; j < 40; j++) for (let i = 0; i < 7; i++) if (j > 3 || abs(i - 3) <= j) px(x + i, 24 + j, DK[i === 0 || j < 4 && i < 4 ? 5 : i > 4 ? 1 : 3]) } }))
    d.leaf = spr(210, 96, () => { const r = H.rng(5), tips = []; branch(-6, 6, .12, 78, 9, r, DK, 1, tips); branch(-6, 30, -.1, 40, 7, r, DK, 1, tips); for (let i = 0; i < 26; i++) { const x = r() * 180, y = r() * (64 - x * .3); crown(x | 0, y | 0, 17, 10, DK, i) } }, { rim: .12, out: 0 }).c
    yield
    // gloed bij alarm, van onder naar boven
    { const g = H.mk(VW, 150), gr = g.createLinearGradient(0, -60, 0, 150); gr.addColorStop(0, 'rgba(180,40,30,0)'); gr.addColorStop(1, 'rgba(232,76,36,.62)'); g.fillStyle = gr; g.fillRect(0, 0, VW, 150); d.haze = g.canvas }
    d.flies = Array.from({ length: 46 }, (_, i) => ({ x: i < 24 ? rnd() * 330 : i < 30 ? 500 + rnd() * 170 : 1690 + rnd() * 380, y: 212 + rnd() * 82, p: rnd() * 6, s: .5 + rnd() * .9 }))
    d.conf = Array.from({ length: 34 }, (_, i) => ({ x: rnd(), y: rnd(), s: rnd(), c: ['#ffc648', '#f0835c', '#94d0a8', '#9cc0ec', '#d08ca8'][i % 5] }))
    { const T = (w, h, n, f, big) => spr(w, h, () => { const r = H.rng(big ? 5 : 8); for (let i = 0; i < n; i++) { const u = (i + r() * .8) / n * (w - 16) + 4 | 0, b = h - r() * (big ? 11 : 9) - (i + f & 1) * (big ? 2 : 1) | 0, ph = r() * 9 | 0, fork = big && r() < .3, c = C('241636'), m = C('4a2438')
      if (big) { rect(u, b - 13, 6, 14, c); rect(u, b - 13, 2, 14, m); rect(u + 1, b - 17, 4, 4, c); rect(u - 1, b - 18, 8, 1, c); rect(u + 1, b - 21, 4, 3, m); line(u + 6, b - 8, u + 8, b - 24, m) } else { rect(u, b - 4, 3, 5, c); px(u + 1, b - 5, c); px(u + 3, b - 5, m); px(u + 3, b - 6, m) }
      if (fork) { rect(u + 6, b - 27, 5, 1, IRON[3]); for (const q of [6, 8, 10]) rect(u + q, b - 31, 1, 4, IRON[4]); continue }
      const fw = big ? 9 : 5, fh = big ? 13 : 7, a = (f + ph) / 4 * TAU; for (let y = 0; y < fh; y++) for (let x = 0; x < fw; x++) { const k = (fh - y) / fh, cx = fw / 2 - .5 + sin(a + k * 5) * k * fw * .16, hw = (k < .3 ? .6 + k * 1.3 : (1 - k) * 1.42) * fw * .42, q = abs(x - cx) / max(.1, hw); if (q < 1 && k < .9) glow(u + (big ? 4 : 1) + x, b - (big ? 35 : 13) + y, R('c83c28 f47c2c ffc044 fff4b8')[max(0, min(3, (1 - q) * 1.8 + (1 - k) * 2.2 | 0))], .75) } } }, { rim: 0, out: 0 })
      d.mobA = [0, 1, 2, 3].map(f => T(330, 26, 21, f)); d.mobB = [0, 1, 2, 3].map(f => T(300, 56, 11, f, 1)) }
    // het scherm heeft in de lichtlaag een lichtere baan op de plek van de schacht (x 30..74): die halen we weg
    { const g = H.mk(48, 150), im = g.createImageData(48, 150), sm = (a, b, v) => { v = max(0, min(1, (v - a) / (b - a))); return v * v * (3 - 2 * v) }; for (let y = 0; y < 150; y++) for (let x = 0; x < 48; x++) { const X = 28 + x + .5, Y = 86 + y + .5, s = sm(30, 40, X) * (1 - sm(64, 74, X)) * (1 - sm(92, 230, Y)) * sm(86, 112, Y) * .35, i = (y * 48 + x) * 4; im.data[i + 3] = (1 - 1 / (1 + s)) * 255 } g.putImageData(im, 0, 0); d.col = g.canvas }
    return d
  }
  let job = null
  const ready = () => { job ||= bake(); let q; do q = job.next(); while (!q.done); D = q.value } // nu meteen afmaken
  const nibble = () => { if (D) return; const q = (job ||= bake()).next(); if (q.done) D = q.value; else setTimeout(nibble, 15) }
  // ---------- per beeld ----------
  const mod = (a, n) => ((a % n) + n) % n
  let cam = 0, ST = { alarm: 0, broken: {} }, nL = 0, env = null
  // De lichtlaag dekt lichten af langs de gangen van de kerker. Alleen op deze hoogtes gebeurt dat niet, dus schuiven we ze daarheen.
  const SAFE = [98, 168, 236, 302]
  const light = (x, y, r, col, p) => { x -= cam; if (x < -r * .8 || x > VW + r * .8 || nL >= 34) return; let b = 0; for (const s of SAFE) if (abs(s - y) < abs(b - y)) b = s; nL++; H.light(x, b, r, col, p) }
  const WARM = [1, .66, .32], strip = (c, e, L, off, y) => { for (const s of L) { const x = s.x - off; if (x > VW || x + s.w < 0) continue; c.drawImage(s.c, x, y + s.y); if (e && s.e) e.drawImage(s.e, x, y + s.ly) } }
  const isB = p => ST.broken && ST.broken[p.id] !== undefined && ST.broken[p.id] !== false && ST.broken[p.id] !== null
  const shade = (c, e, v, ox, oy, t, seed) => { // schim achter een raam
    const [wx, wy, w, h] = v, q = hs(seed, 5); if (w < 11 || q < .35) return; const X = wx + ox, Y = wy + oy, m = mod(t * (.05 + q * .06) + q * 7, 1), sw = m < .5 ? m * 2 : 2 - m * 2, hop = ST.alarm > .5 ? abs(sin(t * 9 + seed)) * 2 : 0, cx = X + 1 + floor(sw * (w - 3)), top = Y + h * .38 - hop | 0
    const box = (x, y, bw, bh) => { const a = max(X, x), b = min(X + w, x + bw), u = max(Y, y), z = min(Y + h, y + bh); if (b > a && z > u) { c.fillRect(a, u, b - a, z - u); e.fillRect(a, u, b - a, z - u) } }
    c.fillStyle = '#3a1630'; e.fillStyle = '#0c0408'; { const u = w > 14 ? 4 : 3; box(cx - u, top + 7, u * 2 + 1, 30); box(cx - u + 1, top + 6, u * 2 - 1, 1) }; box(cx - 2, top + 2, 5, 5); box(cx - 4, top + 1, 9, 1); box(cx - 2, top - 2, 5, 3)
  }
  const puffs = (c, x, y, t, s) => { for (let i = 0; i < 6; i++) { const k = mod(t * .075 + i / 6 + s, 1), im = D.puff[min(4, k * 5 | 0)]; c.globalAlpha = k > .7 ? (1 - k) * 1.6 : .55; c.drawImage(im, x + k * 26 + sin(k * 7 + i) * 3 - im.width / 2 | 0, y - k * 46 - im.height / 2 | 0) } c.globalAlpha = 1 }
  const drawBunting = (c, e, p, t) => {
    const x0 = p.x - p.w / 2 - cam; if (isB(p)) return c.drawImage(p.torn, x0 - 10, 212)
    c.drawImage(p.rope, x0, 212)
    for (const q of p.items) { const x = q.x - cam; if (x < -10 || x > VW + 10) continue; const w = sin(t * 1.7 + q.ph * .2 + q.x * .02)
      if (q.l) { const s = D.lamp[q.l - 1][w > .4 ? 2 : w < -.4 ? 0 : 1]; c.drawImage(s.c, x - 8, q.y); e.drawImage(s.e, x - 8, q.y) } else c.drawImage(D.flag[q.c][mod(t * 5 + q.ph, 4) | 0], x - 5, q.y) }
    for (let i = 0; i < p.items.length; i++) if (p.items[i].l && i % 8 === 2) light(p.items[i].x + 24, 236, 86, [1, .68, .4], .34 * (1 - ST.alarm * .3))
  }
  const drawProp = (c, e, p, camX = cam, t = H.t) => {
    if (!D) ready(); cam = round(camX); const x = p.x - cam; if (x + p.w / 2 < -70 || x - p.w / 2 > VW + 70) return
    if (p.kind === 'bunting') return drawBunting(c, e, p, t)
    const br = isB(p), al = ST.alarm, fk = .92 + .08 * sin(t * 9 + p.x) * sin(t * 5.3)
    if (p.kind === 'cave') { const X = x - 75, k = .5 + .5 * sin(t * 1.3); c.drawImage(D.cave.c, X, FL - 88); if (D.cave.e) { e.globalAlpha = .6 + k * .4; e.drawImage(D.cave.e, X, FL - 88); e.globalAlpha = 1 }
      if (mod(t, 5.3) > .18) for (const [a, b] of [[8, 34], [-14, 41]]) if (mod(t + a, 7) > 2) { c.fillStyle = e.fillStyle = '#ffd45c'; for (const o of [0, 4]) { c.fillRect(x + a + o, FL - b, 2, 2); e.fillRect(x + a + o, FL - b, 2, 2) } }
      for (let i = 0; i < 3; i++) { const q = mod(t * .55 + i * .37, 1); c.fillStyle = e.fillStyle = '#7cf0a8'; const dy = q * q * 44 | 0; c.fillRect(x - 13 + i * 13, FL - 46 + dy, 1, 2 + (q > .4 ? 1 : 0)) }
      light(p.x, 302, 92, [.35, 1, .66], .62 + k * .12); light(p.x - 48, 302, 46, [.35, 1, .7], .2); return }
    const S = p.S; if (!S) return; if (p.kind === 'pie' && ST.broken?.table_pie !== undefined && ST.broken.table_pie !== false) return // tafel om: taart ligt eronder
    const q = br ? S.b : S.a, age = br ? t - ST.broken[p.id] : 9, hop = age >= 0 && age < .25 ? round(sin(age * 60) * 2) : 0, X = x - (q.w >> 1) + hop, Y = p.y - q.h + 1
    c.drawImage(q.c, X, Y); if (q.e) { e.globalAlpha = p.kind === 'lantern' ? fk : 1; e.drawImage(q.e, X, Y); e.globalAlpha = 1 }
    if (p.kind === 'lantern' && !br) light(p.x, 236, 112, WARM, .82 * fk)
    if (p.kind === 'pie' && !br) { for (let i = 0; i < 3; i++) { const k = mod(t * .4 + i / 3, 1), sx = x - 5 + i * 5 + round(sin(k * 6 + i * 2) * 2), sy = p.y - 17 - k * 17 | 0; c.globalAlpha = (1 - k) * .75; c.fillStyle = '#fff0dc'; c.fillRect(sx, sy, 1, 3); c.fillRect(sx + (i & 1 ? 1 : -1), sy + 3, 1, 2) } c.globalAlpha = 1; const g = mod(t, 2.6); if (g < .4) { c.fillStyle = e.fillStyle = '#fff6c0'; const r = g < .13 || g > .27 ? 1 : 3; for (const u of [c, e]) { u.fillRect(x + 7 - r, p.y - 12, r * 2 + 1, 1); u.fillRect(x + 7, p.y - 12 - r, 1, r * 2 + 1) } } }
    if (p.kind === 'house') {
      if (!br) { S.wins.forEach((v, i) => shade(c, e, v, X, Y, t, i * 7 + p.x)); if (S.stack) puffs(c, X + S.stack[0], Y + S.stack[1] - 4, t, p.x * .01) }
      if (p.id === 'house_ben' && !br) { for (const o of [22, 29]) { const f = D.fl[(t * 10 + o) % 6 | 0][0]; c.drawImage(f.c, x + 8 + o - 4, FL - 14); e.drawImage(f.e, x + 8 + o - 4, FL - 14) } for (let i = 0; i < 5; i++) { const k = mod(t * .7 + i * .21, 1); c.fillStyle = e.fillStyle = k < .5 ? '#ffd86a' : '#f07830'; const a = x + 26 + sin(i * 9 + k * 4) * 12 | 0, b = FL - 12 - k * 30 | 0; c.fillRect(a, b, 1, 1); e.fillRect(a, b, 1, 1) } light(p.x + 20, 302, 84, [1, .5, .2], .8 * fk) }
      if (p.id === 'house_truus') { if (!br) light(p.x - 30, 302, 62, WARM, .45); const f = D.cat[mod(t * .9, 9) < 2 ? t * 5 % 4 | 0 : 0]; c.drawImage(f.c, x + 24, FL - 152); e.drawImage(f.e, x + 24, FL - 152) }
      if (p.id === 'house_pip') { const sw = al > .4 ? sin(t * 8) * 2.4 : sin(t * 1.3) * .8; c.drawImage(D.bell[0][max(0, min(4, round(2 + sw)))], x - 10, FL - 193); line2(c, x, FL - 250, 14); for (let i = 0; i < 22; i++) { const o = sin(i * .45 - t * 6) * i * .11, h = 11 - i * .12; c.fillStyle = cos(i * .45 - t * 6) > .2 ? '#e0584c' : '#a02e40'; c.fillRect(x + 1 + i, FL - 250 + o | 0, 1, h); if (i > 5 && i < 15) { c.fillStyle = '#ffc648'; c.fillRect(x + 1 + i, FL - 246 + o + (i > 7 && i < 13 ? -2 : 2) | 0, 1, i > 7 && i < 13 ? 5 : 1) } } if (!br) { light(p.x, 168, 90, [1, .8, .5], .4); light(p.x - 60, 236, 70, WARM, .4); light(p.x + 60, 236, 70, WARM, .4) } }
      if (p.id === 'house_bas') { const sw = al > .4 ? sin(t * 10) * 2.4 : 0; c.drawImage(D.bell[1][max(0, min(4, round(2 + sw)))], x - 9, FL - 148); if (!br) light(p.x, 302, 78, [.8, .62, 1], .45) }
      if (p.id === 'house_harm' && !br) light(p.x, 302, 80, WARM, .45); if (p.id === 'house_mira' && !br) light(p.x, 168, 60, WARM, .4)
    }
    if (p.kind === 'stall' && !br) { light(p.x, 236, 60, WARM, .5); const s = D.lamp[p.id === 'stall_hats' ? 1 : 2][1 + (sin(t * 1.4 + p.x) > .6 ? 1 : 0)]; c.drawImage(s.c, x + 34, FL - 60); e.drawImage(s.e, x + 34, FL - 60) }
  }
  const line2 = (c, x, y, h) => { c.fillStyle = '#ffc648'; c.fillRect(x, y - 2, 1, h + 4); c.fillStyle = '#fff0a0'; c.fillRect(x - 1, y - 4, 3, 2) }
  const setEnv = a => { if (!env) env = { bloom: .85, relief: .7, water: 0, rays: 0, dust: .25, fogAmt: 0, vignette: .34, sat: 1.05, contrast: 1, ambient: [], sky: [], fog: [], grade: [], moon: { x: MOON.x, y: MOON.y } }
    const q = [.92 - a * .08, .88 - a * .24, 1.1 - a * .4], l = q[0] * .3 + q[1] * .55 + q[2] * .15; for (let i = 0; i < 3; i++) { env.ambient[i] = q[i]; env.sky[i] = (q[i] + (l - q[i]) * .4) * .88; env.grade[i] = [1.02 + a * .05, 1 - a * .03, 1.02 - a * .06][i]; env.fog[i] = [.34 + a * .2, .26, .56 - a * .3][i] } H.env = env }
  H.village = { W, FLOOR: FL, props, caveLip: 2002,
    spots: { start: 110, harm: 470, ben: 700, truus: 1040, mira: 1130, bas: 1654, pip: { x: 1430, y: 282 }, cave: 1968, end: 2040 },
    init() { if (!H.q.has('manual')) setTimeout(nibble, 600) }, // rustig vooraf bakken; wie eerder tekent krijgt het direct
    get ready() { return !!D },
    draw(c, e, camX, t, st) {
      if (!D) ready(); ST = st || ST; cam = round(max(0, min(W - VW, camX))); nL = 0; const d = D, a = max(0, min(1, ST.alarm || 0)); setEnv(a); c.globalAlpha = e.globalAlpha = 1
      if (a < 1) c.drawImage(d.sky, 0, 0); if (a > 0) { c.globalAlpha = a; c.drawImage(d.red, 0, 0); c.globalAlpha = 1 } e.drawImage(d.skyE, MOON.x - 30, MOON.y - 30)
      for (const s of d.stars) { const q = sin(t * s.s + s.p); if (q < 0 || a > .7) continue; c.fillStyle = q > .6 ? '#ffffff' : '#c0b8ec'; c.fillRect(s.x, s.y, 1, 1); if (s.big && q > .75) { c.globalAlpha = .55; c.fillRect(s.x - 1, s.y, 3, 1); c.fillRect(s.x, s.y - 1, 1, 3); c.globalAlpha = 1 } }
      c.globalAlpha = 1 - a * .45; for (const [im, v, p] of d.clouds) { const x = floor(mod(t * v - cam * p, VW)); c.drawImage(im, x, 0); if (x) c.drawImage(im, x - VW, 0) } c.globalAlpha = 1
      strip(c, null, d.p1, round(cam * .12), 134); const o2 = round(cam * .3); strip(c, null, d.p2, o2, 134); { const m = d.mill, x = m[0] - o2; if (x > -30 && x < VW + 30) c.drawImage(d.sails[mod(t * (4 + a * 8), 10) | 0], x - 23, 134 + m[1] - 25) }
      // fakkels in de verte: een sliert over de akkers, daarna een meute achter de huizen
      if (a > 0) { c.globalAlpha = a * .8; c.drawImage(d.haze, 0, 152); c.globalAlpha = 1
        c.globalAlpha = e.globalAlpha = a; for (let i = 0, x = mod(t * 7 - o2, 330) - 330 | 0; x < VW; x += 330, i++) { const q = d.mobA[t * 8 + i & 3]; c.drawImage(q.c, x, 184); e.drawImage(q.e, x, 184) } c.globalAlpha = e.globalAlpha = 1 }
      const o3 = round(cam * .6); strip(c, a > 0 ? e : null, d.p3, o3, 150)
      if (a > .3) { c.globalAlpha = e.globalAlpha = min(1, (a - .3) * 2); for (let i = 0, x = mod(t * 20 - o3, 300) - 300 | 0; x < VW; x += 300, i++) { const q = d.mobB[t * 8 + i & 3]; c.drawImage(q.c, x, FL - 62); e.drawImage(q.e, x, FL - 62) } c.globalAlpha = e.globalAlpha = 1 }
      strip(c, a > 0 || cam > 1300 ? e : null, d.world, cam, 0)
      for (const p of props) if (p.kind === 'house') drawProp(c, e, p, cam, t)
      for (const p of props) if (p.kind === 'bunting') drawProp(c, e, p, cam, t)
      for (const p of props) if (p.kind !== 'house' && p.kind !== 'bunting') drawProp(c, e, p, cam, t)
      // feestsnippers boven het plein
      if (a < .6 && cam > 560 && cam < 1640) for (const q of d.conf) { const y = mod(q.y * 150 + t * (9 + q.s * 9), 150), x = 1180 + q.x * 470 + sin(t * 1.4 + q.s * 9) * 7 - cam; if (sin(t * 5 + q.s * 20) < -.5) continue; c.fillStyle = q.c; c.fillRect(x | 0, 150 + y | 0, q.s > .5 ? 2 : 1, 1) }
      if (a > .5) { const k = (a - .5) * (.75 + .12 * sin(t * 11) * sin(t * 6.1)); light(cam + 90, 302, 170, [1, .32, .14], k); light(cam + 330, 236, 170, [1, .3, .12], k * .7); light(cam + 560, 302, 170, [1, .32, .14], k) }
    },
    drawFront(c, e, camX, t, st) {
      if (!D) ready(); ST = st || ST; cam = round(max(0, min(W - VW, camX))); const d = D, a = ST.alarm || 0; c.globalAlpha = e.globalAlpha = 1
      if (d.lipX - cam < VW) c.drawImage(d.lip, d.lipX - cam, FL - 110)
      for (const q of d.flies) { const g = sin(t * (1 + q.s) + q.p * 3); if (g < .05) continue; const x = q.x + sin(t * .4 * q.s + q.p) * 16 - cam | 0, y = q.y + sin(t * .7 + q.p * 2) * 6 | 0; if (x < 0 || x > VW) continue; c.fillStyle = e.fillStyle = '#e4ff8c'; c.fillRect(x, y, 1, 1); e.fillRect(x, y, 1, 1); if (g > .6) { c.globalAlpha = e.globalAlpha = .4; for (const u of [c, e]) { u.fillRect(x - 1, y, 3, 1); u.fillRect(x, y - 1, 1, 3) } c.globalAlpha = e.globalAlpha = 1 } }
      if (a > .3) for (let i = 0; i < 22; i++) { const k = mod(t * (.1 + H.hash(i) * .12) + H.hash(i + 9), 1), x = mod(H.hash(i + 30) * 900 + sin(t + i) * 12 + k * 50 - cam, 700) - 30 | 0; if (i / 22 > a) break; c.fillStyle = e.fillStyle = k < .4 ? '#ffc060' : k < .7 ? '#f07030' : '#a03828'; c.fillRect(x, 320 - k * 230 | 0, 1, 1); e.fillRect(x, 320 - k * 230 | 0, 1, 1) }
      strip(c, null, d.front, round(cam * 1.25), VH - 64)
      const b = round(cam * 1.25); if (b < 214) c.drawImage(d.leaf, -b - 2, -4); if (b > 1800 - 230) { const x = 1800 - b + VW - 210; if (x < VW) { c.save(); c.scale(-1, 1); c.drawImage(d.leaf, -x - 210, -4); c.restore() } }
      if (H.gl?.info?.mode !== '2d') c.drawImage(d.col, 28, 86)
    },
    drawProp
  }
})()
