import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
async function run(width, height, tag, act) {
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
  await page.goto('http://dortus.test/tools/thread/');
  await page.waitForFunction(() => document.querySelector('#status').textContent.startsWith('Done.') || document.querySelector('#status').classList.contains('is-error'), null, { timeout: 60000 });
  if (act) { await act(page); await page.click('#go'); await page.waitForTimeout(300); await page.waitForFunction(() => document.querySelector('#status').textContent.startsWith('Done.'), null, { timeout: 60000 }); }
  console.log(tag, await page.textContent('#status'), '|', await page.textContent('#sum'), '|', await page.textContent('#sub'), '|', (await page.textContent('#fit')).replace(/\s+/g,' '));
  await page.waitForTimeout(800);
  await page.screenshot({ path: `shot_${tag}.png`, fullPage: true });
  await page.locator('#tool').screenshot({ path: `shot_${tag}_tool.png` });
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#zip')]);
  await dl.saveAs(`page_${tag}.zip`);
  const sw = await page.evaluate(() => document.documentElement.scrollWidth);
  console.log(tag, 'scrollWidth', sw);
  await ctx.close();
}
await run(1366, 900, 'std1366');
await run(390, 844, 'std390');
await run(1366, 900, 'rod390x', async (p) => { await p.selectOption('#head', 'none'); await p.fill('#length', '40'); await p.fill('#clear', '0.05'); });
await run(390, 844, 'm3_390', async (p) => { await p.selectOption('#size', 'M3'); });
await run(1366, 900, 'herhaal1366', async (p) => { for (let i = 0; i < 3; i++) { await p.click('#go'); await p.waitForTimeout(200); await p.waitForFunction(() => document.querySelector('#status').textContent.startsWith('Done.'), null, { timeout: 60000 }); } });
await run(390, 844, 'custom390', async (p) => { await p.selectOption('#size', 'custom'); await p.fill('#d', '40'); await p.fill('#p', '3'); await p.fill('#length', '15'); });
await browser.close();
