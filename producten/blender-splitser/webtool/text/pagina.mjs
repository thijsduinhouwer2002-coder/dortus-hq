import { createRequire } from 'module'; const { chromium } = createRequire('/opt/node-tools/node_modules/x.js')('playwright');
// Opent tools/text/ van repo dortus (tak webtool-text) op 1366 en 390: naamplaatje, reliëf en graveren, kanten,
// foute invoer, eigen STL (half schild), downloads voor trimesh-check.py. Draai: DORTUS=/pad/dortus node pagina.mjs
import fs from 'fs'; import path from 'path';
const ROOT = process.env.DORTUS || '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2', '.ttf':'font/ttf', '.txt':'text/plain' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const txt = async (p, s) => (await p.textContent(s)).replace(/\s+/g, ' ').trim();
let errs = 0;
const wait = async (page) => { await page.waitForTimeout(500); await page.waitForFunction(() => !/Shaping|Reading|Making/.test(document.querySelector('#status').textContent), null, { timeout: 60000 }); await page.waitForTimeout(700); };
for (const [w, h, tag] of [[1366, 900, '1366'], [390, 844, '390']]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') { errs++; console.log('CONSOLE', m.text()); } });
  page.on('pageerror', e => { errs++; console.log('PAGEERR', e.message); });
  await page.route(/^https?:\/\/dortus\.test\//, r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' }); });
  await page.goto('http://dortus.test/tools/text/');
  await page.screenshot({ path: `shot_${tag}_leeg.png` });
  await page.click('#example'); await wait(page);
  console.log(tag, 'voorbeeld:', await txt(page, '#verdict'), '| uitslag in beeld', await page.evaluate(() => { const r = document.querySelector('#results').getBoundingClientRect(); return r.top >= -1 && r.top < innerHeight; }), '| dl2', await page.isVisible('#dl2'));
  await page.fill('#text', 'MAX'); await page.dispatchEvent('#text', 'input'); await page.fill('#height', '12'); await page.dispatchEvent('#height', 'input');
  await page.fill('#dx', '4'); await page.dispatchEvent('#dx', 'input'); await wait(page);
  console.log(tag, 'MAX 12 mm:', await txt(page, '#verdict'));
  await page.screenshot({ path: `shot_${tag}_klaar.png` });
  await page.locator('#tool').screenshot({ path: `shot_${tag}_tool.png` });
  await page.evaluate(() => document.querySelector('#results').scrollIntoView()); await page.waitForTimeout(400);
  await page.screenshot({ path: `shot_${tag}_uitslag.png` });
  if (tag === '1366') {
    const save = async (naam) => { const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#dl')]); await dl.saveAs(naam); console.log('download', dl.suggestedFilename(), '->', naam); };
    await save('pagina_tag_reliëf.stl');
    await page.check('input[value=engrave]'); await wait(page);
    console.log('graveren:', await txt(page, '#verdict'));
    await page.screenshot({ path: 'shot_1366_graveren.png' });
    await save('pagina_tag_graveren.stl');
    await page.fill('#depth', '5'); await page.dispatchEvent('#depth', 'input'); await wait(page);
    console.log('graveren 5 mm (plaat 3):', await txt(page, '#verdict'));
    await page.fill('#depth', '0'); await page.dispatchEvent('#depth', 'input'); await wait(page);
    console.log('diepte 0:', await page.getAttribute('#depth', 'class'), '|', await txt(page, '#status'), '| dl uit', await page.isDisabled('#dl'));
    await page.fill('#depth', '1'); await page.dispatchEvent('#depth', 'input');
    await page.fill('#dx', '30'); await page.dispatchEvent('#dx', 'input'); await wait(page);
    console.log('over de rand:', await txt(page, '#verdict'));
    await page.click('#faces button[data-k="front"]'); await wait(page);
    console.log('voorkant (3 mm hoog, tekst 12):', await txt(page, '#verdict'));
    // eigen STL: half schild van de spiegel
    await page.setInputFiles('#file', path.join(ROOT, 'tools/mirror/example-half-shield.stl')); await wait(page);
    console.log('schild:', await txt(page, '#fileinfo'), '|', await txt(page, '#verdict'));
    await page.check('input[value=raise]'); await page.fill('#height', '6'); await page.dispatchEvent('#height', 'input'); await wait(page);
    for (const k of ['front', 'right', 'top']) { await page.click(`#faces button[data-k="${k}"]`); await wait(page); console.log('schild', k, ':', await txt(page, '#verdict')); await page.screenshot({ path: `shot_1366_schild_${k}.png` }); }
    await save('pagina_schild_reliëf_top.stl');
    await page.fill('#text', '  '); await page.dispatchEvent('#text', 'input'); await wait(page);
    console.log('lege tekst:', await txt(page, '#status'), '| dl uit', await page.isDisabled('#dl'));
  }
  await ctx.close();
}
console.log('console-fouten:', errs);
await browser.close();
