import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
import fs from 'fs'; import path from 'path';
const ROOT = '/home/claude/dortus';
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.stl':'model/stl', '.svg':'image/svg+xml', '.png':'image/png', '.woff2':'font/woff2' };
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
async function ctxFor(host, width, height, { ids = null, gum = null } = {}) {
  const ctx = await browser.newContext({ viewport: { width, height }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.route(`http://${host}/**`, r => {
    let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p);
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    let body = fs.readFileSync(f);
    if (ids && p.endsWith('pro.js')) body = body.toString().replace('productIds: []', `productIds: ${JSON.stringify(ids)}`);
    r.fulfill({ status: 200, body, contentType: types[path.extname(f)] || 'application/octet-stream' });
  });
  if (gum) await page.route('https://api.gumroad.com/**', gum);
  return { ctx, page };
}
const vis = (page) => page.evaluate(() => ({ box: !document.querySelector('#proopts').hidden, tag: document.querySelector('#protag').textContent, mag: document.querySelector('#pmag').disabled, msg: document.querySelector('#promsg').textContent }));
// 1. live host, no product id: Pro box hidden, free split as before
{ const { ctx, page } = await ctxFor('dortus.test', 1366, 900);
  await page.goto('http://dortus.test/tools/split/'); await page.waitForTimeout(500);
  console.log('1 live zonder id:', JSON.stringify(await page.evaluate(() => !document.querySelector('#proopts').hidden)));
  await page.click('#example'); await page.waitForFunction(() => !document.querySelector('#go').disabled);
  await page.click('#go'); await page.waitForFunction(() => /Done/.test(document.querySelector('#status').textContent), null, { timeout: 120000 });
  console.log('1 gratis:', await page.textContent('#sum'), '|', await page.textContent('#sub'));
  await ctx.close(); }
// 2. localhost: locked, wrong key, test key, split with pro, reload keeps it, remove key
for (const [w, h] of [[1366, 900], [390, 844]]) {
  const { ctx, page } = await ctxFor('localhost:8765', w, h);
  await page.goto('http://localhost:8765/tools/split/'); await page.waitForTimeout(500);
  console.log(w, '2 dicht:', JSON.stringify(await vis(page)));
  await page.locator('#proopts').screenshot({ path: `pro_dicht_${w}.png` });
  await page.click('#prokeybox summary'); await page.fill('#prokey', 'FOUT-123'); await page.click('#prounlock'); await page.waitForTimeout(300);
  console.log(w, '2 foute code:', JSON.stringify(await vis(page)));
  await page.locator('#proopts').screenshot({ path: `pro_fout_${w}.png` });
  await page.fill('#prokey', 'TEST-SPLIT-PRO'); await page.click('#prounlock'); await page.waitForTimeout(300);
  console.log(w, '2 testcode:', JSON.stringify(await vis(page)));
  await page.check('#pmag'); await page.check('#pflat');
  await page.locator('#proopts').screenshot({ path: `pro_open_${w}.png` });
  await page.click('#example'); await page.waitForFunction(() => !document.querySelector('#go').disabled);
  await page.click('#go'); await page.waitForFunction(() => /Done/.test(document.querySelector('#status').textContent), null, { timeout: 120000 });
  console.log(w, '2 pro knip:', await page.textContent('#sum'), '|', await page.textContent('#sub'));
  await page.waitForTimeout(800);
  await page.screenshot({ path: `pro_pagina_${w}.png`, fullPage: true });
  if (w === 1366) { const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#zip')]); await dl.saveAs('pro.zip'); }
  await page.reload(); await page.waitForTimeout(500);
  console.log(w, '2 na herladen:', JSON.stringify(await vis(page)));
  await page.click('#proforget'); await page.waitForTimeout(200);
  console.log(w, '2 sleutel weg:', JSON.stringify(await vis(page)));
  await ctx.close();
}
// 3. live host with a product id, real Gumroad with a fake key (CORS and CSP in a real browser)
{ const { ctx, page } = await ctxFor('dortus.test', 1366, 900, { ids: ['testproduct123'] });
  await page.goto('http://dortus.test/tools/split/'); await page.waitForTimeout(500);
  await page.click('#prokeybox summary'); await page.fill('#prokey', 'AAAAAAAA-BBBBBBBB-CCCCCCCC-DDDDDDDD'); await page.click('#prounlock');
  await page.waitForFunction(() => !/Checking/.test(document.querySelector('#promsg').textContent), null, { timeout: 20000 });
  console.log('3 echte gumroad, nepcode:', JSON.stringify(await vis(page)), 'koop:', await page.getAttribute('#probuy', 'href'));
  await ctx.close(); }
// 4. mocked Gumroad success, then refunded on reload
{ let refunded = false;
  const { ctx, page } = await ctxFor('dortus.test', 1366, 900, { ids: ['testproduct123'], gum: r => {
    const b = r.request().postData() || ''; console.log('   gumroad kreeg:', b.replace(/license_key=[^&]+/, 'license_key=***'));
    r.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify({ success: true, uses: 1, purchase: { refunded, chargebacked: false } }) }); } });
  await page.goto('http://dortus.test/tools/split/'); await page.waitForTimeout(500);
  await page.click('#prokeybox summary'); await page.fill('#prokey', 'GOED-KEY'); await page.click('#prounlock'); await page.waitForTimeout(500);
  console.log('4 gumroad ja:', JSON.stringify(await vis(page)));
  refunded = true; await page.reload(); await page.waitForTimeout(1000);
  console.log('4 terugbetaald na herladen:', JSON.stringify(await vis(page)));
  await ctx.close(); }
await browser.close();
