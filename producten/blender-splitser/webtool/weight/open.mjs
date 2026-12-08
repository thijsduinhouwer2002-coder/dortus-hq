import { createRequire } from 'module'; const { chromium } = createRequire('/opt/node-tools/node_modules/x.js')('playwright');
// Open model (../fit/open-balk.stl): melding 'not closed', volume 'rough', reparatie-link zichtbaar.
import fs from 'fs'; import path from 'path';
const ROOT = process.env.DORTUS || '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const page = await (await browser.newContext({ viewport: { width: 1366, height: 900 } })).newPage();
page.on('pageerror', e => console.log('PAGEERR', e.message));
await page.route('http://dortus.test/**', r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' }); });
await page.goto('http://dortus.test/tools/weight/');
await page.setInputFiles('#file', '../fit/open-balk.stl');
await page.waitForFunction(() => !document.querySelector('#results').hidden, null, { timeout: 60000 });
console.log('status:', await page.textContent('#status'));
console.log('volume:', await page.textContent('#volume'), '| reparatie zichtbaar:', await page.isVisible('#repairhint'));
await page.goto('http://dortus.test/tools/weight/'); await page.click('#example');
await page.waitForFunction(() => !document.querySelector('#results').hidden, null, { timeout: 60000 });
console.log('zwaard reparatie zichtbaar:', await page.isVisible('#repairhint'));
await browser.close();
