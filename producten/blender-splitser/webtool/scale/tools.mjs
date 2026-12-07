import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
import fs from 'fs'; import path from 'path';
const b = await chromium.launch();
for (const w of [1366, 390]) {
  const p = await (await b.newContext({ viewport: { width: w, height: 900 } })).newPage();
  p.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  await p.route('http://dortus.test/**', r => { let q = new URL(r.request().url()).pathname; if (q.endsWith('/')) q += 'index.html'; const f = path.join('/home/claude/dortus', q); r.fulfill(fs.existsSync(f) ? { body: fs.readFileSync(f), contentType: q.endsWith('.css') ? 'text/css' : q.endsWith('.svg') ? 'image/svg+xml' : 'text/html' } : { status: 404, body: '' }); });
  await p.route('https://analytics.amami.dev/**', r => r.fulfill({ body: '', contentType: 'text/javascript' }));
  await p.goto('http://dortus.test/tools/');
  await p.locator('.tl-grid').screenshot({ path: `shot_tools_${w}.png` });
  console.log(w, 'scrollWidth', await p.evaluate(() => document.documentElement.scrollWidth));
}
await b.close();
