import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
// Will it fit Part 2: echte schermopname van de bedpasser (lokale kopie van de repo dortus, main) met de tuinkabouter van Poly Haven (CC0) op 26 cm.
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus', MODEL = path.resolve(process.env.MODEL || 'kabouter-260mm.stl');
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
fs.mkdirSync('rauw', { recursive: true });
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const ctx = await browser.newContext({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2,
  recordVideo: { dir: 'rauw', size: { width: 1080, height: 1920 } } });
await ctx.addInitScript(() => {
  addEventListener('DOMContentLoaded', () => {
    const c = document.createElement('div');
    c.innerHTML = '<svg width="26" height="34" viewBox="0 0 13 17"><path d="M1 1 L1 14 L4.5 10.8 L7 16 L9.2 15 L6.8 9.9 L11.5 9.9 Z" fill="#fff" stroke="#000" stroke-width="1.1" stroke-linejoin="round"/></svg>';
    c.id = 'pijl'; c.style.cssText = 'position:fixed;left:0;top:0;z-index:99999;pointer-events:none;transform:translate(270px,700px)';
    document.body.appendChild(c);
    addEventListener('mousemove', e => { c.style.transform = `translate(${e.clientX}px,${e.clientY}px)`; }, true);
    addEventListener('mousedown', () => { c.style.filter = 'drop-shadow(0 0 6px #5847d4)'; }, true);
    addEventListener('mouseup', () => { c.style.filter = ''; }, true);
  });
});
const page = await ctx.newPage();
const T0 = Date.now(); const log = []; const mark = n => { log.push([n, (Date.now() - T0) / 1000]); console.log(n, ((Date.now() - T0) / 1000).toFixed(2)); };
page.on('pageerror', e => console.log('PAGEERR', e.message));
await page.route('http://dortus.test/**', r => {
  let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html';
  const f = path.join(ROOT, p);
  if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
  r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' });
});
await page.goto('http://dortus.test/tools/fit/');
await page.evaluate(() => document.querySelector('#form').scrollIntoView({ block: 'start' }));
await page.waitForTimeout(800);
const center = async sel => { const b = await page.locator(sel).first().boundingBox(); return [b.x + b.width / 2, b.y + b.height / 2]; };
mark('start');
await page.mouse.move(270, 760);
let [x, y] = await center('#drop');
await page.mouse.move(x, y, { steps: 16 });
mark('klik-drop');
await page.mouse.down(); await page.mouse.up();
await page.waitForTimeout(250);
await page.setInputFiles('#file', MODEL);
await page.waitForFunction(() => document.querySelectorAll('#list li').length > 0);
mark('model-in');
await page.waitForTimeout(500);
// naar kijker en lijst
await page.evaluate(() => document.querySelector('#view').scrollIntoView({ behavior: 'smooth', block: 'start' }));
await page.waitForTimeout(900);
mark('lijst-in-beeld');
await page.waitForFunction(() => !document.querySelector('#list .ft-wait'), null, { timeout: 180000 });
mark('geteld');
const rijen = await page.$$eval('#list li', ls => ls.map(l => l.innerText.replace(/\s+/g, ' ').trim()));
console.log(JSON.stringify(rijen, null, 1));
fs.writeFileSync('rauw/rijen.json', JSON.stringify(rijen, null, 1));
await page.waitForTimeout(600);
for (const naam of ['Prusa Core One', 'Bambu Lab H2D', 'Bambu Lab A1']) {
  const knop = page.locator('#list li button.st-link', { hasText: naam }).filter({ hasText: new RegExp('^' + naam.replace(/[/]/g, '\\/') + '$') });
  const b = await knop.first().boundingBox();
  await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 12 });
  await page.mouse.down(); await page.mouse.up();
  mark('toon ' + naam);
  await page.waitForTimeout(naam === 'Bambu Lab A1' ? 3500 : 1500);   // Part 2: het laatste beeld (te groot) langer in beeld
}
mark('eind');
await page.waitForTimeout(800);
fs.writeFileSync('rauw/tijden.json', JSON.stringify(log));
await page.close(); await ctx.close(); await browser.close();
const v = fs.readdirSync('rauw').filter(f => f.endsWith('.webm')).map(f => ['rauw/' + f, fs.statSync('rauw/' + f).mtimeMs]).sort((a, b) => b[1] - a[1])[0][0];
fs.renameSync(v, 'rauw/opname.webm'); console.log('video rauw/opname.webm');
