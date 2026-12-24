// node test/story-spel.js <uitmap> [breedte] [taal]: echte tijd, echte muis: spelen, dorp overslaan, hoofdstuk, gesprek, uitleg, en daarna alle gesprekken van nacht 2 tot 31 via het gewone verloop
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), path = require('path'), fs = require('fs')
;(async () => {
  const [dir, w = '1280', taal = 'nl'] = process.argv.slice(2); fs.mkdirSync(dir, { recursive: true }); const html = path.resolve(dir, 's' + process.pid + '.html'); execFileSync('python3', [path.join(__dirname, '../build.py'), html])
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: +w, height: w * 9 / 16 }, locale: taal }), err = new Set(); p.on('pageerror', e => err.add(e.message)); p.on('console', m => m.type() === 'error' && err.add(m.text().slice(0, 300)))
  await p.goto('file://' + html + '?manual=1'); await p.waitForFunction(() => window.H?.ready); const st = s => p.evaluate(s => { for (let i = 0; i < s * 20; i++) H.update(.05); H.draw() }, s), now = () => p.evaluate(() => [H.S.phase, H.S.night, H.story.active, H.story.now?.id])
  await st(.3); await p.click('[data-a=play]'); await st(.5); console.log('na spelen', await now()); await p.evaluate(() => H.intro.skip()); await st(.3)
  for (let i = 0; i < 60 && (await now())[0] === 'intro'; i++) await st(.5)
  await st(.2); console.log('na dorp', await now(), await p.evaluate(() => JSON.stringify(H.S.story.village))); await p.screenshot({ path: dir + '/a.png' }); await p.mouse.click(w / 2, w / 4); await st(.6); await p.mouse.click(w / 2, w / 4); await st(1); await p.screenshot({ path: dir + '/b.png' }); await p.click('[data-st=skip]'); await st(.5); console.log('klaar', await now()); await p.waitForTimeout(400); await p.screenshot({ path: dir + '/c.png' })
  const over = [], big = []
  for (let n = 1; n <= 30; n++) { // winnen, naar de volgende nacht, alles lezen met de muis
    await p.evaluate(() => { H.sim.skipTut(); H.S.gold += 100; for (let s = 0; s < 10; s++) H.sim.place(s, 'spikes'); H.sim.startNight(); H.sim._test.finish(true); if (H.S.night < 30) H.sim.nextNight() }); await st(.15); const l = []
    for (let k = 0; k < 30; k++) { const q = await now(); if (!q[2]) break; if (l.at(-1) !== q[3]) l.push(q[3])
      const r = await p.evaluate(() => { const bad = []; for (const e of document.querySelectorAll('.st-box p, .st-box h1, .st-box h2, .st-box b, .st-e')) if (e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).display !== 'inline') bad.push('breed ' + e.textContent); const o = document.querySelector('.st-say'); if (o && o.scrollHeight > o.clientHeight + 4) bad.push('hoog ' + o.textContent); for (const e of document.querySelectorAll('.st-opt')) if (e.scrollHeight > e.clientHeight + 2) bad.push('kaart ' + e.textContent); const m = document.querySelector('#mods .modal'); if (m && m.getClientRects().length) bad.push('venster eroverheen'); return bad }); over.push(...r)
      if (q[3][0] === '?') { await st(.6); await p.click('.st-opt >> nth=' + n % 2); await st(1.9) } else { await p.mouse.click(w / 2, w / 4); await st(.8) } }
    console.log(n < 30 ? n + 1 : 'einde', l.join(' '), (await now()).slice(0, 3).join(' ')) }
  await p.waitForTimeout(500); await p.screenshot({ path: dir + '/d.png' }); console.log('te groot:', [...new Set(over)], 'fouten:', [...err]); await b.close(); fs.unlinkSync(html)
})().catch(e => { console.log('FOUT', e.message.slice(0, 600)); process.exit(1) })
