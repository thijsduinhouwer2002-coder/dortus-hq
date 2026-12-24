'use strict'
/*WERKER*/
// Diepte en leven in de kerker: het uitzicht achter de gangen (een blikvanger per hoofdstuk), de donkere voorgrond, en alles wat op Gloop reageert.
// Bakken gebeurt in 32-bakker.js op de achtergrond; hier staat hoe het eruitziet en wat er elk beeld beweegt. Leest alleen H.S en gebeurtenissen.
;(() => {
  const K = H.dungeon.kit, { Buf, P, pick, vn, h2, bay, ramp, css, cell, SPANS, L } = K, W = 640, R = Math.round, F = Math.floor, PI = Math.PI, { sin, cos, abs, min, max, hypot, pow, sqrt } = Math, cl = H.clamp
  const VX = 50, VY = 98, VW = 456, VH = 204, mix = (a, b, k) => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k]
  // ---------- schildergereedschap: bol en buis met licht van linksboven ----------
  const lit = (nx, ny, nz) => .30 + .62 * max(0, nx * -.55 + ny * -.62 + nz * .56)
  const ell = (b, cx, cy, rx, ry, r, o = {}) => { for (let y = F(cy - ry); y <= cy + ry; y++) for (let x = F(cx - rx); x <= cx + rx; x++) { const a = (x + .5 - cx) / rx, c = (y + .5 - cy) / ry, q = a * a + c * c; if (q > 1 || o.clip?.(x, y)) continue; let v = o.flat ?? lit(a, c, sqrt(1 - q)); v += (o.add || 0) + (o.n ? (vn(x / 5, y / 5 + 9) - .5) * o.n : 0); const col = pick(r, v, x, y, .4); b.set(x, y, col); if (o.e) o.e.set(x, y, col, o.ea) } }
  const tube = (b, x0, y0, x1, y1, r0, r1, r, o = {}) => { const dx = x1 - x0, dy = y1 - y0, l = dx * dx + dy * dy || 1, m = max(r0, r1); for (let y = F(min(y0, y1) - m); y <= max(y0, y1) + m; y++) for (let x = F(min(x0, x1) - m); x <= max(x0, x1) + m; x++) { const t = cl(((x + .5 - x0) * dx + (y + .5 - y0) * dy) / l, 0, 1), a = x + .5 - x0 - dx * t, c = y + .5 - y0 - dy * t, w = r0 + (r1 - r0) * t, d = hypot(a, c) / w; if (d > 1) continue; const v = lit(a / w, c / w, sqrt(1 - d * d)) + (o.add || 0) + (o.n ? (vn(x / 4, y / 4) - .5) * o.n : 0), col = pick(r, v, x, y, .4); b.set(x, y, col); if (o.e) o.e.set(x, y, col, o.ea) } }
  const snake = (b, pts, r0, r1, r, o) => { const n = pts.length - 1; for (let i = 0; i < n; i++) tube(b, ...pts[i], ...pts[i + 1], H.lerp(r0, r1, i / n), H.lerp(r0, r1, (i + 1) / n), r, o) }
  const rim = (b, col, k, side = 1) => { const { w, h, d } = b, s = d.slice(), on = (x, y) => x >= 0 && y >= 0 && x < w && y < h && s[(y * w + x) * 4 + 3] > 200; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (on(x, y)) { const i = (y * w + x) * 4, u = !on(x, y - 1) || !on(x + side, y), z = !on(x - side, y) || !on(x, y + 1); if (u) { d[i] += (col[0] - d[i]) * k; d[i + 1] += (col[1] - d[i + 1]) * k; d[i + 2] += (col[2] - d[i + 2]) * k } else if (z) { d[i] *= .55; d[i + 1] *= .55; d[i + 2] *= .62 } } }
  const nb = (w = VW, h = VH, x = VX, y = VY) => new Buf(x, y, w, h)
  // ---------- uitzicht per hoofdstuk: V[naam](achter, ding, gloed) ----------
  const FAR = { crypt: ramp('120d2a 1b1540 2a2158 3b2f70 52428a 7560a8'), fungal: ramp('0a1a30 0f2a42 164056 1f5c68 30807c 5cb098'), frost: ramp('12203e 1b3158 284a7a 3a679c 5a90c0 94c8e4'), forge: ramp('1a0c18 301420 4c1e26 702e2a a04a30 e0843c'), moon: ramp('0c0a28 151240 221c5e 362c80 5444a8 8878d8') }
  const V = {
    crypt (a, b, e) {
      for (let y = VY; y < VY + VH; y++) for (let x = VX; x < VX + VW; x++) { // zuilenhal in de mist
        const c1 = abs(((x + 14) % 46) - 23), c2 = abs(((x + 40) % 74) - 37), lane = (y - 92) % 68; let v = .34 - abs(x - 310) / 420 - (y - 98) / 900 + (vn(x / 30, y / 14) - .5) * .16
        if (c1 > 17) v -= .13; if (c1 > 17 && c1 < 19) v += .08; if (c2 > 29) v -= .26 - (c2 < 31 ? .16 : 0); if (lane < 24 && c2 > 22 + lane * .3) v -= .12; a.set(x, y, pick(FAR.crypt, v, x, y, .6)) }
      const B = ramp('32264e 5a4a80 8a7aac bfaec8 ecdfd8 fffaf0'), D = ramp('0c0820 140e30'), C = P.crypt.cloth, X = 310
      // zittende reus: ribben, armen, bekken
      tube(b, X, 172, X, 262, 5.5, 6, B, { n: .3 }); for (let y = 176; y < 256; y += 8) b.rect(X - 7, y, 14, 2, B[1])
      for (const s of [-1, 1]) for (let i = 5; i >= 0; i--) { const y = 180 + i * 10, w = 44 - i * 3.4; const pt = []; for (let k = 0; k <= 9; k++) { const t = k / 9; pt.push([X + s * (4 + sin(t * 2.2) * w), y - 5 * sin(t * 2.6) + t * t * 9]) } snake(b, pt.map(q => [q[0], q[1] + 2]), 2.2, 1.6, D); snake(b, pt, 2.3, 1.5, B, { add: .06 }) }
      for (const s of [-1, 1]) { ell(b, X + s * 56, 176, 11, 8, B); tube(b, X + s * 58, 178, X + s * 64, 236, 5, 4, B, { n: .2 }); ell(b, X + s * 64, 238, 7, 6, B); tube(b, X + s * 64, 240, X + s * 54, 262, 4, 3.4, B)
        ell(b, X + s * 15, 260, 17, 12, B, { n: .2 }); ell(b, X + s * 16, 262, 7, 5, D); tube(b, X + s * 20, 272, X + s * 66, 268, 6, 5.5, B); ell(b, X + s * 68, 269, 9, 8, B); tube(b, X + s * 69, 275, X + s * 67, 300, 5, 5, B)
        for (let k = 0; k < 4; k++) snake(b, [[X + s * (52 + k * 5), 259], [X + s * (55 + k * 6), 264], [X + s * (57 + k * 6), 272]], 2.2, 1.7, B) }
      // schedel met hoge hoed: de allereerste held
      for (const s of [-1, 1]) tube(b, X + s * 10, 163, X + s * 48, 170, 3, 4, B)
      ell(b, X, 133, 27, 21, B, { n: .16 }); ell(b, X - 14, 143, 11, 8, B); ell(b, X + 14, 143, 11, 8, B); ell(b, X, 152, 17, 10, B, { add: -.08 })
      for (const s of [-1, 1]) { ell(b, X + s * 11, 136, 8, 7, D, { flat: .2 }); ell(b, X + s * 11, 131, 9, 3, B, { add: .05 }) } b.spr(X - 3, 143, ['..00..', '.0000.', '00..00'], { 0: D[0] })
      for (let i = -13; i <= 13; i++) { const q = (i + 14) % 5; for (let j = 0; j < 8; j++) b.set(X + i, 150 + j - (abs(i) > 9 ? 1 : 0), q === 0 || j === 3 ? D[1] : pick(B, .85 - abs(i) / 40 - j * .03, i, j, .2)) }
      ell(b, X, 121, 47, 5.5, C, { add: -.05 }); for (let y = 96; y < 119; y++) for (let i = -26; i <= 26; i++) b.set(X + i, y, pick(C, .55 - i / 60 - (y < 112 ? 0 : .4), i, y, .4)); b.rect(X - 26, 114, 53, 3, K.GOLD[2]); b.rect(X - 26, 114, 26, 1, K.GOLD[4])
      // hopen schedels en hoeden aan zijn voeten
      const r = H.rng(5); for (let j = 0; j < 4; j++) for (let x = 172; x < 236 - j * 5; x += 9) { const y = 288 - j * 7 + F(r() * 3); r() < .75 ? b.spr(x + j * 2, y, K.SKULL, { 0: D[1], 2: B[1], 3: B[2], 4: B[3] }) : b.spr(x + j * 2, y, K.HAT, { 1: C[1], 2: C[2], 3: C[3] }) }
      rim(b, [150, 160, 240], .5); for (let y = 112; y < 178; y++) for (let x = 250; x < 370; x++) { const d = hypot((x - X) / 64, (y - 138) / 40); if (d < 1) e.set(x, y, [130, 130, 230], .20 * (1 - d)) }
      return { eyes: [[X - 11, 137], [X + 11, 137]] }
    },
    fungal (a, b, e) {
      const sh = (x, y, cx, top, w, h, base) => { const u = (x - cx) / w; if (abs(u) < 1 && y > top && y < top + h * sqrt(1 - u * u) * 1 && y < top + h) return y > top + h * (1 - sqrt(1 - u * u)) ? 1 : 0; return abs(x - cx) < w * .16 && y >= top + h - 1 && y < base ? 2 : 0 }
      for (let y = VY; y < VY + VH; y++) for (let x = VX; x < VX + VW; x++) { let v = .56 - (y - 98) / 640 + (vn(x / 26, y / 12) - .5) * .2 + max(0, 1 - hypot(x - 238, (y - 150) * 1.3) / 150) * .22
        for (const [cx, t, w, h, d] of [[120, 130, 30, 16, .1], [380, 120, 40, 20, .1], [330, 190, 26, 14, .14], [430, 196, 34, 18, .15], [150, 200, 30, 16, .16], [90, 262, 26, 14, .18], [400, 258, 34, 16, .2], [330, 262, 22, 12, .16]]) { const q = sh(x, y, cx, t, w, h, 302); if (q) v = v - d - (q === 1 ? (y - t) / h * .06 : .04) }
        a.set(x, y, pick(FAR.fungal, v, x, y, .6)) }
      const C = ramp('2e1044 58226c 88398a b85fa2 dc94c0 f4ccdc'), S = ramp('4a3a6a 7a6494 b094b4 dcc4cc f6e8dc ffffff'), X = 238
      snake(b, [[X, 146], [X - 3, 186], [X + 2, 236], [X, 302]], 11, 23, S, { n: .14 }); for (let y = 150; y < 302; y++) for (let i = -24; i < 25; i += 4) { const q = b.i(X + i + R(sin(y / 9 + i) * 1.4), y); if (q >= 0 && b.d[q + 3]) b.mul(X + i + R(sin(y / 9 + i) * 1.4), y, .86) } for (let k = 0; k < 7; k++) for (let y = 196 + k * 3; y < 296; y++) { const xx = X - 14 + k * 4.8 + sin(y / 11 + k * 2) * 3, gg = sin(y / 5 + k * 3) > -.2; if (gg) { b.set(xx, y, [150, 255, 205]); e.set(xx, y, [110, 240, 180], .5) } }
      for (let k = 0; k < 14; k++) { const s = k % 2 ? 1 : -1, x = X + s * (12 + k * 4.5); snake(b, [[X + s * 14, 284], [x, 290], [x + s * 12, 302]], 5, 2, S) }
      for (let i = -24; i <= 24; i++) { const h = 9 + R(sin(i * .8) * 1.5); for (let j = 0; j < h; j++) b.set(X - 3 + i, 181 + j + R(i * i * .012), pick(S, .86 - j / h * .35 - i / 80 - (i % 6 === 0 ? .16 : 0), i, j, .3)) } // kraag
      // lamellen en hoed
      const CW = 61, edge = t => 150 - t * t * 13; for (let i = -CW; i <= CW; i++) { const t = abs(i) / CW, y1 = 158 - R(t * t * 14), y0 = R(edge(t)) - 2; for (let y = y0; y <= y1; y++) { const g = (F(i / (1.4 + t * .8)) & 1), col = g ? [130, 255, 200] : [40, 110, 120]; b.set(X + i, y, col); e.set(X + i, y, col, g ? .5 * (1 - t * .5) : .25) } }
      ell(b, X, 147, CW + 3, 35, C, { n: .10, add: .06, clip: (x, y) => y > edge(abs(x - X) / CW) }); for (const [t, u, q] of [[-.62, .3, 5], [-.3, .62, 7], [-.05, .25, 4], [.12, .8, 5], [.36, .42, 8], [.68, .2, 5], [-.84, .12, 3], [.6, .62, 3], [-.52, .72, 3]]) ell(b, X + t * CW, 145 - u * 33 * sqrt(1 - t * t), q * (1.35 - abs(t) * .5), q * .8, C, { flat: .92, e, ea: .15, clip: (xx, yy) => yy > edge(abs(xx - X) / CW) || !b.d[b.i(xx, yy) + 3] })
      for (const [x, y, s] of [[184, 288, 9], [202, 292, 6], [286, 290, 10], [300, 294, 6], [186, 222, 8], [290, 224, 9], [404, 224, 12], [424, 228, 7]]) { tube(b, x, y - s, x, y + 12, s * .3, s * .4, S); ell(b, x, y - s, s * 1.2, s * .9, C, { e, ea: .3, clip: (xx, yy) => yy > y - s + 1 }); b.rect(x - s, R(y - s + 1), s * 2, 1, [150, 255, 210]); e.rect(x - s, R(y - s + 1), s * 2, 1, [150, 255, 210], .7) }
      rim(b, [150, 240, 220], .4, 1); return { breath: 1 }
    },
    frost (a, b, e) {
      for (let y = VY; y < VY + VH; y++) for (let x = VX; x < VX + VW; x++) { const c = cell(x + 40, y, 44, 34); let v = .24 + (c.id - .5) * .24 - (c.dx * .7 + c.dy) * .16 + max(0, 1 - hypot(x - 346, (y - 185) * 1.1) / 170) * .20; if (c.e < .05) v += .2; else if (c.e < .1) v -= .1; if ((x + y * 2 + F(c.id * 60)) % 70 < 5) v += .08; a.set(x, y, pick(FAR.frost, v, x, y, .5)) }
      const S = ramp('22386c 38609c 5c90c4 8cbcdc bfe0ee f0fcff'), M = ramp('2a3458 4c5c8c 8092b4 b8c8dc ecf4fa ffffff'), G = ramp('4a3046 7c5452 b8866a ecc898 fff0c8'), D = [10, 16, 44], X = 346, N = ramp('6c7eb0 a4b8d8 d0e2f0 f4fbff ffffff')
      for (const s of [-1, 1]) { ell(b, X + s * 74, 214, 46, 40, S, { n: .2, add: -.22 }); snake(b, [[X + s * 34, 126], [X + s * 56, 132], [X + s * 76, 128], [X + s * 86, 114], [X + s * 82, 98]], 9, 3, G, { n: .15 }); for (let k = 0; k < 4; k++) snake(b, [[X + s * (50 + k * 8), 122], [X + s * (52 + k * 8), 130], [X + s * (50 + k * 8), 137]], 1.6, 1.4, G, { add: -.2 }) } // schouders en hoorns
      ell(b, X, 140, 38, 32, S, { n: .1 }); ell(b, X, 122, 40, 22, M, { n: .12, clip: (x, y) => y > 122 }); b.rect(X - 41, 118, 82, 7, M[2]); b.rect(X - 41, 118, 82, 1, M[5]); b.rect(X - 41, 124, 82, 1, M[0]); for (let i = -36; i <= 36; i += 9) b.rect(X + i, 120, 3, 3, G[3])
      for (const s of [-1, 1]) { ell(b, X + s * 15, 134, 11, 6, S, { add: -.22 }); ell(b, X + s * 15, 135, 8, 4, S, { add: .1 }); b.rect(X + s * 15 - 8, 137, 16, 2, D); snake(b, [[X + s * 4, 131], [X + s * 14, 127], [X + s * 28, 131]], 3.2, 1.8, N); ell(b, X + s * 25, 146, 9, 6, S, { add: .1 }) }
      ell(b, X, 140, 6, 9, S, { add: .16 }); ell(b, X, 146, 9, 6, S, { add: .14 })
      for (let k = 0; k < 19; k++) { const u = k / 9 - 1, l = 104 - abs(u) * 44; snake(b, [[X + u * 27, 154 - abs(u) * 5], [X + u * 38, 176], [X + u * 34 + sin(k * 2) * 4, 154 + l * .7], [X + u * 22 + sin(k * 3) * 5, 154 + l]], 6, 1.6, N, { add: -.06 - (k % 3) * .10 }) } for (const s of [-1, 1]) snake(b, [[X, 151], [X + s * 14, 151], [X + s * 30, 160]], 4.5, 1.6, N)
      tube(b, X, 200, X, 302, 4.5, 4.5, G); for (const s of [-1, 1]) { snake(b, [[X + s * 90, 184], [X + s * 78, 206], [X + s * 30, 214]], 12, 9, S, { n: .12 }); for (let k = 0; k < 3; k++) b.rect(X + s * 54 - 6, 196 + k * 8, 12, 3, M[k & 1 ? 3 : 4]); for (let k = 0; k < 4; k++) tube(b, X + s * 24, 206 + k * 5, X + s * 3, 204 + k * 5 + (s > 0 ? 2 : 0), 3.4, 3, S, { add: .1 }) }
      for (const s of [-1, 1]) for (let y = 252; y < 292; y++) { const t = (y - 272) / 20, w = 26 - 9 * (1 - t * t), x0 = 5; for (let i = x0; i < w + 2; i++) b.set(X + s * i, y, pick(M, i > w ? 1 : i > w - 4 ? .82 : .46 - t * .16 + (s < 0 ? .1 : 0) + (abs(i - 11) < 1 ? -.25 : 0), i, y, .3)) } ell(b, X, 272, 7, 9, G); for (const [x, y, q, d] of [[262, 262, 7, 1], [283, 272, 5, 1], [252, 278, 5, -1], [272, 284, 6, 1]]) { ell(b, x, y, q, q * .55, G, { add: .05 }); for (let i = 0; i < q * .8; i++) b.rect(x - d * (q + i), y - i * .7, 1, 1 + i * 1.4, G[2]); b.rect(x + d * q * .5, y - 1, 1, 1, D) } // ingevroren visjes
      rim(b, [225, 248, 255], .55)
      const cr = H.rng(4); for (let k = 0; k < 9; k++) { let x = 250 + cr() * 200, y = 104 + cr() * 190; for (let j = 0; j < 30; j++) { x += (cr() - .4) * 3; y += 1.5 * (cr() - .2); b.set(x, y, [220, 244, 255], .55); if (j % 9 === 0) for (let q = 0; q < 6; q++) b.set(x + q, y - q * .6, [200, 235, 255], .35) } }
      for (let y = VY; y < VY + VH; y++) for (let x = VX; x < VX + VW; x++) { const i = b.i(x, y); if (b.d[i + 3]) { const g = (x + y * 1.6) % 120, k = g < 12 ? .26 : g > 18 && g < 21 ? .24 : .05; b.set(x, y, FAR.frost[5], k) } } // hij zit in ijs
      return { sleep: [[X - 15, 139], [X + 15, 139]] }
    },
    forge (a, b, e) {
      for (let y = VY; y < VY + VH; y++) for (let x = VX; x < VX + VW; x++) { const c = abs((x % 58) - 29), g = max(0, 1 - hypot((x - 382) / 1.5, y - 290) / 120) + max(0, 1 - hypot((x - 236) / 1.5, (y - 168) * 1.1) / 90) * 1.15, h = (y + 12) % 68; let v = .22 + (y - 98) / 900 + (vn(x / 20, y / 16) - .5) * .12 + g * .5; if (c > 25) v -= .14; if (h > 58) v -= .1; if (h === 58) v += .12; if (abs(((x + y) % 58) - 29) < 1.5 && (y > 98 && y < 230)) v -= .1; const col = pick(FAR.forge, v, x, y, .6); a.set(x, y, col); if (v > .55) e.set(x, y, col, min(.4, (v - .5) * .7)) }
      const I = ramp('1c1428 342a3e 564a5c 80727e b49c96 f0d0a8'), O = ramp('8a1c14 d8421a ff8c24 ffd860 fff6c0')
      // smeltoven rechtsonder, met schoorsteen naar boven
      tube(b, 418, 98, 418, 240, 15, 17, I, { n: .1 }); for (let y = 108; y < 240; y += 14) { b.rect(402, y, 33, 3, I[3]); b.rect(402, y + 2, 33, 1, I[0]) }
      ell(b, 392, 262, 56, 44, I, { n: .1 }); for (let i = 0; i < 9; i++) { const q = PI + i / 8 * PI; b.spr(R(392 + cos(q) * 47) - 1, R(262 + sin(q) * 36) - 1, ['44', '41'], { 4: I[4], 1: I[0] }) }
      for (let y = 254; y < 302; y++) for (let x = 366; x <= 418; x++) { const d = hypot((x - 392) / 25, (y - 278) / 23); if (d < 1.22 && d > 1) b.set(x, y, pick(I, .9 - (x - 366) / 80, x, y, .2)); else if (d <= 1) { const v = 1.05 - d * .7 + (vn(x / 4, y / 5) - .5) * .4, c = pick(O, v, x, y, .5); b.set(x, y, c); e.set(x, y, c, .62) } } for (let x = 372; x < 414; x += 7) b.rect(x, 256, 2, 46, I[0]), e.rect(x, 256, 2, 46, [0, 0, 0], 1)
      snake(b, [[338, 98], [338, 150], [360, 164], [392, 168], [402, 190]], 6, 6, I); snake(b, [[120, 98], [120, 140], [96, 150], [96, 210]], 5, 5, I); for (const [x, y] of [[338, 130], [376, 167]]) b.rect(x - 8, y, 16, 4, I[4])
      ell(b, 338, 128, 9, 9, I); ell(b, 338, 128, 6, 6, ramp('e8d8b0 fff6dc'), { flat: 1 }); b.line(338, 128, 342, 124, [160, 30, 30]) // drukmeter
      tube(b, 300, 196, 300, 230, 5, 5, I); rim(b, [255, 150, 70], .45); return { forge: 1 }
    },
    moon (a, b, e) {
      const r = H.rng(6); for (let y = VY; y < VY + VH; y++) for (let x = VX; x < VX + VW; x++) { const u = y - 200 + (x - 274) * .35 + (vn(x / 40, 3) - .5) * 40, nn = vn(x / 22, y / 14) * .6 + vn(x / 8, y / 6) * .4; let v = .20 + Math.exp(-u * u / 2600) * (nn - .1) * .62 + max(0, 1 - hypot(x - 274, y - 170) / 130) * .24; a.set(x, y, pick(FAR.moon, v, x, y, .7)) }
      for (let k = 0; k < 230; k++) { const x = VX + r() * VW, y = VY + r() * VH, s = r(); a.set(x, y, [200, 200, 255], .3 + s * .7); if (s > .9) { a.set(x + 1, y, [160, 160, 240], .6); a.set(x, y + 1, [160, 160, 240], .6); a.set(x - 1, y, [160, 160, 240], .6); a.set(x, y - 1, [160, 160, 240], .6) } }
      const Q = ramp('1e1a48 3a3478 5e58a8 8e8cd0 c4c4ee f6f4ff'), G = ramp('16402e 2c7a5c 58b88c a4ecc0'); // zwevende eilandjes
      for (const [x, y, w] of [[110, 268, 24], [150, 284, 13], [420, 262, 26], [404, 142, 15], [428, 200, 12]]) { for (let j = 0; j < w * .9; j++) { const hw = w * pow(1 - j / (w * .9), .7) * (.8 + vn(j / 2, x) * .4); for (let i = -hw; i < hw; i++) b.set(x + i, y + j, pick(Q, .62 - i / w * .3 - j / w * .4 + (vn((x + i) / 3, y / 3 + j / 3) - .5) * .5, x + i, y + j, .4)) } for (let i = -w; i < w; i++) { b.set(x + i, y, G[2]); b.set(x + i, y - 1, G[h2(x + i, 3) > .5 ? 3 : 2]); if (h2(x + i, 5) > .7) b.set(x + i, y - 2, G[3]) } if (w > 20) { tube(b, x + 6, y - 14, x + 6, y, 1.5, 2, Q); ell(b, x + 6, y - 17, 8, 6, ramp('4a2a88 7e4cc8 b88cf0 e8ccff')); b.rect(x - 14, y - 9, 9, 8, Q[3]); b.rect(x - 15, y - 12, 11, 3, Q[1]); b.rect(x - 11, y - 6, 3, 3, [255, 220, 130]); e.rect(x - 11, y - 6, 3, 3, [255, 220, 130], .8) } }
      rim(b, [190, 180, 255], .4); return { stone: 1 }
    }
  }
  // losse draaiende of zwevende delen
  const gear = (r, teeth, frames, q) => Array.from({ length: frames }, (_, f) => { const s = r + 5, b = new Buf(-s, -s, s * 2 + 1, s * 2 + 1), a0 = f / frames * 2 * PI / teeth; for (let y = -s; y <= s; y++) for (let x = -s; x <= s; x++) { const d = hypot(x, y), a = Math.atan2(y, x) - a0, tt = cos(a * teeth), R1 = r + (tt > .1 ? 3.6 : tt > -.25 ? 1 : -1.4); if (d > R1) continue; const sp = abs(((a / (PI / 3) % 1) + 1) % 1 - .5) * d * (PI / 3), hub = r * .24, inn = r * .72; if (d < inn && d > hub && sp > r * .1) continue; let v = .46 - (x + y) / (r * 4) + (vn(x / 3 + 40, y / 3 + 40) - .5) * .2; if (d > R1 - 1.3) v += (x + y < 0 ? .4 : -.3); else if (abs(d - inn) < 1.1) v += x + y < 0 ? -.25 : .25; else if (abs(d - r * .86) < .7) v -= .2; if (d < hub) v = .72 - (x + y) / 24; if (d < hub * .4) v = .08; if (d < inn && d > hub && sp > r * .1 - 1.2) v -= .2; b.set(x, y, pick(q, v, x, y, .3)) } return b.canvas() })
  const moonstone = () => { const b = new Buf(-52, -52, 105, 105), e = new Buf(-52, -52, 105, 105), Q = ramp('2a2464 4a429c 7874c8 aeb0e8 dce0fc ffffff'); for (let y = -50; y <= 50; y++) for (let x = -50; x <= 50; x++) { const c = cell(x + 200, y + 200, 21, 19), d = hypot(x, y) / (43 + (c.id - .5) * 9); if (d > 1) continue; let v = lit(x / 50, y / 50, sqrt(max(0, 1 - (x * x + y * y) / 2500))) + (c.id - .5) * .26 - (c.dx + c.dy) * .22; if (c.e < .07) { b.set(x, y, [150, 240, 255]); e.set(x, y, [120, 220, 255], .75); continue } if (c.e < .14) v -= .2; b.set(x, y, pick(Q, v, x, y, .4)); e.set(x, y, Q[3], .12) } rim(b, [255, 255, 255], .4); const sh = [5, 8, 4, 6, 3].map((s, k) => { const q = new Buf(-10, -12, 21, 25); for (let y = -s * 1.4; y <= s * 1.4; y++) for (let x = -s; x <= s; x++) if (abs(x) / s + abs(y) / (s * 1.4) <= 1) q.set(x, y, pick(Q, .55 - (x + y * .5) / s * .35 + (x + y > 0 ? -.2 : .1), x, y, .2)); return q.canvas() }); return { c: b.canvas(), e: e.canvas(), sh } }
  // ---------- voorgrond: donker, dichtbij, en nooit voor de vloer van gang drie of de ladder ----------
  const FG = (name) => {
    const p = P[name], b = new Buf(-14, 100, 668, 260), D = [p.rock[0].map(v => v * .7), p.rock[0], p.rock[1], p.rock[2], p.rock[3]], sd = H.BIOMES.indexOf(name) * 37
    for (let x = -14; x < 654; x++) { const h = 9 + vn(x / 31, sd) * 15 + vn(x / 7, sd + 3) * 4; for (let y = 360 - h | 0; y < 360; y++) b.set(x, y, D[y - (360 - h | 0) < 2 ? 1 : 0]) } // bodem
    for (let y = 100; y < 360; y++) { const w = 1 + vn(y / 15, sd + 9) * 7 + max(0, y - 300) * .2; for (let x = -14; x < w; x++) b.set(x, y, D[x > w - 2 ? 1 : 0]) }
    const q = D.slice(0, 5)
    if (name === 'crypt') { // knokige hand uit de grond, schedels, kettingen
      for (const [x, s] of [[448, 1], [300, .8]]) for (let k = 0; k < 4; k++) snake(b, [[x + k * 9 * s, 362], [x + k * 10 * s - 3, 342], [x + k * 11 * s - 4 + (k - 1.5) * 3, 326 + abs(k - 1.4) * 5], [x + k * 11 * s + 5, 319 + abs(k - 1.4) * 5]], 3.6 * s, 2 * s, q)
      for (const [x, y] of [[388, 352], [402, 355], [520, 353], [246, 353], [20, 352]]) { ell(b, x, y, 10, 9, q); for (const s of [-1, 1]) ell(b, x + s * 4, y + 1, 2.6, 2.6, D, { flat: 0 }) }
      ell(b, 1, 176, 13, 15, q); for (const s of [0, 1]) ell(b, s * 8 + 1, 177, 3, 4, D, { flat: 0 }); for (let y = 100; y < 160; y += 5) b.rect(13 + (y / 5 & 1), y, 3 - (y / 5 & 1) * 2, 4, D[2])
      snake(b, [[-6, 262], [10, 252], [22, 258], [20, 272]], 5, 2.4, q); snake(b, [[-6, 270], [8, 264], [18, 270], [17, 281]], 4.4, 2.2, q)
    } else if (name === 'fungal') {
      for (const [x, t, r] of [[2, 170, 24], [-2, 232, 29], [404, 322, 24], [440, 334, 16], [372, 338, 14], [512, 326, 22], [260, 330, 20]]) { tube(b, x, t, x - 3, 362, r * .18, r * .26, q); ell(b, x, t + 2, r, r * .62, q, { clip: (X, Y) => Y > t + 3 }); for (let i = -r + 2; i < r - 1; i++) if (i & 1) b.set(x + i, t + 4, D[4]) }
      for (let k = 0; k < 16; k++) { const x = 330 + k * 11; snake(b, [[x, 362], [x + 2, 350], [x + 7 - k % 5 * 3, 341]], 1.6, .8, q) }
    } else if (name === 'frost') {
      const sp = (x, y, len, w, t) => { for (let i = 0; i < len; i++) { const k = i / len, hw = (k > .75 ? (1 - k) * 4 : 1) * w * (1 - k * .3); for (let j = -hw; j <= hw; j++) b.set(x + t * i + j, y - i, j < -hw * .3 ? D[4] : j < hw * .3 ? D[2] : D[1]) } }
      for (const [x, l, w, t] of [[392, 40, 5, -.2], [404, 52, 7, .05], [418, 34, 5, .3], [500, 38, 6, -.1], [514, 28, 5, .25], [270, 34, 6, .1], [6, 120, 8, .08], [-2, 170, 8, .02], [18, 70, 6, .1]]) sp(x, 361, l, w, t); for (let x = -14; x < 32; x++) { const n = pow(vn(x / 3, 8), 2) * 46; for (let j = 0; j < n * (1 - x / 40); j++) b.set(x, 100 + j, D[j > n - 4 ? 4 : 2]) }
    } else if (name === 'forge') {
      tube(b, 330, 351, 660, 351, 6, 6, q); for (let x = 350; x < 650; x += 44) { b.rect(x, 343, 7, 17, D[3]); b.rect(x, 343, 7, 1, D[4]) } snake(b, [[430, 351], [430, 330], [452, 326], [470, 362]], 5, 5, q); tube(b, 5, 100, 5, 300, 6, 6, q); for (let y = 118; y < 290; y += 42) { b.rect(-3, y, 17, 6, D[3]); b.rect(-3, y, 17, 1, D[4]) } snake(b, [[5, 220], [22, 226], [22, 270], [6, 280]], 4, 4, q)
      ell(b, 22, 246, 8, 8, q); ell(b, 22, 246, 5, 5, D, { flat: .1 })
    } else { for (const [x, y, s] of [[396, 344, 1], [414, 336, 1.5], [432, 346, 1], [508, 342, 1.3], [282, 340, 1.4], [2, 250, 1.7], [14, 268, 1.1], [0, 150, 1.3]]) for (let i = -20 * s; i < 20 * s; i++) for (let j = -7 * s; j < 7 * s; j++) if (abs(i) / 20 / s + abs(j) / 7 / s < 1) b.set(x + j + i * .12, y + i, j < -1 ? D[4] : j < 2 ? D[2] : D[1]); for (const [x, y, w] of [[352, 334, 13], [470, 330, 16]]) for (let j = 0; j < w * .8; j++) for (let i = -w + j * 1.2; i < w - j * 1.2; i++) b.set(x + i, y + j, D[j < 1 ? 4 : j < 3 ? 2 : 1]) }
    rim(b, p.rock[5], .5, -1); const m = new Buf(-14, 100, 668, 260); for (let i = 0; i < b.d.length; i += 4) if (b.d[i + 3]) { m.d[i] = 3; m.d[i + 1] = 2; m.d[i + 2] = 6; m.d[i + 3] = 255 }
    const c = b.canvas(), mc = m.canvas(), cut = (s, x, y, w, h) => { const g = H.mk(w, h); g.drawImage(s, -x, -y); return g.canvas }
    return { l: cut(c, 0, 0, 52, 204), lm: cut(mc, 0, 0, 52, 204), b: cut(c, 0, 204, 668, 56), bm: cut(mc, 0, 204, 668, 56) }
  }
  // sprietje per hoofdstuk, in vijf standen
  const plants = name => [-2, -1, 0, 1, 2].map(k => { const b = new Buf(-12, -16, 25, 18), e = new Buf(-12, -16, 25, 18), p = P[name], c = { crypt: ramp('2c2048 54407a 8468a4 c8a8c8'), fungal: ramp('124a44 1f8468 4cc890 c8ffb0'), frost: ramp('3a68a0 74aad4 b4e0f0 ffffff'), forge: ramp('4a1a1c 96381e e87a2a ffd870'), moon: ramp('3a2c80 6c58c4 b09cf0 f4e8ff') }[name]
    for (let i = 0; i < 6; i++) { const h = 6 + h2(i, 4) * 8, l = (i - 2.5) * .55; let X = 0; for (let j = 0; j < h; j++) { const t = j / h; X = (i - 2.5) * 1.5 + (l * 4 + k * 4.4) * t * t; b.set(R(X), R(-j + abs(k) * t * t * 2), c[min(3, F(t * 3.2))]) } if (i % 2 === 0 && name !== 'crypt' || i === 2) { const y = R(-h + abs(k) * 2), f = name === 'crypt' ? [255, 190, 90] : c[3]; b.rect(R(X), y - 1, 2, 2, f); if (name !== 'frost') e.rect(R(X), y - 1, 2, 2, f, .55) } } void p; return [b.canvas(), e.canvas()] })
  const bakeV = name => { const a = nb(), b = nb(), e = nb(), info = V[name](a, b, e) || {}, o = { info, back: a.canvas(), obj: b.canvas(), glow: e.canvas(), fg: FG(name), plant: plants(name) }
    if (name === 'forge') { const q = ramp('160e1c 2e2130 4a3742 6c5256 98705e d8a878'); o.gears = [gear(50, 18, 6, q), gear(19, 9, 6, ramp('2e1618 562a22 80452e a86c40 dca866')), gear(15, 8, 6, q)]; o.mask = 1 }
    if (name === 'moon') o.stone = moonstone(); return o }

  // ---------- leven: toestand die nooit meegaat in de opslag ----------
  let par = 0, sweep = 0, gvx = 0, lastG = null, shk = 0, trail = 0
  const N = 90, dust = Array.from({ length: N }, () => ({ l: 0, x: 0, y: 0, vx: 0, vy: 0, f: 0, s: 1, c: 0 })); let di = 0
  const puff = (x, y, vx, vy, f, l, s = 1, c = 0) => { const d = dust[di = (di + 1) % N]; d.x = x; d.y = y; d.vx = vx; d.vy = vy; d.f = f; d.l = l; d.s = s; d.c = c }
  const rats = [{ on: 0 }, { on: 0 }], chains = [], tufts = []; let ratWait = 2
  const mood = { night: 0, dark: 0, boss: 0 }
  const setup = name => { chains.length = tufts.length = 0; for (let l = 0; l < 3; l++) { const sp = SPANS[name][l], px = [94, ...sp.map(s => 94 + 72 * (s[1] + 1))]; for (let i = 1; i < px.length - 1; i++) { tufts.push({ x: px[i] + (i & 1 ? 11 : -11), l, b: 0, p: i * 2 + l }) } tufts.push({ x: 101, l, b: 0, p: l }); for (const [i, s] of sp.entries()) if ((i + l) % 2 === 0) { const m = 94 + 36 * (s[0] + s[1] + 1) + (s[1] > s[0] ? -36 * (s[1] - s[0]) : 14); chains.push({ x: m, y: K.ceilOf(name, m, l), n: 4 + (i + l * 2) % 3, a: 0, v: 0, l, k: (i + l) % 3 }) } } }
  const kick = (x, y, p) => { for (const c of chains) { const d = abs(c.x - x); if (d < 90 && abs(L[c.l] - y) < 60) c.v += (c.x > x ? 1 : -1) * p * (1 - d / 90) } }
  const rubble = (n, lanes) => { for (let i = 0; i < n; i++) { const l = F(Math.random() * lanes), x = 76 + Math.random() * 400; puff(x, K.ceilOf(cname, x, l) + 1, (Math.random() - .5) * 8, 4 + Math.random() * 20, L[l], 1.6, Math.random() < .25 ? 2 : 1, Math.random() < .3 ? 1 : 0) } }
  let cname = 'crypt'
  if (typeof document !== 'undefined' && H.on) { H.on('slam', () => { const g = H.S?.gloop; if (g) { kick(g.x, g.y, 7); rubble(16, H.S.lanesOpen || 1) } }); H.on('bossSpawn', () => { rubble(26, H.S?.lanesOpen || 1); for (const c of chains) c.v += (Math.random() - .5) * 6 }); H.on('bossDeath', () => rubble(30, H.S?.lanesOpen || 1)); H.on('heroDeath', d => { if (d.h) kick(d.h.x, d.h.y, 2.4) }); H.on('oozed', d => { for (let i = 0; i < 6; i++) puff(d.x + i * 3 - 8, d.y - 3, i * 6 - 15, -30, d.y, .7, 1, 1); kick(d.x, d.y, 3) }) }
  H.wereld = {
    bake: bakeV, setup (n) { cname = n; setup(n) }, mood, get speed () { return gvx },
    // achter de muur: eerst het uitzicht, dan wat er beweegt
    behind (ctx, emi, v, name, T, dt, S) {
      const g = S.gloop; if (g && S.phase === 'night' || !g) par += (cl(((g?.x ?? 320) - 300) / 260, -1, 1) - par) * min(1, dt * 1.6); else par += (sin(T * .13) * .6 - par) * min(1, dt * .8)
      const a = R(-par * 7), o = R(-par * 4); ctx.drawImage(v.back, 11, 8, 434, 192, VX + 11 + a, VY + 8, 434, 192)
      if (name === 'forge') { const f = T * 5, G = v.gears, dr = (q, x, y, s, off = 0) => { const k = G[q], c = k[(F(f * s + off) % 6 + 6) % 6]; ctx.drawImage(c, x + o - (c.width >> 1), y - (c.height >> 1)) }; dr(0, 246, 168, 1); dr(1, 186, 134, -2, 2); dr(1, 132, 203, 2, 1); dr(2, 187, 212, -2.25, 3); dr(1, 312, 205, -2, 1); dr(2, 343, 196, 2.25)
        const py = R(sin(T * 2.4) * 9); ctx.fillStyle = '#80727e'; ctx.fillRect(372 + o, 98, 5, 34 + py); ctx.fillStyle = '#3a2c3c'; ctx.fillRect(366 + o, 130 + py, 17, 9); ctx.fillStyle = '#b49c96'; ctx.fillRect(366 + o, 130 + py, 17, 1) }
      ctx.drawImage(v.obj, VX + o, VY); emi.globalAlpha = v.info.breath ? .72 + .28 * sin(T * 1.1) : v.info.forge ? .8 + .12 * sin(T * 7) * sin(T * 3.1) : 1; emi.drawImage(v.glow, VX + o, VY); emi.globalAlpha = 1
      if (v.stone) { const X = 274 + o, Y = 153 + R(sin(T * .55) * 4), s = v.stone, orb = z => { for (let i = 0; i < 9; i++) { const q = T * .22 + i * .698, d = sin(q); if (d > 0 !== z) continue; const c = s.sh[i % 5]; ctx.drawImage(c, R(X + cos(q) * (66 + i % 3 * 7)) - 10, R(Y + d * 17 + sin(T + i) * 2) - 12) } }; orb(false); ctx.drawImage(s.c, X - 52, Y - 52); emi.globalAlpha = .75 + .25 * sin(T * .9); emi.drawImage(s.e, X - 52, Y - 52); emi.globalAlpha = 1; orb(true) }
      if (v.info.eyes && (S.phase === 'night' || F(T / 5) % 3)) { // de schedel kijkt Gloop na
        const lo = g ? cl((g.x - 310) / 90, -1, 1) : 0, up = g ? cl((g.y - 150) / 90, 0, 1) : 0, bl = T % 6.3 < .16; for (const [x, y] of v.info.eyes) if (!bl) { const X = R(x + o + lo * 3), Y = R(y + up * 2), h = mood.boss > .5; emi.fillStyle = h ? '#a02818' : '#7a4418'; emi.fillRect(X - 2, Y - 1, 4, 3); emi.fillStyle = h ? '#ff6a40' : '#ffb44a'; emi.fillRect(X - 1, Y - 1, 2, 2) } }
      if (v.info.sleep && mood.boss > .4) { emi.fillStyle = '#58c8ff'; for (const [x, y] of v.info.sleep) { emi.fillRect(x - 7 + o, y - 2, 14, 2); emi.fillStyle = '#e0fbff'; emi.fillRect(R(x - 2 + o + (g ? cl((g.x - 346) / 60, -1, 1) * 4 : 0)), y - 2, 4, 2); emi.fillStyle = '#58c8ff' } } // wordt wakker op een baasnacht
      if (v.info.breath) { emi.fillStyle = '#b8ffd8'; for (let i = 0; i < 18; i++) { const u = (T * .07 + H.hash(i)) % 1; emi.globalAlpha = .7 * (1 - u); emi.fillRect(R(160 + H.hash(i + 9) * 156 + sin(T * .6 + i) * 6), R(158 + u * 130), 1, 1) } emi.globalAlpha = 1 }
    },
    // op de muur, achter de figuren
    back (ctx, emi, v, p, name, T, dt, S, n) {
      const g = S.gloop, act = S.phase === 'night'
      { const x = g ? g.x : 0, d = lastG === null || dt <= 0 ? 0 : (x - lastG) / dt; lastG = x; gvx += (cl(d, -160, 160) - gvx) * min(1, dt * 9) }
      const sh = H.camera.shake || 0; if (sh > 2.2 && sh > shk + .8) { rubble(F(sh * 3), n); for (const c of chains) c.v += (Math.random() - .5) * sh * 1.2 } shk = sh
      for (const c of chains) { if (c.l >= n) continue; if (g && g.lane === c.l && abs(g.x - c.x) < 16) c.v += gvx * dt * .05; c.v += (-c.a * 26 - c.v * 1.5) * dt; c.a = cl(c.a + c.v * dt, -1.1, 1.1); const an = c.a + sin(T * .8 + c.x) * .05; let x = c.x, y = c.y; for (let j = 0; j < c.n; j++) { x += sin(an * (1 + j * .12)) * 3; y += cos(an) * 3; ctx.fillStyle = j & 1 ? '#4c4c6c' : '#8a8eac'; ctx.fillRect(R(x) - (j & 1 ? 0 : 1), R(y) - 3, j & 1 ? 1 : 3, 3) } ctx.fillStyle = '#1a1430'; if (c.k === 0) { ctx.fillRect(R(x) - 2, R(y), 5, 1); ctx.fillRect(R(x) - 3, R(y) + 1, 1, 3); ctx.fillRect(R(x) + 3, R(y) + 1, 1, 3) } else if (c.k === 1) { ctx.fillStyle = '#8a8eac'; ctx.fillRect(R(x), R(y), 1, 4); ctx.fillRect(R(x) - 2, R(y) + 4, 3, 1) } else { { const X = R(x), Y = R(y); ctx.fillRect(X - 2, Y, 5, 1); ctx.fillRect(X - 3, Y + 1, 7, 7); ctx.fillStyle = '#8a8eac'; ctx.fillRect(X - 3, Y + 1, 7, 1); emi.fillStyle = css(p.flame[1], .9); emi.fillRect(X - 2, Y + 3, 5, 4); emi.fillStyle = css(p.flame[3]); emi.fillRect(X, Y + 3 + (F(T * 9 + c.x) & 1), 1, 3) } } }
      for (const t of tufts) { if (t.l >= n) continue; let w = sin(T * 1.1 + t.p) * .35; if (g && g.lane === t.l && !g.home) { const d = t.x - g.x; if (abs(d) < 24) w += (d > 0 ? 2.2 : -2.2) * (1 - abs(d) / 24) + gvx * .012 } if (act) for (const h of S.heroes) if (h.lane === t.l && h.state === 'lane') { const d = t.x - h.x; if (abs(d) < 13) w += (h.dir || 1) * 1.7 } t.b += (w - t.b) * min(1, dt * 11); const k = cl(R(t.b), -2, 2) + 2, c = v.plant[k]; ctx.drawImage(c[0], t.x - 12, L[t.l] - 15); emi.drawImage(c[1], t.x - 12, L[t.l] - 15) }
      // ratjes schieten weg voor Gloop
      ratWait -= dt; const C = K.crit(name); for (const r of rats) { if (!r.on) { if (ratWait < 0 && g && !g.home && !g.ooze && abs(gvx) > 40 && act) { ratWait = 5 + Math.random() * 5; r.on = 1; r.l = g.lane; r.d = gvx > 0 ? 1 : -1; r.x = cl(g.x + r.d * 34, 96, 470); r.t = 0; r.end = r.d > 0 ? 474 : 98 } continue } r.t += dt; r.x += r.d * (r.t < .25 ? 0 : 150) * dt; if ((r.x - r.end) * r.d > 0 || r.l >= n) { r.on = 0; continue } ctx.drawImage(C[r.d > 0 ? 0 : 1][r.t < .25 ? 0 : F(T * 16) & 1], R(r.x) - 5, L[r.l] - 5 - (r.t < .25 ? R(sin(r.t * 12) * 3) : 0)) }
    },
    front (ctx, emi, v, p, T, dt, S) {
      for (const d of dust) { if (d.f <= 0 || !d.l) continue; d.f -= dt; d.vy += 150 * dt; d.x += d.vx * dt; d.y += d.vy * dt; if (d.y > d.l - 1) { d.y = d.l - 1; d.vy *= -.3; d.vx *= .6 } ctx.globalAlpha = min(1, d.f * 2); ctx.fillStyle = css(d.c ? p.trim[4] : p.trim[2]); ctx.fillRect(R(d.x), R(d.y), d.s, d.s) } ctx.globalAlpha = 1
      const f = R(par * 9), fy = R((H.camera.shake || 0) * .4 * sin(T * 60)), G = v.fg; ctx.drawImage(G.l, min(0, F(f * .5)) - 16, 100); emi.drawImage(G.lm, min(0, F(f * .5)) - 16, 100); ctx.drawImage(G.b, f - 14, 304 + fy); emi.drawImage(G.bm, f - 14, 304 + fy)
      // oogjes in het donker onderin
      for (let i = 0; i < 4; i++) { const u = (T * .13 + H.hash(i + 3)) % 1; if (u > .5 || u % .17 < .012) continue; const x = R([352, 424, 486, 220][i] + f), y = 349 - i % 2 * 4; emi.fillStyle = css(p.flame[1], .9); emi.fillRect(x, y, 2, 2); emi.fillRect(x + 5, y, 2, 2) }
      void S
    }
  }
})()
