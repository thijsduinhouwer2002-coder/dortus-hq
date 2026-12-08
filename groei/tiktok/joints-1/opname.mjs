import { createRequire } from 'module'; const { chromium } = createRequire('/home/claude/.npm-global/lib/node_modules/x.js')('playwright');
// Joints you can print? Part 1 (#1171): echte schermopname van de gratis gewricht-maker (dortus.com/tools/joint/),
// zelfde bestanden als live (md5 gecheckt), met de voorbeeldarm van Dortus (CC0). Meetverzoeken worden geblokkeerd.
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2', '.wasm':'application/wasm' };
fs.rmSync('rauw', { recursive: true, force: true }); fs.mkdirSync('rauw');
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const ctx = await browser.newContext({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2, acceptDownloads: true,
  recordVideo: { dir: 'rauw', size: { width: 1080, height: 1920 } } });
await ctx.addInitScript(() => {
  addEventListener('DOMContentLoaded', () => {
    const c = document.createElement('div');
    c.innerHTML = '<svg width="26" height="34" viewBox="0 0 13 17"><path d="M1 1 L1 14 L4.5 10.8 L7 16 L9.2 15 L6.8 9.9 L11.5 9.9 Z" fill="#fff" stroke="#000" stroke-width="1.1" stroke-linejoin="round"/></svg>';
    c.style.cssText = 'position:fixed;left:0;top:0;z-index:99999;pointer-events:none;transform:translate(270px,700px)';
    document.body.appendChild(c);
    addEventListener('mousemove', e => { c.style.transform = `translate(${e.clientX}px,${e.clientY}px)`; }, true);
    addEventListener('mousedown', () => { c.style.filter = 'drop-shadow(0 0 6px #5847d4)'; }, true);
    addEventListener('mouseup', () => { c.style.filter = ''; }, true);
  });
});
await ctx.route('**/*', r => {
  const u = new URL(r.request().url());
  if (u.hostname === 'dortus.test') {
    let p = u.pathname; if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p);
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    return r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' });
  }
  if (/jsdelivr|unpkg|cdnjs|fonts\.g/.test(u.hostname)) return r.continue();
  console.log('geblokkeerd', u.hostname); return r.abort();
});
const page = await ctx.newPage();
const T0 = Date.now(); const log = []; const mark = n => { log.push([n, (Date.now() - T0) / 1000]); console.log(n, ((Date.now() - T0) / 1000).toFixed(2)); };
page.on('pageerror', e => console.log('PAGEERR', e.message));
page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
await page.goto('http://dortus.test/tools/joint/');
await page.evaluate(() => window.scrollTo(0, document.querySelector('#view').getBoundingClientRect().top + scrollY - 50));
await page.waitForTimeout(900);
const center = async sel => { const b = await page.locator(sel).boundingBox(); return [b.x + b.width / 2, b.y + b.height / 2]; };
mark('start');
await page.mouse.move(270, 820);
let [x, y] = await center('#example');
await page.mouse.move(x, y, { steps: 16 });
mark('klik-voorbeeld');
await page.mouse.down(); await page.mouse.up();
await page.waitForFunction(() => /triangles/.test(document.querySelector('#fileinfo').textContent), null, { timeout: 60000 });
mark('model-in');
await page.waitForTimeout(900);
const vb = await page.locator('#view').boundingBox();
const cx = vb.x + vb.width / 2, cy = vb.y + vb.height / 2;
await page.mouse.move(cx + 6, cy - 4, { steps: 16 });
await page.waitForTimeout(200);
mark('klik-model');
await page.mouse.down(); await page.mouse.up();
await page.waitForTimeout(1100);
console.log('where', await page.textContent('#where'));
await page.evaluate(() => window.scrollBy({ top: 600, behavior: 'smooth' }));
await page.waitForTimeout(900);
[x, y] = await center('#go');
await page.mouse.move(x, y, { steps: 14 });
await page.waitForTimeout(200);
mark('make');
await page.mouse.down(); await page.mouse.up();
await page.waitForFunction(() => !document.querySelector('#result').hidden, null, { timeout: 120000 });
mark('klaar');
console.log('sum', await page.textContent('#sum'), '|', await page.textContent('#sub'));
await page.waitForTimeout(600);
await page.evaluate(() => window.scrollTo({ top: document.querySelector('#view').getBoundingClientRect().top + scrollY - 50, behavior: 'smooth' }));
await page.waitForTimeout(1000);
mark('delen');
const vb2 = await page.locator('#view').boundingBox();
const dx = vb2.x + vb2.width / 2, dy = vb2.y + vb2.height / 2;
await page.mouse.move(dx, dy, { steps: 10 });
for (let i = 0; i < 3; i++) { await page.mouse.wheel(0, -120); await page.waitForTimeout(150); }
await page.waitForTimeout(400);
mark('zoom');
// scherpe beelden van de kijker met de uitslag: per beeld een klein stukje draaien, dan een schermafdruk op 2x
fs.mkdirSync('rauw/delen', { recursive: true });
await page.evaluate(() => { document.querySelector('#result').style.visibility = 'hidden'; for (const d of document.querySelectorAll('body > div')) if (d.style.zIndex === '99999') d.style.display = 'none'; });
await page.mouse.down();
for (let i = 0; i < 84; i++) {
  await page.mouse.move(dx + i * 1.6, dy + Math.sin(i / 20) * 6);
  await page.screenshot({ path: `rauw/delen/${String(i).padStart(3, '0')}.png`, clip: { x: 105, y: 40, width: 330, height: 587 } });
}
await page.mouse.up();
await page.evaluate(() => { document.querySelector('#result').style.visibility = ''; for (const d of document.querySelectorAll('body > div')) if (d.style.zIndex === '99999') d.style.display = ''; });
mark('gedraaid');
await page.waitForTimeout(700);
await page.evaluate(() => document.querySelector('#result').scrollIntoView({ behavior: 'smooth', block: 'center' }));
await page.waitForTimeout(1200);
mark('uitslag');
await page.waitForTimeout(2200);
mark('eind');
fs.writeFileSync('rauw/view.json', JSON.stringify({ vb, vb2 }));
for (const a of await page.locator('#files a').all()) { const [dl] = await Promise.all([page.waitForEvent('download'), a.click()]); await dl.saveAs('rauw/' + dl.suggestedFilename()); }
fs.writeFileSync('rauw/tijden.json', JSON.stringify(log));
await page.close(); await ctx.close(); await browser.close();
const v = fs.readdirSync('rauw').filter(f => f.endsWith('.webm'))[0];
fs.renameSync('rauw/' + v, 'rauw/opname.webm'); console.log('video rauw/opname.webm');
