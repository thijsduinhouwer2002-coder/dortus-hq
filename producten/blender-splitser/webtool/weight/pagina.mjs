import { createRequire } from 'module'; const { chromium } = createRequire('/opt/node-tools/node_modules/x.js')('playwright');
// Opent tools/weight/ van repo dortus (tak webtool-weger) op 1366 en 390, laadt het zwaard, leest de getallen,
// verandert materiaal, vulling en een foute invoer, schermafdrukken, en klikt 'Split it': de knipper moet het model krijgen.
import fs from 'fs'; import path from 'path';
const ROOT = process.env.DORTUS || '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const txt = async (p, s) => (await p.textContent(s)).replace(/\s+/g, ' ').trim();
for (const [w, h, tag] of [[1366, 900, '1366'], [390, 844, '390']]) {
  const page = await (await browser.newContext({ viewport: { width: w, height: h } })).newPage();
  page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.route('http://dortus.test/**', r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' }); });
  await page.goto('http://dortus.test/tools/weight/');
  await page.screenshot({ path: `shot_${tag}_leeg.png`, fullPage: false });
  await page.click('#example');
  await page.waitForFunction(() => !document.querySelector('#results').hidden, null, { timeout: 60000 });
  await page.waitForTimeout(1500);
  // na laden: staat de uitslag in beeld? (op 390 moet de pagina erheen scrollen, Lotte #1214)
  console.log(tag, 'na laden: scrollY', await page.evaluate(() => Math.round(scrollY)), '| uitslag top in beeld', await page.evaluate(() => { const r = document.querySelector('#results').getBoundingClientRect(); return r.top >= -1 && r.top < innerHeight; }));
  await page.screenshot({ path: `shot_${tag}_na-laden.png`, fullPage: false });
  console.log(tag, 'PLA 15%:', await txt(page, '#results'));
  console.log(tag, 'status:', JSON.stringify(await page.textContent('#status')));
  await page.locator('#tool').screenshot({ path: `shot_${tag}_tool.png` });
  if (tag === '1366') {
    await page.selectOption('#material', { label: 'PETG (1.27 g/cm³)' });
    await page.fill('#infilln', '40'); await page.dispatchEvent('#infilln', 'input');
    console.log('PETG 40%:', await txt(page, '.wt-box.is-main'), '| slider', await page.inputValue('#infill'));
    await page.fill('#density', 'abc'); await page.dispatchEvent('#density', 'input');
    console.log('abc:', await page.getAttribute('#density', 'class'), '|', await page.textContent('#status'), '|', await page.inputValue('#material'));
    await page.fill('#density', '1.04'); await page.dispatchEvent('#density', 'input');
    console.log('1.04 kiest:', await page.locator('#material option:checked').textContent(), '| status', JSON.stringify(await page.textContent('#status')));
    await page.fill('#copies', '3'); await page.dispatchEvent('#copies', 'input');
    console.log('3 stuks:', await txt(page, '.wt-box.is-main'));
    await page.click('#tosplit');
    await page.waitForURL(/tools\/split/, { timeout: 15000 });
    await page.waitForFunction(() => /example-sword/.test(document.querySelector('#fileinfo')?.textContent || ''), null, { timeout: 30000 }).catch(() => {});
    console.log('knipper:', page.url(), '|', await page.textContent('#fileinfo'));
  }
}
await browser.close();
