// Een raket met je naam erop. De raket is het handvat, de vlam schiet er van onderen uit op gedraaide buizen.
// Dicht zit de vlam helemaal in de staart. De raket print staand op zijn staart, de vlam op zijn platte kant.
import { hyp, klem, zacht, smelt, rond, lijnveld } from '../../greep/basis.js';
import { snede } from '../../greep/toets.js';
import { naarSTL, leesSTL } from '../../kern/index.js';
import { spiraal } from '../../kern/spiraal.js';
import { naamStreken, afstandTotStreken } from '../../kern/letters.js';
import { vast } from '../roos/bloem.js';

export { plaats } from '../toverstaf/index.js';

// `draai` is in graden per buis, `vlam` de hoogte van de vlam, `vin` hoe ver de vinnen uitsteken, `buik` hoeveel dikker de romp in het midden is
export const HAND = {
  volwassen: { schalen: 4, lengte: 360, maat: 30, wand: 1.6, draai: 120, vlam: 31, vin: 20, buik: 0.5 },
  kind: { schalen: 3, lengte: 270, maat: 24, wand: 1.6, draai: 140, vlam: 29, vin: 18, buik: 0.4 },
};
const PAS = 0.25;                 // ruimte per kant om alles wat je lijmt; vlam op pen en pen op punt iets krapper
const NAAD = 0.05, ZAK = 12;      // de bovenste 12 mm van het gat heeft de vorm van de buis, dan draait hij niet los
const RUST = 0.8;                 // ruimte tussen vlam en buizen als hij dicht is
const DIEP = 1.5;                 // zo diep ligt de punt van de vlam dan in de staart
const PEN = { vlam: 11, punt: 7, ruim: 0.2 }; // steekt 11 mm in de vlam en valt 7 mm over de punt van de binnenste buis
const NEUS = 40, TOP = 5, VIN = 50; // hoogte van de neus, straal van zijn ronde top, hoogte van de vinnen
const VOET = 2.2;                 // de staart is onderaan breder, dan staat de raket stevig op het bed
const LETTER = 1.2, RAAM = 5.5;   // hoogte van de letters, straal van het ronde raam

export class NaamTeLang extends Error {}

/** De naam staat in de lengte op de romp, tussen twee vinnen door. */
function naamPlan(naam, lang, straal) {
  if (!naam?.trim()) return null;
  const s = naamStreken(naam.trim());
  for (let h = Math.min(14, straal); h >= 6.5; h -= 0.25) {
    const k = h / 10, half = Math.max(0.85, 0.1 * h);
    if (s.breedte * k + 2 * (half + LETTER) <= lang && (s.boven - s.onder) * k <= 1.15 * straal) return { ...s, k, half, h };
  }
  throw new NaamTeLang(`De naam "${naam}" is te lang voor deze raket.`);
}

/** Een vlam van vijf tongen om een hogere kern. Ze draaien mee en leunen naar binnen, alle punten zijn rond. Hij staat op z = 0. */
function vlamveld(breed, hoog) {
  const tip = 2.5, dik = 0.9 * breed;
  const tongen = [24, 17.5, 22, 15.5, 20].map((top, i) => {
    const a = (i * 2 * Math.PI) / 5, hoogte = [2, 9, (top * hoog) / 31], uit = [0.58, 0.64, 0.5], dikte = [4.4, 4.2, 2.1];
    return hoogte.map((z, k) => [uit[k] * breed * Math.cos(a + 0.045 * z), uit[k] * breed * Math.sin(a + 0.045 * z), z, dikte[k]]);
  });
  const kegel = (x, y, z, [a, b, c, r], [a2, b2, c2, r2]) => {
    const u = a2 - a, v = b2 - b, w = c2 - c, s = klem(((x - a) * u + (y - b) * v + (z - c) * w) / (u * u + v * v + w * w));
    return hyp(x - a - s * u, y - b - s * v, z - c - s * w) - r - (r2 - r) * s;
  };
  const onder = [0, 0, 4, dik], punt = [0, 0, hoog - tip, tip];
  return (x, y, z) => {
    let d = kegel(x, y, z, onder, punt);
    for (const [p, q, t] of tongen) d = smelt(d, Math.min(kegel(x, y, z, p, q), kegel(x, y, z, q, t)), 2.5);
    return Math.max(d * 0.9, hyp(x, y) - breed, -z);
  };
}

