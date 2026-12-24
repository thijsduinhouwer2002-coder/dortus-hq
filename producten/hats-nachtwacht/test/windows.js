// xvfb-run -a node test/windows.js <map met het linux-programma>: start, speel, sluit, start opnieuw, voortgang moet blijven
const { _electron } = require('playwright'), path = require('path'), fs = require('fs'), os = require('os')
;(async () => {
  const dir = path.resolve(process.argv[2]), data = fs.mkdtempSync(path.join(os.tmpdir(), 'hats-')), fout = []
  const start = async () => { const a = await _electron.launch({ executablePath: path.join(dir, 'hats'), args: [path.join(dir, 'resources/app'), '--no-sandbox', '--user-data-dir=' + data] }), p = await a.firstWindow(); p.on('pageerror', e => fout.push(e.message)); await p.waitForFunction(() => window.H?.ready, null, { timeout: 30000 }); return [a, p] }
  let [a, p] = await start(); await p.waitForTimeout(1000); await p.click('[data-a=play]'); await p.waitForTimeout(800)
  await p.evaluate(() => { H.sim.skipTut(); H.S.phase = 'reward'; H.sim.nextNight(); H.S.gold = 321 }); await p.waitForTimeout(500)
  const goud = await p.evaluate(() => { H.sim.place(1, 'spikes'); return [H.S.night, H.S.gold] }); await p.waitForTimeout(1500)
  if (process.argv[3]) await p.screenshot({ path: process.argv[3] }); await a.close()
  ;[a, p] = await start(); await p.waitForTimeout(1000); const knop = await p.$$eval('#ui button', b => b.map(x => x.textContent.trim())); await p.click('[data-a=play],[data-a=continue]'); await p.waitForTimeout(800)
  const na = await p.evaluate(() => [H.S.night, H.S.gold, !!H.S.traps[1]]); await a.close()
  console.log('voor', goud, 'na', na, 'knoppen', knop, 'fouten', fout); const ok = na[0] === goud[0] && na[1] === goud[1] && na[2] && !fout.length; console.log(ok ? 'ALLES GOED' : 'FOUT'); process.exit(ok ? 0 : 1)
})().catch(e => { console.log('FOUT', e.message.slice(0, 600)); process.exit(1) })
