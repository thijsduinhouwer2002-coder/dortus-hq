// Een toverstaf die uitschiet: gedraaide zeshoekige buizen in een rond handvat met naam, en een ster met ronde punten bovenop.
// Dicht is het een handvat met een ster erop. Buizen uit kern/spiraal.js; handvat en ster zijn losse delen.
import { hyp, klem, zacht, smelt, lijnveld } from '../../greep/basis.js';
import { spiraal } from '../../kern/spiraal.js';
import { naamStreken, afstandTotStreken } from '../../kern/letters.js';
import { sterlijn } from '../../vormen/ster.js';
import { opMaat } from '../../vormen/gereedschap.js';
import { vast } from '../roos/bloem.js';
import { binnenstraal, metPen } from '../stengel.js';

// `draai` is in graden per buis. Bij volwassen maakt de ster van dicht naar open precies een rondje en kijkt hij weer naar
// voren. Bij kind kan dat niet: boven 180 past het niet meer strak. Daar staat hij dicht en open even scheef, elk naar een kant.
export const HAND = {
  volwassen: { schalen: 4, lengte: 450, maat: 'auto', wand: 1.6, ster: 62, draai: 148.3 },
  kind: { schalen: 3, lengte: 320, maat: 24, wand: 1.6, ster: 54, draai: 180 },
};
const PAS = 0.25;                              // ruimte per kant tussen handvat en buis; pen in ster iets krapper
const VLOER = 4, NAAD = 0.05, ZAK = 12;        // bodem van het handvat; de onderste 12 mm heeft de vorm van de buis, dan draait hij niet los
const RAND = 1;                                // het handvat steekt net boven de buizen uit
const RING = 2.5;                              // verdikking onderaan en bovenaan
const PEN = { ster: 13, straal: 5, ruim: 0.2 }; // de pen zit vast aan de binnenste buis en steekt 13 mm in de ster
const KOP = 13;                                // de stompe kop van kern begint 12 mm onder de top; de pen komt daarvoor in de plaats
const LOS = 0.8;                               // ruimte tussen ster en handvat als hij dicht is
const LETTER = 1.2;

export class NaamTeLang extends Error {}

/** De naam staat in de lengte op het handvat. */
function naamPlan(naam, lang, straal) {
  if (!naam?.trim()) return null;
  const s = naamStreken(naam.trim());
  for (let h = Math.min(15, straal); h >= 6.5; h -= 0.25) {
    const k = h / 10, half = Math.max(0.85, 0.1 * h);
    if (s.breedte * k + 2 * (half + LETTER) <= lang && (s.boven - s.onder) * k <= 1.35 * straal) return { ...s, k, half, h };
  }
  throw new NaamTeLang(`De naam "${naam}" is te lang voor dit handvat.`);
}

/** Rond gat dat liggend zonder steun te printen is: bovenaan loopt het in een punt van 45 graden. */
const druppel = (x, z, r) => (z > Math.abs(x) ? (Math.abs(x) + z) * Math.SQRT1_2 - r : hyp(x, z) - r);

