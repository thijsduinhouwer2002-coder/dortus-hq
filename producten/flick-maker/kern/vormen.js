// Eigen vormen, zonder vaste maat. ontwerp.js kiest de kleinste maat waarin alle schalen passen.
const R = Math.PI / 180;

function boog(cx, cy, r, van, tot, stap = 5) {
  const n = Math.max(2, Math.ceil(Math.abs(tot - van) / stap)), uit = [];
  for (let i = 0; i <= n; i++) {
    const a = (van + ((tot - van) * i) / n) * R;
    uit.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]);
  }
  return uit;
}

function ster(punten, binnen, start = 90) {
  const uit = [];
  for (let i = 0; i < punten * 2; i++) {
    const r = i % 2 ? binnen : 1, a = (start + (180 * i) / punten) * R;
    uit.push([r * Math.cos(a), r * Math.sin(a)]);
  }
  return uit;
}

/** Buitenrand van overlappende cirkels [x, y, r]. */
function cirkels(c) {
  const vol = 2 * Math.PI, bogen = [];
  c.forEach(([x, y, r], i) => {
    const hoeken = [];
    c.forEach(([u, v, s], j) => {
      if (i === j) return;
      const d = Math.hypot(u - x, v - y);
      if (d >= r + s || d <= Math.abs(r - s)) return;
      const m = Math.atan2(v - y, u - x), w = Math.acos((d * d + r * r - s * s) / (2 * d * r));
      hoeken.push((m - w + 2 * vol) % vol, (m + w + 2 * vol) % vol);
    });
    hoeken.sort((a, b) => a - b);
    hoeken.forEach((a, k) => {
      const b = k + 1 < hoeken.length ? hoeken[k + 1] : hoeken[0] + vol, h = (a + b) / 2;
      const mx = x + r * Math.cos(h), my = y + r * Math.sin(h);
      if (b - a < 1e-9 || c.some(([u, v, s], j) => j !== i && Math.hypot(mx - u, my - v) < s - 1e-9)) return;
      bogen.push(boog(x, y, r, a / R, b / R, 7));
    });
  });
  // aan elkaar rijgen, begin bij het meest rechtse punt: dat ligt altijd op de buitenrand
  let nu = bogen.reduce((a, b) => (Math.max(...b.map((p) => p[0])) > Math.max(...a.map((p) => p[0])) ? b : a));
  const eerste = nu, uit = [];
  do {
    uit.push(...nu.slice(0, -1));
    const e = nu[nu.length - 1];
    nu = bogen.reduce((a, b) => (Math.hypot(b[0][0] - e[0], b[0][1] - e[1]) < Math.hypot(a[0][0] - e[0], a[0][1] - e[1]) ? b : a));
  } while (nu !== eerste && uit.length < 5000);
  return uit;
}

/** Vloeiende gesloten lijn door getekende punten. */
export function vloeiend(p, stappen = 8) {
  const n = p.length, uit = [];
  for (let i = 0; i < n; i++) {
    const [a, b, c, d] = [p[(i + n - 1) % n], p[i], p[(i + 1) % n], p[(i + 2) % n]];
    for (let s = 0; s < stappen; s++) {
      const t = s / stappen, t2 = t * t, t3 = t2 * t;
      uit.push([0, 1].map((k) => 0.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t2 + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t3)));
    }
  }
  return uit;
}

function hart() {
  // twee ronde lobben, rechte zijden die de lobben raken, punt onderaan
  const cx = 0.48, r = 0.56, py = -1.12;
  const d = Math.hypot(cx, -py), raak = Math.atan2(py, -cx) + Math.acos(r / d); // raakpunt vanuit de punt
  const a0 = raak / R, bovenaan = 180 - Math.acos(cx / r) / R;
  const rechts = boog(cx, 0, r, a0, bovenaan);
  const links = rechts.slice(0, -1).reverse().map(([x, y]) => [-x, y]);
  return [[0, py], ...rechts, ...links];
}

function maan() {
  const h = 62; // halve openingshoek van de punten
  const R1 = 1, tx = R1 * Math.cos(h * R), ty = R1 * Math.sin(h * R);
  const cx = 0.82, r2 = Math.hypot(tx - cx, ty), b = Math.atan2(ty, tx - cx) / R;
  const buiten = boog(0, 0, R1, h, 360 - h, 4);
  const binnen = boog(cx, 0, r2, 360 - b, b, 4);
  return [...buiten, ...binnen.slice(1, -1)];
}

export const VORMEN = {
  kling: () => [[1, 0], [0.56, 0.5], [-0.56, 0.5], [-1, 0], [-0.56, -0.5], [0.56, -0.5]],
  hart,
  ster: () => ster(5, 0.52),
  rond: () => boog(0, 0, 1, 0, 355),
  zeshoek: () => ster(3, 1),
  poot: () => cirkels([[0, -0.2, 0.62], [-0.36, -0.55, 0.46], [0.36, -0.55, 0.46], [-0.84, 0.22, 0.4], [-0.38, 0.66, 0.42], [0.38, 0.66, 0.42], [0.84, 0.22, 0.4]]),
  bliksem: () => [[0.15, 1.2], [-0.75, -0.15], [-0.2, -0.15], [-0.45, -1.2], [0.75, 0.25], [0.2, 0.25], [0.7, 1.2]],
  boom: () => [[0, 1.3], [-0.62, 0.42], [-0.4, 0.42], [-0.95, -0.55], [-0.3, -0.55], [-0.3, -0.95], [0.3, -0.95], [0.3, -0.55], [0.95, -0.55], [0.4, 0.42], [0.62, 0.42]],
  klaver: () => cirkels([[0.5, 0.5, 0.52], [-0.5, 0.5, 0.52], [-0.5, -0.5, 0.52], [0.5, -0.5, 0.52], [0, 0, 0.35]]),
  maan,
};
