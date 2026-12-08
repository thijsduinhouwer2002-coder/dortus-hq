import { createRequire } from 'module'; const { chromium } = createRequire('/opt/node-tools/node_modules/x.js')('playwright');
// Nakeuring #1221 (Lotte): links-rechts langs Z naast elkaar op het bed, en waarschuwing bij een klein vlak.
import fs from 'fs'; import path from 'path';
const ROOT = process.env.DORTUS || '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const txt = async (p, s) => (await p.textContent(s)).replace(/\s+/g, ' ').trim();
const settle = async (page) => { await page.waitForTimeout(400); await page.waitForFunction(() => document.querySelector('#status').textContent === '' || /Downloaded/.test(document.querySelector('#status').textContent), null, { timeout: 60000 }); await page.waitForTimeout(700); };
for (const [w, h, tag] of [[1366, 900, '1366'], [390, 844, '390']]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.route(/^https?:\/\/dortus\.test\//, r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' }); });
  await page.goto('http://dortus.test/tools/mirror/');
  await page.click('#example'); await page.waitForFunction(() => /Watertight|Cannot|not/.test(document.querySelector('#verdict').textContent), null, { timeout: 60000 });
  await page.check('input[value=pair]'); await page.click('#axes button[data-k="2"]'); await settle(page);
  console.log(tag, 'links-rechts Z:', await txt(page, '#verdict'));
  await page.screenshot({ path: `nk_${tag}_links-rechts_Z.png` });
  if (tag === '1366') { const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#dl')]); await dl.saveAs('pagina_links-rechts_Z.stl'); console.log('download:', dl.suggestedFilename()); }
  await page.setInputFiles('#file', 'uit_halve_bol.stl'); await page.waitForTimeout(500);
  await page.check('input[value=whole]'); await page.click('#axes button[data-k="2"]'); await settle(page);
  console.log(tag, 'halve bol heel Z:', await txt(page, '#verdict'), '| klasse', await page.getAttribute('#verdict', 'class'));
  await page.screenshot({ path: `nk_${tag}_bol_Z.png` });
  await page.click('#axes button[data-k="0"]'); await settle(page);
  console.log(tag, 'halve bol heel X:', await txt(page, '#verdict'), '| klasse', await page.getAttribute('#verdict', 'class'));
  if (tag === '1366') { const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#dl')]); await dl.saveAs('pagina_bol_heel_X.stl'); }
  await ctx.close();
}
await browser.close();
