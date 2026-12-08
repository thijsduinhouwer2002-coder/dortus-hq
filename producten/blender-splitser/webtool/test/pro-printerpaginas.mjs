// Split Pro-vak op de drie printerpagina's (#1136): zichtbaar, eigen utm_source, echte Gumroad (CSP), testcode + magneten knippen, FAQ.
import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus', OUT = process.argv[2] || '.';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
async function ctxFor(host, width, height) {
  const ctx = await browser.newContext({ viewport: { width, height }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.route(`http://${host}/**`, r => {
    let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p);
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream' });
  });
  return { ctx, page };
}
const pages = { 'bambu-lab-a1-mini': 'splittool-a1-mini', 'creality-ender-3': 'splittool-ender-3', 'prusa-mk4': 'splittool-mk4', '': 'splittool' };
for (const [d, src] of Object.entries(pages)) {
  const { ctx, page } = await ctxFor('dortus.test', 1366, 900);
  await page.goto(`http://dortus.test/tools/split/${d}${d ? '/' : ''}`); await page.waitForTimeout(600);
  const r = await page.evaluate(() => ({ box: !document.querySelector('#proopts').hidden, href: document.querySelector('#probuy').href, knop: document.querySelector('#probuy').textContent,
    kaarten: [...document.querySelectorAll('#pro li strong')].map(e => e.textContent), faq: [...document.querySelectorAll('h3')].some(h => /add magnets/.test(h.textContent)) }));
  const u = new URL(r.href);
  console.log(d || 'hoofd', JSON.stringify({ ...r, utmOk: u.searchParams.get('utm_source') === src && u.searchParams.get('utm_medium') === 'pro-koop' }));
  await page.click('#prokeybox summary'); await page.fill('#prokey', 'AAAAAAAA-BBBBBBBB-CCCCCCCC-DDDDDDDD'); await page.click('#prounlock');
  await page.waitForFunction(() => !/Checking/.test(document.querySelector('#promsg').textContent), null, { timeout: 20000 });
  console.log(d || 'hoofd', 'echte Gumroad, nepcode:', await page.textContent('#promsg'));
  await ctx.close();
}
for (const [w, h] of [[1366, 900], [390, 844]]) {
  const { ctx, page } = await ctxFor('localhost:8765', w, h);
  await page.goto('http://localhost:8765/tools/split/prusa-mk4/'); await page.waitForTimeout(600);
  await page.screenshot({ path: `${OUT}/mk4_dicht_${w}.png`, fullPage: true });
  await page.click('#prokeybox summary'); await page.fill('#prokey', 'TEST-SPLIT-PRO'); await page.click('#prounlock'); await page.waitForTimeout(300);
  await page.check('#pmag');
  await page.click('#example'); await page.waitForFunction(() => !document.querySelector('#go').disabled);
  await page.click('#go'); await page.waitForFunction(() => /Done/.test(document.querySelector('#status').textContent), null, { timeout: 120000 });
  console.log(w, 'mk4 pro knip:', await page.textContent('#sum'), '|', await page.textContent('#sub'));
  await page.waitForTimeout(800);
  await page.screenshot({ path: `${OUT}/mk4_pro_${w}.png`, fullPage: true });
  if (w === 1366) { const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#zip')]); await dl.saveAs(`${OUT}/mk4_pro.zip`); }
  await ctx.close();
}
await browser.close();
