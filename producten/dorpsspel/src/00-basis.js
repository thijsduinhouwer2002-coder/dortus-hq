// Basis: toeval met vaste uitkomst, pixeldoek, kleuren.
const D = window.D = {};
D.W = 640; D.H = 360;          // tekenvlak in spelpixels
D.WW = 1740; D.DORP = 1570; D.WH = 1020;       // wereld in spelpixels
D.mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
D.hash = (x, y, s = 0) => {
  let n = Math.imul(x | 0, 374761393) ^ Math.imul(y | 0, 668265263) ^ Math.imul(s | 0, 1274126177);
  n = Math.imul(n ^ (n >>> 13), 1274126177); return ((n ^ (n >>> 16)) >>> 0) / 4294967296;
};
D.noise = (x, y, s = 0) => {
  const X = Math.floor(x), Y = Math.floor(y), f = x - X, g = y - Y;
  const u = f * f * (3 - 2 * f), v = g * g * (3 - 2 * g), h = D.hash;
  return (h(X, Y, s) * (1 - u) + h(X + 1, Y, s) * u) * (1 - v) + (h(X, Y + 1, s) * (1 - u) + h(X + 1, Y + 1, s) * u) * v;
};
D.fbm = (x, y, s = 0) => D.noise(x, y, s) * .6 + D.noise(x * 2.1, y * 2.1, s + 7) * .27 + D.noise(x * 4.3, y * 4.3, s + 13) * .13;
D.rgb = h => h.length === 4 ? D.rgb('#' + [...h.slice(1)].map(c => c + c).join('')) : [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
D.mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);

// Pixeldoek: elke pixel zelf zetten, daarna in een keer naar een canvas.
D.Doek = class {
  constructor(w, h) { this.w = w; this.h = h; this.d = new Uint8ClampedArray(w * h * 4); }
  set(x, y, c, a = 255) {
    x |= 0; y |= 0; if (x < 0 || y < 0 || x >= this.w || y >= this.h) return;
    if (typeof c === 'string') c = kleur(c);
    const i = (y * this.w + x) * 4; this.d[i] = c[0]; this.d[i + 1] = c[1]; this.d[i + 2] = c[2]; this.d[i + 3] = a;
  }
  get(x, y) { if (x < 0 || y < 0 || x >= this.w || y >= this.h) return null; const i = (y * this.w + x) * 4; return this.d[i + 3] ? [this.d[i], this.d[i + 1], this.d[i + 2]] : null; }
  rect(x, y, w, h, c) { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.set(x + i, y + j, c); return this; }
  // tekening uit tekst: elk teken is een kleur uit het palet, punt is leeg
  tekst(x, y, rijen, pal, spiegel) { rijen.forEach((r, j) => { for (let i = 0; i < r.length; i++) { const k = pal[r[i]]; if (k) this.set(x + (spiegel ? r.length - 1 - i : i), y + j, k); } }); return this; }
  schaduwbol(cx, cy, rx, ry, tinten, seed = 0, ruw = 0) {
    for (let y = Math.floor(cy - ry - 2); y <= cy + ry + 2; y++) for (let x = Math.floor(cx - rx - 2); x <= cx + rx + 2; x++) {
      const a = (x - cx) / rx, b = (y - cy) / ry, hoek = Math.atan2(b, a);
      const rand = 1 + ruw * (D.noise(hoek * 3 + 20, seed, seed) - .5);
      const r = Math.hypot(a, b) / rand; if (r > 1) continue;
      const z = Math.sqrt(1 - r * r), l = (-a * .5 - b * .68 + z * .52);
      const korrel = ruw ? (D.hash(x >> 1, y >> 1, seed) - .5) * .34 : 0;
      const t = Math.max(0, Math.min(tinten.length - 1, Math.floor((l + korrel + .62) / 1.55 * tinten.length)));
      this.set(x, y, tinten[t]);
    } return this;
  }
  rand(sterk = .34) {
    const o = this.d.slice(), w = this.w, h = this.h;
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const i = (y * w + x) * 4; if (o[i + 3]) continue;
      for (const [a, b] of [[0, -1], [-1, 0], [1, 0], [0, 1]]) {
        const X = x + a, Y = y + b; if (X < 0 || Y < 0 || X >= w || Y >= h) continue; const j = (Y * w + X) * 4;
        if (o[j + 3]) { this.d[i] = o[j] * sterk + 10; this.d[i + 1] = o[j + 1] * sterk + 6; this.d[i + 2] = o[j + 2] * sterk + 26; this.d[i + 3] = 255; break; }
      }
    } return this;
  }
  klaar() { const c = D.mk(this.w, this.h); c.getContext('2d').putImageData(new ImageData(this.d, this.w, this.h), 0, 0); return c; }
};
const memo = {}; function kleur(h) { return memo[h] || (memo[h] = D.rgb(h)); } D.kleur = kleur;
