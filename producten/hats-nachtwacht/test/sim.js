'use strict'
// Test van de spelregels zonder browser. node test/sim.js [regels|robots|alles] [zaden] [bot,bot] [geenmeta]
const fs = require('fs'), vm = require('vm'), path = require('path'), assert = require('assert')
const SRC = path.join(__dirname, '../src'), DT = 1 / 30
function boot({ seed = 1, meta = true, store = {}, pre, bossai = true } = {}) {
  let s = seed * 7919 | 0; const rnd = () => { s = (Math.imul(s, 1664525) + 1013904223) | 0; return (s >>> 0) / 4294967296 }
  const localStorage = { getItem: k => k in store ? store[k] : null, setItem: (k, v) => { store[k] = String(v) }, removeItem: k => { delete store[k] } }
  const M = Object.create(Math, Object.getOwnPropertyDescriptors(Math)); M.random = rnd
  const errors = [], con = { log: console.log, warn: console.warn, error: (...a) => errors.push(a.map(x => x?.stack || x).join(' ')) }
  const w = { console: con, navigator: { language: 'nl' }, location: { search: '' }, localStorage, URLSearchParams, Math: M, document: { createElement: () => ({ getContext: () => ({}) }), getElementById: () => null } }
  w.window = w; vm.createContext(w)
  const files = ['00-core.js', ...(meta && fs.existsSync(SRC + '/80-meta.js') ? ['80-meta.js'] : []), ...(bossai && fs.existsSync(SRC + '/89-bossai.js') ? ['89-bossai.js'] : []), '90-sim.js']
  for (const f of files) vm.runInContext(fs.readFileSync(SRC + '/' + f, 'utf8'), w, { filename: f })
  const H = w.H; pre?.(H); H.meta?.init?.(); H.bossai?.init?.(); { const k = JSON.parse(process.env.K || '{}'); Object.assign(H.sim._test.K, k); Object.assign(H.sim._test.DIFF, k.D || {}) } H.sim.init(); H.errors = errors; H.store = store
  H.tick = (sec, stop) => { for (let t = 0; t < sec; t += DT) { H.t += DT; H.sim.update(DT); if (stop?.()) return true } return false }
  H.log = {}; for (const e of ['heroHit', 'heroDeath', 'heroDodge', 'heroEscape', 'heroSteal', 'trapFire', 'combo', 'hatGet', 'bossTrick', 'hazard', 'over', 'nightEnd', 'win', 'unlock', 'hatGrab', 'hatBack', 'gloopHit', 'heroShot', 'heroWind', 'ooze', 'oozed', 'guard', 'heroLured', 'introEnd']) { H.log[e] = []; H.on(e, d => H.log[e].push(d)) }
  H.at = (x, lane) => { Object.assign(H.S.gloop, { x, lane, y: H.LANES[lane], home: lane === 2 && x > 496, ooze: null, stun: 0, inv: 0, vx: 0, oozeCd: 0 }); return H.S.gloop }; return H
}
// een leeg veld op nacht n, zonder golf
function lab(n = 1, o) {
  const H = boot({ meta: false, ...o }); H.sim.newGame(); H.sim.skipTut(); for (let i = 2; i <= n; i++) H.sim._test.setNight(i)
  if (n > 1) H.sim._test.setNight(n); H.S.gold = 1e5; H.S.lanesOpen = 3; H.S.trapLimit = 15; H.S.unlocked = H.TRAPS.slice(); H.sim._test.clearQueue()
  H.put = (slot, type, lvl = 1) => { H.S.trapLimit = 15; assert.strictEqual(H.sim.place(slot, type), true, 'zetten ' + type + ': ' + H.sim.canPlace(slot, type)); while (H.S.traps[slot].lvl < lvl) assert(H.sim.upgrade(slot)) }
  H.go = () => { H.sim.startNight(); H.sim._test.clearQueue(); H.S.hearts = 99 }; H.hero = (t, p) => H.sim._test.spawn(t, { x: 100, lane: 0, ...p }); return H
}

