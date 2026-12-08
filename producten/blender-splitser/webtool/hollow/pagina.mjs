import { createRequire } from 'module'; const { chromium } = createRequire('/opt/node-tools/node_modules/x.js')('playwright');
// Opent tools/hollow/ van repo dortus (tak webtool-hollow) op 1366 en 390, laadt het voorbeeld (pion), downloadt,
// probeert een te dikke wand en een foute maat, en maakt schermafdrukken. Download gaat naar trimesh-check.py.
import fs from 'fs'; import path from 'path';
const ROOT = process.env.DORTUS || '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const txt = async (p, s) => (await p.textContent(s)).replace(/\s+/g, ' ').trim();
const serve = (page) => page.route(/^https?:\/\/dortus\.test\//, r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' }); });
let errs = 0;
for (const [w, h, tag] of [[1366, 900, '1366'], [390, 844, '390']]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') { errs++; console.log('CONSOLE', m.text()); } });
  page.on('pageerror', e => { errs++; console.log('PAGEERR', e.message); });
  await serve(page);
  await page.goto('http://dortus.test/tools/hollow/');
  await page.screenshot({ path: `shot_${tag}_leeg.png` });
  await page.click('#example');
  await page.waitForFunction(() => /Hollow|Nothing|holes/.test(document.querySelector('#verdict').textContent) && !/Drop in/.test(document.querySelector('#verdict').textContent), null, { timeout: 90000 });
  await page.waitForTimeout(1500);
  console.log(tag, 'verdict:', await txt(page, '#verdict'));
  console.log(tag, 'cijfers:', await txt(page, '#nums'), '| status:', await txt(page, '#status'));
  console.log(tag, 'uitslag in beeld', await page.evaluate(() => { const r = document.querySelector('#results').getBoundingClientRect(); return r.top >= -1 && r.top < innerHeight; }), '| tweede downloadknop', await page.isVisible('#dl2'));
  console.log(tag, 'horizontaal scrollen?', await page.evaluate(() => document.documentElement.scrollWidth > innerWidth));
  await page.screenshot({ path: `shot_${tag}_klaar.png` });
  await page.locator('#tool').screenshot({ path: `shot_${tag}_tool.png` });
  if (tag === '1366') {
    const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#dl')]);
    await dl.saveAs('uit_pagina_pion.stl'); console.log('download:', dl.suggestedFilename());
    await page.uncheck('#cut'); await page.waitForTimeout(600); await page.locator('#view').screenshot({ path: 'shot_1366_heel.png' });
    await page.fill('#wall', '20'); await page.dispatchEvent('#wall', 'input');
    console.log('na wijzigen: dl uit', await page.isDisabled('#dl'), '|', await txt(page, '#status'));
    await page.click('#go'); await page.waitForFunction(() => /Nothing/.test(document.querySelector('#verdict').textContent), null, { timeout: 60000 });
    console.log('wand 20:', await txt(page, '#verdict'));
    await page.fill('#wall', '0.1'); await page.click('#go'); await page.waitForTimeout(300);
    console.log('wand 0.1:', await page.getAttribute('#wall', 'class'), '|', await txt(page, '#status'));
  }
  await ctx.close();
}
const page = await (await browser.newContext({ viewport: { width: 1366, height: 900 } })).newPage();
await serve(page);
await page.goto('http://dortus.test/tools/');
await page.locator('article.tl-card:has(a[href="/tools/hollow/"])').screenshot({ path: 'shot_kaart.png' });
await browser.close();
console.log(errs ? `${errs} CONSOLE-FOUTEN` : '0 console-fouten');
