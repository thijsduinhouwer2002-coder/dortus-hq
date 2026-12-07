import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
// Opening en bewijs (keuring Lotte #1122): boven het hele model (vos 40 cm) dat over een bed van 180 mm hangt, onder de echte delen uit de zip
// van de knipper (rauw/delen, niets aangepast, alleen terug op hun plek gezet met rauw/plek.json en iets uit elkaar), met de 8 echte pennen.
// Daarna zoomt de camera in op één snijvlak (deel 1, kant van deel 3) met de pengaten.
import fs from 'fs'; import path from 'path';
const D = path.resolve('rauw/delen'), PLEK = fs.readFileSync('rauw/plek.json', 'utf8'), MODE = process.env.MODE || 'bewijs';
const OUT = 'rauw/' + MODE; fs.mkdirSync(OUT, { recursive: true });
const html = `<!doctype html><html><head><style>html,body{margin:0;background:#eef1f6}</style>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}</script></head><body>
<script type="module">
import * as THREE from 'three'; import { STLLoader } from 'three/addons/loaders/STLLoader.js';
const PLEK = ${PLEK};
const r = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); r.setSize(1080, 1920); r.setPixelRatio(1); document.body.appendChild(r.domElement);
r.setClearColor(0xeef1f6);
const sc = new THREE.Scene(); sc.add(new THREE.HemisphereLight(0xffffff, 0x8890a0, 1.5));
const dl = new THREE.DirectionalLight(0xffffff, 2.3); dl.position.set(600, 250, 700); sc.add(dl);
const dl2 = new THREE.DirectionalLight(0xffffff, 0.8); dl2.position.set(300, 600, -200); sc.add(dl2);
const cam = new THREE.PerspectiveCamera(30, 1080/1920, 10, 8000); cam.up.set(0,0,1);
const L = new STLLoader(); const ld = f => new Promise(ok => L.load('/d/' + f, ok));
const mat = c => new THREE.MeshStandardMaterial({ color: c, roughness: 0.5, flatShading: true });
const C = [32.55, 200, 102.15];                      // midden van het hele model (mm)
// boven: het hele model op een bed van 180 mm, model hangt er aan beide kanten overheen
const ZW = 110, ZX = -300;
const heel = await ld('heel.stl'); const W = new THREE.Mesh(heel, mat(0xe8762c)); W.position.set(-C[0], -C[1], ZW); sc.add(W);
const bed = (y, z) => { const b = new THREE.Mesh(new THREE.BoxGeometry(180, 180, 3), new THREE.MeshStandardMaterial({ color: 0x2a2f3a, roughness: 0.9 })); b.position.set(0, y, z - 1.6); sc.add(b); return b; };
bed(0, ZW);
// rode randen van het bed, zodat je ziet waar het ophoudt
for (const s of [-1, 1]) { const e = new THREE.Mesh(new THREE.BoxGeometry(184, 4, 6), new THREE.MeshStandardMaterial({ color: 0xe23b3b })); e.position.set(0, s * 90, ZW - 1); sc.add(e); }
// onder: de 4 echte delen, terug op hun plek, iets uit elkaar
const KL = [0xe8762c, 0xf4e6c8, 0x5847d4, 0xf0b429];
const delen = [];
for (let k = 1; k <= 4; k++) { const g = await ld('piece_0' + k + '.stl'); const t = PLEK['piece_0' + k];
  g.translate(t[0] - C[0], t[1] - C[1], t[2] - C[2]); g.computeBoundingBox(); const m = new THREE.Mesh(g, mat(KL[k-1]));
  const c = new THREE.Vector3(); g.boundingBox.getCenter(c); m.userData.dir = new THREE.Vector3(0, c.y, c.z).normalize(); sc.add(m); delen.push(m); }
// snijvlak deel 1 aan de kant van deel 3: punten met de grootste y
const p1 = delen[0].geometry.attributes.position; let ymax = -1e9; for (let i = 0; i < p1.count; i++) ymax = Math.max(ymax, p1.getY(i));
const F = new THREE.Vector3(); let n = 0; for (let i = 0; i < p1.count; i++) if (p1.getY(i) > ymax - 0.3) { F.x += p1.getX(i); F.y += p1.getY(i); F.z += p1.getZ(i); n++; } F.divideScalar(n);
const pins = await ld('pins_5mm_x8.stl'); const P = new THREE.Mesh(pins, mat(0xffffff)); P.rotation.z = 0; sc.add(P);
window.zet = (t, mode) => {
  const ex = mode === 'hook' ? 38 : 38 + 90 * Math.min(1, t / 0.5);
  delen.forEach((m, i) => { m.position.set(0, 0, ZX); m.position.addScaledVector(m.userData.dir, ex); if (i === 2) m.position.y += (mode === 'hook' ? 0 : 70 * Math.min(1, t / 0.5)); });
  P.position.set(70, -60, ZX - 102);
  let a, ds, tx, ty, tz;
  if (mode === 'hook') { a = 0.30 + t * 0.12; ds = 1600; tx = 0; ty = 0; tz = -90; cam.position.set(tx + Math.cos(a) * ds, ty + Math.sin(a) * ds, tz + 620); }
  else { let k = Math.min(1, Math.max(0, (t - 0.3) / 0.45)); k = k * k * (3 - 2 * k);
    const f = new THREE.Vector3(F.x, F.y, F.z + ZX).addScaledVector(delen[0].position.clone().sub(new THREE.Vector3(0,0,ZX)), 1);
    const A = new THREE.Vector3(0, 0, -90), Bp = f; const look = A.clone().lerp(Bp, k);
    const start = new THREE.Vector3(Math.cos(0.42) * 1600, Math.sin(0.42) * 1600, 530);
    const end = new THREE.Vector3(f.x + 115, f.y + 175, f.z + 55); cam.position.copy(start.lerp(end, k)); tx = look.x; ty = look.y; tz = look.z; }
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
const N = +(process.env.N || (MODE === 'hook' ? 45 : 105)), ONLY = process.env.ONLY;
for (let k = 0; k < N; k++) { if (ONLY && !ONLY.split(',').includes(String(k))) continue;
  await page.evaluate(([t, m]) => window.zet(t, m), [k / (N - 1), MODE]); await page.locator('canvas').screenshot({ path: `${OUT}/${String(k).padStart(3,'0')}.png` }); }
await browser.close(); console.log('beelden', N, OUT);
