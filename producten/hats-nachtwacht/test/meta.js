'use strict'
// node test/meta.js : test H.meta zonder browser
const vm = require('vm'), fs = require('fs'), path = require('path'), assert = require('assert')
const errs = []
const boot = (lang = 'nl') => {
  const w = { navigator: { language: lang }, location: { search: '' }, URLSearchParams, document: {}, console: { ...console, error: (...a) => { errs.push(a.map(String).join(' ')) } } }
  w.window = w; vm.createContext(w)
  for (const f of ['00-core.js', '01-cast.js', '80-meta.js']) vm.runInContext(fs.readFileSync(path.join(__dirname, '../src', f), 'utf8'), w, { filename: f })
  const H = vm.runInContext('H', w); H.meta.init(); return H
}
const state = (o = {}) => ({ phase: 'night', night: 1, t: 0, gold: 60, hearts: 5, maxHearts: 5, lanesOpen: 1, route: 0, trapLimit: 5, traps: Array(15).fill(null), heroes: [], gloop: { hats: [], walk: 0, boost: -1, inv: 0 }, story: { village: {}, choices: {} }, relics: [], owned: {}, unlocked: ['spikes', 'spring'], nemeses: [], stats: {}, stars: [], ...o })
const J = x => JSON.parse(JSON.stringify(x))
const ok = (n, f) => { f(); console.log("ok  " + n) }
const H = boot(), M = H.meta, D = M._defs
const NAMES = [...Object.keys(D.MUL), ...Object.keys(D.ADD)]
const src = fs.readFileSync(path.join(__dirname, '../src/80-meta.js'), 'utf8')
const flagsDoc = [...src.split('=== MODS ===')[0].matchAll(/^ (flag_\w+)/gm)].map(m => m[1])

