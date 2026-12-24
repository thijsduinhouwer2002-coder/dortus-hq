'use strict'
// node test/meta.js : test H.meta zonder browser
const vm = require('vm'), fs = require('fs'), path = require('path'), assert = require('assert')
const errs = []
const boot = (lang = 'nl') => {
  const w = { navigator: { language: lang }, location: { search: '' }, URLSearchParams, document: {}, console: { ...console, error: (...a) => { errs.push(a.map(String).join(' ')) } } }
  w.window = w; vm.createContext(w)
  for (const f of ['00-core.js', '80-meta.js']) vm.runInContext(fs.readFileSync(path.join(__dirname, '../src', f), 'utf8'), w, { filename: f })
  const H = vm.runInContext('H', w); H.meta.init(); return H
}
const state = (o = {}) => ({ phase: 'night', night: 1, t: 0, gold: 60, hearts: 5, maxHearts: 5, lanesOpen: 1, route: 0, trapLimit: 5, traps: Array(15).fill(null), heroes: [], gloop: { hats: [] }, relics: [], owned: {}, unlocked: ['spikes', 'spring'], nemeses: [], stats: {}, stars: [], ...o })
const J = x => JSON.parse(JSON.stringify(x))
const ok = (n, f) => { f(); console.log('ok  ' + n) }
const H = boot(), M = H.meta, D = M._defs
const NAMES = [...Object.keys(D.MUL), ...Object.keys(D.ADD)]
const src = fs.readFileSync(path.join(__dirname, '../src/80-meta.js'), 'utf8')
const flagsDoc = [...src.split('=== MODS ===')[0].matchAll(/^ (flag_\w+)/gm)].map(m => m[1])

