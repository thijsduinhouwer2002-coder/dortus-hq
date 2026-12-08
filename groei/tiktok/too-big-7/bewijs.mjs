import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
// Part 7 versie 3: tuinkabouter 50 cm (Poly Haven, CC0); eerder kasteeltoren 50 cm, Creality K1 (220 x 220 x 250). Oorspronkelijk: opening en bewijs (Part 1 vijfde versie, na nee Daan #1130): boven de hele helm (32 cm) die uit de bouwruimte van 256 mm steekt, onder de echte delen uit de zip
// van de knipper (rauw/delen, niets aangepast, alleen terug op hun plek gezet met rauw/plek.json en iets uit elkaar), met de 9 echte pennen.
// Daarna zoomt de camera in op één snijvlak (deel 1, kant van deel 4) met de pengaten.
import fs from 'fs'; import path from 'path';
const D = path.resolve('rauw/delen'), PLEK = fs.readFileSync('rauw/plek.json', 'utf8'), MODE = process.env.MODE || 'bewijs';
const PINF = fs.readdirSync(D).filter(f => /pins_.*\.stl$/.test(f)).sort();
const OUT = 'rauw/' + MODE; fs.mkdirSync(OUT, { recursive: true });
const html = `<!doctype html><html><head><style>html,body{margin:0;background:#eef1f6}</style>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}</script></head><body>
<script type="module">
import * as THREE from 'three'; import { STLLoader } from 'three/addons/loaders/STLLoader.js';
const PLEK = ${PLEK}; const GATEN = ${fs.readFileSync('rauw/gaten.json','utf8')}; const PINF = ${JSON.stringify(PINF)};
const r = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); r.setSize(1080, 1920); r.setPixelRatio(1); document.body.appendChild(r.domElement);
r.setClearColor(0xeef1f6);
const sc = new THREE.Scene(); sc.add(new THREE.HemisphereLight(0xffffff, 0x8890a0, 1.5));
const dl = new THREE.DirectionalLight(0xffffff, 2.3); dl.position.set(350, -700, 600); sc.add(dl);
const dl2 = new THREE.DirectionalLight(0xffffff, 0.8); dl2.position.set(300, 600, -200); sc.add(dl2);
const cam = new THREE.PerspectiveCamera(30, 1080/1920, 10, 8000); cam.up.set(0,0,1);
const L = new STLLoader(); const ld = f => new Promise(ok => L.load('/d/' + f, ok));
const mat = c => new THREE.MeshStandardMaterial({ color: c, roughness: 0.55, flatShading: false });
const C = [108.5, 88.3, 250];                 // versie 3: midden van de kabouter van 500 mm (217 x 177 x 500)
// hook: de hele vaas (40 cm) in de bouwruimte van de Bambu Lab A1 mini (180 mm): hij steekt er boven en opzij uit
const ZW = 0, BX = 220, BY = 220, BZ = 250;   // Part 7: Creality K1, 220 x 220 x 250 mm
const heel = await ld('heel.stl'); heel.computeVertexNormals(); const W = new THREE.Mesh(heel, mat(0xc9ced8)); W.position.set(-C[0], -C[1], ZW); sc.add(W);
const b0 = new THREE.Mesh(new THREE.BoxGeometry(BX, BY, 3), new THREE.MeshStandardMaterial({ color: 0x2a2f3a, roughness: 0.9 })); b0.position.set(0, 0, ZW - 1.6); sc.add(b0);
const rood = new THREE.MeshStandardMaterial({ color: 0xe23b3b, emissive: 0x501010 }); const E = 4; const RR = [];
for (const sx of [-1, 1]) for (const sy of [-1, 1]) { const e = new THREE.Mesh(new THREE.BoxGeometry(E, E, BZ), rood); e.position.set(sx*BX/2, sy*BY/2, ZW + BZ/2); sc.add(e); RR.push(e); }
for (const z of [0, BZ]) for (const s of [-1, 1]) {
  const a = new THREE.Mesh(new THREE.BoxGeometry(BX + E, E, E), rood); a.position.set(0, s*BY/2, ZW + z); sc.add(a); RR.push(a);
  const c = new THREE.Mesh(new THREE.BoxGeometry(E, BY + E, E), rood); c.position.set(s*BX/2, 0, ZW + z); sc.add(c); RR.push(c); }
// delen: de 12 echte delen uit de zip, terug op hun plek (rauw/plek.json), uit elkaar; kleuren als in de kijker van de tool
const KL = [0x5847d4, 0xe0a526, 0x2e9e6b, 0xd9534f, 0x2d7fd3, 0x9b59b6, 0x16a3a3, 0xe67e22, 0x7f8c8d, 0xc0392b, 0x27ae60, 0x8e44ad];
const delen = [];
for (let k = 1; k <= 4; k++) { const n = 'piece_' + String(k).padStart(2, '0'); const g = await ld(n + '.stl'); const M = PLEK[n];
  g.applyMatrix4(new THREE.Matrix4().set(...M.flat())); g.translate(-C[0], -C[1], -C[2]); g.computeBoundingBox(); g.computeVertexNormals();
  const m = new THREE.Mesh(g, mat(KL[k-1])); const c = new THREE.Vector3(); g.boundingBox.getCenter(c);
  m.userData.dir = new THREE.Vector3(0, 0, c.z / 150); m.userData.g = g; sc.add(m); delen.push(m); }
// detail: deel 5 los (README: joins 4 delen met pennen), met de echte pennen uit de zip ernaast
const PIN = []; for (const f of PINF) { const g = await ld(f); g.computeBoundingBox(); g.computeVertexNormals(); PIN.push(g); }
const P = new THREE.Group(); let py = 0;
for (const g of PIN) { const bb = g.boundingBox; g.translate(-(bb.min.x+bb.max.x)/2, -bb.min.y + py, -bb.min.z); py += bb.max.y - bb.min.y + 6; P.add(new THREE.Mesh(g, mat(0xffffff))); }
sc.add(P); { const pb = new THREE.Box3().setFromObject(P); P.position.set(40 - pb.min.x, 95 - pb.min.y, -66 - pb.min.z); P.rotation.set(0,0,0); }
const pg = await ld('pin1.stl'); pg.rotateY(Math.PI / 2); pg.computeVertexNormals(); const PN = [];
for (const h of GATEN) { const m = new THREE.Mesh(pg, mat(0xf4f4f4)); m.userData.h = h; delen[4].add(m); PN.push(m); }
RR.forEach(o => o.userData.p = o.position.clone());
window.zet = (t, mode) => {
  let a, ds, tz, h; RR.forEach(o => o.visible = mode === 'hook'); b0.visible = mode === 'hook'; W.visible = false; P.visible = false; PN.forEach(m => m.visible = mode === 'detail');
  if (mode === 'hook') {   // versie 2 (Daan #1162): open met het resultaat, de 12 echte delen uit elkaar naast de lege bouwruimte van 18 cm
    W.visible = false; a = -1.40 + t * 0.12; ds = +(globalThis.DS || 1720); tz = +(globalThis.TZ || 80); h = 200;
    delen.forEach(m => { m.visible = true; m.position.copy(m.userData.dir).multiplyScalar(16 + 10 * t); m.position.z *= 1.6; });
    const rx = -Math.sin(a), ry = Math.cos(a), K = 270;          // bouwruimte rechts van de vaas, vanuit de camera gezien
    const bz = +(globalThis.BZ0 || -292);                                         // onderkant gelijk met het onderste deel
    RR.forEach(o => { o.position.x = o.userData.p.x + rx * K; o.position.y = o.userData.p.y + ry * K; o.position.z = o.userData.p.z + bz; });
    b0.position.set(rx * K, ry * K, bz - 1.6);
    cam.position.set(Math.cos(a) * ds + rx * K * 0.5, Math.sin(a) * ds + ry * K * 0.5, tz + h); cam.lookAt(rx * K * 0.5, ry * K * 0.5, tz); r.render(sc, cam); return; }
  else if (mode === 'bewijs') { delen.forEach(m => { m.visible = true; m.position.copy(m.userData.dir).multiplyScalar(18 + 32 * Math.min(1, t * 2.5)); m.position.z *= 1.6; });
    a = -1.75 + t * 0.7; ds = 2200; tz = -60; h = 420; }
  else { delen.forEach((m, i) => { m.visible = i === 4; });
    const g = delen[4].userData.g; const c = new THREE.Vector3(); g.boundingBox.getCenter(c); delen[4].position.set(-g.boundingBox.max.x, -c.y - 20, -c.z);
    PN.forEach(m => { const h = m.userData.h; const s = Math.min(1, Math.max(0, (t - 0.15) / 0.5)); m.position.set(h[0] + 6 + 34 * (1 - s*s*(3-2*s)), h[1], h[2]); });
    a = -0.5 + t * 0.4; ds = 540; tz = -10; h = 140; }
  cam.position.set(Math.cos(a) * ds, Math.sin(a) * ds, tz + h); cam.lookAt(0, 0, tz); r.render(sc, cam); };
window.klaar = true;
</script></body></html>`;
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
page.on('pageerror', e => console.log('PAGEERR', e.message));
await page.route('http://bewijs.test/**', r => { const u = new URL(r.request().url()).pathname;
  if (u.startsWith('/d/')) return r.fulfill({ body: fs.readFileSync(path.join(D, u.slice(3))), contentType: 'model/stl' });
  r.fulfill({ body: html, contentType: 'text/html' }); });
await page.goto('http://bewijs.test/');
await page.waitForFunction(() => window.klaar, null, { timeout: 120000 });
await page.evaluate(g => Object.assign(globalThis, g), Object.fromEntries(['DS','TZ','BZ0'].filter(k => process.env[k]).map(k => [k, process.env[k]])));   // versie 3: camera via env
const N = +(process.env.N || (MODE === 'hook' ? 45 : 90)), ONLY = process.env.ONLY;
for (let k = 0; k < N; k++) { if (ONLY && !ONLY.split(',').includes(String(k))) continue;
  await page.evaluate(([t, m]) => window.zet(t, m), [k / (N - 1), MODE]); await page.locator('canvas').screenshot({ path: `${OUT}/${String(k).padStart(3,'0')}.png` }); }
await browser.close(); console.log('beelden', N, OUT);
