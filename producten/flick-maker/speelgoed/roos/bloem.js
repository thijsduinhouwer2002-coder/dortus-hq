// De bloem: rijen blaadjes als dunne schalen om een gedraaid hart. Alles als afstandsveld, negatief is binnen.
import { hyp, klem, zacht, smelt } from '../../greep/basis.js';
import { bemonster, zelfDragend, snijd, bed, naarNet, dunUit, grootste } from '../../greep/net.js';

export const BLOEM = { hoog: 43, voet: 8.6, dik: 2.2, ruim: 0.2 };

// straal op het breedst, hoogte van de rand, halve hoek van een blad, hoeveel de rand omkrult, hoeveel blaadjes, begin
const RIJEN = [
  { straal: 9.5, hoog: 41, half: 1.25, krul: 1.2, tal: 3, van: 0.4 },
  { straal: 14, hoog: 39, half: 1.0, krul: 2.6, tal: 4, van: 1.1 },
  { straal: 19, hoog: 35, half: 0.86, krul: 4.4, tal: 5, van: 0.2 },
  { straal: 24.5, hoog: 29, half: 0.8, krul: 5.8, tal: 5, van: 0.85 },
];
const BLAADJES = RIJEN.flatMap((r, rij) => Array.from({ length: r.tal }, (_, i) => ({ ...r, rij, midden: r.van + (i * 2 * Math.PI) / r.tal, hoog: r.hoog + (i % 2) * 1.2 })));

/** Een blad: een kom die onderaan bij de steel begint, bol wordt en bovenaan naar buiten krult. */
function blad(b, r, hoek, z) {
  let f = hoek - b.midden;
  f -= 2 * Math.PI * Math.round(f / (2 * Math.PI));
  const u = klem(z / b.hoog), zij = f / b.half;
  // de ene kant ligt over de buur, de andere eronder
  const straal = 5 + (b.straal - 5) * Math.pow(Math.sin((u * Math.PI) / 2), 0.8) + b.krul * u ** 7 * (1 - 0.35 * zij * zij) + 2 * zij;
  // waar het blad schuin naar buiten loopt, telt de afstand opzij minder: zo blijft het overal even dik
  const helt = ((b.straal - 5) * 0.8 * Math.cos((u * Math.PI) / 2) * 1.6 + 7 * b.krul * u ** 6) / b.hoog;
  const schuin = u < 0.02 ? 0.4 : Math.min(0.82, 1 / Math.hypot(1, helt, (2 / b.half) / Math.max(r, 3)));
  const vlak = Math.abs(r - straal) * schuin - BLOEM.dik / 2;
  // bovenrand: rond, met een klein kneepje in het midden zoals bij een echt blad
  const top = b.hoog * (1 - 0.2 * Math.abs(zij) ** 3) - 1.1 * Math.exp(-((zij / 0.18) ** 2));
  const rand = Math.max((z - top) * 0.8, (Math.abs(f) - b.half) * Math.max(r, 3));
  return smeltMax(vlak, rand, 1.2);
}
const smeltMax = (a, b, k) => -smelt(-a, -b, k);

/** Het hart: een opgerold blad in een knop. De knop is rondom dicht, zo eindigt de rol nergens in een flinter. */
function hart(x, y, r, hoek, z) {
  const spoed = 4, s = r - 0.4 - (spoed * (hoek + Math.PI)) / (2 * Math.PI);
  const rol = Math.abs(s - spoed * Math.round(s / spoed)) - 1;
  const knop = Math.abs(r - 6.3 + 0.5 * zacht(28, 41, z)) - 1;
  return Math.min(smeltMax(Math.max(rol, r - 6), z - 41.2 + 0.3 * r, 0.8), smeltMax(knop, z - 40.8 + 0.6 * Math.cos(hoek), 0.8));
}

export function bloemveld(x, y, z) {
  const r = hyp(x, y), hoek = Math.atan2(y, x);
  // onderin is alles dicht: daar komen de blaadjes samen en zit het gat voor de pen
  let d = Math.max(r - (BLOEM.voet + 1.05 * Math.min(z, 7) + 0.35 * klem(z - 7, 0, 9)), z - 17);
  d = Math.min(d, Math.max(r - 6.2, z - 30), smeltMax(r - 1.7, z - 41, 0.8), hart(x, y, r, hoek, z));
  if (r < 36 && z < 46) for (const b of BLAADJES) d = smelt(d, blad(b, r, hoek, z), 1.4); // rond de kieren af, anders blijven er haardunne spleten
  // vijf groene kelkblaadjes tegen de onderkant
  const k = Math.cos(5 * hoek);
  d = smelt(d, Math.max(r - (BLOEM.voet + 1.35 + 1.08 * z), z - 5 - 5.5 * k, -z), 0.8);
  return Math.max(d, -z);
}

