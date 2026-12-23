// Van afstandsveld naar gesloten net: bemonsteren, zelf ondersteunend maken, omzetten en uitdunnen.

/** Rooster met waarden (negatief = materiaal). Laag 1 ligt op het bed, dus z = 0 is een precies vlak. */
export function bemonster(f, doos, cel) {
  const h = cel, B = 4, vak = (x) => Math.ceil(x / B) * B + 1;
  const nx = vak((doos.x1 - doos.x0) / h + 4), ny = vak((doos.y1 - doos.y0) / h + 4), nz = vak(doos.z1 / h + 4);
  const X = (doos.x0 + doos.x1) / 2 - ((nx - 1) * h) / 2, Y = (doos.y0 + doos.y1) / 2 - ((ny - 1) * h) / 2, Z = -h;
  const v = new Float32Array(nx * ny * nz).fill(1e3), ruim = B * h * 0.8661 * 1.7;
  // eerst grof: blokken die ver van de wand liggen krijgen in een keer hun waarde
  for (let c = 0; c < nz; c += B) for (let b = 0; b < ny; b += B) for (let a = 0; a < nx; a += B) {
    const m = f(X + (a + B / 2) * h, Y + (b + B / 2) * h, Z + (c + B / 2) * h), ver = Math.abs(m) > ruim;
    for (let k = c; k < Math.min(nz, c + B); k++) for (let j = b; j < Math.min(ny, b + B); j++) for (let i = a; i < Math.min(nx, a + B); i++)
      v[(k * ny + j) * nx + i] = ver ? m : f(X + i * h, Y + j * h, Z + k * h);
  }
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) if (i === 0 || j === 0 || i === nx - 1 || j === ny - 1) for (let k = 0; k < nz; k++) v[(k * ny + j) * nx + i] = Math.max(h, v[(k * ny + j) * nx + i]);
  return { v, nx, ny, nz, X, Y, Z, h };
}

/** Van boven naar beneden: elke laag krijgt minstens de laag erboven, een halve stap kleiner. Zo kan niets
 *  steiler overhangen dan `graden`, en begint er nooit iets in de lucht. */
export function zelfDragend(r, graden = 41) {
  const { v, nx, ny, nz } = r, t = Math.tan((graden * Math.PI) / 180), s = t * Math.SQRT1_2, laag = nx * ny;
  for (let k = nz - 2; k >= 1; k--) for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) {
    const p = (k * ny + j) * nx + i, q = p + laag, m = v[q];
    if (m >= 0 && v[p] <= m) continue;
    let g = Math.max(v[q - 1], v[q + 1], v[q - nx], v[q + nx]) * t + m * (1 - t);
    const d = Math.max(v[q - 1 - nx], v[q + 1 - nx], v[q - 1 + nx], v[q + 1 + nx]) * s + m * (1 - s);
    if (d > g) g = d;
    if (g < v[p]) v[p] = g;
  }
}
/** a zonder b. */
export function snijd(r, f) {
  const { v, nx, ny, nz, X, Y, Z, h } = r;
  for (let k = 0; k < nz; k++) for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
    const p = (k * ny + j) * nx + i, g = f(X + i * h, Y + j * h, Z + k * h);
    if (g > v[p]) v[p] = g;
  }
}
/** Onder z = 0 is niets. Laag 0 ligt onder het bed, laag 1 er precies op; naarNet zet de onderkant op laag 1. */
export function bed(r) { r.v.fill(r.h, 0, r.nx * r.ny); }

