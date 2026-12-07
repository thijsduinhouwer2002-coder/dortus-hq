import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
// Meetproef (dortus-hq#1080): opent tools/split/ en een printerpagina van repo dortus (tak webtool-meten-3mf),
// zet een spion op window.umami, laadt een model, knipt, downloadt zip en 3MF, en toont welke events afgaan.
// Gebruik: NODE_PATH=$(npm root -g) node test/meten.mjs  (vanuit producten/blender-splitser/webtool)
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus';
const OUT = process.env.OUT || '.';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.jpg':'image/jpeg', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
let fout = 0;
async function run(url, width, height, model, tag) {
  const ctx = await browser.newContext({ viewport: { width, height }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  page.on('pageerror', e => { fout++; console.log('PAGEERR', e.message); });
  await page.addInitScript(() => { window.__ev = []; window.umami = { track: (n, d) => window.__ev.push([n, d]) }; });
  await page.route('https://analytics.amami.dev/**', r => r.fulfill({ status: 200, body: '', contentType: 'text/javascript' }));
  await page.route('http://dortus.test/**', r => {
    let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p);
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' });
  });
  await page.goto(url);
  if (model) await page.setInputFiles('#file', model); else await page.click('#example');
  await page.waitForFunction(() => !document.querySelector('#go').disabled, null, { timeout: 30000 });
  await page.click('#go');
  await page.waitForFunction(() => /Done|error|not|Too/i.test(document.querySelector('#status').textContent) && document.querySelector('#status').textContent !== 'Splitting...', null, { timeout: 120000 });
  console.log(tag, 'status:', await page.textContent('#status'), '|', await page.textContent('#sum'));
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#zip')]);
  const [dl2] = await Promise.all([page.waitForEvent('download'), page.click('#mf')]);
  console.log(tag, 'downloads:', dl.suggestedFilename(), dl2.suggestedFilename());
  const ev = await page.evaluate(() => window.__ev);
  for (const [n, d] of ev) console.log(tag, 'EVENT', n, JSON.stringify(d));
  for (const n of ['split-bestand-geladen', 'split-klaar', 'split-zip', 'split-3mf']) if (!ev.some(e => e[0] === n)) { fout++; console.log(tag, 'MIST', n); }
  if (JSON.stringify(ev).match(/\.(stl|3mf|obj)"/i)) { fout++; console.log(tag, 'FOUT: bestandsnaam in event'); }
  const pro = await page.$$eval('#pro a.st-lock', as => as.map(a => [a.getAttribute('data-umami-event'), a.getAttribute('data-umami-event-plek'), a.href.includes('utm_source=') && a.href.includes('click-cuts'), a.offsetParent !== null]));
  console.log(tag, 'pro-knoppen:', JSON.stringify(pro));
  if (pro.length !== 3 || !pro.every(p => p[0] === 'koop-gumroad-click-cuts' && p[2] && p[3])) { fout++; console.log(tag, 'FOUT pro-knoppen'); }
  console.log(tag, 'scrollW', await page.evaluate(() => document.documentElement.scrollWidth), 'van', width);
  await page.waitForTimeout(800);
  await page.locator('#result').screenshot({ path: `${OUT}/meten_${tag}_uitslag.png` });
  await page.screenshot({ path: `${OUT}/meten_${tag}.png`, fullPage: false });
  await ctx.close();
}
await run('http://dortus.test/tools/split/', 1366, 900, null, 'split1366');
await run('http://dortus.test/tools/split/', 390, 844, null, 'split390');
await run('http://dortus.test/tools/split/prusa-mk4/', 390, 844, 'formaten/blok.obj', 'mk4obj390');
await browser.close();
console.log(fout ? `FOUTEN: ${fout}` : 'ALLES GOED');
process.exit(fout ? 1 : 0);
