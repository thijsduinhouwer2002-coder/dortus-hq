// node test/intro.js <uitmap> [rechts|spelen|overslaan|tik] : speelt de opening in echte tijd in een browser en maakt beelden bij elke stap
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), path = require('path'), fs = require('fs')
;(async () => {
  const [dir, how = 'rechts', w = '1280', taal = 'nl'] = process.argv.slice(2); fs.mkdirSync(dir, { recursive: true }); const html = path.resolve(dir, 'i' + process.pid + '.html'); execFileSync('python3', [path.join(__dirname, '../build.py'), html])
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: +w, height: Math.round(w * 9 / 16) }, locale: taal, hasTouch: how === 'tik' }), bad = []
  p.on('pageerror', e => bad.push('PAGEERROR ' + e.message)); p.on('console', m => { if (m.type() === 'error') bad.push(m.text()) })
  await p.goto('file://' + html); await p.waitForFunction(() => window.H?.ready, null, { timeout: 20000 }); await p.waitForTimeout(400)
  await p.evaluate(() => { H.opts.quality = 'low'; window.M = []; const u = H.intro.update, d = H.intro.draw; H.intro.update = t => { const a = performance.now(); u(t); M.u = performance.now() - a }; H.intro.draw = (c, e) => { const a = performance.now(); d(c, e); M.push(M.u + performance.now() - a) } })
  await p.click('[data-a=play]'); await p.waitForFunction(() => H.S.phase === 'intro', null, { timeout: 6000 }).catch(() => {}); if (await p.evaluate(() => H.S.phase) !== 'intro') { await p.screenshot({ path: path.join(dir, 'fout.png') }); console.log('FOUT: intro start niet', await p.evaluate(() => H.S.phase), bad.join('\n').slice(0, 900)); process.exit(1) }
  const t0 = Date.now(), look = () => p.evaluate(() => { const s = H.intro.state; return s ? { step: s.step, gx: Math.round(s.gx), stageX: s.stageX, vx: s.vx, hats: s.gl.hats.length, sub: s.sub, near: s.men.some(m => !/gone|ton|fly|daze|flee/.test(m.st) && m.role !== 'pub' && m.role !== 'dans' && Math.abs(m.x - s.gx - 30) < 34), goal: s.hats.filter(h => h.st === 'ground' && Math.abs(h.x - s.gx) < 160).map(h => h.x)[0], broken: s.broken, teased: s.teased.join(), pie: s.pie } : null })
  const shots = {}, snap = async n => { if (shots[n]) return; shots[n] = 1; await p.screenshot({ path: path.join(dir, how + '-' + n + '.png') }) }
  let last, end; p.evaluate(() => H.on('introEnd', d => window.END = d.village))
  if (how === 'overslaan') { await p.waitForTimeout(1500); await p.click('#intro .i-skip') } else if (how !== 'tik') await p.keyboard.down('d')
  let held = 'd', n = 0; const hold = async k => { if (held === k) return; if (held) await p.keyboard.up(held); held = k; if (k) await p.keyboard.down(k) }
  while (Date.now() - t0 < 110000) {
    const s = await look(); if (!s) break; last = s; const T = (Date.now() - t0) / 1000
    if (T > 1.5) await snap('01-bosrand'); if (s.gx > 330) await snap('02-feest'); if (s.gx > 520) await snap('03-schrik'); for (const x of [700, 850, 1000, 1150]) if (s.gx > x && s.step === 'walk') await snap('04-' + x)
    if (s.step === 'grab') await snap('05-pak' + s.sub); if (s.step === 'chase') { await snap('06-jacht'); if (s.gx > s.stageX + 130) await snap('07-jacht2'); if (s.gx > s.stageX + 260) await snap('08-jacht3') } if (s.step === 'cave') await snap('09-grot'); if (s.step === 'card') { await p.waitForTimeout(2500); await snap('10-kaart') }
    if (how === 'spelen') { if (s.step === 'walk') { if (s.goal !== undefined) await hold(s.goal < s.gx - 12 ? 'a' : 'd'); else await hold('d'); if (s.near) await p.keyboard.press(' '); if (++n % 14 === 0) await p.keyboard.press('w') } else await hold('d') }
    if (how === 'tik' && /walk|chase/.test(s.step)) { await p.touchscreen.tap(w * .82, w * .3); if (s.near) await p.click('#intro .i-roar') }
    await p.waitForTimeout(how === 'spelen' ? 60 : 120)
  }
  const sec = ((Date.now() - t0) / 1000).toFixed(1); if (held) await p.keyboard.up(held); await p.waitForTimeout(1500); await p.screenshot({ path: path.join(dir, how + '-11-nacht1.png') })
  const r = await p.evaluate(() => { const a = M.slice().sort((x, y) => x - y); return { fase: H.S.phase, nacht: H.S.night, village: H.S.story.village, end: window.END, gloop: [H.S.gloop.x, H.S.gloop.y, H.S.gloop.home, H.S.gloop.hats.length], helden: H.S.heroes.length, laag: !!document.getElementById('intro'), ms: a.length ? { midden: +a[a.length >> 1].toFixed(2), p95: +a[a.length * .95 | 0].toFixed(2) } : 0, eigenDorp: !!H.village } })
  console.log(JSON.stringify({ how, sec, laatst: last, ...r }, null, 1)); const ok = r.fase === 'prep' && r.nacht === 1 && r.end && r.gloop[0] === 566 && !r.helden && !r.laag && !bad.length
  if (bad.length) console.log([...new Set(bad)].slice(0, 8).join('\n')); console.log(ok ? 'GOED' : 'FOUT'); await b.close(); fs.unlinkSync(html); process.exit(ok ? 0 : 1)
})().catch(e => { console.log('FOUT', e.message); process.exit(1) })
