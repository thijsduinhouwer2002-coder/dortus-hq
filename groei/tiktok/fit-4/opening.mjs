import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
// Will it fit Part 4, versie 2 van de opening (Lotte #1254): de echte kijker van de gratis knipper met de 4 delen van de olifant,
// scherp op ware grootte (1080x874, geen vergroting), zonder muispijl, draai die begint op het zijaanzicht.
// Lokale kopie van de repo dortus (main); knip.js, app.js en index.html md5 gelijk aan live (zie LEESMIJ).
// Gebruik: node opening.mjs  (schrijft rauw/open/f000.png ... en rauw/open-som.txt)
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus', MODEL = path.resolve(process.env.MODEL || 'olifant-340mm.stl');
const N = +(process.env.N || 120), STAP = +(process.env.STAP || 3);
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2', '.wasm':'application/wasm' };
fs.mkdirSync('rauw/open', { recursive: true });
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const page = await browser.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
page.on('pageerror', e => console.log('PAGEERR', e.message));
await page.route('http://dortus.test/**', r => {
  let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html';
  const f = path.join(ROOT, p);
  if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
  r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' });
});
await page.goto('http://dortus.test/tools/split/');
await page.setInputFiles('#file', MODEL);
await page.waitForFunction(() => !document.querySelector('#go').disabled, null, { timeout: 120000 });
console.log('printer', await page.$eval('#printer', s => s.options[s.selectedIndex].text));
await page.click('#go');
await page.waitForFunction(() => !document.querySelector('#result').hidden, null, { timeout: 300000 });
const som = await page.$eval('#sum', e => e.innerText); console.log('SOM', som); fs.writeFileSync('rauw/open-som.txt', som);
// Alleen de kijker, vast op 540x437 (zelfde plek en maat als de opening van versie 1, maar nu echt in 1080x874 gerenderd).
await page.addStyleTag({ content: '#view{position:fixed!important;left:0!important;top:0!important;width:540px!important;height:437px!important;z-index:9999;background:#eceef4!important;border:0!important;border-radius:0!important;margin:0!important}' });
await page.waitForTimeout(1500);
const vb = await page.locator('#view').boundingBox();
const cx = vb.x + vb.width / 2, cy = vb.y + vb.height / 2;
await page.mouse.move(cx, cy);
for (let i = 0; i < +(process.env.UIT || 2); i++) { await page.mouse.wheel(0, 100); await page.waitForTimeout(150); }   // iets verder weg, hele olifant in beeld
await page.waitForTimeout(1200);
// Begin-draai: STARTPX naar links/rechts zonder op te nemen, zodat de draai op het zijaanzicht begint.
const start = +(process.env.STARTPX || 0);
if (start) { await page.mouse.down(); await page.mouse.move(cx + start, cy, { steps: 20 }); await page.mouse.up(); await page.waitForTimeout(1500); }
await page.mouse.down();
let x = cx;
for (let i = 0; i < N; i++) {
  await page.locator('#view').screenshot({ path: `rauw/open/f${String(i).padStart(3, '0')}.png` });
  x += STAP; await page.mouse.move(x, cy, { steps: 1 });
}
await page.mouse.up();
await browser.close();
console.log('klaar', N, 'beelden');
