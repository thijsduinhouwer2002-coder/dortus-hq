import { chromium } from 'playwright-core';
const [,, explode='0.12', az='1.1', el='-1.6', up='0.8', out='r.png', W='1400', H='900', zoom='1.0'] = process.argv;
const browser = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] });
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1200 }, deviceScaleFactor: 2 });
const page = await ctx.newPage();
page.on('pageerror', e => console.log('PAGEERR', e.message));
await page.route('http://localhost:8765/**', async r => {
  const u = new URL(r.request().url());
  const resp = await r.fetch({ url: 'https://dortus.com' + u.pathname + u.search });
  if (u.pathname.endsWith('/tools/split/app.js')) {
    let body = await resp.text();
    body = body.replace('flatShading: false', 'flatShading: (window.__flat ?? false)'); body = body.replaceAll('multiplyScalar(0.12)', 'multiplyScalar(window.__ex ?? 0.12)');
    body = body.replace('$("empty").hidden = true;', '$("empty").hidden = true; window.__v = { camera, controls, group, c2, r, scene, sun };');
    return r.fulfill({ response: resp, body });
  }
  r.fulfill({ response: resp });
});
await page.route('**/analytics.amami.dev/**', r => r.abort());
await page.addInitScript(([ex, fl]) => { window.__ex = ex; window.__flat = fl; }, [parseFloat(explode), process.env.FLAT === '1']);
await page.goto('http://localhost:8765/tools/split/'); await page.waitForTimeout(1500);
console.log(await page.evaluate(() => [...document.querySelectorAll('#printer option')].map(o => o.value + '=' + o.textContent).join(' | ')));
await page.click('#prokeybox summary'); await page.fill('#prokey', 'TEST-SPLIT-PRO'); await page.click('#prounlock'); await page.waitForFunction(() => !document.querySelector('#pmag').disabled && document.querySelector('#pmag').offsetParent, null, { timeout: 60000 });
await page.check('#pmag'); if (process.env.MAGD) { await page.fill('#magd', process.env.MAGD); await page.dispatchEvent('#magd','change'); await page.fill('#magh', process.env.MAGH); await page.dispatchEvent('#magh','change'); } await page.check('#pflat');
await page.setInputFiles('#file', process.env.MODEL);
if (process.env.SCALE) { await page.fill('#scale', process.env.SCALE); await page.dispatchEvent('#scale','change'); }
if (process.env.PRINTER) await page.selectOption('#printer', process.env.PRINTER);
await page.waitForFunction(() => !document.querySelector('#go').disabled);
await page.click('#go'); await page.waitForFunction(() => /Done/.test(document.querySelector('#status').textContent), null, { timeout: 180000 });
console.log(await page.textContent('#sum'), '|', await page.textContent('#sub'));
await page.addStyleTag({ content: `#view{position:fixed!important;left:0;top:0;width:${W}px!important;height:${H}px!important;z-index:99999;background:transparent!important;border:0!important;border-radius:0!important;margin:0!important} #view canvas{width:100%!important;height:100%!important}` });
await page.waitForTimeout(800);
await page.evaluate(([az, el, up, zoom]) => {
  const { camera, controls, c2, r } = window.__v;
  const d = r / Math.sin(camera.fov * Math.PI / 360) * 1.05 * zoom;
  camera.position.copy(c2.clone().add(new camera.position.constructor(az, el, up).normalize().multiplyScalar(d)));
  controls.update();
}, [parseFloat(az), parseFloat(el), parseFloat(up), parseFloat(zoom)]);
await page.waitForTimeout(1200);
console.log(await page.evaluate(() => window.__v.group.children.filter(o=>o.isMesh).map((m,i)=>{ m.geometry.computeBoundingBox(); const b=m.geometry.boundingBox; const p=m.position; return i+' #'+m.material.color.getHexString()+' min '+[b.min.x+p.x,b.min.y+p.y,b.min.z+p.z].map(Math.round)+' max '+[b.max.x+p.x,b.max.y+p.y,b.max.z+p.z].map(Math.round)}).join(' ; ')));
if (process.env.LOWSUN) await page.evaluate(v => { const { scene, sun } = window.__v; const [x,y,z,i,h] = v; sun.position.set(x,y,z); sun.intensity = i; scene.children.find(o => o.isHemisphereLight).intensity = h; }, JSON.parse(process.env.LOWSUN));
if (process.env.HOLEDARK) await page.evaluate(idx => {
  const m = window.__v.group.children.filter(o => o.isMesh)[idx]; const g = m.geometry; g.computeBoundingBox();
  const top = g.boundingBox.max.z, bot = g.boundingBox.min.z, p = g.attributes.position, n = p.count;
  const base = m.material.color.clone(), dark = base.clone().multiplyScalar(0.18);
  const col = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { const z = p.getZ(i); const h = (z < top - 0.3 && z > top - 6) || (z > bot + 0.3 && z < bot + 6); const c = h ? dark : base; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  g.setAttribute('color', new p.constructor(col, 3)); m.material.vertexColors = true; m.material.color.set(0xffffff); m.material.needsUpdate = true;
}, parseInt(process.env.HOLEDARK));
const shots = JSON.parse(process.env.SHOTS || '[]');
const fs = await import('fs');
async function grab(file) { const d = await page.evaluate(() => document.querySelector('#view canvas').toDataURL('image/png')); fs.writeFileSync(file, Buffer.from(d.split(',')[1], 'base64')); }
await page.evaluate(lab => { for (const o of window.__v.group.children) if (o.isSprite) o.visible = lab; }, process.env.LABELS !== '0');
if (!shots.length) await grab(out);
for (const [f, a, b, c, z, part, only] of shots) {
  await page.evaluate(only => { window.__v.group.children.filter(o=>o.isMesh).forEach((m,i)=>{ m.visible = !only || only.includes(i); }); }, only || null);
  await page.evaluate(([az, el, up, zoom, part]) => {
    let { camera, controls, c2, r } = window.__v;
    if (part !== undefined && part !== null) { const m = window.__v.group.children.filter(o => o.isMesh)[part[0]]; const bb = new camera.position.constructor(); const B = new (Object.getPrototypeOf(window.__v.group.children[0].geometry.boundingBox).constructor)().setFromObject(m); B.getCenter(bb); if (part[1]==='top') bb.z = B.max.z; c2 = bb; r = part[2]; controls.target.copy(c2); }
    const d = r / Math.sin(camera.fov * Math.PI / 360) * 1.05 * zoom;
    camera.position.copy(c2.clone().add(new camera.position.constructor(az, el, up).normalize().multiplyScalar(d)));
    controls.update();
  }, [a, b, c, z, part]);
  await page.waitForTimeout(1000); await grab(f);
}
await browser.close();
