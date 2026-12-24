// node test/campagne.js <uitmap> [van] [tot]: robot speelt in een echte browser met alles getekend, meldt fouten en maakt beelden van drukke momenten
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), path = require('path'), fs = require('fs')
;(async () => {
  const [dir, a = '1', z = '30'] = process.argv.slice(2); fs.mkdirSync(dir, { recursive: true }); const html = path.resolve(dir, 'c' + process.pid + '.html')
  execFileSync('python3', [path.join(__dirname, '../build.py'), html]); const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1280, height: 720 }, locale: 'nl' }), err = new Set()
  p.on('pageerror', e => err.add(e.message)); p.on('console', m => { if (m.type() === 'error') err.add(m.text().slice(0, 400)) })
  await p.goto('file://' + html + '?manual=1'); await p.waitForFunction(() => window.H?.ready)
  await p.evaluate(a => { H.sim.newGame(); H.sim.skipTut(); for (let i = 1; i < a; i++) { H.S.phase = 'reward'; H.sim.nextNight() } H.S.gold += a * 45
    window.bot = { prep() { const S = H.S, w = {}; for (const h of S.preview) for (const t of H.sim.info(h.type).weak) w[t] = (w[t] || 0) + 1
        const l = S.unlocked.slice().sort((x, y) => (w[y] || 0) - (w[x] || 0)); for (let n = 0; n < 40; n++) { const free = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14].filter(s => !S.traps[s] && !H.sim.canPlace(s, l[n % l.length])); if (!free.length) continue; H.sim.place(free[0], l[n % l.length]) }
        for (let s = 0; s < 15; s++) if (S.traps[s] && S.gold > 60) H.sim.upgrade(s) },
      act() { const S = H.S; if (S.heroes.some(h => !['dying', 'eaten'].includes(h.state) && h.x > 495)) { H.sim.bite(); if (S.heroes.filter(h => h.x > 420).length > 1) H.sim.slam() } const t = S.heroes.find(h => h.state === 'lane' && h.x > 200); if (t) H.sim.spit(t.x, t.y - 8); if (S.hazCtl?.ready) H.sim.useHazard(S.hazCtl.lane) } } }, +a)
  for (let n = +a; n <= +z; n++) {
    await p.evaluate(() => { bot.prep(); H.sim.startNight(); window.best = 0; window.tt = [] })
    for (let k = 0, shot = 0; k < 90; k++) {
      const r = await p.evaluate(() => { let ph; for (let i = 0; i < 60 && (ph = H.S.phase) === 'night'; i++) { H.update(1 / 30); if (i % 10 === 0) bot.act(); if (i % 20 === 0) { const t = performance.now(); const g = H.gl; H.gl = null; const v = H.view; H.view = v; try { H.draw() } catch {} H.gl = g; tt.push(performance.now() - t) } } H.draw(); return { ph: H.S.phase, n: H.S.heroes.length, boss: H.S.heroes.some(h => h.boss && h.x > 100) } })
      if (r.ph !== 'night') break
      if (!shot && (r.boss || (n % 6 && r.n >= 6))) { shot = 1; await p.screenshot({ path: path.join(dir, 'nacht' + n + '.png') }) }
    }
    console.log(await p.evaluate(() => { const s = H.S; tt.sort((a, b) => a - b); const o = [s.night, s.phase, 'harten', s.hearts, 'goud', s.gold, 'sec', Math.round(s.t), 'ms med/max', tt[tt.length >> 1]?.toFixed(1), tt.at(-1)?.toFixed(1)].join(' '); if (s.phase === 'reward') { if (s.offer) H.sim.pickRelic(s.offer.relics[0]); if (s.night < 30) H.sim.nextNight() } else { s.phase = 'reward'; if (s.night < 30) H.sim.nextNight() } H.S.gold += 60; for (let i = 0; i < 6; i++) { document.querySelector('[data-a=news]')?.click(); H.step(.2) } return o }))
  }
  console.log('fouten:', [...err]); await b.close(); fs.unlinkSync(html)
})()
