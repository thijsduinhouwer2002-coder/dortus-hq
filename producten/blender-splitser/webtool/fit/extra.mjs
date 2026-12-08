import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
// Extra: inch-doos (hint naar schaaltool) en een open doos (melding, geen delen) op tools/fit/, 1366 breed.
import fs from 'fs'; import path from 'path';
const ROOT = process.env.DORTUS || '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml' };
const quad = (a, b, c, d) => [...a, ...b, ...c, ...a, ...c, ...d];
const t = [...quad([0,0,0],[0,20,0],[300,20,0],[300,0,0]), ...quad([0,0,0],[300,0,0],[300,0,30],[0,0,30]), ...quad([300,0,0],[300,20,0],[300,20,30],[300,0,30])];
const head = 'solid open\n' + Array.from({ length: t.length / 9 }, (_, i) => `facet normal 0 0 0\nouter loop\n${[0,1,2].map(k => `vertex ${t[i*9+k*3]} ${t[i*9+k*3+1]} ${t[i*9+k*3+2]}`).join('\n')}\nendloop\nendfacet`).join('\n') + '\nendsolid open\n';
fs.writeFileSync('open-balk.stl', head);
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const page = await (await browser.newContext({ viewport: { width: 1366, height: 900 } })).newPage();
page.on('pageerror', e => console.log('PAGEERR', e.message));
await page.route('http://dortus.test/**', r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' }); });
await page.goto('http://dortus.test/tools/fit/');
for (const f of ['../scale/doos_inch.stl', 'open-balk.stl']) {
  await page.setInputFiles('#file', f);
  await page.waitForFunction(() => document.querySelectorAll('.ft-row').length === 9 && !document.querySelector('.ft-wait'), null, { timeout: 60000 });
  console.log(f, '|', (await page.textContent('#verdict')), '|', (await page.locator('.ft-row').nth(1).innerText()).replace(/\s+/g, ' '), '|', await page.textContent('#status'));
}
await browser.close();
