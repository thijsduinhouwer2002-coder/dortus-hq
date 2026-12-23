/** Delen naar één binaire STL (mm). Elk deel blijft een los gesloten net. */
export function naarSTL(delen) {
  const n = delen.reduce((s, d) => s + d.driehoeken.length / 3, 0);
  const buf = new ArrayBuffer(84 + n * 50), v = new DataView(buf);
  [...'Flick Maker, millimeters'].forEach((c, i) => v.setUint8(i, c.charCodeAt(0)));
  v.setUint32(80, n, true);
  let o = 84;
  for (const { driehoeken: t } of delen) {
    for (let i = 0; i < t.length; i += 3) {
      const [a, b, c] = [t[i], t[i + 1], t[i + 2]];
      const u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], w = [c[0] - a[0], c[1] - a[1], c[2] - a[2]];
      const nn = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
      const l = Math.hypot(...nn) || 1;
      for (const x of [...nn.map((q) => q / l), ...a, ...b, ...c]) { v.setFloat32(o, x, true); o += 4; }
      o += 2;
    }
  }
  return new Uint8Array(buf);
}

/** Binaire STL terug naar losse, samenhangende delen: {p: punten, t: driehoeken als nummers}. */
export function leesSTL(bytes) {
  const v = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength), n = v.getUint32(80, true);
  if (bytes.byteLength !== 84 + n * 50) throw new Error('STL heeft een verkeerde lengte.');
  const punten = [], nr = new Map(), tri = [], baas = [];
  const vind = (a) => { while (baas[a] !== a) a = baas[a] = baas[baas[a]]; return a; };
  for (let k = 0; k < n; k++) {
    const t = [];
    for (let h = 0; h < 3; h++) {
      const o = 84 + k * 50 + 12 + h * 12;
      const p = [v.getFloat32(o, true), v.getFloat32(o + 4, true), v.getFloat32(o + 8, true)], s = p.join();
      let i = nr.get(s);
      if (i === undefined) { i = punten.length; nr.set(s, i); punten.push(p); baas.push(i); }
      t.push(i);
    }
    tri.push(t);
    const a = vind(t[0]); baas[vind(t[1])] = a; baas[vind(t[2])] = a;
  }
  const groepen = new Map();
  for (const t of tri) {
    const g = vind(t[0]);
    if (!groepen.has(g)) groepen.set(g, { p: [], t: [], nr: new Map() });
    const d = groepen.get(g);
    d.t.push(t.map((i) => { if (!d.nr.has(i)) { d.nr.set(i, d.p.length); d.p.push(punten[i]); } return d.nr.get(i); }));
  }
  return [...groepen.values()].map(({ p, t }) => ({ p, t }));
}