export function maakRaket({ naam = '', hand = 'volwassen', speling = 0.4, cel = 0.5 } = {}) {
  const maat = HAND[hand];
  if (!maat) throw new Error('Kies hand kind of volwassen.');
  const steel = spiraal({ vorm: 'zeshoek', lengte: maat.lengte, schalen: maat.schalen, maat: maat.maat, naam: '', speling, draai: maat.draai, dop: false });
  const { spoed, as } = steel.spiraal, L = steel.maten.schaalLengte, buis = steel.aansluiting.straal;

  // ---- raket: z = 0 is de staart, daar gaan de buizen in ----
  const mond = maat.vlam + RUST + DIEP, eind = mond + L + NAAD;   // de buizen liggen tussen deze hoogtes
  const straal = buis + PAS + maat.wand, schouder = eind - 4, top = schouder + NEUS;
  const raam = schouder - 13, vak = [10, raam - RAAM - 5];
  const plan = naamPlan(naam, vak[1] - vak[0], straal);
  const omtrek = lijnveld(steel.aansluiting.omtrek.map(([x, y]) => [x - as[0], y - as[1]]));
  const buiten = (z) => straal + maat.buik * Math.sin(Math.PI * klem(z / schouder)) + VOET * (1 - zacht(3, 13, z)) - 0.6 * (1 - klem(z / 0.8)) + klem(2 - Math.abs(z - schouder + 2.5), 0, 0.8); // met een bredere voet en een richel onder de neus
  // het liefst boven de vinnen, een lange naam loopt ertussen door
  const hart = plan ? Math.min((VIN - 10 + vak[1]) / 2, vak[1] - (plan.breedte * plan.k) / 2 - plan.half - LETTER) : 0;
  // de neus loopt gebogen toe naar een bolletje met straal TOP
  const boog = Array.from({ length: 41 }, (_, i) => [(straal - TOP) * (1 - (i / 40) ** 1.9), ((NEUS - TOP) * i) / 40]);
  const neus = lijnveld([[-boog[0][0], -20], [boog[0][0], -20], ...boog, ...boog.slice(0, -1).reverse().map(([x, y]) => [-x, y])]);
  const midden = plan ? (plan.boven + plan.onder) / 2 : 0;
  /** Afstand op de romp tot de rand van een letter of het raam, met een schuin randje zodat het zonder steun kan. */
  const opdruk = (x, y, z) => {
    const u = Math.atan2(x, -y) * straal;
    let d = Math.abs(hyp(u, z - raam) - RAAM) - 1;
    if (plan) d = Math.min(d, afstandTotStreken(plan.streken, (z - hart) / plan.k + plan.breedte / 2, -u / plan.k + midden) * plan.k - plan.half);
    return klem(LETTER - d, 0, LETTER);
  };
  const vinrand = (z) => straal + maat.vin * (1 - klem((z - 7) / (VIN - 7)) ** 0.8) - 1.5;
  const raketveld = (x, y, z) => {
    const r = hyp(x, y);
    let d = z > schouder ? neus(r, z - schouder) - TOP : (r - buiten(klem(z, 0, schouder))) * 0.9;
    if (y < 2 && z < schouder && d < 4 && d > -3) d -= opdruk(x, y, z);
    if (z < VIN + 4) {
      // drie vinnen: een achter en twee schuin voor, met de naam ertussen
      const q = Math.sqrt(0.75) * Math.abs(x) - 0.5 * y, achter = y > q;
      const uit = achter ? y : q, opzij = achter ? Math.abs(x) : Math.abs(0.5 * Math.abs(x) + Math.sqrt(0.75) * y);
      d = smelt(d, rond(opzij - 1.9, Math.max((uit - vinrand(z)) * 0.8, z - VIN), 1.6), 3);
    }
    return d;
  };
  const gat = (x, y, z) => {
    const r = hyp(x, y) - buis - PAS, ruim = r - 0.6 * (1 - zacht(0, 1.5, z));
    if (z < eind - ZAK - 5) return ruim;
    // van rond naar de vorm van de buis, en aan het eind naar een punt: allebei steiler dan 45 graden
    const h = -spoed * (eind - Math.min(z, eind)), c = Math.cos(h), s = Math.sin(h); // -y, want de buizen staan hier op hun kop
    const zak = omtrek(x * c + y * s, x * s - y * c) - PAS;
    return Math.max(ruim, zak - Math.max(0, eind - ZAK - z) * 0.9 + Math.max(0, z - eind) * 0.9);
  };
  const R = straal + maat.vin + 2;
  const raket = vast(raketveld, { x0: -R, x1: R, y0: -R, y1: R, z1: top + 1 }, cel, gat);
  /** Negatief op de letters, het raam en de neus. Zo kan het scherm ze een eigen kleur geven. */
  const opLetter = ([x, y, z]) => Math.min(schouder - 2.5 - z, y < 0 && z > 5 && z < schouder && opdruk(x, y, z) > 0 ? buiten(z) + 0.4 * LETTER - hyp(x, y) : 1);

  // ---- pen, op zijn kop geprint: z = 0 zit in de vlam ----
  const kern = leesSTL(naarSTL([steel.delen[maat.schalen - 1]]))[0];
  const rand = (z) => snede(kern, z).flatMap((q) => q.l.map(([x, y]) => hyp(x - as[0], y - as[1])));
  // De pen past binnen de ronde kern van de buis eronder, in elke draaistand: dan loopt hij nergens aan.
  const dun = Math.max(...rand(L - 42)) * Math.cos(Math.PI / 6) - 0.3;
  const punt = Array.from({ length: PEN.punt + 1 }, (_, i) => Math.max(...rand(L - Math.max(i, 0.05))));
  const puntOp = (diep) => { const q = klem(diep, 0, PEN.punt - 0.001), i = Math.floor(q); return punt[i] + (punt[i + 1] - punt[i]) * (q - i); };
  const dicht = PEN.vlam + RUST, lang = dicht + PEN.punt; // op hoogte `dicht` ligt de punt van de buis
  const penveld = (x, y, z) => Math.max(hyp(x, y) - dun + 0.5 * klem(1 - z), z - lang);
  const pengat = (x, y, z) => Math.max((hyp(x, y) - PEN.ruim - 0.1 - puntOp(z - dicht)) * 0.9, dicht - 0.3 - z);
  const P = dun + 2, pen = vast(penveld, { x0: -P, x1: P, y0: -P, y1: P, z1: lang }, Math.min(cel, 0.4), pengat);

  // ---- vlam ----
  const V = buis + 2, breed = buis + PAS - 1;
  const vlam = vast(vlamveld(breed, maat.vlam), { x0: -V, x1: V, y0: -V, y1: V, z1: maat.vlam + 1 }, cel, (x, y, z) =>
    // het gat loopt bovenin spits toe, dan is er geen brug nodig
    (hyp(x, y) - dun - PEN.ruim - 0.4 * klem(0.6 - z, 0, 0.6) + Math.max(0, z - PEN.vlam - 0.4) * 0.95) * 0.74);

  // `stand`: van printstand naar zijn plek, 3 rijen van 4. Alles staat om de as van de buizen (0, 0); de buizen beginnen op z = 0.
  // De neus wijst dan omlaag en de voorkant (de naam) naar +y. Keer het geheel om de x-as om voor een raket met de neus omhoog.
  return {
    steel, naamhoogte: plan?.h ?? null,
    maten: { top, mond, eind, buis, straal, pen: dun, handvat: [VIN + 2, schouder], hoogDicht: top, uit: (maat.schalen - 1) * steel.maten.slag },
    buizen: { stand: [1, 0, 0, -as[0], 0, 1, 0, -as[1], 0, 0, 1, 0] },
    raket: { naam: 'Rocket', driehoeken: raket, opLetter, stand: [1, 0, 0, 0, 0, -1, 0, 0, 0, 0, -1, eind] },
    vlam: { naam: 'Flame', driehoeken: vlam, stand: [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, L + RUST] },
    pen: { naam: 'Pin', driehoeken: pen, stand: [1, 0, 0, 0, 0, -1, 0, 0, 0, 0, -1, L + dicht] },
  };
}
