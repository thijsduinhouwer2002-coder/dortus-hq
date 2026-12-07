import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
// Koude opening (K1, K2 nakeuring #1083): dezelfde echte knipper (dortus.com/tools/split/, lokale kopie, md5 gelijk aan live),
// zelfde toren en printer, maar scherp (2x pixels), zonder muispijl en met de hele toren in beeld.
// Per beeld draait de toren een klein stukje (echte muissleep in de viewer), daarna een schermafdruk van de viewer: 45 beelden = 1,5 s op 30 bps.
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus', MODEL = path.resolve(process.env.MODEL || 'buste-350mm.stl'), PRINTER = process.env.PRINTER || 'A1MINI';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const ctx = await browser.newContext({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
const page = await ctx.newPage();
page.on('pageerror', e => console.log('PAGEERR', e.message));
await page.route('http://dortus.test/**', r => {
  let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html';
  const f = path.join(ROOT, p);
  if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
  r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' });
});
await page.goto('http://dortus.test/tools/split/');
await page.setInputFiles('#file', MODEL);
await page.waitForFunction(() => !document.querySelector('#go').disabled);
await page.selectOption('#printer', PRINTER);
await page.click('#go');
await page.waitForFunction(() => !document.querySelector('#result').hidden && /parts/.test(document.querySelector('#sum').textContent), null, { timeout: 180000 });
console.log('sum', await page.textContent('#sum'));
await page.evaluate(() => document.querySelector('#view').scrollIntoView({ block: 'center' }));
await page.waitForTimeout(800);
const vb = await page.locator('#view').boundingBox();
const cx = vb.x + vb.width / 2, cy = vb.y + vb.height / 2;
const ZOOM = Number(process.env.ZOOM || 1);
await page.mouse.move(cx, cy);
for (let i = 0; i < ZOOM; i++) { await page.mouse.wheel(0, -120); await page.waitForTimeout(150); }
await page.waitForTimeout(500);
fs.mkdirSync('rauw/hook', { recursive: true });
await page.mouse.down();
for (let i = 0; i < 45; i++) {
  await page.mouse.move(cx + i * 2, cy, { steps: 1 });
  await page.waitForTimeout(40);
  await page.locator('#view').screenshot({ path: `rauw/hook/${String(i).padStart(3, '0')}.png` });
}
await page.mouse.up();
await browser.close();
console.log('45 beelden in rauw/hook/');
