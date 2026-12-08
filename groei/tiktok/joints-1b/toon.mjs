import { createRequire } from 'module'; const { chromium } = createRequire('/home/claude/.npm-global/lib/node_modules/x.js')('playwright');
// Joints you can print? Part 1 versie 2 (#1171): de twee echte STL's die de gewricht-maker gaf voor de eigen ledenpop
// (rauw/figuur_ball.stl = hoofd met bal, rauw/figuur_socket.stl = lijf met kom). Vorm niet veranderd: alleen camera, licht
// en de stand van het hoofd (draait om het midden van de bal, hooguit 25 graden; de tool zegt 30).
// pop: hele pop met licht en schaduw, het hoofd kantelt vanaf beeld 1.  snede: doorgesneden nek, bal zakt in de kom en kantelt.
import fs from 'fs';
const parseMin = f => { const b = fs.readFileSync(f); const n = b.readUInt32LE(80); let mz = 1e9; for (let t = 0; t < n; t++) for (let k = 0; k < 3; k++) mz = Math.min(mz, b.readFloatLE(84 + t * 50 + 12 + k * 12 + 8)); return mz; };
const R_BAL = 4.0;                                   // tool: 8.0 mm bal
const CZ = parseMin('rauw/figuur_ball.stl') + R_BAL;   // midden van de bal
console.log('balmidden z', CZ.toFixed(2));
const b64 = f => fs.readFileSync(f).toString('base64');
const html = `<!doctype html><html><head><style>html,body{margin:0;background:#eef0f5;overflow:hidden}</style>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}</script></head><body>
<script type="module">
import * as THREE from 'three'; import { STLLoader } from 'three/addons/loaders/STLLoader.js';
const L = new STLLoader(); const g = s => { const b = Uint8Array.from(atob(s), c => c.charCodeAt(0)).buffer; const x = L.parse(b); x.computeVertexNormals(); return x; };
const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setPixelRatio(2); R.setSize(540, 960);
R.localClippingEnabled = true; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
const S = new THREE.Scene(); S.background = new THREE.Color(0xe6e8ef); S.fog = new THREE.Fog(0xe6e8ef, 380, 800);
const C = new THREE.PerspectiveCamera(30, 540/960, 1, 3000);
S.add(new THREE.HemisphereLight(0xffffff, 0x7a8296, 1.25));
const d = new THREE.DirectionalLight(0xffffff, 2.6); d.position.set(70, -90, 190); d.castShadow = true;
d.shadow.mapSize.set(2048, 2048); Object.assign(d.shadow.camera, { left: -110, right: 110, top: 110, bottom: -110, near: 10, far: 500 }); d.shadow.bias = -0.0008; d.shadow.radius = 5;
S.add(d); S.add(d.target);
const vloer = new THREE.Mesh(new THREE.PlaneGeometry(1200, 1200), new THREE.MeshStandardMaterial({ color: 0xdfe2ea, roughness: 0.95 }));
vloer.receiveShadow = true; S.add(vloer);
const clip = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0);
const MODE = '${process.env.MODE || 'pop'}';
const m = (c) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.5, metalness: 0.04, side: THREE.DoubleSide, clippingPlanes: MODE === 'snede' ? [clip] : [] });
const ball = new THREE.Mesh(g('${b64('rauw/figuur_ball.stl')}'), m(0x5847d4));
const sock = new THREE.Mesh(g('${b64('rauw/figuur_socket.stl')}'), m(0xe0a526));
for (const x of [ball, sock]) { x.castShadow = true; x.receiveShadow = true; }
if (MODE === 'snede') { vloer.visible = false; for (const [mesh, c] of [[ball, 0x2e2380], [sock, 0x8a6210]]) { const back = mesh.clone(); back.material = new THREE.MeshBasicMaterial({ color: c, side: THREE.BackSide, clippingPlanes: [clip] }); back.castShadow = false; mesh.add(back); } }
const CZ = ${CZ};
const piv = new THREE.Group(); piv.position.set(0, 0, CZ); S.add(piv); ball.position.set(0, 0, -CZ); piv.add(ball); S.add(sock);
const e = x => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
const DEG = Math.PI / 180;
window.frame = (i, n) => {
  const t = i / (n - 1), s = i / 30;
  if (MODE === 'pop') {
    // hoofd kantelt meteen: opzij, terug, andere kant, knikt
    piv.rotation.set(0, 0, 0);
    const zij = 25 * Math.sin(s * 2.4) * e(s / 0.35);
    const knik = 12 * Math.max(0, Math.sin(s * 1.7 - 1.2));
    piv.rotation.y = zij * DEG; piv.rotation.x = -knik * DEG;
    const a = -0.55 + 0.35 * t, r = 370 - 22 * t;
    C.position.set(Math.sin(a) * r, -Math.cos(a) * r, 85); C.up.set(0, 0, 1); C.lookAt(0, 0, 84 + 4 * t);
  } else {
    const drop = 1 - e((t - 0.12) / 0.3);
    piv.position.z = CZ + 22 * drop;
    const k = e((t - 0.5) / 0.14) - e((t - 0.68) / 0.12) * 2 + e((t - 0.84) / 0.12);
    piv.rotation.set(0, 25 * DEG * k, 0);
    const a = -0.35 + 0.4 * t, r = 165 - 35 * e(t / 0.45);
    C.position.set(Math.sin(a) * r * 0.5, -Math.cos(a) * r, CZ + 12 + 10 * drop); C.up.set(0, 0, 1); C.lookAt(0, 0, CZ + 5 + 10 * drop);
  }
  R.render(S, C);
  return R.domElement.toDataURL('image/png');
};
window.klaar = true;
</script></body></html>`;
const MODE = process.env.MODE || 'pop', N = Number(process.env.N || 150);
const out = `rauw/${MODE}`; fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
fs.writeFileSync(`rauw/${MODE}.html`, html);
const br = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const p = await (await br.newContext({ viewport: { width: 540, height: 960 } })).newPage();
p.on('pageerror', e => console.log('ERR', e.message));
await p.goto('file://' + process.cwd() + `/rauw/${MODE}.html`); await p.waitForFunction(() => window.klaar, null, { timeout: 60000 });
const only = process.env.ONLY ? process.env.ONLY.split(',').map(Number) : null;
for (let i = 0; i < N; i++) { if (only && !only.includes(i)) continue; const u = await p.evaluate(([i, n]) => window.frame(i, n), [i, N]); fs.writeFileSync(`${out}/${String(i).padStart(3, '0')}.png`, Buffer.from(u.split(',')[1], 'base64')); }
await br.close(); console.log(MODE, 'beelden', N);
