/**
 * Zachte vormen als afstandsfunctie: negatief binnen, positief buiten, in mm.
 * Alles staat met de brede kant op het bed, zodat er geen steun onder hoeft.
 */
export type V3 = [number, number, number];
export type Vorm = (x: number, y: number, z: number) => number;

export const bol = (c: V3, r: V3): Vorm => (x, y, z) => {
  const a = (x - c[0]) / r[0], b = (y - c[1]) / r[1], d = (z - c[2]) / r[2];
  const k0 = Math.hypot(a, b, d);
  const k1 = Math.hypot(a / r[0], b / r[1], d / r[2]);
  return k1 < 1e-9 ? -Math.min(...r) : (k0 * (k0 - 1)) / k1;
};

/** Staaf met ronde einden die van dikte `ra` naar `rb` loopt. */
export const staaf = (a: V3, b: V3, ra: number, rb = ra): Vorm => {
  const d: V3 = [b[0] - a[0], b[1] - a[1], b[2] - a[2]];
  const len2 = d[0] ** 2 + d[1] ** 2 + d[2] ** 2;
  return (x, y, z) => {
    const px = x - a[0], py = y - a[1], pz = z - a[2];
    const h = Math.min(1, Math.max(0, (px * d[0] + py * d[1] + pz * d[2]) / len2));
    return Math.hypot(px - h * d[0], py - h * d[1], pz - h * d[2]) - (ra + (rb - ra) * h);
  };
};

/** Gebogen staaf langs een boog met een stuurpunt. */
export const boog = (a: V3, stuur: V3, b: V3, ra: number, rb: number, stappen = 8): Vorm => {
  const punt = (t: number): V3 =>
    [0, 1, 2].map((i) => (1 - t) ** 2 * a[i]! + 2 * t * (1 - t) * stuur[i]! + t * t * b[i]!) as V3;
  const delen = Array.from({ length: stappen }, (_, i) => {
    const t = i / stappen, u = (i + 1) / stappen;
    return staaf(punt(t), punt(u), ra + (rb - ra) * t, ra + (rb - ra) * u);
  });
  // Ver weg hoeft de afstand niet precies: dan is de bol om de hele boog genoeg.
  const c = punt(0.5);
  let ver = 0;
  for (let i = 0; i <= stappen; i++) ver = Math.max(ver, Math.hypot(...punt(i / stappen).map((v, k) => v - c[k]!)));
  ver += Math.max(ra, rb);
  return (x, y, z) => {
    const grof = Math.hypot(x - c[0], y - c[1], z - c[2]) - ver;
    if (grof > 6) return grof;
    let best = Infinity;
    for (const deel of delen) best = Math.min(best, deel(x, y, z));
    return best;
  };
};

/** Afstand tot een veelhoek in het platte vlak. */
function veelhoek(punten: [number, number][], x: number, y: number): number {
  let d = Infinity, binnen = false;
  for (let i = 0, j = punten.length - 1; i < punten.length; j = i++) {
    const [ax, ay] = punten[i]!, [bx, by] = punten[j]!;
    const ex = bx - ax, ey = by - ay, wx = x - ax, wy = y - ay;
    const h = Math.min(1, Math.max(0, (wx * ex + wy * ey) / (ex * ex + ey * ey)));
    d = Math.min(d, Math.hypot(wx - h * ex, wy - h * ey));
    if (ay > y !== by > y && x < ((bx - ax) * (y - ay)) / (by - ay) + ax) binnen = !binnen;
  }
  return binnen ? -d : d;
}

/** Plat vel op het bed (x, y), van z = 0 tot `dik`. */
export const vel = (punten: [number, number][], dik: number): Vorm => (x, y, z) =>
  Math.max(veelhoek(punten, x, y), z - dik);

/** Rechtopstaand vel in het vlak van de ruggengraat (x, z), `half` dik naar elke kant. */
export const kiel = (punten: [number, number][], half: number): Vorm => (x, y, z) =>
  Math.max(veelhoek(punten, x, z), Math.abs(y) - half);

/** Ronde stompe paal met een afgeronde bovenrand. */
export const paal = (cx: number, r: number, hoog: number, rond: number): Vorm => (x, y, z) => {
  const a = Math.hypot(x - cx, y) - (r - rond), b = z - (hoog - rond);
  return Math.min(0, Math.max(a, b)) + Math.hypot(Math.max(a, 0), Math.max(b, 0)) - rond;
};

/** Vloeiend samenvoegen: `k` is hoe breed de overgang is. */
export const samen = (k: number, ...vormen: Vorm[]): Vorm => (x, y, z) => {
  let d = Infinity;
  for (const vorm of vormen) {
    const e = vorm(x, y, z);
    if (d === Infinity) { d = e; continue; }
    const h = Math.max(k - Math.abs(d - e), 0) / k;
    d = Math.min(d, e) - (h * h * k) / 4;
  }
  return d;
};

/** Vloeiend uithollen. */
export const uit = (k: number, vorm: Vorm, ...gaten: Vorm[]): Vorm => (x, y, z) => {
  let d = vorm(x, y, z);
  for (const gat of gaten) {
    const e = -gat(x, y, z);
    const h = Math.max(k - Math.abs(d - e), 0) / k;
    d = Math.max(d, e) + (h * h * k) / 4;
  }
  return d;
};

/** Links en rechts gelijk: beschrijf alleen de kant met y >= 0. */
export const spiegel = (vorm: Vorm): Vorm => (x, y, z) => vorm(x, Math.abs(y), z);
