import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
// Echte pagina tools/split/ in Chromium met de kapotte proefmodellen (#1093): meldingen, zip, schermen op 1366 en 390.
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.jpg':'image/jpeg', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
async function run(width, height, model, tag) {
  const ctx = await browser.newContext({ viewport: { width, height }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.addInitScript(() => { window.umami = { track: (n, d) => { (window.__ev = window.__ev || []).push([n, d]); } }; });
  await page.route('http://dortus.test/**', r => {
    let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p);
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' });
  });
  await page.route('**/cloud.umami.is/**', r => r.fulfill({ status: 200, body: '' }));
  await page.goto('http://dortus.test/tools/split/');
  if (model) await page.setInputFiles('#file', model); else await page.click('#example');
  await page.waitForFunction(() => !document.querySelector('#go').disabled);
  await page.click('#go');
  await page.waitForFunction(() => { const t = document.querySelector('#status').textContent; return t === 'Done.' || document.querySelector('#status').classList.contains('is-error'); }, null, { timeout: 120000 });
  const ev = await page.evaluate(() => (window.__ev || []).map(e => e[0] + JSON.stringify(e[1])));
  console.log(tag, '| status:', await page.textContent('#status'), '| sum:', await page.textContent('#sum'), '| fixed:', await page.textContent('#fixed'), '| ev:', ev.join(' '));
  await page.waitForTimeout(800);
  await page.locator('#tool').screenshot({ path: `shot_${tag}.png` });
  if (await page.isVisible('#zip')) { const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#zip')]); await dl.saveAs(`page_${tag}.zip`); }
  await ctx.close();
}
await run(390, 844, null, 'zwaard390');
await run(1366, 900, 'kapot/2_open_gat.stl', 'gat1366');
await run(390, 844, 'kapot/2_open_gat.stl', 'gat390');
await run(390, 844, 'kapot/5_open_schaal.stl', 'schaal390');
await browser.close();
