import { createRequire } from 'module'; const { chromium } = createRequire('/opt/node-tools/node_modules/x.js')('playwright');
// Opent tools/orient/ van repo dortus (tak webtool-orient) op 1366 en 390, laadt het voorbeeld (T-beugel),
// kiest kanten, wisselt de hoek, downloadt, en maakt schermafdrukken. Ook de kaart op /tools/.
import fs from 'fs'; import path from 'path';
const ROOT = process.env.DORTUS || '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const txt = async (p, s) => (await p.textContent(s)).replace(/\s+/g, ' ').trim();
let errs = 0;
for (const [w, h, tag] of [[1366, 900, '1366'], [390, 844, '390']]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') { errs++; console.log('CONSOLE', m.text()); } });
  page.on('pageerror', e => { errs++; console.log('PAGEERR', e.message); });
  await page.route(/^https?:\/\/dortus\.test\//, r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' }); });
  await page.goto('http://dortus.test/tools/orient/');
  await page.screenshot({ path: `shot_${tag}_leeg.png` });
  await page.click('#example');
  await page.waitForFunction(() => document.querySelectorAll('.or-side').length > 0, null, { timeout: 60000 });
  await page.waitForTimeout(1500);
  console.log(tag, 'uitslag in beeld', await page.evaluate(() => { const r = document.querySelector('#results').getBoundingClientRect(); return r.top >= -1 && r.top < innerHeight; }), '| status:', await txt(page, '#status'));
  console.log(tag, 'kanten:', (await page.$$eval('.or-side', bs => bs.map(b => b.textContent.replace(/\s+/g, ' ').trim()))).join(' || '));
  console.log(tag, 'verdict:', await txt(page, '#verdict'));
  console.log(tag, 'tweede downloadknop zichtbaar', await page.isVisible('#dl2'), '| breedte pagina', await page.evaluate(() => document.documentElement.scrollWidth));
  await page.screenshot({ path: `shot_${tag}_beste.png` });
  await page.locator('#tool').screenshot({ path: `shot_${tag}_tool.png` });
  if (tag === '1366') {
    const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#dl')]);
    await dl.saveAs('pagina_beste.stl'); console.log('download:', dl.suggestedFilename());
    // "As loaded" kiezen: verdict en oranje armen
    const asl = page.locator('.or-side', { hasText: 'As loaded' });
    await asl.click(); await page.waitForTimeout(800);
    console.log('as loaded:', await txt(page, '#verdict'));
    await page.locator('#results').screenshot({ path: 'shot_1366_zoals-geladen.png' });
    const [dl2] = await Promise.all([page.waitForEvent('download'), page.click('#dl')]);
    await dl2.saveAs('pagina_zoals-geladen.stl');
    await page.selectOption('#angle', '55'); await page.waitForTimeout(800);
    console.log('hoek 55, gekozen blijft:', await txt(page, '.or-side[aria-pressed=true]'), '| verdict:', await txt(page, '#verdict'));
    await page.goto('http://dortus.test/tools/');
    await page.locator('a.tl-art[href="/tools/orient/"]').scrollIntoViewIfNeeded();
    await page.locator('article.tl-card', { has: page.locator('a[href="/tools/orient/"]') }).first().screenshot({ path: 'shot_kaart.png' });
  }
  await ctx.close();
}
console.log('console-fouten:', errs);
await browser.close();
