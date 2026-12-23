// De acht grepen. Elke greep: vorm(m) geeft een afstandsveld f(x, y, z) voor stootplaat, handvat en knop samen.
// De bus waar de koker in valt, de naam, de wanddikte en de 45 graden regelt index.js voor alle grepen tegelijk.
// m.s maatfactor hand, m.a en m.b halve breedte en diepte handvat, m.H lengte voor de hand, m.G onderkant stootplaat,
// m.top bovenkant, m.kx en m.ky halve koker met wand, m.kr(x, y) afstand tot de buitenkant van de bus, m.vrij(z, x, y) 0 op het naamveld, 1 ernaast.
import { hyp, V2, klem, zacht, smelt, rond, bol, eivorm, blok, staaf, ovaal, hartvlak } from './basis.js';

const frac = (x) => x - Math.floor(x), driehoek = (x) => Math.abs(2 * frac(x) - 1); // 0..1..0
const hartmaat = (m) => Math.max(60 * m.s, (m.kx + 18 * m.s) / 0.6), botknop = (m) => Math.max(19 * m.s, m.ky * 0.9);
const tussen = (z, a, b) => Math.max(a - z, z - b);

export const GREPEN = {
  ridder: {
    naam: 'Ridder', en: 'Knight', kleur: [150, 160, 176], stand: 'omgekeerd', plaat: (m) => 11 * m.s, onder: 38, n: 5,
    vorm(m) {
      const { s, a, b, G, H, top } = m, W = Math.max(50 * s, m.kx + 31 * s), R = 19 * s;
      return (x, y, z) => {
        const u = klem(Math.abs(x) / W), h = 9 * s + 11 * s * u ** 3, dik = 6.5 * s + 2.5 * s * u * u;
        // achtkantig handvat met leren banden naast de naam
        const kant = Math.max(ovaal(x, y, a, b, 8), (Math.abs(x) + Math.abs(y) - (a + b) * 0.76) / V2);
        let d = rond(kant - 0.9 * m.vrij(z, x) * (1 - Math.abs(driehoek(z / (7 * s)) - 0.5) * 2), tussen(z, -4, top), 1);
        d = Math.min(d, rond(kant - 2.2 * s, Math.min(tussen(z, 0, 4.5 * s), tussen(z, H - 4.5 * s, H)), 1.6));
        // dwarsstang, breder naar de punten
        d = smelt(d, rond(rond(Math.abs(x) - W, top - h - z, 3) * 0.8, rond(Math.abs(y) - dik, z - top, 2), 2.5), 3);
        // ronde schijf met kruis
        const q = hyp(x, z + 17 * s), kruis = Math.max(q - 12.5 * s, Math.min(Math.abs(x), Math.abs(z + 17 * s)) - 1.6 * s - 0.16 * q);
        const diep = 8.5 * s + Math.min(1.4, Math.max(0, 1.4 - Math.max(kruis, 0))) + Math.min(1.4, Math.max(0, q - 14.5 * s));
        return Math.min(d, rond(q - R, (Math.abs(y) - diep) * 0.75, 2));
      };
    },
  },
  katana: {
    naam: 'Katana', en: 'Katana', kleur: [184, 44, 52], stand: 'omgekeerd', plaat: () => 7, onder: 9, lang: 28, n: 2.7,
    vorm(m) {
      const { s, a, b, G, H, top } = m, R = Math.max(33 * s, Math.max(m.kx, m.ky) + 14 * s), P = 19 * s;
      return (x, y, z) => {
        const h = Math.atan2(y, x), r = hyp(x, y), kern = Math.min(ovaal(x, y, a, b, 2.7), m.bus(x, y, z) - 1.2);
        // gekruiste band: ruiten blijven open
        const w = (h / (2 * Math.PI)) * 4, band = Math.max(driehoek(z / P + w / 2), driehoek(z / P - w / 2));
        let d = rond(kern + 1.5 * m.vrij(z, x) * (1 - zacht(0.42, 0.66, band)) * zacht(0, 1, Math.abs(z - m.naamMidden) - m.naamHalf - 4), tussen(z, -3, top), 0.8);
        d = Math.min(d, rond(kern - 1.3, tussen(z, -9 * s, 0.5), 3 * s), rond(kern - 1, Math.min(tussen(z, G - 5 * s, top), Math.max(tussen(Math.abs(z - m.naamMidden), m.naamHalf + 2.5, m.naamHalf + 5.5), z - H)), 1.2));
        // schijf met vier inhammen en vier open boogjes
        const rr = R * (1 + 0.035 * Math.cos(4 * h)), plaat = rond(r - rr, tussen(z, G, top), 2);
        const gat = Math.max(4.5 - Math.min(m.kr(x, y), kern) , r - rr + 5.5, (2.6 - Math.min(Math.abs(x), Math.abs(y))));
        return Math.min(d, rond(plaat, -gat, 1));
      };
    },
  },
  piraat: {
    naam: 'Piraat', en: 'Pirate', kleur: [214, 160, 52], stand: 'omgekeerd', plaat: () => 9, onder: 37, n: 3.2,
    vorm(m) {
      const { s, a, b, G, H, top } = m, X = Math.max(a + 27 * s + 3, m.kx + 9 * s), W = X + 2 * s, D = Math.max(20 * s, m.ky + 8 * s), Z = -5 * s;
      const knik = Math.max(Z + 20, Z + (X - a + 3) * 1.12);
      return (x, y, z) => {
        const k = ovaal(x, y, a, b, 3.2);
        let d = rond(k + 1.1 * m.vrij(z, x) * (1 - zacht(0.1, 0.45, driehoek(z / (8 * s) + Math.atan2(y, x) / (2 * Math.PI)))), tussen(z, -4, top), 1);
        // schelp: van boven plat, onderaan bol
        const kom = eivorm(x, y, z - top, W, D, 15 * s);
        const nerf = 0.8 * Math.cos(9 * Math.atan2(y / D, x / W)) * zacht(0.45, 0.8, hyp(x / W, y / D));
        d = smelt(d, rond(kom + nerf * 0.6, z - top, 2), 4 * s);
        // beugel voor de knokkels
        d = Math.min(d, staaf(x, y, z, X - 3 * s, top - 3, X, knik, 4 * s, 4 * s, 1.8), staaf(x, y, z, X, knik, a - 4, Z, 4 * s, 4 * s, 1.8));
        d = Math.min(d, staaf(x, y, z, -W + 8 * s, top - 7 * s, -W - 5 * s, top - 9 * s, 5 * s), bol(x + W + 6 * s, y, z - top + 9 * s, 7.5 * s));
        // doodskop als knop
        const o = z + 17 * s, ax = Math.abs(x);
        let kop = smelt(eivorm(x, y, o, 16.5 * s, 15.5 * s, 15 * s), blok(x, y + 1.5 * s, o + 13 * s, 9.5 * s, 10 * s, 7 * s, 3 * s), 4 * s);
        kop = rond(kop, -eivorm(ax - 6.6 * s, y + 14.5 * s, o + 1.5 * s, 4.7 * s, 5 * s, 5.2 * s), 0.8);
        kop = rond(kop, -Math.max(Math.abs(y + 14 * s) - 4 * s, (ax * 1.7 + (o + 6.5 * s)) / 2, -(o + 10.5 * s)), 0.6);
        const tand = Math.max(Math.abs(driehoek(x / (5.2 * s)) - 1) * 2.6 * s - 0.75, y + 9.6 * s, o + 14 * s);
        kop = Math.max(kop, -tand, -Math.max(Math.abs(o + 14 * s) - 0.7, y + 9.6 * s, ax - 9 * s));
        return Math.min(d, kop);
      };
    },
  },
  elf: {
    naam: 'Elf', en: 'Elf', kleur: [86, 158, 96], stand: 'rechtop', plaat: () => 9, boven: 32, onder: 24, n: 3,
    vorm(m) {
      const { s, a, b, G, H, top } = m;
      const blad = (x0, z0, graden, L, B, dik) => {
        const c = Math.cos((graden * Math.PI) / 180), q = Math.sin((graden * Math.PI) / 180);
        return (x, y, z) => { // x al gespiegeld
          const u = x - x0, w = z - z0, l = u * q + w * c, r = u * c - w * q + 0.0045 * l * (l - L), t = klem(l / L, 0.001, 0.999);
          const half = B * Math.pow(Math.sin(Math.PI * Math.pow(t, 0.75)), 0.85) + 0.8, bol = 1 - klem(Math.abs(r) / half) ** 2;
          const nerf = Math.min(Math.abs(r), Math.max(0, driehoek(l / (8 * s) - Math.abs(r) / (9 * s)) * 4 * s - 0.2));
          const d2 = Math.max(Math.abs(r) - half, -l, l - L);
          return rond(d2 * 0.75, (Math.abs(y) - 1.9 - dik * bol + 0.9 * (1 - zacht(0.5, 1.5, nerf)) * zacht(0.05, 0.4, bol)) * 0.7, 1.4);
        };
      };
      const x1 = Math.max(a, m.kx) - 6 * s, groot = blad(x1, m.bodem + 1, 40, 58 * s, 10.5 * s, 4 * s), klein = blad(Math.max(a, m.kx) - 3.5 * s, G - 14 * s, 25, 42 * s, 6.5 * s, 3 * s), laag = blad(a - 3, 11 * s, 38, 22 * s, 5 * s, 2.5 * s);
      return (x, y, z) => {
        const ax = Math.abs(x), t = klem(z / H), taille = 1.6 * s * Math.sin(Math.PI * t);
        const k = ovaal(x, y, a, b, 3) + taille;
        let d = rond(k, tussen(z, -8, top), 1);
        // rank rondom
        const h = Math.atan2(y, x) / (2 * Math.PI), rank = Math.abs(driehoek(z / (30 * s) + h) - 1) * 13 * s;
        d = Math.min(d, Math.max(k - 1.8 * (1 - klem(rank / 3.4) ** 2) * m.vrij(z, x * 0.88), tussen(z, 0, H)));
        d = smelt(d, Math.min(groot(ax, y, z), klein(ax, y, z)), 2.5);
        // knop als bloemknop met blaadjes
        const p = 1.5 * Math.abs(Math.cos(2.5 * Math.atan2(y, x) + z / (13 * s)));
        const bud = eivorm(x, y, z + 9 * s, (a + 4.5 * s), (b + 5 * s), 20 * s) - p + 0.6;
        return smelt(d, bud, 3);
      };
    },
  },
  hart: {
    naam: 'Hart', en: 'Heart', kleur: [226, 74, 110], stand: 'rechtop', omsluit: true, plaat: (m) => 1.09 * hartmaat(m) - 0.6 * m.a, onder: 25, n: 3.4,
    vorm(m) {
      const { s, a, b, G, H, top } = m, M = hartmaat(m), punt = top - 1.09 * M, T = Math.max(m.ky + 2, b + 3 * s);
      const kl = 38 * s, groef = (d, br) => 1.5 * klem(1.6 - Math.abs(d + br * 0.42));
      const kussen = (d2, y, dik, br) => rond(d2, (Math.abs(y) + groef(d2, br) - dik * (0.42 + 0.58 * Math.sqrt(klem(1 - (1 - klem(-d2 / br)) ** 2)))) * 0.62, 2);
      return (x, y, z) => {
        const k = ovaal(x, y, a, b, 3.4);
        let d = rond(k, tussen(z, -6, Math.min(top, punt + M * 0.8)), 1);
        d = Math.min(d, rond(k - 1.8, tussen(z, 1, 5 * s), 1.6));
        d = smelt(d, kussen(hartvlak(x, z - punt, M) - 0.5, y, T, 16 * s), 3);
        // klein hart als knop, punt afgevlakt zodat hij kan staan
        return smelt(d, kussen(hartvlak(x, z + 36 * s, kl) - 1.5, y, b + 2.5 * s, 9 * s), 2);
      };
    },
  },
  bot: {
    // plaat: hoog genoeg dat de bus en de verdikking boven de hand blijven
    naam: 'Bot', en: 'Bone', kleur: [238, 228, 204], stand: 'rechtop', omsluit: true, plaat: (m) => Math.max(2 * botknop(m) - 6 * m.s, m.insteek + Math.max(m.kx - m.a, m.ky - m.b, 0)), boven: 40, onder: 26, n: 2.8,
    vorm(m) {
      const { s, a, b, G, H, top } = m, r1 = botknop(m), x1 = Math.max(18 * s, m.kx), r2 = 16 * s, z1 = top - r1 + 7 * s;
      return (x, y, z) => {
        const ax = Math.abs(x), t = klem(z / H), k = ovaal(x, y, a, b, 2.8) + 1.4 * s * Math.sin(Math.PI * t);
        let d = rond(k, tussen(z, -12 * s, G), 2);
        const c = m.kr(x, y) - 1.5; // zacht kussen tussen de knobbels, zodat de bus niet hoekig zichtbaar is
        d = smelt(d, rond(Math.max(c, (c + top - 26 * s - z) / V2), z - top, 3), 14 * s);
        const knob = eivorm(ax - x1, y, z - z1, r1, Math.max(r1 * 0.95, m.ky + 1.5), r1);
        d = smelt(d, rond(knob, Math.min(z - top, m.kx - 0.5 - ax), 1), 13 * s); // boven de bus blijft de koker vrij
        return smelt(d, eivorm(ax - 14 * s, y, z + 13 * s, r2, r2 * 0.95, r2), 8 * s);
      };
    },
  },
  kristal: {
    naam: 'Kristal', en: 'Crystal', kleur: [104, 176, 226], stand: 'rechtop', plaat: () => 8, boven: 27, onder: 24, n: 0,
    vorm(m) {
      const { s, a, b, G, H, top } = m;
      // scherf: zeskant met geslepen punt; staat scheef naar buiten
      const scherf = (rx, ry, z0, hoek, om, r, L) => {
        const c = Math.cos((hoek * Math.PI) / 180), q = Math.sin((hoek * Math.PI) / 180), co = Math.cos(om), so = Math.sin(om);
        return (x, y, z) => {
          const X = x - rx, Y = y - ry, Zz = z - z0, uit = X * co + Y * so, v = -X * so + Y * co, l = uit * q + Zz * c, u = uit * c - Zz * q;
          const p = u * 0.5, w = v * 0.8660254, zij = Math.max(Math.abs(u), Math.abs(p + w), Math.abs(p - w));
          return Math.max(zij - r - 0.05 * Math.max(0, l), (zij * 1.35 + l - L) / 1.68, (zij - l - 1) / V2);
        };
      };
      const sch = [], e = (h) => [Math.cos(h) * (m.kx - 6 * s), Math.sin(h) * (m.ky - 6 * s)];
      const zet = (gr, hoek, r, L, dz = 0) => { const h = (gr * Math.PI) / 180, [x, y] = e(h); const t = (hoek * Math.PI) / 180, in_ = 8 * s; // begint een stuk binnen de bus
        sch.push(scherf(x - Math.cos(h) * Math.sin(t) * in_, y - Math.sin(h) * Math.sin(t) * in_, m.bodem + 8 * s + dz - Math.cos(t) * in_, hoek, h, r * s, (L - 5) * s + in_)); };
      zet(0, 40, 8.5, 62); zet(180, 40, 8.5, 56); zet(14, 20, 6.5, 48); zet(194, 21, 6.5, 53);
      zet(48, 30, 6, 38); zet(132, 28, 6.5, 44); zet(228, 30, 6.5, 40); zet(312, 27, 6, 46); zet(90, 24, 6, 34); zet(270, 24, 6, 32);
      const zes = (x, y, A, B) => Math.max(Math.abs(y) - B, (Math.abs(x) * B * 0.95 + Math.abs(y) * A * 0.62 - A * B * 0.95) / hyp(B * 0.95, A * 0.62), Math.abs(x) - A * 0.97);
      return (x, y, z) => {
        // handvat met geslepen vlakken: elke ring draait de knik om
        const kn = m.vrij(z, x) * 1.7 * driehoek(z / (17 * s));
        let d = Math.max(zes(x, y, a + 1.5, b) + kn * 0.8, tussen(z, -6, G));
        if (z > G - 45 * s) for (const f of sch) d = Math.min(d, f(x, y, z)); else d = Math.min(d, Math.max(G - 36 * s - z, 2));
        d = Math.min(d, Math.max(m.kr(x, y) - 2, tussen(z, G - 20 * s, top), (m.kr(x, y) - 2 + (G - 6 * s - z)) / V2));
        // knop als geslepen steen: smalle tafel onder, brede gordel, schuin dak
        const u = zes(x, y, a + 1.5, b), hoog = z + 24 * s;
        return Math.min(d, Math.max(u - 7.5 * s, (u + 2 * s - hoog) / V2, (u - 7.5 * s + (hoog - 15 * s) * 0.85) / 1.31, tussen(z, -24 * s, 2)));
      };
    },
  },
  raket: {
    naam: 'Raket', en: 'Rocket', kleur: [240, 126, 52], stand: 'omgekeerd', plaat: (m) => 26 * m.s, onder: 44, n: 2.5,
    vorm(m) {
      const { s, a, b, G, H, top } = m, X = Math.max(m.kx + 17 * s, a + 24 * s), Y = Math.max(m.ky + 9 * s, b + 15 * s), C = 42 * s;
      return (x, y, z) => {
        // romp met spitse neus: de neus is de knop
        const t = klem(-z / C), sch = Math.sqrt(Math.max(0.0004, 1 - t ** 1.75)), nu = ovaal(x / sch, y / sch, a, b, 2.5) * sch;
        let d = rond(z < 0 ? nu * 0.72 : nu, tussen(z, -C, top), 1.2);
        d = Math.min(d, rond(nu - 1.2, tussen(z, -3 * s, 0), 1)); // rand onder de neus
        d = Math.min(d, rond(nu - 1.4, tussen(z, H - 5 * s, H), 1));
        // straalpijp
        d = Math.min(d, rond(Math.min(ovaal(x, y, a, b, 2.5), m.kr(x, y)) - 1 - 5 * s * klem((z - top + 14 * s) / (14 * s)), tussen(z, top - 14 * s, top), 1));
        // vier vinnen, naar achteren gepijld
        const vin = (r, dik, uit, z0) => {
          const rand = Math.max((z0 - z + (r - a) * 1.2 - 5 * s * Math.sin(Math.PI * klem((r - a) / (uit - a)))) / 1.6, r - uit, z - top);
          return rond(rand, Math.abs(dik) - 2.6 * s, 1.6);
        };
        d = Math.min(d, vin(Math.abs(x), y, X, H - 14 * s), vin(Math.abs(y), x, Y, H + 5 * s));
        // patrijspoort op de neus
        const q = hyp(x, z + 11 * s), ring = Math.abs(q - 7.6 * s) - 1.8 * s, voor = b * Math.sqrt(1 - klem(11 * s / C) ** 1.75);
        d = Math.max(d, -Math.max(q - 7 * s, y + voor - 1.4));
        return Math.min(d, rond(ring, Math.max(-y - voor - 1.6, y), 0.8));
      };
    },
  },
};
