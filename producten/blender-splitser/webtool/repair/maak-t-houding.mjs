// Maakt een nagemaakt beeldje in T-houding op een ronde voet (kan 3 Daan #1196): voet 52 mm, armen wijd en scheef, rok en haar.
// Zo staat de voet ver achter in de lijst met vlakke kanten van de omhulling, net als bij het VRoid-beeldje van Daan.
// Draai: MF=/pad/naar/node_modules/manifold-3d/manifold.js DORTUS=/pad/naar/dortus node maak-t-houding.mjs proef/t-houding.stl
import fs from "fs";
const wasm = await (await import(process.env.MF)).default(); wasm.setup();
const { Manifold } = wasm;
const { trisToSTL } = await import(process.env.DORTUS + "/tools/scale/schaal.js");
const voet = Manifold.cylinder(5, 26, 26, 96);
const benen = Manifold.cube([22, 14, 85]).translate([-11, -7, 5]);
const romp = Manifold.cube([34, 18, 65]).translate([-17, -9, 88]);
const armen = Manifold.cube([85, 10, 10]).translate([-85, -5, 140]).add(Manifold.cube([85, 10, 10]).translate([0, -3, 150]));
const handen = Manifold.sphere(8, 32).translate([-88, 0, 145]).add(Manifold.sphere(8, 32).translate([88, 2, 155]));
const hoofd = Manifold.sphere(16, 48).translate([0, 0, 176]);
const haar = Manifold.cube([40, 14, 60]).translate([-20, 6, 130]); // haar of cape achter, schuin uitstekend
const rok = Manifold.cylinder(30, 30, 18, 12).translate([0, 0, 70]); // rok, 12 zijden

const fig = Manifold.union([voet, benen, romp, armen, handen, hoofd, haar, rok]);
const m = fig.getMesh();
const tris = new Float32Array(m.triVerts.length * 3);
for (let i = 0; i < m.triVerts.length; i++) for (let k = 0; k < 3; k++) tris[i * 3 + k] = m.vertProperties[m.triVerts[i] * m.numProp + k];
fs.writeFileSync(process.argv[2], Buffer.from(trisToSTL(tris)));
console.log("t-houding", m.triVerts.length / 3, "driehoeken, status", fig.status(), "vol", fig.volume().toFixed(0));