// ---------- regels ----------
const tests = {}
const T = (n, f) => { tests[n] = f }
const combos = H => H.log.combo.map(c => c.id)
const dmgOf = (type, hero, p, lvl) => { const H = lab(); H.put(0, type, lvl); H.go(); const h = H.hero(hero, { ...p }); h.hp = h.maxHp = 500; H.tick(4); return 500 - h.hp }
for (const t of ['spikes', 'spring', 'glue', 'fire', 'frost', 'axe', 'mimic', 'tesla', 'portal', 'magnet']) T('val ' + t + ' werkt, hoger niveau doet meer', () => {
  const a = dmgOf(t, 'peasant'), b = dmgOf(t, 'peasant', {}, 3); assert(a > 0, 'geen schade'); assert(b > a * 1.4, a + ' -> ' + b)
})
T('veer gooit een vak terug', () => { const H = lab(); H.put(1, 'spring'); H.go(); const h = H.hero('peasant', { x: 190 }); h.hp = 500; let min = 999; H.tick(1.5, () => { if (h.x < 200 && H.log.trapFire.length) min = Math.min(min, h.x) }); assert(Math.abs(min - 130) < 14, min) })
T('lijm houdt vast, vorst bevriest', () => { for (const [t, k] of [['glue', 'glue'], ['frost', 'freeze']]) { const H = lab(); H.put(0, t); H.go(); const h = H.hero('peasant'); h.hp = 500; H.tick(3, () => H.log.trapFire.length); assert(h.st[k] > 1); const x = h.x; H.tick(1); assert(Math.abs(h.x - x) < 1) } })
T('poort zet terug naar begin van de gang', () => { const H = lab(); H.put(2, 'portal'); H.go(); const h = H.hero('peasant', { x: 260 }); h.hp = 500; H.tick(3, () => H.log.trapFire.length); assert(h.x < 90) })
T('magneet pakt pantser en hoed', () => { const H = lab(); H.put(0, 'magnet'); H.go(); const h = H.hero('knight'); h.hp = 500; H.tick(4, () => H.log.trapFire.length); assert(!h.armor && h.hat === null && H.S.drops.length === 1); H.tick(10); assert.strictEqual(H.log.hatGet.length, 1) }) // de hoed valt eerst op de grond
T('kist slokt zwakke held op', () => { const H = lab(); H.put(0, 'mimic'); H.go(); const h = H.hero('peasant'); H.tick(4); assert.strictEqual(h.dieBy, 'mimic') })
T('bliksem springt over op drie helden', () => { const H = lab(); H.put(0, 'tesla'); H.go(); for (const x of [122, 112, 102, 92]) H.hero('peasant', { x }).hp = 500; H.tick(1, () => H.log.trapFire.length); assert.strictEqual(H.log.heroHit.length, 3) })
T('dezelfde val twee keer doet minder', () => { const H = lab(); H.put(0, 'spikes'); H.put(1, 'spikes'); H.go(); const h = H.hero('peasant'); h.hp = 500; H.tick(5); const [a, b] = H.log.heroHit.map(x => x.dmg); assert(b < a * .75) })
// helden
T('dief springt over prikkers', () => { assert.strictEqual(dmgOf('spikes', 'thief'), 0) })
T('ridder: pantser houdt bijl tegen, bliksem niet', () => { assert(dmgOf('axe', 'knight') < dmgOf('axe', 'peasant') * .5); assert(dmgOf('tesla', 'knight') > dmgOf('tesla', 'peasant')) })
T('tovenaar: schild tegen vuur, flitst een keer', () => { assert.strictEqual(dmgOf('fire', 'mage'), 0); const H = lab(); H.put(0, 'spikes'); H.go(); const h = H.hero('mage'); h.hp = 500; H.tick(3, () => H.log.heroHit.length); assert(h.x > 175) })
T('bard maakt de groep sneller', () => { const run = b => { const H = lab(); H.go(); const h = H.hero('peasant'); if (b) H.hero('bard'); H.tick(3); return h.x }; assert(run(1) > run(0) + 15) })
T('priester geneest', () => { const H = lab(); H.go(); const h = H.hero('peasant'); h.maxHp = 100; h.hp = 50; H.hero('priest'); H.tick(4); assert(h.hp > 50) })
T('dwerg zet twee vallen uit', () => { const H = lab(); H.put(0, 'spikes'); H.put(1, 'axe'); H.put(2, 'fire'); H.go(); const h = H.hero('dwarf'); h.hp = 500; H.tick(9); assert.strictEqual(H.log.trapFire.length, 1); assert.strictEqual(H.log.heroDodge.filter(d => d.kind === 'break').length, 2) })
T('jager ontwijkt veer en lijm', () => { assert.strictEqual(dmgOf('spring', 'ranger') + dmgOf('glue', 'ranger'), 0) })
T('barbaar sneller als gewond', () => { const f = hp => { const H = lab(); H.go(); const h = H.hero('barbarian'); h.hp = h.maxHp * hp; H.tick(3); return h.x }; assert(f(.2) > f(1) + 25) })
T('spook: alleen vuur, vorst, bliksem', () => { for (const t of ['spikes', 'spring', 'glue', 'axe', 'mimic', 'portal', 'magnet']) assert.strictEqual(dmgOf(t, 'ghost'), 0, t); for (const t of ['fire', 'frost', 'tesla']) assert(dmgOf(t, 'ghost') > 0, t) })
T('piraat kost twee harten', () => { const H = lab(); H.go(); H.S.hearts = 5; const h = H.hero('pirate', { x: 480, lane: 2 }); h.hp = 1e5; H.tick(60, () => H.log.heroEscape.length); assert.strictEqual(H.S.hearts, 3) })
T('alchemist: geen lijm, wel drankje', () => { assert.strictEqual(dmgOf('glue', 'alchemist'), 0); const H = lab(); H.put(0, 'spikes'); H.go(); const h = H.hero('alchemist'); h.maxHp = 100; h.hp = 45; H.tick(3); assert(h.hp > 70) })
T('ninja ontwijkt eerste val, niet de tweede', () => { const H = lab(); H.put(0, 'axe'); H.put(1, 'tesla'); H.go(); const h = H.hero('ninja'); h.hp = 500; H.tick(4); assert.strictEqual(H.log.heroHit.length, 1) })
T('toerist staat stil voor een foto en geeft veel goud', () => { const H = lab(); H.put(0, 'spikes'); H.go(); const h = H.hero('tourist'); h.hp = 1; const g = H.S.gold; H.tick(4); assert(H.S.gold - g >= 20) })
// bazen, de grondregels uit 90-sim zonder de gevechten van 89-bossai (die hebben een eigen maker)
T('Koning Pip roept lakeien die klappen opvangen', () => { const H = lab(6); H.put(0, 'axe'); H.go(); const h = H.hero('kingpip'); h.hp = h.maxHp * .71; H.tick(4); assert.strictEqual(H.S.heroes.filter(x => x.summoned).length, 2); assert(!H.errors.length) })
T('Aartsmagiër wisselt van gang en heeft schild', () => { const H = lab(12, { bossai: false }); H.put(0, 'spikes'); H.go(); const h = H.hero('archmage'); H.tick(3); assert.strictEqual(h.hp, h.maxHp); H.tick(6); assert(h.lane !== 0) })
T('IJskoningin bevriest een val en is immuun voor vorst', () => { const H = lab(18, { bossai: false }); H.put(2, 'axe'); H.put(0, 'frost'); H.go(); const h = H.hero('frostqueen'); H.tick(5.5); assert(H.log.bossTrick.some(b => b.kind === 'freeze' && b.slot === 2)); assert.strictEqual(h.hp, h.maxHp) })
T('Baron Ember: immuun voor vuur, oververhit vallen, wordt boos', () => { const H = lab(24); H.put(0, 'axe'); H.put(1, 'fire'); H.go(); const h = H.hero('baronember'); h.hp = h.maxHp * .5 + 2; H.tick(9); assert(h.enraged && h.st.burn === 0); assert(H.S.traps[0].cdMax > 8) })
T('Hoedenmaker wisselt van hoed', () => { const H = lab(30, { bossai: false }); H.put(0, 'tesla', 3); H.go(); const h = H.hero('hatmaker'); h.maxHp = 200; const seen = new Set(); h.hp = h.maxHp * .81; h.x = 118; H.tick(4); seen.add(h.hat); assert(seen.has('h_knight')) })
// combinaties
const cmb = (id, f) => T('combinatie ' + id, () => { const H = lab(); f(H); assert(combos(H).includes(id), combos(H).join() || 'geen'); assert(!H.errors.length, H.errors[0]) })
const big = (H, t, p) => { const h = H.hero(t, p); h.hp = h.maxHp = 500; return h }
cmb('shatter', H => { H.put(0, 'frost'); H.put(1, 'axe'); H.go(); big(H, 'peasant'); H.tick(7) })
cmb('barbecue', H => { H.put(0, 'glue'); H.put(1, 'fire'); H.go(); big(H, 'peasant'); H.tick(8) })
cmb('thermo', H => { H.put(0, 'frost'); H.put(1, 'fire'); H.go(); big(H, 'peasant'); H.tick(7) })
cmb('pinball', H => { H.put(1, 'spring'); H.put(0, 'spikes'); H.go(); big(H, 'peasant'); H.tick(6) })
cmb('conductor', H => { H.put(0, 'tesla'); H.go(); big(H, 'knight'); H.tick(4) })
cmb('boomerang', H => { H.put(0, 'spikes'); H.put(1, 'portal'); H.go(); big(H, 'peasant'); H.tick(9) })
cmb('undressed', H => { H.put(0, 'magnet'); H.put(1, 'axe'); H.go(); big(H, 'knight'); H.tick(9) })
cmb('fondue', H => { H.put(0, 'fire'); H.put(1, 'mimic'); H.go(); const h = big(H, 'peasant'); h.maxHp = 60; h.hp = 28; H.tick(5) })
cmb('buffet', H => { H.go(); for (let i = 0; i < 5; i++) { H.at(566, 2).biteCd = 0; big(H, 'peasant', { x: 530, lane: 2 }); H.tick(.1); assert(H.sim.bite()) } }) // telt nu vijf happen
cmb('stuck', H => { H.go(); const h = big(H, 'peasant', { x: 470, lane: 2 }); H.tick(2); H.sim.spit(h.x, h.y - 10); H.tick(.3); H.sim.bite() })
cmb('flambe', H => { H.put(0, 'fire'); H.go(); const h = big(H, 'peasant'); H.tick(2, () => h.st.burn > 0); H.sim.spit(h.x, h.y - 10); H.tick(.4) })
cmb('grandslam', H => { H.go(); for (const x of [440, 450, 460]) big(H, 'peasant', { x }); H.tick(.1); H.at(400, 0); H.sim.slam() })
cmb('hattrick', H => { H.go(); for (const x of [440, 450, 460]) H.hero('peasant', { x }).hp = 1; H.tick(.1); H.at(400, 0); H.sim.slam() })
cmb('deposit', H => { H.put(0, 'axe'); H.go(); const h = H.hero('peasant', { x: 480, lane: 2 }); H.S.gloop.biteCd = 0; h.hp = 200; H.tick(20, () => h.loot); h.hp = 1; H.sim.bite() })
// geheugen, kopen, uitleg, opslaan, gevaren
T('ontsnapte held komt terug, ontwijkt de val, tot je die verplaatst', () => {
  const H = lab(); H.put(0, 'spikes'); H.go(); const h = H.hero('peasant'); h.hp = h.maxHp = 9999; H.tick(120, () => H.log.heroEscape.length); assert.strictEqual(H.S.nemeses.length, 1); const n = H.S.nemeses[0]; assert(n.memory.includes(0) && n.title)
  H.sim._test.finish(true); H.sim.nextNight(); if (n.back > H.S.night) { H.sim._test.setNight(4) } assert(H.S.preview.some(p => p.visits && p.name === n.name), 'niet in voorproef')
  const run = moved => { H.S.phase = 'prep'; H.go(); H.log.heroHit.length = 0; H.S.heroes.length = 0; const k = H.sim._test.spawn('peasant', { x: 100, lane: 0, memory: [0], memT: { 0: 'spikes' }, visits: 1 }); k.hp = 500; H.tick(5); return 500 - k.hp }
  H.S.traps[0].cd = 0; assert.strictEqual(run(), 0); H.S.phase = 'prep'; assert(H.sim.move(0, 1)); assert(run() > 0); H.S.phase = 'prep'; H.sim.move(1, 0); H.sim.sell(0); H.put(0, 'axe'); assert(run() > 0)
})
T('verplaatsen: gratis in voorbereiding, 1 s herladen in de nacht', () => { const H = lab(); H.put(0, 'spikes'); H.sim.move(0, 3); assert.strictEqual(H.S.traps[3].cd, 0); H.go(); H.sim.move(3, 1); assert.strictEqual(H.S.traps[1].cd, 1); assert.strictEqual(H.S.traps[1].slot, 1) })
T('kopen en verkopen kloppen, niets levert winst op', () => { const H = lab(); const g = H.S.gold; H.put(0, 'axe', 3); H.sim.sell(0); assert(H.S.gold <= g); H.S.gold = 0; assert.strictEqual(typeof H.sim.canPlace(0, 'axe'), 'string'); assert.strictEqual(H.sim.place(0, 'axe'), false); assert.strictEqual(H.S.gold, 0) })
T('hendel geldt voor wie de splitsing nog niet voorbij is', () => { const H = lab(2); H.go(); const a = H.sim._test.spawn('peasant'); H.sim.setRoute(1); H.tick(8); assert.strictEqual(a.lane, 1); const b = H.sim._test.spawn('peasant'); H.sim.setRoute(0); H.tick(5); H.sim.setRoute(1); H.tick(1); assert.strictEqual(b.lane, 0) })
T('paddenstoel verdooft, lava raakt, maan wisselt', () => {
  let H = lab(7); H.go(); const h0 = big(H, 'peasant'); h0.wait = 99; H.tick(8, () => H.S.hazard); h0.lane = H.S.hazard.lane; h0.x = H.slotPos(H.S.hazard.slot).x; assert(H.sim.useHazard()); assert(h0.st.stun > 2)
  H = lab(19); H.go(); big(H, 'peasant', { x: 80 }).wait = 99; H.tick(7); assert(H.S.hazCtl.ready && H.sim.useHazard(0)); H.tick(4); assert.strictEqual(H.S.run.lava, 1)
  H = lab(25); H.go(); const m = [0, 1, 2].map(l => { const h = big(H, 'peasant', { x: 80, lane: l }); h.wait = 99; return h }); H.tick(13); assert(m.some((h, i) => h.lane !== i))
})
T('uitleg: nacht 1 tot 3, tijd staat stil tot de speler het doet', () => {
  const H = boot({ meta: false }); H.sim.newGame(); assert.strictEqual(H.S.tut.id, 'place'); assert.strictEqual(H.sim.startNight(), false); H.sim.place(1, 'spikes'); assert.strictEqual(H.S.tut.id, 'start'); H.sim.startNight()
  assert.strictEqual(H.S.tut.id, 'walk'); H.sim.steer(-1); H.tick(1); H.sim.steer(0); assert.notStrictEqual(H.S.tut?.id, 'walk'); H.at(566, 2)
  H.tick(25, () => H.log.heroDeath.length); assert(H.log.heroDeath.length, 'eerste held niet binnen 25 s'); H.tick(60, () => H.S.tut?.id === 'bite'); assert(H.S.tut?.freeze); const t = H.S.t; H.tick(5); assert.strictEqual(H.S.t, t); assert(H.sim.bite()); H.tick(1); assert(H.S.t > t)
  const on = () => { if (H.S.tut?.id === 'dodge') H.sim.steer(0); H.sim.bite(); return H.S.phase !== 'night' }
  H.tick(200, on); assert.strictEqual(H.S.phase, 'reward'); H.sim.nextNight(); assert.strictEqual(H.S.tut.id, 'place2'); H.sim.place(6, 'spikes'); H.sim.startNight(); H.tick(30, () => H.S.tut?.id === 'lever'); assert(H.S.tut?.freeze); H.sim.setRoute(1); assert(!H.S.tut?.freeze)
  H.tick(200, on); assert.strictEqual(H.S.phase, 'reward', 'nacht 2 kan een beginner niet verliezen'); H.sim.nextNight(); assert.strictEqual(H.S.night, 3); assert.strictEqual(H.S.tut.id, 'move'); const s = H.S.tut.slot; H.sim.move(s, 3); assert.strictEqual(H.S.tut.id, 'start')
})
// lopen, druipen, klappen, hoeden
const night = (n = 5, o) => { const H = lab(n, o); H.go(); H.hero('peasant', { x: 80, lane: 1 }).wait = 1e6; return H } // iemand staat stil, zodat de nacht niet stopt
T('lopen: sturen, stoppen, erheen klikken, over de rand vallen', () => { const H = night(), g = H.at(300, 0); H.sim.steer(1); H.tick(.5); assert(g.x > 340 && g.dir === 1); H.sim.steer(0); H.tick(.6); const x = g.x; H.tick(.5); assert(Math.abs(g.x - x) < 2); assert(H.sim.goTo(200, 0)); H.tick(2); assert(Math.abs(g.x - 200) < 8); H.sim.steer(1); H.tick(4); assert(g.lane === 2 && g.y === 296 && g.home) })
T('druipen: naar de vloer erboven, korte wachttijd, een te vroege toets blijft staan', () => { const H = night(), g = H.at(300, 1); H.sim.ooze(-1); assert(g.ooze); H.tick(.4); assert(g.lane === 0 && g.y === 160 && !g.ooze); assert.strictEqual(H.sim.ooze(1), false); H.tick(1.2); assert.strictEqual(g.lane, 1); H.at(300, 0); assert.strictEqual(H.sim.ooze(-1), false) })
T('klap van een held: waarschuwing, verdoofd, twee hoeden kwijt, terug te pakken', () => {
  const H = night(), g = H.at(300, 0); g.hats = ['h_thief', 'h_bard', 'h_mage']; const h = big(H, 'peasant', { x: 280 }); H.tick(1, () => H.log.gloopHit.length); assert.strictEqual(H.log.heroWind.length, 1); assert(g.stun > 0 && g.hats.length === 1); assert.strictEqual(H.S.drops.filter(d => d.lost).length, 2); h.gone = true
  H.sim.bite(); g.biteCd = 2; H.tick(1); for (const d of H.S.drops.slice()) { H.at(d.x, 0); H.tick(.1) } assert.strictEqual(g.hats.length, 3); assert.strictEqual(H.log.hatBack.length, 2); assert.strictEqual(H.log.hatGet.length, 0); assert(g.biteCd < 1.2)
})
T('klap ontwijken door te lopen of te druipen', () => { for (const how of ['steer', 'ooze']) { const H = night(), g = H.at(300, 0); g.hats = ['h_bard']; big(H, 'peasant', { x: 280 }).wait = 9; H.tick(1, () => H.log.heroWind.length); H.sim[how](1); H.tick(1); assert.strictEqual(H.log.gloopHit.length, 0, how) } })
T('gevallen hoed komt anders na een tijdje vanzelf', () => { const H = night(); H.hero('peasant', { x: 200 }).hp = 1; H.at(200, 0); H.sim.bite(); H.at(566, 2); H.tick(1); assert.strictEqual(H.log.hatGet.length, 0); H.tick(9); assert.strictEqual(H.log.hatGet.length, 1) })
T('naast een val staan laadt hem sneller', () => { const f = x => { const H = lab(5); H.put(2, 'axe'); H.go(); H.hero('peasant', { x: 80, lane: 1 }).wait = 1e6; H.at(x, 0); H.S.traps[2].cd = 5; H.tick(1); return 5 - H.S.traps[2].cd }; assert(f(274) > 2.3 && f(420) < 1.1) })
T('dreun gooit weg van Gloop', () => { const H = night(), g = H.at(300, 0), a = big(H, 'thief', { x: 260 }), b = big(H, 'thief', { x: 340 }); H.sim.slam(); assert(a.x < 210 && b.x > 390 && a.st.stun > 0); assert(!H.sim.slam()) })
T('schoten: bal en pijl met waarschuwing, te ontwijken door te druipen', () => { for (const [t, k] of [['mage', 'ball'], ['ranger', 'arrow']]) for (const dodge of [0, 1]) { const H = night(12), g = H.at(330, 0); g.hats = ['h_bard', 'h_bard']; big(H, t, { x: 180 }).wait = 9; H.tick(3, () => H.log.heroShot.length); assert.strictEqual(H.S.shots[0].kind, k); if (dodge) H.tick(.1); if (dodge) H.tick(3, () => { if (H.S.shots[0] && Math.abs(H.S.shots[0].x - g.x) < 40) H.sim.ooze(1); return !H.S.shots.length }); else H.tick(3, () => !H.S.shots.length); assert.strictEqual(H.log.gloopHit.length, dodge ? 0 : 1, t + dodge) } })
T('barbaar stormt, mist en duizelt; ninja steekt snel', () => { let H = night(17), g = H.at(330, 0); const h = big(H, 'barbarian', { x: 200 }); H.tick(3, () => h.charge > 0); H.sim.ooze(1); H.tick(1.2, () => h.st.stun > 0); assert(h.st.stun > 0 && !H.log.gloopHit.length); H = night(19); g = H.at(300, 0); g.hats = ['h_bard', 'h_bard']; big(H, 'ninja', { x: 280 }).wait = 9; H.tick(.7); assert.strictEqual(H.log.gloopHit.length, 1); assert.strictEqual(g.hats.length, 1) })
T('vlaggen en mods voor de winkel doen iets', () => {
  const M = (mods, n = 5) => { const H = lab(n, { pre: H => { H.meta = { mod: k => mods[k] ?? (/^(flag_|combo_)|^(startGold|hearts|trapSlots|chain|luckHat|rareHero|interest)$/.test(k) ? 0 : 1) } } }); return H }, still = H => { H.hero('peasant', { x: 80, lane: 1 }).wait = 1e6; return H }
  let H = M({ flag_guard: 1 }); H.go(); still(H); let g = H.at(300, 0); g.hats = ['h_bard', 'h_bard']; big(H, 'peasant', { x: 280 }); H.tick(1); assert(H.log.gloopHit.length === 1 && g.hats.length === 2)
  H = M({ flag_boosttwo: 1, boostPow: 2 }); H.put(2, 'axe'); H.put(1, 'axe'); H.go(); still(H); H.at(274, 0); H.S.traps[1].cd = 5; H.tick(1); assert(H.S.traps[1].cd < 1.2)
  H = M({ flag_oozeblast: 1 }); H.go(); still(H); H.at(300, 0); const a = big(H, 'thief', { x: 300, lane: 1 }); a.wait = 9; H.sim.ooze(1); H.tick(.5); assert(a.hp < 500)
  H = M({ flag_sticktrail: 1 }); H.go(); still(H); H.at(200, 0); H.sim.steer(1); H.tick(.6); H.sim.steer(0); assert(H.S.trail.length > 1); const b = big(H, 'thief', { x: 205 }); H.tick(.2); assert(b.st.slow > 0); H.tick(4); assert.strictEqual(H.S.trail.length, 0)
  H = M({ flag_hatheal: 1 }); H.go(); still(H); H.S.maxHearts = 3; H.S.hearts = 1; H.S.stats.grabs = 9; H.hero('peasant', { x: 200 }).hp = 1; H.at(200, 0); H.sim.bite(); H.tick(1.5); assert.strictEqual(H.S.hearts, 2)
  H = M({ flag_decoy: 1 }); H.go(); still(H); H.hero('peasant', { x: 200 }).hp = 1; H.at(200, 0); H.sim.bite(); H.at(566, 2); big(H, 'thief', { x: 110 }); H.tick(3); assert.strictEqual(H.log.heroLured.length, 1)
  const bite = m => { const H = M(m); H.go(); still(H); H.at(300, 0).hats = Array(10).fill('h_bard'); const h = big(H, 'thief', { x: 230 }); H.sim.bite(); return 500 - h.hp }; assert.strictEqual(bite({}), 0); const n1 = bite({ biteReach: 1.3 }); assert(n1 > 0 && bite({ biteReach: 1.3, towerPow: 2 }) > n1 * 1.1)
  const slam = m => { const H = M(m); H.go(); still(H); H.at(300, 0); const h = big(H, 'thief', { x: 180 }); H.sim.slam(); return h.x }; assert(slam({}) === 180 && slam({ slamRange: 1.3 }) < 180)
})
T('verhaal: mods tellen mee, dorpelingen nemen een plek in, zonder H.story gaat het ook', () => {
  const H = lab(5, { pre: H => { H.story = { mod: n => ({ price: .5, trapSlots: 2 })[n], cast: n => n === 5 ? [{ id: 'ben', type: 'knight', hat: 'h_knight2', name: ['Blikken Ben', 'Tin Ben'], title: 'x' }, { id: 'geen', type: 'ninja' }] : null } } }); assert.strictEqual(H.sim.cost('spikes'), 10); H.S.phase = 'prep'; H.sim._test.setNight(5); assert.strictEqual(H.S.trapLimit, H.S.info.limit + 2)
  const p = H.S.preview.filter(p => p.cast); assert(p.length === 1 && p[0].cast === 'ben' && p[0].hat === 'h_knight2' && p[0].name === 'Blikken Ben'); H.sim.startNight(); H.tick(60, () => H.S.heroes.some(h => h.cast === 'ben')); assert(H.S.heroes.some(h => h.cast === 'ben'))
})
T('intro: dorp gaat naar het spel en in de opslag', () => {
  const store = {}, intro = { start() { this.on = 1 } }, H = boot({ store, meta: false, pre: H => { H.intro = intro } }); H.sim.newGame({ intro: true }); assert(intro.on && H.S.phase === 'intro'); H.tick(2); assert.strictEqual(H.S.t, 0); assert(H.sim.endIntro({ hats: ['h_kingpip', 'nep'], teased: ['truus'], pie: true, broken: 3 })); assert.strictEqual(H.S.phase, 'prep'); assert.deepStrictEqual([...H.S.gloop.hats], ['h_kingpip']); assert.strictEqual(H.log.introEnd.length, 1); assert(!H.sim.endIntro({}))
  H.S.story.choices.pip = 'vrij'; H.S.story.flags.x = 1; H.sim.save(); const K = boot({ store, meta: false }); assert(K.sim.load()); assert.strictEqual(K.S.story.village.pie, true); assert.strictEqual(K.S.story.choices.pip, 'vrij'); assert.strictEqual(K.S.story.flags.x, 1); assert.strictEqual(K.S.phase, 'prep')
})
T('tips: hoed, laden en ontwijken elk een keer, nooit twee tegelijk', () => {
  const H = boot({ meta: false }); H.sim.newGame(); H.S.night = 5; H.sim._test.setNight(5); H.S.gold = 999; H.S.unlocked.push('axe'); assert(H.sim.place(2, 'axe')); H.sim.startNight(); H.sim._test.clearQueue(); H.hero = (t, p) => H.sim._test.spawn(t, { x: 100, lane: 0, ...p }); H.hero('thief', { x: 80, lane: 1 }).wait = 1e6; H.tick(.1); assert.strictEqual(H.S.tut.id, 'walk'); H.sim.steer(-1); H.tick(1); H.sim.steer(0); const g = H.S.gloop
  H.hero('peasant', { x: 200 }).hp = 1; Object.assign(g, { x: 230, lane: 0, y: 160 }); H.sim.bite(); g.x = 400; H.tick(6, () => H.S.tut?.id === 'grab'); assert.strictEqual(H.S.tut?.id, 'grab'); assert(!H.S.tut.freeze); H.sim.goTo(H.S.tut.x, 0); H.tick(3); assert(H.S.tutDone.grab)
  g.x = 440; H.S.traps[2].cd = H.S.traps[2].cdMax = 9; H.tick(4, () => H.S.tut?.id === 'boost'); assert.strictEqual(H.S.tut?.slot, 2); H.sim.goTo(274, 0); H.tick(3); assert(H.S.tutDone.boost && !H.S.tut)
  H.hero('peasant', { x: 250 }).hp = 500; H.tick(2, () => H.S.tut?.id === 'dodge'); assert(H.S.tut?.freeze); H.sim.ooze(1); H.tick(1); assert(H.S.tutDone.dodge && !H.S.tut); g.x = 566; assert(!H.errors.length, H.errors[0])
})
T('nachtsoorten: donker, dubbele schat, kroondief', () => {
  let H = lab(8); assert.strictEqual(H.S.info.twist.id, 'dark'); H.put(0, 'spikes'); H.go(); const t = big(H, 'thief'); H.tick(2); assert(t.hp < 500)
  H = lab(14); H.go(); assert.strictEqual(H.S.hoard2.left, 3); const p = big(H, 'pirate', { x: 430 }); H.tick(4, () => p.loot); assert(p.loot && H.S.hoard2.left === 2); H.at(p.x, 0); p.hp = 1; H.sim.bite(); assert.strictEqual(H.S.hoard2.left, 3); const q = H.sim._test.spawn('thief'); H.S.route = 1; H.tick(6); assert.strictEqual(q.lane, 0)
  H = lab(17); H.S.preview.length = 0; H.S.phase = 'prep'; H.sim._test.setNight(17); assert.strictEqual(H.S.preview.filter(p => p.crown).length, 1); H.S.traps.fill(null); H.sim.startNight(); H.S.hearts = 99; H.tick(60, () => H.S.heroes.some(h => h.crown)); const c = H.S.heroes.find(h => h.crown); assert(c.loot && c.seg === 'hall'); H.S.hearts = 99; c.hp = 1e5; H.tick(60, () => c.gone); assert(c.gone)
})
T('gewoontes: wie altijd dezelfde vallen laat staan, krijgt voorbereide helden; verzetten helpt', () => {
  const H = lab(9); H.put(0, 'spikes'); H.go(); big(H, 'peasant'); H.tick(3); H.sim._test.finish(true); assert.strictEqual(H.S.traps[0].still, 1); H.sim.nextNight(); const k = H.S.preview.filter(p => p.memory.length); assert(k.length >= 1 && k[0].memory.includes(0)); const q = H.sim._test.queue(); assert(q.some(e => e.told && e.memT[0] === 'spikes'), 'groepje gewaarschuwd'); H.sim.move(0, 1); assert.strictEqual(H.S.traps[1].still, 0)
})
T('verlies: zelfde nacht opnieuw, met troostgoud, vallen blijven', () => { const H = lab(5); H.put(0, 'axe'); H.sim.startNight(); const g = H.S.gold; H.sim._test.finish(false); assert.strictEqual(H.S.phase, 'over'); assert(H.S.gold > g); assert(H.sim.retry()); assert.strictEqual(H.S.night, 5); assert(H.S.traps[0]); assert.strictEqual(H.S.hearts, H.S.maxHearts) })
T('opslaan, laden, kapotte save, reservekopie', () => {
  for (const meta of [false, true]) {
    const store = {}; let H = boot({ store, meta }); assert(!H.sim.hasSave()); H.sim.newGame(); H.sim.place(1, 'spikes'); H.sim.startNight(); H.sim._test.clearQueue(); H.S.heroes.length = 0; H.tick(1); assert.strictEqual(H.S.phase, 'reward'); const gold = H.S.gold, rel = H.S.offer?.relics[0]; if (rel) H.sim.pickRelic(rel)
    H = boot({ store, meta }); assert(H.sim.load()); assert.strictEqual(H.S.gold, gold); assert.strictEqual(H.S.phase, 'reward'); assert.strictEqual(H.S.traps[1].type, 'spikes'); if (rel) assert(H.S.relics.includes(rel)); H.sim.nextNight(); assert.strictEqual(H.S.night, 2)
    store['hats-nachtwacht-1'] = '{kapot'; H = boot({ store, meta }); assert(H.sim.hasSave() && H.sim.load()); assert(H.S.night >= 1 && H.S.traps[1])
    for (const bad of ['', 'null', '{}', '{"v":99,"S":{}}', '{"v":1,"S":{"night":3,"traps":[{"type":"gek"},{"type":"axe","lvl":77,"paid":"x"}],"gold":"veel","stars":{},"nemeses":[{"type":"x"}],"owned":null}}']) { store['hats-nachtwacht-1'] = bad; delete store['hats-nachtwacht-1-b']; H = boot({ store, meta }); const ok = H.sim.load(); if (ok) { assert.strictEqual(H.S.traps[0], null); assert.strictEqual(H.S.traps[1].lvl, 3); H.sim.skipTut(); H.sim.startNight(); H.tick(5) } else H.sim.newGame(); assert(!H.errors.length, H.errors[0]) }
  }
})
T('info bestaat voor alle vallen, helden, bazen en nachten; zwakte klopt met de regels', () => {
  const H = boot({ meta: false }); for (const t of [...H.TRAPS, ...H.HEROES, ...H.BOSSES]) { const i = H.sim.info(t); assert(i.name && i.desc && !/[—–]/.test(i.desc), t); for (const w of [...i.weak, ...i.strong]) assert(H.TRAPS.includes(w)) }
  const names = new Set(); for (let n = 1; n <= 60; n++) { const i = H.sim.nightInfo(n); names.add(i.name); assert(i.goal.text) } assert.strictEqual(names.size, 60)
  const boss = [6, 12, 18, 24, 30].map(n => H.sim.nightInfo(n).boss); assert.strictEqual(new Set(boss).size, 5); assert(!boss.includes(null))
})
T('vlaggen van relikwieën doen iets', () => {
  const mk = (id, n = 1) => { const H = lab(n, { meta: true }); H.S.relics.push(id); return H }; if (!boot().meta) return
  let H = mk('axewide'); H.put(1, 'axe'); H.go(); const a = big(H, 'peasant', { x: 190 }), b = big(H, 'peasant', { x: 130 }); b.wait = 9; H.tick(2); assert(b.hp < 500 && a.hp < b.hp)
  H = mk('portalforget'); H.put(0, 'portal'); H.go(); const p = big(H, 'peasant', { memory: [3], memT: { 3: 'axe' } }); H.tick(3); assert.strictEqual(p.memory.length, 0)
  H = mk('secondheart'); H.go(); H.S.hearts = 3; big(H, 'peasant', { x: 480, lane: 2 }).hp = 1e5; H.tick(60, () => H.log.heroEscape.length); assert.strictEqual(H.S.hearts, 3)
  H = mk('freebite'); H.go(); big(H, 'peasant', { x: 480, lane: 2 }).hp = 1e5; H.tick(1); for (let i = 0; i < 3; i++) { H.S.gloop.biteCd = 0; H.sim.bite() } assert.strictEqual(H.S.gloop.biteCd, 0)
  H = mk('bitelow'); H.go(); const q = big(H, 'peasant', { x: 480, lane: 2 }); H.tick(1); q.hp = 50; H.sim.bite(); assert.strictEqual(q.dieBy, 'bite')
  H = mk('cramped'); H.sim._test.setNight(5); assert.strictEqual(H.S.trapLimit, 7)
})