/** Dicht net van een veld, zonder steun te printen. `gat` is een veld dat eruit gaat.
 *  Raken twee wanden elkaar in een punt, of hangt er na het uitdunnen een bobbeltje los, dan eerst anders
 *  uitdunnen en daarna een iets fijner rooster. */
export function vast(veld, doos, cel, gat) {
  let net;
  for (let keer = 0, fijn = cel; keer < 4; keer++, fijn *= 0.94) {
    const r = bemonster(veld, doos, fijn);
    glad(r); bed(r); zelfDragend(r); bed(r);
    if (gat) { snijd(r, (x, y, z) => -gat(x, y, z)); bed(r); }
    const vol = grootste(naarNet(r));
    for (const fout of [0.03, 0.02, 0.012]) {
      net = dunUit({ p: vol.p.slice(), t: vol.t.slice() }, fout * fijn); // dunUit werkt in de lijst zelf
      if (dicht(net) && !zweeft(net)) return hoeken(net);
    }
  }
  return hoeken(net);
}

/** Elke waarde wordt het gemiddelde met zijn buren. Kieren en puntjes kleiner dan een hokje verdwijnen zo. */
function glad({ v, nx, ny, nz, h }) {
  const laag = nx * ny, uit = new Float32Array(v.length);
  for (let i = 0; i < v.length; i++) v[i] = Math.max(-3 * h, Math.min(3 * h, v[i]));
  for (const s of [1, nx, laag]) {
    uit.set(v);
    // laag 1 ligt op het bed: daar niet mengen met wat eronder ligt
    for (let i = 2 * laag; i < v.length - laag; i++) uit[i] = (v[i - s] + 2 * v[i] + v[i + s]) / 4;
    v.set(uit);
  }
}
const hoeken = (net) => net.t.map((q) => net.p[q]);

/** Elke rand hoort precies twee driehoeken te hebben, ook na het afronden in het bestand. */
function dicht({ p, t }) {
  const nr = new Map(), rand = new Set(), veel = p.length;
  const n = p.map((q, i) => { const s = q.map(Math.fround).join(); return nr.get(s) ?? (nr.set(s, i), i); });
  for (let i = 0; i < t.length; i += 3) for (let k = 0; k < 3; k++) {
    const s = n[t[i + k]] * veel + n[t[i + ((k + 1) % 3)]];
    if (rand.has(s)) return false;
    rand.add(s);
  }
  for (const s of rand) if (!rand.has((s % veel) * veel + Math.floor(s / veel))) return false;
  return true;
}

/** Een punt boven het bed zonder lagere buur, met een vlak erboven dat naar beneden kijkt, begint in de lucht. */
function zweeft({ p, t }) {
  const lager = new Uint8Array(p.length);
  for (let i = 0; i < t.length; i += 3) for (let a = i; a < i + 3; a++) for (let b = i; b < i + 3; b++) if (p[t[b]][2] <= p[t[a]][2] - 1e-6) lager[t[a]] = 1;
  for (let i = 0; i < t.length; i += 3) {
    const [a, b, c] = [p[t[i]], p[t[i + 1]], p[t[i + 2]]];
    const u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], w = [c[0] - a[0], c[1] - a[1], c[2] - a[2]];
    const x = u[1] * w[2] - u[2] * w[1], y = u[2] * w[0] - u[0] * w[2], z = u[0] * w[1] - u[1] * w[0];
    if (z < -0.2 * Math.hypot(x, y, z)) for (let k = i; k < i + 3; k++) if (!lager[t[k]] && p[t[k]][2] > 0.03) return true;
  }
  return false;
}

export function maakBloem({ pen, diep, cel }) {
  const R = 36, gat = (x, y, z) => Math.max(hyp(x, y) - pen - BLOEM.ruim - klem(0.5 - z, 0, 0.5), z - diep - 0.6);
  return vast(bloemveld, { x0: -R, x1: R, y0: -R, y1: R, z1: BLOEM.hoog + 2 }, cel, (x, y, z) => {
    // het gat loopt bovenin spits toe, dan is er geen brug nodig
    const r = hyp(x, y), kap = r - pen - BLOEM.ruim + (z - diep - 0.6) * 0.9;
    return z > diep + 0.6 ? Math.max(kap * 0.74, gat(x, y, diep)) : gat(x, y, z);
  });
}
