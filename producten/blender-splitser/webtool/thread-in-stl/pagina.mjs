import { createRequire } from 'module'; const { chromium } = createRequire('/opt/node-tools/node_modules/x.js')('playwright');
// Opent tools/thread-in-stl/ van repo dortus op 1366 en 390: blok, gat, pen, door, kanten, maten, foute invoer,
// eigen STL (half schild), downloads naar pagina/ voor trimesh-check.py. Draai: DORTUS=/pad/dortus node pagina.mjs
import fs from 'fs'; import path from 'path';
const ROOT = process.env.DORTUS || '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2', '.ttf':'font/ttf', '.txt':'text/plain' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const txt = async (p, s) => (await p.textContent(s)).replace(/\s+/g, ' ').trim();
let errs = 0;
fs.mkdirSync('pagina', { recursive: true });
const wait = async (page) => { await page.waitForTimeout(500); await page.waitForFunction(() => !/Cutting|Adding|Reading|Making/.test(document.querySelector('#status').textContent), null, { timeout: 90000 }); await page.waitForTimeout(800); };
const set = async (page, id, v) => { await page.fill(id, String(v)); await page.dispatchEvent(id, 'input'); };
for (const [w, h, tag] of [[1366, 900, '1366'], [390, 844, '390']]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') { errs++; console.log('CONSOLE', m.text()); } });
  page.on('pageerror', e => { errs++; console.log('PAGEERR', e.message); });
  await page.route(/^https?:\/\/dortus\.test\//, r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' }); });
  await page.goto('http://dortus.test/tools/thread-in-stl/');
  console.log(tag, 'zijscroll:', await page.evaluate(() => document.documentElement.scrollWidth > innerWidth));
  await page.screenshot({ path: `kijken/shot_${tag}_leeg.png` });
  await page.click('#example'); await wait(page);
  console.log(tag, 'blok M8 gat:', await txt(page, '#verdict'), '| dl2', await page.isVisible('#dl2'));
  await page.screenshot({ path: `kijken/shot_${tag}_gat.png` });
  await page.locator('#tool').screenshot({ path: `kijken/shot_${tag}_tool.png` });
  const save = async (naam) => { const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#dl')]); await dl.saveAs(`pagina/${naam}`); console.log('download', dl.suggestedFilename(), '->', naam); };
  await page.check('input[value=stud]'); await wait(page);
  console.log(tag, 'pen:', await txt(page, '#verdict'), '| speling verborgen', await page.isHidden('#clearbox'));
  await page.evaluate(() => document.querySelector('#results').scrollIntoView()); await page.waitForTimeout(400);
  await page.screenshot({ path: `kijken/shot_${tag}_pen.png` });
  if (tag === '1366') {
    await save('blok_pen_M8.stl');
    await page.check('input[value=hole]'); await wait(page); await save('blok_gat_M8.stl');
    await page.selectOption('#size', 'M3'); await wait(page);
    console.log('M3: speling', await page.inputValue('#clearance'), '|', await txt(page, '#sizehint'), '|', await txt(page, '#verdict'));
    await page.selectOption('#size', 'M10'); await page.check('#through'); await wait(page);
    console.log('M10 door:', await txt(page, '#verdict'), '| diepte uit', await page.isDisabled('#length'));
    await save('blok_gat_M10_door.stl');
    await page.uncheck('#through'); await set(page, '#length', 20); await wait(page);
    console.log('M10 20 diep (blok 16):', await txt(page, '#verdict'));
    await set(page, '#length', 10); await set(page, '#dx', 15); await wait(page);
    console.log('bij de rand:', await txt(page, '#verdict'));
    await set(page, '#dx', 20); await wait(page);
    console.log('midden op de rand:', await txt(page, '#verdict'), '| dl uit', await page.isDisabled('#dl'));
    await set(page, '#dx', 0); await set(page, '#clearance', 2); await wait(page);
    console.log('speling 2:', await page.getAttribute('#clearance', 'class'), '|', await txt(page, '#status'), '| dl uit', await page.isDisabled('#dl'));
    await set(page, '#clearance', 0.2); await page.click('#faces button[data-k="front"]'); await page.selectOption('#size', 'M6'); await wait(page);
    console.log('voorkant M6:', await txt(page, '#verdict'));
    await page.screenshot({ path: 'kijken/shot_1366_voor.png' });
    await save('blok_gat_M6_voor.stl');
    await page.check('input[value=stud]'); await wait(page);
    console.log('pen op de voorkant:', await txt(page, '#verdict'));
    await page.setInputFiles('#file', path.join(ROOT, 'tools/mirror/example-half-shield.stl')); await wait(page);
    console.log('schild:', await txt(page, '#fileinfo'), '|', await txt(page, '#verdict'));
    await page.check('input[value=hole]'); await page.click('#faces button[data-k="top"]'); await wait(page);
    console.log('schild boven gat:', await txt(page, '#verdict'));
    await page.screenshot({ path: 'kijken/shot_1366_schild.png' });
  }
  await ctx.close();
}
console.log('console-fouten:', errs);
await browser.close();
