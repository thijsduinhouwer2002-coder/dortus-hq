'use strict'
// Test van de baasgevechten zonder browser. node test/baas.js [zaden]
// Drie robots: 'ontwijkt' reageert op wat er op de vloer te zien is, 'staat' doet niets, 'lokt' ontwijkt en staat achter een val.
const fs = require('fs'), assert = require('assert'), DT = 1 / 30
const readOld = fs.readFileSync
fs.readFileSync = function (f, ...a) { const s = readOld.call(fs, f, ...a); return String(f).endsWith('/90-sim.js') ? 'if (!H.bossai) {' + readOld.call(fs, String(f).replace('90-sim.js', '89-bossai.js'), 'utf8') + ';H.bossai.init() }\n' + s : s }
const N = +(process.argv[2] || 12), argv = process.argv; process.argv = [argv[0], argv[1], 'robots', '0', '', '']; const log = console.log; console.log = () => {}
const { boot, play } = require('./sim.js'); console.log = log; process.argv = argv
const BOSS = { kingpip: 6, archmage: 12, frostqueen: 18, baronember: 24, hatmaker: 30 }

function arena(type, seed, { traps = [], x, lane = 1, hp = 0, home = false } = {}) {
  const H = boot({ meta: false, seed }); H.sim.newGame(); H.sim.skipTut(); H.sim._test.setNight(BOSS[type]); H.sim.skipTut(); H.S.seed = seed * 7331
  H.S.gold = 1e5; H.S.unlocked = H.TRAPS.slice(); H.S.trapLimit = 15; H.sim._test.clearQueue(); for (const [s, t, l] of traps) { H.S.trapLimit = 15; assert(H.sim.place(s, t), 'val'); for (let i = 1; i < (l || 1); i++) H.sim.upgrade(s) }
  H.sim.startNight(); H.sim._test.clearQueue(); H.S.hearts = H.S.maxHearts = 50; H.S.gloop.hats = Array(10).fill('h_peasant'); if (!home) Object.assign(H.S.gloop, { lane, x: 330, y: H.LANES[lane] }); H.S.route = lane
  H.ev = []; for (const e of ['bossMove', 'bossOpen', 'gloopHit', 'bossDeath', 'nightEnd', 'heroEscape', 'heroSwing', 'bossTrick']) H.on(e, d => H.ev.push({ e, t: H.S.t, ...d }))
  H.boss = H.sim._test.spawn(type, x === undefined ? {} : { x, lane }); if (hp) H.boss.hp = H.boss.maxHp = hp; return H
}
// wat de speler op de vloer ziet: vaste plekken {lane,x,r,t} en dingen die aan komen vegen {lane,x,dir,v}
function see(H) {
  const T = H.bossai._test, S = H.S, g = S.gloop, spots = [], sweeps = []
  for (const p of T.P()) {
    if (p.k === 'rune' && p.t < p.w + .15) spots.push({ lane: p.lane, x: p.x, r: 25, t: p.w - p.t }); if (p.k === 'icicle') spots.push({ lane: p.lane, x: p.x, r: 18, t: p.w + .15 - p.t }); if (p.k === 'bomb') spots.push({ lane: p.lane, x: p.x1, r: 31, t: p.w + .5 - p.t })
    if (p.k === 'crown') sweeps.push({ lane: p.lane, x: p.x, r: 17, v: p.v || 1 }); if (p.k === 'wave') sweeps.push({ lane: p.lane, x: p.x, r: 17, v: p.dir * 168 })
    if (p.k === 'book' && Math.abs(p.y - g.y + 12) < 40) spots.push({ lane: g.lane, x: p.x + p.vx * .3, r: 30, t: Math.max(0, Math.hypot(p.x - g.x, p.y - g.y + 12) - 15) / 60 })
  }
  for (const h of S.heroes) {
    const l = h.seg === 'hall' ? 2 : h.lane, a = h.ai?.act; if (h.wind > 0) spots.push({ lane: l, x: h.x, r: 62, t: h.wind }); if (!a || h.hp <= 0) continue
    if (a.D.dash && a.ph === 'go') sweeps.push({ lane: a.lane, x: h.x, r: 26, v: a.dir * 230, end: a.x1 }); if (a.k === 'blink' && a.ph === 'warn') spots.push({ lane: a.lane, x: a.x1, r: 36, t: a.w - a.t }); if (a.k === 'stomp' && a.ph === 'go') spots.push({ lane: a.lane, x: a.x, r: 53, t: 1.95 - a.t }); if (a.k === 'suck') spots.push({ lane: a.lane, x: h.x + a.dir * 90, r: 105, t: .4 })
  }
  return { spots, sweeps }
}
function dodger(H, m, rnd) { // kijkt vijf keer per seconde, zoals een mens
  const S = H.S, g = S.gloop, sim = H.sim; m.k = (m.k || 0) + DT; if (m.k < .2) return; m.k = rnd() * .06; if (g.ooze || g.stun > 0 || S.phase !== 'night') return
  const { spots, sweeps } = see(H), lo = l => l === 2 && S.lanesOpen < 3 ? 506 : 82, hi = l => l === 2 ? 622 : 474
  const bad = (l, x, tmax = 1.4) => spots.some(s => s.lane === l && s.t < tmax && Math.abs(s.x - x) < s.r + 3), lanes = S.lanesOpen > 2 ? [0, 1, 2] : [0, 1, 2]
  const swept = l => sweeps.some(s => s.lane === l && (g.x - s.x) * Math.sign(s.v) > -20 && (Math.abs(g.x - s.x) - s.r) / Math.max(60, Math.abs(s.v)) < .42 && !(s.end !== undefined && (g.x - s.end) * Math.sign(s.v) > s.r + 4))
  const drip = () => { const i = lanes.indexOf(g.lane), o = [1, -1].filter(d => lanes[i + d] !== undefined).sort((a, b) => (bad(lanes[i + a], g.x, .8) || swept(lanes[i + a])) - (bad(lanes[i + b], g.x, .8) || swept(lanes[i + b]))); return o.length && sim.ooze(o[0]) }
  if (g.biteCd <= 0 && H.bossai._test.P().some(p => p.k === 'book' && Math.abs(p.x - g.x) < 50 && Math.abs(p.y - g.y + 12) < 28)) sim.bite()
  if (swept(g.lane)) return void drip()
  const now = spots.filter(s => s.lane === g.lane && Math.abs(s.x - g.x) < s.r + 3); if (now.length) {
    let best = null; for (let d = 0; d < 190 && best === null; d += 8) for (const s of [-1, 1]) { const x = g.x + s * d; if (best === null && x > lo(g.lane) && x < hi(g.lane) && !bad(g.lane, x)) best = x }
    const t = Math.min(...now.map(s => s.t)); if (best !== null && t > .4 && spots.some(s => s.lane === g.lane && s.t < .3 && !now.includes(s) && (s.x - g.x) * (s.x - best) < 0)) { g.to = null; return } // eerst laten knallen, dan lopen
    if (best !== null && Math.abs(best - g.x) / 125 < t) return void sim.goTo(best, g.lane); if (t < .36) return void drip(); if (best !== null) return void sim.goTo(best, g.lane); return
  }
  m.home = (m.home ?? 0) + 1; const h = H.boss, l = h.seg === 'lane' ? h.lane : h.seg === 'hall' ? 2 : m.lane ?? g.lane // anders: op afstand bij de baas in de buurt blijven
  const want = H.clamp(h.x + (l === 2 && h.x > 510 ? -110 : 110), lo(l), l < 2 && h.x > 380 ? 484 : hi(l)); // loopt niet dwars door de baas heen if (!g.to && (g.lane !== l || Math.abs(g.x - want) > 34) && !bad(l, want) && !sweeps.some(s => s.lane === l)) sim.goTo(want, l)
}
function fight(type, seed, robot, o = {}) {
  const H = arena(type, seed, o), rnd = H.rng(seed * 77), m = {}; let born = 0
  for (let t = 0; t < 130 && H.S.phase === 'night'; t += DT) {
    H.t += DT; if (robot !== 'staat') dodger(H, m, rnd); if (robot === 'lokt') { const g = H.S.gloop; if (H.boss.open > 0 && g.biteCd <= 0) { if (Math.abs(g.x - H.boss.x) > 50) H.sim.goTo(H.boss.x + 40, H.boss.seg === 'hall' ? 2 : H.boss.lane); H.sim.bite() } }
    if (type === 'hatmaker' && o.hp && H.boss.hp > 0) H.boss.hp -= H.boss.maxHp * .017 * DT // zodat alle drie de fasen langskomen
    H.sim.update(DT); const b = H.boss, g = H.S.gloop; assert(Number.isFinite(b.x + b.y + b.hp + g.x + g.y), 'getal kapot'); assert(b.y > 0 || b.ai?.up || H.S.phase !== 'night', 'baas buiten beeld')
  }
  assert(!H.errors.length, H.errors[0]); assert.notStrictEqual(H.S.phase, 'night', type + ' stopt niet'); assert.strictEqual(H.bossai._test.P().length, 0, 'er vliegt nog iets'); assert(H.ev.filter(e => e.e === 'bossDeath').length + H.ev.filter(e => e.e === 'heroEscape' && e.h.boss).length === 1, 'baas eindigt niet precies een keer')
  assert(!H.S.drops.length); const hits = H.ev.filter(e => e.e === 'gloopHit').length; return { H, hits, t: H.S.t, dead: H.ev.some(e => e.e === 'bossDeath'), moves: H.ev.filter(e => e.e === 'bossMove' && e.phase === 'warn').map(e => e.kind), hats: H.S.gloop.hats.length, trips: H.ev.filter(e => e.e === 'bossOpen' && e.why === 'trip').length }
}
module.exports = { arena, fight, play, boot, see, dodger }
if (require.main !== module) return

