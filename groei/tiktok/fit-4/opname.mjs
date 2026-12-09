import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
// Will it fit Part 4: echte schermopname van de bedpasser en daarna de knipper (lokale kopie van de repo dortus, main) met de houten olifant van Poly Haven (CC0), 34 cm hoog, 39 cm lang.
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus', MODEL = path.resolve(process.env.MODEL || 'olifant-340mm.stl');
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
for (const naam of ['Bambu Lab A1 mini', 'Bambu Lab A1']) {
  const knop = page.locator('#list li button.st-link').filter({ hasText: new RegExp('^' + naam + '$') });
  const b = await knop.first().boundingBox();
  await page.mouse.move(b.x + b.width + 40, b.y + b.height / 2, { steps: 12 });   // pijl naast de naam, niet erop (keuring Part 2, C4)
  await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 4 });
  await page.mouse.down(); await page.mouse.up();
  mark('toon ' + naam);   // direct na de klik, zodat ondertitel en kijker gelijk wisselen
  await page.mouse.move(b.x + b.width + 60, b.y + b.height / 2 + 8, { steps: 6 });
  await page.waitForTimeout(1800);
}
// De knipper in actie. Tik op 'Split it for this printer' in de rij van de A1.
const rij = page.locator('#list li', { has: page.locator('button.st-link', { hasText: /^Bambu Lab A1$/ }) });
const split = rij.locator('a[data-split]');
let sb = await split.boundingBox();
await page.mouse.move(sb.x + sb.width / 2, sb.y + sb.height / 2, { steps: 14 });
mark('naar-split');
await page.waitForTimeout(300);
await Promise.all([page.waitForURL(/tools\/split\//), page.mouse.down().then(() => page.mouse.up())]);
mark('knipper-open');
await page.waitForFunction(() => !document.querySelector('#go').disabled, null, { timeout: 60000 });
await page.evaluate(() => document.querySelector('#form').scrollIntoView({ block: 'start' }));
await page.waitForTimeout(700);
mark('knipper-klaar');
[x, y] = await center('#go');
await page.mouse.move(x, y, { steps: 12 });
await page.mouse.down(); await page.mouse.up();
mark('klik-go');
await page.waitForFunction(() => !document.querySelector('#result').hidden, null, { timeout: 180000 });
await page.evaluate(() => document.querySelector('#view').scrollIntoView({ block: 'start' }));
mark('delen');
const som = await page.$eval('#sum', e => e.innerText); console.log('SOM', som); fs.writeFileSync('rauw/som.txt', som);
// keuring C2: de delen draaien en dichterbij, zodat elk deel als blok te zien is (niet als reepje van opzij)
const vb = await page.locator('#view').boundingBox();
const cx = vb.x + vb.width / 2, cy = vb.y + vb.height / 2;
await page.mouse.move(cx, cy, { steps: 4 });
for (let i = 0; i < 6; i++) { await page.mouse.wheel(0, -120); await page.waitForTimeout(60); }
mark('draai');
await page.mouse.down();
await page.mouse.move(cx - 150, cy + 10, { steps: 40 });
await page.mouse.up();
await page.waitForTimeout(400);
await page.mouse.move(vb.x + vb.width - 20, vb.y + vb.height + 30, { steps: 6 });
await page.waitForTimeout(1200);
mark('eind');
await page.waitForTimeout(800);
fs.writeFileSync('rauw/tijden.json', JSON.stringify(log));
await page.close(); await ctx.close(); await browser.close();
const v = fs.readdirSync('rauw').filter(f => f.endsWith('.webm')).map(f => ['rauw/' + f, fs.statSync('rauw/' + f).mtimeMs]).sort((a, b) => b[1] - a[1])[0][0];
fs.renameSync(v, 'rauw/opname.webm'); console.log('video rauw/opname.webm');
