import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2', '.json':'application/json', '.wasm':'application/wasm' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
async function run(host, pro, out) {
  const ctx = await browser.newContext({ viewport: { width: 1366, height: 900 }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.route(`http://${host}/**`, r => {
    let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p);
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' });
  });
  await page.goto(`http://${host}/tools/split/`); await page.waitForTimeout(500);
  if (pro) {
    await page.click('#prokeybox summary'); await page.fill('#prokey', 'TEST-SPLIT-PRO'); await page.click('#prounlock'); await page.waitForTimeout(500);
    await page.check('#pmag'); await page.check('#pflat');
  }
  await page.click('#example'); await page.selectOption('#printer', 'A1');
  await page.waitForFunction(() => !document.querySelector('#go').disabled);
  await page.click('#go');
  await page.waitForFunction(() => /Done/.test(document.querySelector('#status').textContent), null, { timeout: 180000 });
  console.log(out, await page.textContent('#sum'), '|', await page.textContent('#sub'));
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#zip')]);
  await dl.saveAs(out);
  await page.screenshot({ path: out.replace('.zip', '.png') });
  await ctx.close();
}
await run('dortus.test', false, 'gratis.zip');
await run('localhost:8765', true, 'pro.zip');
await browser.close();
