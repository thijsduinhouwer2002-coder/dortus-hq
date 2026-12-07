import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
// Opent tools/split/ van repo dortus (tak webtool-knippen) in Chromium, knipt het zwaard en kop.stl, slaat zips en schermafdrukken op.
// Gebruik: NODE_PATH=$(npm root -g) node pagina.mjs (in een map met kop.stl)
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.jpg':'image/jpeg', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
async function run(width, height, model, tag) {
  const ctx = await browser.newContext({ viewport: { width, height }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.route('http://dortus.test/**', r => {
    let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p);
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' });
  });
  await page.goto('http://dortus.test/tools/split/');
  await page.screenshot({ path: `shot_${tag}_leeg.png`, fullPage: false });
  if (model) await page.setInputFiles('#file', model); else await page.click('#example');
  await page.waitForFunction(() => !document.querySelector('#go').disabled);
  const t0 = Date.now();
  await page.click('#go');
  await page.waitForFunction(() => /Done|error|not|Too/i.test(document.querySelector('#status').textContent) && document.querySelector('#status').textContent !== 'Splitting...', null, { timeout: 120000 });
  console.log(tag, 'status:', await page.textContent('#status'), '|', await page.textContent('#sum'), '|', await page.textContent('#sub'), '|', Date.now() - t0, 'ms');
  await page.waitForTimeout(800);
  await page.screenshot({ path: `shot_${tag}.png`, fullPage: true });
  await page.locator('#tool').screenshot({ path: `shot_${tag}_tool.png` });
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#zip')]);
  await dl.saveAs(`page_${tag}.zip`);
  await ctx.close();
}
await run(1366, 900, null, 'zwaard1366');
await run(390, 844, null, 'zwaard390');
await run(1366, 900, 'kop.stl', 'kop1366');
await browser.close();