export function maakToverstaf({ naam = '', hand = 'volwassen', speling = 0.4, cel = 0.5 } = {}) {
  const maat = HAND[hand];
  if (!maat) throw new Error('Kies hand kind of volwassen.');
  // Zonder dop: het handvat is van onderen dicht. De lippen van de dop zouden ook de tweede buis omhoog duwen.
  const steel = spiraal({ vorm: 'zeshoek', lengte: maat.lengte, schalen: maat.schalen, maat: maat.maat, naam: '', speling, draai: maat.draai, dop: false });
  const { spoed, as } = steel.spiraal, L = steel.maten.schaalLengte, buis = steel.aansluiting.straal;

  // ---- handvat ----
  const nul = VLOER + NAAD;   // hier begint de buitenste buis
  const top = nul + L + RAND, straal = buis + PAS + maat.wand;
  const plan = naamPlan(naam, top - 34, straal);
  const omtrek = lijnveld(steel.aansluiting.omtrek.map(([x, y]) => [x - as[0], y - as[1]]));
  const buiten = (z) => straal - 1.6 * (1 - klem(z / 2.2)) + RING * (1 - zacht(9, 15, z)) + RING * zacht(top - 15, top - 8, z) - 1.2 * zacht(top - 1.5, top, z);
  const midden = plan ? (plan.boven + plan.onder) / 2 : 0;
  const handveld = (x, y, z) => {
    let d = Math.max((hyp(x, y) - buiten(klem(z, 0, top))) * 0.85, z - top);
    if (plan && y < 2 && d < 4 && d > -3) {
      const u = Math.atan2(x, -y) * straal;
      const weg = afstandTotStreken(plan.streken, (z - top / 2) / plan.k + plan.breedte / 2, -u / plan.k + midden) * plan.k;
      d -= klem(plan.half + LETTER - weg, 0, LETTER);
    }
    return d;
  };
  const handgat = (x, y, z) => {
    const rondom = hyp(x, y) - buis - PAS - 0.6 * zacht(top - 1.5, top, z), h = -spoed * (z - nul), c = Math.cos(h), s = Math.sin(h);
    const zak = z < nul + ZAK + 1 ? omtrek(x * c - y * s, x * s + y * c) - PAS : 9;
    return Math.max(Math.min(zak, Math.max(rondom, nul + ZAK - z)), VLOER - z);
  };
  const R = straal + RING + 2;
  const handvat = vast(handveld, { x0: -R, x1: R, y0: -R, y1: R, z1: top }, cel, handgat);
  /** Negatief op de letters. Zo kan het scherm ze een eigen kleur geven. */
  const opLetter = ([x, y, z]) => (plan && y < 0 && z > 16 && z < top - 16 ? buiten(z) + 0.4 * LETTER - hyp(x, y) : 1);

  // ---- ster, plat op zijn rug geprint ----
  const lijn = opMaat(sterlijn(5, 0.62, 0.3), maat.ster, true), veld = lijnveld(lijn);
  const oksel = -Math.max(...lijn.filter(([x, y]) => y < 0 && Math.abs(x) < 1).map((p) => p[1])); // tussen de twee onderste punten
  const teen = -Math.min(...lijn.map((p) => p[1]));
  const hart = PEN.straal + PEN.ruim + 1.6;      // hoogte van het gat boven het bed
  const hals = teen - oksel + LOS;               // zoveel pen blijft er vrij, omdat de onderste punten omlaag steken
  const gat = (x, y, z) => {
    const diep = y + oksel; // 0 bij de oksel, omhoog de ster in
    return Math.max(druppel(x, z - hart, PEN.straal + PEN.ruim), diep - PEN.ster - 0.5);
  };
  const sterveld = (x, y, z) => {
    const d = veld(x, y), bol = 9 + 0.42 * klem(-d, 0, 18);
    const v = Math.max(d, (z - bol) * 0.9, (d + 2.4 - z * 1.2) * 0.64); // schuine rand onderaan
    const diep = y + oksel, bult = Math.max(druppel(x, z - hart, PEN.straal + PEN.ruim) - 1.8, d + 0.3, diep - PEN.ster - 2.5);
    return Math.max(smelt(v, bult, 2), -z);
  };
  const S = maat.ster / 2 + 4;
  const ster = vast(sterveld, { x0: -S, x1: S, y0: -S - 2, y1: S + 2, z1: 20 }, cel, gat);

  // ---- pen ----
  const binnen = maat.schalen - 1, van = L - KOP;
  if (binnenstraal(steel.delen[binnen], as, van) < PEN.straal + 0.1) throw new Error('De binnenste buis is te dun voor de pen.');
  const delen = steel.delen.map((d, i) => (i === binnen ? metPen(d, { as, van, straal: PEN.straal, top: L + RAND + hals + PEN.ster }) : d));

  // `stand`: van printstand naar zijn plek, 3 rijen van 4. Alles staat om de as van de buizen (0, 0); de buizen beginnen op z = 0.
  const rondje = spoed * steel.maten.slag * (maat.schalen - 1), scheef = (2 * Math.PI * Math.round(rondje / (2 * Math.PI)) - rondje) / 2;
  const c = Math.cos(scheef), s = Math.sin(scheef);
  return {
    // `steel` komt rechtstreeks uit kern, in `delen` heeft de binnenste buis zijn pen
    steel, delen, naamhoogte: plan?.h ?? null,
    maten: { top, buis, straal, pen: PEN.straal, handvat: [15, top - 15], hoogDicht: nul + L + RAND + hals + oksel + Math.max(...lijn.map((p) => p[1])), uit: (maat.schalen - 1) * steel.maten.slag },
    buizen: { stand: [1, 0, 0, -as[0], 0, 1, 0, -as[1], 0, 0, 1, 0] },
    handvat: { naam: 'Handle', driehoeken: handvat, opLetter, stand: [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, -nul], koker: { van: VLOER, tot: top } },
    ster: { naam: 'Star', driehoeken: ster, stand: [c, 0, s, -s * hart, s, 0, -c, c * hart, 0, 1, 0, L + RAND + hals + oksel] },
  };
}

/** Zet punten met een stand op hun plek, eventueel `omhoog` mm hoger en `draai` radialen om de as. */
export function plaats(driehoeken, m, { omhoog = 0, draai = 0 } = {}) {
  const c = Math.cos(draai), s = Math.sin(draai);
  return driehoeken.map(([x, y, z]) => {
    const [u, v, w] = [0, 4, 8].map((k) => m[k] * x + m[k + 1] * y + m[k + 2] * z + m[k + 3]);
    return [u * c - v * s, u * s + v * c, w + omhoog];
  });
}
