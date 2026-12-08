import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
// Part 7: echte schermopname van de knipper (lokale kopie van de repo dortus, main). Versie 3: tuinkabouter van 50 cm (Poly Haven, CC0) op een Creality K1.
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus', MODEL = path.resolve(process.env.MODEL || 'vaas-400mm.stl'), PRINTER = process.env.PRINTER || 'A1MINI';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const ctx = await browser.newContext({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2, acceptDownloads: true,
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
page.on('filechooser', fc => fc.setFiles(MODEL).catch(()=>{}));
page.on('pageerror', e => console.log('PAGEERR', e.message));
await page.route('http://dortus.test/**', r => {
  let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html';
  const f = path.join(ROOT, p);
  if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
  r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' });
});
await page.goto('http://dortus.test/tools/split/');
await page.evaluate(() => document.querySelector('#form').scrollIntoView({ block: 'start' }));
await page.waitForTimeout(600);
const center = async sel => { const b = await page.locator(sel).boundingBox(); return [b.x + b.width / 2, b.y + b.height / 2]; };
mark('start');
await page.mouse.move(270, 760);
let [x, y] = await center('#drop');
await page.mouse.move(x, y, { steps: 18 });
mark('klik-drop');
await page.mouse.down(); await page.mouse.up();
await page.waitForTimeout(300);
await page.setInputFiles('#file', MODEL);
await page.waitForFunction(() => !document.querySelector('#go').disabled);
mark('model-in');
await page.waitForTimeout(1300);
[x, y] = await center('#printer');
await page.mouse.move(x, y, { steps: 14 });
await page.mouse.down(); await page.mouse.up();
await page.selectOption('#printer', PRINTER);
mark('printer');
if (process.env.SCALE) {                     // versie 4 (Daan #1212): Size in beeld, zodat er geen los snippertje uit komt
  await page.waitForTimeout(900);
  [x, y] = await center('#scale');
  await page.mouse.move(x, y, { steps: 12 });
  await page.mouse.click(x, y, { clickCount: 3 });
  await page.keyboard.type(process.env.SCALE, { delay: 140 });
  mark('schaal');
}
await page.waitForTimeout(900);
[x, y] = await center('#go');
await page.mouse.move(x, y, { steps: 14 });
await page.waitForTimeout(250);
await page.mouse.down(); await page.mouse.up();
mark('split');
await page.waitForFunction(() => !document.querySelector('#result').hidden && /parts/.test(document.querySelector('#sum').textContent), null, { timeout: 180000 });
mark('klaar');
await page.waitForTimeout(700);
console.log('status', await page.textContent('#status'), '|', await page.textContent('#sum'), '|', await page.textContent('#sub'));
await page.evaluate(() => document.querySelector('#view').scrollIntoView({ behavior: 'smooth', block: 'center' }));
await page.waitForTimeout(900);
mark('view');
await page.evaluate(() => { document.querySelector('#pijl').style.display = 'none'; });   // geen pijl in de kijker (Daan #1162)
const vb = await page.locator('#view').boundingBox();
const cx = vb.x + vb.width / 2, cy = vb.y + vb.height / 2;
await page.mouse.move(cx, cy, { steps: 10 });
for (let i = 0; i < 1; i++) { await page.mouse.wheel(0, -120); await page.waitForTimeout(90); }
mark('zoom');
await page.mouse.down();
await page.mouse.move(cx + 110, cy, { steps: 30 });   // alleen om de staande as draaien: de vaas blijft van opzij herkenbaar (Daan #1162)
await page.mouse.up();
mark('gedraaid');
await page.waitForTimeout(500);
await page.evaluate(() => window.scrollBy({ top: 330, behavior: 'smooth' }));
await page.waitForTimeout(1500);
mark('lijst');
await page.waitForTimeout(2200);
mark('eind');
const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#zip')]);
await dl.saveAs('rauw/delen.zip');
fs.writeFileSync('rauw/tijden.json', JSON.stringify(log));
await page.close(); await ctx.close(); await browser.close();
const v = fs.readdirSync('rauw').filter(f => f.endsWith('.webm')).map(f => ['rauw/' + f, fs.statSync('rauw/' + f).mtimeMs]).sort((a, b) => b[1] - a[1])[0][0];
fs.renameSync(v, 'rauw/opname.webm'); console.log('video rauw/opname.webm');
