import { chromium } from 'playwright'; import fs from 'fs'; import path from 'path';
const dir = process.argv[2];
const b = await chromium.launch({ args: ['--enable-unsafe-swiftshader'] });
const p = await (await b.newContext({ viewport: { width: 260, height: 260 } })).newPage();
p.on('pageerror', e => console.log('ERR', e.message));
await p.route('http://inset.test/**', r => { const f = path.join(dir, new URL(r.request().url()).pathname); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: f.endsWith('.html') ? 'text/html' : 'application/octet-stream' }); });
await p.goto('http://inset.test/inset.html'); await p.waitForFunction(() => window.done, null, { timeout: 60000 });
console.log(await p.evaluate(() => { const c = document.querySelector('canvas'); const gl = c.getContext('webgl2'); return [c.width, c.height, !!gl, gl && gl.isContextLost(), document.body.children.length]; }));
await p.screenshot({ path: path.join(dir, 'inset.png'), omitBackground: true }); await b.close();
