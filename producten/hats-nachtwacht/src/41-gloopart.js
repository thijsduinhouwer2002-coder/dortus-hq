'use strict'
;(() => {
  // Gloop: een zacht lichaam van samenvloeiende bollen, elk beeld opnieuw in een klein pixelvel gerekend (nooit teruggelezen).
  // Hij wordt nooit gespiegeld: het licht blijft links boven, alleen zijn gezicht en zijn massa schuiven mee met de kijkrichting (st.fd).
  const W = 216, HH = 150, OX = 108, OY = 124 // vel en plek van de voeten daarin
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
  const { sin, cos, abs, max, min, sqrt, round, floor, sign, atan2, PI } = Math, clamp = H.clamp, lerp = H.lerp
  const ramp = (t, a, b) => H.ease(clamp((t - a) / (b - a), 0, 1))
  const RCSS = RAMP.map(h => '#' + h)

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

  // ---- toestand: een per Gloop, zodat een portret of een verhaalplaatje de speler niet in de war stuurt ----
  const spr = (v = 0, k = 200, c = 11) => ({ x: v, v: 0, t: v, k, c })
  const go = (s, dt) => { s.v += ((s.t - s.x) * s.k - s.v * s.c) * dt; s.x += s.v * dt }
  const fresh = () => ({
    size: 0, goal: 0, sy: spr(1, 230, 11), lean: spr(0, 150, 9), wob: spr(0, 330, 6), lx: spr(0, 160, 16), ly: spr(0, 160, 16), sl: spr(0, 300, 17), fd: spr(-1, 620, 40), duck: 0,
    blink: 2, yawn: 14, mood: '', mt: 9, gt: 9, fired: 0, look: 0, drip: 1, hats: [], from: null, back: null, hot: 0, th: 0,
    wk: 0, ph: 0, vx: 0, px: 0, py: 0, cam: 0, rush: 0, chew: 0, rd: 48, joy: 0, stT: 0, hopT: 9, hopH: 0, oo: null, pop: 9, fl: 0, airT: 0, warn: 0, help: 0, helpX: 0, tip: 0, away: false, turn: 9, quiet: false,
    p: { arm: 0, hop: 0, reach: 0, mouth: 'grin', open: 0, eye: 1, lid: .16, brow: 0, puff: 0, dx: 0, look: null, flat: 0, tear: 0, ws: 1, cheek: 0, tail: 0 }
  })
  const main = fresh(); let st = main
  const others = new WeakMap() // losse Gloops: portretten en verhaal

  // ---- druppels ----
  const drops = Array.from({ length: 48 }, () => ({ l: 0 })); let di = 0
  const drop = (x, y, vx, vy, big, fy) => { if (st.quiet) return; const d = drops[di = (di + 1) % drops.length]; d.x = x; d.y = y; d.vx = vx; d.vy = vy; d.l = 1.2; d.b = big; d.w = 0; d.fy = fy ?? H.S.gloop.y }
  const splash = (x, y, n, p, r = 14) => { for (let i = 0; i < n; i++) { const a = PI + (i + .5) / n * PI + (Math.random() - .5) * .4; drop(x + cos(a) * r, y - 2, cos(a) * p * (.6 + Math.random() * .7), sin(a) * p * (.5 + Math.random() * .8), i % 3 === 0, y) } }

  // ---- slijmspoor: natheid per twee pixels en per vloer, droogt op in vlekken ----
  const CELL = 1200, wet = [0, 1, 2, 3].map(() => ({ a: new Float32Array(CELL), lo: CELL, hi: -1 })), DRY = Float32Array.from({ length: CELL }, (_, i) => H.hash(i * 3.7) * .45)
  const floorOf = gl => H.S.phase === 'intro' ? 3 : gl.y <= 194 ? 0 : gl.y <= 262 ? 1 : 2
  const soak = (f, a, b, v) => { const w = wet[f]; a = max(0, floor(a / 2)); b = min(CELL - 1, floor(b / 2)); if (b < a) return; w.lo = min(w.lo, a); w.hi = max(w.hi, b); for (let i = a; i <= b; i++) if (w.a[i] < v) w.a[i] = v }
  const dryUp = dt => { for (const w of wet) if (w.hi >= w.lo) { let lo = CELL, hi = -1; for (let i = w.lo; i <= w.hi; i++) if (w.a[i] > 0) { w.a[i] = max(0, w.a[i] - dt * .36); if (w.a[i] > 0) { if (i < lo) lo = i; hi = i } } w.lo = lo; w.hi = hi } }
  const wetCol = [RCSS[1], RCSS[2], RCSS[3], RCSS[5]]
  const drawWet = (ctx, emi, cam) => {
    for (let f = 0; f < 4; f++) {
      const w = wet[f]; if (w.hi < w.lo || (f === 3) !== (H.S.phase === 'intro')) continue; const y = f === 3 ? w.y || 300 : H.LANES[f]
      let run = -1, lv = -1
      for (let i = w.lo; i <= w.hi + 1; i++) {
        const v = i <= w.hi ? w.a[i] : 0, l = v <= DRY[i % CELL] ? -1 : v > .82 ? 3 : v > .55 ? 2 : v > .28 ? 1 : 0
        if (l !== lv) { if (lv >= 0) { ctx.fillStyle = wetCol[lv]; ctx.fillRect(run * 2 - cam, y - (lv > 2 ? 1 : 0), (i - run) * 2, lv > 2 ? 2 : 1); if (lv > 1) { emi.globalAlpha = .1 * lv; emi.fillStyle = RCSS[4]; emi.fillRect(run * 2 - cam, y, (i - run) * 2, 1); emi.globalAlpha = 1 } } run = i; lv = l }
      }
    }
  }

  // ---- gebeurtenissen ----
  H.on('hatGet', d => { main.from = d && d.x != null ? { x: d.x, y: d.y, t: H.t, fx: 1 } : null })
  H.on('hatBack', d => { main.from = d && d.x != null ? { x: d.x, y: d.y, t: H.t, fx: 0 } : null })
  H.on('hatGrab', () => { main.joy = .55; main.hopT = 0; main.hopH = 8; main.sy.v += 3 })
  H.on('bite', d => { if (d && d.hit) main.chew = 1.25 })
  H.on('gloopHit', d => { main.stT = 0; main.chew = 0; main.sy.x = .55; main.wob.v += 160; const g = H.S?.gloop; if (g) splash(g.x, g.y, 9, 110); main.lean.v += (d.h?.face || 1) * 160 })

  // ---- waar is hij? ----
  // onderweg draagt hij de bovenste drie hoeden, de rest van de toren wacht op de troon
  const isAway = gl => !!gl && H.S?.phase === 'night' && gl.home === false
  const roomOf = gl => H.S?.phase === 'intro' || gl !== H.S?.gloop ? 900 : gl.x < 488 ? 46 : 182 // vrije hoogte boven de vloer
  const goalOf = gl => { const l = clamp(gl.level || 1, 1, 10); return isAway(gl) ? 27 + min(l, 5) * .6 : 30 + (l - 1) * 22 / 9 }

  // ---- houding ----
  const HOP = 34 // px per hopje
  const setPose = (gl, dt) => {
    const p = st.p, t = st.mt, T = H.t, m = gl.mood || 'idle', D = gl.dir > 0 ? 1 : -1, small = roomOf(gl) < 60
    p.hop = p.reach = p.open = p.puff = p.dx = p.flat = p.tear = p.brow = p.cheek = p.tail = 0; p.ws = 1; p.arm = sin(T * 2.3) * .04; p.eye = 1; p.lid = .16; p.mouth = 'grin'; p.look = null; st.sy.t = 1; st.lean.t = sin(T * 1.1) * .8; let face = D
    const idle = m === 'idle' || m === 'happy' && isAway(gl) && abs(gl.vx || 0) > 12
    if (idle) {
      st.sy.t = 1 + sin(T * 2.3) * .035
      if (st.yawn < 1.9) { const y = 1.9 - st.yawn, k = ramp(y, 0, .5) * (1 - ramp(y, 1.35, 1.8)); p.mouth = 'yawn'; p.open = k; p.lid = k > .5 ? 1 : .16 + k; st.sy.t = 1 + k * .16 }
    } else if (m === 'bite') { // inhouden, uitschieten, dichtklappen, terugveren
      p.reach = t < .07 ? 1.06 * Math.pow(t / .07, .6) : t < .17 ? 1.06 - (t - .07) * .7 : 1 - ramp(t, .17, .42)
      p.open = t < .1 ? .55 + .45 * ramp(t, 0, .05) : 1 - clamp((t - .11) / .04, 0, 1); p.mouth = t < .15 ? 'maw' : t < .44 ? 'chew' : 'grin'; p.brow = t < .44 ? 1 : 0
      st.sy.t = t < .17 ? .84 : t < .45 ? 1.07 : 1; p.dx = D * max(0, p.reach) * 7
    } else if (m === 'spit') {
      const a = ramp(t, -.03, .03), b = ramp(t, .035, .08), c = 1 - ramp(t, .22, .45)
      p.puff = a * (1 - b); p.mouth = t < .43 ? 'o' : 'grin'; p.open = t < .04 ? .2 : c; st.sy.t = t < .04 ? 1.16 : lerp(1, .86, c); st.lean.t = D * (t < .04 ? -7 : 10 * c); p.brow = 1; p.reach = b * c * .16; p.dx = D * (t < .04 ? -3 * a : 4 * c)
    } else if (m === 'slam') { // springt in .1 s (de klap in het spel komt bij de druk op de knop), ligt dan plat en veert na
      const hi = small ? 15 : 46
      if (t < .1) { p.hop = hi * cos(t / .1 * PI / 2) * min(1, t / .02); st.sy.t = small ? 1.05 : 1.28; p.arm = 1; p.mouth = 'maw'; p.open = .5 } else if (t < .27) { st.sy.t = .4; p.flat = 1; p.lid = 1 } else if (t < .5) { p.hop = (small ? 5 : 10) * sin(PI * (t - .27) / .23); st.sy.t = 1.12; p.lid = .3 } else st.sy.t = 1
      p.brow = t < .5 ? 1 : 0
    } else if (m === 'happy') {
      const b = T * 7.2, a = small ? .6 : 1; p.hop = abs(sin(b)) * 7 * a; st.sy.t = 1 + (abs(sin(b)) - .5) * .28 * a; st.lean.t = sin(b) * 6; p.dx = sin(b) * 3; p.arm = .75 + sin(b * 2) * .25; p.mouth = 'joy'; p.open = .8; p.lid = -1
    } else if (m === 'sad') { st.sy.t = .84 + sin(T * 1.6) * .015; p.mouth = 'sad'; p.lid = .24; p.brow = -.8; p.tear = 1; p.look = [D * .25, .8] } else if (m === 'sleep') { st.sy.t = .74 + sin(T * 1.7) * .055; p.mouth = 'sleep'; p.lid = 1 } else if (m === 'shock') { st.sy.t = 1.2 - ramp(t, .25, .8) * .15 + sin(T * 45) * .02; p.arm = .9; p.mouth = 'o'; p.open = .75; p.lid = 0; p.eye = 1.18; p.hop = t < .3 ? sin(PI * t / .3) * (small ? 5 : 11) : 0; p.dx = round(sin(T * 50)) * .6 }

    // lopen: neerkomen en plakken, afzetten, lang door de lucht. dx houdt de voet stil op de grond, zodat hij niet glijdt
    const k = st.wk, vd = sign(gl.vx || 0) || D
    if (k > .02 && !(gl.stun > 0)) {
      const c = st.ph < .4, q = c ? st.ph / .4 : (st.ph - .4) / .6, a = sin(PI * q)
      p.ws = 1 + k * (c ? -.23 * a : .17 * a); p.hop = max(p.hop, c ? 0 : a * (small ? 5 : 7) * k)
      p.dx += vd * k * (c ? lerp(4.5, -5, q) : lerp(-5, 4.5, H.ease(q))); st.lean.t = vd * k * (c ? lerp(1, 8, q) : lerp(9, 2, q)); p.tail = k * (c ? .4 + q * .6 : 1 - q * .5)
      if (idle) { p.brow = .35 * k; p.arm = c ? 0 : .3 * a * k }
    }
    // even blij: hoed gevonden
    if (st.joy > 0 && m !== 'bite' && m !== 'slam' && !(gl.stun > 0)) { p.mouth = 'joy'; p.open = .8; p.lid = -1; p.arm = max(p.arm, .9); p.brow = 0 }
    if (st.hopT < .3) p.hop = max(p.hop, sin(PI * st.hopT / .3) * min(st.hopH, small ? 8 : 99))
    // kauwen gaat door als hij alweer loopt
    if (st.chew > 0 && !(m === 'bite' && t < .16) && m !== 'slam' && m !== 'spit') { const c = st.chew; if (c > .28) { p.mouth = 'chew'; p.cheek = sin(T * 17); p.ws *= 1 + sin(T * 34) * .035; p.lid = max(p.lid, .34) } else { p.mouth = c > .12 ? 'gulp' : 'joy'; p.open = .7; p.lid = c > .12 ? 1 : -1; p.ws *= c > .12 ? 1.13 : .94 } }
    // een held haalt uit: grote ogen, achteruit hangen, bibberen
    if (st.warn && idle && !(gl.stun > 0)) { const w = st.warn, k2 = w.k; p.eye = 1.16 + k2 * .12; p.lid = 0; p.brow = -.9; p.mouth = 'eek'; p.open = .3 + k2 * .5; st.lean.t -= w.s * (3 + 5 * k2) * (1 - k * .7); p.dx += round(sin(T * 60)) * .7 * k2; p.look = [w.s, -.2]; p.arm = .5 + k2 * .4; if (k < .3) { face = w.s; st.sy.t = .92 } st.chew = min(st.chew, .3) }
    // helpen: hij buigt naar de val en likt
    else if (st.help > .02 && idle) { const h = st.help, d = clamp(st.helpX - gl.x, -24, 24), s = abs(d) > 6 ? sign(d) : D; if (k < .3) face = s; const lick = sin(T * 13); st.lean.t = s * h * (3 + lick * 2); p.dx += s * h * lick * 1.4 - (abs(d) > 14 ? 0 : s * h * 2); st.sy.t = lerp(st.sy.t, 1.06 - lick * .06, h); p.look = [s * .8, .8]; p.mouth = 'lick'; p.open = .5; p.lid = .3; p.brow = .2 }
    // verdoofd: vliegt achteruit, ligt plat, schudt zich wakker
    if (gl.stun > 0) {
      const s = st.stT, left = gl.stun; p.ws = 1; p.arm = 0; p.mouth = 'dizzy'; p.open = .6; p.lid = 0; p.eye = 1.3; p.brow = 0; p.hop = s < .2 ? sin(PI * s / .2) * 9 : 0; p.flat = s > .2 ? 1 : 0; p.dx = left < .22 ? sin(T * 55) * 2 : 0
      st.sy.t = s < .2 ? .95 : left < .22 ? .9 : .56 + sin(T * 9) * .04; st.lean.t = left < .22 ? 0 : sin(T * 6.5) * 6; p.look = [0, 0]
    }
    st.fd.t = face
    if (dt === 0) for (const k of ['sy', 'lean', 'fd']) { st[k].x = st[k].t; st[k].v = 0 }
  }
  const dims = () => { const p = st.p, s = clamp(st.sy.x * p.ws, .34, 1.55), w = st.size, h = max(4, w * .86 * s - st.duck); return { w: w / Math.pow(s, .62) * (1 + p.puff * .1) * (1 + st.duck * .012), h } }

  // ---- druipen: smelten, zakken, vallen, borrelen en springen ----
  // geeft waar we zijn in de beweging: m = soort, u = 0..1, X,Y = anker van het vel, top = bovenkant (voor de hoeden)
  const oz = { on: false }
  const oozeAt = (gl) => {
    const o = gl.ooze, s = st.size, rx = s / 2, H0 = s * .86, z = oz; z.on = false; z.sink = 0; z.c0 = -999; z.c1 = 999; z.tilt = 0
    if (!o) { if (st.pop < .24) { z.on = true; z.m = 'well'; z.u = st.pop / .24; z.X = gl.x; z.Y = gl.y; z.slab = 0 } else return z } else {
      const k = clamp(o.t / .34, 0, 1), a = k < .5, u = a ? k * 2 : k * 2 - 1, down = o.y1 > o.y0, h0 = o.x0 > 486, h1 = o.x1 > 486; z.on = true; z.u = u; z.slab = abs(o.y1 - o.y0) === 68 && !h0 && !h1 ? 20 : 9
      if (h1 && o.x0 >= 484 && down) { z.m = 'leap'; z.u = k; jump(z, o.x0, o.y0, o.x1, o.y1, k, 16) } // over de rand gelopen
      else if (a && h0 && !down) { z.m = 'leap'; jump(z, o.x0, o.y0, 482, o.y1 + 8, u, 12); z.shr = 1 - ramp(u, .7, 1) * .6 }
      else if (!a && h1 && down) { z.m = 'leap'; jump(z, 484, o.y0 + 6, o.x1, o.y1, u, 14); z.shr = .5 + ramp(u, 0, .4) * .5 }
      else if (a) { z.m = down ? 'melt' : 'rise'; z.X = o.x0; z.Y = o.y0 } else { z.m = down ? 'drop' : 'well'; z.X = o.x1; z.Y = o.y1 }
    }
    const u = z.u, cl = 47
    if (z.m === 'melt') { const e = ramp(u, 0, .85); z.R = rx * (1 + .75 * e) * (1 - .5 * ramp(u, .82, 1)); z.h = max(2.4, H0 * (1 - .92 * e)); z.top = z.h - 2; z.sink = ramp(u, .45, 1) * st.th; z.c1 = z.Y + 1 }
    else if (z.m === 'drop') { const g = ramp(u, 0, .45); z.R = rx * (1.2 - .4 * g); z.L = 4 + g * 22; z.q = clamp((u - .45) / .55, 0, 1); z.r = rx * .84; z.yc = lerp(cl - 14, z.r * .86, z.q * z.q * .65 + z.q * .35); z.top = z.q > 0 ? z.yc + z.r * .7 : cl; z.c0 = z.Y - cl }
    else if (z.m === 'rise') { z.a = ramp(u, 0, .24); z.b = ramp(u, .2, .6); z.c = ramp(u, .52, 1); z.yT = lerp(H0 * (1 - .45 * z.a), cl, z.b); z.yB = lerp(0, cl - 3, z.c); z.top = z.yT - 2; z.c0 = z.Y - cl }
    else if (z.m === 'well') { z.k = ramp(u, .22, 1); z.R = rx * 1.4 * ramp(u, 0, .32) * (1 - .3 * ramp(u, .5, 1)); z.dR = rx * (.62 + .24 * z.k); z.h = H0 * 1.2 * z.k; z.top = max(3, z.h) - 2; z.sink = (1 - ramp(u, .15, .9)) * st.th; z.c1 = z.Y + 1 }
    else if (z.m === 'leap') { z.top = s * .36 * z.shr }
    return z
  }
  const jump = (z, x0, y0, x1, y1, u, hi) => { // boog met zwaartekracht; anker is het midden van zijn lijf
    const r = st.size * .4, f = u => [lerp(x0, x1, u), lerp(y0 - r, y1 - r, y1 > y0 ? u * u : 1 - (1 - u) * (1 - u)) - hi * sin(PI * u)], a = f(u), b = f(u + .03); z.X = a[0]; z.Y = a[1]; z.an = atan2(b[1] - a[1], b[0] - a[0]); z.shr = 1; z.tilt = clamp((b[0] - a[0]) * .15, -.3, .3)
  }

  // ---- elk beeld ----
  const step = (gl, dt) => {
    const isMain = gl === H.S?.gloop, away = isAway(gl), goal = goalOf(gl), m = gl.mood || 'idle', gt = gl.moodT || 0, x = gl.x ?? H.GLOOP.x, y = gl.y ?? H.GLOOP.y, vx = gl.vx || 0, D = gl.dir > 0 ? 1 : -1
    if (st.gl !== gl) { st.gl = gl; st.hats.length = 0; st.hot = 0; st.size = goal; st.px = x; st.py = y; st.vx = vx; st.cam = gl.cam || 0; st.fd.x = D; st.away = away; st.walk0 = gl.walk || 0 }
    const dcam = (gl.cam || 0) - st.cam; if (dcam) { st.cam += dcam; st.px -= dcam; for (const h of st.hats) { h.x -= dcam; h.fx -= dcam } if (isMain) for (const d of drops) d.x -= dcam }
    // ineens ergens anders zonder druipen (einde van de nacht): als borrel uit de vloer
    const far = abs(x - st.px) > 40 || abs(y - st.py) > 20; if (far && !gl.ooze && !st.oo) { if (isMain && st.hot && H.S.phase !== 'intro') { st.pop = 0; st.wob.v += 60 } st.snap = 1; st.vx = vx }
    if (goal > st.size + .4 && goal - st.size < 4 && goal !== st.goal && st.away === away) { st.sy.v += 5; st.wob.v += 60 } st.goal = goal
    st.size += clamp(goal - st.size, -dt * 34, dt * 34)
    if (m !== st.mood || gt < st.gt - .05) { st.mood = m; st.mt = gt; if (m === 'bite') { st.rd = 48; if (isMain) for (const h of H.S.heroes) { const q = (h.x - x) * D; if (q > -12 && q < 64 && abs(h.y - y) < 22) st.rd = min(st.rd, max(18, q - 9)) } } st.fired = 0; if (m === 'spit') st.wob.v += 40; if (m === 'shock' || m === 'slam') for (const h of st.hats) if (!h.home) h.vy = -50 - Math.random() * 70 }
    else if (gt > st.gt || gt === 0) st.mt = max(gt, st.mt + dt); st.gt = gt; const mt = st.mt // eigen klok: het spel vertraagt bij een klap, Gloop niet
    // loopfase en traagheid: zijn lijf is een gewicht aan een veer
    const sp = abs(vx), dv = gl.ooze || far ? 0 : clamp(vx - st.vx, -200, 200), was = st.ph; st.vx = vx
    st.fl = H.S?.phase === 'intro' ? max(st.fl, y) : 0; st.airT = !gl.ooze && !far && H.S?.phase === 'intro' && abs(y - st.py) > .4 ? .07 : st.airT - dt; st.air = st.airT > 0; st.wk += ((gl.ooze || gl.stun > 0 || st.air ? 0 : ramp(sp, 10, 85)) - st.wk) * min(1, dt * (sp > 60 ? 22 : 13)); if (!gl.stun) { st.sl.v -= dv * .95; st.lean.v -= dv * .5 }
    const wd = gl.walk === undefined ? sp * dt : (gl.walk - st.walk0); st.walk0 = gl.walk || 0; st.ph = (st.ph + clamp(wd, 0, 12) / HOP) % 1
    if (sp < 14) st.ph = .3; else if (st.ph < was && st.wk > .4) { st.wob.v += 26; if (isMain) for (let i = 0; i < 2; i++) drop(x - sign(vx) * (6 + i * 3), y - 2, -sign(vx) * (20 + Math.random() * 40), -30 - Math.random() * 40, 0) }
    st.rush = max(0, st.rush - dt); if (sp > 75 && abs(dv) > .5 && sign(dv) === sign(vx) && st.rush <= 0 && st.wk < .6) st.rush = .34
    if (sp > 40 && sp < 110 && sign(dv) === -sign(vx) && !st.brk && st.wk > .5 && !gl.stun) { st.brk = 1; st.sy.v -= 4.5; if (isMain) for (let i = 0; i < 5; i++) drop(x + sign(vx) * (st.size * .45 + i), y - 2, sign(vx) * (40 + Math.random() * 70), -20 - Math.random() * 50, i === 0) } if (sp < 8 || sp > 120) st.brk = 0
    st.joy = max(0, st.joy - dt); st.chew = max(0, st.chew - dt); st.hopT += dt; st.stT += dt; st.pop += dt; st.turn += dt
    // gevaar en helpen
    st.warn = 0; if (isMain && H.S.phase === 'night' && !gl.ooze) for (const h of H.S.heroes) if (h.wind > 0 && abs(h.y - y) < 30 && abs(h.x - x) < 95) { const k = 1 - h.wind / (h.windMax || 1); if (!st.warn || k > st.warn.k) st.warn = { k, s: sign(h.x - x) || -D } }
    const bs = isMain && gl.boost >= 0 && !gl.ooze && sp < 25 ? H.S.traps?.[gl.boost] : null; if (bs) st.helpX = H.COLS[gl.boost % 5]; st.help += ((bs && bs.cd > 0 ? 1 : 0) - st.help) * min(1, dt * 12)
    setPose(gl, dt)
    st.out = away && !st.away; st.away = away
    if (st.fd.t !== st.fdt) { st.fdt = st.fd.t; st.turn = 0; if (st.hot) { st.sy.v -= 2.4; st.wob.v += 40 * st.fd.t } }
    // klappen op het goede moment
    if (m === 'slam' && mt >= .1 && !st.fired) { st.fired = 1; st.sy.x = min(st.sy.x, .45); st.sy.v = -1; st.wob.v += 130; if (isMain) { splash(x, y, 16, 130, st.size * .5); soak(floorOf(gl), x + st.cam - 46, x + st.cam + 46, 1) } for (const h of st.hats) if (!h.home) { h.vy = -90; h.r += (Math.random() - .5) * .5 } }
    if (m === 'bite' && mt >= .1 && !st.fired) { st.fired = 1; st.wob.v += 90; for (let i = 0; i < 6; i++) drop(x + 56 * D, y - 14, -D * 40 + Math.random() * 100 * D, -50 - Math.random() * 70, i === 0) }
    if (m === 'spit' && mt >= .05 && !st.fired) { st.fired = 1; st.lean.v += D * 60; st.wob.v += 60; for (let i = 0; i < 7; i++) drop(x + D * st.size * .55, y - st.size * .4, D * (90 + Math.random() * 110), -60 + Math.random() * 60, i < 2) }
    // kijken naar de dichtstbijzijnde held
    let near = null, bd = 1e9; const eyeY = y - st.size * .45
    if (isMain) for (const h of H.S.heroes || []) { if (h.state === 'eaten' || h.state === 'dying') continue; const q = (h.x - x) ** 2 + (h.y - 10 - eyeY) ** 2; if (q < bd) { bd = q; near = h } }
    if (near) { const l = sqrt(bd) || 1; st.lx.t = (near.x - x) / l; st.ly.t = (near.y - 10 - eyeY) / l } else if ((st.look -= dt) < 0) { st.look = .8 + Math.random() * 2.4; const a = Math.random(); st.lx.t = a < .3 ? 0 : Math.random() * 2 - 1; st.ly.t = a < .3 ? 0 : Math.random() * 1.3 - .7 }
    if (st.wk > .5) st.lx.t = lerp(st.lx.t, sign(vx), .65)
    if (st.p.look) { st.lx.t = st.p.look[0]; st.ly.t = st.p.look[1] }
    if ((st.blink -= dt) < 0) st.blink = Math.random() < .2 ? .28 : 1.6 + Math.random() * 3
    if (m === 'idle' && !near && sp < 5) { if ((st.yawn -= dt) < 0) st.yawn = 11 + Math.random() * 12 } else st.yawn = max(st.yawn, 6)
    if ((st.drip -= dt) < 0) { st.drip = 1.2 + Math.random() * 2.5; const s = Math.random() < .5 ? -1 : 1; drop(x + s * st.size * .44, y - st.size * (.25 + Math.random() * .2), s * 5, 0, 0) }
    // spoor
    if (isMain && !gl.ooze && (H.S.phase === 'night' || gl.cam !== undefined) && sp > 6 && !st.air && y >= st.fl - 1) { if (H.S.phase === 'intro') wet[3].y = floor(y); const r = st.size * (st.ph < .45 ? .42 : .2), c = x + st.cam - sign(vx) * 5; soak(floorOf(gl), c - r, c + r, st.ph < .45 ? 1 : .8) }
    // begin, omslag en einde van het druipen
    const o = gl.ooze, half = o ? o.t >= .17 ? 2 : 1 : 0
    if (o) {
      if (half === 1 && st.oo !== 1) { st.pop = 9; st.chew = 0 }
      if (half === 2 && st.oo !== 2) {
        st.snap = 1; const down = o.y1 > o.y0
        if (isMain) {
          if (o.x0 < 486) soak(o.y0 <= 194 ? 0 : o.y0 <= 262 ? 1 : 2, o.x0 - 22, o.x0 + 22, 1)
          if (o.x1 > 486 && o.x0 < 470) { const f = o.y0 <= 194 ? 0 : 1; soak(f, o.x0, 484, .8); for (let i = 0; i < 10; i++) drop(lerp(o.x0, 484, i / 10), o.y0 - 2, 90, -40 - Math.random() * 40, i % 3 === 0, o.y0) } // hij schiet door de vloer naar de schatzaal
          if (down && o.x1 < 486) for (let i = 0; i < 6; i++) drop(o.x1 + (i - 2.5) * 6, o.y1 - 46, (i - 2.5) * 5, 20 + Math.random() * 60, i % 3 === 0, o.y1)
          if (!down && o.x1 < 486) splash(o.x1, o.y1, 6, 70)
        }
      }
      if (o.t > .3) st.last = o.y1 > o.y0 ? 1 : -1
    } else if (st.oo) { // geland
      st.snap = 0; if (st.last > 0) { st.sy.x = .5; st.sy.v = -1; splash(x, y, 10, 105); st.wob.v += 90 } else { st.sy.x = 1.22; st.sy.v = 2; st.hopT = .06; st.hopH = 9; st.wob.v += 50 } if (isMain && x < 640) soak(floorOf(gl), x + st.cam - 24, x + st.cam + 24, 1); st.wk = 0; st.vx = vx; st.sl.x = st.sl.v = 0 }
    st.oo = half; st.px = x; st.py = y
    const n = dt > .02 ? Math.ceil(dt / .017) : 1, d = dt / n
    for (let i = 0; i < n; i++) { for (const s of [st.sy, st.lean, st.wob, st.lx, st.ly, st.sl, st.fd]) go(s, d); st.sl.x = clamp(st.sl.x, -11, 11); st.lean.x = clamp(st.lean.x, -15, 15); hats(gl, x, y, d) }
  }
  const update = dt => {
    const gl = H.S?.gloop; if (!gl) return; dt = min(dt, .1); st = main; step(gl, dt); dryUp(H.paused ? 0 : dt)
    for (const p of drops) if (p.l > 0) { p.l -= dt; if (p.w) continue; p.vy += 420 * dt; p.x += p.vx * dt; p.y += p.vy * dt; if (p.y >= p.fy) { p.y = p.fy; p.w = 1; p.l = min(p.l, .5) } }
  }

  // ---- hoedentoren: elke hoed volgt de vorige met vertraging en kan loskomen ----
  const HMAX = 14, THRONE = { x: 566, y: 287 }, size = id => H.hatart.size(id)
  const base = { x: 0, y: 0 }
  const top = (gl, x, y) => {
    const z = oozeAt(gl); if (z.on) { base.x = z.X; base.y = z.Y - z.top + z.sink + 2; return base }
    const d = dims(), p = st.p; base.x = x + p.dx + st.sl.x + st.lean.x * .95 - (gl.dir > 0 ? 1 : -1) * d.w * p.reach * .16; base.y = y - p.hop - d.h + 3 + max(0, p.reach) * 4; return base
  }
  const mkHat = (id, i) => ({ id, x: 0, y: 0, vx: 0, vy: 0, r: 0, vr: 0, fly: -2, fx: 0, fy: 0, wait: 0, pop: 0, sw: 0, side: H.hash(i * 1.7 + id.length) - .5, home: false, fl: st.fd.t > 0, py: null })
  const match = (gl, x, y) => { // lijst van hoeden bijwerken zonder te springen
    const ids = gl.hats || [], a = st.hats, n0 = max(0, ids.length - HMAX), n = ids.length - n0
    if (a.length === n) { let ok = true; for (let i = 0; i < n; i++) if (a[i].id !== ids[n0 + i]) { ok = false; break } if (ok) { st.hot = 1; return } }
    let best = 0, cut = 0; for (let k = 0; k <= a.length; k++) { let c = 0; while (k + c < a.length && c < n && a[k + c].id === ids[n0 + c]) c++; if (c > best) { best = c; cut = k } if (a.length - k <= best) break }
    if (!best) { cut = a.length } a.splice(0, cut); a.length = min(a.length, best)
    const many = n - a.length > 3
    while (a.length < n) {
      const h = mkHat(ids[n0 + a.length], a.length)
      if (st.hot && !many) { const f = st.from && H.t - st.from.t < .5 ? st.from : null; h.fly = 0; h.fx = f ? f.x : x - 6; h.fy = f ? f.y : y - st.size - 40; if (f && f.fx && H.fx?.hatsInAir) { h.wait = 1.05 + abs(x - f.x) / 900; h.fly = .8 } }
      a.push(h)
    }
    st.hot = 1
  }
  const hats = (gl, x, y, dt) => {
    match(gl, x, y); const a = st.hats, n = a.length; if (!n) return
    let land = 0; for (const h of a) if (h.wait <= 0) land++
    let keep = st.away ? 3 : 99 // van boven naar beneden: de bovenste drie die er al zijn
    for (let i = n - 1; i >= 0; i--) { const h = a[i]; if (h.wait > 0) { h.home = false; continue } const go2 = keep-- <= 0; if (go2 !== h.home) { h.home = go2; if (h.fly === -2) continue; if (abs(h.x - (go2 ? THRONE.x : x)) + abs(h.y - y) * .3 < 260) { h.fly = -.05 * (go2 ? n - i : i); h.fx = h.x; h.fy = h.y; h.go = 1 } else { h.sw = .34; h.sx = h.x - x; h.sy = h.y } } }
    if (st.snap) { let i = 0; for (const h of a) if (!h.home && h.fly < 0 && !h.go) { if (st.out && gl.ooze) { h.go = 1; h.fly = -.06 * i++; h.fx = h.x; h.fy = h.y } else h.fly = -2 } st.snap = 0 }
    chain(a, false, top(gl, x, y), oz.on ? oz.tilt : clamp((st.lean.x * .02), -.3, .3), dt, y - roomOf(gl), gl); chain(a, true, THRONE, 0, dt, 110, gl)
  }
  const chain = (a, home, b, tilt, dt, ceil, gl) => {
    let sum = 0, f = 1, need = 0, hi = 0; const av = b.y - ceil, soft = !home && oz.on, T = H.t
    for (const h of a) { if (h.home !== home || h.wait > 0) continue; const s = size(h.id), t = s.h - 2; if (sum > 0) f = min(f, (av - t) / sum); else need = t - av; h.k = h.go ? H.ease(clamp(h.fly, 0, 1)) : h.sw > 0 ? 1 - h.sw / .34 : 1; if (home) h.k *= h.k; hi = sum + t; sum += s.sit * h.k }
    // te hoog voor deze gang: hoeden schuiven in elkaar, en als dat niet genoeg is duikt Gloop
    if (!home) { if (!soft) { const over = f < .42 ? sum * (.42 - f) : 0; st.duck += (clamp(max(over, need), 0, st.size * .3) - st.duck) * min(1, dt * 14) } st.th = hi + 3 }
    f = clamp(f, .3, 1); let sx = b.x, sy = b.y, r = tilt, i = 0
    for (const h of a) {
      if (h.home !== home) continue
      const s = size(h.id).sit * f, lx = home ? sin(T * 1.25 - i * .3) * (.3 + i * .1) + sin(T * .5) * i * .08 : 0, tx = sx + h.side * 1.6 + lx, ty = sy
      if (h.fl !== st.fd.t > 0 && !home && st.turn > .04 + i * .03) { h.fl = st.fd.t > 0; h.pop = max(h.pop, .6) }
      if (h.fly === -2) { h.x = tx; h.y = ty; h.vx = h.vy = 0; h.r = r; h.fly = -1; h.go = 0 }
      if (h.wait > 0) { h.wait -= dt * H.opts.speed * (H.camera.slow || 1) * (H.paused ? 0 : 1); h.x = tx; h.y = ty - 8; h.fx = tx; h.fy = ty - 26; h.py = ty; continue } // fx laat hem nog vliegen
      if (h.sw > 0) { // ver weg: hij zakt in het slijm en ploft uit de lucht op de troon, of andersom
        h.sw -= dt; const k = 1 - max(0, h.sw) / .34; if (home) { h.show = k > .45; h.x = tx; h.y = ty - 26 * (1 - clamp((k - .45) / .55, 0, 1) ** 2) } else { h.show = k > .3; h.x = tx; h.y = ty + 9 * (1 - k) } h.r = 0; if (h.sw <= 0) { h.show = true; h.pop = 1; if (home) for (const o of a) if (o.home) o.vr += (o.side > 0 ? 1 : -1) * 2 }
      } else if (h.fly >= 0 || h.go) { // met een boog naar de top, dan plof
        h.fly += dt * (h.go ? 2.6 : 2.4); const k = clamp(h.fly, 0, 1), e = k * k * .6 + k * .4; h.x = lerp(h.fx, tx, e); h.y = lerp(h.fy, ty, e) - sin(PI * k) * (h.fy > ty - 40 && h.fx === tx ? 0 : h.go ? 30 : 22); h.r = (1 - k) * (h.go ? 0 : -7) + (h.go ? sin(PI * k) * (tx > h.fx ? .7 : -.7) : 0)
        if (k >= 1) { h.fly = -1; h.go = 0; h.vy = 0; h.r = 0; h.pop = 1; if (!home) { st.sy.v -= 2.2; st.wob.v += 26 } for (const o of a) if (o !== h && o.home === home && o.fly < 0) o.pop = max(o.pop, .5) }
      } else {
        h.vx += ((tx - h.x) * (320 - i * 8) - h.vx * 17) * dt; h.x += h.vx * dt; { const c = max(1.6, 5 - i * .45); h.x = clamp(h.x, tx - c, tx + c) }
        if (soft) { h.y = ty; h.vy = 0 } else {
          h.vy += 1500 * dt; h.y += h.vy * dt; if (st.wk > .3 && h.y < ty - 3 - i) h.y = ty - 3 - i
          if (h.y >= ty) { const up = (ty - (h.py ?? ty)) / dt; if (h.vy > 90) { h.pop = min(1, h.vy / 260); h.vy *= -.28 } else h.vy = clamp(up, -170, 0) * .7; h.y = ty }
          if (f < 1 || ty - h.y > 1) { const c = ceil + size(h.id).h - 2; if (h.y < c) { h.y = c; h.vy = max(0, h.vy) } }
        }
        const tr = r + (h.x - tx) * -.07 + h.side * .12 * f + lx * .05; h.vr += ((tr - h.r) * 190 - h.vr * 13) * dt; const mx = f < .8 ? .2 : .7; h.r = clamp(h.r + h.vr * dt, -mx, mx)
      }
      h.py = ty; h.pop = max(0, h.pop - dt * 5); h.sq = f
      const q = (s - h.pop * 2) * (h.k ?? 1)
      if (h.fly >= 0 || h.go || h.sw > 0) { sy = ty - q } else { sx = h.x - lx * .6 + sin(h.r) * q; sy = (h.y > ty ? h.y - s * .3 : h.y) - cos(h.r) * q * (h.y > ty ? .5 : 1); r = h.r * .85 }
      i++
    }
  }
  const PILLOW = `
    .....llllllllllllllllllll.....
    ..lllhhhhhhllllllllllllmmmm...
    .lhhhhhllllllllmmmmmmmmmmmmmm.
    gllhlllllllmmmmmmmmmmmmmmmmddg
    gglllllmmmmmmmmmmmmmmmmdddddgg
    gmmmmmmmmmmmmmmmmmmddddddddddg
    GgGgGgGgGgGgGgGgGgGgGgGgGgGgGg
    .ddddddddddddddddddddddddddkk.
    ..kkkkkkkkkkkkkkkkkkkkkkkkkk..`.trim().split('\n').map(r => r.trim()), PCOL = { h: '#cba2f5', l: '#9668d6', m: '#6a42ad', d: '#452a78', k: '#2a1a4e', g: '#ffd04c', G: '#b0601f' }; let pillow
  const drawHats = (ctx, emi, home, gl) => {
    const a = st.hats; if (!a.length || !H.hatart) return
    if (home && a[0].home) { if (!pillow) { const c = H.mk(30, 9); PILLOW.forEach((r, y) => [...r].forEach((k, x) => { if (PCOL[k]) { c.fillStyle = PCOL[k]; c.fillRect(x, y, 1, 1) } })); pillow = c.canvas } ctx.drawImage(pillow, THRONE.x - 15, 288) }
    const lane = !home && roomOf(gl) < 60, z = !home && oz.on, c0 = z && oz.c0 > -900 ? oz.c0 : lane && !z ? gl.y - 48 : -999, c1 = z ? oz.c1 : 999, clip = c0 > -900 || c1 < 900
    if (clip) for (const c of [ctx, emi]) { c.save(); c.beginPath(); c.rect(-50, c0, 800, c1 - c0); c.clip() }
    for (const h of a) if (h.home === home && h.wait <= 0 && !(h.sw > 0 && !h.show) && !h.go) hatAt(ctx, emi, h)
    if (clip) { ctx.restore(); emi.restore() }
    for (const h of a) if (h.home === home && h.go) hatAt(ctx, emi, h)
  }
  const ho = { rot: 0, emi: null, flip: false }
  const hatAt = (ctx, emi, h) => { ho.rot = abs(h.r) < .06 ? 0 : h.r; ho.emi = emi; ho.flip = h.fl; H.hatart.draw(ctx, h.id, h.x, h.y + 1, ho) }

  // ---- tekenen ----
  const ell = (cx, cy, rx, ry, f) => { for (let y = Math.ceil(cy - ry); y <= cy + ry; y++) { const v = (y - cy) / ry, w = rx * sqrt(max(0, 1 - v * v)); for (let x = Math.ceil(cx - w); x <= cx + w; x++) f(x, y, (x - cx) / rx, v) } }
  const box = { ax: 0, ay: 0, bx: 0, by: 0 }, old = { ax: 0, ay: 0, bx: W, by: HH }
  const join = (f, e, w) => { const m = w - abs(f - e); return max(f, e) + (m > 0 ? m * m * .5 : 0) }
  // kleuren: donkere kern, lichte rand, licht dat rechtsonder weer naar buiten komt
  const shadeF = (flatFloor) => {
    const { ax, ay, bx, by } = box
    for (let y = ay; y <= by; y++) for (let x = ax; x <= bx; x++) {
      const i = y * W + x, f = F[i]; if (f <= 0) continue
      const gx = F[i + 1] - F[i - 1], gy = (y >= by ? F[i] - F[i - W] : (F[i + W] - F[i - W]) * .5) * 2, gm = sqrt(gx * gx + gy * gy) + 1e-4, dist = 2 * f / gm
      const nx = -gx / gm, ny = -gy / gm
      if (dist < 1.05 || (y === by && flatFloor && dist < 2)) { P[i] = nx + ny < -.5 ? LINE2 : LINE; continue }
      const z = min(1, f), r = sqrt(1 - z), li = (-nx * .55 - ny * .83) * r
      let t = 5.5 - z * 2.1 + li * 1.7 + (dist < 2.3 ? 1.5 : 0)
      const bk = (nx * .6 + ny * .62) * r; if (bk > .35 && dist > 2.2) t += (bk - .35) * 5.5
      t += ((x + y) & 1 ? .16 : -.16)
      P[i] = COL[t < 0 ? 0 : t > 8 ? 8 : t | 0]
    }
  }
  const body = (d, x0, floorY, lean, head) => {
    F.fill(-1); const { w, h } = d, rx = w / 2, wob = st.wob.x, T = H.t, p = st.p, vd = sign(st.vx) || 1
    const yb = floorY, foot = clamp(h * .16, 3, 8), hr = head ? head.r + 8 : 0
    const ax = max(1, floor(min(x0 - rx * 1.5 - abs(lean) * 1.2 - abs(wob) - 4 - p.tail * 8, head ? head.x - hr : 999))), bx = min(W - 2, Math.ceil(max(x0 + rx * 1.5 + 4 + abs(lean) * 1.2 + abs(wob) + p.tail * 8, head ? head.x + hr : 0))), ay = max(1, floor(min(yb - h, head ? head.y - head.r - 4 : 999) - 5)), by = min(HH - 2, yb)
    box.ax = ax; box.bx = bx; box.ay = ay; box.by = by
    // voetjes: kleine lobben die mee kwabben; onderweg sleept de achterste na als een staartje
    const tl = p.tail * rx * .42, L = vd > 0 ? tl : 0, Rr = vd > 0 ? 0 : tl
    const lob = [[-rx * .82 + sin(T * 1.9) * .8 - wob * .25 - L, rx * .34 + L * .5], [rx * .8 + sin(T * 1.6 + 2) * .8 + wob * .25 + Rr, rx * .36 + Rr * .5], [rx * .15 + sin(T * 1.3) * 2, rx * .5]]
    const air = p.hop > 2.5 && p.tail < .1, chew = p.cheek !== 0, av = chew ? .4 : .19 + p.arm * .27, asw = lean * av * av, ab = chew ? .86 : .97 + p.arm * .13
    const al = [[x0 + asw - rx * ab, yb - h * av], [x0 + asw + rx * ab, yb - h * (av + (p.mouth === 'joy' ? sin(T * 14.4) * .05 : 0))]], ar = 2 + rx * .11, ark = chew ? [ar + 1.6 + max(0, p.cheek) * 2.2, ar + 1.6 + max(0, -p.cheek) * 2.2] : [ar, ar], arms = !p.flat && !(head && head.d > 12)
    const hx0 = head ? min(head.x, x0) : 0, hx1 = head ? max(head.x, x0) : 0
    for (let y = ay; y <= by; y++) {
      const v = (yb - y) / h, sw = lean * v * v + wob * .5 * sin(v * 4.2) * v, wd = rx * (1 + wob * .012 * cos(v * 6))
      const q = v > .3 ? Math.pow((v - .3) / .7, 2.4) : Math.pow((.3 - v) / (air ? .33 : .37), 3)
      for (let x = ax; x <= bx; x++) {
        const u = abs(x - x0 - sw) / wd; let f = 1 - q - u * u * (u > .7 ? .6 + u * .5714 : 1)
        if (!air && v < .5) for (let k = 0; k < 3; k++) { const a = (x - x0 - lob[k][0]) / lob[k][1]; if (a > 1.9 || a < -1.9) continue; const b = (yb - 1 - y) / foot, e = (1 - a * a - b * b) * .5; f = join(f, e, .45) }
        if (head) {
          let a = (x - head.x) / (head.r * 1.06), b = (y - head.y) / head.r, e = 1 - a * a - b * b // kop
          if (x >= hx0 && x <= hx1) { const s = clamp((x - head.x) / (x0 - head.x || 1), 0, 1), ny = lerp(head.y + 2, yb - h * .42, s * s), bl = (s - head.gulp) * 5, nr = head.r * (.46 + .7 * abs(s - .45)) * (1 + .5 * max(0, 1 - bl * bl)), c = (y - ny) / nr, z = 1 - c * c; e = join(e, z, .5) }
          f = join(f, e, .5)
        }
        if (arms) for (let k = 0; k < 2; k++) { const a = (x - al[k][0]) / ark[k], b = (y - al[k][1]) / (ark[k] * (1 + p.arm * .55)), e = (1 - a * a - b * b) * .55; if (e < -1) continue; const m = .3 - abs(f - e); f = max(f, e); if (m > 0) f += m * m * .6 }
        F[y * W + x] = f
      }
    }
    shadeF(!air)
  }
  // slijm dat door de vloer kruipt: vier slierten met een druppel eraan
  const SX = [-.62, -.2, .22, .66], SW = [1.9, 2.8, 2.3, 1.7]
  const strands = (x, y, rx, y0, len, dir) => { let f = -1; for (let j = 0; j < 4; j++) { const l = len(j); if (l < 1.5) continue; const a = (x - OX - SX[j] * rx) / SW[j], q = (y - y0) * dir; if (q >= -2 && q <= l) { const e = (1 - a * a) * .8; if (e > f) f = e } const bw = SW[j] + 1, c = (x - OX - SX[j] * rx) / bw, b = (q - l + 1) / (bw * 1.1), e = 1 - c * c - b * b; if (e > f) f = e } return f }
  const bodyOoze = z => {
    F.fill(-1); const rx = st.size / 2, u = z.u, fy = OY, cl = OY - 47, T = H.t, sl = z.slab; let R = rx * 1.9 + 4
    box.ax = max(1, floor(OX - R)); box.bx = min(W - 2, Math.ceil(OX + R)); box.ay = z.m === 'leap' ? OY - 44 : max(1, floor(z.m === 'well' ? fy - z.h - 12 : z.m === 'melt' ? fy - z.h - 4 : cl - 22)); box.by = z.m === 'leap' ? min(HH - 2, OY + 24) : min(HH - 2, z.m === 'drop' || z.m === 'rise' ? fy + 1 : fy + sl + 3)
    let fn
    if (z.m === 'melt') fn = (x, y) => { const a = (x - OX) / z.R, b = (fy + 1 - y) / z.h; let f = y <= fy ? 1 - a * a - b * b : -1; const e = y >= fy - 3 ? strands(x, y, rx, fy, j => sl * ramp(u, .15 + j % 2 * .12 + j * .05, .7 + j * .07), 1) : -1; return join(f, e, .3) }
    else if (z.m === 'drop') {
      const g = 1 - z.q, tl = z.r * (1.5 + g * 1.3), yc = fy - z.yc
      fn = (x, y) => { const dx = x - OX; let f = -1
        if (y >= cl - 1) { const k = z.q > 0 ? .8 * g * g : 1, a = dx / (z.R * k + .1), b = (y - cl) / ((z.q > 0 ? 7 * g : z.L) + .1); f = 1 - a * a - b * b
          if (z.q > 0) { const r = z.r; let e; if (y >= yc) { const a = dx / r, b = (y - yc) / (r * (1 - z.q * .12)); e = 1 - a * a - b * b } else { const q = 1 - (yc - y) / tl, w = q > 0 ? r * sqrt(q) * (.45 + .55 * q) : 0; e = w > .4 ? 1 - (dx / w) ** 2 : -1 } f = join(f, e, .3) } }
        const e = y <= cl + 2 ? strands(x, y, rx, cl, j => sl * (1 - ramp(u, .1 + j * .08, .55 + j * .08)), -1) : -1; return join(f, e, .3) }
    } else if (z.m === 'rise') {
      const yT = fy - z.yT, yB = fy - z.yB, w = max(2, min(rx * (1 - .42 * z.b) * (1 + .15 * z.a * (1 - z.b)), (yB - yT) / 2 + 1)), bR = rx * (1.25 + .2 * z.a) * (1 - z.c), tR = rx * 1.45 * ramp(u, .45, .8) * (1 - .3 * ramp(u, .85, 1)), tL = 4 + 6 * (1 - z.c)
      fn = (x, y) => { const dx = x - OX, sh = sin(y * .25 + u * 9) * 1.2 * z.b * (1 - z.c); const oy = max(0, yT + w - y, y - (yB - w)), a = (dx - sh) / w, b = oy / w; let f = y >= cl - 1 ? 1 - a * a - b * b : -1
        if (bR > 2 && y <= fy) { const a = dx / bR, b = (fy + 1 - y) / (4 + 7 * (1 - z.b)); f = join(f, 1 - a * a - b * b, .5) }
        if (tR > 2 && y >= cl - 1) { const a = dx / tR, b = (y - cl) / tL; f = join(f, 1 - a * a - b * b, .4) }
        const e = y <= cl + 2 ? strands(x, y, rx, cl, j => sl * ramp(u, .6 + j * .04, .95), -1) : -1; return join(f, e, .3) }
    } else if (z.m === 'well') {
      const bu = [0, 1, 2].map(j => ({ x: OX + (j - 1) * rx * .72, r: rx * .34, h: 2 + 8 * max(0, sin(u * 11 + j * 2.1)) * (1 - ramp(u, .55, .9)) }))
      fn = (x, y) => { let f = -1; if (y <= fy) { const a = (x - OX) / (z.R + .1), b = (fy + 1 - y) / 5; f = 1 - a * a - b * b; if (z.h > 3) { const a = (x - OX) / z.dR, v = (fy + 1 - y) / z.h; f = join(f, 1 - a * a - Math.pow(v, 2.6), .5) } for (const o of bu) { const a = (x - o.x) / o.r, b = (fy - y) / (o.h + .1); f = join(f, (1 - a * a - b * b) * .8, .35) } }
        const e = y >= fy - 2 && sl ? strands(x, y, rx, fy, j => sl * (1 - ramp(u, .05 + j * .06, .5 + j * .07)), 1) : -1; return join(f, e, .3) }
    } else {
      const s = st.size * z.shr, ca = cos(z.an), sa = sin(z.an), A = s * .6, B = s * .42, tx = OX - ca * s * .52, ty = OY - sa * s * .52, tr = s * .24
      fn = (x, y) => { const dx = x - OX, dy = y - OY, a = (dx * ca + dy * sa) / A, b = (-dx * sa + dy * ca) / B, c = (x - tx) / tr, d = (y - ty) / tr; return join(1 - a * a - b * b, 1 - c * c - d * d, .6) }
    }
    for (let y = box.ay; y <= box.by; y++) for (let x = box.ax; x <= box.bx; x++) F[y * W + x] = fn(x, y)
    shadeF(false)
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
  const spiral = (cx, cy, rx, ry, dir) => { // draaiogen
    cx = floor(cx) + .5; cy = floor(cy) + .5; ell(cx, cy, rx + 1, ry + 1, (x, y) => set(x, y, LINE))
    ell(cx, cy, rx, ry, (x, y) => { const dx = x - cx, dy = y - cy, r = sqrt(dx * dx + dy * dy), a = atan2(dy, dx) * dir; const on = r < .8 || sin(a + r * 1.55 - H.t * 13) > .35; set(x, y, on ? PUP : EYE); if (!on) lit(x, y, rgb('5f8f6c', 60)) })
  }
  const tooth = (x, y, dir, big) => { x = round(x); y = round(y); for (let j = 0; j < (big ? 3 : 2); j++) for (let i = 0; i < 3 - j * (big ? 1 : 2); i++) set(x + i + (big ? (j === 2 ? 1 : 0) : j), y + j * dir, i === 2 ? TOOTH2 : TOOTH) }
  const mouth = (kind, cx, cy, s, o, m) => { // m = 1 kijkt naar links, -1 naar rechts
    cx = round(cx); cy = round(cy)
    if (kind === 'grin') { // scheef lachje met een hoektand
      const w = round(s * .19); for (let i = -w; i <= w; i++) { const y = cy + round((1 - (i / w) ** 2) * s * .055 - (i > 0 ? i / w * .8 : 0)); set(cx + i * m, y, DARK); if (abs(i) < w - 1) set(cx + i * m, y + 1, MOUTH) }
      set(cx - (w + 1) * m, cy - 1, DARK); set(cx + (w + 1) * m, cy - 2, DARK); const tx = -round(w * .55), ty = cy + round(s * .04); set(cx + tx * m, ty + 1, TOOTH); set(cx + (tx + 1) * m, ty + 1, TOOTH); set(cx + tx * m, ty + 2, TOOTH); if (s > 38) { set(cx + (tx + 1) * m, ty + 2, TOOTH2); set(cx + tx * m, ty + 3, TOOTH) } const rx = round(w * .45); set(cx + rx * m, ty + 1, TOOTH); set(cx + (rx + 1) * m, ty + 1, TOOTH2); return
    }
    if (kind === 'sad') { const w = round(s * .13); for (let i = -w; i <= w; i++) { const y = cy + 3 - round((1 - (i / w) ** 2) * s * .07); set(cx + i, y, DARK); if (abs(i) < w - 1) set(cx + i, y + 1, LINE2) } return }
    if (kind === 'eek') { const w = round(s * .16); for (let i = -w; i <= w; i++) { const y = cy + ((i + 20 >> 1) & 1 ? 1 : 0); set(cx + i, y, DARK); set(cx + i, y + 1, TOOTH); set(cx + i, y + 2, DARK) } return }
    if (kind === 'dizzy') { const w = round(s * .15); for (let i = -w; i <= w; i++) set(cx + i, cy + round(sin(i * 1.1 + H.t * 6)), DARK); for (let j = 0; j < 4; j++) for (let i = 0; i < (j === 3 ? 2 : 3); i++) set(cx + m * 2 + i, cy + 1 + j, i === 0 ? TONG2 : TONG); return }
    if (kind === 'gulp') { set(cx - 1, cy, DARK); set(cx, cy, DARK); set(cx + 1, cy, DARK); set(cx, cy + 1, LINE2); return }
    if (kind === 'sleep') { const r = s * .05 + 1 + sin(H.t * 1.7) * .5; ell(cx + .5, cy + .5, r + .6, r, (x, y) => set(x, y, MOUTH)); const z = r + 1; for (let j = 0; j < 3; j++) set(cx + round(z), cy + 1 + j, rgb('b8f4ff')); return }
    if (kind === 'chew') { const w = round(s * .17), a = sin(H.t * 26); for (let i = -w; i <= w; i++) { const y = cy + round(sin(i * .75 + a * 1.6) * 1.3); set(cx + i, y, DARK); set(cx + i, y + 1, LINE2) } set(cx - w - 1, cy - 1, DARK); set(cx + w + 1, cy - 1, DARK); return }
    if (o < .06) { set(cx, cy, DARK); set(cx + 1, cy, DARK); set(cx - 1, cy, DARK); return }
    let rx = s * .2, ry = s * .17 * o, half = 0
    if (kind === 'o' || kind === 'lick') { rx = s * (.07 + .05 * o); ry = s * .15 * o } else if (kind === 'yawn') { rx = s * (.09 + .07 * o); ry = s * .19 * o } else if (kind === 'joy') { rx = s * .2; ry = s * .22; half = 1 } else if (kind === 'maw') { rx = s * (.27 + .1 * o); ry = s * (head0 ? .33 : .34) * o }
    rx = max(1.6, rx); ry = max(1.3, ry); const yy = half ? cy - 2 : cy
    ell(cx, yy, rx + 1, ry + 1, (x, y) => { if (!half || y >= yy - 1) set(x, y, LINE) })
    ell(cx, yy, rx, ry, (x, y, u, v) => { if (half && y < yy) return; set(x, y, v < -.35 ? MOUTH2 : MOUTH); if (v > .3 && abs(u) < .75) { const a = u / .72, b = (v - 1) / .72; if (a * a + b * b < 1) set(x, y, v < .5 ? TONG2 : TONG) } })
    if (kind === 'maw') { const n = max(2, round(rx / 2.6)); for (let i = 0; i < n; i++) { const u = (i + .5) / n * 2 - 1, e = sqrt(1 - u * u * .92) * ry; tooth(cx + u * rx * .86 - 1, yy - e + 1, 1, ry > 7); if (ry > 5 && i % 2 === 0) tooth(cx + u * rx * .75 - 1, yy + e * .92 - 1, -1, 0) } } else if (kind !== 'o' && kind !== 'lick') { tooth(cx - rx * .55, half ? yy : yy - ry * .72, 1, s > 40); tooth(cx + rx * .25, half ? yy : yy - ry * .72, 1, 0) }
  }
  const star = (c, x, y, small) => { if (small) { c.fillRect(x - 1, y, 3, 1); c.fillRect(x, y - 1, 1, 3) } else { c.fillRect(x - 2, y, 5, 1); c.fillRect(x, y - 2, 1, 5); c.fillRect(x - 1, y - 1, 3, 3) } }
  const stars = (ctx, emi, gl, X, Y, front) => { const n = 4, k = min(1, st.stT * 6) * min(1, gl.stun * 6); for (let i = 0; i < n; i++) { const a = H.t * 7 + i / n * PI * 2, z = sin(a); if (z > 0 !== front) continue; const x = round(X + cos(a) * 15 * k), y = round(Y + z * 4); for (const c of [ctx, emi]) { c.globalAlpha = c === emi ? .7 : 1; c.fillStyle = z > 0 ? '#ffe066' : '#c98a24'; star(c, x, y, z < 0); if (z > 0) { c.fillStyle = '#fffbe0'; c.fillRect(x, y, 1, 1) } c.globalAlpha = 1 } } }

  let shade, head0 = false // schaduw op de vloer, een keer gebakken
  const draw = (ctx, emi, gl) => {
    if (!gl) return
    if (gl === H.S?.gloop) { st = main; if (st.gl !== gl) step(gl, 0) } else { // los plaatje: eigen toestand, tijd loopt mee met H.t
      let o = others.get(gl); if (!o) { o = fresh(); o.quiet = true; others.set(gl, o); st = o; step(gl, 0); setPose(gl, 0); o.last = H.t } st = o; const dt = clamp(H.t - o.last, 0, .1); o.last = H.t; if (dt > 0) step(gl, dt)
    }
    const main0 = st === main; if (main0) { if (gl.ooze || H.S.phase === 'night' || gl.cam !== undefined) drawWet(ctx, emi, gl.cam || 0); drawHats(ctx, emi, true, gl) }
    const p = st.p, s = st.size, T = H.t, z = oozeAt(gl), d = dims(), X = z.on ? round(z.X) : round(gl.x ?? H.GLOOP.x), Y = z.on ? round(z.Y) : round(gl.y ?? H.GLOOP.y), fd = clamp(st.fd.x, -1.15, 1.15), m = fd > 0 ? -1 : 1
    if (!shade) { const c = H.mk(100, 12); for (let i = 0; i < 12; i++) { const w = sqrt(1 - ((i - 5.5) / 6) ** 2) * 50; c.fillStyle = i > 2 && i < 9 ? 'rgba(8,20,40,.55)' : 'rgba(8,20,40,.3)'; c.fillRect(round(50 - w), i, round(w * 2), 1) } shade = c.canvas }
    const ox = p.dx + st.sl.x
    if (!z.on && !st.air) { const shw = d.w * (1.3 - p.hop * .009); ctx.drawImage(shade, round(X + ox - shw / 2), Y - 3, round(shw), 7) } else if (z.on && z.m === 'drop') { const shw = s * (.4 + z.u * .8); ctx.drawImage(shade, round(X - shw / 2), Y - 3, round(shw), 6) }
    if (main0 && !z.on) streaks(ctx, emi, gl, X, Y, d)
    P.fill(0); E.fill(0)
    let rc = 0
    if (z.on) { bodyOoze(z); oozeFace(z, s, fd, m) } else { rc = p.reach > .02 ? p.reach * st.rd : 0; bodyFace(gl, d, s, fd, m, rc, ox) }
    { const a = max(0, min(box.ax, old.ax) - 8), b = max(0, min(box.ay, old.ay) - 8), w = min(W, max(box.bx, old.bx) + 9) - a, h = min(HH, max(box.by, old.by) + 9) - b; g.putImageData(im, 0, 0, a, b, w, h); ge.putImageData(ie, 0, 0, a, b, w, h); Object.assign(old, box) }
    const blink = gl.inv > 0 && !(gl.stun > 0) && floor(T * 15) % 2; if (blink) ctx.globalAlpha = .4
    ctx.drawImage(g.canvas, X - OX, Y - OY); emi.globalCompositeOperation = 'destination-out'; emi.drawImage(g.canvas, X - OX, Y - OY); emi.globalCompositeOperation = 'source-over'; if (!blink) emi.drawImage(ge.canvas, X - OX, Y - OY)
    if (gl.stun > 0) stars(ctx, emi, gl, X + ox + st.lean.x, Y - p.hop - d.h - 3, false)
    drawHats(ctx, emi, false, gl); ctx.globalAlpha = 1
    if (gl.stun > 0) stars(ctx, emi, gl, X + ox + st.lean.x, Y - p.hop - d.h - 3, true)
    if (!z.on) extras(ctx, emi, gl, X, Y, d, s, ox, fd)
    if (main0) for (const q of drops) if (q.l > 0) { const x = round(q.x), y = round(q.y); if (q.w) { ctx.fillStyle = RCSS[4]; ctx.fillRect(x - 1, y, q.b ? 5 : 3, 1) } else { const n = q.b ? 3 : 2, l = min(4, floor(abs(q.vy) / 90)); ctx.fillStyle = RCSS[3]; ctx.fillRect(x, y - n - l, n, n + l); ctx.fillStyle = RCSS[7]; ctx.fillRect(x, y - n - l, n - 1, n - 1 + l) } }
    H.light(X + (gl.dir > 0 ? 1 : -1) * rc * .5, Y - (z.on ? 12 : p.hop + d.h * .5), 58 + s * .8, [.42, 1, .65], .45)
  }
  // strepen achter hem bij het optrekken
  const streaks = (ctx, emi, gl, X, Y, d) => {
    const v = gl.vx || 0, k = max(st.rush / .34, st.wk * .28); if (abs(v) < 70 || gl.stun > 0) return; const s = -sign(v)
    for (let i = 0; i < 3; i++) { const y = Y - 5 - round(i * d.h * .3) - (floor(H.t * 15 + i * 7) & 1), l = round((9 + H.hash(floor(H.t * 15) + i * 13) * 12) * (.5 + k)), x = round(X + s * (d.w * .55 + 4 + i * 2)); for (const c of [ctx, emi]) { c.globalAlpha = k * (c === emi ? .3 : .75); c.fillStyle = RCSS[7]; c.fillRect(s > 0 ? x : x - l, y, l, 1); c.globalAlpha = 1 } }
  }
  const inb = (x, y) => x > 0 && y > 0 && x < W && y < HH && F[y * W + x] > .1
  const oozeFace = (z, s, fd, m) => {
    const er = s * .125, eh = s * .15, gap = s * .19, u = z.u
    if (z.m === 'melt') { if (u < .72) { const k = 1 - ramp(u, .3, .72); eye(OX - gap * (1.1 + u * .4) + fd * s * .08, OY - z.h * .55, er, max(1.6, eh * k), 0, 1, .2, -.4, 1); eye(OX + gap * (1.1 + u * .4) + fd * s * .08, OY - z.h * .55, er, max(1.6, eh * k), 0, 1, .2, -.4, -1) } }
    else if (z.m === 'drop') { if (u > .3) { const y = z.q > 0 ? OY - z.yc - 1 : OY - 47 + z.L * .5; for (const k of [-1, 1]) eye(OX + k * gap + fd * s * .06, y, er, eh, 0, .9, 0, -.5, -k); mouth('o', OX + fd * s * .08, y + eh + 2, s, .6, m) } }
    else if (z.m === 'rise') { if (u < .75) { const y = OY - min(z.yT - 9, 38); for (const k of [-1, 1]) eye(OX + k * gap * (1 - .25 * z.b), y, er * .95, eh * (1 - .3 * ramp(u, .6, .75)), 0, -1, 0, .3, -k); if (u < .5) mouth('gulp', OX, y + eh + 2, s, .5, m) } }
    else if (z.m === 'well') { if (z.h > 11) for (const k of [-1, 1]) eye(OX + k * gap * .95 + fd * s * .08, OY - z.h * .58, er, eh * min(1, z.h / (s * .7)), fd * .5, -.4, 0, 0, -k); if (z.h > s * .6) mouth('joy', OX + fd * s * .1, OY - z.h * .58 + eh + 3, s * .8, .8, m) }
    else { const y = OY - 2; for (const k of [-1, 1]) eye(OX + k * gap * .95 + fd * s * .08, y, er * z.shr, eh * z.shr, fd * .6, sin(z.an), 0, 0, -k); if (z.shr > .8) mouth('joy', OX + fd * s * .1, y + eh + 3, s * .8, .8, m) }
  }
  const fc = { x: 0, y: 0, my: 0, er: 0 }
  const bodyFace = (gl, d, s, fd, m, rc, ox) => {
    const p = st.p, T = H.t, fy = OY - round(p.hop), x0 = OX + ox, lean = st.lean.x, D = gl.dir > 0 ? 1 : -1, mid = fy - d.h * .45, t = st.mt
    // uitrekken bij de hap: een kop aan een nek, en na de hap zakt er een bobbel door de nek terug
    const head = rc > 3 ? { x: x0 + D * rc, y: min(mid - sin(clamp(p.reach, 0, 1) * PI) * 3, fy - s * .5 * min(1, p.reach)), r: s * lerp(.4, .46 + p.open * .07, min(1, p.reach)), d: rc, gulp: gl.mood === 'bite' && st.chew > 0 && t > .13 ? (t - .13) / .26 : -9 } : null
    head0 = !!head; body(d, x0, fy, lean, head)
    // drijvende spullen en bubbels, half doorschijnend in het lijf
    for (const [n, fx, fv, lv, ph] of FLOAT) {
      if ((gl.level || 1) < lv) continue; const [r, pal] = ITEMS[n], a = sin(T * .8 + ph) * .03, v = fv + a, bx = round(x0 + fx * d.w * (1 - v * v * .25) + lean * v * v + st.lean.v * -.02 - r[0].length / 2 + sin(T * .5 + ph) * 1.2), by = round(fy - v * d.h - r.length / 2 - 1)
      for (let j = 0; j < r.length; j++) for (let i = 0; i < r[j].length; i++) { const c = pal[r[j][i]], x = bx + i, y = by + j; if (c && inb(x, y)) { const q = y * W + x; P[q] = mix(P[q], c, .78) } }
    }
    for (const b of BUB) { const v = (T * b.s + b.o) % 1, x = round(x0 + b.x * d.w * (1 - v * .4) + lean * v * v + sin(T * 2 + b.o * 9) * 1.3), y = round(fy - 3 - v * (d.h - 6)); if (!inb(x, y)) continue; if (b.r > 1.2) { for (const [i, j] of [[0, -1], [-1, 0], [1, 0], [0, 1]]) if (inb(x + i, y + j)) { const q = (y + j) * W + x + i; P[q] = mix(P[q], COL[8], i + j < 0 ? .75 : .4) } } else { const q = y * W + x; P[q] = mix(P[q], COL[8], .6) } }
    // glans linksboven
    { const gx = x0 - d.w * .27 + lean * .6, gy = fy - d.h * .8; ell(gx, gy, max(2, d.w * .085), max(1.4, d.h * .06), (x, y) => { if (inb(x, y)) P[y * W + x] = COL[9] }); const a = round(gx - d.w * .09), b = round(gy + d.h * .13); if (inb(a, b)) { set(a, b, COL[9]); set(a, b + 1, COL[8]) } }
    // gezicht: schuift over het lijf bij het omdraaien, het voorste oog wordt iets smaller
    const lk = st.lx.x, lv = st.ly.x, side = fd * s * (head ? .04 : .115), cx = (head ? head.x : x0 + lean * .34) + side + lk * s * .035, ey = (head ? head.y - head.r * (.2 + p.open * (p.mouth === 'maw' ? .42 : .08)) : fy - d.h * (.52 + .02 * (1 - lv))) + (p.flat ? 1 : 0)
    const big = s < 36 ? 1.16 : 1, er = s * .112 * p.eye * big, eh = min(s * .142 * p.eye * big, d.h * (p.flat ? .3 : .25)), gap = s * (head ? .17 : .19)
    let lid = p.lid; if (lid >= 0 && lid < .9) { const b = st.blink; if (b < .13) lid = b < .03 || b > .1 ? .6 : 1 }
    const my = ey + eh + s * (.065 + (p.mouth === 'maw' ? .2 * p.open : p.mouth === 'yawn' ? .12 * p.open : p.mouth === 'o' || p.mouth === 'lick' ? .08 : 0)), ch = round(ey + eh + s * .03), mx = cx + fd * s * .03, mY = p.flat ? min(my, fy - 5) : my
    if (p.mouth !== 'maw') for (const k of [-1, 1]) { const bx = round(cx + k * s * .3), w = s > 40 ? 3 : 2; for (let j = 0; j < 2; j++) for (let i = -w + j; i <= w - j; i++) if (inb(bx + i, ch + j)) { const q = (ch + j) * W + bx + i; P[q] = mix(P[q], BLUSH, .8) } }
    if (p.puff > .3) for (const k of [-1, 1]) ell(cx + k * s * .24, my + 1, s * .1, s * .09, (x, y) => { if (inb(x, y)) P[y * W + x] = COL[7] })
    mouth(p.mouth, mx, mY, s, p.open, m)
    for (const k of [-1, 1]) { const lead = k * fd > 0 ? 1 - .16 * abs(fd) : 1, ex = cx + k * gap * (k * fd > 0 ? 1 - .06 * abs(fd) : 1); if (p.mouth === 'dizzy') spiral(ex, ey, er, max(3, eh), k); else eye(ex, ey, er * lead, eh, lk, lv, lid, p.brow, -k) }
    if (p.tear) for (const k of [-1, 1]) { const q = (T * .7 + (k > 0 ? .5 : 0)) % 1, x = round(cx + k * (gap + er * .5)), y = round(ey + eh + q * s * .26); set(x, y, TEAR); set(x, y + 1, TEAR); set(x + 1, y + 1, TEAR); set(x, y - 1, WHITE); lit(x, y, rgb('8fdcff', 160)) }
    if (st.warn) { const q = (T * 2.6) % 1, x = round(cx - st.warn.s * (gap + er + 2)), y = round(ey - eh - 1 + q * 6); set(x, y, TEAR); set(x, y - 1, WHITE); set(x, y + 1, TEAR); set(x + 1, y + 1, TEAR); set(x - 1, y + 1, TEAR); lit(x, y, rgb('8fdcff', 180)) } // zweetdruppel
    fc.x = mx; fc.y = mY; fc.my = mY; fc.er = er
  }
  const extras = (ctx, emi, gl, X, Y, d, s, ox, fd) => {
    const p = st.p, T = H.t, mx = X - OX + fc.x, my = Y - OY + fc.y
    if (p.mouth === 'sleep') { // zzz en snotbel
      const b = (sin(T * 1.7) + 1) * .5, r = round(1 + b * 3), nx = round(mx + 3), ny = round(my - 3); ctx.fillStyle = '#bff3ff'; ctx.fillRect(nx, ny - r, r * 2, 1); ctx.fillRect(nx, ny + r, r * 2, 1); ctx.fillRect(nx - 1, ny - r + 1, 1, r * 2 - 1); ctx.fillRect(nx + r * 2, ny - r + 1, 1, r * 2 - 1); ctx.fillRect(nx + 1, ny - r + 2, 1, 1)
      for (let i = 0; i < 3; i++) { const k = (T * .4 + i / 3) % 1, zx = round(X + s * .5 + k * 14 + sin(k * 7) * 3), zy = round(Y - d.h - k * 26), n = 3 + floor(k * 3); for (const c of [ctx, emi]) { c.globalAlpha = (1 - k) * (c === emi ? .5 : 1); c.fillStyle = '#c9ffe4'; c.fillRect(zx, zy, n, 1); c.fillRect(zx, zy + n - 1, n, 1); for (let j = 1; j < n - 1; j++) c.fillRect(zx + n - 1 - j, zy + j, 1, 1); c.globalAlpha = 1 } }
    }
    if (p.mouth === 'lick' && st.help > .3) { // tong naar de val, met glinstering waar hij raakt
      const dx = st.helpX - gl.x, sd = abs(dx) > 9 ? sign(dx) : fd > 0 ? 1 : -1, tx = abs(dx) > 9 ? max(sd * st.helpX, sd * mx + 15) * sd : mx + sd * 17, ty = Y - 8 + sin(T * 13) * 6, k = (.62 + .38 * sin(T * 13 + 1)) * st.help, ex = lerp(mx, tx, k), ey = lerp(my, ty, k), n = max(2, floor(abs(ex - mx) + 1))
      for (let i = 0; i <= n; i++) { const q = i / n, x = round(lerp(mx, ex, q)), y = round(lerp(my, ey, q) + sin(q * PI) * 3 + 1); ctx.fillStyle = '#4a1038'; ctx.fillRect(x, y - 2, 1, 6); ctx.fillStyle = '#f2587f'; ctx.fillRect(x, y - 1, 1, 4); ctx.fillStyle = '#ffa9b6'; ctx.fillRect(x, y - 1, 1, 1) }
      ctx.fillStyle = '#ff8fa3'; ctx.fillRect(round(ex) - 1, round(ey) - 1, 4, 5); ctx.fillStyle = '#ffc4cc'; ctx.fillRect(round(ex), round(ey) - 1, 2, 1)
      if (k > .75) for (let i = 0; i < 3; i++) { const a = H.hash(floor(T * 9) + i * 5), b = H.hash(floor(T * 9) + i * 11), x = round(ex + sd * 3 + (a - .5) * 14), y = round(ey - 3 - b * 11); for (const c of [ctx, emi]) { c.fillStyle = i ? '#ffe066' : '#d6ffda'; star(c, x, y, i > 0) } }
    }
  }
  H.gloopart = {
    init() { st = main; Object.assign(main, fresh()); for (const w of wet) { w.a.fill(0); w.lo = CELL; w.hi = -1 } for (const d of drops) d.l = 0 }, update, draw,
    // voor het verhaal: blij hopje, kauwen met volle mond
    joy: (t = .6) => { main.joy = t; main.hopT = 0; main.hopH = 9 }, chew: (t = 1.25) => { main.chew = t },
    // toren: plek waar een nieuwe hoed landt, handig voor vliegende hoeden
    hatTop: () => { st = main; const gl = H.S?.gloop; let a = null; for (const h of st.hats) if (h.wait <= 0 && !h.home) a = h; if (a) return { x: a.x, y: a.y - 7 }; if (!gl || !st.gl) return { x: H.GLOOP.x, y: H.GLOOP.y - 40 }; const b = top(gl, gl.x, gl.y); return { x: b.x, y: b.y } }
  }
})()
