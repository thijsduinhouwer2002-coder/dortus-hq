import { createRequire } from 'module'; const { chromium } = createRequire(process.cwd() + '/x.js')('playwright');
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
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
  if (model) await page.setInputFiles('#file', model); else await page.click('#example');
  await page.waitForFunction(() => !document.querySelector('#go').disabled, null, { timeout: 30000 });
  console.log(tag, 'file:', await page.textContent('#fileinfo'));
  await page.click('#go');
  await page.waitForFunction(() => /Done|error|not|Too/i.test(document.querySelector('#status').textContent) && document.querySelector('#status').textContent !== 'Splitting...', null, { timeout: 120000 });
  console.log(tag, 'status:', await page.textContent('#status'), '|', await page.textContent('#sum'), '|', await page.textContent('#sub'));
  console.log(tag, 'scrollW', await page.evaluate(() => document.documentElement.scrollWidth));
  await page.waitForTimeout(800);
  await page.locator('#tool').screenshot({ path: `shot_${tag}_tool.png` }); await page.locator('#view').screenshot({ path: `shot_${tag}_view.png` });
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#zip')]);
  await dl.saveAs(`page_${tag}.zip`);
  const [dl2] = await Promise.all([page.waitForEvent('download'), page.click('#mf')]);
  await dl2.saveAs(`page_${tag}.3mf`); console.log(tag, '3mf download:', dl2.suggestedFilename());
  await ctx.close();
}
await run(1366, 900, 'zwaard-bambu.3mf', 'bambu1366');
await run(390, 844, 'vorm.obj', 'obj390');
await run(1366, 900, null, 'zwaard1366');
await browser.close();
