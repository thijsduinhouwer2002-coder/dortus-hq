'use strict'
;(() => {
  // Speelbare opening: Gloop op het Hoedenfeest van Klagendam. x telt in de wereld, het scherm is x - cam.
  // Stappen (st.step): walk (rondkijken en pesten), grab (de hoed van Pip, stilte, MONSTER!), chase, cave, card.
  const { sin, cos, abs, max, min, round, floor, PI, random: R } = Math, clamp = H.clamp, T = H.T
  const RR = (a, b) => a + R() * (b - a), pick = a => a[floor(R() * a.length)], sfx = (n, o) => H.audio?.sfx?.(n, o), fx = (k, x, y, o) => { x -= st.cam; if (x > -40 && x < 680) H.fx?.burst?.(k, x, y, o) }
  let st = null, el = null, FL = 300, WW = 1900, props = [], own = false, inDraw = false
  const keys = { l: 0, r: 0 }, ptr = { on: false, x: 0, go: false }

  // ---------- kleine tekeningen
  const SP = {}, bake = (n, rows, pal, k = 1) => { const g = H.mk(rows[0].length * k, rows.length * k); rows.forEach((r, y) => [...r].forEach((c, x) => { if (pal[c]) { g.fillStyle = pal[c]; g.fillRect(x * k, y * k, k, k) } })); SP[n] = g.canvas }
  const bakeAll = () => {
    const o = '#2a1230', B = { o, r: '#ff4a3c', R: '#c0243a', w: '#fff6dc', b: '#5ab8f0', c: '#b8ecff', y: '#ffd95a', g: '#4c9a3e', G: '#8fd45a', L: '#c8f08a', p: '#e2543c', P: '#ff8a68', d: '#98283a' }
    bake('bang', ['.ooo.', 'owwro', 'owrro', 'owrro', 'orrRo', 'orrRo', '.ooo.', 'orrRo', 'orRRo', '.ooo.'], B)
    bake('ask', ['.ooooo.', 'oyyyyyo', 'oyoooyo', '.o.oyyo', '..oyyo.', '..oyo..', '..ooo..', '..oyo..', '..ooo..'], B)
    bake('dots', ['.oooooooooooo.', 'owwwwwwwwwwwwo', 'owoowwoowwooWo'.replace('W', 'w'), 'owoowwoowwoowo', 'owwwwwwwwwwwwo', '.oooowwwoooooo', '....owwo......', '.....oo.......'].map(r => r.padEnd(14, '.')), B)
    bake('note', ['..oooo.', '..oyyyo', '..oyooo', '..oyo..', 'oooyo..', 'oyyyo..', 'oyyyo..', '.ooo...'], B)
    bake('sweat', ['.o.', 'oco', 'obo', 'bbb', 'obo'].map(r => r), B)
    bake('mad', ['.oo.oo.', 'orroro.', 'ooo.ooo', '.......', 'ooo.ooo', '.ororro', '.oo.oo.'], B)
    bake('heart', ['.oo.oo.', 'orrorro', 'orwrrRo', 'orrrrRo', '.orrRo.', '..oRo..', '...o...'], B)
    bake('tomaat', ['..gg...', '.oGGoo.', 'oPppppo', 'oPppppo', 'oppppdo', '.opddo.', '..ooo..'], B)
    bake('kool', ['..oooo..', '.oLGGGo.', 'oLGLGGgo', 'oGLGGLgo', 'oGGLGGgo', 'oGgGGgGo', '.ogGggo.', '..oooo..'], B)
    const h = { o: '#2a1528', a: '#d8955a', b: '#b06c3e', c: '#80462f', i: '#8f96b4', I: '#545a7c' }
    bake('ton', ['..oooooooooooo..', '.oaabbbbbbbbcco.', '.oiiiiiiiiiiIIo.', 'oaabbobbbobbbcco', 'oaabbobbbobbbcco', 'oaabbobbbobbbcco', 'oaabbobbbobbbcco', 'oiiiiiiiiiiiiIIo', 'oaabbobbbobbbcco', 'oaabbobbbobbbcco', 'oaabbobbbobbbcco', '.oiiiiiiiiiiIIo.', '.oaabbbbbbbbcco.', '..oooooooooooo..'], h)
    bake('deksel', ['..oooooooooo..', '.oaaabbbbbcco.', 'oaabbbbbbbbcco', '.oooooooooooo.'], h)
    // pijl: groot, plat en duidelijk
    const a = H.mk(40, 30); for (const [c, d] of [['#5a1220', 0], ['#ffd257', 2], ['#fff3b0', 5]]) { a.fillStyle = c; for (let y = d; y < 30 - d; y++) { const k = 15 - abs(y - 14.5), body = y >= 9 + d * .6 && y <= 20 - d * .6; if (c === '#fff3b0' && y > 13) continue; a.fillRect(body ? d : 20 + d * .4, y, max(0, 20 + k * 1.25 - d * 1.6 - (body ? d : 20 + d * .4)), 1) } } SP.arrow = a.canvas
    const w = H.mk(58, 26); w.fillStyle = o; w.fillRect(2, 0, 54, 20); w.fillRect(0, 2, 58, 16); w.fillStyle = '#fff6dc'; w.fillRect(2, 2, 54, 16); w.fillStyle = o; w.fillRect(12, 20, 8, 2); w.fillRect(12, 22, 5, 3); w.fillStyle = '#fff6dc'; w.fillRect(13, 18, 6, 2); w.fillRect(13, 20, 3, 3); SP.bubble = w.canvas
  }

  // ---------- noodplan als H.village er niet is
  const VP = [['house', 420, 110, 92], ['cabbage', 548, 20, 14], ['cabbage', 580, 20, 14], ['house', 748, 110, 100], ['lantern', 674, 8, 60], ['stall', 862, 70, 50], ['barrel', 936, 18, 20], ['house', 1000, 110, 88], ['table', 1084, 48, 22], ['pie', 1084, 22, 14], ['house', 1180, 90, 92], ['lantern', 1236, 8, 60], ['stage', 1430, 156, 18], ['lantern', 1684, 8, 60], ['fence', 1728, 60, 22], ['cart', 1790, 70, 40], ['cave', 1968, 84, 74]].map(([kind, x, w, h], i) => ({ id: kind + i, kind, x, y: kind === 'pie' ? 279 : 300, w, h }))
  let fb = null
  const fall = (ctx, emi, cam) => {
    if (!fb) {
      const g = H.mk(640, 360); ['#141238', '#1d1a4a', '#2a2560', '#3d3074', '#5a3d80', '#7d4d84'].forEach((c, i) => { g.fillStyle = c; g.fillRect(0, i * 38, 640, 190) }); g.fillStyle = '#fff3cf'; for (let i = 0; i < 90; i++) g.fillRect(H.hash(i) * 640, H.hash(i + 99) * 150, 1, 1); g.beginPath(); g.arc(500, 60, 20, 0, 7); g.fill()
      const h = H.mk(1000, 200); for (let l = 0; l < 2; l++) { h.fillStyle = ['#2b2558', '#211b45'][l]; for (let x = 0; x < 1000; x++) { const y = 40 + l * 45 + sin(x * .013 + l) * 16 + sin(x * .037 + l * 3) * 7; h.fillRect(x, y, 1, 200) } }
      fb = { sky: g.canvas, hill: h.canvas }
    }
    ctx.drawImage(fb.sky, 0, 0); ctx.drawImage(fb.hill, -round(cam * .18) % 360, 120)
    ctx.fillStyle = '#4b6a48'; ctx.fillRect(0, FL - 3, 640, 64); ctx.fillStyle = '#6f8f52'; ctx.fillRect(0, FL - 3, 640, 2); ctx.fillStyle = '#5a4652'; ctx.fillRect(0, FL + 8, 640, 60)
    for (const p of props) {
      const x = round(p.x - cam), l = x - (p.w >> 1), b = st.vs.broken[p.id] !== undefined; if (x < -90 || x > 730) continue
      if (p.kind === 'house') { ctx.fillStyle = '#c9a982'; ctx.fillRect(l, FL - 62, p.w, 60); ctx.fillStyle = '#5c3340'; for (let i = 0; i < 34; i++) ctx.fillRect(l - 6 + i, FL - 62 - i, p.w + 12 - i * 2, 1); ctx.fillStyle = '#4a2a38'; ctx.fillRect(x - 9, FL - 28, 18, 26); emi.fillStyle = '#ffb648'; for (const k of [-30, 20]) { ctx.fillStyle = '#ffd98a'; ctx.fillRect(x + k, FL - 48, 12, 12); emi.globalAlpha = .7; emi.fillRect(x + k, FL - 48, 12, 12); emi.globalAlpha = 1 } H.light(x, FL - 40, 90, [1, .7, .4], .5) }
      else if (p.kind === 'lantern') { ctx.fillStyle = '#3a2438'; ctx.fillRect(x - 1, FL - 60, 3, 58); if (!b) { emi.fillStyle = '#ffcf6a'; emi.fillRect(x - 4, FL - 68, 9, 9); H.light(x, FL - 64, 120, [1, .75, .4], .9) } }
      else if (p.kind === 'cave') { ctx.fillStyle = '#2d2742'; for (let i = 0; i < 110; i++) ctx.fillRect(x - 70 - i * .4, FL - 112 + i, 260, 1); ctx.fillStyle = '#07060f'; for (let i = 0; i < 64; i++) { const w = Math.sqrt(1 - ((63 - i) / 64) ** 2) * 34; ctx.fillRect(x - w, FL - 62 + i, w * 2, 1) } }
      else if (p.kind === 'stage') { ctx.fillStyle = '#8a5638'; ctx.fillRect(l, FL - p.h, p.w, p.h - 1); ctx.fillStyle = '#c98a52'; ctx.fillRect(l - 3, FL - p.h, p.w + 6, 4) }
      else if (!b) { ctx.fillStyle = { cabbage: '#7fbf55', barrel: '#a8683c', table: '#b57a48', pie: '#ffd9a0', fence: '#7a5a4a' }[p.kind] || '#a87'; ctx.fillRect(l, p.y - p.h, p.w, p.h - 1) }
    }
  }

  // ---------- deeltjes in de wereld (H.fx rekent in schermpunten en zou meeschuiven)
  const PT = Array.from({ length: 160 }, () => ({ l: 0 })); let pi = 0
  const bit = (x, y, vx, vy, l, c, s, g = 380, puff = 0) => { const q = PT[pi = (pi + 1) % PT.length]; q.x = x; q.y = y; q.vx = vx; q.vy = vy; q.l = q.d = l; q.c = c; q.s = s; q.g = g; q.p = puff }
  const dust = (x, y, n = 4, sp = 30) => { for (let i = 0; i < n; i++) bit(x + RR(-5, 5), y - 1, RR(-1, 1) * sp, -RR(4, 18), RR(.3, .6), pick(['#cbb9a8', '#a893a0', '#e6d6bd']), RR(3, 6), -14, 1) }
  const spray = (x, y, n, cols, sp = 110, s = 3) => { for (let i = 0; i < n; i++) bit(x + RR(-4, 4), y + RR(-4, 4), RR(-1, 1) * sp, -RR(.3, 1.3) * sp, RR(.5, 1), pick(cols), RR(1, s)) }
  const WOOD = ['#d8955a', '#b06c3e', '#80462f'], KOOL = ['#8fd45a', '#4c9a3e', '#c8f08a'], TOM = ['#ff8a68', '#e2543c', '#98283a'], PIE = ['#ffe2a8', '#e8a45a', '#e0486a', '#fff6dc'], GLP = ['#7ee9ad', '#36be8b', '#a9f6c2']

  // ---------- mensen
  let uid = 9000
  const man = (type, x, o = {}) => {
    const c = o.cast && H.CAST.find(q => q.id === o.cast)
    const p = { type, x, y: FL + (o.dy || 0), base: FL + (o.dy || 0), vx: 0, vy: 0, st: 'party', t: 0, seed: R() * 9, cast: o.cast || '', name: c ? T(...c.name) : '', hat: o.hat === undefined ? 'h_' + type : o.hat, em: '', emT: 0, rot: 0, sp: RR(118, 150), role: '', ...o }
    p.h = { uid: uid++, type, look: o.look, vill: o.cast || undefined, act: '', x: 0, y: 0, dir: o.dir || (R() < .5 ? 1 : -1), walk: R() * 40, hp: 1, maxHp: 1, st: { slow: 0, burn: 0, freeze: 0, stun: 0, fly: 0 }, state: 'lane', visits: 0, hat: null, shield: 0, hit: -9 }
    st.men.push(p); return p
  }
  const go = (p, s) => { p.st = s; p.t = 0 }, emo = (p, k, t = .9) => { p.em = k; p.emT = t; p.em0 = t }
  const head = p => p.role === 'pip' ? -46 : -20
  const popHat = (p, vx = 0, vy = 0) => { if (!p.hat) return; st.hats.push({ id: p.hat, x: p.x, y: p.y + head(p), vx, vy, st: vy ? 'fall' : 'hang', t: 0, rot: 0, own: p.cast, s: R() * 9 }); p.hat = null }
  const tease = id => { if (id && !st.teased.includes(id)) st.teased.push(id) }
  const yelp = p => { fx('gil', p.x, p.y - 18); if (st.t - (st.gilT || -9) > .35) { st.gilT = st.t; sfx('gil', { x: p.x - st.cam, pitch: RR(-3, 4) | 0 }) } else yelp0(p) }, yelp0 = p => sfx('yelp', { x: p.x - st.cam, pitch: { knight: -5, bard: 5, priest: -1, dwarf: -7, tourist: 8, thief: 4 }[p.type] || RR(-1, 3) | 0 })
  const away = p => { // naar de dichtstbijzijnde deur, anders het beeld uit
    const d = p.x < st.gx ? -1 : 1; p.h.dir = R() < .28 && !p.cast ? -d : d; p.wrong = p.h.dir !== d; p.door = null
    for (const q of props) if (q.kind === 'house' && (q.x - p.x) * d > 20 && (q.x - p.x) * d < 330) if (!p.door || abs(q.x - p.x) < abs(p.door - p.x)) p.door = q.x
  }
  const gasp = p => { if (/gasp|flee|mob|fly|faint|gone/.test(p.st)) return; go(p, 'gasp'); p.h.dir = p.x < st.gx ? 1 : -1; p.vy = -95; emo(p, 'bang', .8); popHat(p); yelp(p) }
  const scare = (p, fast) => { // iedereen schrikt op zijn eigen manier
    if (p.st !== 'party' && !(fast && /wave|stare|brave/.test(p.st))) return
    if (p.role === 'dans') return
    if (p.role === 'mira') { go(p, 'nod'); return }
    if (p.role === 'ben') { if (fast) faint(p); else go(p, 'brave'); return }
    if (fast) gasp(p); else go(p, 'wave')
  }
  const faint = p => { go(p, 'faint'); p.h.dir = p.x < st.gx ? 1 : -1; popHat(p, p.h.dir * -40, -120); emo(p, 'dots', .7); sfx('clink', { x: p.x - st.cam, pitch: -6 }) }
  const fling = (p, vx, vy) => { go(p, 'fly'); p.vx = vx; p.vy = vy; p.h.dir = vx < 0 ? 1 : -1; p.h.st.stun = 0 }
  const ACT = { wave: 'wave', stare: 'freeze', gasp: 'scream', flee: 'run', brave: 'cower', hop: 'run', freeze: 'freeze', nod: 'wave', guard: 'cower' }
  const upd = (p, dt) => {
    const h = p.h, gx = st.gx, dx = gx - p.x, d = abs(dx); p.t += dt; h.st.stun = max(0, h.st.stun - dt); h.st.fly = 0; h.hat = p.hat; h.act = ACT[p.st] || ''; if (p.cast) { const arm = /^(rage|mob)$/.test(p.st) || p.st === 'brave' && p.t < .6; h.cast = arm ? p.cast : undefined; h.vill = arm ? undefined : p.cast }
    if (p.emT > 0) p.emT -= dt
    let run = 0
    const beat = st.t * 6.2 + p.seed
    if (p.y < p.base || p.vy < 0) { p.vy += 620 * dt; p.y += p.vy * dt; if (p.y >= p.base) { p.y = p.base; p.vy = 0; if (p.st === 'fly') { dust(p.x, p.y, 5, 40); h.st.stun = .55; go(p, 'daze'); sfx('land', { x: p.x - st.cam }) } } }
    const air = p.y < p.base
    if (p.st === 'party') {
      h.state = 'lane'; h.enraged = false
      if (p.role === 'pip') { h.dir = -1; h.enraged = false; if (st.step === 'grab') h.dir = -1 }
      else if (p.role === 'pub') { h.dir = 1; h.act = sin(st.t * 1.3 + p.seed) > .2 ? 'cheer' : '' }
      else if (p.role === 'mira') { h.loot = true; if (sin(st.t * .9 + p.seed) > 0) { h.walk += 20 * dt; p.x += sin(st.t * .45) * 14 * dt; h.dir = sin(st.t * .45) > 0 ? 1 : -1 } }
      else if (p.role === 'ben') h.dir = sin(st.t * .5) > 0 ? 1 : -1
      else { h.act = 'dance'; p.x = p.x0 + sin(beat * .5) * 7; h.dir = cos(beat * .5) > 0 ? 1 : -1; if (p.role === 'dans' && p.emT <= 0) emo(p, 'note', 1.1) }
      if (p.role === 'dans' || p.role === 'pip' || p.role === 'pub') return
      if (st.step === 'walk' && d < 205 && abs(p.x - st.cam - 320) < 316) { if (d < 40) gasp(p); else if (p.t > .3 + (p.seed % 1) * .5) scare(p) }
    } else if (p.st === 'wave') { // eerst vriendelijk: hoed omhoog
      h.dir = dx > 0 ? 1 : -1; if (p.t < .05) emo(p, 'heart', .7)
      if (d < 34) gasp(p); else if (p.t > .75) { go(p, 'stare') }
    } else if (p.st === 'stare') { h.dir = dx > 0 ? 1 : -1; if (p.em !== 'ask') emo(p, 'ask', .5); if (d < 34 || p.t > .5) { if (p.role === 'foto' && !p.shot) { p.shot = 1; p.t = -.35; p.flash = .16; sfx('photo', { x: p.x - st.cam }) } else gasp(p) } } else if (p.st === 'gasp') {
      h.state = 'flee'; if (p.t > .42 && !air) { if (p.role === 'bas') { go(p, 'hop'); p.vy = -150; p.y -= .1; p.hx = p.x } else if (p.cast === 'truus' && !st.pie) go(p, 'guard'); else { go(p, 'flee'); away(p) } }
    } else if (p.st === 'guard') { h.dir = dx > 0 ? 1 : -1; if (st.gx > p.x + 190) { go(p, 'party'); p.t = -99 } // Truus laat haar taart niet in de steek
    } else if (p.st === 'flee') {
      h.state = 'flee'; if (p.wrong && (d < 52 || p.t > .8)) { p.wrong = false; h.dir *= -1; emo(p, 'bang', .5); p.vy = -60; p.y -= .1 }
      const sg = st.stageX; if (!st.alarm && h.dir > 0 && p.x > sg - 215 && p.x < sg && !p.door) { h.dir = -1; p.wrong = false }
      if (h.dir * dx > 0 && d < 46 && d > 30 && !air) { p.vy = -190; p.y -= .1 } // over hem heen
      run = h.dir * p.sp
      if (p.door && !p.wrong && abs(p.x - p.door) < 5 && !air) { go(p, 'gone'); fx('plof', p.x, p.y); sfx('deur', { x: p.x - st.cam }) }
      if (p.x < st.cam - 40 || p.x > st.cam + 700) go(p, 'gone')
      if (!air) for (const q of st.men) if (q !== p && q.st === 'flee' && q.h.dir !== h.dir && abs(q.x - p.x) < 7 && q.y >= q.base && p.t > .15 && q.t > .15 && !(p.bumped && q.bumped)) { p.bumped = q.bumped = 1; const s = p.x < q.x ? -1 : 1; fling(p, s * 55, -130); fling(q, -s * 55, -130); dust(p.x, p.y, 6, 50); sfx('hit', { x: p.x - st.cam }); emo(p, 'bang', .5); break }
    } else if (p.st === 'fly') { h.state = 'flee'; h.st.fly = .3; p.x += p.vx * dt; p.rot += dt * 14 * (p.vx < 0 ? -1 : 1); if (p.vx) h.walk += 90 * dt } else if (p.st === 'daze') { p.rot = 0; h.state = 'lane'; h.act = undefined; if (p.t > .55) { go(p, 'flee'); away(p); p.wrong = false } } else if (p.st === 'brave') { // Blikken Ben: heel dapper, heel kort
      h.dir = dx > 0 ? 1 : -1; if (p.t < .5) { h.act = undefined; run = h.dir * 34 } else { h.enraged = false; p.jx = round(sin(st.t * 60)); if (p.emT <= 0) emo(p, 'sweat', .4) } if (d < 46 || p.t > 1.6) { p.jx = 0; faint(p) }
    } else if (p.st === 'faint') { const k = clamp(p.t / .32, 0, 1); p.rot = -h.dir * PI / 2 * k * k; h.state = 'lane'; if (k === 1 && !p.fl) { p.fl = 1; dust(p.x - h.dir * 10, p.y, 7, 46); sfx('armor', { x: p.x - st.cam }) } } else if (p.st === 'nod') { // Mira neemt haar hoed af voor een vakman, en gaat verder met stelen
      h.dir = dx > 0 ? 1 : -1; if (p.t > .8) { go(p, 'sneak'); h.dir = -1 }
    } else if (p.st === 'sneak') { h.loot = true; run = -46; for (const q of st.hats) if (q.st === 'ground' && abs(q.x - p.x) < 7 && !q.own) { q.st = 'gone'; emo(p, 'heart', .7); sfx('steal', { x: p.x - st.cam }) } if (p.x < st.cam - 40) go(p, 'gone') } else if (p.st === 'hop') { h.state = 'flee'; const k = min(1, p.t / .45); p.x = H.lerp(p.hx, p.ton, k); if (!air && p.t > .2) { go(p, 'ton'); st.ton.in = p; sfx('mimic', { x: p.x - st.cam, vol: .6 }); st.ton.sq = .7; dust(p.x, p.y, 4) } } else if (p.st === 'rage') { // Truus is woedend en geeft niet op
      h.act = undefined; h.dir = dx > 0 ? 1 : -1; if (p.t < 1.1) { p.x += sin(st.t * 60) * .5; if (p.emT <= 0) emo(p, 'mad', .8); } else if (d > 54) run = h.dir * min(104, d) ; else if (!air && sin(st.t * 5) > .6) { p.vy = -80; p.y -= .1 }
    } else if (p.st === 'mob') { // de optocht met fakkels
      h.state = 'lane'; h.enraged = true; h.loot = false; h.dir = 1; h.act = p.look === undefined ? undefined : ''; if (p.tossT > 0) { p.tossT -= dt; h.act = 'throw'; h.actT = .7 - p.tossT } else h.actT = undefined; const goal = st.mobX - p.off, v = clamp((goal - p.x) * 5, -40, 235); p.x += v * dt; if (abs(v) > 12) { h.walk += max(v, 60) * dt; if (R() < dt * 3) dust(p.x - 6, p.y, 1, 10) } else if (!air && R() < dt * 2.4) { p.vy = -85; p.y -= .1 }
    } else if (p.st === 'throw') { h.dir = -1; h.enraged = true; if (p.tossT > 0) { p.tossT -= dt; h.act = 'throw'; h.actT = .7 - p.tossT } else h.actT = undefined; if ((p.cd -= dt) < 0 && d < 330 && dx < 0) { p.cd = 1.45; toss(p, p.k) } if (d < 58) { h.enraged = false; h.actT = undefined; p.door = null; gasp(p) } } else if (p.st === 'freeze') { h.state = 'lane'; if (p.t > p.wait && h.dir > 0) { h.dir = -1; emo(p, 'dots', 1.2) } } else if (p.st === 'howl') { h.state = 'flee'; if (p.emT <= 0) emo(p, 'mad', .8) } // zwaait met zijn armen
    if (p.rel > 0 && (p.rel -= dt) <= 0 && /mob|throw/.test(p.st)) release(p)
    if (run) { p.x += run * dt; h.dir = run > 0 ? 1 : -1; h.walk += abs(run) * dt; if (abs(run) > 90 && !air && R() < dt * 7) dust(p.x - h.dir * 5, p.y, 1, 12) }
  }

  // ---------- gooien
  const toss = (p, kind) => { if (p.tossT > 0) return; p.tossT = .7; p.kind = kind; p.rel = .26 }
  const release = p => { const kind = p.kind, d = clamp(st.gx + st.vx * .55 - p.x + RR(-26, 26), -300, 330), t = .62 + abs(d) / 700; st.shots.push({ kind, x: p.x, y: p.y - 20, vx: d / t, vy: -(.5 * 620 * t - 6 / t), rot: 0, dir: d > 0 ? 1 : -1 }); sfx('dodge', { x: p.x - st.cam }) }
  const hitGloop = q => { st.vx += q.dir * 150; st.sq.v -= 5; st.splat = .7; st.splatK = q.kind; if (st.gy >= FL) { st.vy = -90; st.gy -= .1 } H.shake?.(2.5); sfx(q.kind === 'kool' ? 'splat' : 'tomaat', { x: q.x - st.cam }) }

  // ---------- happen, brullen, omgooien
  const breakable = /^(barrel|lantern|cabbage|table|stall|cart|fence|pie|bunting|well)$/, soft = /^(barrel|cabbage)$/
  const smash = (p, dir) => {
    if (st.vs.broken[p.id] !== undefined || !breakable.test(p.kind) || p.kind === 'well' || p.kind === 'bunting') return
    st.vs.broken[p.id] = H.t; const x = p.x, y = p.y - p.h * .5, k = p.kind
    if (k === 'pie') { eat(p); return }
    st.broken++; H.shake?.(2); fx(k === 'cabbage' ? 'kool' : k === 'lantern' ? 'glas' : 'hout', x, y, { dir }); dust(x, FL, 6, 50); sfx(k === 'lantern' ? 'frost' : k === 'cabbage' ? 'splat' : 'plof', { x: x - st.cam })
    if (k === 'cabbage' || k === 'cart') { tease('harm'); for (let i = 0; i < 2; i++) st.shots.push({ kind: 'kool', x: x + RR(-8, 8), y: y - 6, vx: dir * RR(20, 130), vy: -RR(90, 210), rot: 0, dir: 0, roll: 1 }); for (const m of st.men) if (m.cast === 'harm') emo(m, 'mad', 1.1) }
    if (k === 'table') { const q = props.find(q => q.kind === 'pie' && abs(q.x - x) < p.w); if (q) smash(q, dir) }
  }
  const eat = p => {
    st.vs.broken[p.id] = H.t; st.pie = true; tease('truus'); st.eatT = 1.5; mood('bite'); fx('taart', p.x, p.y - 8, { n: 26 }); H.gloopart?.chew?.(1.3); sfx('taart'); st.burp = .9
    const t = st.men.find(m => m.cast === 'truus'); if (t) { popHat(t, 0, -150); if (/flee|gasp|wave|stare|party|gone|guard/.test(t.st)) { if (t.st === 'gone') t.x = p.x - 60; go(t, 'rage'); t.h.state = 'lane'; emo(t, 'dots', .9) } }
  }
  const mood = m => { const g = st.gl; g.mood = m; g.moodT = 0 }
  const roar = () => { if (!st || st.lock || st.biteCd > 0) return; st.biteCd = .5; st.biteAt = .13; mood('bite'); st.vx += st.dir * 60; st.done.bite = true; sfx('brul', { x: st.gx - st.cam, vol: .7 }) }
  const chomp = () => {
    const x = st.gx, d = st.dir; let hit = false; st.ring = 0; st.ringX = x + d * 30; fx('brul', x + d * 34, st.gy - 18, { dir: d }); sfx('bite', { x: x - st.cam })
    if (st.step === 'walk' && x > st.stageX - 100 && x < st.stageX + 40) { grab(); return }
    const reach = q => (q - x) * d > -22 && (q - x) * d < 66
    for (const p of st.men) {
      if (/gone|mob|freeze|howl|ton/.test(p.st) || p.role === 'pip' || p.role === 'pub') continue
      if (reach(p.x) && !(p.st === 'fly')) { hit = true; tease(p.cast); yelp(p); if (p.role === 'dans') { popHat(p, d * 30, -150); continue } popHat(p, d * 20, -190); emo(p, 'bang', .7); fling(p, d * RR(90, 140), -RR(170, 215)); p.role = p.role === 'mira' ? 'x' : p.role; p.h.loot = false } else if (abs(p.x - x) < 135) scare(p, true)
    }
    const b = st.ton; if (b && reach(b.x) && !b.gone) { hit = true; b.gone = true; st.broken++; fx('hout', b.x, FL - 10, { n: 20 }); sfx('plof'); const p = b.in; if (p) { p.x = b.x; p.y = p.base; popHat(p, d * 20, -180); fling(p, d * 110, -200); tease('bas'); yelp(p); p.role = 'x' } }
    for (const p of props) if (abs(p.x - (x + d * 22)) < 40 + p.w * .3 && breakable.test(p.kind) && st.vs.broken[p.id] === undefined) { if (p.kind === 'table' && props.some(q => q.kind === 'pie' && st.vs.broken[q.id] === undefined && abs(q.x - p.x) < p.w)) continue; smash(p, d); hit = true; if (p.kind === 'pie') break }
    if (hit) { H.shake?.(3); H.camera.slow = min(H.camera.slow, .45) }
  }

  // ---------- de hoed van Koning Pip
  const music = (on, b) => { if (b) H.audio?.setBiome?.(b); H.audio?.music?.(on) }, crowd = v => { if (st.crowd !== v) { st.crowd = v; H.audio?.loop?.('menigte', v) } }
  const grab = () => { if (st.step !== 'walk') return; st.step = 'grab'; st.stT = 0; st.lock = true; st.sub = 0; st.dir = 1; mood('bite'); sfx('bite'); hint('') }
  const grabUpd = dt => {
    const t = st.stT += dt, pip = st.pip; st.vx *= Math.exp(-dt * 8)
    if (st.sub === 0 && t > .16) { st.sub = 1; pip.hat = null; const y = pip.y + (-46); st.hats.push({ id: 'h_kingpip', x: pip.x, y, st: 'up', t: 0, x0: pip.x, y0: y, rot: 0, own: '', d: .75, king: 1 }); H.shake?.(4); H.camera.slow = .3; music(false); crowd(0); st.hush = true; pip.talk = false; sfx('hat'); for (const p of st.men) if (p.role === 'pub' || p.st === 'rage') { go(p, 'freeze'); p.wait = .35 + R() * .9 } else if (/party|wave|stare/.test(p.st) && p !== pip && p.role !== 'dans') { go(p, 'freeze'); p.wait = 9 } }
    if (st.sub === 1 && t > 1.25) { st.sub = 2; emo(pip, 'ask', .8); mood('idle'); sfx('hover') }
    if (st.sub === 2 && t > 2.25) { st.sub = 3; emo(pip, 'bang', .6); st.blub = .9; sfx('hover', { pitch: -5 }) }
    if (st.sub === 3 && t > 2.85) {
      st.sub = 4; st.alarm = .001; st.hush = false; go(pip, 'howl'); H.fx?.text?.(st.stageX - st.cam, 120, 'MONSTER!', 'red', true, 0, 0, 5); H.shake?.(8); H.camera.flash = .7; H.camera.flashCol = [1, .35, .25]; sfx('gil', { pitch: -4 }); sfx('warn'); mood('shock'); music(true, 'jacht'); sfx('fakkel')
      for (const p of st.men) if (p.st === 'freeze') { p.st = 'party'; p.door = null; gasp(p); p.role = 'x' }
    }
    if (st.sub === 4 && t > 3.6) { st.lock = false; st.step = 'chase'; st.stT = 0; crowd(1); hint('run'); gather() }
  }
  const gather = () => { // wie gepest is loopt vooraan
    const L = [], used = new Set(); for (const id of st.teased) used.add(id); for (const c of H.CAST) used.add(c.id)
    for (const id of used) { let p = st.men.find(m => m.cast === id); if (!p) continue; if (p.st === 'ton') { p.x = st.ton.x; st.ton.in = null } if (abs(p.x - st.cam - 320) > 330 || p.st === 'gone') p.x = st.cam - 30 - L.length * 16; L.push(p) }
    for (const [t, l] of [['peasant'], ['peasant', 0], ['peasant', 4], ['dwarf'], ['peasant', 1], ['peasant', 5], ['peasant', 2]]) L.push(man(t, st.cam - 60 - L.length * 14, { look: l, hat: R() < .7 ? null : 'h_' + t, dy: RR(-3, 5) | 0 }))
    st.mobX = st.gx - 175; L.forEach((p, i) => { go(p, 'mob'); p.off = i * 17 + RR(0, 6); p.rot = 0; p.y = p.base; p.vy = 0; p.role = p.role === 'dans' ? 'dans' : 'x'; p.torch = p.look !== undefined; p.k = p.cast === 'harm' || i % 3 === 1 ? 'kool' : 'tomaat'; p.sp = 150 }); st.mob = L
  }
  const chaseUpd = dt => {
    const t = st.stT += dt, gap = st.gx - st.mobX; st.alarm = min(1, max(st.alarm, .001) + dt * .9)
    const v = gap > 230 ? 210 : gap > 120 ? 128 : gap > 62 ? 92 : 0; st.mobX += v * dt; st.mobX = max(st.mobX, st.cam - 30)
    if (gap < 66 && (st.poke -= dt) < 0) { st.poke = .55; st.vx = max(st.vx, 0) + 175; st.vy = -110; st.gy -= .1; st.sq.v -= 3; sfx('hit', { x: st.gx - st.cam }); H.shake?.(2); emo(st.mob[0], 'mad', .6) }
    if ((st.tossT -= dt) < 0 && t > .5 && st.mob.length) { st.tossT = RR(.55, 1.15); const p = pick(st.mob.filter(p => p.x > st.cam - 10 && p.look !== undefined)) || pick(st.mob); toss(p, p.k) }
    if (st.gx > st.caveX - 16) { st.step = 'cave'; st.stT = 0; st.lock = true; hint(''); for (const k of ['l', 'r']) keys[k] = 0 }
  }

  // ---------- begin, eind
  const start = () => {
    const V = H.village, S = H.S; own = !(V?.draw && V.props?.length); FL = own ? 300 : V.FLOOR ?? 300; WW = own ? 1900 : V.W || 1900; props = own ? VP : V.props
    keys.l = keys.r = 0; ptr.on = ptr.go = false; for (const q of PT) q.l = 0
    const at = (k, d) => props.find(p => p.kind === k)?.x ?? d, cave = at('cave', WW - 90), stage = props.find(p => p.kind === 'stage')
    st = { t: 0, step: 'walk', stT: 0, gx: 74, gy: FL, vx: 0, vy: 0, dir: 1, cam: 0, ci: 0, camV: 0, lock: false, sub: 0, sq: { x: 1, v: 0 }, coy: 0, buf: 0, biteCd: 0, biteAt: 0, eatT: 0, ring: 9, ringX: 0, splat: 0, splatK: '', blub: 0, poke: 0, tossT: .8, men: [], hats: [], shots: [], teased: [], got: [], pie: false, broken: 0, alarm: 0, hush: false, vs: { alarm: 0, broken: {} }, done: {}, hint: '', mob: [], mobX: -999, stageX: stage?.x ?? 1300, deck: stage?.deck ?? stage?.h ?? 26, caveX: min(cave, WW - 40), gl: S.gloop, fire: 1.2, card: 0, iris: 1, ground: 0, ton: null }
    const sx = st.stageX, pub = sx - 134
    // plekken: vaste mensen bij hun spullen, feestvolk ertussen. Iedereen heeft voor het Hoedenfeest iets op
    const M = (t, x, o) => { const p = man(t, x, o); p.x0 = p.x; return p }, F = (look, hat, x, dy, o) => M('peasant', x, { look, hat: 'h_' + hat, dy, ...o })
    F(3, 'dwarf', 372, -2); F(5, 'bard', 402, 2); M('peasant', 480, { cast: 'harm', dy: -2 }); F(0, 'ranger', 632, 3)
    M('knight', 706, { cast: 'ben', role: 'ben', dy: 1 }); F(4, 'alchemist', 806, -2); F(1, 'peasant', 834, 2)
    M('thief', 902, { cast: 'mira', role: 'mira', dy: 3 }); M('tourist', 966, { role: 'foto', dy: -1 })
    M('peasant', 1052, { cast: 'truus', dy: -2 }); M('bard', 1136, { role: 'dans', dy: 4 })
    st.ton = { x: 1238, in: null, sq: 1, walk: 0, gone: false }; M('priest', 1206, { cast: 'bas', role: 'bas', ton: 1238, dy: 0 })
    ;[[2, 'mage'], [5, 'pirate'], [0, 'peasant'], [3, 'dwarf'], [4, 'priest']].forEach(([l, h], i) => F(l, h, pub + i * 18, [2, -2, 4, -1, 3][i], { role: 'pub', dir: 1 }))
    st.pip = M('kingpip', sx + 8, { role: 'pip', dir: -1 }); st.pip.base = st.pip.y = FL - st.deck; st.pip.talk = true
    const run = st.caveX - sx; M('bard', sx + run * .56, { role: 'dans', dy: 4 })
    for (const [k, l, h] of [[.36, 1, 'ranger'], [.62, 0, 'pirate'], [.84, 2, 'mage']]) F(l, h, sx + run * k, -3, { k: 'tomaat', cd: .3, wacht: 1 })
    H.heroart?.warm?.(st.men.map(p => p.h))
    Object.assign(S.gloop, { hats: [], level: 1, home: true, ooze: null, stun: 0, inv: 0, dir: 1, vx: 0, walk: 0, mood: 'idle', moodT: 0 }); S.heroes = []; S.drops = []; place()
    env(); music(true, 'dorp'); H.fx?.clear?.(); dom()
  }
  const env = () => { const a = st.alarm; const L = (x, y) => x.map((v, i) => H.lerp(v, y[i], a)); H.env = { ambient: L([.62, .56, .82], [.72, .42, .5]), sky: L([.8, .78, 1], [1, .62, .6]), fog: L([.4, .3, .6], [.6, .2, .2]), fogAmt: .05, grade: L([1, 1, 1], [1.06, .97, .95]), water: 0, rays: 0, dust: 0, moon: { x: 500, y: 30 }, ...(H.village?.env?.(a) || {}) } }
  const place = () => { const g = st.gl; g.cam = round(st.cam); g.x = st.gx - g.cam; g.y = st.gy; g.vx = st.lock && st.step !== 'cave' ? 0 : st.vx; g.dir = st.dir }
  const finish = v => { // alles netjes achterlaten voor nacht 1
    if (!st) return; const S = H.S; crowd(0); delete S.gloop.cam; if (el) { const e = el; el = null; e.classList.add('out'); setTimeout(() => e.remove(), 850) }
    Object.assign(S.gloop, { x: H.GLOOP.x, y: H.GLOOP.y, lane: 2, dir: -1, vx: 0, mx: 0, walk: 0, ooze: null, stun: 0, inv: 0, home: true, hats: [], mood: 'idle', moodT: 0 }); S.heroes = []; S.drops = []
    H.camera.slow = 1; H.camera.flash = 0; H.camera.shake = 0; H.fx?.clear?.(); music(true, H.biome()); st = null; if (H.view) H.view.style.touchAction = ''
    H.sim.endIntro(v)
  }
  const result = () => ({ hats: st.got.slice(-14), teased: st.teased.slice(), pie: st.pie, broken: st.broken })
  const skip = () => { if (!st) return false; const v = result(); if (!v.hats.includes('h_kingpip')) { for (const h of ['h_peasant', 'h_dwarf', 'h_priest']) if (v.hats.length < 3) v.hats.push(h); v.hats.push('h_kingpip') } if (!v.teased.length) { v.teased = ['truus', 'ben']; v.pie = true } v.broken = max(v.broken, 2); finish(v); return true }

  // ---------- laag met knop, namen en aanwijzingen
  const dom = () => {
    document.getElementById('intro')?.remove(); const root = document.getElementById('ui'); if (!root) return
    el = document.createElement('div'); el.id = 'intro'; el.innerHTML = `${H.CAST.map(c => `<div class="i-nm" data-n="${c.id}">${T(...c.name)}</div>`).join('')}<div class="i-hint"></div><div class="i-card"><h1>Hats of the Fallen</h1><p>${T('De volgende nacht staan ze voor je deur.', 'The next night, they are at your door.')}</p></div><button class="i-roar">${T('Hap', 'Bite')}</button><button class="i-skip">${T('Overslaan', 'Skip')}</button>`
    if (matchMedia('(pointer:coarse)').matches) el.classList.add('touch')
    el.querySelector('.i-skip').addEventListener('click', e => { e.stopPropagation(); skip() }); el.querySelector('.i-roar').addEventListener('pointerdown', e => { e.stopPropagation(); e.preventDefault(); roar() }); el.querySelector('.i-card').addEventListener('pointerdown', () => { if (st && st.card > 1) st.card = 9 })
    root.appendChild(el); el.nm = [...el.querySelectorAll('.i-nm')]; if (H.view) H.view.style.touchAction = 'none'
  }
  const hint = k => { // hooguit drie aanwijzingen: lopen, happen, vluchten
    if (!el || st.hint === k) return; st.hint = k; const e = el.querySelector('.i-hint'), to = document.getElementById('ui')?.dataset.mode === 'touch' || el.classList.contains('touch'), pad = document.getElementById('ui')?.dataset.mode === 'pad'; if (!k) { e.classList.remove('on'); return }
    e.innerHTML = { walk: pad ? `<kbd>stick</kbd><span>${T('Lopen en springen', 'Walk and jump')}</span>` : to ? `<span>${T('Tik waar je heen wilt', 'Tap where to go')}</span>` : `<kbd>A</kbd><kbd>W</kbd><kbd>D</kbd><span>${T('Lopen en springen', 'Walk and jump')}</span>`, bite: pad ? `<kbd>A</kbd><span>${T('Hap!', 'Bite!')}</span>` : to ? `<kbd>${T('Hap', 'Bite')}</kbd><span>${T('Tik!', 'Tap!')}</span>` : `<kbd>${T('Spatie', 'Space')}</kbd><span>${T('Hap!', 'Bite!')}</span>`, run: to ? `<span>${T('Vlucht naar je hol!', 'Run to your cave!')}</span>` : `<kbd>D</kbd><span>${T('Vlucht naar je hol!', 'Run to your cave!')}</span>` }[k]; e.classList.add('on')
  }
  const hints = () => {
    if (st.step === 'walk') {
      if (!st.done.walk) { if (st.ground > 46) { st.done.walk = true; hint('') } else if (st.t > 1.1) hint('walk') } else if (!st.done.bite) { const near = st.men.some(p => !/gone|ton/.test(p.st) && abs(p.x - st.gx) < 120) || props.some(p => p.kind === 'pie' && abs(p.x - st.gx) < 90); if (st.hint !== 'bite') { if (near && !st.done.bh) { hint('bite'); st.done.bh = st.t } } else if (st.t - st.done.bh > 11) hint('') } else if (st.hint === 'bite') hint('')
    } else if (st.step === 'chase' && st.stT > 5) hint('')
  }

  // ---------- elke tik
  const update = dt => {
    if (!st) return
    if (H.audio && st.t === 0) music(true, 'dorp')
    st.t += dt; const g = st.gl; g.moodT += dt; if (g.mood === 'bite' && g.moodT > 1.15 || g.mood === 'shock' && g.moodT > .9 || g.mood === 'happy' && g.moodT > .8) mood('idle')
    if (st.step === 'card') { st.card += dt; if (st.card > 4.6) finish(result()); return }
    // sturen
    let ix = st.lock ? 0 : keys.r - keys.l
    if (ptr.go && !st.lock) { const w = ptr.on ? ptr.sx + st.cam : ptr.x; if (abs(w - st.gx) < 6) { if (!ptr.on) ptr.go = false } else ix = w > st.gx ? 1 : -1 }
    if (st.step === 'chase' && st.stT > 32) ix = 1
    if (st.step === 'cave') ix = 1
    if (ix) st.dir = ix
    const air = st.gy < FL, top = st.step === 'chase' || st.step === 'cave' ? 106 : 86, ac = ix ? (Math.sign(st.vx) === -ix ? 1000 : 620) : 700, want = ix * top * (st.eatT > .6 ? .15 : 1)
    st.vx += clamp(want - st.vx, -ac * dt * (air ? .6 : 1), ac * dt * (air ? .6 : 1)); st.gx += st.vx * dt; st.ground += abs(st.vx) * dt; g.walk += abs(st.vx) * dt
    st.gx = clamp(st.gx, 26, WW - 20); if (st.step === 'walk') st.gx = min(st.gx, st.stageX - 40)
    if (st.burp > 0 && (st.burp -= dt) <= 0 && st.step === 'walk') { sfx('burp'); H.fx?.text?.(st.gx - st.cam, st.gy - 60 - g.hats.length * 5, T('BURP', 'BURP'), 'green', true) }
    st.eatT = max(0, st.eatT - dt); st.splat = max(0, st.splat - dt); st.biteCd -= dt; st.blub = max(0, st.blub - dt); st.ring += dt
    // springen, met een beetje geduld voor late en vroege drukkers
    st.buf -= dt; st.coy = air ? st.coy - dt : .09
    if (st.buf > 0 && st.coy > 0 && !st.lock) { st.buf = 0; st.coy = 0; st.vy = -235; st.gy -= .1; st.sq.v += 5; dust(st.gx, FL, 5, 40); sfx('spring', { x: st.gx - st.cam, vol: .5 }) }
    if (st.gy < FL) { st.vy += (st.vy < 0 && !st.jump ? 1050 : 660) * dt; st.gy += st.vy * dt; if (st.gy >= FL) { st.gy = FL; if (st.vy > 60) { st.sq.v -= min(9, st.vy * .035); dust(st.gx, FL, 6, 46); sfx('land', { x: st.gx - st.cam }) } st.vy = 0 } }
    const s = st.sq, tq = st.gy < FL ? 1 + min(.2, abs(st.vy) * .0009) : 1; s.v += ((tq - s.x) * 260 - s.v * 15) * dt; s.x = clamp(s.x + s.v * dt, .6, 1.4)
    if (abs(st.vx) > 60 && st.gy >= FL && R() < dt * (st.step === 'chase' ? 12 : 6)) dust(st.gx - st.dir * 14, FL, 1, 14)
    if (st.biteAt > 0 && (st.biteAt -= dt) <= 0) chomp()
    if (st.step === 'walk') { // aanlopen tegen klein spul gooit het om, de rest is happen
      if (abs(st.vx) > 60) for (const p of props) if (soft.test(p.kind) && abs(p.x - st.gx) < 14 + p.w * .25 && st.vs.broken[p.id] === undefined && st.gy > FL - 26 && p.y > FL - 30) smash(p, st.dir)
      for (const p of props) if (p.kind === 'pie' && st.vs.broken[p.id] === undefined && abs(p.x - st.gx) < 14) eat(p) // niemand loopt zomaar langs taart
      const b = st.ton; if (b && !b.gone && !b.in && abs(st.vx) > 60 && abs(b.x - st.gx) < 14 && !st.men.some(m => m.role === 'bas')) b.gone = true
      if (!st.done.pub && st.gx > st.stageX - 250) st.done.pub = 1
      if (st.gx > st.stageX - 44) grab()
      if ((st.fire -= dt) < 0) { st.fire = RR(1.1, 2.4); H.fx?.burst?.('firework', RR(200, 600), RR(28, 80)) }
    }
    if (st.step === 'grab') grabUpd(dt); if (st.step === 'chase' || st.step === 'cave') { if (st.step === 'chase') chaseUpd(dt); else { st.stT += dt; st.alarm = 1; st.mobX = min(st.mobX + 40 * dt, st.caveX - 95); st.iris = clamp(1 - (st.stT - .15) / .8, .085, 1); if (st.stT > 1.9) st.iris = max(0, .085 - (st.stT - 1.9) * .4); if (st.stT > .9 && !st.done.pst) { st.done.pst = 1; st.blub = .9; st.shots.length = 0; H.fx?.clear?.() } if (st.stT > .35) music(false); st.gx = min(st.gx, st.caveX + 4); if (st.stT > 2.35) { st.step = 'card'; for (const n of el?.nm || []) n.classList.remove('on'); el?.querySelector('.i-card').classList.add('on'); el?.classList.add('end'); sfx('bossdeath'); H.S.heroes = [] } } }
    if (st.step === 'grab' && st.sub === 4) st.alarm = min(1, st.alarm + dt * .9)
    if (st.alarm) for (const p of st.men) if (p.wacht && p.st === 'party') { go(p, 'throw'); p.y = p.base }
    // de ton met Bas erin loopt alleen als je niet kijkt
    const b = st.ton; if (b && !b.gone) { b.sq += (1 - b.sq) * dt * 9; if (b.in) { b.in.x = b.x; const see = (b.x - st.gx) * st.dir > 0 && abs(b.x - st.gx) < 150; b.go = !see && st.step === 'walk' && b.x < st.stageX - 190; b.look = see; if (b.go) { b.x += 30 * dt * (b.x < st.gx ? -1 : 1); b.walk += dt * 14 } } }
    for (const p of st.men) if (p.st !== 'gone' && p.st !== 'ton' && abs(p.x - st.cam - 320) < 900) upd(p, dt)
    for (const q of st.hats) hatUpd(q, dt); if (st.hats.length > 30) st.hats = st.hats.filter(q => q.st !== 'gone')
    for (const q of st.shots) { q.vy += 620 * dt; q.x += q.vx * dt; q.y += q.vy * dt; q.rot += dt * 9
      if (q.dir && abs(q.x - st.gx) < 19 && q.y > st.gy - 40 && q.y < st.gy && !st.lock) { q.dead = 1; hitGloop(q); fx(q.kind === 'kool' ? 'kool' : 'tomaat', q.x, q.y, { dir: q.dir }) } else if (q.y > FL - 2) { if (q.roll && q.vy > 50) { q.y = FL - 2; q.vy *= -.45; q.vx *= .7 } else { q.dead = 1; if (!q.roll) { fx(q.kind === 'kool' ? 'kool' : 'tomaat', q.x, FL - 3, { n: 8 }); sfx('tomaat', { x: q.x - st.cam, vol: .35 }) } else spray(q.x, FL - 3, 3, KOOL, 40) } } }
    if (st.shots.some(q => q.dead)) st.shots = st.shots.filter(q => !q.dead)
    for (const q of PT) if (q.l > 0) { q.l -= dt; q.vy += q.g * dt; q.x += q.vx * dt; q.y += q.vy * dt; if (q.p) q.vx *= 1 - dt * 3; else if (q.y > FL) { q.y = FL; q.vy *= -.3; q.vx *= .5 } }
    // beeld kijkt vooruit
    const lead = st.step === 'chase' || st.step === 'cave' ? 330 : st.step === 'grab' ? 300 : 250 - st.dir * 30, tc = clamp(st.gx - lead + st.vx * .32, 0, WW - 640); st.camV += ((tc - st.cam) * 16 - st.camV * 8) * dt; st.cam = clamp(st.cam + st.camV * dt, 0, WW - 640)
    const ci = round(st.cam); if (ci !== st.ci) { H.fx?.scroll?.(ci - st.ci); st.ci = ci }
    if (st.step === 'walk') crowd(clamp(1 - abs(st.stageX - 60 - st.gx) / 900, .15, .7)); else if (st.step === 'cave') crowd(max(0, round((1 - st.stT) * 5) / 5))
    st.vs.alarm = st.alarm; env(); hints(); place(); names()
    let nb = null, nd = 260; for (const p of st.men) if (p.st !== 'gone' && p.st !== 'ton') { const d = abs(p.x - st.gx); if (d < nd) { nd = d; nb = p } } // Gloop kijkt naar wie het dichtst bij is; de lichtlaag zou echte helden dubbel belichten
    H.S.heroes = nb ? [{ x: st.gx - st.cam + (nb.x < st.gx ? -1500 : 1500), y: st.gy + 8, state: 'lane', type: nb.type, st: {} }] : [] // alleen een kijkrichting, ver buiten beeld
  }
  const hatUpd = (q, dt) => {
    if (q.st === 'gone') return; q.t += dt; const g = st.gl
    if (q.st === 'hang') { if (q.t > .6) { q.st = 'fall'; q.vx = 0; q.vy = 0 } } else if (q.st === 'fall') { q.vy = min(q.vy + 430 * dt, q.vx ? 400 : 105); q.y += q.vy * dt; q.x += (q.vx || cos(q.t * 7 + q.s) * 16) * dt; q.rot = q.vx ? q.rot + dt * 9 : sin(q.t * 7 + q.s) * .5; if (q.y >= FL) { q.y = FL; q.st = 'ground'; q.rot = 0; q.t = 0; dust(q.x, FL, 3, 22); sfx('hatland', { x: q.x - st.cam }) } }
    if (q.st === 'up') { const k = min(1, q.t / (q.d || .36)), tx = st.gx - 6, ty = st.gy - 72, e = H.ease(k); q.x = H.lerp(q.x0, tx, e); q.y = H.lerp(q.y0, ty, e) - sin(PI * k) * (q.king ? 46 : 14); q.rot = k * PI * 2 * (q.king ? 2 : 1); if (k >= 1) { q.st = 'gone'; g.hats.push(q.id); if (g.hats.length > 14) g.hats.shift(); st.got.push(q.id); if (!q.king && g.mood === 'idle' && st.step === 'walk') { H.gloopart?.joy ? H.gloopart.joy(.5) : mood('happy') } if (q.king) H.fx?.burst?.('gold', g.x, g.y - 70) } } else if (st.step === 'walk') if (q.st !== 'hang' && abs(q.x - st.gx) < 27 && q.y > st.gy - 62 && q.t > .1) { q.st = 'up'; q.t = 0; q.x0 = q.x; q.y0 = q.y; tease(q.own); st.run = st.t - (st.runT || -9) < 2.5 ? min(12, (st.run || 0) + 2) : 0; st.runT = st.t; sfx('hat', { x: g.x, pitch: st.run }); sfx('coin', { x: g.x }); for (let i = 0; i < 6; i++) bit(q.x, q.y - 6, RR(-60, 60), -RR(30, 110), .5, '#ffe277', 2, 160) }
  }
  const names = () => { // naast elkaar? dan stapelen ze, zodat je ze kunt lezen
    if (!el) return; const seen = []
    for (const n of el.nm) {
      const p = st.men.find(m => m.cast === n.dataset.n), ton = p?.st === 'ton', x = p ? (ton ? st.ton.x : p.x) - st.cam : 0
      const on = p && p.st !== 'gone' && !/cave|card/.test(st.step) && !(st.step === 'chase' && !st.teased.includes(p.cast)) && x > 14 && x < 626 && !(ton && st.ton.gone)
      n.classList.toggle('on', !!on); if (!on) continue; n.classList.toggle('mad', st.teased.includes(p.cast))
      let y = min(p.base, p.y + 8) - (p.st === 'faint' ? 26 : p.hat ? 48 : 38) - (p.emT > 0 ? 8 : 0); for (const q of seen) if (abs(q.x - x) < 56 && abs(q.y - y) < 10) y = q.y - 10; seen.push({ x, y })
      n.style.transform = `translate(${(x / 6.4).toFixed(2)}cqw,${(y / 6.4).toFixed(2)}cqw) translateX(-50%)`
    }
  }

  // ---------- tekenen
  const spot = (ctx, emi, c, x, y, a = .7) => { x = round(x - c.width / 2); y = round(y - c.height); ctx.drawImage(c, x, y); emi.globalAlpha = a; emi.drawImage(c, x, y); emi.globalAlpha = 1 }
  const drawMan = (ctx, emi, p) => {
    const h = p.h, x = round(p.x - st.cam) + (p.jx || 0), y = round(p.y); if (x < -70 || x > 710) return; h.x = x; h.y = y
    if (p.role !== 'pip') { ctx.globalAlpha = .35; ctx.fillStyle = '#0c0a24'; ctx.fillRect(x - 8, p.base - 1, 17, 2); ctx.globalAlpha = 1 }
    const turn = p.rot && (p.st === 'faint' || p.st === 'fly'); if (turn) { const cy = p.st === 'faint' ? 0 : 11; h.st.fly = 0; for (const c of [ctx, emi]) { c.save(); c.translate(x, y - cy); c.rotate(p.rot); c.translate(-x, -y + cy) } }
    H.heroart?.draw(ctx, emi, h)
    if (turn) { ctx.restore(); emi.restore() }
    if (p.torch && p.st === 'mob') { const X = x + 8, Y = y - 21; ctx.fillStyle = '#6b3f2a'; ctx.fillRect(X, Y, 2, 12); const k = floor(st.t * 13 + p.seed) % 3; for (const c of [ctx, emi]) { c.fillStyle = '#ff7a2a'; c.fillRect(X - 2, Y - 5, 6, 5); c.fillRect(X - 1 + (k === 1 ? 1 : 0), Y - 8 - (k & 1), 3, 4); c.fillStyle = '#ffe07a'; c.fillRect(X - 1, Y - 4, 4, 3); c.fillRect(X + (k === 2 ? 1 : 0), Y - 6, 1, 3) } }
  }
  const draw = (ctx, emi) => {
    if (!st) { ctx.fillStyle = '#07030c'; ctx.fillRect(0, 0, 640, 360); return }
    if (st.step === 'card') { ctx.fillStyle = '#07030c'; ctx.fillRect(0, 0, 640, 360); return }
    const cam = round(st.cam), g = st.gl; st.cam = cam + (st.cam - cam); const V = H.village; ctx.globalAlpha = emi.globalAlpha = 1
    if (own) fall(ctx, emi, cam); else V.draw(ctx, emi, cam, H.t, st.vs)
    if (st.pip) { drawMan(ctx, emi, st.pip); if (st.pip.talk && abs(st.pip.x - st.cam - 320) < 330) { const x = round(st.pip.x - st.cam) - 74, y = st.pip.base - 74; ctx.drawImage(SP.bubble, x, y); emi.globalAlpha = .12; emi.drawImage(SP.bubble, x, y); emi.globalAlpha = 1; ctx.fillStyle = '#4a2a52'; const n = floor(st.t * 7) % 16; for (let i = 0; i < min(n, 12); i++) { const w = 3 + floor(H.hash(i + floor(st.t * 7 / 16) * 12) * 5); ctx.fillRect(x + 6 + (i % 4) * 12, y + 5 + floor(i / 4) * 4, w + 2, 2); emi.fillStyle = '#4a2a52'; emi.globalCompositeOperation = 'destination-out'; emi.fillRect(x + 6 + (i % 4) * 12, y + 5 + floor(i / 4) * 4, w + 2, 2); emi.globalCompositeOperation = 'source-over' } } }
    const b = st.ton; if (b && !b.gone) { const x = round(b.x - cam), w = b.go ? round(sin(b.walk)) : 0, up = b.go ? 3 : 0, sc = b.sq; if (x > -20 && x < 660) { if (b.go) { ctx.fillStyle = '#e8b08a'; ctx.fillRect(x - 5 + w * 2, FL - 4, 3, 4); ctx.fillRect(x + 3 - w * 2, FL - 4, 3, 4) } const hh = round(14 * sc * 1.35); ctx.drawImage(SP.ton, x - 10, FL - up - hh - 1, 20, hh); if (b.in) { const y = FL - up - hh - 1; if (b.look || b.go) { ctx.fillStyle = '#1a0c20'; ctx.fillRect(x - 6, y - 3, 12, 3); for (const c of [ctx, emi]) { c.fillStyle = '#fff6dc'; const bl = (st.t % 2.2) < .1; if (!bl) { c.fillRect(x - 4, y - 3, 3, 3); c.fillRect(x + 2, y - 3, 3, 3) } } ctx.fillStyle = '#2a1230'; const lk = st.gx < b.x ? 0 : 1; ctx.fillRect(x - 4 + lk * 2, y - 2, 1, 2); ctx.fillRect(x + 2 + lk * 2, y - 2, 1, 2); ctx.drawImage(SP.deksel, x - 7, y - 7) } else ctx.drawImage(SP.deksel, x - 7, y - 3) } } }
    for (const q of st.hats) if (q.st === 'ground' || q.st === 'fall' || q.st === 'hang') { const x = q.x - cam, bob = q.st === 'ground' ? -abs(sin(st.t * 3.4 + q.s)) * 2 : q.st === 'hang' ? sin(q.t * 40) * max(0, .3 - q.t) * 6 : 0; if (x < -20 || x > 660) continue; if (q.st === 'ground') { emi.globalAlpha = .3 + .22 * sin(st.t * 6 + q.s); emi.fillStyle = '#ffe277'; emi.fillRect(round(x) - 9, FL + 1, 18, 1); emi.globalAlpha = 1 } H.hatart?.draw(ctx, q.id, x, q.y + bob, { rot: q.rot, emi }); if (q.st === 'hang') { ctx.fillStyle = '#fff6dc'; for (const k of [-1, 0, 1]) ctx.fillRect(round(x + k * 6), round(q.y + 4 + floor(q.t * 12) % 3), 1, 3) } }
    const L = st.men.filter(p => p.st !== 'gone' && p.st !== 'ton' && p !== st.pip).sort((a, b) => a.base - b.base)
    for (const p of L) if (p.base <= FL) drawMan(ctx, emi, p)
    // Gloop, met zijn eigen rek en krimp
    { const s = st.sq.x, X = round(g.x), Y = round(FL); if (abs(s - 1) > .02) { for (const c of [ctx, emi]) { c.save(); c.imageSmoothingEnabled = false; c.translate(X, g.y); c.scale(1 / Math.sqrt(s), s); c.translate(-X, -g.y) } H.gloopart?.draw(ctx, emi, g); ctx.restore(); emi.restore() } else H.gloopart?.draw(ctx, emi, g); if (st.gy < FL - 6) { ctx.globalAlpha = .3; ctx.fillStyle = '#0c0a24'; ctx.fillRect(X - 13, Y - 1, 26, 2); ctx.globalAlpha = 1 }
      if (st.splat > 0) { const c = st.splatK === 'kool' ? KOOL : TOM; for (let i = 0; i < 7; i++) { ctx.fillStyle = c[i % 3]; const yy = (1 - st.splat / .7) * 8; ctx.fillRect(X - 13 + round(H.hash(i + 3) * 24), round(g.y - 8 - H.hash(i + 9) * 18 + yy), 3 + i % 3, 2 + i % 2) } } }
    if (st.ring < .32) { const k = st.ring / .32; emi.fillStyle = '#d6ffda'; emi.globalAlpha = (1 - k) * .8; for (let i = -7; i <= 7; i++) for (let j = 0; j < 2; j++) { const a = i * .13, r = 12 + k * 60 - j * 10; if (r > 8) emi.fillRect(round(st.ringX - cam + cos(a) * r * st.dir), round(st.gy - 18 + sin(a) * r), 2, 2) } emi.globalAlpha = 1 }
    for (const p of L) if (p.base > FL) drawMan(ctx, emi, p)
    let n = 0; if (st.step === 'chase' || st.step === 'cave') for (const p of st.mob) if (p.torch && n < 4) { H.light(p.x - cam + 9, FL - 28, 92, [1, .56, .24], .5); n++ }
    if (st.step === 'walk') for (const p of props) if (p.kind === 'pie' && st.vs.broken[p.id] === undefined && abs(p.x - cam - 320) < 330) for (let i = 0; i < 4; i++) { const u = (st.t * .8 + i / 4) % 1, x = round(p.x - cam + (H.hash(i + 5 + floor(st.t * .8 + i / 4) * 7) - .5) * 30), y = round(p.y - 6 - H.hash(i + floor(st.t * .8 + i / 4)) * 14), l = u < .15 || u > .45 ? 0 : 1; if (u < .6) { emi.fillStyle = '#fff3b0'; emi.fillRect(x - l, y, l * 2 + 1, 1); emi.fillRect(x, y - l, 1, l * 2 + 1) } }
    for (const q of st.shots) { const c = SP[q.kind], x = round(q.x - cam), y = round(q.y); ctx.save(); ctx.translate(x, y - 4); ctx.rotate(floor(q.rot) * PI / 2); ctx.drawImage(c, -(c.width >> 1), -(c.height >> 1)); ctx.restore() }
    for (const q of st.hats) if (q.st === 'up') H.hatart?.draw(ctx, q.id, q.x - cam, q.y, { rot: q.rot, emi })
    if (!own) V.drawFront?.(ctx, emi, cam, H.t, st.vs)
    for (const q of PT) if (q.l > 0) { const k = q.l / q.d, s = max(1, round(q.p ? q.s * (1.2 - k * .4) : q.s)), x = round(q.x - cam - s / 2), y = round(q.y - s / 2); ctx.fillStyle = q.c; if (q.p) { ctx.globalAlpha = k * .75; if (s > 2) { ctx.fillRect(x + 1, y, s - 2, s); ctx.fillRect(x, y + 1, s, s - 2) } else ctx.fillRect(x, y, s, s); ctx.globalAlpha = 1 } else ctx.fillRect(x, y, s, s) }
    // gevoelens boven de hoofden
    for (const p of st.men) if (p.st !== 'gone' && p.st !== 'ton' && p.emT > 0) { const x = p.x - cam, a = p.em0 - p.emT, up = min(1, a * 9), y = p.y + (p.role === 'pip' ? -48 : p.st === 'faint' ? -14 : p.hat ? -36 : -26) - up * 3 - (p.em === 'note' ? a * 8 : 0); if (x > -20 && x < 660) spot(ctx, emi, SP[p.em], x + (p.em === 'note' ? 9 + sin(a * 6) * 3 : 0), y - (p.name && p.em !== 'note' ? 3 : 0)) }
    for (const p of st.men) if (p.flash > 0) { p.flash -= 1 / 60; const x = round(p.x - cam) + p.h.dir * 8, y = p.y - 16; emi.fillStyle = '#ffffff'; emi.fillRect(x - 12, y - 1, 25, 3); emi.fillRect(x - 1, y - 12, 3, 25); emi.fillRect(x - 5, y - 5, 11, 11); H.light(x, y, 120, [1, 1, 1], 1.4) }
    if (st.blub > 0) spot(ctx, emi, SP.dots, g.x + 22, st.gy - 46, .6)
    if (st.step === 'chase') { const near = st.caveX - st.gx < 300, k = abs(sin(st.t * 6)) * 6; if (near) { const x = round(st.caveX - cam), y = round(FL - 92 + k); for (const c of [ctx, emi]) { c.save(); c.translate(x, y); c.rotate(PI / 2); if (c === emi) c.globalAlpha = .7; c.drawImage(SP.arrow, -20, -15); c.restore() } } else spot(ctx, emi, SP.arrow, clamp(g.x + 118, 60, 560) + k, 232, .7) }
    if (st.t < 1.2) { ctx.fillStyle = '#07030c'; ctx.globalAlpha = 1 - H.ease(st.t / 1.2); ctx.fillRect(0, 0, 640, 360); ctx.globalAlpha = 1; emi.globalCompositeOperation = 'destination-out'; emi.globalAlpha = 1 - H.ease(st.t / 1.2); emi.fillStyle = '#000'; emi.fillRect(0, 0, 640, 360); emi.globalCompositeOperation = 'source-over'; emi.globalAlpha = 1 }
    if (st.iris < 1) { const r = st.iris * 620, cx = round(g.x), cy = FL - 20; ctx.fillStyle = '#07030c'; for (let y = 0; y < 360; y += 2) { const q = r * r - (y - cy) ** 2, w = q > 0 ? round(Math.sqrt(q)) : 0; for (const [a, b] of w ? [[0, cx - w], [cx + w, 640]] : [[0, 640]]) { if (b > a) { ctx.fillRect(a, y, b - a, 2); emi.clearRect(a, y, b - a, 2) } } } }
    // 10-gl.js houdt licht tegen tussen de gangen van de kerker; hier zijn geen gangen, dus lampen op een hoogte zetten waar dat niet geldt
    for (const l of H.lights) if (l.y > 92 && l.x < 486) l.y = l.y < 135 ? 102 : l.y < 202 ? 168 : l.y < 262 ? 236 : 302
  }

  // ---------- toetsen, muis, aanraking
  const key = (e, down) => {
    if (!st) return false; const k = e.key.toLowerCase()
    if (/^(a|arrowleft|q)$/.test(k)) keys.l = +down; else if (/^(d|arrowright)$/.test(k)) keys.r = +down; else if (/^(w|z|arrowup)$/.test(k)) { if (down && !e.repeat) { st.buf = .13; st.jump = true } if (!down) st.jump = false } else if (k === ' ' || k === 's' || k === 'arrowdown') { if (down && !e.repeat && k === ' ') { if (st.step === 'card') { if (st.card > 1) st.card = 9 } else roar() } } else return false
    if (down) ptr.go = false; e.preventDefault?.(); return true
  }
  const wire = () => {
    const stage = document.getElementById('stage'); if (!stage) return
    const on = () => st && H.S?.phase === 'intro', pos = e => { const r = stage.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * 640, (e.clientY - r.top) / r.height * 360] }
    stage.addEventListener('pointerdown', e => { if (!on() || e.button || e.target.closest?.('button,.modal,.i-card.on')) return; const [x, y] = pos(e), g = st.gl; if (e.pointerType === 'touch') el?.classList.add('touch')
      if (abs(x - g.x) < 26 && y > g.y - 62 && y < g.y + 14) return roar()
      if (abs(x - g.x) < 60 && y < g.y - 62 - g.hats.length * 6) { st.buf = .13; st.jump = true; return }
      ptr.on = ptr.go = true; ptr.sx = x; ptr.x = x + st.cam; e.preventDefault() })
    addEventListener('pointermove', e => { if (ptr.on && on()) { ptr.sx = pos(e)[0]; ptr.x = ptr.sx + st.cam } })
    for (const n of ['pointerup', 'pointercancel']) addEventListener(n, () => { if (st) { st.jump = false; if (ptr.on) ptr.x = ptr.sx + st.cam } ptr.on = false })
    addEventListener('blur', () => { keys.l = keys.r = 0; ptr.on = ptr.go = false })
  }
  H.intro = { touch: true /* eigen tikbesturing, dus geen duimknoppen van 95-ui */, init() { bakeAll(); wire() }, start, update, draw, key, skip, get state() { return st } }
})()
