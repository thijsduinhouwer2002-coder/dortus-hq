import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
async function ctxFor(host, width, height, { ids = null, gum = null } = {}) {
  const ctx = await browser.newContext({ viewport: { width, height }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.route(`http://${host}/**`, r => {
    let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p);
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    let body = fs.readFileSync(f);
    if (ids && p.endsWith('pro.js')) body = body.toString().replace('productIds: []', `productIds: ${JSON.stringify(ids)}`);
    r.fulfill({ status: 200, body, contentType: types[path.extname(f)] || 'application/octet-stream' });
  });
  if (gum) await page.route('https://api.gumroad.com/**', gum);
  return { ctx, page };
}
for (const [pr, w] of [['A1MINI', 1366], ['', 390]]) {
  const { ctx, page } = await ctxFor('localhost:8765', w, 900);
  await page.goto('http://localhost:8765/tools/split/'); await page.waitForTimeout(500);
  await page.click('#prokeybox summary'); await page.fill('#prokey', 'TEST-SPLIT-PRO'); await page.click('#prounlock'); await page.waitForTimeout(300);
  await page.check('#pmag');
  await page.click('#example'); await page.waitForFunction(() => !document.querySelector('#go').disabled);
  if (pr) await page.selectOption('#printer', pr);
  await page.click('#go'); await page.waitForFunction(() => /Done/.test(document.querySelector('#status').textContent), null, { timeout: 180000 });
  console.log(w, pr, await page.textContent('#sum'), '|', await page.textContent('#sub'));
  await page.waitForTimeout(800);
  await page.locator('#sub').scrollIntoViewIfNeeded();
  await page.screenshot({ path: `noot_${w}.png` });
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#zip')]); await dl.saveAs(`noot_${w}.zip`);
  await ctx.close();
}
await browser.close();
