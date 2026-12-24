'use strict'
;(() => {
  // Gloop: een zacht lichaam van samenvloeiende bollen, elk beeld opnieuw in een klein pixelvel gerekend (nooit teruggelezen).
  const W = 186, HH = 136, OX = 116, OY = 121 // vel en plek van de voeten daarin
  const g = H.mk(W, HH), im = g.createImageData(W, HH), P = new Uint32Array(im.data.buffer), F = new Float32Array(W * HH)
  const ge = H.mk(W, HH), ie = ge.createImageData(W, HH), E = new Uint32Array(ie.data.buffer) // zelfstralend
  const rgb = (h, a = 255) => (a << 24 | parseInt(h.substr(4, 2), 16) << 16 | parseInt(h.substr(2, 2), 16) << 8 | parseInt(h.substr(0, 2), 16)) >>> 0
  // van diepe kern naar lichte rand
  const RAMP = ['0b4d55', '0f6562', '15816c', '20a07b', '36be8b', '55d69a', '7ee9ad', 'a9f6c2', 'd6ffda', 'fbfff2']
  const COL = RAMP.map((h, i) => rgb(h, i < 5 ? 236 : 250)), LINE = rgb('0a3142'), LINE2 = rgb('0f5257'), WHITE = rgb('ffffff')
  const DARK = rgb('121434'), PUP = rgb('1d1c4c'), PUP2 = rgb('31489a'), EYE = rgb('fbfff4'), EYE2 = rgb('c2ead9'), LID = rgb('12665f')
  const MOUTH = rgb('4a1038'), MOUTH2 = rgb('2c0a2e'), TONG = rgb('f2587f'), TONG2 = rgb('ff8fa3'), TOOTH = rgb('fffdf0'), TOOTH2 = rgb('d5dfd0'), BLUSH = rgb('ff8f9f'), TEAR = rgb('8fdcff')
  const set = (x, y, c) => { if (x >= 0 && y >= 0 && x < W && y < HH) P[y * W + x] = c }
  const lit = (x, y, c) => { if (x >= 0 && y >= 0 && x < W && y < HH) E[y * W + x] = c }
  const mix = (a, b, k) => { const n = 1 - k; return ((a & 0xff000000) | (((a >> 16 & 255) * n + (b >> 16 & 255) * k) & 255) << 16 | (((a >> 8 & 255) * n + (b >> 8 & 255) * k) & 255) << 8 | ((a & 255) * n + (b & 255) * k) & 255) >>> 0 }
  const {sin, cos, abs, max, min, exp, sqrt, round, floor, PI} = Math, clamp = H.clamp, lerp = H.lerp
  const ramp = (t, a, b) => H.ease(clamp((t - a) / (b - a), 0, 1))

  // spullen die in hem drijven
  const ITEMS = {
    boot: [['..bbb.', '..bBb.', '..yyb.', '.bbBb.', 'bbBBb.', 'kkkkkk'], { b: rgb('a8683c'), B: rgb('74402f'), k: rgb('4b2a34'), y: rgb('f3c95a') }],
    bone: [['ww...ww', 'wwwwwww', '.wwwww.', 'wwwwwww', 'ww...ww'].map((r, i) => i === 1 || i === 3 ? 'ww.w.ww' : r), { w: rgb('fff3d6') }],
    bone2: [['ww....ww', '.wwwwww.', 'ww....ww'], { w: rgb('fff3d6') }],
    coin: [['.yy.', 'ywYy', 'yyYy', '.yy.'], { y: rgb('ffd34d'), Y: rgb('c98a24'), w: rgb('fff7c9') }],
    fish: [['..www..', 'w.kwww.w', 'wwwwwwww', '..www..w'].map(r => r.padEnd(8, '.')), { w: rgb('ffe9cf'), k: rgb('432a4a') }],
    key: [['yy.....', 'y.yyyyy', 'yy..y.y'], { y: rgb('ffcf55') }],
    skull: [['.www.', 'wwwww', 'wkwkw', 'wwwww', '.w.w.'], { w: rgb('fff3d6'), k: rgb('2b2440') }]
  }
  // drijft op [x,y] in delen van breedte en hoogte, vanaf level n
  const FLOAT = [['boot', .29, .2, 1, 0], ['bone2', -.29, .13, 2, 2.1], ['coin', .1, .07, 4, 4.2], ['skull', -.33, .5, 6, 1.2], ['key', .27, .72, 8, 3.3], ['fish', -.05, .84, 10, 5.1]]
  const BUB = Array.from({ length: 7 }, (_, i) => ({ x: (H.hash(i + 3) - .5) * .7, s: .1 + H.hash(i + 9) * .13, o: H.hash(i + 21), r: i % 3 === 0 ? 1.6 : i % 3 === 1 ? 1 : .6 }))

  // veren
  const spr = (v = 0, k = 200, c = 11) => ({ x: v, v: 0, t: v, k, c })
  const go = (s, dt) => { s.v += ((s.t - s.x) * s.k - s.v * s.c) * dt; s.x += s.v * dt }
  const st = { size: 0, sy: spr(1, 210, 9), lean: spr(0, 120, 7), wob: spr(0, 330, 6), lx: spr(0, 160, 16), ly: spr(0, 160, 16), open: 1, blink: 2, yawn: 14, mood: '', mt: 9, last: 0, hop: 0, look: 0, drip: 1, hats: [], n: -1, from: null, extra: 0 }
  const drops = Array.from({ length: 28 }, () => ({ l: 0 })); let di = 0
  const drop = (x, y, vx, vy, big) => { const d = drops[di = (di + 1) % drops.length]; d.x = x; d.y = y; d.vx = vx; d.vy = vy; d.l = 1.2; d.b = big; d.w = 0 }
  const splash = (x, y, n, p) => { for (let i = 0; i < n; i++) { const a = PI + (i + .5) / n * PI + (Math.random() - .5) * .4; drop(x + cos(a) * 14, y - 2, cos(a) * p * (.6 + Math.random() * .7), sin(a) * p * (.5 + Math.random() * .8), i % 3 === 0) } }
  H.on('hatGet', d => { const a = H.S?.gloop?.hats; if (a && a.length >= 14 && a.length === st.n && a[a.length - 1] === d.id) st.extra++ // volle toren: onderste viel eruit
    st.from = d && d.x != null ? { x: d.x, y: d.y, t: H.t } : null })

  // houding per stemming: hoogte, sprong, uitrekken, mond, ogen
  const pose = { arm: 0, hop: 0, reach: 0, mouth: 'grin', open: 0, eye: 1, lid: .16, brow: 0, puff: 0, dx: 0, look: null, flat: 0, tear: 0 }
  const setPose = gl => {
    const p = pose, t = gl.moodT || 0, T = H.t, m = gl.mood || 'idle'; p.hop = p.reach = p.open = p.puff = p.dx = p.flat = p.tear = p.brow = 0; p.arm = sin(T * 2.3) * .04; p.eye = 1; p.lid = .16; p.mouth = 'grin'; p.look = null; st.sy.t = 1; st.lean.t = sin(T * 1.1) * .8
    if (m === 'idle') {
      st.sy.t = 1 + sin(T * 2.3) * .035
      if (st.yawn < 1.9) { const y = 1.9 - st.yawn, k = ramp(y, 0, .5) * (1 - ramp(y, 1.35, 1.8)); p.mouth = 'yawn'; p.open = k; p.lid = k > .5 ? 1 : .16 + k; st.sy.t = 1 + k * .16 }
    } else if (m === 'bite') {
      p.reach = t < .06 ? -.1 * t / .06 : t < .15 ? lerp(-.1, 1, (t - .06) / .09) : 1 - ramp(t, .21, .46)
      p.open = t < .15 ? ramp(t, 0, .09) : 1 - clamp((t - .17) / .04, 0, 1); p.mouth = t < .21 ? 'maw' : 'chew'
      p.brow = t < .5 ? 1 : 0; st.sy.t = t < .2 ? .86 : t < .5 ? 1.05 : 1 + sin(t * 24) * .05
      if (t > .95) { p.mouth = 'grin'; p.lid = .3; st.sy.t = t < 1.12 ? 1.16 : 1 } else if (t > .5) { p.eye = .9; p.lid = .5 }
    } else if (m === 'spit') {
      const a = ramp(t, 0, .11), b = ramp(t, .12, .18), c = 1 - ramp(t, .3, .5)
      p.puff = a * (1 - b); p.mouth = t < .55 ? 'o' : 'grin'; p.open = t < .12 ? .1 : c; st.sy.t = t < .12 ? 1.14 : .9 * (1 - c * .1) + (1 - c) * .1; st.lean.t = t < .12 ? 5 : -7 * c; p.brow = 1; p.reach = b * c * .13
    } else if (m === 'slam') {
      // hurkt, springt, en ligt plat op u = .36; dat is na .12 s, want de klap in het spel komt bij de druk op de knop
      const u = t < .12 ? t * 3 : t + .24
      const j = clamp((u - .08) / .28, 0, 1); p.hop = u < .36 ? 46 * sin(PI * Math.pow(j, .8)) : 0
      if (u < .08) st.sy.t = .6; else if (u < .24) st.sy.t = 1.28; else if (u < .36) st.sy.t = 1.12; else if (u < .5) { st.sy.t = .42; p.flat = 1 } else st.sy.t = 1
      p.arm = u < .36 ? 1 : 0; p.mouth = u < .36 ? 'maw' : 'grin'; p.open = u < .36 ? ramp(u, .1, .22) * .55 : 0; p.brow = u < .7 ? 1 : 0; if (u >= .36 && u < .75) { p.lid = 1 }
    } else if (m === 'happy') {
      const b = T * 7.2; p.hop = abs(sin(b)) * 7; st.sy.t = 1 + (abs(sin(b)) - .5) * .28; st.lean.t = sin(b) * 6; p.dx = sin(b) * 3; p.arm = .75 + sin(b * 2) * .25; p.mouth = 'joy'; p.open = .8; p.lid = -1
    } else if (m === 'sad') { st.sy.t = .84 + sin(T * 1.6) * .015; p.mouth = 'sad'; p.lid = .24; p.brow = -.8; p.tear = 1; p.look = [-.25, .8] } else if (m === 'sleep') { st.sy.t = .74 + sin(T * 1.7) * .055; p.mouth = 'sleep'; p.lid = 1 } else if (m === 'shock') { st.sy.t = 1.26 - ramp(t, .25, .8) * .2 + sin(T * 45) * .02; p.arm = .9; p.mouth = 'o'; p.open = .75; p.lid = 0; p.eye = 1.22; p.hop = t < .3 ? sin(PI * t / .3) * 11 : 0; p.dx = round(sin(T * 50)) * .6 }
  }
  const dims = gl => { const o = gl && gl.ooze, q = o ? sin(clamp(o.t / .34, 0, 1) * PI) : 0, w = st.size * (1 + q * .5), s = clamp(st.sy.x, .36, 1.5) * (1 - q * .86) ; return { w: w / Math.pow(s, .62) * (1 + pose.puff * .1), h: w * .86 * s } }

  // onderweg draagt hij de bovenste drie hoeden, de rest van de toren wacht op de troon
  const isAway = gl => !!gl && H.S.phase === 'night' && gl.home === false, wornOf = gl => isAway(gl) ? (gl.hats || []).slice(-3) : gl.hats || []
  const update = dt => {
    const gl = H.S && H.S.gloop; if (!gl) return
    dt = min(dt, .1); const away = isAway(gl), goal = away ? 25 + clamp(gl.level || 1, 1, 5) * .6 : 30 + (clamp(gl.level || 1, 1, 10) - 1) * 22 / 9
    if (!st.size) st.size = goal; if (goal > st.size + .4 && goal - st.size < 4 && st.size === st.goal) { st.sy.v += 5; st.wob.v += 60 } st.goal = goal; st.size += clamp(goal - st.size, -dt * 40, dt * 40); if (abs(goal - st.size) < .01) st.size = goal
    const m = gl.mood || 'idle', mt = gl.moodT || 0
    if (m !== st.mood || mt < st.mt - .05) { st.mood = m; st.fired = 0; if (m === 'spit') st.wob.v += 40; if (m === 'shock') for (const h of st.hats) h.vy = -70 - Math.random() * 90 }
    st.mt = mt; setPose(gl); if (abs(gl.vx || 0) > 12 && !gl.ooze && !(gl.stun > 0)) { const s = sin((gl.walk || 0) * .13); pose.hop = max(pose.hop, abs(s) * 5); st.sy.t *= 1 + (abs(s) - .5) * .3; st.lean.t = gl.vx * .06 * (st.flip ? -1 : 1) } const aw = isAway(gl); if (st.aw !== aw) { st.aw = aw; st.hot = 0; st.n = -1; st.extra = 0 } if ((gl.dir || -1) > 0 !== !!st.flip) { st.flip = gl.dir > 0; st.lean.x *= -1 }
    const x = gl.x || H.GLOOP.x, y = gl.y || H.GLOOP.y
    if (m === 'slam' && mt >= .12 && !st.fired) { st.fired = 1; st.sy.x = min(st.sy.x, .5); st.sy.v = -1; st.wob.v += 130; splash(x, y, 14, 120) }
    if (m === 'bite' && mt >= .17 && !st.fired) { st.fired = 1; st.wob.v += 90; for (let i = 0; i < 5; i++) drop(x + 60 * (gl.dir || -1), y - 16, -60 + Math.random() * 100, -60 - Math.random() * 60, i === 0) }
    if (m === 'spit' && mt >= .14 && !st.fired) { st.fired = 1; st.lean.v += 60; for (let i = 0; i < 6; i++) drop(x - st.size * .55, y - st.size * .35, -90 - Math.random() * 110, -60 + Math.random() * 60, i < 2) }
    const n = dt > .02 ? Math.ceil(dt / .017) : 1, d = dt / n
    // kijken naar de dichtstbijzijnde held
    let near = null, bd = 1e9; const face = y - st.size * .45
    for (const h of H.S.heroes || []) { if (h.state === 'eaten' || h.state === 'dying') continue; const q = (h.x - x) ** 2 + (h.y - 10 - face) ** 2; if (q < bd) { bd = q; near = h } }
    if (near) { const l = sqrt(bd) || 1; st.lx.t = (near.x - x) / l; st.ly.t = (near.y - 10 - face) / l } else if ((st.look -= dt) < 0) { st.look = .8 + Math.random() * 2.4; const a = Math.random(); st.lx.t = a < .3 ? 0 : Math.random() * 2 - 1; st.ly.t = a < .3 ? 0 : Math.random() * 1.3 - .7 }
    if (pose.look) { st.lx.t = pose.look[0]; st.ly.t = pose.look[1] }
    if ((st.blink -= dt) < 0) st.blink = Math.random() < .2 ? .28 : 1.6 + Math.random() * 3
    if (m === 'idle' && !near) { if ((st.yawn -= dt) < 0) st.yawn = 11 + Math.random() * 12 } else st.yawn = max(st.yawn, 6)
    if ((st.drip -= dt) < 0) { st.drip = 1.2 + Math.random() * 2.5; const s = Math.random() < .5 ? -1 : 1; drop(x + s * st.size * .44, y - st.size * (.25 + Math.random() * .2), s * 5, 0, 0) }
    for (let i = 0; i < n; i++) { go(st.sy, d); go(st.lean, d); go(st.wob, d); go(st.lx, d); go(st.ly, d); hats(gl, x, y, d) }
    for (const p of drops) if (p.l > 0) { p.l -= dt; if (p.w) continue; p.vy += 420 * dt; p.x += p.vx * dt; p.y += p.vy * dt; if (p.y >= y) { p.y = y; p.w = 1; p.l = min(p.l, .5) } }
  }

  // hoedentoren: elke hoed volgt de vorige met vertraging en kan loskomen
  const top = (gl, x, y) => { const d = dims(gl); return { x: x + pose.dx + st.lean.x * .9 - d.w * pose.reach * .2, y: y - pose.hop - d.h + 3 + max(0, pose.reach) * 5 } }
  const hats = (gl, x, y, dt) => {
    const ids = wornOf(gl), a = st.hats
    if (st.n < 0 || abs(ids.length - st.n) > 3) { a.length = 0; st.n = 0 }
    if (st.extra) { if (ids.length === st.n) st.n -= min(st.extra, 11); st.extra = 0 }
    while (st.n > ids.length) { st.n--; if (a.length > st.n || a.length === 12) a.pop() }
    while (st.n < ids.length) {
      st.n++; const quick = ids.length - st.n > 11; if (quick) continue
      const h = { x, y: 0, vx: 0, vy: 0, r: 0, vr: 0, fly: -1, wait: 0, pop: 0, side: H.hash(st.n) - .5 }
      if (st.hot) { const f = st.from && H.t - st.from.t < .5 ? st.from : { x: x - 6, y: y - st.size - 70 }; h.fly = 0; h.fx = f.x; h.fy = f.y; if (H.fx?.hatsInAir && st.from) { h.wait = 1.05 + abs(x - f.x) / 900; h.fly = .8 } } else h.fly = -2
      a.push(h); if (a.length > 12) a.shift()
    }
    st.hot = 1
    const b = top(gl, x, y); let sx = b.x, sy = b.y, r = clamp(st.lean.x * .018, -.3, .3), base = ids.length - a.length
    for (let i = 0; i < a.length; i++) {
      const h = a[i], s = H.hatart ? H.hatart.size(ids[base + i]).sit + 1 : 7
      const tx = sx + h.side * 1.6, ty = sy
      if (h.fly === -2) { h.x = tx; h.y = ty; h.fly = -1 }
      if (h.wait > 0) { h.wait -= dt * H.opts.speed * (H.camera.slow || 1) * (H.paused ? 0 : 1); h.x = tx; h.y = ty - 8; h.fx = tx; h.fy = ty - 26; h.py = ty; continue } // fx laat hem nog vliegen
      if (h.fly >= 0) { // met een boog naar de top, dan plof
        h.fly += dt * 2; const k = min(1, h.fly), e = k * k * .6 + k * .4; h.x = lerp(h.fx, tx, e); h.y = lerp(h.fy, ty, e) - sin(PI * k) * (h.fy > ty - 40 && h.fx === tx ? 0 : 34); h.r = (1 - k) * -7
        if (k >= 1) { h.fly = -1; h.vy = 0; h.r = 0; h.pop = 1; st.sy.v -= 2.6; st.wob.v += 26; for (let j = 0; j < i; j++) a[j].pop = max(a[j].pop, .5) }
      } else {
        h.vx += ((tx - h.x) * (300 - i * 8) - h.vx * 15) * dt; h.x += h.vx * dt; h.x = clamp(h.x, tx - 5, tx + 5)
        h.vy += 900 * dt; h.y += h.vy * dt
        if (h.y >= ty) { const up = (ty - (h.py ?? ty)) / dt; if (h.vy > 90) { h.pop = min(1, h.vy / 260); h.vy *= -.28 } else h.vy = clamp(up, -170, 0) * .7; h.y = ty }
        const tr = r + (h.x - tx) * -.07 + h.side * .12; h.vr += ((tr - h.r) * 190 - h.vr * 13) * dt; h.r = clamp(h.r + h.vr * dt, -.7, .7)
      }
      h.py = ty; h.pop = max(0, h.pop - dt * 5)
      const q = s - h.pop * 2; sx = h.x + sin(h.r) * q; sy = min(ty, h.y) - cos(h.r) * q; r = h.r * .85
      if (h.fly >= 0) { sx = tx; sy = ty - s }
    }
  }

  // ---- tekenen ----
  const Bx = new Float32Array(24) // bollen: x,y,1/rx,1/ry
  const ell = (cx, cy, rx, ry, f) => { for (let y = Math.ceil(cy - ry); y <= cy + ry; y++) { const v = (y - cy) / ry, w = rx * sqrt(max(0, 1 - v * v)); for (let x = Math.ceil(cx - w); x <= cx + w; x++) f(x, y, (x - cx) / rx, v) } }
  const body = (d, x0, floorY, lean, head) => {
    F.fill(-1); const { w, h } = d, rx = w / 2, wob = st.wob.x, T = H.t
    const yb = floorY, foot = clamp(h * .16, 3, 8)
    const ax = max(1, floor(x0 - rx * 1.45 - abs(lean) * 1.2 - abs(wob) - (head ? head.r + head.d + 8 : 0) - 4)), bx = min(W - 2, Math.ceil(x0 + rx * 1.45 + 8 + abs(lean) * 1.2 + abs(wob))), ay = max(1, floor(min(yb - h, head ? head.y - head.r - 4 : 999) - 5)), by = min(HH - 2, yb)
    // voetjes: kleine lobben die mee kwabben
    const lob = [[-rx * .82 + sin(T * 1.9) * .8 - wob * .25, rx * .34], [rx * .8 + sin(T * 1.6 + 2) * .8 + wob * .25, rx * .36], [rx * .15 + sin(T * 1.3) * 2, rx * .5]]
    const air = pose.hop > 1, av = .19 + pose.arm * .27, asw = lean * av * av, al = [[x0 + asw - rx * (.97 + pose.arm * .13), yb - h * av], [x0 + asw + rx * (.97 + pose.arm * .13), yb - h * (av + (pose.mouth === 'joy' ? sin(T * 14.4) * .05 : 0))]], ar = 2 + rx * .11, arms = !pose.flat && !(head && head.d > 12)
    for (let y = ay; y <= by; y++) {
      const v = (yb - y) / h, sw = lean * v * v + wob * .5 * sin(v * 4.2) * v, wd = rx * (1 + wob * .012 * cos(v * 6))
      const q = v > .3 ? Math.pow((v - .3) / .7, 2.4) : Math.pow((.3 - v) / (air ? .33 : .37), 3)
      for (let x = ax; x <= bx; x++) {
        const u = abs(x - x0 - sw) / wd; let f = 1 - q - u * u * (u > .7 ? .6 + u * .5714 : 1)
        if (!air && v < .5) for (let k = 0; k < 3; k++) { const a = (x - x0 - lob[k][0]) / lob[k][1], b = (yb - 1 - y) / foot, e = (1 - a * a - b * b) * .5; const m = .45 - abs(f - e); f = max(f, e); if (m > 0) f += m * m * .5 }
        if (head) {
          let a = (x - head.x) / (head.r * 1.06), b = (y - head.y) / head.r, e = 1 - a * a - b * b // kop
          const s = clamp((x - head.x) / (x0 - head.x || 1), 0, 1), ny = lerp(head.y + 2, yb - h * .42, s * s), nr = head.r * (.5 + .5 * abs(s - .45) * 1.4), c = (y - ny) / nr; if (x >= head.x && x <= x0) { const z = 1 - c * c; const m = .5 - abs(e - z); e = max(e, z); if (m > 0) e += m * m * .5 }
          const m = .5 - abs(f - e); f = max(f, e); if (m > 0) f += m * m * .5
        }
        if (arms) for (let k = 0; k < 2; k++) { const a = (x - al[k][0]) / ar, b = (y - al[k][1]) / (ar * (1 + pose.arm * .55)), e = (1 - a * a - b * b) * .55; if (e < -1) continue; const m = .3 - abs(f - e); f = max(f, e); if (m > 0) f += m * m * .6 }
        F[y * W + x] = f
      }
    }
    // kleuren: donkere kern, lichte rand, licht dat rechtsonder weer naar buiten komt
    for (let y = ay; y <= by; y++) for (let x = ax; x <= bx; x++) {
      const i = y * W + x, f = F[i]; if (f <= 0) continue
      const gx = F[i + 1] - F[i - 1], gy = (y >= by ? F[i] - F[i - W] : (F[i + W] - F[i - W]) * .5) * 2, gm = sqrt(gx * gx + gy * gy) + 1e-4, dist = 2 * f / gm
      const nx = -gx / gm, ny = -gy / gm
      if (dist < 1.05 || (y === by && !air && dist < 2)) { P[i] = nx + ny < -.5 ? LINE2 : LINE; continue }
      const z = min(1, f), r = sqrt(1 - z), li = (-nx * .55 - ny * .83) * r
      let t = 5.5 - z * 2.1 + li * 1.7 + (dist < 2.3 ? 1.5 : 0)
      const bk = (nx * .6 + ny * .62) * r; if (bk > .35 && dist > 2.2) t += (bk - .35) * 5.5
      t += ((x + y) & 1 ? .16 : -.16)
      P[i] = COL[t < 0 ? 0 : t > 8 ? 8 : t | 0]
    }
    return by
  }
  const eye = (cx, cy, rx, ry, lx, ly, lid, brow, side) => {
    cx = floor(cx) + .5; cy = floor(cy) + .5
    if (lid < 0) { // lachoogjes: boogje omhoog
      for (let i = -floor(rx); i <= rx; i++) { const y = round(cy + 1.4 - sqrt(max(0, 1 - (i / rx) ** 2)) * ry * .72), x = floor(cx) + i; set(x, y, DARK); set(x, y + 1, DARK); if (abs(i) < rx - 1) set(x, y - 1, LINE2) } return
    }
    if (lid >= .92) { for (let i = -floor(rx); i <= rx; i++) { const y = round(cy + sqrt(max(0, 1 - (i / rx) ** 2)) * ry * .34 + .5), x = floor(cx) + i; set(x, y, DARK); set(x, y + 1, LINE2) } return }
    const cut = cy - ry + 2 * ry * lid, px = cx + lx * rx * .3, py = cy + ly * ry * .26 + (lid > .3 ? ry * lid * .3 : 0), pr = rx * .69, pq = ry * .7
    ell(cx, cy, rx + 1, ry + 1, (x, y) => set(x, y, LINE))
    ell(cx, cy, rx, ry, (x, y, u, v) => {
      const c = cut + brow * side * u * ry * .42
      if (y < c - .5) return set(x, y, y < c - 1.5 ? COL[5] : LID)
      const a = (x - px) / pr, b = (y - py) / pq, q = a * a + b * b
      if (q <= 1) { set(x, y, q > .3 && b > .3 ? PUP2 : PUP); if (q > .3 && b > .3) lit(x, y, rgb('2a49a8', 60)) } else { set(x, y, v < -.45 || y < c + .6 ? EYE2 : EYE); lit(x, y, rgb('5f8f6c', 60)) }
    })
    const k = rx > 4.4 ? 2 : 1, hx = floor(px - pr * .55), hy = max(floor(py - pq * .62), Math.ceil(cut))
    for (let j = 0; j <= k; j++) for (let i = 0; i <= k; i++) if (!(k === 2 && i === 2 && j === 2)) { set(hx + i, hy + j, WHITE); lit(hx + i, hy + j, rgb('ffffff', 170)) }
    set(floor(px + pr * .4), floor(py + pq * .42), rgb('b9d4ff'))
  }
  const tooth = (x, y, dir, big) => { x = round(x); y = round(y); for (let j = 0; j < (big ? 3 : 2); j++) for (let i = 0; i < 3 - j * (big ? 1 : 2); i++) set(x + i + (big ? (j === 2 ? 1 : 0) : j), y + j * dir, i === 2 ? TOOTH2 : TOOTH) }
  const mouth = (kind, cx, cy, s, o) => {
    cx = round(cx); cy = round(cy)
    if (kind === 'grin') { // scheef lachje met een hoektand
      const w = round(s * .19); for (let i = -w; i <= w; i++) { const y = cy + round((1 - (i / w) ** 2) * s * .055 - (i > 0 ? i / w * .8 : 0)); set(cx + i, y, DARK); if (abs(i) < w - 1) set(cx + i, y + 1, MOUTH) }
      set(cx - w - 1, cy - 1, DARK); set(cx + w + 1, cy - 2, DARK); const tx = cx - round(w * .55), ty = cy + round(s * .04); set(tx, ty + 1, TOOTH); set(tx + 1, ty + 1, TOOTH); set(tx, ty + 2, TOOTH); if (s > 38) { set(tx + 1, ty + 2, TOOTH2); set(tx, ty + 3, TOOTH) } const rx = cx + round(w * .45); set(rx, ty + 1, TOOTH); set(rx + 1, ty + 1, TOOTH2); return
    }
    if (kind === 'sad') { const w = round(s * .13); for (let i = -w; i <= w; i++) { const y = cy + 3 - round((1 - (i / w) ** 2) * s * .07); set(cx + i, y, DARK); if (abs(i) < w - 1) set(cx + i, y + 1, LINE2) }; return }
    if (kind === 'sleep') { const r = s * .05 + 1 + sin(H.t * 1.7) * .5; ell(cx + .5, cy + .5, r + .6, r, (x, y) => set(x, y, MOUTH)); const z = r + 1; for (let j = 0; j < 3; j++) set(cx + round(z), cy + 1 + j, rgb('b8f4ff')); return }
    if (kind === 'chew') { const w = round(s * .17), a = sin(H.t * 26); for (let i = -w; i <= w; i++) { const y = cy + round(sin(i * .75 + a * 1.6) * 1.3); set(cx + i, y, DARK); set(cx + i, y + 1, LINE2) }; set(cx - w - 1, cy - 1, DARK); set(cx + w + 1, cy - 1, DARK); return }
    if (o < .06) { set(cx, cy, DARK); set(cx + 1, cy, DARK); set(cx - 1, cy, DARK); return }
    let rx = s * .2, ry = s * .17 * o, half = 0
    if (kind === 'o') { rx = s * (.07 + .05 * o); ry = s * .15 * o } else if (kind === 'yawn') { rx = s * (.09 + .07 * o); ry = s * .19 * o } else if (kind === 'joy') { rx = s * .2; ry = s * .22; half = 1 } else if (kind === 'maw') { rx = s * (.26 + .1 * o); ry = s * (head0 ? .3 : .34) * o }
    rx = max(1.6, rx); ry = max(1.3, ry); const yy = half ? cy - 2 : cy
    ell(cx, yy, rx + 1, ry + 1, (x, y) => { if (!half || y >= yy - 1) set(x, y, LINE) })
    ell(cx, yy, rx, ry, (x, y, u, v) => { if (half && y < yy) return; set(x, y, v < -.35 ? MOUTH2 : MOUTH); if (v > .3 && abs(u) < .75) { const a = u / .72, b = (v - 1) / .72; if (a * a + b * b < 1) set(x, y, v < .5 ? TONG2 : TONG) } })
    if (kind === 'maw') { const n = max(2, round(rx / 2.6)); for (let i = 0; i < n; i++) { const u = (i + .5) / n * 2 - 1, e = sqrt(1 - u * u * .92) * ry; tooth(cx + u * rx * .86 - 1, yy - e + 1, 1, ry > 7); if (ry > 5 && i % 2 === 0) tooth(cx + u * rx * .75 - 1, yy + e * .92 - 1, -1, 0) } } else if (kind !== 'o') { tooth(cx - rx * .55, half ? yy : yy - ry * .72, 1, s > 40); tooth(cx + rx * .25, half ? yy : yy - ry * .72, 1, 0) }
  }
  // schaduw op de vloer, een keer gebakken
  let shade, head0 = false
  const draw = (ctx, emi, gl) => {
    if (!gl) return
    if (!st.size) { st.size = 30 + (clamp(gl.level || 1, 1, 10) - 1) * 22 / 9; setPose(gl) }
    if (isAway(gl) && H.hatart) { const l = gl.hats.slice(0, -3).slice(-12); let y = 281; for (let i = 0; i < l.length; i++) { H.hatart.draw(ctx, l[i], 566 + round((H.hash(i + 3) - .5) * 4 + sin(H.t * 1.3 + i * .5) * i * .16), y, { emi }); y -= H.hatart.size(l[i]).sit } }
    const X = round(gl.x || H.GLOOP.x), Y = round(gl.y || H.GLOOP.y), d = dims(gl), T = H.t, p = pose, s = st.size
    if (!shade) { const c = H.mk(100, 12); for (let i = 0; i < 12; i++) { const w = sqrt(1 - ((i - 5.5) / 6) ** 2) * 50; c.fillStyle = i > 2 && i < 9 ? 'rgba(8,20,40,.55)' : 'rgba(8,20,40,.3)'; c.fillRect(round(50 - w), i, round(w * 2), 1) } shade = c.canvas }
    const shw = d.w * (1.3 - p.hop * .009); ctx.drawImage(shade, round(X + p.dx - shw / 2), Y - 3, round(shw), 7)
    P.fill(0); E.fill(0)
    const fy = OY - round(p.hop), x0 = OX + p.dx, lean = st.lean.x
    // uitrekken naar links bij de hap
    const rc = p.reach > .02 ? p.reach * (s * .35 + 52) : 0, mid = fy - d.h * .45
    const head = rc > 3 ? { x: x0 - rc, y: min(mid - sin(p.reach * PI) * 3, fy - s * .52 * p.reach), r: s * lerp(.4, .46 + p.open * .06, p.reach), d: rc } : null
    head0 = !!head; body(d, x0, fy, lean, head)
    // drijvende spullen en bubbels, half doorschijnend in het lijf
    const inb = (x, y) => x > 0 && y > 0 && x < W && y < HH && F[y * W + x] > .1
    for (const [n, fx, fv, lv, ph] of FLOAT) {
      if ((gl.level || 1) < lv) continue; const [r, pal] = ITEMS[n], a = sin(T * .8 + ph) * .03, v = fv + a, bx = round(x0 + fx * d.w * (1 - v * v * .25) + lean * v * v + st.lean.v * -.02 - r[0].length / 2 + sin(T * .5 + ph) * 1.2), by = round(fy - v * d.h - r.length / 2 - 1)
      for (let j = 0; j < r.length; j++) for (let i = 0; i < r[j].length; i++) { const c = pal[r[j][i]], x = bx + i, y = by + j; if (c && inb(x, y)) { const q = y * W + x; P[q] = mix(P[q], c, .78) } }
    }
    for (const b of BUB) { const v = (T * b.s + b.o) % 1, x = round(x0 + b.x * d.w * (1 - v * .4) + lean * v * v + sin(T * 2 + b.o * 9) * 1.3), y = round(fy - 3 - v * (d.h - 6)); if (!inb(x, y)) continue; if (b.r > 1.2) { for (const [i, j] of [[0, -1], [-1, 0], [1, 0], [0, 1]]) if (inb(x + i, y + j)) { const q = (y + j) * W + x + i; P[q] = mix(P[q], COL[8], i + j < 0 ? .75 : .4) } } else if (inb(x, y)) { const q = y * W + x; P[q] = mix(P[q], COL[8], .6) } }
    // glans linksboven
    { const gx = x0 - d.w * .27 + lean * .6, gy = fy - d.h * .8; ell(gx, gy, max(2, d.w * .085), max(1.4, d.h * .06), (x, y) => { if (inb(x, y)) P[y * W + x] = COL[9] }); const a = round(gx - d.w * .09), b = round(gy + d.h * .13); if (inb(a, b)) { set(a, b, COL[9]); set(a, b + 1, COL[8]) } }
    // gezicht
    const lk = st.lx.x * (st.flip ? -1 : 1), lv = st.ly.x, cx = (head ? head.x : x0 + lean * .3) + lk * s * .045 - (p.mouth === 'maw' && head ? 1 : 0), ey = (head ? head.y - head.r * (.2 + p.open * .42) : fy - d.h * (.5 + .02 * (1 - lv))) + (p.flat ? 1 : 0)
    const big = s < 36 ? 1.1 : 1, er = s * .112 * p.eye * big, eh = min(s * .142 * p.eye * big, d.h * .24), gap = s * (head ? .17 : .195)
    let lid = p.lid; if (lid >= 0 && lid < .9) { const b = st.blink; if (b < .13) lid = b < .03 || b > .1 ? .6 : 1 }
    const my = ey + eh + s * (.065 + (p.mouth === 'maw' ? .2 * p.open : p.mouth === 'yawn' ? .12 * p.open : p.mouth === 'o' ? .08 : 0)), ch = round(ey + eh + s * .03)
    if (p.mouth !== 'maw') for (const k of [-1, 1]) { const bx = round(cx + k * s * .3), w = s > 40 ? 3 : 2; for (let j = 0; j < 2; j++) for (let i = -w + j; i <= w - j; i++) if (inb(bx + i, ch + j)) { const q = (ch + j) * W + bx + i; P[q] = mix(P[q], BLUSH, .8) } }
    if (p.puff > .3) for (const k of [-1, 1]) ell(cx + k * s * .24, my + 1, s * .1, s * .09, (x, y) => { if (inb(x, y)) P[y * W + x] = COL[7] })
    mouth(p.mouth, cx, p.flat ? min(my, fy - 5) : my, s, p.open)
    eye(cx - gap, ey, er, eh, lk, lv, lid, p.brow, 1); eye(cx + gap, ey, er, eh, lk, lv, lid, p.brow, -1)
    if (p.tear) for (const k of [-1, 1]) { const q = (T * .7 + (k > 0 ? .5 : 0)) % 1, x = round(cx + k * (gap + er * .5)), y = round(ey + eh + q * s * .26); set(x, y, TEAR); set(x, y + 1, TEAR); set(x + 1, y + 1, TEAR); set(x, y - 1, WHITE); lit(x, y, rgb('8fdcff', 160)) }
    g.putImageData(im, 0, 0); ge.putImageData(ie, 0, 0)
    const put = (c, k) => { if (st.flip) { c.save(); c.translate(2 * X + 1, 0); c.scale(-1, 1); c.drawImage(k, X - OX, Y - OY); c.restore() } else c.drawImage(k, X - OX, Y - OY) }
    if (gl.inv > 0 && !(gl.stun > 0) && floor(T * 14) % 2) ctx.globalAlpha = .45
    put(ctx, g.canvas); ctx.globalAlpha = 1; emi.globalCompositeOperation = 'destination-out'; put(emi, g.canvas); emi.globalCompositeOperation = 'source-over'; put(emi, ge.canvas)
    if (p.mouth === 'sleep') { // zzz en snotbel
      const b = (sin(T * 1.7) + 1) * .5, r = round(1 + b * 3), nx = round(X - OX + cx + 3), ny = round(Y - OY + my - 3); ctx.fillStyle = '#bff3ff'; ctx.fillRect(nx, ny - r, r * 2, 1); ctx.fillRect(nx, ny + r, r * 2, 1); ctx.fillRect(nx - 1, ny - r + 1, 1, r * 2 - 1); ctx.fillRect(nx + r * 2, ny - r + 1, 1, r * 2 - 1); ctx.fillRect(nx + 1, ny - r + 2, 1, 1)
      for (let i = 0; i < 3; i++) { const k = (T * .4 + i / 3) % 1, zx = round(X + s * .5 + k * 14 + sin(k * 7) * 3), zy = round(Y - d.h - k * 26), n = 3 + floor(k * 3); for (const c of [ctx, emi]) { c.globalAlpha = (1 - k) * (c === emi ? .5 : 1); c.fillStyle = '#c9ffe4'; c.fillRect(zx, zy, n, 1); c.fillRect(zx, zy + n - 1, n, 1); for (let j = 1; j < n - 1; j++) c.fillRect(zx + n - 1 - j, zy + j, 1, 1); c.globalAlpha = 1 } }
    }
    // hoeden
    const ids = wornOf(gl), a = st.hats, base = ids.length - a.length
    if (H.hatart) for (let i = 0; i < a.length; i++) if (ids[base + i] && a[i].wait <= 0) { const h = a[i]; H.hatart.draw(ctx, ids[base + i], h.x, h.y + 1, { rot: h.r, emi }) }
    // druppels
    for (const q of drops) if (q.l > 0) { const x = round(q.x), y = round(q.y); if (q.w) { ctx.fillStyle = RCSS[4]; ctx.fillRect(x - 1, y - 1, q.b ? 5 : 3, 1) } else { const n = q.b ? 3 : 2; ctx.fillStyle = RCSS[3]; ctx.fillRect(x, y - n, n, n); ctx.fillStyle = RCSS[7]; ctx.fillRect(x, y - n, n - 1, n - 1); } }
    H.light(X - rc * .5, Y - p.hop - d.h * .5, 58 + s * .8, [.42, 1, .65], .45)
  }
  const RCSS = RAMP.map(h => '#' + h)
  H.gloopart = { init() { st.n = -1; st.hot = 0 }, update, draw, // toren: plek waar een nieuwe hoed landt, handig voor vliegende hoeden
    hatTop: () => { let a = null; for (const h of st.hats) if (h.wait <= 0) a = h; const gl = H.S?.gloop; return a ? { x: a.x, y: a.y - 7 } : gl ? top(gl, gl.x, gl.y) : { x: H.GLOOP.x, y: H.GLOOP.y - 40 } } }
})()
