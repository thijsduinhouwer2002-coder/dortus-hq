// node test/baas-beeld.js <map> [aanval,aanval] : beelden van elke baasaanval op vaste tijden (NODE_PATH=$(npm root -g))
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), path = require('path'), fs = require('fs')
const L = [ // aanval, baas, nacht, baas x, Gloop x, momenten na het begin
  ['charge', 'kingpip', 6, 150, 270, [.7, 1.15]], ['crown', 'kingpip', 6, 190, 310, [.7, 1.4, 2.3]], ['call', 'kingpip', 6, 200, 330, [.6, 1.6]],
  ['blink', 'archmage', 12, 120, 370, [.7, 1.15]], ['runes', 'archmage', 12, 180, 320, [1.3, 1.78, 1.95, 2.4]], ['books', 'archmage', 12, 180, 330, [.6, 2]],
  ['icicles', 'frostqueen', 18, 180, 320, [1.4, 1.72, 2.6]], ['glacier', 'frostqueen', 18, 160, 330, [.8, 1.6]], ['skate', 'frostqueen', 18, 130, 330, [.7, 1.2]],
  ['wave', 'baronember', 24, 160, 350, [.7, 1.4, 1.7]], ['coins', 'baronember', 24, 170, 330, [.6, 1.2, 1.9, 2.4]], ['burn', 'baronember', 24, 130, 330, [.7, 1.2]],
  ['suck', 'hatmaker', 30, 170, 300, [.8, 2.2]], ['stomp', 'hatmaker', 30, 170, 340, [.5, 1.6, 2.58, 2.75, 4.2]]]
;(async () => {
  const dir = process.argv[2], only = process.argv[3]?.split(','); fs.mkdirSync(dir, { recursive: true }); const html = path.join(dir, 'spel.html'); execFileSync('python3', [path.join(__dirname, '../build.py'), html])
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1280, height: 720 } }); p.on('pageerror', e => console.log('PAGEERROR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log(m.text()) })
  await p.goto('file://' + html + '?manual=1'); await p.waitForFunction(() => window.H?.ready); await p.addStyleTag({ content: '#ui{visibility:hidden!important}#ui *{visibility:hidden!important}' })
  for (const [k, type, night, bx, gx, times] of L) {
    if (only && !only.includes(k)) continue; let last = 0
    await p.evaluate(([k, type, night, bx, gx]) => {
      H.sim.newGame(); H.sim.skipTut(); H.sim._test.setNight(night); H.sim.skipTut(); H.S.gold = 9999; H.S.unlocked = H.TRAPS.slice(); H.sim.startNight(); H.sim._test.clearQueue(); H.S.route = 1; H.S.gloop.hats = ['h_peasant', 'h_thief', 'h_knight', 'h_mage', 'h_peasant']
      Object.assign(H.S.gloop, { lane: 1, y: 228, x: gx, dir: -1 }); const h = window.B = H.sim._test.spawn(type, { x: bx, lane: 1 }); H.step(.1); h.ai.cd = 99; H.bossai._test.begin(h, k)
    }, [k, type, night, bx, gx])
    for (const t of times) { await p.evaluate(s => H.step(s), t - last); last = t; await p.screenshot({ path: path.join(dir, k + '-' + t + '.png'), clip: { x: 130, y: 300, width: 860, height: 180 } }) }
  }
  await b.close(); fs.unlinkSync(html)
})().catch(e => { console.log('FOUT', e.message); process.exit(1) })
