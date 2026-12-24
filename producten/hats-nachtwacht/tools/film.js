// node tools/film.js <map> <scene,scene>: beelden (30 per seconde) voor een filmpje; een robot speelt, de klok loopt stap voor stap
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), path = require('path'), fs = require('fs')
// [naam, nacht, seconden, wat]
const SC = { a: [0, 3, 'titel'], b: [5, 7, 'druk'], c: [11, 6, 'druk'], d: [4, 2.6, 'keuze'], e: [18, 6, 'baas'], f: [9, 2.6, 'boek'], g: [23, 6, 'druk'], h: [30, 8, 'baas'] }
;(async () => {
  const [dir, list] = process.argv.slice(2); fs.mkdirSync(dir, { recursive: true }); const html = path.resolve(dir, 'f' + process.pid + '.html')
  execFileSync('python3', [path.join(__dirname, '../build.py'), html]); const b = await chromium.launch()
  for (const k of list.split(',')) {
    const [n, sec, wat] = SC[k], p = await b.newPage({ viewport: { width: 1280, height: 720 }, locale: 'nl' })
    p.on('pageerror', e => console.log(k, 'FOUT', e.message))
    await p.goto('file://' + html + '?manual=1'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForFunction(() => window.H?.ready)
    await p.evaluate(([n, wat]) => {
      const act = a => document.querySelector('[data-a="' + a + '"]')?.click()
      const news = () => { for (let i = 0; i < 40 && (i < 2 || document.querySelector('[data-a=news]')); i++) { H.step(.2); act('news') } }
      window.bot = { prep() { const w = {}; for (const h of H.S.preview) for (const t of H.sim.info(h.type).weak) w[t] = (w[t] || 0) + 1
          const l = H.S.unlocked.slice().sort((x, y) => (w[y] || 0) - (w[x] || 0)); for (let i = 0; i < 40; i++) { const f = [...Array(15).keys()].filter(s => !H.S.traps[s] && !H.sim.canPlace(s, l[i % l.length])); if (f.length) H.sim.place(f[0], l[i % l.length]) }
          for (let s = 0; s < 15; s++) if (H.S.traps[s] && H.S.gold > 60) H.sim.upgrade(s) },
        act() { if (H.S.heroes.some(h => !['dying', 'eaten'].includes(h.state) && h.x > 480)) { H.sim.bite(); if (H.S.heroes.filter(h => h.x > 400).length > 1) H.sim.slam() } const t = H.S.heroes.find(h => h.state === 'lane' && h.x > 220); if (t) H.sim.spit(t.x, t.y - 8); if (H.S.hazCtl?.ready) H.sim.useHazard(H.S.hazCtl.lane) } }
      if (!n) return H.step(1)
      H.sim.newGame(); H.sim.skipTut(); for (let i = 1; i < n; i++) { H.S.phase = 'reward'; H.sim.nextNight() } H.S.gold = 200 + n * 45; H.S.hearts = 3; news()
      if (wat === 'boek') { for (const h of H.HATS.slice(0, 26)) H.emit('hatGet', { id: h.id || h, x: 0, y: 0, fresh: false }); H.meta.equip('h_knight', 0); H.meta.equip('h_mage2', 1); H.step(3); H.ui.open('book'); return H.step(.3) }
      bot.prep(); H.sim.startNight()
      if (wat === 'keuze') { H.step(.5); H.sim._test.clearQueue(); H.S.heroes.length = 0; H.step(.5); act('next'); return }
      for (let i = 0; i < 1800 && H.S.phase === 'night'; i++) { H.step(1 / 30); if (i % 10 === 0) bot.act(); if (wat === 'baas' ? H.S.heroes.some(h => h.boss && h.x > 100) : H.S.heroes.filter(h => h.state === 'lane').length >= 5) break }
    }, [n, wat])
    for (let i = 0; i < sec * 30; i++) {
      await p.evaluate(i => { if (H.S.phase === 'night' && i % 10 === 0) bot.act(); H.step(1 / 30)
        for (const a of document.getAnimations()) { a.pause(); a.T = (a.T || 0) + 1000 / 30; const e = a.effect?.getComputedTiming().endTime; if (e !== Infinity && a.T >= e) a.finish(); else a.currentTime = a.T } H.draw() }, i)
      await p.screenshot({ path: path.join(dir, k + String(i).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 93 })
    }
    console.log(k, await p.evaluate(() => H.S.phase + ' nacht ' + H.S.night)); await p.close()
  }
  await b.close(); fs.unlinkSync(html)
})().catch(e => { console.log('FOUT', e.message); process.exit(1) })
