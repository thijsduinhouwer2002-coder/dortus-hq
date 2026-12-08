import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/node_modules/x.js')('playwright');
// Opening en bewijs (Part 1 vijfde versie, na nee Daan #1130): boven de hele helm (32 cm) die uit de bouwruimte van 256 mm steekt, onder de echte delen uit de zip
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
const PLEK = ${PLEK}; const PINF = ${JSON.stringify(PINF)};
const r = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); r.setSize(1080, 1920); r.setPixelRatio(1); document.body.appendChild(r.domElement);
r.setClearColor(0xeef1f6);
const sc = new THREE.Scene(); sc.add(new THREE.HemisphereLight(0xffffff, 0x8890a0, 1.5));
const dl = new THREE.DirectionalLight(0xffffff, 2.3); dl.position.set(600, 250, 700); sc.add(dl);
const dl2 = new THREE.DirectionalLight(0xffffff, 0.8); dl2.position.set(300, 600, -200); sc.add(dl2);
const cam = new THREE.PerspectiveCamera(30, 1080/1920, 10, 8000); cam.up.set(0,0,1);
const L = new STLLoader(); const ld = f => new Promise(ok => L.load('/d/' + f, ok));
const mat = c => new THREE.MeshStandardMaterial({ color: c, roughness: 0.55, flatShading: false });
const C = [126.65, 137.6, 160];                      // midden van het hele model (mm)
// boven: de hele helm in de bouwruimte van de Bambu Lab A1 (256 mm): hij steekt er boven en achter uit
const ZW = 160, ZX = -430, BV = 256;
const heel = await ld('heel.stl'); const W = new THREE.Mesh(heel, mat(0xc9ced8)); W.position.set(-C[0], -C[1], ZW); sc.add(W);
const b0 = new THREE.Mesh(new THREE.BoxGeometry(BV, BV, 3), new THREE.MeshStandardMaterial({ color: 0x2a2f3a, roughness: 0.9 })); b0.position.set(0, 0, ZW - 1.6); sc.add(b0);
// rode randen van de bouwruimte, zodat je ziet waar hij ophoudt
const rood = new THREE.MeshStandardMaterial({ color: 0xe23b3b, emissive: 0x501010 }); const E = 5;
for (const sx of [-1, 1]) for (const sy of [-1, 1]) { const e = new THREE.Mesh(new THREE.BoxGeometry(E, E, BV), rood); e.position.set(sx*BV/2, sy*BV/2, ZW + BV/2); sc.add(e); }
for (const z of [0, BV]) for (const s of [-1, 1]) {
  const a = new THREE.Mesh(new THREE.BoxGeometry(BV + E, E, E), rood); a.position.set(0, s*BV/2, ZW + z); sc.add(a);
  const c = new THREE.Mesh(new THREE.BoxGeometry(E, BV + E, E), rood); c.position.set(s*BV/2, 0, ZW + z); sc.add(c); }
// onder: de 6 echte delen uit de zip, terug op hun plek (rauw/plek.json), iets uit elkaar; kleuren als in de kijker van de tool
const KL = [0x5847d4, 0xe0a526, 0x2e9e6b, 0xd9534f, 0x2d7fd3, 0x9b59b6];
const delen = [];
for (let k = 1; k <= 6; k++) { const g = await ld('piece_0' + k + '.stl'); const M = PLEK['piece_0' + k];
  const m4 = new THREE.Matrix4().set(...M.flat()); g.applyMatrix4(m4); g.translate(-C[0], -C[1], -C[2]); g.computeBoundingBox(); g.computeVertexNormals();
  const m = new THREE.Mesh(g, mat(KL[k-1]));
  const c = new THREE.Vector3(); g.boundingBox.getCenter(c); m.userData.dir = c.clone().normalize(); sc.add(m); delen.push(m); }
// snijvlak deel 1 aan de kant van deel 4 (README: piece_01 joins piece_04 (4 pins)): punten met de grootste y
const p1 = delen[0].geometry.attributes.position; let ymax = -1e9; for (let i = 0; i < p1.count; i++) ymax = Math.max(ymax, p1.getY(i));
// de helm is hol, dus het snijvlak is een smalle rand; de pengaten zijn de plekken met de meeste punten dicht bij elkaar
const FV = []; for (let i = 0; i < p1.count; i++) if (p1.getY(i) > ymax - 0.3) FV.push([p1.getX(i), p1.getZ(i)]);
let bi = 0, bn = -1; for (let i = 0; i < FV.length; i += 3) { let c = 0; for (const q of FV) if ((q[0]-FV[i][0])**2 + (q[1]-FV[i][1])**2 < 16) c++; if (c > bn) { bn = c; bi = i; } }
const F = new THREE.Vector3(FV[bi][0], ymax, FV[bi][1]);
const PIN = []; let px = 0;
for (const f of PINF) { const g = await ld(f); g.computeBoundingBox(); g.translate(-g.boundingBox.min.x + px, -g.boundingBox.min.y, -g.boundingBox.min.z); px += g.boundingBox.max.x - g.boundingBox.min.x + 8; PIN.push(g); }
const P = new THREE.Group(); for (const g of PIN) P.add(new THREE.Mesh(g, mat(0xffffff))); sc.add(P);
window.zet = (t, mode) => {
  const ex = mode === 'hook' ? 45 : 45 + 70 * Math.min(1, t / 0.5);
  delen.forEach((m) => { m.position.set(0, 0, ZX); m.position.addScaledVector(m.userData.dir, ex); });
  P.position.set(-px / 2, -200, ZX - 200);
  let a, ds, tx, ty, tz;
  if (mode === 'hook') { a = -1.15 + t * 0.12; ds = 2250; tx = 0; ty = 0; tz = -75; cam.position.set(tx + Math.cos(a) * ds, ty + Math.sin(a) * ds, tz + 330); }
  else { let k = Math.min(1, Math.max(0, (t - 0.3) / 0.45)); k = k * k * (3 - 2 * k);
    const f = new THREE.Vector3(F.x, F.y, F.z + ZX).addScaledVector(delen[0].position.clone().sub(new THREE.Vector3(0,0,ZX)), 1);
    const A = new THREE.Vector3(0, 0, -90), Bp = f; const look = A.clone().lerp(Bp, k);
    const start = new THREE.Vector3(Math.cos(-1.03) * 2250, Math.sin(-1.03) * 2250, 255);
    const end = new THREE.Vector3(f.x + 25, f.y + 105, f.z + 30);
    delen.forEach((m, i) => { m.visible = i === 0 || k < 0.35; }); P.visible = k < 0.35; cam.position.copy(start.lerp(end, k)); tx = look.x; ty = look.y; tz = look.z; }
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