let bad = 0; const T = (n, f) => { try { f() } catch (e) { bad++; console.log('FOUT ' + n + ': ' + (e.stack || e).split('\n').slice(0, 4).join('\n   ')) } }
const avg = a => a.reduce((x, y) => x + y, 0) / a.length
console.log('baas          robot     raak gem (min-max)  duur gem/max  aanvallen')
for (const type of Object.keys(BOSS)) {
  const res = {}
  for (const robot of ['ontwijkt', 'staat']) T(type + ' ' + robot, () => {
    const r = []; for (let s = 1; s <= N; s++) r.push(fight(type, s, robot, { hp: 1e6 })); res[robot] = r; const h = r.map(x => x.hits)
    const c = {}; r.forEach(x => x.moves.forEach(k => { c[k] = (c[k] || 0) + 1 / N })); console.log(type.padEnd(13), robot.padEnd(9), avg(h).toFixed(1).padStart(5), '(' + Math.min(...h) + '-' + Math.max(...h) + ')', '   ', avg(r.map(x => x.t)).toFixed(0) + ' / ' + Math.max(...r.map(x => x.t)).toFixed(0), '   ', Object.entries(c).map(([k, v]) => k + ' ' + v.toFixed(1)).join(', '))
    assert(Math.max(...r.map(x => x.t)) <= 90, 'langer dan 90 s'); assert(r.every(x => x.hats >= 10), 'hoeden kwijt: ' + r.map(x => x.hats))
    if (robot === 'ontwijkt') assert(Math.max(...h) <= 2, 'te vaak geraakt'); else assert(avg(h) >= 4, 'stilstaan is te veilig')
  })
}
T('elke aanval waarschuwt minstens 0,7 s', () => { const H = boot({ meta: false }); for (const [k, a] of Object.entries(H.bossai._test.A)) assert(a.warn >= .7, k) })
T('wie open staat krijgt meer schade, en gaat precies een keer dood', () => {
  const H = arena('kingpip', 1, { x: 200 }); H.boss.hp = 40; H.tick(.1); H.boss.open = 2; Object.assign(H.S.gloop, { x: 230 }); const hp = H.boss.hp; H.sim.bite(); const d = hp - H.boss.hp; assert(Math.abs(d / H.sim.biteDmg - 1.6) < .01, d / H.sim.biteDmg)
  H.boss.hp = 3; H.S.gloop.biteCd = 0; H.sim.bite(); assert.strictEqual(H.ev.filter(e => e.e === 'bossDeath').length, 1); H.tick(4); assert.strictEqual(H.S.stats.bossKills, 1)
})
T('Pip struikelt over prikkers', () => { const H = arena('kingpip', 1, { x: 90, traps: [[6, 'spikes']] }); H.boss.hp = H.boss.maxHp = 1e4; Object.assign(H.S.gloop, { x: 270 }); H.tick(6, () => H.ev.some(e => e.e === 'bossOpen')); const o = H.ev.find(e => e.e === 'bossOpen'); assert.strictEqual(o.why, 'trip'); assert.strictEqual(o.d, 3) })
T('spugen breekt een aanval af', () => { const H = arena('archmage', 1, { x: 150 }); H.tick(5, () => H.boss.ai?.act); H.sim.spit(H.boss.x, H.boss.y - 10); H.tick(.5); assert(!H.boss.ai.act && H.boss.open > 0) })
T('elke val op elk vak onder elke baas: eindigt altijd', () => { for (const type of Object.keys(BOSS)) for (const t of ['spikes', 'spring', 'glue', 'fire', 'frost', 'axe', 'mimic', 'tesla', 'portal', 'magnet']) { const r = fight(type, 3, 'ontwijkt', { hp: 1e6, traps: [5, 6, 7, 8, 9].map(s => [s, t]) }); assert(r.t <= 90, type + ' ' + t + ' ' + r.t) } })
T('opruimen midden in elke aanval: dood, verloren nacht, nieuw spel', () => {
  for (const type of Object.keys(BOSS)) for (const how of ['dood', 'verlies', 'nieuw']) for (let s = 0; s < 14; s++) {
    const H = arena(type, s + 1, { x: 200, hp: 1e6 }); H.tick(1.3 + s * 1.7); if (type === 'hatmaker' && s > 5) { H.boss.hp = 2e5; H.tick(3 + s) }
    if (H.S.phase !== 'night') continue; if (how === 'dood') { H.boss.st.burn = 1; H.boss.burnDps = 1e9; H.tick(.2) } else if (how === 'verlies') H.sim._test.finish(false); else { H.sim.newGame(); H.sim.skipTut(); H.tick(.2); H.sim.place(1, 'spikes'); H.sim.startNight() }
    assert.strictEqual(H.bossai._test.P().length, 0, type + how); H.tick(12); assert(!H.errors.length, H.errors[0]); if (how === 'dood') { assert.strictEqual(H.S.stats.bossKills, 1); assert.notStrictEqual(H.S.phase, 'night') } }
})
T('lokken loont: met een val tussen jullie in verliest de baas veel meer leven', () => {
  let lok = 0, niet = 0; const dmg = r => 1 - Math.max(0, r.H.boss.hp) / r.H.boss.maxHp; for (const type of Object.keys(BOSS)) for (let s = 1; s <= 4; s++) { const o = { traps: [[6, 'spikes', 2], [7, 'axe', 2], [8, 'tesla', 2]] }; const a = fight(type, s, 'lokt', o), b = fight(type, s, 'staat', { ...o, home: true }); lok += dmg(a) / 20; niet += dmg(b) / 20 }
  console.log('leven eraf met drie vallen: lokt en hapt ' + (lok * 100).toFixed(0) + '%, Gloop blijft op de troon ' + (niet * 100).toFixed(0) + '%'); assert(lok > niet * 1.5)
})
console.log(bad ? bad + ' fout' : 'alles goed'); process.exitCode = bad ? 1 : 0
