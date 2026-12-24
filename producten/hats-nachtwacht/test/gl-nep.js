// nep-scene om de lichtlaag los te testen: H.draw wordt vervangen. Gebruik: node tools/shot.js /tmp/gl/a.png "$(cat test/gl-nep.js)"
const s = H.mk(640, 360), e = H.mk(640, 360), r = H.rng(5), R = (g, c, x, y, w, h) => { g.fillStyle = c; g.fillRect(x | 0, y | 0, w, h) }
for (let y = 0; y < 92; y++) R(s, `rgb(${18 + y * .5 | 0},${22 + y * .5 | 0},${58 + y * .7 | 0})`, 0, y, 640, 1)
for (let i = 0; i < 90; i++) R(s, '#cdd6ff', r() * 640, r() * 70, 1, 1)
for (let a = -14; a <= 14; a++) { const w = Math.sqrt(196 - a * a) | 0; R(s, '#f3ecd0', 500 - w, 30 + a, w * 2, 1); R(e, '#77705a', 500 - w, 30 + a, w * 2, 1) }
const bricks = (x0, y0, x1, y1, c) => { for (let y = y0; y < y1; y += 8) for (let x = x0 - (y / 8 % 2) * 8; x < x1; x += 16) { const k = .8 + r() * .4, f = m => `rgb(${c.map(v => v * k * m | 0)})`; const a = Math.max(x, x0), w = Math.min(x + 15, x1) - a; if (w > 0) { R(s, f(1), a, y, w, 7); R(s, f(1.4), a, y, w, 1); R(s, f(.6), a, y + 6, w, 1) } } }
R(s, '#2b2238', 0, 92, 640, 268); bricks(0, 92, 640, 304, [74, 62, 92]); R(s, '#4d7a46', 0, 90, 640, 4)
R(s, '#17121f', 36, 90, 32, 212); for (const l of H.LANES) { R(s, '#1c1626', 68, l - 48, 418, 48); bricks(68, l - 48, 486, l, [104, 92, 126]); R(s, '#a99bb8', 68, l, 418, 2) }
bricks(486, 108, 640, 296, [112, 96, 120]); R(s, '#b9a7b9', 486, 296, 154, 2); R(s, '#18283e', 0, 306, 640, 54)
const man = (x, y, c) => { R(s, '#2a1c33', x - 6, y - 23, 12, 23); R(s, c, x - 5, y - 14, 10, 9); R(s, '#e8b48c', x - 4, y - 21, 8, 7); R(s, '#ffe0b8', x - 4, y - 21, 3, 5); R(s, '#4a3a55', x - 4, y - 5, 3, 5); R(s, '#4a3a55', x + 1, y - 5, 3, 5); R(s, '#e6f0ff', x - 5, y - 14, 2, 9) }
man(170, 160, '#b8423c'); man(235, 160, '#4a78c8'); man(320, 228, '#58a050'); man(400, 296, '#c8a040'); man(52, 140, '#a050b0'); man(120, 296, '#777f92'); man(100, 90, '#b8423c')
for (let a = -26; a < 0; a++) { const w = Math.sqrt(26 * 26 - a * a) * 1.15 | 0; R(s, a < -18 ? '#9df08a' : '#4fae5c', 566 - w, 296 + a, w * 2, 1) } R(e, '#ffffff', 556, 278, 4, 5); R(e, '#ffffff', 570, 278, 4, 5)
for (let i = 0; i < 60; i++) R(s, r() < .5 ? '#ffd45a' : '#c98a2a', 596 + r() * 38, 296 - r() * 14, 3, 2)
const T = [[100, 130], [202, 136], [310, 128], [420, 196], [160, 200], [274, 268], [600, 170], [500, 150], [30, 80]]
for (const [x, y] of T) { R(s, '#7a4a28', x - 1, y, 3, 9); R(e, '#ff7a1e', x - 2, y - 6, 5, 6); R(e, '#ffe08a', x - 1, y - 4, 3, 4) }
R(e, '#5ad0ff', 344, 216, 4, 10); R(e, '#c060ff', 418, 262, 6, 22)
H.S = { night: 1, phase: 'night', gloop: { x: 566, y: 296 }, heroes: [[170, 160], [235, 160], [320, 228], [400, 296], [52, 140], [120, 296]].map(([x, y]) => ({ x, y })) }
if (!H.t) H.t = 12.3
H.draw = () => { H.lights.length = 0; for (const [x, y] of T) H.light(x, y - 3, 72, [1, .58, .22], 1.15); H.light(346, 220, 50, [.3, .8, 1], 1); H.light(421, 272, 56, [.75, .3, 1], 1.1); H.light(612, 288, 60, [1, .8, .35], .8); H.gl.present(s.canvas, e.canvas) }
