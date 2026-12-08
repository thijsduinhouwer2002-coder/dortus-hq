import { createRequire } from 'module'; const { chromium } = createRequire('/opt/node-tools/node_modules/x.js')('playwright');
// Opent tools/mirror/ van repo dortus (tak webtool-spiegel) op 1366 en 390, laadt het voorbeeld (half schild),
// probeert de drie standen en de assen, een foute gap, downloadt en legt de download naast de Node-uitkomst.
import fs from 'fs'; import path from 'path';
const ROOT = process.env.DORTUS || '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const txt = async (p, s) => (await p.textContent(s)).replace(/\s+/g, ' ').trim();
for (const [w, h, tag] of [[1366, 900, '1366'], [390, 844, '390']]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.route(/^https?:\/\/dortus\.test\//, r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' }); });
  await page.goto('http://dortus.test/tools/mirror/');
  await page.screenshot({ path: `shot_${tag}_leeg.png` });
  await page.click('#example');
  await page.waitForFunction(() => /Watertight|Cannot|not/.test(document.querySelector('#verdict').textContent), null, { timeout: 60000 });
  await page.waitForTimeout(1500);
  console.log(tag, 'na laden: scrollY', await page.evaluate(() => Math.round(scrollY)), '| uitslag in beeld', await page.evaluate(() => { const r = document.querySelector('#results').getBoundingClientRect(); return r.top >= -1 && r.top < innerHeight; }));
  console.log(tag, 'stand', await page.evaluate(() => document.querySelector('input[name=mode]:checked').value), '| verdict:', await txt(page, '#verdict'), '| zij:', await txt(page, '#sidehint'));
  await page.screenshot({ path: `shot_${tag}_heel.png` });
  console.log(tag, 'tweede downloadknop zichtbaar', await page.isVisible('#dl2'));
  await page.locator('#tool').screenshot({ path: `shot_${tag}_tool.png` });
  if (tag === '1366') {
    const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#dl')]);
    await dl.saveAs('pagina_heel_X.stl'); console.log('download:', dl.suggestedFilename());
    await page.check('input[value=pair]'); await page.waitForTimeout(800);
    console.log('links-rechts:', await txt(page, '#verdict'));
    await page.screenshot({ path: 'shot_1366_links-rechts.png' });
    await page.fill('#gap', '-3'); await page.dispatchEvent('#gap', 'input'); await page.waitForTimeout(600);
    console.log('gap -3:', await page.getAttribute('#gap', 'class'), '|', await page.textContent('#status'), '| dl uit', await page.isDisabled('#dl'));
    await page.fill('#gap', '10'); await page.dispatchEvent('#gap', 'input'); await page.waitForTimeout(800);
    const [dl2] = await Promise.all([page.waitForEvent('download'), page.click('#dl')]);
    await dl2.saveAs('pagina_links-rechts_X.stl'); console.log('download:', dl2.suggestedFilename());
    await page.check('input[value=flip]'); await page.click('#axes button[data-k="1"]'); await page.waitForTimeout(800);
    console.log('spiegel Y:', await txt(page, '#verdict'));
    await page.screenshot({ path: 'shot_1366_spiegel.png' });
    const [dl3] = await Promise.all([page.waitForEvent('download'), page.click('#dl')]);
    await dl3.saveAs('pagina_spiegel_Y.stl'); console.log('download:', dl3.suggestedFilename());
    await page.check('input[value=whole]'); await page.waitForTimeout(800);
    console.log('heel langs Y:', await txt(page, '#verdict'), '| zij:', await txt(page, '#sidehint'));
    await page.click('#axes button[data-k="0"]'); await page.selectOption('#side', 'high'); await page.waitForTimeout(800);
    console.log('heel X hoge kant:', await txt(page, '#verdict'));
  }
  await ctx.close();
}
// /tools/ kaart
const page = await (await browser.newContext({ viewport: { width: 1366, height: 900 } })).newPage();
await page.route(/^https?:\/\/dortus\.test\//, r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' }); });
await page.goto('http://dortus.test/tools/');
await page.locator('article.tl-card:has(a[href="/tools/mirror/"])').screenshot({ path: 'shot_kaart.png' });
await browser.close();