ok('aantallen en unieke ids', () => {
  assert(M.relicIds.length >= 64); assert.equal(new Set(M.relicIds).size, D.R.length)
  for (const r of ['common', 'rare', 'legendary']) assert(M.relicIds.some(i => M.relic(i).rarity === r), r)
  assert.equal(M.skills.length, 24); assert.equal(new Set(M.skills.map(s => s.id)).size, 24)
  assert(D.Q.length >= 40); assert.equal(new Set(D.Q.map(q => q[0])).size, D.Q.length)
  assert(M.achievements.length >= 40); assert.equal(new Set(D.A.map(q => q[0])).size, D.A.length); assert.equal(M.mutators.length, 5)
})
ok('hoeden: precies de 40 uit H.HATS', () => { assert.deepEqual(D.HATS.map(h => h[0]).sort(), J(H.HATS).sort()); assert.equal(D.HATS.length, 40); for (const s of M.sets) for (const h of s.hats) assert(H.HATS.includes(h), h); for (const a of M.achievements) if (a.reward.hat) assert(H.HATS.includes(a.reward.hat)) })
ok('elke mod en vlag bestaat en staat beschreven', () => {
  const used = new Set()
  const chk = (m, w) => { for (const k in m) { if (k.startsWith('flag_')) { used.add(k); assert(flagsDoc.includes(k), k) } else assert(NAMES.includes(k), w + ' ' + k); assert(Number.isFinite(typeof m[k] === 'function' ? m[k](1) : m[k])) } }
  for (const i of M.relicIds) { const r = M.relic(i); chk(r.mods, i); chk(r.dyn, i); assert(!r.trap || H.TRAPS.includes(r.trap)); assert(Object.keys(r.mods).length || r.dyn) }
  for (const s of M.skills) { chk(s.mods, s.id); chk(s.dyn, s.id) }
  for (const h of D.HATS) chk(h[4], h[0]); for (const s of M.sets) chk(s.bonus, s.id); for (const m of M.mutators) chk(m.mods, m.id)
  assert.deepEqual([...used].sort(), [...flagsDoc].sort())
})
ok('elke verkochte mod en vlag wordt ook echt gelezen (90-sim, 41, 70)', () => {
  const code = ['90-sim.js', '41-gloopart.js', '70-fx.js'].map(f => fs.readFileSync(path.join(__dirname, '../src', f), 'utf8').replace(/^\s*\/\/.*$/gm, '')).join('\n'), sold = new Set()
  const add = m => { for (const k in m || {}) sold.add(k) }
  for (const i of M.relicIds) { add(M.relic(i).mods); add(M.relic(i).dyn) } for (const s of M.skills) { add(s.mods); add(s.dyn) } for (const h of D.HATS) add(h[4]); for (const s of [...M.sets, ...M.styles]) add(s.bonus); for (const m of M.mutators) add(m.mods)
  const read = k => k.startsWith('flag_') ? code.includes(`flag('${k.slice(5)}')`) || code.includes(`'${k}'`) : code.includes(`mod('${k}'`) || /^dmg_/.test(k) && H.TRAPS.includes(k.slice(4)) && code.includes("mod('dmg_' + by)")
  const gone = [...sold].filter(k => k !== 'hatPow' && !read(k)); assert.deepEqual(gone, [], 'verkocht maar nergens gelezen: ' + gone) // hatPow rekent meta zelf uit
  const dood = [...NAMES, ...flagsDoc].filter(k => !sold.has(k) && !/^dmg_/.test(k)); assert.deepEqual(dood, [], 'bestaat maar wordt nergens verkocht: ' + dood)
  console.log('     ' + sold.size + ' mods en vlaggen, allemaal gelezen')
})
ok('getallen in de tekst zijn die van de sim', () => {
  const sim = fs.readFileSync(path.join(__dirname, '../src/90-sim.js'), 'utf8'), pc = re => Math.round(100 * +(sim.match(re) || [])[1]), d = id => M.relic(id).desc
  assert(d('bitelow').includes(pc(/swallow: ([\d.]+)/) + '%'), 'swallow'); assert(/grabs % 10 /.test(sim) && d('hatheal').includes('10')); assert(/lane, t: 3 }/.test(sim) && d('sticktrail').includes('3 seconden')); assert(/if \(st\.slow > 0\) v \*= \.55/.test(sim) && d('sticktrail').includes('45%'))
  assert(/h\.wait, 1\.4\)/.test(sim) && d('decoy').includes('1,4')); assert(/h\.boss \? \.2 : \.6/.test(sim) && d('oozeblast').includes('0,6')); assert(/biteHits % 3/.test(sim) && d('freebite').includes('derde')); assert(/gold\(h\.x, h\.y - 10, 3\)/.test(sim) && d('magnetgold').includes('3 goud')); assert(/cd - 1\)/.test(sim) && d('teslacharge').includes('1 seconde'))
})
ok('stijlen: elk relikwie heeft er een, elke stijl genoeg keus en ruil met nadeel', () => {
  const c = {}, bad = M.relicIds.filter(i => { const m = M.relic(i).mods; return Object.keys(m).some(k => !k.startsWith('flag_') && (D.ADD[k] ? m[k] < 0 : D.LESS.has(k) ? m[k] > 1 : m[k] < 1)) })
  for (const i of M.relicIds) { const s = M.relic(i).style; assert(s, i); c[s] = (c[s] || 0) + 1; assert(M.relic(i).styleName) } console.log('    ', JSON.stringify(c), 'met een nadeel:', bad.length); assert.equal(Object.keys(c).length, 4); for (const k in c) assert(c[k] >= 9, k); assert(bad.length >= 12)
  for (const i in D.NEEDS) assert(M.relic(i), i)
  H.S = state(); H.S.relics = ['starch', 'hatrod']; assert(!M.styles.some(s => s.active)); H.S.relics = ['starch', 'hatrod', 'decoy']; assert.equal(M.style, 'hat'); assert(M.styles.find(s => s.id === 'hat').active); assert(M.mod('towerPow') > 1.7 * 1.25)
  H.S.relics = ['starch', 'hatrod', 'decoy', 'oilcan', 'variety', 'earlybird']; assert.equal(M.style, 'trap'); assert.equal(M.styles.filter(s => s.active).length, 1)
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
  for (const e of ['nightStart', 'slam', 'combo', 'route', 'spit', 'heroSteal', 'ooze', 'gloopHit', 'hatGrab']) H.emit(e, {}); H.emit('heroSwing', { hit: false }); H.emit('bite', { hit: true })
  for (let a = 0; a < 38; a++) {
    for (let i = 0; i < 3; i++) M.equip(H.HATS[a + i], i)
    for (const n of NAMES) { const v = M.mod(n), l = D.MUL[n] || D.ADD[n]; assert(Number.isFinite(v) && v >= l[0] && v <= l[1], n + v) }
  }
  for (const f of flagsDoc) assert.equal(M.mod(f), 1); assert.equal(M.mod('flag_onzin'), 0); assert.equal(M.mod('combo_onzin'), 0); assert.equal(M.mod('onzin'), 1); assert.equal(M.mod('constructor'), 1); assert.equal(M.mod('__proto__'), 1)
  H.S.gold = NaN; H.S.traps = null; H.S.gloop = null; H.S.relics.push('weg', null); for (const n of NAMES) assert(Number.isFinite(M.mod(n)), n)
  const t = process.cpuUsage(); for (let i = 0; i < 1e5; i++) M.mod('dmgAll'); const us = process.cpuUsage(t).user / 1e5; console.log('    mod() kost ' + us.toFixed(2) + ' microseconde'); assert(us < 5)
})
ok('leeg profiel is neutraal, ook zonder H.S', () => { M.endDaily(); M.reset(); for (const s of [undefined, state()]) { H.S = s; for (const n of NAMES) assert.equal(M.mod(n), D.MUL[n] ? 1 : 0, n) } })
ok('elk relikwie verandert echt iets', () => {
  M.reset(); const S = H.S = state({ hearts: 1, gold: 200, gloop: { hats: ['cone'], boost: 0 }, relics: [], heroes: [{ loot: true, hp: 5 }] }); for (const h of H.HATS.slice(0, 4)) H.emit('hatGet', { id: h }); M.equip(H.HATS[0], 0)
  const all = [...NAMES, ...flagsDoc], vals = () => all.map(n => M.mod(n)).join(), hit = {}
  const probe = () => { for (const full of [false, true]) for (const g of [200, 0]) { S.gold = g; S.traps = Array.from({ length: 15 }, (_, i) => full && i < 9 ? { type: H.TRAPS[i], slot: i, lvl: 1 } : null); S.relics = []; const base = vals(); for (const id of M.relicIds) { S.relics = [id]; if (vals() !== base) hit[id] = 1 } } }
  H.emit('nightStart', {}); for (const e of ['slam', 'combo', 'route', 'spit', 'heroSteal', 'ooze', 'gloopHit', 'hatGrab']) H.emit(e, {}); H.emit('heroSwing', { hit: false }); H.emit('bite', { hit: true }); probe(); S.t = 10; probe()
  for (const id of M.relicIds) assert(hit[id], id)
  S.t = 20; H.emit('bite', { hit: true }); S.relics = ['aftertaste']; assert.equal(M.mod('cdAll'), .65); S.t = 25; assert.equal(M.mod('cdAll'), 1)
  S.relics = ['fasting']; assert.equal(M.mod('dmgAll'), 1); S.t = 27; assert.equal(M.mod('dmgAll'), 1.35)
  S.relics = ['coinflip']; let good = 0; for (let n = 1; n <= 200; n++) { S.night = n; const v = M.mod('dmgAll'); assert(v === 1.7 || v === .8); assert.equal(M.mod('dmgAll'), v); if (v > 1) good++ } console.log('     muntje valt goed: ' + good + ' van 200 nachten'); assert(good > 70 && good < 130)
  M.reset()
})
// Spelregel is veranderd: vroeger zat er altijd een kaart voor een geplaatste val bij en mocht elke ONTGRENDELDE val; nu alleen vallen die er STAAN, en een stijl die past plus een andere kant op.
const world = (rnd, night, relics, n = 3 + Math.min(9, night >> 1)) => { const un = H.TRAPS.slice(0, Math.min(10, 1 + Math.ceil(night / 1.3))), traps = Array(15).fill(null); for (let i = 0; i < n; i++) traps[i] = { type: un[Math.floor(rnd() * un.length)], slot: i, lvl: 1 }; return state({ phase: 'reward', night, relics, unlocked: un, traps, lanesOpen: night < 2 ? 1 : night < 9 ? 2 : 3, trapLimit: n + 1, maxHearts: 3, hearts: 3, gold: 50 + night * 25 }) }
ok('rollRelics 3000x: nooit dubbel, nooit waardeloos, opnieuw trekken is anders', () => {
  const rnd = H.rng(99), seen = new Set(), c = { common: 0, rare: 0, legendary: 0 }
  for (let i = 0; i < 3000; i++) {
    const have = [...M.relicIds].sort(() => rnd() - .5).slice(0, i % 25), S = H.S = world(rnd, 1 + i % 30, have), placed = new Set(S.traps.filter(Boolean).map(t => t.type)); if (i % 7 === 0) S.maxHearts = 1
    const r = M.rollRelics(3); assert.equal(r.length, 3); assert.equal(new Set(r).size, 3)
    for (const x of r) { const d = M.relic(x); assert(d && !have.includes(x)); assert(!d.trap || placed.has(d.trap), x); assert(!(d.mods.hearts < 0 && S.maxHearts < 2), x); if (D.NEEDS[x]) assert(D.NEEDS[x](S), x); c[d.rarity]++; seen.add(x) }
    S.offer = { relics: r }; const again = M.rollRelics(3); assert(!again.some(x => r.includes(x)))
  }
  console.log('    ', JSON.stringify(c)); assert(c.common > c.legendary * 3 && c.rare > c.legendary * 2 && c.legendary > 90); assert.deepEqual(M.relicIds.filter(x => !seen.has(x) && !['solitude', 'collector', 'hatstand'].includes(x)), [])
  H.S = state({ traps: Array(15).fill({ type: 'spikes' }), relics: [...M.relicIds] }); assert.equal(M.rollRelics(3).length, 0); H.S = undefined; assert.equal(M.rollRelics(3).length, 3)
  H.S = state(); for (let i = 0; i < 200; i++) assert(M.rollRelics(3).every(x => !M.relic(x).trap)) // geen vallen: niets voor vallen
})
ok('200 hele runs: aanbod past bij je stijl en biedt altijd een andere kant', () => {
  const rnd = H.rng(2026), bots = ['trap', 'fight', 'hat', 'gamble', null], off = {}, cnt = {}, tot = {}; let fit = 0, turns = 0, wide = 0, less = 0
  for (let run = 0; run < 200; run++) {
    const want = bots[run % 5], have = [], t = tot[want || 'willekeurig'] ||= { runs: 0, own: 0, early: 0 }; t.runs++
    for (let n = 1; n <= 29; n++) {
      H.S = world(rnd, n, [...have]); const lead = M.style, r = M.rollRelics(3), st = r.map(x => M.relic(x).style); if (r.length < 3) less++; if (!r.length) continue
      for (const x of r) { off[x] = (off[x] || 0) + 1; cnt[M.relic(x).style] = (cnt[M.relic(x).style] || 0) + 1 }
      if (lead) { if (M.relicIds.filter(x => M.relic(x).style === lead && !have.includes(x)).length > 4) { turns++; if (st.includes(lead)) fit++ } assert(new Set(st).size > 1 || r.length < 2, 'drie keer dezelfde kant') } else assert.equal(new Set(st).size, 3, 'eerste keuze: drie kanten')
      if (new Set(st).size > 1) wide++
      have.push(want && r.find(x => M.relic(x).style === want) || r[Math.floor(rnd() * r.length)])
      if (n === 10) t.early += have.filter(x => M.relic(x).style === want).length
    }
    t.own += have.filter(x => M.relic(x).style === want).length
  }
  const o = Object.entries(off).sort((a, b) => a[1] - b[1]); console.log('     kaart in jouw stijl: ' + Math.round(100 * fit / turns) + '% van de nachten (zolang er nog in de kast liggen), minder dan 3 kaarten: ' + less + 'x'); console.log('     kaarten per stijl', JSON.stringify(cnt)); console.log('     minst en vaakst getoond', JSON.stringify(o.slice(0, 5)), JSON.stringify(o.slice(-5)))
  for (const k in tot) console.log('     wie voor ' + k + ' gaat heeft na nacht 10 er ' + (tot[k].early / tot[k].runs).toFixed(1) + ', na nacht 29 ' + (tot[k].own / tot[k].runs).toFixed(1))
  assert(fit / turns > .75); assert.equal(less, 0); for (const k in cnt) assert(cnt[k] > 1200, k); for (const k of ['trap', 'fight', 'hat', 'gamble']) assert(tot[k].early / tot[k].runs >= 5, k)
  assert(o.at(-1)[1] < 200 * 29 * 3 / 10)
})
ok('drie hoeden op: elke hoed is te merken en elke set doet iets extra', () => {
  for (const h of D.HATS) { let best = 0; for (const k in h[4]) best = Math.max(best, k.startsWith('flag_') ? 1 : D.ADD[k] ? { luckHat: 10, rareHero: 10, startGold: .02 }[k] * h[4][k] || h[4][k] : Math.abs(h[4][k] - 1) * 8); assert(best >= .6, h[0] + ' ' + best) }
  for (const s of M.sets.filter(s => s.worn)) { assert.equal(s.hats.length, 3); assert(Object.keys(s.bonus).length >= 2, s.id) }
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
    const X = boot(), m = X.meta, w = q[5], night = w.night || 1; X.S = state({ night, lanesOpen: 3, unlocked: [...X.TRAPS], nemeses: [{}], gold: 200, story: { village: { teased: ['ben'] }, choices: {} } })
    for (const h of X.HEROES) X.emit('heroSpawn', { h: { type: h } })
    m.restore({ quests: [{ id: q[0], n: 0 }] }); for (const h of X.HEROES) X.emit('heroSpawn', { h: { type: h } }); assert.equal(m.quests[0].id, q[0]); let done = false; X.on('quest', d => { assert(d.q.done); if (d.q.id === q[0]) done = true })
    const e0 = m.essence
    for (let n = 0; n < 4 && !done; n++) {
      X.emit('nightStart', { night }); X.S.traps.fill(null); const nt = n === 1 || !['few', 'twoKinds'].includes(q[0]) ? 6 : 2; for (let i = 0; i < nt; i++) { X.S.traps[i] = { type: X.TRAPS[i] }; X.emit('trapPlace', { tr: X.S.traps[i] }); X.emit('trapUpgrade', {}) }
      for (const ty of X.HEROES) for (const by of [...X.TRAPS, 'bite', 'spit', 'slam']) { const h = { type: ty, visits: 1, loot: true }; X.S.t += .3; if (X.TRAPS.includes(by)) X.emit('trapFire', { tr: { type: by }, h }); X.emit('heroHit', { h, by }); X.emit('heroDeath', { h, by, gold: 5 }) }
      X.emit('gold', { n: 400 }); X.emit('combo', { n: 2 }); X.emit('hatGet', { id: X.HATS[n * 2] }); X.emit('hatGet', { id: X.HATS[n * 2 + 1] })
      for (let i = 0; i < 9; i++) { if (q[0] !== 'noBite') X.emit('bite', { hit: true }); X.emit('spit', {}); X.emit('slam', {}); X.emit('route', {}); X.emit('combo', { n: i }) }
      for (let i = 0; i < 6; i++) { X.S.t += 5; X.emit('ooze', {}); X.emit('heroSwing', { hit: false }); if (q[0] !== 'noBite') X.emit('bite', { hit: true }); X.emit('hatGrab', { id: 'cone', x: i }); X.emit('hatBack', { id: 'halo', x: i }); X.emit('hatGrab', { id: 'halo', x: i }) }
      X.emit('combo', { id: 'grandslam' }); X.emit('heroDeath', { h: { type: 'knight', name: 'Tin Ben' }, by: 'bite' }); X.emit('bossDeath', { h: { type: 'kingpip' } }); X.S.gloop.walk += 9000; X.S.story.choices['k' + n] = 'a'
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
    X.S.t += 9; X.emit('ooze', {}); for (let i = 0; i < 9; i++) X.emit('ooze', {}); X.emit('heroSwing', { hit: false }); if (k % 2) X.emit('bite', { hit: true }); for (let i = 0; i < 4; i++) X.emit('hatGrab', { id: 'cone', x: i }); X.emit('hatBack', { id: 'halo', x: 1 }); X.emit('hatGrab', { id: 'halo', x: 1 }); X.S.gloop.walk += 8000; for (const c of X.CAST) X.emit('heroDeath', { h: { type: c.type, name: c.name[k % 2] }, by: 'spikes' }); if (k <= 5) X.S.story.choices['c' + k] = 'a'
    if (k === 6) for (const [id, pick] of [['pip', 'free'], ['end', 'keep'], ['end', 'give']]) X.emit('storyChoice', { id, pick })
    if (k === 1) X.emit('introEnd', { village: { teased: X.CAST.map(c => c.id), pie: true, broken: 12, hats: [] } })
    X.emit('gold', { n: 500 }); X.emit('hatGet', { id: X.HATS[k % 40] }); X.emit('bossDeath', { h: { type: X.BOSSES[k % 5] } })
    X.emit('nightEnd', { win: true, stars: 3 })
  }
  for (let i = 0; i < 90; i++) for (const q of [...m.quests]) { X.emit('trapPlace', {}); X.emit('trapUpgrade', {}); for (const t of X.TRAPS) { const h = { type: X.HEROES[i % 14] }; X.emit('heroSpawn', { h }); X.emit('trapFire', { tr: { type: t }, h }); X.emit('heroDeath', { h, by: t }) } }
  for (const a of m.achievements) assert(a.done, a.id + ' ' + a.n + '/' + a.goal); assert.equal(n, m.achievements.length)
})
ok('nieuwe gebeurtenissen tellen precies wat er staat', () => {
  const X = boot(), m = X.meta; X.S = state({ night: 6, story: { village: { teased: ['mira'] }, choices: {} } }); X.emit('nightStart', {}); const t = () => m.totals
  X.S.gloop.inv = 2; X.emit('heroSwing', { hit: false }); assert(!t().dodge); X.S.gloop.inv = 0; X.emit('heroSwing', { hit: true }); assert(!t().dodge); X.emit('heroSwing', { hit: false }); X.S.t = 1; X.emit('bite', { hit: true }); X.emit('bite', { hit: true }); assert.equal(t().dodge, 1); assert.equal(t().counter, 1)
  X.emit('hatBack', { id: 'cone', x: 3 }); assert(!t().back); X.S.t = 2; X.emit('hatGrab', { id: 'cone', x: 3 }); assert.equal(t().grab, 1); X.emit('hatBack', { id: 'cone', x: 3 }); X.emit('hatGrab', { id: 'cone', x: 3 }); assert.equal(t().back, 1); assert.equal(t().grab, 1)
  X.emit('heroDeath', { h: { type: 'thief', name: 'Vingers' } }); assert(!t().villager); X.emit('heroDeath', { h: { type: 'thief', name: 'Mira' } }); X.emit('heroDeath', { h: { type: 'peasant', cast: 'harm', name: 'x' } }); assert.equal(t().villager, 2); assert.equal(t().teased, 1); assert.equal(t().m_cast, 2)
  X.emit('bossDeath', { h: { type: 'kingpip' } }); X.emit('gloopHit', {}); X.emit('nightEnd', { win: true, stars: 1 }); assert(!t().bossclean && !t().untouched); X.emit('nightStart', {}); X.emit('bossDeath', { h: { type: 'kingpip' } }); X.S.gloop.walk = 400; X.emit('nightEnd', { win: true, stars: 1 }); assert.equal(t().bossclean, 1); assert.equal(t().untouched, 1); assert.equal(t().walk, 10)
  X.S.story.choices.pip = 'free'; X.emit('storyChoice', { id: 'pip', pick: 'free' }); X.emit('nightStart', {}); assert.equal(t().ch_pip_free, 1); assert.equal(t().choice, 1); X.emit('introEnd', {}); X.emit('introEnd', { village: { teased: 'x', broken: 'y' } })
})
ok('opslag van de vorige versie laadt', () => {
  const o = { v: 1, essence: 40, skills: { jaws: 2, gulp: 1, patience: 2, tools: 1, chainlove: 1 }, owned: { h_knight: 3, h_dwarf: 1, h_barbarian: 1 }, equipped: ['h_knight', 'h_dwarf', 'h_barbarian'], quests: [{ id: 'hats', n: 4 }, { id: 'spit', n: 2 }, { id: 'glueThief', n: 1 }], recent: ['bite'], done: ['first', 'pip'], totals: { catch: 60, hat: 9 }, stars: { 1: 3 }, seen: { thief: 1 }, daily: 0, dailyPaid: 0, dailyBest: { seed: 0, night: 0 } }
  const X = boot(), m = X.meta; X.S = state({ relics: ['towerpride', 'slamreload', 'bestaat-niet-meer'], gloop: { hats: ['cone'] } }); delete X.S.story; assert(m.restore(JSON.stringify(o))); assert.equal(m.essence, 40); assert.equal(m.skillLvl('patience'), 2); assert.deepEqual(J(m.quests.map(q => [q.id, q.n])), [['hats', 4], ['spit', 2], ['glueThief', 1]]); assert(m.sets.find(s => s.id === 'tincans').active); assert.equal(m.mod('flag_guard'), 1); assert.equal(m.mod('flag_slamreload'), 1); assert(m.achievements.find(a => a.id === 'pip').done)
  X.emit('nightStart', {}); X.emit('nightEnd', { win: true, stars: 2 }); assert.equal(m.rollRelics(3).length, 3)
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
  for (const e of ['heroDeath', 'heroHit', 'trapFire', 'gold', 'bite', 'hatGet', 'nightEnd', 'bossDeath', 'heroSpawn', 'nightStart', 'combo', 'ooze', 'hatGrab', 'hatBack', 'heroSwing', 'gloopHit', 'introEnd', 'storyChoice']) { X.emit(e); X.emit(e, {}); X.S = undefined; X.emit(e, {}); X.S = state() }
})
ok('dagelijkse uitdaging', () => {
  M.reset() // de vorige test droeg nog een set hoeden
  assert.equal(M.dailySeed(new Date(2026, 11, 24)), 20261224); const c = {}; for (let i = 0; i < 365; i++) { const s = M.dailySeed(new Date(2026, 0, 1 + i)), m = M.dailyMutator(s).id; assert.equal(m, M.dailyMutator(s).id); c[m] = (c[m] || 0) + 1 } console.log('    ', JSON.stringify(c)); assert.equal(Object.keys(c).length, 5); for (const k in c) assert(c[k] > 40)
  H.S = state({ night: 3 }); const d = M.startDaily(); assert(Object.keys(d.mutator.mods).every(k => M.mod(k) !== (D.MUL[k] ? 1 : 0))); assert.deepEqual(J(M.rollRelics(3)), J(M.rollRelics(3))); let qs = 0; H.on('quest', d => { qs += d.q.reward.essence }); H.on('achieve', d => { qs += d.a.reward.essence }); const e = M.essence; H.emit('nightEnd', { win: true, stars: 0 }); assert.equal(M.essence - e - qs, 16); H.emit('nightEnd', { win: true, stars: 0 }); assert.equal(M.essence - e - qs, 17); M.endDaily(); assert.equal(M.mod('price'), 1)
})
ok('teksten: twee talen, gevuld, hooguit 14 woorden, geen streepjes', () => {
  const lang2long = []
  const dump = lang => { const X = boot(lang), m = X.meta, o = {}; for (const h of X.HATS) X.emit('hatGet', { id: h }); const add = (k, t) => { assert(typeof t === 'string' && t.length > 1, k); assert(!/[–—]|undefined|NaN|\{n\}|\$\{/.test(t), k + ': ' + t); if (!/n\./.test(k)) { const w = t.split(/\s+/).filter(x => /[\p{L}\d]/u.test(x)).length; if (w > 14) lang2long.push(w + ' ' + k + ': ' + t) } o[k] = t }
    for (const i of m.relicIds) { add('r.' + i, m.relic(i).desc); add('rn.' + i, m.relic(i).name) } for (const s of m.skills) { add('s.' + s.id, s.desc); add('sn.' + s.id, s.name) } for (const h of X.HATS) { add('h.' + h, m.hat(h).desc); add('hn.' + h, m.hat(h).name) }
    for (const q of D.Q) { m.restore({ quests: [{ id: q[0] }] }); add('q.' + q[0], m.quests[0].text); if (q[6].every(t => !t.includes('{n}'))) assert.equal(q[2], 1, q[0]) } for (const a of m.achievements) { add('a.' + a.id, a.desc); add('an.' + a.id, a.name) } for (const s of [...m.sets, ...m.mutators]) { add('x.' + s.id, s.desc); add('xn.' + s.id, s.name) } return o }
  const nl = dump('nl'), en = dump('en'); assert.deepEqual(lang2long, []); for (const k in nl) if (/^[rsqax]\./.test(k)) assert.notEqual(nl[k], en[k], k)
  for (const p of ['rn.', 'hn.', 'sn.', 'an.']) { const v = Object.keys(nl).filter(k => k.startsWith(p)).map(k => nl[k]); assert.equal(new Set(v).size, v.length, p) }
  if (process.argv.includes('--tekst')) { console.log(nl); console.log(en) }
})
assert.deepEqual(errs, []); console.log('alles goed')
