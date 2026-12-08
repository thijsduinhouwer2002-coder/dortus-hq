import { createRequire } from 'module'; const { chromium } = createRequire('/home/claude/.npm-global/lib/node_modules/x.js')('playwright');
// Bewijsbeeld (#1171): de twee echte STL's die de gewricht-maker gaf (rauw/example-arm_ball.stl en _socket.stl),
// doorgesneden in het midden zodat de bal in de kom zichtbaar is. Uit elkaar, bal zakt op zijn plek, kantelt 25 graden heen en terug
// (de tool belooft 30). Niets aan de vorm veranderd, alleen camera en positie.
import fs from 'fs';
const N = Number(process.env.N || 210);
fs.rmSync('rauw/bewijs', { recursive: true, force: true }); fs.mkdirSync('rauw/bewijs', { recursive: true });
const b64 = f => fs.readFileSync(f).toString('base64');
const html = `<!doctype html><html><head><style>html,body{margin:0;background:#eef0f5;overflow:hidden}</style>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}</script></head><body>
<script type="module">
import * as THREE from 'three'; import { STLLoader } from 'three/addons/loaders/STLLoader.js';
const L = new STLLoader(); const g = s => { const b = Uint8Array.from(atob(s), c => c.charCodeAt(0)).buffer; const x = L.parse(b); x.computeVertexNormals(); return x; };
const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setPixelRatio(2); R.setSize(540, 960); R.localClippingEnabled = true;
R.setClearColor(0xeef0f5); document.body.appendChild(R.domElement);
const S = new THREE.Scene(); const C = new THREE.PerspectiveCamera(30, 540/960, 1, 2000);
S.add(new THREE.HemisphereLight(0xffffff, 0x8890a0, 1.6)); const d = new THREE.DirectionalLight(0xffffff, 1.8); d.position.set(60, -80, 120); S.add(d);
const clip = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0);
const m = (c) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.55, metalness: 0.05, side: THREE.DoubleSide, clippingPlanes: [clip] });
const ball = new THREE.Mesh(g('${b64('rauw/example-arm_ball.stl')}'), m(0x5847d4));
const sock = new THREE.Mesh(g('${b64('rauw/example-arm_socket.stl')}'), m(0xe0a526));
// binnenkant donkerder, zodat de snede leest als dicht materiaal
for (const [mesh, c] of [[ball, 0x2e2380], [sock, 0x8a6210]]) { const back = mesh.clone(); back.material = new THREE.MeshBasicMaterial({ color: c, side: THREE.BackSide, clippingPlanes: [clip] }); mesh.add(back); }
const piv = new THREE.Group(); piv.position.set(0, 0, 46.73); S.add(piv); ball.position.set(0, 0, -46.73); piv.add(ball); S.add(sock);
window.frame = (i, n) => {
  const t = i / (n - 1);
  const e = x => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
  const drop = 1 - e((t - 0.18) / 0.27);            // 0..0.18 uit elkaar, tot 0.45 zakt de bal
  piv.position.z = 46.73 + 16 * drop;
  const k = e((t - 0.55) / 0.15) - e((t - 0.72) / 0.12) * 2 + e((t - 0.86) / 0.12);
  piv.rotation.y = THREE.MathUtils.degToRad(25) * k;
  const a = -0.45 + 0.6 * t, r = 165 - 45 * e(t / 0.5);
  C.position.set(Math.sin(a) * r * 0.6, -Math.cos(a) * r, 54 + 14 * drop); C.up.set(0, 0, 1); C.lookAt(0, 0, 50 + 8 * drop);
  R.render(S, C);
  return R.domElement.toDataURL('image/png');
};
window.klaar = true;
</script></body></html>`;
fs.writeFileSync('rauw/bewijs.html', html);
const br = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const p = await (await br.newContext({ viewport: { width: 540, height: 960 } })).newPage();
p.on('pageerror', e => console.log('ERR', e.message));
await p.goto('file://' + process.cwd() + '/rauw/bewijs.html'); await p.waitForFunction(() => window.klaar, null, { timeout: 60000 });
for (let i = 0; i < N; i++) { const u = await p.evaluate(([i, n]) => window.frame(i, n), [i, N]); fs.writeFileSync(`rauw/bewijs/${String(i).padStart(3, '0')}.png`, Buffer.from(u.split(',')[1], 'base64')); }
await br.close(); console.log('beelden', N);