// ---------- tabel voor blokjes, uitgerekend in plaats van overgeschreven ----------
const HOEK = [[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]];
const RIB = [[0, 1], [1, 2], [3, 2], [0, 3], [4, 5], [5, 6], [7, 6], [4, 7], [0, 4], [1, 5], [2, 6], [3, 7]];
const VLAK = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]; // van buiten gezien tegen de klok in
const ribNr = (a, b) => RIB.findIndex((r) => (r[0] === a && r[1] === b) || (r[0] === b && r[1] === a));
const TABEL = Array.from({ length: 256 }, (_, c) => {
  const vol = (q) => (c >> q) & 1, naar = new Map();
  for (const f of VLAK) for (let i = 0; i < 4; i++) {
    // elke volle hoekgroep op dit vlak krijgt een lijntje van de rib waar je hem uitgaat naar de rib waar je erin komt
    const a = f[i], b = f[(i + 1) % 4];
    if (!vol(a) || vol(b)) continue;
    let j = i;
    while (vol(f[(j + 3) % 4])) j = (j + 3) % 4;
    naar.set(ribNr(a, b), ribNr(f[(j + 3) % 4], f[j]));
  }
  const tri = [], gehad = new Set();
  for (const s of naar.keys()) {
    if (gehad.has(s)) continue;
    const l = [];
    for (let q = s; !gehad.has(q); q = naar.get(q)) { gehad.add(q); l.push(q); }
    for (let k = 1; k + 1 < l.length; k++) tri.push(l[0], l[k + 1], l[k]);
  }
  return tri;
});

export function naarNet(r) {
  const { v, nx, ny, nz, X, Y, Z, h } = r, laag = nx * ny, st = [1, nx, laag];
  const p = [], t = [], nr = new Map();
  const hoek = HOEK.map(([a, b, c]) => a + b * nx + c * laag), as = RIB.map(([a, b]) => [0, 1, 2].findIndex((q) => HOEK[a][q] !== HOEK[b][q]));
  for (let k = 0; k + 1 < nz; k++) for (let j = 0; j + 1 < ny; j++) for (let i = 0; i + 1 < nx; i++) {
    const o = k * laag + j * nx + i;
    let c = 0;
    for (let q = 0; q < 8; q++) if (v[o + hoek[q]] < 0) c |= 1 << q;
    if (c === 0 || c === 255) continue;
    const l = TABEL[c];
    for (let q = 0; q < l.length; q++) {
      const e = l[q], u = o + hoek[RIB[e][0]], s = u * 3 + as[e];
      let n = nr.get(s);
      if (n === undefined) {
        const w = u + st[as[e]], g = Math.min(0.98, Math.max(0.02, v[u] / (v[u] - v[w]))), z = Math.floor(u / laag), y = Math.floor((u - z * laag) / nx), x = u - z * laag - y * nx;
        const m = [x, y, z]; m[as[e]] += z === 0 ? (as[e] === 2 ? 1 : g) : g;
        n = p.length / 3; nr.set(s, n);
        p.push(X + m[0] * h, Y + m[1] * h, Z + m[2] * h);
      }
      t.push(n);
    }
  }
  return { p: Float64Array.from(p), t: Int32Array.from(t) };
}

