const { default: Module } = await import(process.env.MF || './node_modules/manifold-3d/manifold.js');
// Maakt tools/hollow/example-pawn.stl (eigen ontwerp, pion 38 x 38 x 58 mm): MF=<pad>/manifold.js node maak-pion.mjs <uit.stl>
import fs from 'fs';
const wasm = await Module(); wasm.setup();
const { Manifold, CrossSection } = wasm;
// chess pawn profile (r, z) in mm, own design
const P = [[0,0],[19,0],[19,4],[16,6],[13,9],[13,11],[10,14],[8.5,22],[7.5,32],[11,34],[11,37],[7,38.5]];
// head: circle radius 10 centered at z=48
for (let a=-60;a<=90;a+=6){const t=a*Math.PI/180;P.push([10*Math.cos(t),48+10*Math.sin(t)]);}
P.push([0,58]);
const cs = new CrossSection([P.map(([r,z])=>[r,z])]);
const m = Manifold.revolve(cs, 96);
const mesh = m.getMesh(); const n = mesh.numTri;
const buf = Buffer.alloc(84 + n*50); buf.write('Dortus example pawn',0); buf.writeUInt32LE(n,80);
const v = mesh.vertProperties, s = mesh.numProp, t = mesh.triVerts;
for (let i=0;i<n;i++){const o=84+i*50; for(let k=0;k<3;k++){const j=t[3*i+k]; for(let c=0;c<3;c++) buf.writeFloatLE(v[j*s+c], o+12+k*12+c*4);} }
fs.writeFileSync(process.argv[2], buf);
console.log('tris',n,'vol',m.volume().toFixed(0),'bbox',JSON.stringify(m.boundingBox()));
