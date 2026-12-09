import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
// Will it fit Part 4 v4: opening met de echte bestanden uit de gratis knipper (export_delen.mjs): 4 delen uit elkaar getrokken,
// de 12 pennen (echte pen-STL) op de plek van hun gaten, zodat je ziet hoe het in elkaar gaat. Kleuren en nummers zoals de knipper.
// Gebruik: node toon_delen.mjs  (schrijft rauw/open4/f000.png ...; N beelden, draai van A0 tot A1 graden)
import fs from 'fs';
const N = +(process.env.N || 46), A0 = +(process.env.A0 || -62), A1 = +(process.env.A1 || -40), F = +(process.env.F || 0.38), EL = +(process.env.EL || 22);
fs.mkdirSync('rauw/open4', { recursive: true });
const html = `<!doctype html><html><head><style>html,body{margin:0;background:#eceef4}</style>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}</script></head><body>
<script type="module">
import * as THREE from 'three'; import { STLLoader } from 'three/addons/loaders/STLLoader.js';
const W = 540, H = +(new URLSearchParams(location.search).get('h') || 437); const r = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); r.setPixelRatio(2); r.setSize(W, H); r.setClearColor(0xeceef4); document.body.appendChild(r.domElement);
const scene = new THREE.Scene(); scene.add(new THREE.HemisphereLight(0xffffff, 0x8890a0, 2.2)); const sun = new THREE.DirectionalLight(0xffffff, 1.6); sun.position.set(1, -1.5, 2); scene.add(sun);
const cam = new THREE.PerspectiveCamera(30, W / H, 1, 100000); cam.up.set(0, 0, 1);
const COLORS = ["#5847d4", "#e0a526", "#2e9e6b", "#d9534f"]; const L = new STLLoader();
const load = async u => L.parse(await (await fetch(u)).arrayBuffer());
const g = await (await fetch('/delen/gaten.json')).json();
const parts = []; for (let i = 1; i <= 4; i++) { const geo = await load('/delen/deel_' + i + '.stl'); geo.computeVertexNormals(); geo.computeBoundingBox(); parts.push(geo); }
const box = new THREE.Box3(); parts.forEach(p => box.union(p.boundingBox)); const mid = box.getCenter(new THREE.Vector3());
const off = parts.map(p => p.boundingBox.getCenter(new THREE.Vector3()).sub(mid).multiplyScalar(${F}));
const grp = new THREE.Group(); scene.add(grp);
function label(t, col) { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.beginPath(); x.arc(64, 64, 56, 0, 7); x.fill(); x.lineWidth = 9; x.strokeStyle = col; x.stroke(); x.fillStyle = '#1b2a44'; x.font = 'bold 66px sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(t, 64, 68); const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), depthTest: false })); s.renderOrder = 10; return s; }
parts.forEach((p, i) => { const m = new THREE.Mesh(p, new THREE.MeshStandardMaterial({ color: COLORS[i], roughness: 0.6, metalness: 0.05 })); m.position.copy(off[i]); grp.add(m);
  const s = label(String(i + 1), COLORS[i]); s.position.copy(p.boundingBox.getCenter(new THREE.Vector3()).add(off[i])); s.scale.set(34, 34, 1); grp.add(s); });
const pen = await load('/delen/pen.stl'); pen.computeVertexNormals(); const pm = new THREE.MeshStandardMaterial({ color: 0x13213a, roughness: 0.5 });
for (const h of g.holes) { const at = new THREE.Vector3(...h.at); const near = parts.map((p, i) => p.boundingBox.clone().expandByScalar(3).containsPoint(at) ? i : -1).filter(i => i >= 0);
  const d = new THREE.Vector3(); near.forEach(i => d.add(off[i])); if (near.length) d.multiplyScalar(1 / near.length);
  const m = new THREE.Mesh(pen, pm); m.position.copy(at.add(d)); if (h.axis === 0) m.rotation.y = Math.PI / 2; if (h.axis === 1) m.rotation.x = Math.PI / 2; grp.add(m); }
const R = new THREE.Box3().setFromObject(grp).getSize(new THREE.Vector3()).length() / 2; const c2 = new THREE.Box3().setFromObject(grp).getCenter(new THREE.Vector3());
const DX = ${+(process.env.DX || 0)}, DZ = ${+(process.env.DZ || 0)}; c2.x += DX; c2.z += DZ;
window.zet = (az, el, z) => { const a = az * Math.PI / 180, e = el * Math.PI / 180, dist = R / Math.sin(15 * Math.PI / 180) * z;
  cam.position.set(c2.x + Math.sin(a) * Math.cos(e) * dist, c2.y - Math.cos(a) * Math.cos(e) * dist, c2.z + Math.sin(e) * dist); cam.lookAt(c2); r.render(scene, cam); };
window.klaar = true;
</script></body></html>`;
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const HH = +(process.env.HH || 437); const page = await browser.newPage({ viewport: { width: 540, height: HH }, deviceScaleFactor: 2 });
page.on('pageerror', e => console.log('PAGEERR', e.message)); page.on('console', m => console.log('LOG', m.text()));
await page.route('http://toon.test/**', r => { const p = new URL(r.request().url()).pathname;
  if (p === '/') return r.fulfill({ status: 200, body: html, contentType: 'text/html' });
  r.fulfill({ status: 200, body: fs.readFileSync('rauw' + p) }); });
await page.goto('http://toon.test/?h=' + HH); await page.waitForFunction(() => window.klaar, null, { timeout: 120000 });
const Z = +(process.env.Z || 0.92), Z1 = +(process.env.Z1 || Z);
for (let i = 0; i < N; i++) { await page.evaluate(([a, e, z]) => zet(a, e, z), [A0 + (A1 - A0) * i / Math.max(1, N - 1), EL, Z + (Z1 - Z) * i / Math.max(1, N - 1)]);
  await page.screenshot({ path: `rauw/open4/f${String(i).padStart(3, '0')}.png` }); }
await browser.close(); console.log('klaar', N);
