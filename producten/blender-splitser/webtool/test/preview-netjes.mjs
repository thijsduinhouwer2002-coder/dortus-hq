// Test kan-punten preview: magneetgaten zichtbaar, geen gespiegeld nummer, geheugen vrij (herhaald proberen), nieuw bestand sluit preview.
import { chromium } from 'playwright'; import fs from 'fs';
const STAAF = process.argv[2];
const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-unsafe-swiftshader'] });
for (const [w, h, tag] of [[1366, 800, '1366'], [390, 844, '390']]) {
const page = await (await b.newContext({ viewport: { width: w, height: h } })).newPage();
const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error' && !/amami|ERR_FAILED/.test(m.text())) errs.push(m.text()); });
await page.route('**/analytics.amami.dev/**', r => r.abort());
await page.route('**/*gumroad.com/**', r => r.abort());
await page.route(/^https?:\/\/dortus\.test\//, r => { let p = new URL(r.request().url()).pathname; if (p.endsWith('/')) p += 'index.html'; const f = 'site' + p; if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); const ext = f.split('.').pop(); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: ({html:'text/html',js:'text/javascript',css:'text/css',png:'image/png',stl:'model/stl'})[ext] || 'application/octet-stream' }); });
await page.goto('http://dortus.test/tools/split/', { waitUntil: 'networkidle' });
await page.click('#example'); await page.waitForFunction(() => !document.querySelector('#go').disabled, null, { timeout: 60000 });
await page.click('#go'); await page.waitForFunction(() => document.querySelector('#procard'), null, { timeout: 180000 });
for (let i = 0; i < 3; i++) {
  if (i === 2) await page.check('#protrymag');
  await page.click('#protry'); await page.waitForSelector('#protrybar', { timeout: 180000 }); await page.waitForTimeout(600);
  if (i < 2) { await page.click('#proback'); await page.waitForTimeout(300); }
}
console.log(tag, 'notitie:', await page.textContent('.st-trynote'));
await page.locator('#view').screenshot({ path: `netjes_${tag}_magneet.png` });
await page.click('#proback'); await page.waitForTimeout(300);
console.log(tag, 'na Back zip zichtbaar', await page.evaluate(() => !document.querySelector('.st-dl').hidden));
// opnieuw proberen zonder magneten, dan nieuw bestand laden terwijl preview open staat
await page.uncheck('#protrymag'); await page.click('#protry'); await page.waitForSelector('#protrybar', { timeout: 180000 }); await page.waitForTimeout(600);
await page.locator('#view').screenshot({ path: `netjes_${tag}_label.png` });
await page.setInputFiles('input[type=file]', STAAF); await page.waitForTimeout(1500);
const st = await page.evaluate(() => ({ preview: !!document.querySelector('#protrybar'), line: !!document.querySelector('#protryline'), card: !!document.querySelector('#procard'), result: !document.querySelector('#result').hidden, leeg: !document.querySelector('#empty').hidden, info: document.querySelector('#fileinfo').textContent }));
console.log(tag, 'nieuw bestand', JSON.stringify(st));
await page.click('#go'); await page.waitForFunction(() => !document.querySelector('#result').hidden, null, { timeout: 180000 }); await page.waitForTimeout(500);
console.log(tag, 'staaf geknipt:', await page.textContent('#sum'), '| kaart:', !!(await page.$('#procard')));
console.log(tag, 'fouten:', errs.length ? errs.join(' | ') : 'geen');
await page.context().close();
}
await b.close();