// ---------- robots ----------
const POWER = { spikes: 10, spring: 9, glue: 7, fire: 12, frost: 9, axe: 13, mimic: 11, tesla: 14, portal: 8, magnet: 8 }
const BOTS = {
  niets: { react: 9, idle: true }, prikkers: { react: .9, only: ['spikes'], bite: .35, stay: true }, thuis: { react: .3, bite: 1, smart: .6, lever: 1, move: 1, haz: .9, miss: .05, orders: true, stay: true }, zonderval: { react: .2, bite: 1, smart: 1, lever: 1, move: 1, haz: .9, miss: .05, dodge: .7, only: ['spikes'], notrap: true },
  redelijk: { react: .9, bite: .55, smart: .6, lever: .5, move: .8, haz: .4, miss: .25, dodge: .25, reach: 300 }, goed: { boost: 1, reach: 260, dodge: .7, react: .2, bite: 1, smart: .6, lever: 1, move: 1, haz: .9, miss: .05, orders: true }
}
BOTS.zelfde = { ...BOTS.goed, move: 0 } // laat zijn vallen altijd staan
if (process.env.BOT) Object.assign(BOTS.goed, JSON.parse(process.env.BOT))
for (const t of Object.keys(POWER)) BOTS['alleen_' + t] = { ...BOTS.redelijk, only: [t] }
function prep(H, b, rnd) {
  const S = H.S, m = H.sim; if (b.idle) return m.skipTut()
  if (S.tut?.must) m.skipTut()
  if (b.smart) for (const id of ['heart', 'whet', 'whet', 'whet']) { const it = m.shop().find(x => x.id === id); if (it.ok && S.gold > it.cost * (b.orders ? 2 : 3)) m.buy(id) }
  const info = Object.fromEntries(H.HEROES.concat(H.BOSSES).map(k => [k, m.info(k)]))
  const val = t => { let v = 0; for (const p of S.preview) { const i = info[p.type], w = (p.boss ? 5 : 1); v += w * (p.type === 'ghost' && !['fire', 'frost', 'tesla'].includes(t) ? 0 : i.strong.includes(t) ? .3 : i.weak.includes(t) ? 1.6 : 1) } const have = S.traps.filter(x => x && x.type === t).length; return POWER[t] * (b.smart * v / S.preview.length + (1 - b.smart)) * Math.pow(.62, have) * (.85 + rnd() * .3) }
  if (b.notrap) { if (!S.traps.some(Boolean)) m.place(0, 'spikes'); return }
  const types = () => S.unlocked.filter(t => !b.only || b.only.includes(t)), ln = S.lanesOpen
  const free = () => { const n = [0, 0, 0]; S.traps.forEach((t, i) => { if (t) n[Math.floor(i / 5)]++ }); const a = []; for (let i = 0; i < ln * 5; i++) if (!S.traps[i]) a.push(i); return a.sort((x, y) => { const p = l => ln === 1 ? 0 : l === 0 && n[0] < 5 ? n[0] - 3 : l === 1 && n[1] < 5 ? n[1] - 2 : n[l]; return p(Math.floor(x / 5)) - p(Math.floor(y / 5)) || rnd() - .5 }) }
  if (rnd() < b.move) for (const p of S.preview) if (p.visits) for (const s of p.memory) { const t = S.traps[s]; if (t) { const f = free()[0]; if (f !== undefined) m.move(s, f); else { const o = (s + 7) % (ln * 5); if (S.traps[o]?.type !== t.type) m.move(s, o) } } }
  for (let k = 0; k < 40; k++) {
    const n = S.traps.filter(Boolean).length, f = free(), best = types().map(t => [val(t), t]).sort((x, y) => y[0] - x[0])
    if (n < S.trapLimit && f.length) { const c = best.find(x => m.cost(x[1]) <= S.gold); if (!c || (c[0] < best[0][0] * .5 && n > 4 && !b.only)) break; let slot = f[0]; if (b.orders) slot = order(S, c[1], f) ?? slot; if (!m.place(slot, c[1])) break; continue }
    const up = S.traps.filter(t => t && t.lvl < 3).map(t => [val(t.type) / m.upCost(t.slot) / t.lvl ** .3, t.slot]).sort((x, y) => y[0] - x[0])[0]
    const worst = S.traps.filter(t => t && t.lvl === 1).map(t => [val(t.type), t.slot]).sort((x, y) => x[0] - y[0])[0]
    if (worst && best.length && best[0][0] > worst[0] * 1.9 && m.canPlace(worst[1], best[0][1]) === null) { m.place(worst[1], best[0][1]); continue }
    if (up && m.upCost(up[1]) <= S.gold) { m.upgrade(up[1]); continue } break
  }
}
function order(S, type, free) { const pairs = { fire: 'glue', axe: 'frost', spring: null }, want = pairs[type]; for (const f of free) { const l = f % 5 && S.traps[f - 1], r = f % 5 < 4 && S.traps[f + 1]; if (want && l?.type === want) return f; if (type === 'spring' && l && l.type !== 'spring') return f; if (type === 'glue' && r?.type === 'fire' || type === 'frost' && r?.type === 'axe') return f } }
function act(H, b, rnd) {
  const S = H.S, m = H.sim, g = S.gloop
  if (S.tut?.id === 'bite') m.bite(); if (S.tut?.id === 'lever') m.setRoute(1 - S.route)
  if (rnd() < (b.miss || 0)) return
  const live = S.heroes.filter(h => h.hp > 0 && h.state !== 'dying' && h.state !== 'eaten'), hall = live.filter(h => h.seg === 'hall' || h.seg === 'ladder'), same = h => Math.abs((h.seg === 'lane' ? H.LANES[h.lane] : h.y) - g.y) < 20
  // lopen: ga naar wie het verst is, blijf op armlengte, ontwijk de klap
  if (!b.stay && !g.ooze && g.stun <= 0) {
    const danger = live.find(h => h.wind > 0 && h.wind < .5 && same(h) && Math.abs(h.x - g.x) < 46)
    if (danger && rnd() < b.dodge) { const s = Math.sign(g.x - danger.x) || 1, x = g.x + s * 60; if (x > 80 && x < (g.lane === 2 ? 625 : 478)) m.goTo(x, g.lane); else m.ooze(g.lane ? -1 : 1) }
    else if (!danger) {
      const pr = h => (h.loot ? 2000 : 0) + (h.seg === 'hall' ? 1000 : h.seg === 'ladder' ? 900 : h.seg === 'lane' ? h.x : -1e4), t = live.filter(h => pr(h) > (b.reach || 200)).sort((x, y) => pr(y) - pr(x))[0]
      if (t) { const l = t.seg === 'lane' ? t.lane : 2, side = t.x > 560 ? -1 : 1, x = t.x + side * 48; if (g.lane !== l || Math.abs(t.x - g.x) > 56 || Math.abs(t.x - g.x) < 34) m.goTo(x, l) } else { const l = S.lanesOpen > 2 || S.route < 2 ? S.route : 0, w = b.boost && S.traps.filter(t => t && t.cd > .4 && Math.floor(t.slot / 5) === l).sort((x, y) => y.cd - x.cd)[0]; m.goTo(w ? H.COLS[w.slot % 5] : S.lanesOpen > 1 ? 440 : 470, S.route) }
    }
  }
  if (g.biteCd <= 0 && live.some(h => same(h) && h.seg !== 'ground' && h.seg !== 'shaft' && Math.abs(h.x - g.x) < 60) && rnd() < b.bite) m.bite()
  if (b.only && !b.smart) return
  if (g.slamCd <= 0 && live.filter(h => same(h) && h.seg !== 'shaft' && Math.abs(h.x - g.x) < 100).length >= 2 && rnd() < b.bite) m.slam()
  if (g.spitCd <= 0) { const t = live.find(h => h.loot && h.seg !== 'ground') || (rnd() < .3 && live.find(h => h.seg === 'lane' && h.x > 250)); if (t && rnd() < b.bite) m.spit(t.x, t.y - 10) }
  if (S.hazCtl?.ready && rnd() < b.haz) { if (S.hazCtl.kind === 'lava') { const n = [0, 0, 0]; for (const h of S.heroes) if (h.seg === 'lane') n[h.lane]++; const k = n.indexOf(Math.max(...n)); if (n[k] >= 2) m.useHazard(k) } else if (S.heroes.some(h => h.seg === 'lane' && h.lane === S.hazard.lane && Math.abs(h.x - H.slotPos(S.hazard.slot).x) < 60)) m.useHazard() }
  if (S.lanesOpen > 1 && rnd() < b.lever && S.heroes.some(h => h.seg === 'ground' && !h.loot || h.seg === 'shaft' && !h.loot && h.y < 150)) {
    const h = S.heroes.filter(h => !h.loot && (h.seg === 'ground' || h.seg === 'shaft')).pop(), i = m.info(h.type); let best = S.route, bv = -1
    for (let l = 0; l < S.lanesOpen; l++) { let v = l === S.route ? .01 : 0; for (let c = 0; c < 5; c++) { const t = S.traps[l * 5 + c]; if (t && t.cd < 3 && !h.memory.includes(t.slot)) v += POWER[t.type] * t.lvl * (i.strong.includes(t.type) ? .2 : i.weak.includes(t.type) ? 1.6 : 1) * (1 - b.smart * 0) } if (v > bv) { bv = v; best = l } }
    m.setRoute(best)
  }
}
function play(name, seed, { nights = 30, meta = true, maxTry = 5, probe } = {}) {
  const b = BOTS[name], H = boot({ seed, meta }), rnd = H.rng(seed * 977 + 5), rows = []; H.probe = probe; H.sim.newGame(); H.S.seed = seed * 7331
  let fails = 0
  while (H.S.night <= nights) {
    const S = H.S; if (S.phase === 'prep') { prep(H, b, rnd); assert(H.sim.startNight(), 'start'); let peak = 0, k = 0; for (const e in H.log) H.log[e].length = 0; const g0 = S.gold
      while (S.phase === 'night') { H.t += DT; H.sim.update(DT); k += DT; if (k > b.react) { k = 0; if (S.heroes.length > peak) peak = S.heroes.length; if (!b.idle) act(H, b, rnd); else if (S.tut?.freeze) H.sim.skipTut() } if (S.t > 400) throw Error('nacht ' + S.night + ' stopt niet, ' + name) }
      const r = rows[S.night - 1] ||= { first: S.phase !== 'over', tries: 0 }; r.tries++
      if (H.probe) H.probe(H, S)
      Object.assign(r, { t: S.t, gold: S.gold, lost: S.run.heartsLost, stars: S.result.stars, peak, combos: S.run.comboN, n: S.waveTotal, g0, esc: S.run.escapes, steals: S.run.steals, smacks: S.run.smacks || 0, bitep: 100 * (H.log.heroDeath.filter(d => ['bite', 'slam', 'spit'].includes(d.by)).length) / Math.max(1, H.log.heroDeath.length) })
      if (S.phase === 'over') { if (++fails >= maxTry) { r.stuck = true; break } H.sim.retry(); continue } fails = 0
      if (S.offer) H.sim.pickRelic(b.idle ? S.offer.relics[0] : S.offer.relics[Math.floor(rnd() * S.offer.relics.length)])
      if (H.meta && !b.idle && !b.only) for (const k of H.meta.skills) if (H.meta.essence >= k.cost(H.meta.skillLvl(k.id))) H.meta.buySkill(k.id)
      if (H.meta && !b.idle && !b.only) { let i = 0; for (const id of ['h_kingpip', 'h_frostqueen', 'h_hatmaker', 'h_archmage', 'h_ninja', 'h_barbarian', 'h_thief', 'h_knight']) if (S.owned[id] && i < 3) H.meta.equip(id, i++) }
    } else if (!H.sim.nextNight()) throw Error('vast in ' + S.phase)
  }
  assert(!H.errors.length, H.errors[0]); return rows
}
function table(name, seeds, o) {
  const all = []; for (let s = 1; s <= seeds; s++) all.push(play(name, s, o))
  const avg = (n, k) => { const a = all.map(r => r[n]).filter(Boolean); return a.reduce((s, r) => s + (+r[k] || 0), 0) / a.length }
  const N = Math.max(...all.map(r => r.length)), out = []
  for (let n = 0; n < N; n++) { const a = all.filter(r => r[n]); out.push([n + 1, a.length, Math.round(100 * avg(n, 'first')), avg(n, 'tries').toFixed(1), avg(n, 'lost').toFixed(1), avg(n, 'stars').toFixed(1), Math.round(avg(n, 'g0')), Math.round(avg(n, 'gold')), Math.round(avg(n, 't')), Math.max(...a.map(r => r[n].peak)), avg(n, 'combos').toFixed(1), avg(n, 'n').toFixed(0), Math.round(avg(n, 'bitep'))]) }
  const stuck = all.map(r => r.at(-1).stuck ? r.length : r.length + '+'); return { out, stuck }
}
function robots(seeds, names, o) {
  for (const n of names) { const t0 = Date.now(), { out, stuck } = table(n, seeds, o); console.log('\n== ' + n + (o.meta ? '' : ' (zonder meta)') + ' == eindstand per zaad (+ = niet vast): ' + stuck.join(' ') + '  [' + ((Date.now() - t0) / 1000).toFixed(1) + ' s]'); console.log('nacht spelers eerste% pogingen harten- sterren over  goudna duur  piek combo helden gloop%'); for (const r of out) console.log(r.map(x => String(x).padStart(7)).join('')) }
}
// kort: node test/sim.js kort 1-8 goed,redelijk  speelt elk zaad in een eigen proces en telt per hoofdstuk op (ook geschikt voor proeven: K='{"bite":3}' ervoor)
function brief(range, names) {
  const { spawn } = require('child_process'), [a, z = a] = String(range).split('-').map(Number), jobs = []; for (const n of names) for (let s = a; s <= z; s++) jobs.push([n, s])
  const all = {}, next = () => { const j = jobs.shift(); if (!j) return; const c = spawn(process.execPath, [__filename, 'een', j[1], j[0]], { env: process.env }); let o = ''; c.stdout.on('data', d => o += d); c.stderr.on('data', d => o += d); const k = setTimeout(() => c.kill(), 55e3); c.on('close', () => { clearTimeout(k); try { (all[j[0]] ||= []).push(JSON.parse(o)) } catch { console.log('MISLUKT', j.join(' '), o.slice(0, 300) || 'te lang') } next() }) }
  for (let i = 0; i < 4; i++) next()
  process.on('exit', () => { for (const n of names) if (all[n]) report(n, all[n]) })
}
function report(name, all) {
  const m = (a, k) => a.length ? a.reduce((s, r) => s + +r[k], 0) / a.length : NaN, f = (x, d = 0) => x.toFixed(d).padStart(5), N = all.flat(), nb = all.flatMap(r => r.filter((_, i) => i % 6 !== 5)), bs = all.flatMap(r => r.filter((_, i) => i % 6 === 5))
  console.log(`== ${name}: eerste keer goed gewoon ${f(100 * m(nb, 'first'))}% baas ${f(100 * m(bs, 'first'))}% gloop ${f(m(N, 'bitep'))}% duur ${f(m(N, 't'))} einde ` + all.map(r => r.at(-1).stuck ? r.length : r.length + '+').join(' '))
  for (let c = 0; c < 5; c++) { const R = all.flatMap(r => r.slice(c * 6, c * 6 + 5)).filter(Boolean), B = all.map(r => r[c * 6 + 5]).filter(Boolean); if (R.length) console.log(` h${c + 1} gewoon ${f(100 * m(R, 'first'))}% baas ${f(100 * m(B, 'first'))}% pog ${f(m(R, 'tries'), 1)}${f(m(B, 'tries'), 1)} max ${Math.max(...R.concat(B).map(r => r.tries))} gloop ${f(m(R, 'bitep'))}${f(m(B, 'bitep'))} duur ${f(m(R, 't'))}${f(m(B, 't'))} goud ${f(m(R, 'g0'))} >${f(m(R, 'gold'))} harten- ${f(m(R, 'lost'), 1)} klap ${f(m(R, 'smacks'), 1)}  per nacht% ` + [0, 1, 2, 3, 4, 5].map(i => { const a = all.map(r => r[c * 6 + i]).filter(Boolean); return a.length ? Math.round(100 * m(a, 'first')) : '-' }).join(' ')) }
}
const [, , what = 'alles', seeds = '10', bots = 'niets,prikkers,redelijk,goed', nm] = require.main === module ? process.argv : [0, 0, 'module']
if (what === 'module') { /* alleen inladen */ } else if (what === 'een') console.log(JSON.stringify(Array.from(play(bots, +seeds), r => r))) 
else if (what === 'kort') brief(seeds, bots.split(','))
else if (what !== 'robots') { let bad = 0; for (const [n, f] of Object.entries(tests)) try { f() } catch (e) { bad++; console.log('FOUT ' + n + ': ' + (e.stack || e).split('\n').slice(0, 5).join('\n   ')) } console.log((Object.keys(tests).length - bad) + ' van ' + Object.keys(tests).length + ' regeltests goed'); if (bad) process.exitCode = 1 }
if (!/regels|kort|een|module/.test(what)) robots(+seeds, bots.split(','), { meta: nm !== 'geenmeta' })
module.exports = { boot, play }
