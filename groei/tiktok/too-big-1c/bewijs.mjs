import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
// Bewijsbeeld: de echte bestanden uit de zip van de knipper (rauw/delen), elk deel op een eigen bed van 180 mm, met de 8 pennen. Schuin van boven, zodat je de pengaten in de snijvlakken ziet.
import fs from 'fs'; import path from 'path';
const D = path.resolve('rauw/delen'); fs.mkdirSync('rauw/bewijs', { recursive: true });
const html = `<!doctype html><html><head><style>html,body{margin:0;background:#eef1f6}</style>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}</script></head><body>
<script type="module">
import * as THREE from 'three'; import { STLLoader } from 'three/addons/loaders/STLLoader.js';
const r = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); r.setSize(1080, 1920); r.setPixelRatio(1); document.body.appendChild(r.domElement);
r.setClearColor(0xeef1f6);
const sc = new THREE.Scene(); sc.add(new THREE.HemisphereLight(0xffffff, 0x8890a0, 1.6));
const dl = new THREE.DirectionalLight(0xffffff, 2.2); dl.position.set(200, -300, 600); sc.add(dl);
const cam = new THREE.PerspectiveCamera(30, 1080/1920, 10, 5000); cam.up.set(0,0,1);
const L = new STLLoader(); const ld = f => new Promise(ok => L.load('/d/' + f, ok));
const KL = [0x5847d4, 0xe0a91b, 0x2e8b57];
const g = new THREE.Group(); sc.add(g);
for (let i = 0; i < 3; i++) {
  const geo = await ld('piece_0' + (i+1) + '.stl'); geo.computeVertexNormals();
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: KL[i], roughness: 0.55 }));
  const y = (1 - i) * 215 + 60; m.position.set(-90, y - 90, 0); g.add(m);
  const bed = new THREE.Mesh(new THREE.BoxGeometry(180, 180, 2), new THREE.MeshStandardMaterial({ color: 0x2a2f3a, roughness: 0.9 }));
  bed.position.set(0, y, -1.2); g.add(bed);
}
// 4 pennen van 5 x 12 mm (zelfde maat als pins_5mm_x8.stl) zwevend boven de 4 pengaten van deel 2 (plekken gemeten in piece_02.stl: bodem van elk gat, 6,3 mm diep)
const GATEN = [[88.6, 88.7], [110.4, 140.4], [140.4, 69.6], [56.0, 132.2]], TOP = 133.3333282470703;
const pennen = [];
for (const [x, y] of GATEN) { const p = new THREE.Mesh(new THREE.CylinderGeometry(2.5, 2.5, 12, 32), new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.35 }));
  p.rotation.x = Math.PI / 2; p.position.set(x - 90, y - 90 + 60, TOP + 14); g.add(p); pennen.push(p); }
window.zet = (t) => { const a = -0.3 + t * 0.6; let k = Math.min(1, Math.max(0, (t - 0.45) / 0.55)); k = k * k * (3 - 2 * k);
  const ds = 820 + (230 - 820) * k, tx = 0, ty = -10 + 70 * k, tz = 60 + 73 * k;
  cam.position.set(tx + Math.sin(a) * ds, ty - Math.cos(a) * ds, tz + ds * 1.2);
  cam.lookAt(tx, ty, tz); r.render(sc, cam); };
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
const N = +(process.env.N || 105);
for (let k = 0; k < N; k++) { await page.evaluate(t => window.zet(t), k / (N - 1)); await page.locator('canvas').screenshot({ path: `rauw/bewijs/${String(k).padStart(3,'0')}.png` }); }
await browser.close(); console.log('beelden', N);
