// Joints you can print? Part 2 (#1250): echte opname van de gratis gewricht-maker met de haai (Poly Haven, CC0). Klik op de staart, Make joint, delen.
// Joints you can print? Part 1 versie 2 (#1171): echte opname van de gratis gewricht-maker (zelfde bestanden als dortus.com/tools/joint/)
// met de eigen ledenpop (CC0 Dortus). Klik op de nek, Make joint, delen. Meetverzoeken geblokkeerd.
import { createRequire } from 'module'; const { chromium } = createRequire('/home/claude/.npm-global/lib/node_modules/x.js')('playwright');
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2', '.wasm':'application/wasm' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
fs.rmSync('rauw/web', { recursive: true, force: true }); fs.mkdirSync('rauw/web', { recursive: true });
const ctx = await browser.newContext({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2, acceptDownloads: true, });
await ctx.addInitScript(() => { addEventListener('DOMContentLoaded', () => {
  const c = document.createElement('div'); c.id = 'pijl';
  c.innerHTML = '<svg width="30" height="39" viewBox="0 0 13 17"><path d="M1 1 L1 14 L4.5 10.8 L7 16 L9.2 15 L6.8 9.9 L11.5 9.9 Z" fill="#fff" stroke="#000" stroke-width="1.1" stroke-linejoin="round"/></svg>';
  c.style.cssText = 'position:fixed;left:0;top:0;z-index:99999;pointer-events:none;transform:translate(400px,330px)';
  document.body.appendChild(c);
  addEventListener('mousemove', e => { c.style.transform = `translate(${e.clientX}px,${e.clientY}px)`; }, true);
  addEventListener('mousedown', () => { c.style.filter = 'drop-shadow(0 0 7px #5847d4)'; }, true);
  addEventListener('mouseup', () => { c.style.filter = ''; }, true); }); });
await ctx.route('**/*', r => { const u = new URL(r.request().url());
  if (u.hostname === 'dortus.test') { let p = u.pathname; if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p);
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); return r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' }); }
  if (/jsdelivr|unpkg|cdnjs|fonts\.g/.test(u.hostname)) return r.continue(); return r.abort(); });


const page = await ctx.newPage();
page.on('pageerror', e => console.log('PAGEERR', e.message));
await page.goto('http://dortus.test/tools/joint/');
await page.setInputFiles('#file', 'haai.stl');
await page.waitForFunction(() => /triangles/.test(document.querySelector('#fileinfo').textContent), null, { timeout: 60000 });
await page.evaluate(() => window.scrollTo(0, document.querySelector('#view').getBoundingClientRect().top + scrollY - 50));
await page.waitForTimeout(1200);
if (process.env.DIR) { await page.selectOption('#dir', process.env.DIR); await page.waitForTimeout(800); }
if (process.env.PROEF) { await page.screenshot({ path: 'rauw/proef.png' }); await browser.close(); process.exit(0); }
let k = 0; const shot = async (clip) => page.screenshot({ path: `rauw/web/${String(k++).padStart(3, '0')}.png`, clip });
const TX = +(process.env.TX || 178), TY = +(process.env.TY || 236);
const V = { x: 20, y: 40, width: 500, height: 889 };
await page.mouse.move(380, 330);
for (let i = 0; i < 4; i++) await shot(V);
for (let i = 1; i <= 14; i++) { await page.mouse.move(380 + (TX - 380) * i / 14, 330 + (TY - 330) * i / 14); await shot(V); }
await page.mouse.down(); await shot(V); await page.mouse.up();
await page.waitForTimeout(300);
for (let i = 0; i < 14; i++) await shot(V);
const where = await page.textContent('#where'); console.log('where', where);
const nKlik = k;
await page.evaluate(() => document.querySelector('#go').scrollIntoView({ block: 'center' }));
await page.waitForTimeout(400);
const b = await page.locator('#go').boundingBox(); const gx = b.x + b.width / 2, gy = b.y + b.height / 2;
// Lotte #1251 moet 3: ingezoomd op de knop, muis op de knop op het klikmoment, en pas na de klik naar het resultaat.
const ZW = 480, ZH = Math.round(480 * 16 / 9);
const G = { x: Math.max(0, Math.min(540 - ZW, gx - ZW / 2)), y: Math.max(0, gy - ZH * 0.45), width: ZW, height: ZH };
await page.mouse.move(gx + 70, gy + 120);
for (let i = 1; i <= 12; i++) { await page.mouse.move(gx + 70 - 70 * i / 12, gy + 120 - 120 * i / 12); await shot(G); }
for (let i = 0; i < 6; i++) await shot(G);
await page.mouse.down(); for (let i = 0; i < 4; i++) await shot(G); await page.mouse.up();
await page.waitForFunction(() => !document.querySelector('#result').hidden, null, { timeout: 120000 });
const sum = await page.textContent('#sum'), sub = await page.textContent('#sub'); console.log('sum', sum, '|', sub);
const nMake = k;
await page.evaluate(() => window.scrollTo(0, document.querySelector('#view').getBoundingClientRect().top + scrollY - 50));
await page.mouse.move(530, 940); await page.waitForTimeout(900);
for (let i = 0; i < 18; i++) await shot(V);
for (const a of await page.locator('#files a').all()) { const [dl] = await Promise.all([page.waitForEvent('download'), a.click()]); await dl.saveAs('rauw/' + dl.suggestedFilename()); console.log('stl', dl.suggestedFilename()); }
fs.writeFileSync('rauw/web.json', JSON.stringify({ nKlik, nMake, n: k, where, sum, sub }));
await browser.close(); console.log('beelden', k);
