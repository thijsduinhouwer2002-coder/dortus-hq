'use strict'
// H.bossai: de vijf bazen als echte gevechten. Elke aanval: waarschuwing op de vloer (minstens 0,7 s), klap, en daarna staat de baas even open.
// Lok ze op je vallen: een val tijdens een aanval breekt die af, en wie open staat krijgt 60% extra schade en kan door dezelfde val nog eens geraakt worden.
// Gebeurtenissen: bossMove{h,kind,phase,x,y} met phase 'warn' (aankondiging), 'go' en 'end'. Bij 'go' is een kind zonder streepje een klap op x,y
// (elke rune, bom, ijspegelregen apart); '-dash', '-throw', '-shoot', '-horn', '-swap' is alleen het begin. bossOpen{h,d,why:'tired'|'trip'|'bonk'}.
// Voor de heldentekenaar: h.pose = {kind:'throw'|'cast'|'charge'|'tired'|'laugh', t, d} of null; h.open = seconden dat hij nog open staat.
;(() => {
  const C = H.clamp, sgn = Math.sign, abs = Math.abs, rnd = Math.round, flo = Math.floor, PI = Math.PI
  const OPEN_X = .6, FIGHT = 48, GAP = { kingpip: 2.3, archmage: 2.3, frostqueen: 2, baronember: 1.8, hatmaker: 1.4 } // extra schade als hij open staat; na FIGHT seconden geen aanvallen meer; rust tussen aanvallen
  let P = [], R = H.rng(5), api = null // P = alles wat vliegt, ligt of brandt; elk stuk hoort bij een baas (p.h)

  // ---------- hulp ----------
  const G = () => H.S.gloop
  const laneOf = h => h.seg === 'hall' ? 2 : h.lane
  const floorOf = h => h.seg === 'hall' ? 296 : H.LANES[h.lane]
  const reg = l => l < 2 ? [74, 482] : [H.S.lanesOpen > 2 ? 74 : 502, 628]       // waar Gloop op deze vloer kan zijn
  const own = h => h.seg === 'hall' ? [502, 620] : [80, 478]                     // waar de baas zelf mag staan zonder de sim te verwarren
  const same = h => { const g = G(); return !g.ooze && g.lane === laneOf(h) }
  const say = (h, kind, phase, x = h.x, y = floorOf(h)) => H.emit('bossMove', { h, kind, phase, x: rnd(x), y })
  const fx = (k, x, y, o) => H.fx?.burst?.(k, x, y, o)
  const pose = (h, kind, d) => { h.pose = kind ? { kind, t: 0, d } : null }
  function strike(h, lane, x, r, o = {}) { // raakt Gloop als hij daar staat; druipen en onkwetsbaar zijn regelt de sim
    const g = G(); if (g.ooze || g.lane !== lane || abs(g.x - x) > r) return false
    const ok = api.hitGloop({ h, dir: o.dir || sgn(g.x - x) || 1, hats: o.hats ?? 2, stun: o.stun ?? .8, push: o.push ?? 170 }); if (ok && h.ai) h.ai.hits++; return ok
  }
  const add = (h, k, o) => { const p = { k, h, t: 0, ...o }; P.push(p); return p }
  const nearCol = x => H.COLS.reduce((a, b) => abs(b - x) < abs(a - x) ? b : a)

  // ---------- open staan ----------
  function openUp(h, d, why = 'tired') {
    h.open = d; h.ai.openD = d; pose(h, 'tired', d); h.ai.cd = (GAP[h.type] || 2) * (h.enraged ? .7 : 1); h.wind = 0; h.hop = 0
    if (h.type === 'archmage' && h.shield > 0) { h.shield = 0; h.tm2 = d + 8 }
    H.emit('bossOpen', { h, d, why })
  }
  function stop(h, why, d = 2.4) { // aanval afgebroken
    const a = h.ai.act; if (!a) return; h.ai.act = null; land(h); say(h, a.k, 'end'); fx('stars', h.x, h.y - 34); H.shake(3); openUp(h, d, why)
  }
  const land = h => { if (h.ai.up) { h.ai.up = false; h.st.fly = 0; h.y = floorOf(h) } }
  function release(h) { // gezogen hoeden vallen terug op de vloer
    const s = h.ai?.stolen; if (!s?.length) return
    const l = laneOf(h), [a, b] = reg(l); s.forEach((d, i) => { d.lane = l; d.fy = H.LANES[l]; d.y = d.fy - 34; d.x = C(h.x + (i - 1) * 24, a + 4, b - 4); d.vy = -130; d.t = 0 }); h.ai.stolen = []
  }
  const regain = p => { if (p.k === 'crown' && !p.h.hat) p.h.hat = p.id }
  function clear() { for (const p of P) regain(p); P.length = 0; for (const h of H.S?.heroes || []) if (h.ai) { release(h); if (h.ai.act) { h.ai.act = null; land(h) } h.open = 0; pose(h) } }

  // ---------- aanvallen ----------
  // warn = waarschuwing in s, pose, open = zo lang open na afloop, ok(h) = kan nu, aim/go/step(-> true als klaar)
  const dash = (v, o) => ({
    warn: .9, pose: 'charge', open: 1.7, dash: true, ...o,
    ok: h => same(h) && abs(G().x - h.x) > 30 && abs(G().x - h.x) < 330,
    aim(h, a) { const [l, r] = own(h), d = sgn(G().x - h.x) || 1; h.dir = a.dir = d; a.x0 = h.x; a.x1 = C(G().x + d * 44, l, r); a.lane = laneOf(h) },
    step(h, a, dt) {
      const d = v * dt; h.walk += d * .6; h.dir = a.dir; h.x += a.dir * d; if ((a.x1 - h.x) * a.dir <= 0) { h.x = a.x1; return true }
      strike(h, a.lane, h.x + a.dir * 6, 20, { dir: a.dir, push: 210 })
      if ((a.puff = (a.puff || 0) + dt) > .09) { a.puff = 0; fx(o.puff || 'dust', h.x - a.dir * 14, h.y, { n: 2, w: 6, h: 30 }) }
    }
  })
  const A = {
    // Koning Pip
    charge: dash(205, {}),
    crown: {
      warn: .85, pose: 'throw', open: 1.6, ok: h => same(h) && abs(G().x - h.x) < 250,
      aim(h, a) { const g = G(); h.dir = a.dir = sgn(g.x - h.x) || 1; a.lane = laneOf(h); const [l, r] = reg(a.lane); a.x0 = h.x; a.x1 = C(h.x + a.dir * C(abs(g.x - h.x) + 46, 110, 250), l - 6, r) },
      go(h, a) { const s = Math.max(20, abs(a.x1 - h.x)); add(h, 'crown', { x: h.x, y: h.y - 14, lane: a.lane, dir: a.dir, v: Math.sqrt(2 * 210 * s) * a.dir, id: h.hat || h.wears || 'h_kingpip' }); h.hat = null },
      step: (h, a) => a.t > 5 || !P.some(p => p.k === 'crown' && p.h === h)
    },
    call: {
      warn: .8, pose: 'laugh', open: 1.2, ok: h => h.ai.calls < 2 && h.seg === 'lane' && h.x < 400 && !H.S.heroes.some(o => o.summoned && api.alive(o)),
      go(h) {
        h.ai.calls++
        for (let i = 0; i < 2; i++) { const e = api.entry('peasant', R); e.hat = 'h_peasant'; e.name = H.T('Lakei', 'Servant'); const o = api.spawn(e, C(h.x + 24 + i * 20, 78, 480), 'lane', h.lane); o.summoned = true; o.lord = h; fx('build', o.x, o.y) }
        H.emit('bossTrick', { h, kind: 'summon' })
      }, step: (h, a) => a.t > .35
    },
    // Aartsmagiër
    blink: {
      warn: .95, pose: 'cast', open: 1.7, ok: h => { const g = G(); return !g.ooze && h.seg === 'lane' && g.x < 484 && g.lane < H.S.lanesOpen && (g.lane !== h.lane || abs(g.x - h.x) > 80) },
      aim(h, a) { // hij landt altijd netjes op een vak, een vak naast Gloop: daar kan dus een val staan
        const g = G(), c = H.COLS.filter(c => abs(c - g.x) > 42), left = c.filter(c => c < g.x); a.x1 = (left.length ? left : c).reduce((p, q) => abs(q - g.x) < abs(p - g.x) ? q : p); a.lane = g.lane; a.y1 = H.LANES[g.lane]
      },
      go(h, a) { h.x = a.x1; h.lane = a.lane; h.y = a.y1; h.last = h.skip = -1; h.dir = sgn(G().x - h.x) || 1; H.emit('bossTrick', { h, kind: 'blink' }); H.emit('heroBlink', { h }); strike(h, a.lane, h.x, 34) },
      step: (h, a) => a.t > .15
    },
    runes: {
      warn: .7, pose: 'cast', open: 1.8, ok: h => !G().ooze,
      go(h, a) { a.n = 0 }, step(h, a) {
        const max = h.type === 'hatmaker' ? 5 : 4
        if (a.n < max && a.t >= a.n * .5) { const g = G(), l = g.ooze ? g.ooze.lane : g.lane, [x0, x1] = reg(l); add(h, 'rune', { x: rnd(C(g.x + (a.n % 2 ? sgn(g.vx) * 26 : 0), x0 + 8, x1 - 8)), lane: l, w: 1 }); a.n++ }
        return a.n >= max && a.t > max * .5 + .4
      }
    },
    books: {
      warn: .9, pose: 'cast', open: 2, ok: () => true,
      go(h) { for (let i = 0; i < 3; i++) add(h, 'book', { x: h.x + (i - 1) * 20, y: h.y - 46 - (i % 2) * 8, vx: (i - 1) * 40, vy: -20, n: i, d: 4.2 + i * .5 }) }, step: (h, a) => a.t > .5
    },
    // IJskoningin
    icicles: {
      warn: .7, pose: 'cast', open: 1.7, ok: h => !G().ooze,
      go(h, a) { a.n = 0 }, step(h, a) {
        if (a.n < 3 && a.t >= a.n * .75) {
          const g = G(), l = g.ooze ? g.ooze.lane : g.lane, [x0, x1] = reg(l), xs = [C(g.x + sgn(g.vx) * 10, x0 + 8, x1 - 8)], off = R() * 20
          for (const s of [-1, 1]) for (let i = 1; i < 3; i++) { const x = xs[0] + s * (i * 68 - 8 + off); if (x > x0 + 6 && x < x1 - 6) xs.push(x) } // tussen de pegels past Gloop precies
          xs.forEach((x, i) => add(h, 'icicle', { x: rnd(x), lane: l, w: .95, first: !i })); a.n++
        }
        return a.n >= 3 && a.t > 2.2
      }
    },
    glacier: {
      warn: 1, pose: 'cast', open: 0, ok: h => same(h) && !P.some(p => p.k === 'ice'),
      aim(h, a) { a.lane = laneOf(h); [a.l, a.r] = reg(a.lane) },
      go(h, a) { add(h, 'ice', { x: h.x, lane: a.lane, l: a.l - 6, r: a.r + 4, d: 6.5, v: 0 }); h.ai.next = 'skate'; h.ai.cd = .5 }, step: (h, a) => a.t > .5
    },
    skate: dash(250, { warn: .85, open: 1.9, puff: 'ice' }),
    // Baron Ember
    wave: {
      warn: .9, pose: 'cast', open: 1.7, ok: h => same(h) && abs(G().x - h.x) < 380,
      aim(h, a) { a.lane = laneOf(h); [a.l, a.r] = reg(a.lane); h.dir = a.dir = sgn(G().x - h.x) || 1; a.both = !!h.enraged },
      go(h, a) { for (const d of a.both ? [a.dir, -a.dir] : [a.dir]) add(h, 'wave', { x: h.x + d * 12, lane: a.lane, dir: d, l: a.l, r: a.r }) }, step: (h, a) => a.t > .7
    },
    coins: {
      warn: .7, pose: 'throw', open: 1.7, ok: () => !G().ooze, // op een andere vloer vallen ze uit het plafond
      go(h, a) { a.n = 0; a.lane = G().ooze?.lane ?? G().lane; h.dir = sgn(G().x - h.x) || 1 }, step(h, a) {
        const max = h.enraged ? 6 : 4, [l, r] = reg(a.lane)
        if (a.n < max && a.t >= a.n * .22) { const x = C(G().x + [0, -58, 58, -112, 24, 100][a.n], l + 6, r - 6); const far = a.lane !== laneOf(h), x0 = far ? x : h.x + h.dir * 10, y0 = far ? H.LANES[a.lane] - 46 : h.y - 32; add(h, 'bomb', { x0, y0, x1: rnd(x), x: x0, y: y0, lane: a.lane, w: 1.05 }); a.n++ }
        return a.n >= max && a.t > max * .22 + .3
      }
    },
    burn: dash(225, { puff: 'fire' }),
    // Hoedenmaker
    suck: {
      warn: .95, pose: 'cast', open: 2.1, ok: h => same(h) && abs(G().x - h.x) < 200 && abs(G().x - h.x) > 26 && G().hats.length > 0,
      aim(h, a) { a.lane = laneOf(h); a.dir = h.dir = sgn(G().x - h.x) || 1; a.x1 = h.x + a.dir * 190; a.pull = .35 },
      step(h, a, dt) {
        const g = G(), dx = (g.x - h.x) * a.dir
        if (!g.ooze && g.lane === a.lane && dx > 0 && dx < 190) {
          const [l, r] = reg(a.lane); if (g.stun <= 0) g.x = C(g.x - a.dir * 74 * dt, l, r)
          if (dx < 130 && g.inv <= 0 && a.t > a.pull && g.hats.length && h.ai.stolen.length < 4) { a.pull = a.t + .45; const d = { id: g.hats.pop(), x: g.x, y: g.y - 30, fy: 999, lane: -9, vy: 0, t: 0, lost: true }; H.S.drops.push(d); h.ai.stolen.push(d); say(h, 'suck-hat', 'go', g.x, g.y - 24) }
          if (dx < 22) strike(h, a.lane, h.x, 24, { dir: a.dir, push: 240 })
        }
        return a.t > 1.9
      }
    },
    stomp: {
      warn: .7, pose: 'charge', open: 2.7, ok: h => !G().ooze,
      go(h, a) { h.ai.up = true; a.y0 = h.y; a.x = h.x; a.lane = laneOf(h); a.lock = false; a.sh = 0 },
      step(h, a, dt) { // omhoog, schaduw volgt Gloop, zet vast, valt
        const g = G(), t = a.t; h.st.burn = 0; h.st.fly = .3; h.flyD = .3
        if (t < 1.1) { h.y = a.y0 - C(t / .25, 0, 1) ** 2 * 420; const l = g.ooze ? g.ooze.lane : g.lane; if (a.lane !== l) { a.lane = l; a.x = g.x } const [l0, r0] = reg(l); a.x = C(a.x + C(g.x - a.x, -190 * dt, 190 * dt), l0 + 12, r0 - 16) }
        else if (!a.lock) { a.lock = true; if (a.x < 484) { const c = nearCol(a.x); if (abs(c - a.x) < 22) a.x = c; a.x = C(a.x, 82, 476) } else a.x = C(a.x, 506, 612) }
        a.sh = C(t / 1.95, 0, 1)
        if (t < 1.95) return false
        h.x = a.x; if (a.x > 490) { h.seg = 'hall'; h.state = 'hall' } else { h.seg = 'lane'; h.state = 'lane'; h.lane = a.lane } land(h); h.last = h.skip = -1
        add(h, 'hat', { x: h.x, lane: a.lane, d: 2.7 }); say(h, 'stomp', 'go'); fx('land', h.x - 30, h.y); fx('land', h.x + 30, h.y); H.shake(8)
        strike(h, a.lane, h.x, 50, { hats: 4, stun: 1, push: 230 }); return true
      }
    },
    taunt: { warn: .8, pose: 'laugh', open: 0, ok: () => true, step: () => true }
  }
  // vaste volgordes: een speler kan ze leren. Kan een aanval nu niet, dan de volgende.
  const PLAN = {
    kingpip: () => ['charge', 'crown', 'call', 'charge', 'crown'],
    archmage: () => ['runes', 'blink', 'books', 'blink'],
    frostqueen: () => ['icicles', 'glacier', 'icicles', 'skate'],
    baronember: h => h.enraged ? ['burn', 'wave', 'coins', 'burn'] : ['wave', 'coins'],
    hatmaker: h => [['crown', 'runes', 'charge'], ['icicles', 'wave', 'suck', 'coins'], ['stomp', 'suck', 'stomp', 'books']][h.ai.stage]
  }
  const HAT = { crown: 'kingpip', charge: 'kingpip', runes: 'archmage', books: 'archmage', icicles: 'frostqueen', wave: 'baronember', coins: 'baronember', suck: 'hatmaker', stomp: 'hatmaker' }

  const SAY = { crown: 'crown-throw', runes: 'runes-shoot', books: 'books-shoot', icicles: 'icicles-shoot', coins: 'coins-throw', skate: 'skate-dash', burn: 'burn-dash', suck: 'suck-horn', stomp: 'stomp-swap', taunt: 'taunt-horn' }
  function begin(h, k) {
    const D = A[k]
    if (h.type === 'hatmaker' && HAT[k] && h.hat !== 'h_' + HAT[k]) { h.wears = h.hat = 'h_' + HAT[k]; H.emit('bossTrick', { h, kind: 'hat', hat: h.hat }) }
    const a = h.ai.act = { k, D, ph: 'warn', t: 0, w: D.warn }; h.wind = 0; h.hop = 0; const g = G(); if (abs(g.x - h.x) > 4) h.dir = sgn(g.x - h.x)
    D.aim?.(h, a); h.face = h.dir; pose(h, D.pose, D.warn + .6); say(h, k, 'warn', a.x1 ?? h.x, a.y1 ?? floorOf(h))
  }
  function run(h, a, dt) {
    const D = a.D; a.t += dt; if (!h.ai.up) h.y = floorOf(h)
    if (a.ph === 'warn') { if (a.t >= a.w) { a.ph = 'go'; a.t = 0; say(h, SAY[a.k] || a.k, 'go'); D.go?.(h, a) } return }
    if (D.step(h, a, dt)) { h.ai.act = null; if (!h.ai.up) h.y = floorOf(h); say(h, a.k, 'end'); if (D.open) openUp(h, D.open * (h.enraged ? .8 : 1)); else { pose(h); h.dir = 1; if (!h.ai.next) h.ai.cd = Math.min(h.ai.cd, .4) } }
  }
  function choose(h) {
    const ai = h.ai, g = G()
    if (h.type === 'baronember' && h.enraged && !ai.raged) { ai.raged = true; ai.i = 0; return begin(h, 'taunt') }
    if (h.type === 'hatmaker') { const s = h.hp > h.maxHp * .66 ? 0 : h.hp > h.maxHp * .33 ? 1 : 2; if (s > ai.stage) { ai.stage = s; ai.i = 0; H.emit('bossTrick', { h, kind: 'phase', n: s + 1 }); return begin(h, 'taunt') } }
    if (g.stun > 0 || g.inv > .5) return // eerlijk: niet natrappen
    if (ai.next) { const k = ai.next; ai.next = null; if (A[k].ok(h)) return begin(h, k) }
    const L = PLAN[h.type]?.(h) || []; for (let n = 0; n < L.length; n++) { const k = L[(ai.i + n) % L.length]; if (A[k].ok(h)) { ai.i = (ai.i + n + 1) % L.length; return begin(h, k) } }
    ai.cd = .4; if (h.type === 'kingpip' && ai.age - (ai.joke || 0) > 6) { ai.joke = ai.age; begin(h, 'taunt') } // Gloop is weg: Pip lacht hem uit
  }

  // ---------- alles wat los rondvliegt ----------
  const M = {
    crown(p, dt) {
      p.v -= p.dir * 210 * dt; p.x += p.v * dt; const back = p.v * p.dir < 0; if (back !== !!p.back) p.back = true; p.y = H.LANES[p.lane] - 14
      strike(p.h, p.lane, p.x, 17, { dir: sgn(p.v) || 1 })
      if (p.t > 4 || back && ((p.x - p.h.x) * p.dir <= 4 || laneOf(p.h) !== p.lane)) { regain(p); fx('stars', p.h.x, p.h.y - 36, { n: 3 }); return true }
    },
    rune(p) {
      if (!p.hot && p.t >= p.w) { p.hot = true; const y = H.LANES[p.lane]; say(p.h, 'runes', 'go', p.x, y); }
      if (p.hot && p.t < p.w + .12) strike(p.h, p.lane, p.x, 22)
      return p.t > p.w + .4
    },
    book(p, dt) {
      const g = G(), tx = g.x - p.x, ty = g.y - 14 + Math.sin(p.t * 4 + p.n * 2) * 9 - p.y, d = Math.hypot(tx, ty) || 1, v = 48, s = p.t < .5 ? 0 : 1, k = Math.min(1, dt * 2.6)
      p.vx += ((s ? tx / d * v : 0) - p.vx) * k; p.vy += ((s ? ty / d * v : -14) - p.vy) * k; p.x += p.vx * dt; p.y += p.vy * dt
      if (s && !g.ooze && abs(g.x - p.x) < 15 && abs(g.y - 12 - p.y) < 15 && g.inv <= 0) { say(p.h, 'books', 'go', p.x, p.y); strike(p.h, g.lane, p.x, 30, { hats: 1 }); fx('portal', p.x, p.y + 10); return true }
      if (p.t > p.d) { fx('smoke', p.x, p.y, { n: 3 }); return true }
    },
    icicle(p) {
      const y = H.LANES[p.lane]; p.fall = C((p.t - p.w) / .15, 0, 1)
      if (p.fall >= 1 && !p.hot) { p.hot = true; if (p.first) say(p.h, 'icicles', 'go', p.x, y); else fx('ice', p.x, y, { n: 5 }); strike(p.h, p.lane, p.x, 17); bonk(p.h, p.lane, p.x, 13) }
      return p.hot
    },
    ice(p, dt) { // Gloop glijdt door: zijn eigen snelheid loopt traag achter zijn wil aan
      const g = G(), on = !g.ooze && g.lane === p.lane && g.x > p.l && g.x < p.r && p.t < p.d
      if (!on || g.stun > 0) p.v = g.vx; else { p.v += (g.vx * 1.15 - p.v) * Math.min(1, dt * 1.9); const [l, r] = reg(p.lane); g.x = C(g.x + (p.v - g.vx) * dt, l, r) }
      return p.t > p.d + .4
    },
    wave(p, dt) {
      p.x += p.dir * 168 * dt; strike(p.h, p.lane, p.x, 17, { dir: p.dir }); if ((p.f = (p.f || 0) + dt) > .12) { p.f = 0; fx('fire', p.x - p.dir * 8, H.LANES[p.lane], { n: 2, w: 5, h: 34 }) }
      return p.x < p.l || p.x > p.r
    },
    bomb(p) {
      const y = H.LANES[p.lane], u = C(p.t / .5, 0, 1); p.x = H.lerp(p.x0, p.x1, u); p.y = H.lerp(p.y0, y, u) - Math.sin(u * PI) * 14; if (u >= 1) p.y = y - abs(Math.sin((p.t - .5) * 9)) * 7 * Math.max(0, 1 - (p.t - .5) * 2)
      if (p.t < .5 + p.w) return false
      say(p.h, 'coins', 'go', p.x, y); strike(p.h, p.lane, p.x, 30); bonk(p.h, p.lane, p.x, 24); api.gold(p.x, y - 8, 2); return true
    },
    hat: p => p.t > p.d
  }
  function bonk(h, lane, x, r) { // eigen ijspegel of bom op het hoofd: dat is jouw schuld, goed gedaan
    if (!api.alive(h) || h.open > 0 || h.ai.up || laneOf(h) !== lane || abs(h.x - x) > r) return
    fx('hit', h.x, h.y - 34, { big: 1 }); if (h.ai.act) stop(h, 'bonk', 2.6); else openUp(h, 2.6, 'bonk')
  }

  // ---------- elke stap ----------
  function step(h, dt, a) {
    api = a; const S = api.S, st = h.st; if (S.phase !== 'night') return false
    const ai = h.ai ||= { age: 0, cd: 1, i: 0, act: null, calls: 0, stage: 0, stolen: [], hits: 0, up: false, next: null }
    ai.age += dt; if (h.pose && (h.pose.t += dt) > h.pose.d && !ai.act && !(h.open > 0)) h.pose = null
    // eigen trucs van de sim die nu een aanval met waarschuwing zijn
    if (h.type === 'kingpip') h.trick = 0; if (h.type === 'archmage') h.tm = 99; if (h.type === 'hatmaker') { h.stage = 9; h.phase = false }
    for (let i = 0; i < P.length; i++) { const p = P[i]; if (p.h !== h) continue; p.t += dt; if (M[p.k](p, dt)) p.gone = true; if (S.phase !== 'night') return true }
    if (P.some(p => p.gone)) P = P.filter(p => !p.gone)
    ai.stolen.forEach((d, i) => { const q = H.t * 3 + i * PI * 2 / Math.max(1, ai.stolen.length), k = Math.min(1, dt * 7); d.t = d.vy = 0; d.x += (h.x + Math.cos(q) * 22 - d.x) * k; d.y += ((ai.up ? floorOf(h) : h.y) - 40 + Math.sin(q) * 5 - d.y) * k })
    if (h.type === 'kingpip') for (const o of S.heroes) if (o.lord === h && api.alive(o) && o.seg === 'lane' && !o.loot && o.x > h.x + 52 && h.seg === 'lane') o.wait = Math.max(o.wait, .1)
    if (ai.age > 68) st.glue = st.freeze = st.stun = 0 // de nacht mag nooit vastlopen
    const lane = h.seg === 'lane' || h.seg === 'hall' && h.state !== 'steal'
    const held = !ai.up && (st.stun > 0 || st.freeze > 0 || st.glue > 0)

    if (h.open > 0) { h.open = Math.max(0, h.open - dt); h.hop = 0; h.y = floorOf(h); h.last = h.skip = -1; if (!h.open) { pose(h); h.dir = h.loot ? -1 : 1 } return true }
    if (ai.act) {
      const D = ai.act.D
      if (held) { stop(h, 'trip', ai.act.trip === 'spikes' ? 3 : 2.4); return true }
      if (ai.act.trip && D.dash) { stop(h, 'trip', ai.act.trip === 'spikes' ? 3 : 2.4); return true }
      run(h, ai.act, dt); return true
    }
    if (h.loot || !lane) { if (h.wind > 0) h.wind = 0 } else {
      api.fight(h, dt)
      if (!held && !(h.wind > 0) && !(st.fly > 0) && !(h.hop > 0)) { ai.cd -= dt; if (ai.cd <= 0 && ai.age < FIGHT) { choose(h); if (ai.act) return true } }
    }
    // na het gevecht krijgt hij haast; achter zijn lakeien loopt Pip juist rustig
    const k = ai.age > FIGHT ? (ai.age - FIGHT) * .13 : 0
    if (k > 0 && !(h.wind > 0)) { api.walk(h, dt * Math.min(5, k)); if (h.gone || S.phase !== 'night') return true }
    if (h.type === 'kingpip' && k <= 0 && h.seg === 'lane' && S.heroes.some(o => o.lord === h && api.alive(o) && o.x > h.x)) { api.walk(h, dt * .6); return true }
    return false
  }

  // ---------- beelden, een keer gebakken ----------
  const B = {}, Z = new Map()
  const bake = (w, h, n, f) => { const g = H.mk(w * n, h); for (let k = 0; k < n; k++) for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const c = f(x, y, k); if (c) { g.fillStyle = c; g.fillRect(k * w + x, y, 1, 1) } } return { c: g.canvas, w, h, n } }
  const map = (rows, pal) => bake(rows[0][0].length, rows[0].length, rows.length, (x, y, k) => pal[rows[k][y][x]])
  const DOT = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5]
  const COL = { red: ['#ffd9c0', '#ff6a4a', '#b8243c'], violet: ['#fff0ff', '#d08aff', '#7a3fe0'], ice: ['#ffffff', '#8fe6ff', '#3a86e0'], fire: ['#fff3b0', '#ffa63a', '#d8402a'], gold: ['#fffbd0', '#ffd24a', '#c8762a'], teal: ['#eafff0', '#5fe8c0', '#1f8f8a'] }
  function zone(col, rx) { // plek op de vloer: rand, vulling en een zuil licht erboven
    const key = col + rx; let z = Z.get(key); if (z) return z
    const [a, b, c] = COL[col], w = rx * 2 + 1, ry = 4
    const e = (x, y) => ((x - rx) / rx) ** 2 + ((y - ry) / ry) ** 2
    z = { rx, hot: bake(w, 9, 1, (x, y) => { const q = e(x, y); return q > 1 ? null : q > .55 ? b : a }), ring: bake(w, 9, 1, (x, y) => { const q = e(x, y); return q > 1.06 ? null : q > .66 ? b : q > .5 ? c : null }), fill: bake(w, 9, 1, (x, y) => { const q = e(x, y); return q > 1 ? null : q > .8 ? b : (x + y) % 3 ? c : b }),
      col: bake(w, 46, 1, (x, y) => { const q = (y / 46) ** 1.6 * (.35 + .65 * abs(x - rx) / rx); return (DOT[(y & 3) * 4 + (x & 3)] + .5) / 16 < q * .8 ? abs(x - rx) > rx - 2 ? b : c : null }) }
    Z.set(key, z); return z
  }
  function bakeAll() {
    if (B.arrow) return
    for (const k in COL) B['ar_' + k] = bake(9, 7, 1, (x, y) => { const q = x - (3 - abs(y - 3)) ; return q >= 0 && q < 4 && x < 9 ? COL[k][q < 1 ? 2 : q < 3 ? 1 : 0] : null }); B.arrow = 1
    const bk = { o: '#2a1238', p: '#8a4ad8', P: '#5a2a9c', h: '#c48aff', w: '#fff6dc', s: '#d8c0a0', r: '#ff5a6a', y: '#ffe45a', d: '#6a4a68' }
    B.book = map([
      ['oo...............oo', 'ohoo...........oopo', 'ohwwoo.......oowwpo', '.ohwwwoo...oowwwpo.', '.ohwwwwwo.owwwwwpo.', '..ohwyywsoswyywpo..', '..ohwyowsoswoywpo..', '...ohwwwwowwwwpo...', '...oPwowowowowPo...', '....oPrrrrrrrPo....', '.....oPwowowPo.....', '......oPPPPPo......', '.......ooooo.......'],
      ['...................', '...................', 'oooo...........oooo', 'ohwwooo.....ooowwpo', 'ohwwwwwoo.oowwwwwpo', '.ohwwyywsoswyywwpo.', '.ohwwyowsoswoywwpo.', '..ohwwwwwowwwwwpo..', '..oPwowowowowowPo..', '...oPPrrrrrrrPPo...', '....ooPwowowPoo....', '......ooPPPoo......', '........ooo........'],
      ['...................', '...................', '...................', '......ooo.ooo......', '...ooowwwowwwooo...', '.oohwwyywsoywywwpo.', 'ohhwwwyowsoowywwppo', 'ohwwwwwwwowwwwwwwpo', 'ohwwowowowowowowwpo', 'oPPoorrrrrrrrrooPPo', 'oPo..owowowowo..oPo', 'oo....ooooooo....oo', '...................']], bk)
    B.book.seq = [0, 1, 2, 1]
    B.icicle = bake(15, 30, 2, (x, y, f) => { const w = 6.4 * Math.pow(1 - y / 30, .75), d = x - 7 - (y > 16 ? .5 : 0), q = abs(d); if (q > w + .9) return null; if (q > w) return '#2c5aa8'; if (f && abs(d - Math.sin(y * .9) * 2) < .6) return '#2c5aa8'; return d < -w * .35 ? '#ffffff' : d < w * .2 ? '#c4f2ff' : d < w * .6 ? '#7cc8f4' : '#4a90dc' })
    B.stub = bake(23, 6, 1, (x, y) => { const h = [2, 4, 3, 5, 4, 6, 4, 5, 3, 4, 2][flo(x / 2.1)] || 1; return y < h ? y === h - 1 ? '#4a90dc' : y ? '#a8e6ff' : '#ffffff' : null })
    B.floor = bake(64, 8, 1, (x, y) => { if (y === 0) return H.hash(x) > .35 ? '#ffffff' : '#d8f8ff'; if (y === 1) return '#c0f0ff'; if (y === 2) return (x * 7 + 3) % 17 < 4 ? '#ffffff' : '#86d4f8'; const d = 3 + flo(H.hash(flo(x / 3) + 9) * 5); return y < d ? y === d - 1 ? '#3c7cd0' : '#66b4ec' : null })
    B.glint = map([['..w..', '..w..', 'wwwww', '..w..', '..w..'], ['.....', '..w..', '.www.', '..w..', '.....']], { w: '#ffffff' })
    B.pillar = bake(49, 48, 6, (x, y, f) => { // rune ontploft: gekartelde zuil die van binnen uit oplost
      const q = 1 - y / 47, w = ([13, 21, 20, 17, 14, 10][f]) * (1 - q * q * [.75, .45, .3, .25, .2, .15][f]) + (H.hash(flo(y / 4) * 7 + f * 31) - .5) * 7, d = abs(x - 24) / Math.max(1, w); if (d > 1 || q > [.7, 1, 1, 1, 1, 1][f]) return null
      if ((DOT[(y & 3) * 4 + (x & 3)] + .5) / 16 < [0, 0, .12, .4, .66, .86][f] * (1.25 - d * .5)) return null
      return d > .82 ? '#4a1f9c' : d > .56 ? '#8a45e8' : d > .3 ? '#c78aff' : f < 3 ? '#fbeaff' : '#e0b4ff'
    })
    B.wave = bake(46, 44, 5, (x, y, f) => { // brekende golf van vuur, kop rechts
      const a = f / 5 * PI * 2, h = 43 - y, lick = Math.max(0, Math.sin(x * .55 - a)) * 5 + Math.max(0, Math.sin(x * .9 + a * 2)) * 3, back = x < 31 ? 5 + 25 * (x / 31) ** 1.5 + lick : 0
      const lip = Math.hypot(x - 29, (y - 15 + Math.sin(a)) * 1.05), hole = Math.hypot(x - 38, y - 26), foot = x >= 31 && h < 6 - (x - 31) * .35 + Math.sin(x - a) * 1.2
      if (!(h < back || lip < 14 || foot) || hole < 10.5 && !foot) return null
      const e = Math.min(hole - 10.5, foot ? 9 : 99), q = h < back ? h / back : lip / 14
      if (e < 1.6) return '#fff6c8'; if (e < 4) return '#ffd658'; if (q > .93) return '#d8402a'
      const v = (q + Math.sin(x * .35 + y * .22 - a) * .16) ; return v > .74 ? '#ff7a2a' : v > .5 ? '#ff9a34' : v > .26 ? '#ffc04a' : '#ffe07a'
    })
    B.coin = bake(15, 15, 6, (x, y, f) => { const wv = abs(Math.cos(f / 6 * PI)), hw = Math.max(1.6, 6 * wv), dx = (x - 7) / hw, dy = (y - 7) / 6, d = dx * dx + dy * dy; if (d > 1.3) return null; if (d > 1) return '#5a2030'; if (d > .62) return dx + dy < 0 ? '#fff2a8' : '#c87a2a'; if (wv > .6 && (y === 6 && (abs(x - 5) < 1 || abs(x - 9) < 1) || y === 9 && abs(x - 7) < 3)) return '#7a2a2a'; return dx + dy < -.2 ? '#ffe070' : '#f2b83c' })
    B.hat = bake(108, 74, 1, (x, y) => { // de reuzenhoed
      const cx = x - 54, T = ['#0d3038', '#175058', '#23787a', '#37a59a', '#7fe0c4', '#d8ffe8'], tone = (u, k) => { const v = 2.9 - u * 1.9 + k + (DOT[(y & 3) * 4 + (x & 3)] / 16 - .5) * .7; return T[C(rnd(v), 1, 5)] }
      const by = 62, e = (cx / 53) ** 2 + ((y - by) / 10) ** 2, w = 27 + (54 - y) * .13 + Math.sin(y * .16) * 1.5, lean = (54 - y) * .06, u = (cx - lean) / w, top = ((cx - lean) / w) ** 2 + ((y - 8) / 6) ** 2
      const crown = y >= 8 && y < 60 && abs(u) <= 1 || top <= 1
      if (crown) {
        if (abs(u) > .965 && y > 8 || top > .86 && y < 8) return T[0]
        if (y < 14 && top <= 1) return top < .6 ? '#0f3c44' : tone(u, .9)
        if (y >= 44 && y < 58) { const bx = cx + 14; if (abs(bx) < 7 && y > 45 && y < 57) return abs(bx) > 4 || y < 48 || y > 54 ? bx + y - 51 < 0 ? '#fff0a0' : '#d8902c' : '#7a1c34'; return y === 44 || y === 57 ? '#5a1430' : u < -.45 ? '#ff8a7a' : u < .25 ? '#d8405a' : '#9a2448' }
        const px = cx - 12, py = y - 28; if (abs(px) < 8 && abs(py) < 7) { if (abs(px) === 7 || abs(py) === 6) return (x + y) & 2 ? '#fff0c8' : '#8a4a2a'; return px + py < 0 ? '#f0b04a' : '#c87a34' }
        return tone(u, y < 22 ? .4 : 0)
      }
      if (e > 1) return null; if (e > .9) return T[0]
      return y < by - 1 ? tone(cx / 53, .8) : tone(cx / 53, -.6)
    })
    for (const [c, r] of [['violet', 22], ['red', 14], ['fire', 26], ['violet', 34], ['red', 50], ['red', 22]]) zone(c, r)
  }

  // ---------- tekenen ----------
  const spr = (c, s, k, x, y, flip) => { x = rnd(x); y = rnd(y); if (!flip) return c.drawImage(s.c, k * s.w, 0, s.w, s.h, x, y, s.w, s.h); c.save(); c.translate(x + s.w, y); c.scale(-1, 1); c.drawImage(s.c, k * s.w, 0, s.w, s.h, 0, 0, s.w, s.h); c.restore() }
  const both = (ctx, emi, s, k, x, y, al, flip) => { spr(ctx, s, k, x, y, flip); emi.globalAlpha = al; spr(emi, s, k, x, y, flip); emi.globalAlpha = 1 }
  function mark(ctx, emi, col, rx, x, y, k) { // oplopende waarschuwing: vulling groeit van midden naar rand, knippert vlak voor de klap
    const z = zone(col, rx), late = k > .78, X = rnd(x) - rx, Y = y - 4; k = C(k, 0, 1)
    ctx.globalAlpha = .55; ctx.fillStyle = '#12081e'; ctx.fillRect(X, y - 2, rx * 2 + 1, 5); ctx.globalAlpha = 1
    const fl = late && flo(H.t * 16) % 2; emi.globalAlpha = .12 + .3 * k; emi.drawImage(z.col.c, X, y - 46); emi.globalAlpha = .85
    const w = Math.max(1, rnd(rx * k)); emi.drawImage((fl ? z.hot : z.fill).c, rx - w, 0, w * 2 + 1, 9, rnd(x) - w, Y, w * 2 + 1, 9); emi.drawImage(z.ring.c, X, Y); emi.globalAlpha = 1
  }
  function path(ctx, emi, col, x0, x1, y, k) { // pijlen over de vloer, lopen vol in de richting van de aanval
    const d = sgn(x1 - x0) || 1, n = flo(abs(x1 - x0) / 14), s = B['ar_' + col], on = k * n; x0 = rnd(x0); x1 = rnd(x1)
    ctx.globalAlpha = .55; ctx.fillStyle = '#12081e'; ctx.fillRect(Math.min(x0, x1), y - 4, abs(x1 - x0), 9); ctx.globalAlpha = 1
    emi.fillStyle = COL[col][1]; emi.globalAlpha = .7; emi.fillRect(Math.min(x0, x1), y + 4, abs(x1 - x0), 1); emi.fillRect(Math.min(x0, x1), y - 5, abs(x1 - x0), 1); emi.fillRect(x1 - (d > 0 ? 2 : 0), y - 12, 2, 16)
    for (let i = 0; i < n; i++) { emi.globalAlpha = i < on ? (k > .78 && flo(H.t * 16) % 2 ? .6 : 1) : .22; spr(emi, s, 0, x0 + d * (i * 14 + 7) - 4, y - 3, d < 0) } emi.globalAlpha = 1
  }
  const DA = { // tekening per aanval zolang die loopt
    charge: (c, e, h, a) => path(c, e, 'red', a.x0, a.x1, floorOf(h), a.ph === 'warn' ? a.t / a.w : 1),
    crown(c, e, h, a) { if (a.ph === 'warn') { path(c, e, 'gold', a.x0, a.x1, floorOf(h), a.t / a.w) } },
    call(c, e, h, a) { if (a.ph === 'warn') for (const q of [24, 44]) mark(c, e, 'gold', 11, C(h.x + q, 78, 480), floorOf(h), a.t / a.w) },
    blink(c, e, h, a) { if (a.ph !== 'warn') return; const k = a.t / a.w; mark(c, e, 'violet', 34, a.x1, a.y1, k); H.light(a.x1, a.y1 - 16, 54, [.7, .4, 1], .4 + k * .6); e.fillStyle = '#d08aff'; for (let i = 0; i < 9; i++) { const u = (H.t * 1.6 + i / 9) % 1; e.globalAlpha = 1 - u; e.fillRect(rnd(H.lerp(h.x, a.x1, u)), rnd(H.lerp(h.y - 20, a.y1 - 16, u) - Math.sin(u * PI) * 14), 2, 2) } e.globalAlpha = 1 },
    runes: (c, e, h, a) => sigil(e, h, a, 'violet'), books: (c, e, h, a) => sigil(e, h, a, 'violet'), icicles: (c, e, h, a) => sigil(e, h, a, 'ice'),
    glacier(c, e, h, a) { if (a.ph !== 'warn') return; const k = a.t / a.w, y = floorOf(h); sigil(e, h, a, 'ice'); path(c, e, 'ice', h.x, H.lerp(h.x, a.r, 1), y, k); path(c, e, 'ice', h.x, a.l, y, k) },
    wave(c, e, h, a) { if (a.ph !== 'warn') return; const y = floorOf(h), k = a.t / a.w; path(c, e, 'fire', h.x + a.dir * 14, a.dir > 0 ? a.r : a.l, y, k); if (a.both) path(c, e, 'fire', h.x - a.dir * 14, a.dir > 0 ? a.l : a.r, y, k); H.light(h.x, y - 14, 60, [1, .5, .15], k) },
    coins: (c, e, h, a) => sigil(e, h, a, 'gold'),
    suck(c, e, h, a) {
      const y = floorOf(h), k = a.ph === 'warn' ? a.t / a.w : 1; if (a.ph === 'warn') path(c, e, 'teal', a.x1, h.x + a.dir * 18, y, k)
      const go = a.ph !== 'warn' // trechter: strepen die naar zijn hoed toe draaien
      for (let i = 0; i < 44; i++) { const u = (H.t * (go ? 1.5 : .7) + H.hash(i)) % 1, d = 1 - u, sw = H.hash(i + 40) * 6.3 + H.t * (go ? 9 : 4), w = 3 + d * 24, x = h.x + a.dir * (12 + d * 172), Y = y - 24 + Math.sin(sw) * w * (d > .6 ? .8 : .9), n = 3 + flo(d * (go ? 14 : 7)); e.globalAlpha = Math.min(1, u * 5) * (Math.cos(sw) > 0 ? .95 : .4) * (.35 + .65 * k); e.fillStyle = COL.teal[i % 3]; e.fillRect(rnd(a.dir > 0 ? x : x - n), C(rnd(Y), y - 48, y - 2), n, i % 3 ? 1 : 2) } e.globalAlpha = 1
      H.light(h.x + a.dir * 14, y - 20, 50, [.4, 1, .8], .4 * k)
    },
    stomp(c, e, h, a) {
      if (a.ph === 'warn') { const y = floorOf(h); mark(c, e, 'red', 22, h.x, y, a.t / a.w); return }
      const y = H.LANES[a.lane]; mark(c, e, 'red', 50, a.x, y, a.sh); H.light(a.x, y - 10, 70, [1, .4, .35], .15 + a.sh * .35)
      const f = C((a.t - 1.75) / .2, 0, 1); if (f > 0) spr(c, B.hat, 0, a.x - 54, y - 70 - (1 - f * f) * 210)
    }
  }
  DA.skate = (c, e, h, a) => path(c, e, 'red', a.x0, a.x1, floorOf(h), a.ph === 'warn' ? a.t / a.w : 1); DA.burn = (c, e, h, a) => path(c, e, 'fire', a.x0, a.x1, floorOf(h), a.ph === 'warn' ? a.t / a.w : 1)
  function sigil(e, h, a, col) { // toverkring boven het hoofd die volloopt
    if (a.ph !== 'warn') return; const k = a.t / a.w, y = floorOf(h) - 58, n = 12
    for (let i = 0; i < n; i++) { const q = i / n * PI * 2 + H.t * 2, r = 15 - k * 5, on = i < k * n; e.globalAlpha = on ? 1 : .3; e.fillStyle = COL[col][on ? 0 : 1]; const s = on ? 2 : 1; e.fillRect(rnd(h.x + Math.cos(q) * r), rnd(y + Math.sin(q) * r * .4), s, s) } e.globalAlpha = 1; H.light(h.x, y + 10, 46, col === 'ice' ? [.4, .8, 1] : col === 'gold' ? [1, .75, .3] : [.7, .4, 1], k)
  }
  const DP = {
    crown(c, e, p) { for (let i = 1; i < 5; i++) { e.globalAlpha = .4 - i * .08; e.fillStyle = '#ffd24a'; e.fillRect(rnd(p.x - sgn(p.v) * i * 7) - 4, rnd(p.y) - 2 + (i & 1), 8, 2) } e.globalAlpha = 1; H.hatart?.draw(c, p.id, rnd(p.x), rnd(p.y) + 6, { rot: p.t * 13 * p.dir, emi: e }); path(c, e, 'gold', p.x, p.back ? p.h.x : p.x + p.dir * Math.min(60, p.v * p.v / 420), H.LANES[p.lane], 1); H.light(p.x, p.y, 40, [1, .8, .3], .7) },
    rune(c, e, p) {
      const y = H.LANES[p.lane]; if (!p.hot) { mark(c, e, 'violet', 22, p.x, y, p.t / p.w); if (p.t > p.w * .5) H.light(p.x, y - 10, 34, [.7, .4, 1], .5); return }
      const u = (p.t - p.w) / .4; both(c, e, B.pillar, C(flo(u * 6), 0, 5), p.x - 24, y - 47, .32 * (1 - u)); H.light(p.x, y - 20, 60, [.75, .45, 1], .7 * (1 - u))
    },
    book(c, e, p) { const f = B.book.seq[flo(H.t * 9 + p.n) % 4], left = p.d - p.t; if (left < .8 && flo(H.t * 14) % 2) return; both(c, e, B.book, f, p.x - 9, p.y - 7, .5); e.fillStyle = '#c878ff'; for (let i = 0; i < 3; i++) { e.globalAlpha = .6 - i * .18; e.fillRect(rnd(p.x - p.vx * (.12 + i * .1)), rnd(p.y - p.vy * .12 + Math.sin(H.t * 8 + i) * 3), 2, 2) } e.globalAlpha = 1; H.light(p.x, p.y, 26, [.7, .45, 1], .5) },
    icicle(c, e, p) { const y = H.LANES[p.lane], top = y - (p.x > 490 ? 118 : 48), k = p.t / p.w, sh = k > .55 && k < 1 ? flo(H.t * 24) % 2 : 0, g = C(p.t / .3, 0, 1); mark(c, e, 'red', 14, p.x, y, k); if (p.x > 490) spr(c, B.stub, 0, p.x - 11, top); const h = rnd(30 * g), yy = rnd(top + p.fall * p.fall * (y - top - 28)); for (const [q, al] of [[c, 1], [e, .14]]) { q.globalAlpha = al; q.drawImage(B.icicle.c, k > .55 ? 15 : 0, 30 - h, 15, h, rnd(p.x) - 7 + sh, yy, 15, h); q.globalAlpha = 1 } },
    ice(c, e, p) {
      const y = H.LANES[p.lane], g = p.t * 520, l = rnd(Math.max(p.l, p.x - g)), r = rnd(Math.min(p.r, p.x + g)), end = p.d - p.t, al = end < 0 ? 0 : end < 1.2 && flo(H.t * 10) % 2 ? .45 : 1
      for (const [q, k] of [[c, 1], [e, .3]]) { q.globalAlpha = al * k; for (let x = l; x < r; x += 64) { const w = Math.min(64, r - x); q.drawImage(B.floor.c, 0, 0, w, 8, x, y - 1, w, 8) } } e.globalAlpha = al
      for (let i = 0; i < 7; i++) { const u = (H.t * .5 + H.hash(i)) % 1, x = p.l + H.hash(i + 20) * (p.r - p.l); if (u < .3 && x > l && x < r) spr(e, B.glint, u < .1 || u > .2 ? 1 : 0, x - 2, y - 3) } e.globalAlpha = 1; H.light((l + r) / 2, y - 8, 120, [.5, .85, 1], .3 * al)
    },
    wave(c, e, p) { const y = H.LANES[p.lane]; both(c, e, B.wave, flo(H.t * 13) % 5, p.x - (p.dir > 0 ? 30 : 15), y - 43, .3, p.dir < 0); e.fillStyle = '#ff962e'; for (let i = 0; i < 5; i++) { e.globalAlpha = .7 - i * .13; e.fillRect(rnd(p.x - p.dir * (22 + i * 9)) - 3, y - 2 - (flo(H.t * 12 + i) % 3), 6, 3) } e.globalAlpha = 1; H.light(p.x + p.dir * 10, y - 14, 70, [1, .55, .18], .7) },
    bomb(c, e, p) { const y = H.LANES[p.lane], k = (p.t - .5) / p.w, air = k < 0; mark(c, e, 'fire', 26, p.x1, y, Math.max(.05, k)); const f = air ? flo(p.t * 20) % 6 : 0; both(c, e, B.coin, f, p.x - 7, p.y - 14, !air && flo(p.t * (8 + k * 14)) % 2 ? .95 : .35); e.fillStyle = flo(H.t * 20) % 2 ? '#ffffff' : '#ff8c3a'; e.fillRect(rnd(p.x) + 2, rnd(p.y) - 17, 2, 2); e.fillRect(rnd(p.x) + 3 + flo(H.t * 23) % 3, rnd(p.y) - 19, 1, 1); H.light(p.x, p.y - 8, 30, [1, .7, .25], .5) },
    hat(c, e, p) { const y = H.LANES[p.lane], u = p.t / p.d, sq = Math.max(0, 1 - p.t * 5), up = u > .86 ? (u - .86) / .14 : 0; c.globalAlpha = 1 - up; const h = rnd(74 - sq * 16), w = rnd(108 + sq * 14), wob = p.t < .9 ? Math.sin(p.t * 26) * 2 * (1 - p.t) : 0; c.drawImage(B.hat.c, rnd(p.x - w / 2 + wob), rnd(y + 4 - h - 22 * C((p.t - .5) * 3, 0, 1) - up * 20), w, h); c.globalAlpha = 1 }
  }
  function draw(ctx, emi) {
    const S = H.S; if (!S) return; if (S.phase !== 'night') { if (P.length) clear(); return }
    bakeAll()
    for (const p of P) if (p.k === 'ice') DP.ice(ctx, emi, p)
    for (const h of S.heroes) if (h.ai && h.state !== 'dying' && h.state !== 'eaten') {
      const a = h.ai.act; if (a) DA[a.k]?.(ctx, emi, h, a)
      if (h.open > 0) { // open: groene pijlen die naar hem wijzen en een balk die leegloopt
        const x = rnd(h.x), y = floorOf(h), k = h.open / h.ai.openD, b = rnd(abs(Math.sin(H.t * 7)) * 4); emi.fillStyle = '#a8ff6a'
        for (const s of [-1, 1]) for (let i = 0; i < 5; i++) emi.fillRect(x + s * (27 + b + i) - (s < 0 ? 1 : 0), y - 21 - i, 2, i * 2 + 1)
        ctx.fillStyle = '#12201a'; ctx.fillRect(x - 21, y + 2, 42, 4); emi.fillRect(x - 20, y + 3, rnd(40 * k), 2); H.light(x, y - 18, 44, [.6, 1, .5], .5)
      }
    }
    for (const p of P) if (p.k !== 'ice') DP[p.k](ctx, emi, p)
  }

  function init() {
    if (init.done) return; init.done = true
    H.on('nightStart', () => { clear(); R = H.rng((H.S.seed || 1) ^ H.S.night * 977 ^ 41) })
    H.on('nightEnd', clear)
    H.on('bossDeath', ({ h }) => { if (h?.ai) land(h); clear() })
    H.on('heroEscape', ({ h }) => { if (h?.boss) clear() })
    H.on('heroHit', d => {
      const h = d.h, ai = h?.boss && h.ai; if (!ai) return
      if (h.open > 0 && d.dmg > 0) { // rechtstreeks van de levens af: de sim telt daarna zelf een keer af of hij dood is
        h.hp -= d.dmg * OPEN_X; if (d.by === 'burn' || d.by === 'fire') h.hp = Math.max(h.hp, .5)
        if (ai.stolen.length) release(h)
      }
      if (ai.act?.ph === 'go' && ai.act.D.dash && H.TRAPS.includes(d.by)) ai.act.trip = d.by
    })
    H.on('bossTrick', ({ h, kind }) => { if (kind === 'hatoff' && h.ai) { release(h); if (h.ai.act) stop(h, 'trip'); else if (!(h.open > 0)) openUp(h, 2.4, 'trip') } })
    H.on('bite', () => { const g = H.S.gloop; for (const p of P) if (p.k === 'book' && !p.gone && abs(p.x - g.x) < 58 && abs(p.y - g.y + 12) < 30) { p.gone = true; fx('portal', p.x, p.y + 10); H.fx?.text?.(p.x, p.y - 12, H.T('HAP', 'NOM'), 'purple') } }) // boeken zijn eetbaar
    try { if (typeof H.mk(1, 1).fillRect === 'function') bakeAll() } catch { /* zonder scherm hoeft er niets getekend */ }
  }
  H.bossai = { init, step, draw, clear, _test: { P: () => P, A, PLAN, begin, zone, B, setApi: a => { api = a } } }
})()
