// node tools/shot.js <uit.png> "<js die in de pagina draait>" [breedte] : bouwt een eigen kopie, tijd stap voor stap, toont fouten
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), path = require('path'), fs = require('fs')
;(async () => {
  const [out, js = '', w = '1280'] = process.argv.slice(2), html = path.resolve(out) + '.html'
  execFileSync('python3', [path.join(__dirname, '../build.py'), html])
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: +w, height: Math.round(w * 9 / 16) } })
  p.on('pageerror', e => console.log('PAGEERROR', e.message)); p.on('console', m => { if (m.type() !== 'warning') console.log(m.type(), m.text()) })
  await p.goto('file://' + html + '?manual=1'); await p.waitForFunction(() => window.H?.ready, null, { timeout: 15000 })
  const r = await p.evaluate(async s => { const f = new (Object.getPrototypeOf(async () => {}).constructor)(s); const r = await f(); H.draw(); return r }, js)
  if (r !== undefined) console.log(JSON.stringify(r, null, 1))
  await p.screenshot({ path: out }); await b.close(); fs.unlinkSync(html)
})().catch(e => { console.log('FOUT', e.message); process.exit(1) })