ok('aantallen en unieke ids', () => {
  assert(M.relicIds.length >= 40); assert.equal(new Set(M.relicIds).size, D.R.length)
  for (const r of ['common', 'rare', 'legendary']) assert(M.relicIds.some(i => M.relic(i).rarity === r), r)
  assert.equal(M.skills.length, 24); assert.equal(new Set(M.skills.map(s => s.id)).size, 24)
  assert(D.Q.length >= 40); assert.equal(new Set(D.Q.map(q => q[0])).size, D.Q.length)
  assert.equal(M.achievements.length, 30); assert.equal(new Set(D.A.map(q => q[0])).size, 30); assert.equal(M.mutators.length, 5)
})
ok('hoeden: precies de 40 uit H.HATS', () => { assert.deepEqual(D.HATS.map(h => h[0]).sort(), J(H.HATS).sort()); assert.equal(D.HATS.length, 40); for (const s of M.sets) for (const h of s.hats) assert(H.HATS.includes(h), h); for (const a of M.achievements) if (a.reward.hat) assert(H.HATS.includes(a.reward.hat)) })
ok('elke mod en vlag bestaat en staat beschreven', () => {
  const used = new Set()
  const chk = (m, w) => { for (const k in m) { if (k.startsWith('flag_')) { used.add(k); assert(flagsDoc.includes(k), k) } else assert(NAMES.includes(k), w + ' ' + k); assert(Number.isFinite(typeof m[k] === 'function' ? m[k](1) : m[k])) } }
  for (const i of M.relicIds) { const r = M.relic(i); chk(r.mods, i); chk(r.dyn, i); assert(!r.trap || H.TRAPS.includes(r.trap)); assert(Object.keys(r.mods).length || r.dyn) }
  for (const s of M.skills) { chk(s.mods, s.id); chk(s.dyn, s.id) }
  for (const h of D.HATS) chk(h[4], h[0]); for (const s of M.sets) chk(s.bonus, s.id); for (const m of M.mutators) chk(m.mods, m.id)
  assert.deepEqual([...used].sort(), [...flagsDoc].sort()); assert(flagsDoc.length <= 16)
})
ok('vaardigheden: allemaal bereikbaar, in het vlak, los van elkaar', () => {
  const got = new Set(); let n; do { n = got.size; for (const s of M.skills) if (s.needs.every(x => got.has(x))) got.add(s.id) } while (got.size > n)
  assert.equal(got.size, 24)
  for (const a of M.skills) { assert(a.x > 0 && a.x < 1 && a.y > 0 && a.y < 1); for (const b of M.skills) if (a !== b) assert(Math.hypot(a.x - b.x, a.y - b.y) > .08) }
  assert.equal(M.buySkill('molar'), false); M.essence = 1e6; const t0 = M.essence
  for (let r = 0; r < 5; r++) for (const s of M.skills) while (M.buySkill(s.id)) assert(s.cost(9) > 0)
  for (const s of M.skills) assert.equal(M.skillLvl(s.id), s.max, s.id)
  const total = t0 - M.essence; console.log('    hele boom kost ' + total + ' essence'); assert(total > 500 && total < 1500)
})
ok('alles op max: mod() eindig en binnen de grenzen', () => {
  H.S = state({ relics: [...M.relicIds], hearts: 1, gold: 1e9, gloop: { hats: Array(500).fill('cone') }, unlocked: [...H.TRAPS] })
  for (const h of H.HATS) for (let i = 0; i < 15; i++) H.emit('hatGet', { id: h })
  assert(M.sets.filter(s => !s.worn).every(s => s.active)); M.startDaily()
  for (const e of ['nightStart', 'slam', 'combo', 'route', 'spit', 'heroSteal']) H.emit(e, {}); H.emit('bite', { hit: true })
  for (let a = 0; a < 38; a++) {
    for (let i = 0; i < 3; i++) M.equip(H.HATS[a + i], i)
    for (const n of NAMES) { const v = M.mod(n), l = D.MUL[n] || D.ADD[n]; assert(Number.isFinite(v) && v >= l[0] && v <= l[1], n + v) }
  }
  for (const f of flagsDoc) assert.equal(M.mod(f), 1); assert.equal(M.mod('flag_onzin'), 0); assert.equal(M.mod('combo_onzin'), 0); assert.equal(M.mod('onzin'), 1); assert.equal(M.mod('constructor'), 1); assert.equal(M.mod('__proto__'), 1)
  H.S.gold = NaN; H.S.traps = null; H.S.gloop = null; H.S.relics.push('weg', null); for (const n of NAMES) assert(Number.isFinite(M.mod(n)), n)
  const t = process.hrtime.bigint(); for (let i = 0; i < 1e5; i++) M.mod('dmgAll'); const us = Number(process.hrtime.bigint() - t) / 1e8; console.log('    mod() kost ' + us.toFixed(2) + ' microseconde'); assert(us < 5)
})
ok('leeg profiel is neutraal, ook zonder H.S', () => { M.endDaily(); M.reset(); for (const s of [undefined, state()]) { H.S = s; for (const n of NAMES) assert.equal(M.mod(n), D.MUL[n] ? 1 : 0, n) } })
ok('elk relikwie verandert echt iets', () => {
  const S = H.S = state({ hearts: 1, gold: 200, gloop: { hats: ['cone'] }, relics: [] }); H.emit('nightStart', {})
  for (const e of ['slam', 'combo', 'route', 'spit', 'heroSteal']) H.emit(e, {}); H.emit('bite', { hit: true })
  const all = [...NAMES, ...flagsDoc], test = id => { S.relics = [id]; return all.map(n => M.mod(n)).join() }
  for (const full of [false, true]) { S.traps = Array.from({ length: 15 }, (_, i) => full && i < 9 ? { type: H.TRAPS[i], slot: i, lvl: 1 } : null); S.relics = []; const base = all.map(n => M.mod(n)).join(); for (const id of M.relicIds) if (test(id) !== base) (test[id] = 1) }
  for (const id of M.relicIds) assert(test[id], id)
  S.relics = ['aftertaste']; assert.equal(M.mod('cdAll'), .65); S.t = 5; assert.equal(M.mod('cdAll'), 1)
})
ok('rollRelics 1000x: nooit dubbel, altijd bruikbaar, eerlijk verdeeld', () => {
  const c = { common: 0, rare: 0, legendary: 0 }, seen = new Set()
  for (let i = 0; i < 1000; i++) {
    const un = H.TRAPS.slice(0, 1 + i % 10), have = [...M.relicIds].sort(() => Math.random() - .5).slice(0, i % 25), traps = Array(15).fill(null); traps[i % 15] = { type: un[i % un.length] }
    H.S = state({ relics: have, unlocked: un, traps, night: 1 + i % 30 }); const r = M.rollRelics(3)
    assert.equal(r.length, 3); assert.equal(new Set(r).size, 3)
    for (const x of r) { const d = M.relic(x); assert(d && !have.includes(x)); assert(!d.trap || un.includes(d.trap), x); c[d.rarity]++; seen.add(x) }
    const placedFree = M.relicIds.some(x => M.relic(x).trap === un[i % un.length] && !have.includes(x)); if (placedFree) assert(r.some(x => M.relic(x).trap === un[i % un.length]))
  }
  console.log('    ', JSON.stringify(c)); assert(c.common > c.legendary * 3 && c.rare > c.legendary * 2 && c.legendary > 30); assert.equal(seen.size, M.relicIds.length)
  H.S = state({ relics: M.relicIds.slice(2) }); assert.equal(M.rollRelics(3).length, 2); H.S = state({ relics: [...M.relicIds] }); assert.equal(M.rollRelics(3).length, 0); H.S = undefined; assert.equal(M.rollRelics(3).length, 3)
})
ok('hoeden: META telt, niveau stijgt, dragen en ruilen', () => {
  M.reset(); const S = H.S = state(); assert.equal(M.equip('cone', 0), false)
  S.owned.cone = 5 // sim telt per ongeluk zelf
  H.emit('hatGet', { id: 'cone' }); assert.equal(S.owned.cone, 1); assert.equal(M.hatLevel('cone'), 1); H.emit('hatGet', { id: 'onzin' }); H.emit('hatGet', {})
  const a = M.hat('cone').bonus.heroSpeed; H.emit('hatGet', { id: 'cone' }); assert.equal(M.hatLevel('cone'), 2); assert(M.hat('cone').bonus.heroSpeed < a)
  for (let i = 0; i < 30; i++) H.emit('hatGet', { id: 'cone' }); assert.equal(M.hatLevel('cone'), 5)
  assert(M.equip('cone', 0)); assert(M.mod('heroSpeed') < 1); H.emit('hatGet', { id: 'halo' }); assert(M.equip('halo', 1)); assert(M.equip('cone', 1)); assert.deepEqual(J(M.equipped), ['halo', 'cone', null]); assert.equal(M.equip('halo', 7), false); assert.equal(M.hat('onzin'), null)
  const t = ['h_thief2', 'h_ninja', 'h_pirate']; t.forEach((x, i) => { H.emit('hatGet', { id: x }); M.equip(x, i) }); assert(M.sets.find(s => s.id === 'guild').active)
  const S2 = H.S = state(); M.mod('dmgAll'); assert(S2.owned.cone > 1) // nieuw spel houdt hoeden
})
ok('elke opdracht is af te ronden met echte gebeurtenissen', () => {
  for (const q of D.Q) {
    const X = boot(), m = X.meta, w = q[5], night = w.night || 1; X.S = state({ night, lanesOpen: 3, unlocked: [...X.TRAPS], nemeses: [{}], gold: 200 })
    for (const h of X.HEROES) X.emit('heroSpawn', { h: { type: h } })
    m.restore({ quests: [{ id: q[0], n: 0 }] }); for (const h of X.HEROES) X.emit('heroSpawn', { h: { type: h } }); assert.equal(m.quests[0].id, q[0]); let done = false; X.on('quest', d => { assert(d.q.done); if (d.q.id === q[0]) done = true })
    const e0 = m.essence
    for (let n = 0; n < 4 && !done; n++) {
      X.emit('nightStart', { night }); X.S.traps.fill(null); const nt = n === 1 || !['few', 'twoKinds'].includes(q[0]) ? 6 : 2; for (let i = 0; i < nt; i++) { X.S.traps[i] = { type: X.TRAPS[i] }; X.emit('trapPlace', { tr: X.S.traps[i] }); X.emit('trapUpgrade', {}) }
      for (const ty of X.HEROES) for (const by of [...X.TRAPS, 'bite', 'spit', 'slam']) { const h = { type: ty, visits: 1, loot: true }; X.S.t += .3; if (X.TRAPS.includes(by)) X.emit('trapFire', { tr: { type: by }, h }); X.emit('heroHit', { h, by }); X.emit('heroDeath', { h, by, gold: 5 }) }
      X.emit('gold', { n: 400 }); X.emit('combo', { n: 2 }); X.emit('hatGet', { id: X.HATS[n * 2] }); X.emit('hatGet', { id: X.HATS[n * 2 + 1] })
      for (let i = 0; i < 9; i++) { if (q[0] !== 'noBite') X.emit('bite', { hit: true }); X.emit('spit', {}); X.emit('slam', {}); X.emit('route', {}); X.emit('combo', { n: i }) }
      X.emit('nightEnd', { win: true, stars: 3 })
    }
    assert(done, q[0]); assert(m.essence > e0); assert.equal(m.quests.length, 3); assert.equal(new Set(m.quests.map(x => x.id)).size, 3)
  }
})
ok('opdrachten passen bij wat vrij is', () => {
  for (let i = 0; i < 300; i++) { const X = boot(); X.S = state(); X.meta.mod('dmgAll'); X.emit('nightStart', {}); for (const q of X.meta.quests) { const w = D.Q.find(d => d[0] === q.id)[5]; assert(!w.trap || ['spikes', 'spring'].includes(w.trap)); assert(!w.hero && !w.lanes && !(w.night > 1)) } if (i > 20) break }
  const X = boot(); X.S = state(); X.meta.mod('dmgAll'); const a = X.meta.quests[0].id; assert(X.meta.skipQuest(0)); assert.notEqual(X.meta.quests[0].id, a); assert.equal(X.meta.skipQuest(0), false)
  X.emit('bite', { hit: true, auto: true }); assert(!X.meta.totals.bite)
  X.emit('heroSteal', {}); X.S.hearts = 4; X.emit('nightEnd', { win: true, stars: 1 }); assert(!X.meta.totals.nosteal)
})
ok('prestaties: allemaal haalbaar en een keer beloond', () => {
  const X = boot(), m = X.meta; let n = 0; X.on('achieve', () => n++); X.S = state({ unlocked: [...X.TRAPS], lanesOpen: 3, gold: 500 })
  for (let k = 1; k <= 42 || (k < 200 && (m.totals.quest || 0) < 25); k++) {
    X.S.night = k; X.S.traps = Array(15).fill(null); X.emit('nightStart', {})
    for (let i = 0; i < 60; i++) { X.S.t += .2; X.emit('heroDeath', { h: { type: 'tourist', visits: 1, loot: true }, by: ['bite', 'spit', 'slam', 'axe'][i % 4] }) }
    X.emit('trapUpgrade', {}); X.S.traps = Array.from({ length: 15 }, (_, i) => k % 3 && i < 5 ? { type: X.TRAPS[i] } : null); if (k % 2) for (let i = 0; i < 9; i++) X.emit('bite', { hit: true }); for (let i = 0; i < 11; i++) { X.emit('combo', {}); X.emit('route', {}) }
    X.emit('spit', {}); X.emit('slam', {}); X.emit('trapPlace', {}); for (const t of X.TRAPS) { const h = { type: X.HEROES[k % 14] }; X.emit('heroSpawn', { h }); X.emit('trapFire', { tr: { type: t }, h }); X.emit('heroDeath', { h, by: t }); X.emit('heroDeath', { h: { type: h.type }, by: 'bite' }) }
    X.emit('gold', { n: 500 }); X.emit('hatGet', { id: X.HATS[k % 40] }); X.emit('bossDeath', { h: { type: X.BOSSES[k % 5] } })
    X.emit('nightEnd', { win: true, stars: 3 })
  }
  for (let i = 0; i < 90; i++) for (const q of [...m.quests]) { X.emit('trapPlace', {}); X.emit('trapUpgrade', {}); for (const t of X.TRAPS) { const h = { type: X.HEROES[i % 14] }; X.emit('heroSpawn', { h }); X.emit('trapFire', { tr: { type: t }, h }); X.emit('heroDeath', { h, by: t }) } }
  for (const a of m.achievements) assert(a.done, a.id + ' ' + a.n + '/' + a.goal); assert.equal(n, 30)
})
ok('bewaren en terughalen', () => {
  const X = boot(), m = X.meta; X.S = state(); m.essence = 500; m.buySkill('jaws'); m.buySkill('gulp'); X.emit('hatGet', { id: 'halo' }); m.equip('halo', 2); m.startDaily(); X.emit('bite', { hit: true })
  const s = JSON.stringify(m.serialize()), Y = boot(); Y.S = state(); assert(Y.meta.restore(s)); assert.equal(JSON.stringify(Y.meta.serialize()), s); assert.equal(Y.S.owned.halo, 1); assert.equal(Y.meta.mod('biteDmg'), m.mod('biteDmg'))
  Y.meta.reset(); assert.equal(Y.meta.essence, 0); assert.deepEqual(J(Y.S.owned), {}); assert.equal(Y.meta.skillLvl('jaws'), 0)
})
ok('kapotte invoer', () => {
  const X = boot(), m = X.meta, junk = [undefined, null, 0, NaN, '', '{', 'null', '[]', [], [1], true, {}, { essence: 'x' }, { essence: Infinity }, { essence: -5 }, -1, '\u0000', { a: { b: 1 } }]
  const good = m.serialize()
  for (const j of junk) { m.restore(j); for (const k of Object.keys(good)) { m.restore({ ...good, [k]: j }); assert(Number.isFinite(m.essence) && m.essence >= 0); assert.equal(m.quests.length, 3); assert.equal(m.equipped.length, 3); X.S = state(); for (const n of NAMES) assert(Number.isFinite(m.mod(n))) } }
  m.restore('{"__proto__":{"x":1},"skills":{"__proto__":3,"molar":1,"jaws":99},"owned":{"onzin":4,"cone":-3,"halo":1e99},"equipped":["cone","halo","halo"],"totals":{"__proto__":5,"catch":7},"quests":[{"id":"constructor"},{"id":"few"},{"id":"few"},null]}')
  assert.equal(m.skillLvl('molar'), 0); assert.equal(m.skillLvl('jaws'), 3); assert.deepEqual(J(m.equipped), [null, 'halo', null]); assert.equal({}.x, undefined); assert.equal(m.quests.length, 3); assert.equal(m.totals.catch, 7)
  for (const e of ['heroDeath', 'heroHit', 'trapFire', 'gold', 'bite', 'hatGet', 'nightEnd', 'bossDeath', 'heroSpawn', 'nightStart', 'combo']) { X.emit(e); X.emit(e, {}); X.S = undefined; X.emit(e, {}); X.S = state() }
})
ok('dagelijkse uitdaging', () => {
  M.reset() // de vorige test droeg nog een set hoeden
  assert.equal(M.dailySeed(new Date(2026, 11, 24)), 20261224); const c = {}; for (let i = 0; i < 365; i++) { const s = M.dailySeed(new Date(2026, 0, 1 + i)), m = M.dailyMutator(s).id; assert.equal(m, M.dailyMutator(s).id); c[m] = (c[m] || 0) + 1 } console.log('    ', JSON.stringify(c)); assert.equal(Object.keys(c).length, 5); for (const k in c) assert(c[k] > 40)
  H.S = state({ night: 3 }); const d = M.startDaily(); assert(Object.keys(d.mutator.mods).every(k => M.mod(k) !== (D.MUL[k] ? 1 : 0))); assert.deepEqual(J(M.rollRelics(3)), J(M.rollRelics(3))); let qs = 0; H.on('quest', d => { qs += d.q.reward.essence }); H.on('achieve', d => { qs += d.a.reward.essence }); const e = M.essence; H.emit('nightEnd', { win: true, stars: 0 }); assert.equal(M.essence - e - qs, 16); H.emit('nightEnd', { win: true, stars: 0 }); assert.equal(M.essence - e - qs, 17); M.endDaily(); assert.equal(M.mod('price'), 1)
})
ok('teksten: twee talen, gevuld, kort, geen streepjes', () => {
  const dump = lang => { const X = boot(lang), m = X.meta, o = {}; for (const h of X.HATS) X.emit('hatGet', { id: h }); const add = (k, t) => { assert(typeof t === 'string' && t.length > 1, k); assert(!/[–—]|undefined|NaN|\{n\}|\$\{/.test(t), k + ': ' + t); assert(t.length <= 150, k + ' te lang: ' + t); o[k] = t }
    for (const i of m.relicIds) { add('r.' + i, m.relic(i).desc); add('rn.' + i, m.relic(i).name) } for (const s of m.skills) { add('s.' + s.id, s.desc); add('sn.' + s.id, s.name) } for (const h of X.HATS) { add('h.' + h, m.hat(h).desc); add('hn.' + h, m.hat(h).name) }
    for (const q of D.Q) { m.restore({ quests: [{ id: q[0] }] }); add('q.' + q[0], m.quests[0].text); if (q[6].every(t => !t.includes('{n}'))) assert.equal(q[2], 1, q[0]) } for (const a of m.achievements) { add('a.' + a.id, a.desc); add('an.' + a.id, a.name) } for (const s of [...m.sets, ...m.mutators]) { add('x.' + s.id, s.desc); add('xn.' + s.id, s.name) } return o }
  const nl = dump('nl'), en = dump('en'); for (const k in nl) if (/^[rsqax]\./.test(k)) assert.notEqual(nl[k], en[k], k)
  for (const p of ['rn.', 'hn.', 'sn.', 'an.']) { const v = Object.keys(nl).filter(k => k.startsWith(p)).map(k => nl[k]); assert.equal(new Set(v).size, v.length, p) }
  if (process.argv.includes('--tekst')) { console.log(nl); console.log(en) }
})
assert.deepEqual(errs, []); console.log('alles goed')