// ---------- uitdunnen: korte zijden samenvouwen zolang het vlak hooguit `fout` mm verschuift ----------
export function dunUit({ p, t }, fout = 0.02) {
  const V = p.length / 3, F = t.length / 3, Q = new Float64Array(V * 11), buur = Array.from({ length: V }, () => []);
  const norm = (a, b, c) => {
    const g = (n, k) => p[n * 3 + k];
    const ax = g(a, 0), ay = g(a, 1), az = g(a, 2), ux = g(b, 0) - ax, uy = g(b, 1) - ay, uz = g(b, 2) - az, wx = g(c, 0) - ax, wy = g(c, 1) - ay, wz = g(c, 2) - az;
    return [uy * wz - uz * wy, uz * wx - ux * wz, ux * wy - uy * wx];
  };
  for (let f = 0; f < F; f++) {
    const a = t[f * 3], b = t[f * 3 + 1], c = t[f * 3 + 2], n = norm(a, b, c), l = Math.hypot(...n);
    for (const x of [a, b, c]) buur[x].push(f);
    if (l < 1e-12) continue;
    const [x, y, z] = n.map((q) => q / l), d = -(x * p[a * 3] + y * p[a * 3 + 1] + z * p[a * 3 + 2]), w = l / 2;
    const q = [x * x, x * y, x * z, x * d, y * y, y * z, y * d, z * z, z * d, d * d, 1];
    for (const s of [a, b, c]) for (let k = 0; k < 11; k++) Q[s * 11 + k] += q[k] * w;
  }
  const kost = (a, b, x, y, z) => {
    const A = a * 11, B = b * 11, q0 = Q[A] + Q[B], q1 = Q[A + 1] + Q[B + 1], q2 = Q[A + 2] + Q[B + 2], q3 = Q[A + 3] + Q[B + 3], q4 = Q[A + 4] + Q[B + 4], q5 = Q[A + 5] + Q[B + 5];
    const q6 = Q[A + 6] + Q[B + 6], q7 = Q[A + 7] + Q[B + 7], q8 = Q[A + 8] + Q[B + 8], q9 = Q[A + 9] + Q[B + 9], w = Q[A + 10] + Q[B + 10];
    return Math.max(0, x * (x * q0 + 2 * (y * q1 + z * q2 + q3)) + y * (y * q4 + 2 * (z * q5 + q6)) + z * (z * q7 + 2 * q8) + q9) / (w || 1);
  };
  // plek met de kleinste fout: een van de twee punten of het midden; uitkomst in mx, my, mz
  let mx = 0, my = 0, mz = 0;
  const beste = (a, b) => {
    let k = Infinity;
    const A = a * 3, B = b * 3;
    for (let s = 0; s <= 1; s += 0.5) {
      const x = p[A] + (p[B] - p[A]) * s, y = p[A + 1] + (p[B + 1] - p[A + 1]) * s, z = p[A + 2] + (p[B + 2] - p[A + 2]) * s, q = kost(a, b, x, y, z) + (s === 0.5 ? 1e-12 : 0);
      if (q < k) { k = q; mx = x; my = y; mz = z; }
    }
    return k;
  };
  const dood = new Uint8Array(F), weg = new Uint8Array(V), merk = new Int32Array(V).fill(-1);
  let bon = 0;
  const veilig = (s, ander, x, y, z) => { // geen driehoek mag omklappen, kantelen of een splinter worden
    for (const f of buur[s]) {
      const c0 = t[f * 3], c1 = t[f * 3 + 1], c2 = t[f * 3 + 2];
      if (c0 === ander || c1 === ander || c2 === ander) continue;
      const q = c0 === s ? c1 : c1 === s ? c2 : c0, r = c0 === s ? c2 : c1 === s ? c0 : c1; // s, q, r in volgorde
      const ax = p[q * 3], ay = p[q * 3 + 1], az = p[q * 3 + 2], ux = p[r * 3] - ax, uy = p[r * 3 + 1] - ay, uz = p[r * 3 + 2] - az;
      const wx = p[s * 3] - ax, wy = p[s * 3 + 1] - ay, wz = p[s * 3 + 2] - az, vx = x - ax, vy = y - ay, vz = z - az;
      const n0 = uy * wz - uz * wy, n1 = uz * wx - ux * wz, n2 = ux * wy - uy * wx, m0 = uy * vz - uz * vy, m1 = uz * vx - ux * vz, m2 = ux * vy - uy * vx;
      const l0 = Math.sqrt(n0 * n0 + n1 * n1 + n2 * n2), l1 = Math.sqrt(m0 * m0 + m1 * m1 + m2 * m2);
      const lang = Math.sqrt(Math.max(ux * ux + uy * uy + uz * uz, vx * vx + vy * vy + vz * vz, (vx - ux) ** 2 + (vy - uy) ** 2 + (vz - uz) ** 2));
      if (l1 < 0.03 * lang * Math.min(lang, 1) || n0 * m0 + n1 * m1 + n2 * m2 < (l0 < 0.02 ? 0.6 : 0.9) * l0 * l1) return false;
    }
    return true;
  };
  const vouw = (a, b) => {
    // de twee punten mogen precies twee buren delen, anders raakt het net met zichzelf in de knoop
    const m1 = ++bon, m2 = ++bon;
    let samen = 0;
    for (const f of buur[a]) for (let k = 0; k < 3; k++) merk[t[f * 3 + k]] = m1;
    for (const f of buur[b]) for (let k = 0; k < 3; k++) { const q = t[f * 3 + k]; if (q !== a && q !== b && merk[q] === m1) { merk[q] = m2; samen++; } }
    if (samen !== 2) return false;
    const x = mx, y = my, z = mz;
    if (!veilig(a, b, x, y, z) || !veilig(b, a, x, y, z)) return false;
    p[a * 3] = x; p[a * 3 + 1] = y; p[a * 3 + 2] = z;
    for (let k = 0; k < 11; k++) Q[a * 11 + k] += Q[b * 11 + k];
    const rand = [];
    for (const f of buur[b]) {
      if (t[f * 3] === a || t[f * 3 + 1] === a || t[f * 3 + 2] === a) { dood[f] = 1; for (let k = 0; k < 3; k++) if (t[f * 3 + k] !== a && t[f * 3 + k] !== b) rand.push(t[f * 3 + k]); continue; }
      for (let k = 0; k < 3; k++) if (t[f * 3 + k] === b) t[f * 3 + k] = a;
      buur[a].push(f);
    }
    for (const q of [a, ...rand]) buur[q] = buur[q].filter((f) => !dood[f]);
    buur[b] = null; weg[b] = 1;
    return true;
  };
  // in rondes: eerst wat niets kost en kort is, daarna steeds iets meer
  const eind = fout * fout;
  let kort = 2.5 * Math.hypot(p[t[0] * 3] - p[t[1] * 3], p[t[0] * 3 + 1] - p[t[1] * 3 + 1], p[t[0] * 3 + 2] - p[t[1] * 3 + 2]) + 0.6;
  for (const deel of [0.001, 0.002, 0.01, 0.03, 0.1, 0.3, 0.6, 1, 1]) {
    for (let a = 0; a < V; a++) {
      if (weg[a]) continue;
      for (let i = 0; i < buur[a].length; i++) {
        const f = buur[a][i], o = f * 3, b = t[o] === a ? t[o + 1] : t[o + 1] === a ? t[o + 2] : t[o];
        const l = (p[a * 3] - p[b * 3]) ** 2 + (p[a * 3 + 1] - p[b * 3 + 1]) ** 2 + (p[a * 3 + 2] - p[b * 3 + 2]) ** 2;
        if (l > kort * kort || beste(a, b) > eind * deel) continue;
        if (vouw(a, b)) i = -1;
      }
    }
    kort *= 1.8;
  }
  const nr = new Map(), P = [], T = [];
  for (let f = 0; f < F; f++) if (!dood[f]) for (let k = 0; k < 3; k++) {
    const x = t[f * 3 + k];
    if (!nr.has(x)) { nr.set(x, P.length); P.push([p[x * 3], p[x * 3 + 1], p[x * 3 + 2]]); }
    T.push(nr.get(x));
  }
  return { p: P, t: T };
}

/** Losse stukjes kleiner dan `deel` van het grootste weglaten (splinters van snijden). */
export function grootste({ p, t }, deel = 0.02) {
  const n = p.length / 3, baas = Int32Array.from({ length: n }, (_, i) => i), vind = (a) => { while (baas[a] !== a) a = baas[a] = baas[baas[a]]; return a; };
  for (let i = 0; i < t.length; i += 3) { baas[vind(t[i + 1])] = vind(t[i]); baas[vind(t[i + 2])] = vind(t[i]); }
  const tel = new Map();
  for (let i = 0; i < t.length; i += 3) { const g = vind(t[i]); tel.set(g, (tel.get(g) ?? 0) + 1); }
  const grens = Math.max(...tel.values()) * deel;
  const uit = [];
  for (let i = 0; i < t.length; i += 3) if (tel.get(vind(t[i])) >= grens) uit.push(t[i], t[i + 1], t[i + 2]);
  return { p, t: Int32Array.from(uit) };
}
