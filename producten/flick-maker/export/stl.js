import { bereidVoor } from './net.js';

function schrijf(netten) {
  const n = netten.reduce((s, d) => s + d.vlakken.length, 0);
  const buf = new ArrayBuffer(84 + n * 50), v = new DataView(buf);
  // de kop mag niet met "solid" beginnen, dan denken programma's dat het een tekst-STL is
  [...'Flick Maker, binary STL, units: millimeters'].forEach((c, i) => v.setUint8(i, c.charCodeAt(0)));
  v.setUint32(80, n, true);
  let o = 84;
  for (const { punten: p, vlakken } of netten) for (const [i, j, k] of vlakken) {
    const a = p[i], b = p[j], c = p[k];
    const u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], w = [c[0] - a[0], c[1] - a[1], c[2] - a[2]];
    const q = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]], l = Math.hypot(...q);
    for (const x of [q[0] / l, q[1] / l, q[2] / l, ...a, ...b, ...c]) { v.setFloat32(o, x, true); o += 4; }
    o += 2;
  }
  return new Uint8Array(buf);
}

/** Alle delen in een binaire STL. STL kent geen namen, kleuren of eenheid: de getallen zijn mm. */
export const naarSTL = (delen) => schrijf(bereidVoor(delen));

/** Een STL per deel: [{ naam, bytes }]. De delen houden hun plek, dus samen inladen past weer in elkaar. */
export const naarSTLPerDeel = (delen) => bereidVoor(delen).map((d) => ({ naam: d.naam, bytes: schrijf([d]) }));

/** Binaire STL terug naar een platte puntenlijst, zoals de invoer. */
export function leesSTL(bytes) {
  const v = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength), n = v.getUint32(80, true);
  if (bytes.byteLength !== 84 + n * 50) throw new Error('STL heeft een verkeerde lengte.');
  const uit = [];
  for (let k = 0; k < n; k++) for (let h = 0; h < 3; h++) {
    const o = 96 + k * 50 + h * 12;
    uit.push([v.getFloat32(o, true), v.getFloat32(o + 4, true), v.getFloat32(o + 8, true)]);
  }
  return uit;
}
