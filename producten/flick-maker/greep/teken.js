// Eigen tekenaar: driehoeken met schaduwberekening naar een PNG. Alleen voor het overzicht.
import { deflateSync, crc32 } from 'node:zlib';
export class Doek {
  constructor(b, h, kleur) { this.b = b; this.h = h; this.k = new Float32Array(b * h * 3); this.z = new Float32Array(b * h).fill(-1e9); for (let i = 0; i < b * h; i++) this.k.set(kleur, i * 3); }
  /** kijk: [x, y, z] -> [schermx, schermy, dichterbij is groter] */
  net(driehoeken, kleur, kijk) {
    const nr = new Map(), P = [], N = [], T = [];
    for (const p of driehoeken) { const s = `${p[0]},${p[1]},${p[2]}`; let i = nr.get(s); if (i === undefined) { i = P.length; nr.set(s, i); P.push(kijk(p)); N.push([]); } T.push(i); }
    const F = [];
    for (let i = 0; i < T.length; i += 3) {
      const [a, b, c] = [P[T[i]], P[T[i + 1]], P[T[i + 2]]], u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], w = [c[0] - a[0], c[1] - a[1], c[2] - a[2]];
      const n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]; F.push(n);
      for (let k = 0; k < 3; k++) N[T[i + k]].push(n);
    }
    for (let i = 0; i < T.length; i += 3) {
      const n = F[i / 3], l = Math.hypot(...n) || 1;
      // zachte overgang over kleine hoeken, scherpe randen blijven scherp
      const hn = [0, 1, 2].map((k) => { const s = [0, 0, 0]; for (const q of N[T[i + k]]) { const lq = Math.hypot(...q) || 1; if ((q[0] * n[0] + q[1] * n[1] + q[2] * n[2]) / (lq * l) > 0.8) { s[0] += q[0]; s[1] += q[1]; s[2] += q[2]; } } const m = Math.hypot(...s) || 1; return s.map((x) => x / m); });
      this.vlak(P[T[i]], P[T[i + 1]], P[T[i + 2]], hn, kleur);
    }
  }
  vlak(a, b, c, hn, kleur) {
    const D = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
    if (Math.abs(D) < 1e-9) return;
    const y0 = Math.max(0, Math.ceil(Math.min(a[1], b[1], c[1]))), y1 = Math.min(this.h - 1, Math.floor(Math.max(a[1], b[1], c[1]))), x0 = Math.max(0, Math.ceil(Math.min(a[0], b[0], c[0]))), x1 = Math.min(this.b - 1, Math.floor(Math.max(a[0], b[0], c[0])));
    for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
      const v = ((x - a[0]) * (c[1] - a[1]) - (y - a[1]) * (c[0] - a[0])) / D, w = ((b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0])) / D, u = 1 - v - w;
      if (u < -1e-6 || v < -1e-6 || w < -1e-6) continue;
      const z = u * a[2] + v * b[2] + w * c[2], p = y * this.b + x;
      if (z <= this.z[p]) continue;
      this.z[p] = z;
      const n = [0, 1, 2].map((k) => u * hn[0][k] + v * hn[1][k] + w * hn[2][k]), l = Math.hypot(...n) || 1, s = n[2] < 0 ? -1 : 1, [nx, ny, nz] = n.map((q) => (q * s) / l);
      const licht = 0.4 + 0.74 * Math.max(0, -0.62 * nx - 0.55 * ny + 0.56 * nz) + 0.16 * Math.max(0, 0.8 * nx + 0.2 * ny + 0.5 * nz), glans = 0.28 * Math.max(0, -0.42 * nx - 0.38 * ny + 0.82 * nz) ** 24;
      for (let k = 0; k < 3; k++) this.k[p * 3 + k] = Math.min(255, kleur[k] * licht + 255 * glans);
    }
  }
  /** Zachte schaduw in naden en onder randen, uit de dieptekaart. */
  diepteschaduw(r = 14, sterk = 0.75) {
    const uit = this.k.slice(), { b, h, z } = this, ri = Array.from({ length: 16 }, (_, i) => [Math.cos(i * 2.4), Math.sin(i * 2.4), 0.25 + (0.75 * i) / 15]);
    for (let y = 0; y < h; y++) for (let x = 0; x < b; x++) {
      const p = y * b + x; if (z[p] < -1e8) continue;
      let s = 0;
      for (const [c, q, f] of ri) { const u = Math.round(x + c * r * f), v = Math.round(y + q * r * f); if (u < 0 || v < 0 || u >= b || v >= h) continue; const d = z[v * b + u] - z[p]; if (d > 1.2 * r * f * 0.35) s += Math.min(1, d / (r * f)) * (d < 4 * r ? 1 : 0.4); }
      const g = 1 - sterk * Math.min(1, s / 12);
      for (let k = 0; k < 3; k++) uit[p * 3 + k] *= g;
    }
    this.k = uit;
  }
  streken(plan, x0, y0, k, dik, kleur, afstand) {
    for (let y = Math.floor(y0 - 14 * k); y < y0 + 4 * k; y++) for (let x = Math.floor(x0 - dik * 2); x < x0 + plan.breedte * k + dik * 2; x++) {
      if (x < 0 || y < 0 || x >= this.b || y >= this.h) continue;
      const a = Math.max(0, Math.min(1, dik - afstand(plan.streken, (x - x0) / k, (y0 - y) / k) * k + 0.5)), p = (y * this.b + x) * 3;
      for (let q = 0; q < 3; q++) this.k[p + q] += (kleur[q] - this.k[p + q]) * a;
    }
  }
  png(deel = 2) {
    const b = Math.floor(this.b / deel), h = Math.floor(this.h / deel), rij = Buffer.alloc(h * (b * 3 + 1));
    for (let y = 0; y < h; y++) for (let x = 0; x < b; x++) for (let k = 0; k < 3; k++) { let s = 0; for (let j = 0; j < deel; j++) for (let i = 0; i < deel; i++) s += this.k[((y * deel + j) * this.b + x * deel + i) * 3 + k]; rij[y * (b * 3 + 1) + 1 + x * 3 + k] = Math.round(s / deel / deel); }
    const stuk = (n, d) => { const q = Buffer.alloc(12 + d.length); q.writeUInt32BE(d.length); q.write(n, 4, 'latin1'); d.copy(q, 8); q.writeUInt32BE(crc32(q.subarray(4, 8 + d.length)) >>> 0, 8 + d.length); return q; };
    const kop = Buffer.alloc(13); kop.writeUInt32BE(b); kop.writeUInt32BE(h, 4); kop.set([8, 2, 0, 0, 0], 8);
    return Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), stuk('IHDR', kop), stuk('IDAT', deflateSync(rij, { level: 9 })), stuk('IEND', Buffer.alloc(0))]);
  }
}
