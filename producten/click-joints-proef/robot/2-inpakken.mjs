/** Maakt de robot licht genoeg voor een webpagina: minder vlakken, kleinere getallen, ingepakt.
 *  Draaien: node robot/2-inpakken.mjs <werkmap van stap 1> <uit.bin> */
import { readFileSync, writeFileSync } from "node:fs";
import { gzipSync } from "node:zlib";
import { MeshoptEncoder, MeshoptSimplifier } from "meshoptimizer";

const [werk, uit] = process.argv.slice(2);
await MeshoptSimplifier.ready;
await MeshoptEncoder.ready;
const { delen, gewrichten } = JSON.parse(readFileSync(`${werk}/robot.json`, "utf8"));
const lees = (naam, Soort) => { const b = readFileSync(`${werk}/${naam}`); return new Soort(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength)); };
const FOUT_MM = 0.09;

const stukken = [], blokken = [];
let plek = 0, vlakken = 0;
const bewaar = (array) => { const b = Buffer.from(array.buffer, array.byteOffset, array.byteLength); blokken.push(b); plek += b.length; while (plek % 4) { blokken.push(Buffer.alloc(1)); plek++; } };
/** Verschillen met de vorige waarde pakken veel kleiner in dan de waarden zelf. */
const verschil = (array, stap) => { for (let i = array.length - 1; i >= stap; i--) array[i] -= array[i - stap]; return array; };

for (const naam of [...delen.map((d) => d.replaceAll(" ", "_")), ...gewrichten.map((_, i) => `huid_${i}`)]) {
  const punten = lees(`${naam}.punten`, Float32Array), index = lees(`${naam}.vlakken`, Uint32Array);
  const n = punten.length / 7, plekken = new Float32Array(n * 3), extra = new Float32Array(n * 4);
  for (let i = 0; i < n; i++) {
    plekken.set(punten.subarray(i * 7, i * 7 + 3), i * 3);
    extra.set(punten.subarray(i * 7 + 3, i * 7 + 7), i * 4);
  }
  const maat = MeshoptSimplifier.getScale(plekken, 3);
  const [minder] = MeshoptSimplifier.simplifyWithAttributes(index, plekken, 3, extra, 4, [0.25, 0.25, 0.25, 4], null, 3, FOUT_MM / maat, naam.startsWith("huid") ? ["LockBorder"] : []);
  const [nieuw, aantal] = MeshoptEncoder.reorderMesh(minder, true, true);
  if (aantal > 65535) throw new Error(`${naam}: te veel punten (${aantal})`);
  const p = new Int16Array(aantal * 3), e = new Int8Array(aantal * 4);
  for (let oud = 0; oud < n; oud++) {
    const j = nieuw[oud];
    if (j === 0xffffffff) continue;
    for (let a = 0; a < 3; a++) { p[j * 3 + a] = Math.round(plekken[oud * 3 + a] * 100); e[j * 4 + a] = Math.round(extra[oud * 4 + a] * 127); }
    e[j * 4 + 3] = extra[oud * 4 + 3];
  }
  stukken.push({ naam, plek, punten: aantal, index: minder.length });
  vlakken += minder.length / 3;
  bewaar(verschil(p, 3)); bewaar(verschil(e, 4)); bewaar(verschil(Uint16Array.from(minder), 1));
  console.log(naam, index.length / 3, "->", minder.length / 3, "vlakken", aantal, "punten");
}
const kop = Buffer.from(JSON.stringify({ stukken, gewrichten }));
const lengte = Buffer.alloc(4); lengte.writeUInt32LE(kop.length);
const vul = Buffer.alloc((4 - (kop.length % 4)) % 4, 32);
lengte.writeUInt32LE(kop.length + vul.length);
const klaar = gzipSync(Buffer.concat([lengte, kop, vul, ...blokken]), { level: 9 });
writeFileSync(uit, klaar);
console.log(vlakken, "vlakken,", (klaar.length / 1024).toFixed(0), "kB");
