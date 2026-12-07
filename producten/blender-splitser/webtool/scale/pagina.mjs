// Test van tools/scale/ in Chromium: drie modellen schalen, downloaden, doorgeven naar de knipper, schermafdrukken.
import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus', HERE = path.dirname(new URL(import.meta.url).pathname);
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
async function ctxPage(width, height) {
  const ctx = await browser.newContext({ viewport: { width, height }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.route('http://dortus.test/**', r => {
    let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p);
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' });
  });
  await page.route('https://analytics.amami.dev/**', r => r.fulfill({ status: 200, body: '', contentType: 'text/javascript' }));
  await page.goto('http://dortus.test/tools/scale/');
  return { ctx, page };
}
const verdict = (p) => p.evaluate(() => document.querySelector('#verdict').innerText.replace(/\s+/g, ' '));
async function download(p, out) {
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#dl')]);
  await dl.saveAs(path.join(HERE, out)); console.log('download', out, dl.suggestedFilename());
}
async function load(p, file) {
  if (file === 'voorbeeld') await p.click('#example'); else await p.setInputFiles('#file', path.join(HERE, file));
  await p.waitForFunction(() => !document.querySelector('#dl').disabled);
  console.log('geladen', await p.textContent('#fileinfo'), '|', await p.textContent('#now'));
}

// 1366: zwaard naar 800 mm lang (met slot), dan zonder slot Z apart
{
  const { ctx, page } = await ctxPage(1366, 900);
  await load(page, 'voorbeeld');
  console.log('zwaard 100%:', await verdict(page));
  const vals = await page.evaluate(() => ['x','y','z'].map(i => +document.getElementById(i).value));
  const k = vals.indexOf(Math.max(...vals)); const ax = ['x','y','z'][k];
  await page.fill('#' + ax, '800');
  console.log('zwaard', ax, '= 800:', await page.evaluate(() => ['x','y','z','pct'].map(i => document.getElementById(i).value).join(' / ')), '|', await verdict(page));
  await page.waitForTimeout(800);
  await page.screenshot({ path: path.join(HERE, 'shot_1366.png'), fullPage: true });
  await page.locator('#tool').screenshot({ path: path.join(HERE, 'shot_1366_tool.png') });
  await download(page, 'uit_zwaard_800.stl');
  // knipper: doorgeven
  await page.click('#split');
  await page.waitForURL(/tools\/split\/\?from=scale/);
  await page.waitForFunction(() => /triangles/.test(document.querySelector('#fileinfo').textContent), null, { timeout: 20000 });
  console.log('knipper:', page.url(), '|', await page.textContent('#fileinfo'), '| printer', await page.inputValue('#printer'), '|', await page.textContent('#size'));
  await page.click('#go');
  await page.waitForFunction(() => /Done\.|rror/.test(document.querySelector('#status').textContent) || document.querySelector('#status').classList.contains('is-error'), null, { timeout: 120000 });
  console.log('knipper geknipt:', await page.textContent('#status'), '|', await page.textContent('#sum'));
  await page.waitForTimeout(600);
  await page.locator('#tool').screenshot({ path: path.join(HERE, 'shot_knipper_van_schaal.png') });
  // tweede keer laden: overdracht is op, nette melding
  await page.reload(); await page.waitForTimeout(1500);
  console.log('herladen:', await page.textContent('#status'));
  await ctx.close();
}
// 1366: zwaard zonder slot, alleen Z naar 50 mm
{
  const { ctx, page } = await ctxPage(1366, 900);
  await load(page, 'voorbeeld');
  await page.uncheck('#lock'); await page.fill('#z', '50');
  console.log('zonder slot z=50:', await page.evaluate(() => ['x','y','z','pct'].map(i => document.getElementById(i).value).join(' / ')));
  await download(page, 'uit_zwaard_z50.stl');
  await ctx.close();
}
// 390: doos in inches, knop inches naar mm; printer Custom
{
  const { ctx, page } = await ctxPage(390, 844);
  await load(page, 'doos_inch.stl');
  console.log('doos status:', await page.textContent('#status'));
  await page.click('[data-mul="25.4"]');
  console.log('doos x25.4:', await page.evaluate(() => ['x','y','z','pct'].map(i => document.getElementById(i).value).join(' / ')), '|', await verdict(page));
  await page.waitForTimeout(800);
  await page.screenshot({ path: path.join(HERE, 'shot_390.png'), fullPage: true });
  console.log('390 scrollWidth', await page.evaluate(() => document.documentElement.scrollWidth));
  await download(page, 'uit_doos_mm.stl');
  await ctx.close();
}
// 390: torus als 3MF naar 120 mm breed, en OBJ op 50 %
{
  const { ctx, page } = await ctxPage(390, 844);
  await load(page, 'torus.3mf');
  await page.fill('#x', '120');
  console.log('torus 3mf x=120:', await page.evaluate(() => ['x','y','z','pct'].map(i => document.getElementById(i).value).join(' / ')), '|', await verdict(page));
  await download(page, 'uit_torus_120.stl');
  await load(page, 'torus.obj');
  await page.fill('#pct', '50');
  await download(page, 'uit_torus_obj_50.stl');
  await page.selectOption('#printer', 'CUSTOM'); await page.fill('#cx', '30'); await page.fill('#cy', '30'); await page.fill('#cz', '30');
  console.log('torus 50% op 30 mm bed:', await verdict(page));
  await ctx.close();
}
await browser.close();
