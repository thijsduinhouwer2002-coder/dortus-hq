import { createRequire } from 'module'; const { chromium } = createRequire('/home/claude/.npm-global/lib/node_modules/x.js')('playwright');
// Joints you can print? Part 3 (#1258): de twee echte STL's die de gewricht-maker gaf voor de badeend (Poly Haven, CC0)
// (rauw/eend_ball.stl = kop met bal, rauw/eend_socket.stl = lijf met kom). Vorm niet veranderd: alleen camera, licht
// en de stand van de kop. De kop draait om de as van de kom (bal en kom zijn rond, de tool snijdt de kom als kegel)
// en knikt hooguit 25 graden (de tool zegt 30). De eend staat in het bestand 10 graden achterover (maak_model.py); hier staat hij weer recht.
// eend: hele eend met licht en schaduw, de kop draait vanaf beeld 1 naar de kijker.  snede: van opzij doorgesneden, kop los, terug, knikt.
import fs from 'fs';
const W = JSON.parse(fs.readFileSync('rauw/web.json')); const R_BAL = parseFloat(/([\d.]+) mm ball/.exec(W.sum)[1]) / 2;
const pts = f => { const b = fs.readFileSync(f); const n = b.readUInt32LE(80); const a = []; for (let t = 0; t < n; t++) for (let k = 0; k < 3; k++) { const o = 84 + t * 50 + 12 + k * 12; a.push([b.readFloatLE(o), b.readFloatLE(o + 4), b.readFloatLE(o + 8)]); } return a; };
const P = pts('rauw/eend_ball.stl'); const mn = P.reduce((a, p) => Math.min(a, p[2]), Infinity); const tip = P.filter(p => p[2] < mn + 0.6);
const BC = [tip.reduce((s, p) => s + p[0], 0) / tip.length, tip.reduce((s, p) => s + p[1], 0) / tip.length, mn + R_BAL];
console.log('bal', R_BAL, 'midden', BC.map(x => x.toFixed(2)).join(' '));
const b64 = f => fs.readFileSync(f).toString('base64');
const html = `<!doctype html><html><head><style>html,body{margin:0;background:#e6e8ef;overflow:hidden}</style>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}</script></head><body>
<script type="module">
import * as THREE from 'three'; import { STLLoader } from 'three/addons/loaders/STLLoader.js';
const L = new STLLoader(); const g = s => { const b = Uint8Array.from(atob(s), c => c.charCodeAt(0)).buffer; const x = L.parse(b); x.computeVertexNormals(); return x; };
const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setPixelRatio(2); R.setSize(540, 960);
R.localClippingEnabled = true; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
const S = new THREE.Scene(); S.background = new THREE.Color(0xe6e8ef); S.fog = new THREE.Fog(0xe6e8ef, 500, 1000);
const C = new THREE.PerspectiveCamera(30, 540/960, 1, 3000);
S.add(new THREE.HemisphereLight(0xffffff, 0x7a8296, 1.25));
const d = new THREE.DirectionalLight(0xffffff, 2.6); d.position.set(120, -110, 230); d.castShadow = true;
d.shadow.mapSize.set(2048, 2048); Object.assign(d.shadow.camera, { left: -120, right: 120, top: 120, bottom: -120, near: 10, far: 600 }); d.shadow.bias = -0.0008; d.shadow.radius = 5;
S.add(d); S.add(d.target);
const vloer = new THREE.Mesh(new THREE.PlaneGeometry(1500, 1500), new THREE.MeshStandardMaterial({ color: 0xdfe2ea, roughness: 0.95 }));
vloer.receiveShadow = true; S.add(vloer);
const MODE = '${process.env.MODE || 'eend'}';
const BC = ${JSON.stringify(BC)};
const clip = new THREE.Plane(new THREE.Vector3(-1, 0, 0), 0);
const m = (c) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.5, metalness: 0.04, side: THREE.DoubleSide, clippingPlanes: MODE === 'snede' ? [clip] : [] });
const ball = new THREE.Mesh(g('${b64('rauw/eend_ball.stl')}'), m(0xf6c419));
const sock = new THREE.Mesh(g('${b64('rauw/eend_socket.stl')}'), m(0xf0b70e));
for (const x of [ball, sock]) { x.castShadow = true; x.receiveShadow = true; }
if (MODE === 'snede') { vloer.visible = false; S.fog = null; for (const [mesh, c] of [[ball, 0xa79cf2], [sock, 0xfaf6ea]]) { const back = mesh.clone(); back.material = new THREE.MeshBasicMaterial({ color: c, side: THREE.BackSide, clippingPlanes: [clip] }); back.castShadow = false; mesh.add(back); } }
// wereld: eend 10 graden terug gekanteld (staat weer recht), midden van de hals boven de oorsprong
const wereld = new THREE.Group(); wereld.rotation.x = 10 * Math.PI / 180; S.add(wereld);
const binnen = new THREE.Group(); binnen.position.set(-BC[0], -BC[1], 0); wereld.add(binnen); binnen.add(sock);
const piv = new THREE.Group(); piv.position.set(BC[0], BC[1], BC[2]); binnen.add(piv); ball.position.set(-BC[0], -BC[1], -BC[2]); piv.add(ball);
S.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(wereld, true); wereld.position.z = -bb.min.z;
S.updateMatrixWorld(true); const pW = new THREE.Vector3(); piv.getWorldPosition(pW);
const e = x => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
const DEG = Math.PI / 180;
window.info = () => ({ piv: pW.toArray(), bb: new THREE.Box3().setFromObject(wereld).min.toArray().concat(new THREE.Box3().setFromObject(wereld).max.toArray()) });
window.frame = (i, n) => {
  const t = i / (n - 1), s = i / 30;
  piv.rotation.set(0, 0, 0); piv.position.set(BC[0], BC[1], BC[2]);
  if (MODE === 'eend') {
    C.setViewOffset(540, 960, 0, -95, 540, 960);   // eend iets lager, ruimte voor de hook bovenin
    // kop kijkt eerst opzij en draait meteen naar de kijker, knikt, kijkt rond
    piv.rotation.order = 'ZXY';
    piv.rotation.z = (s < 1.2 ? -45 + 90 * (1 - Math.cos(Math.PI * s / 1.2)) / 2 : 45 - 55 * (1 - Math.cos(Math.max(0, s - 2.6) * 1.9)) / 2 * e((s - 2.4) / 0.4)) * DEG;
    piv.rotation.x = 18 * DEG * Math.sin(Math.max(0, s - 1.2) * 3.4) * e((s - 1.2) / 0.3) * (1 - e((s - 2.5) / 0.3));
    const r = 430 - 35 * t, a = (48 - 8 * t) * DEG;   // schuin van voren, tussen voorkant en zijkant
    C.position.set(Math.sin(a) * r, -Math.cos(a) * r, 150 - 25 * t); C.up.set(0, 0, 1); C.lookAt(0, -6, 56);
  } else {
    // van opzij (+X): eerst de hele eend, dan schuift het snijvlak naar het midden van de bal terwijl de camera inzoomt
    const z = e((t - 0.18) / 0.3);
    clip.constant = pW.x + 70 * (1 - e((t - 0.18) / 0.24));
    const los = e((t - 0.5) / 0.07) - e((t - 0.6) / 0.07);   // kop even omhoog los en terug
    piv.position.z = BC[2] + 34 * los;
    const k = e((t - 0.68) / 0.08) - e((t - 0.79) / 0.08) * 2 + e((t - 0.9) / 0.08);
    piv.rotation.x = 25 * DEG * k;                          // knikken naar voren en achteren in beeld
    const cz = 58 + (pW.z - 58) * z, r = 440 - 120 * z;
    C.position.set(pW.x + r, pW.y - 0.12 * r * (1 - z), cz + 0.15 * r * (1 - z)); C.up.set(0, 0, 1); C.lookAt(pW.x, pW.y - 12 * z, cz);
  }
  R.render(S, C);
  return R.domElement.toDataURL('image/png');
};
window.klaar = true;
</script></body></html>`;
const MODE = process.env.MODE || 'eend', N = Number(process.env.N || 150);
const out = `rauw/${MODE}`; fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
fs.writeFileSync(`rauw/${MODE}.html`, html);
const br = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const p = await (await br.newContext({ viewport: { width: 540, height: 960 } })).newPage();
p.on('pageerror', e => console.log('ERR', e.message));
await p.goto('file://' + process.cwd() + `/rauw/${MODE}.html`); await p.waitForFunction(() => window.klaar, null, { timeout: 60000 });
console.log(JSON.stringify(await p.evaluate(() => window.info())));
const only = process.env.ONLY ? process.env.ONLY.split(',').map(Number) : null;
for (let i = 0; i < N; i++) { if (only && !only.includes(i)) continue; const u = await p.evaluate(([i, n]) => window.frame(i, n), [i, N]); fs.writeFileSync(`${out}/${String(i).padStart(3, '0')}.png`, Buffer.from(u.split(',')[1], 'base64')); }
await br.close(); console.log(MODE, 'beelden', N);
