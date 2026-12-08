import { createRequire } from 'module'; const { chromium } = createRequire('/opt/node-tools/node_modules/x.js')('playwright');
// Open doos (twee driehoeken weg) in tools/mirror/: spiegel moet 'not watertight' melden met repair-link, half naar heel moet weigeren.
import fs from 'fs'; import path from 'path';
const ROOT = process.env.DORTUS || '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const page = await (await browser.newContext({ viewport: { width: 1366, height: 900 } })).newPage();
page.on('pageerror', e => console.log('PAGEERR', e.message));
await page.route(/^https?:\/\/dortus\.test\//, r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' }); });
await page.goto('http://dortus.test/tools/mirror/');
await page.setInputFiles('#file', 'open_doos.stl');
await page.waitForFunction(() => /Mirrored|Watertight/.test(document.querySelector('#verdict').textContent), null, { timeout: 60000 });
console.log('spiegel:', (await page.textContent('#verdict')).trim(), '| repair-link', await page.isVisible('#torepair'), '| download aan', !(await page.isDisabled('#dl')));
await page.check('input[value=whole]'); await page.waitForTimeout(1000);
console.log('heel:', (await page.textContent('#verdict')).trim(), '| download aan', !(await page.isDisabled('#dl')));
await browser.close();
