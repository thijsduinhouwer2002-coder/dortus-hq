import { createRequire } from 'module'; const { chromium } = createRequire('/opt/node-tools/node_modules/x.js')('playwright');
import fs from 'fs'; import path from 'path';
const ROOT='/home/claude/dortus';
const types={'.html':'text/html','.js':'text/javascript','.css':'text/css','.stl':'model/stl','.svg':'image/svg+xml','.png':'image/png','.ttf':'font/ttf','.woff2':'font/woff2','.json':'application/json'};
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
let bad=0;
for (const p of ['/tools/','/tools/vrm-to-stl/','/tools/thread/','/tools/orient/','/tools/hollow/','/tools/text/','/tools/keychain/','/tools/split/'])
 for (const w of [1366,390]) {
  const ctx=await b.newContext({viewport:{width:w,height:844}}); const pg=await ctx.newPage(); const errs=[];
  pg.on('console',m=>{if(m.type()==='error')errs.push(m.text())}); pg.on('pageerror',e=>errs.push(e.message));
  await pg.route(/^https?:\/\/dortus\.test\//,r=>{let q=new URL(r.request().url()).pathname;if(q.endsWith('/'))q+='index.html';const f=path.join(ROOT,q);if(!fs.existsSync(f))return r.fulfill({status:404,body:''});r.fulfill({status:200,body:fs.readFileSync(f),contentType:types[path.extname(f)]||'application/octet-stream'})});
  await pg.goto('http://dortus.test'+p,{waitUntil:'networkidle'}); await pg.waitForTimeout(800);
  const hs=await pg.evaluate(()=>document.documentElement.scrollWidth>innerWidth);
  if(errs.length||hs) bad++;
  console.log(p,w,'fouten',errs.length,errs.slice(0,2).join(' | '),'zijscroll',hs);
  if(p==='/tools/'&&w===1366) await pg.screenshot({path:process.argv[2]+'/hub_1366.png',fullPage:true});
  await ctx.close(); }
await b.close(); console.log(bad?'NIET GOED '+bad:'ALLES GOED');
