import { createRequire } from 'module'; const { chromium } = createRequire('/opt/node-tools/node_modules/x.js')('playwright');
import fs from 'fs'; import path from 'path';
const ROOT = process.env.DORTUS || '/home/claude/dortus';
const b = await chromium.launch(); const p = await (await b.newContext({ viewport: { width: 1366, height: 900 } })).newPage();
await p.route(/^https?:\/\/dortus\.test\//, r => { let q = new URL(r.request().url()).pathname; if (q.endsWith('/')) q += 'index.html'; const f = path.join(ROOT, q); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: q.endsWith('.css') ? 'text/css' : q.endsWith('.svg') ? 'image/svg+xml' : 'text/html' }); });
await p.goto('http://dortus.test/tools/');
await p.locator('article:has(a[href="/tools/keychain/"])').screenshot({ path: 'shot_kaart.png' });
await b.close();
