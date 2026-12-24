// node test/ui-overlap.js [map] [breedte] [hoogte]: speelt nacht 1 tot 4, 6 en 9 en controleert elke halve seconde dat geen twee stukken UI elkaar raken en er hooguit een tekst tegelijk is
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), path = require('path'), fs = require('fs')
const [dir = '/tmp/ui-overlap', w = '1280', h = '720', lijst = '1,2,3,4,6,9', groot = ''] = process.argv.slice(2); fs.mkdirSync(dir, { recursive: true }); let mis = 0
;(async () => {
  const html = path.resolve(dir, 'o' + process.pid + '.html'); execFileSync('python3', [path.join(__dirname, '../build.py'), html]); const b = await chromium.launch()
  const p = await b.newPage({ viewport: { width: +w, height: +h }, hasTouch: w < 900, isMobile: w < 900, locale: 'nl' }); p.on('pageerror', e => { mis++; console.log('PAGEERROR', e.message) })
  await p.goto('file://' + html + '?manual=1'); await p.waitForFunction(() => window.H?.ready); await p.addStyleTag({ content: '*,*::before,*::after{animation:none!important;transition:none!important}' })
  for (const n of lijst.split(',').map(Number)) {
    const r = await p.evaluate(([n, groot]) => {
      localStorage.clear(); H.opts.vet = false; H.opts.speed = 1; if (groot) { H.opts.big = false; H.ui.open('settings'); document.querySelector('[data-a="opt:big"]').click(); H.ui.close() }
      H.sim.newGame(); for (let i = 1; i < n; i++) { H.S.phase = 'reward'; H.sim.nextNight() } H.S.gold = 300
      const fout = {}, soort = new Set(), tel = { metingen: 0, dubbel: 0 }, zicht = e => e.offsetParent && getComputedStyle(e).visibility !== 'hidden' && e.getBoundingClientRect().width > 2
      // losse stukken, dus geen ouder en kind samen
      const Q = ['#hl', '#hc>*', '#say>*', '#hr>*', '#who>*', '.shelf', '.start', '.corner>*', '.pow', '.pow em', '.tut .talk', '.hud>.tip>*', '.ring button', '.ring em', '.ring .lab', '.st-bark', '#pad button']
      const kijk = (wat) => { H.ui.refresh(); H.ui.update(0); tel.metingen++
        const el = Q.flatMap(q => [...document.querySelectorAll(q)].filter(zicht).map(e => [q, e, e.getBoundingClientRect()])), st = document.getElementById('stage').getBoundingClientRect()
        for (const [q, e, a] of el) { if (!/^(#pad|.st-bark)/.test(q) && (a.left < st.left - 9 || a.right > st.right + 9 || a.bottom > st.bottom + 9)) fout['buiten beeld ' + q] = wat; for (const [q2, e2, c] of el) if (q < q2 && !e.contains(e2) && !e2.contains(e)) { const x = Math.min(a.right, c.right) - Math.max(a.left, c.left), y = Math.min(a.bottom, c.bottom) - Math.max(a.top, c.top); if (x > 2 && y > 2 && !(/ring|bark/.test(q + q2) && !/tut|say/.test(q + q2))) fout[q + ' x ' + q2 + ` (${x | 0}x${y | 0})`] = wat + ': ' + (e2.textContent || '').slice(0, 30) } }
        const t = ['.tut .talk', '#say>*', '.hud>.tip>h3', '#mods .modal'].filter(q => [...document.querySelectorAll(q)].some(zicht)); if (t.length > 1) { tel.dubbel++; fout['twee teksten ' + t.join(' + ')] = wat }
        const s = document.querySelector('#say>*'); if (s) soort.add(s.className.replace('f-parch ', '').replace('ol ', '')); if (H.S.tut && t[0] === '.tut .talk') soort.add('uitleg:' + H.S.tut.id) }
      kijk('start'); for (let i = 0; i < 6 && document.querySelector('[data-a=news]'); i++) document.querySelector('[data-a=news]').click()
      const zet = (s, t) => { if (H.sim.canPlace(s, t) === null) H.sim.place(s, t) }
      for (let i = 0; i < 12 && H.S.tut?.must; i++) { kijk('prep uitleg'); if (H.S.tut.id === 'move') { const s = H.S.tut.slot; H.sim.move(s, [3, 4, 2, 0, 8].find(q => q !== s && !H.S.traps[q])) } else zet(H.S.tut.slot, 'spikes'); H.update(.2) }
      kijk('prep'); const u = H.S.unlocked; u.forEach((t, i) => zet([2, 6, 3, 7, 1, 8, 11, 12][i] ?? 4, t)); for (const t of document.querySelectorAll('[data-trap]')) { t.click(); kijk('prep gekozen'); t.click() } document.querySelector('#who [data-a^=guest]') && kijk('prep vol')
      H.S.maxHearts = H.S.hearts = 8; H.sim.startNight(); if (H.S.story) H.S.story.flags.on = 1; H.S.gloop.hats = ['h_peasant', 'h_thief', 'h_peasant', 'h_knight']
      let k = 0, rn = H.rng(n * 7); const R = () => rn(); H.on; const t0 = performance.now()
      while (H.S.phase === 'night' && k++ < 3600 && performance.now() - t0 < 14000) { H.update(1 / 15)
        if (k % 8 === 0) kijk('nacht t=' + H.S.t.toFixed(1) + (H.S.tut ? ' ' + H.S.tut.id : ''))
        if (k % 9 === 0) { const h = H.S.heroes.find(h => /lane|hall|steal/.test(h.state)), d = H.S.drops[0]; if (d && R() < .6) H.sim.goTo(d.x, d.lane); else if (h) H.sim.goTo(h.x + 20, h.state === 'lane' ? h.lane : 2); if (h) H.sim.bite(); if (R() < .1) H.sim.slam(); if (h && R() < .2) H.sim.spit(h.x, h.y - 9) }
        if (k % 200 === 120) { H.emit('hatGet', { id: 'h_mage', x: 0, y: 0, fresh: true }); H.emit('achieve', { a: { name: 'Hé, dat Werkt', desc: 'Maak een combinatie' } }); H.emit('combo', { n: 4, x: 200, y: 150, name: 'x' }); document.querySelector('[data-a=traps]')?.click() }
        if (k % 200 === 170) document.querySelector('[data-a=traps]')?.click()
        if (H.S.tut?.freeze) { if (H.S.tut.id === 'lever') H.sim.setRoute((H.S.route + 1) % H.S.lanesOpen); else H.sim.bite() } }
      return { nacht: n, eind: H.S.phase, t: H.S.t | 0, ...tel, soort: [...soort].join(' '), fout }
    }, [n, groot]); console.log(JSON.stringify({ ...r, fout: undefined })); for (const k in r.fout) { mis++; console.log('  MIS', k, '|', r.fout[k]) }
    if (Object.keys(r.fout).length) await p.screenshot({ path: path.join(dir, 'n' + n + '.png') })
  }
  await b.close(); fs.unlinkSync(html); console.log(mis ? mis + ' MIS' : 'ALLES GOED'); process.exit(mis ? 1 : 0)
})().catch(e => { console.log('FOUT', e.message.slice(0, 900)); process.exit(1) })
