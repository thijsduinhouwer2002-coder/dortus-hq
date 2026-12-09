import { createRequire } from 'module'; const { chromium } = createRequire('/home/claude/.npm-global/lib/node_modules/x.js')('playwright');
// Joints you can print? Part 2 (#1250): de twee echte STL's die de gewricht-maker gaf voor de haai (Poly Haven, CC0)
// (rauw/haai_ball.stl = staart met bal, rauw/haai_socket.stl = lijf met kom). Vorm niet veranderd: alleen camera, licht
// en de stand van de staart (draait om het midden van de bal om de hoogte-as, hooguit 25 graden; de tool zegt 30).
// Lotte #1251: snede begint met de hele haai van boven (geen snede), dan zakt het snijvlak naar de bal terwijl de camera inzoomt;
// snedevlak licht (bijna wit), zodat de gele kom als holte leest.
// haai: hele haai met licht en schaduw, de staart zwaait vanaf beeld 1.  snede: van boven doorgesneden op balhoogte, staart schuift aan en zwaait.
import fs from 'fs';
const R_BAL = 4.0;                                   // tool: 8.0 mm bal
const pts = f => { const b = fs.readFileSync(f); const n = b.readUInt32LE(80); const a = []; for (let t = 0; t < n; t++) for (let k = 0; k < 3; k++) { const o = 84 + t * 50 + 12 + k * 12; a.push([b.readFloatLE(o), b.readFloatLE(o + 4), b.readFloatLE(o + 8)]); } return a; };
const P = pts('rauw/haai_ball.stl'); const mx = Math.max(...P.map(p => p[0])); const tip = P.filter(p => p[0] > mx - 1);
const BC = [mx - R_BAL, tip.reduce((s, p) => s + p[1], 0) / tip.length, tip.reduce((s, p) => s + p[2], 0) / tip.length];
console.log('balmidden', BC.map(x => x.toFixed(2)).join(' '));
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
const MODE = '${process.env.MODE || 'haai'}';
const BC = ${JSON.stringify(BC)}; const LIFT = MODE === 'haai' ? 22 : 0;
const clip = new THREE.Plane(new THREE.Vector3(0, 0, -1), BC[2] + LIFT);
const m = (c) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.5, metalness: 0.04, side: THREE.DoubleSide, clippingPlanes: MODE === 'snede' ? [clip] : [] });
const ball = new THREE.Mesh(g('${b64('rauw/haai_ball.stl')}'), m(0x5847d4));
const sock = new THREE.Mesh(g('${b64('rauw/haai_socket.stl')}'), m(0xe0a526));
for (const x of [ball, sock]) { x.castShadow = true; x.receiveShadow = true; }
if (MODE === 'snede') { vloer.visible = false; S.fog = null; for (const [mesh, c] of [[ball, 0xa79cf2], [sock, 0xfaf6ea]]) { const back = mesh.clone(); back.material = new THREE.MeshBasicMaterial({ color: c, side: THREE.BackSide, clippingPlanes: [clip] }); back.castShadow = false; mesh.add(back); } }
// alles om het lijf centreren: lijf loopt van x 54 tot 200, y 3 tot 92
const OX = -127, OY = -48;
const wereld = new THREE.Group(); wereld.position.set(OX, OY, LIFT); S.add(wereld); wereld.add(sock);
const piv = new THREE.Group(); piv.position.set(BC[0], BC[1], BC[2]); wereld.add(piv); ball.position.set(-BC[0], -BC[1], -BC[2]); piv.add(ball);
const e = x => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
const DEG = Math.PI / 180;
window.frame = (i, n) => {
  const t = i / (n - 1), s = i / 30;
  piv.rotation.set(0, 0, 0); piv.position.set(BC[0], BC[1], BC[2]);
  if (MODE === 'haai') {
    C.setViewOffset(540, 960, 0, -105, 540, 960);  // haai iets lager, ruimte voor de hook bovenin
    // staart zwaait meteen links en rechts, zoals een zwemmende haai
    piv.rotation.z = 25 * DEG * Math.sin(s * 3.2);
    C.position.set(-44 - 15 * t, -450 + 35 * t, 340 - 20 * t); C.up.set(1.1, 0, 1); C.lookAt(-44, 8, 25);
  } else {
    const z = e((t - 0.2) / 0.28);                       // 0 = hele haai, 1 = ingezoomd op de bal
    clip.constant = BC[2] + 90 * (1 - e((t - 0.22) / 0.22)); // snijvlak zakt van boven de rugvin naar balhoogte
    const los = e((t - 0.5) / 0.07) - e((t - 0.6) / 0.07);  // staart even los en weer terug
    piv.position.x = BC[0] - 30 * los;
    const k = e((t - 0.68) / 0.09) - e((t - 0.8) / 0.09) * 2 + e((t - 0.91) / 0.08);
    piv.rotation.z = 25 * DEG * k;
    const hx = OX + 100, hy = OY + 46;                    // midden van de hele haai
    const cx = hx + (OX + BC[0] + 8 - hx) * z, cy = hy + (OY + BC[1] - hy) * z;
    const r = 420 - 140 * z;
    const sch = 0.18 + 0.85 * (1 - z);                  // eerst schuin (vin en kop te zien), dan recht van boven
    C.position.set(cx, cy - sch * r, BC[2] + r); C.up.set(1, 0, 0); C.lookAt(cx, cy, BC[2]);
  }
  R.render(S, C);
  return R.domElement.toDataURL('image/png');
};
window.klaar = true;
</script></body></html>`;
const MODE = process.env.MODE || 'haai', N = Number(process.env.N || 150);
const out = `rauw/${MODE}`; fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
fs.writeFileSync(`rauw/${MODE}.html`, html);
const br = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
const p = await (await br.newContext({ viewport: { width: 540, height: 960 } })).newPage();
p.on('pageerror', e => console.log('ERR', e.message));
await p.goto('file://' + process.cwd() + `/rauw/${MODE}.html`); await p.waitForFunction(() => window.klaar, null, { timeout: 60000 });
const only = process.env.ONLY ? process.env.ONLY.split(',').map(Number) : null;
for (let i = 0; i < N; i++) { if (only && !only.includes(i)) continue; const u = await p.evaluate(([i, n]) => window.frame(i, n), [i, N]); fs.writeFileSync(`${out}/${String(i).padStart(3, '0')}.png`, Buffer.from(u.split(',')[1], 'base64')); }
await br.close(); console.log(MODE, 'beelden', N);
