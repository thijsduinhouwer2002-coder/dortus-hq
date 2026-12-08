import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
// Kan-punt 5 Lotte #1206: bij 'Fits when turned' staat het model gedraaid in beeld. Toren 20 x 40 x 200 op eigen bed 300 x 300 x 100.
import fs from 'fs'; import path from 'path';
const ROOT = process.env.DORTUS || '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const page = await (await browser.newContext({ viewport: { width: 1366, height: 900 } })).newPage();
page.on('pageerror', e => console.log('PAGEERR', e.message));
page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
await page.route('http://dortus.test/**', r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' }); });
await page.goto('http://dortus.test/tools/fit/');
await page.setInputFiles('#file', 'toren.stl');
await page.waitForFunction(() => document.querySelectorAll('.ft-row').length === 9 && !document.querySelector('.ft-wait'), null, { timeout: 60000 });
await page.fill('#cx', '300'); await page.fill('#cy', '300'); await page.fill('#cz', '100'); await page.click('#own');
await page.waitForTimeout(800);
console.log('eigen:', (await page.locator('.ft-row').last().innerText()).replace(/\s+/g, ' '));
console.log('label:', await page.evaluate(() => [...document.querySelectorAll('#view p')].map(p => p.textContent).join(' | ')));
await page.locator('#view').screenshot({ path: 'shot_gedraaid.png' });
// voorbeeld: tip dat het zwaard nergens past
await page.goto('http://dortus.test/tools/fit/'); await page.click('#example');
await page.waitForFunction(() => /example sword is 1 meter/.test(document.querySelector('#verdict').textContent), null, { timeout: 30000 });
console.log('voorbeeld:', (await page.textContent('#verdict')).replace(/\s+/g, ' '));
await browser.close();
