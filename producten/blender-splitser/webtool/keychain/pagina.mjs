import { createRequire } from 'module'; const { chromium } = createRequire('/opt/node-tools/node_modules/x.js')('playwright');
// Opent tools/keychain/ van repo dortus (tak webtool-keychain) op 1366 en 390: vormen, gaten, reliëf en graveren,
// foute invoer, losse letters, downloads voor trimesh-check.py. Draai: DORTUS=/pad/dortus node pagina.mjs
import fs from 'fs'; import path from 'path';
const ROOT = process.env.DORTUS || '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2', '.ttf':'font/ttf', '.txt':'text/plain' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const txt = async (p, s) => (await p.textContent(s)).replace(/\s+/g, ' ').trim();
let errs = 0;
const wait = async (page) => { await page.waitForTimeout(500); await page.waitForFunction(() => !/Making/.test(document.querySelector('#status').textContent) && !/Loading/.test(document.querySelector('#verdict').textContent), null, { timeout: 60000 }); await page.waitForTimeout(700); };
const set = async (page, id, v) => { await page.fill('#' + id, v); await page.dispatchEvent('#' + id, 'input'); await wait(page); };
for (const [w, h, tag] of [[1366, 900, '1366'], [390, 844, '390']]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') { errs++; console.log('CONSOLE', m.text()); } });
  page.on('pageerror', e => { errs++; console.log('PAGEERR', e.message); });
  await page.route(/^https?:\/\/dortus\.test\//, r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' }); });
  await page.goto('http://dortus.test/tools/keychain/'); await wait(page);
  console.log(tag, 'start:', await txt(page, '#verdict'), '| dl aan', !(await page.isDisabled('#dl')));
  await page.screenshot({ path: `shot_${tag}_start.png` });
  await page.locator('#tool').screenshot({ path: `shot_${tag}_tool.png` });
  await page.evaluate(() => document.querySelector('#results').scrollIntoView()); await page.waitForTimeout(400);
  await page.screenshot({ path: `shot_${tag}_uitslag.png` });
  if (tag === '1366') {
    const save = async (sel, naam) => { const [dl] = await Promise.all([page.waitForEvent('download'), page.click(sel)]); await dl.saveAs(naam); console.log('download', dl.suggestedFilename(), '->', naam); };
    await save('#dl', 'pagina_rounded_left.stl'); await save('#dlp', 'pagina_tweekleur_plaat.stl'); await save('#dll', 'pagina_tweekleur_letters.stl');
    for (const [s, hl] of [['tag', 'left'], ['round', 'top'], ['outline', 'left']]) {
      await page.click(`#shapes button[data-k="${s}"]`); await page.click(`#holes button[data-k="${hl}"]`); await wait(page);
      console.log(s, hl, ':', await txt(page, '#verdict'));
      await page.screenshot({ path: `shot_1366_${s}.png` }); await save('#dl', `pagina_${s}_${hl}.stl`);
    }
    await set(page, 'text', 'Sam\nJones'); console.log('twee regels outline:', await txt(page, '#verdict'));
    await page.screenshot({ path: 'shot_1366_tweeregels.png' });
    await page.click('#shapes button[data-k="rounded"]'); await page.check('input[value=engrave]'); await set(page, 'text', 'LEO');
    console.log('graveren:', await txt(page, '#verdict'), '| tweekleur verborgen', await page.isHidden('#twocol'));
    await page.screenshot({ path: 'shot_1366_graveren.png' }); await save('#dl', 'pagina_graveren.stl');
    await set(page, 'depth', '4'); console.log('graveren 4 in plaat 3:', await txt(page, '#verdict'));
    await set(page, 'depth', '0'); console.log('diepte 0:', await page.getAttribute('#depth', 'class'), '|', await txt(page, '#status'), '| dl uit', await page.isDisabled('#dl'));
    await set(page, 'depth', '1'); await page.check('input[value=raise]');
    await page.click('#shapes button[data-k="outline"]'); await set(page, 'margin', '1'); await set(page, 'spacing', '8'); await set(page, 'text', 'I I');
    console.log('losse letters:', await txt(page, '#verdict'));
    await set(page, 'text', ' '); console.log('lege tekst:', await txt(page, '#status'), '| dl uit', await page.isDisabled('#dl'));
  }
  await ctx.close();
}
console.log('console-fouten:', errs);
await browser.close();
