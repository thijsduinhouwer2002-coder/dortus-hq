// Een roos die uit een vaasje schiet. De steel zijn de ronde buizen van kern, de vaas en de bloem zijn losse delen.
import { hyp, klem, zacht, smelt } from '../../greep/basis.js';
import { snede } from '../../greep/toets.js';
import { DOPMATEN } from '../../kern/ontwerp.js';
import { ontwerp, naarSTL, leesSTL } from '../../kern/index.js';
import { naamStreken, afstandTotStreken } from '../../kern/letters.js';
import { BLOEM, maakBloem, vast } from './bloem.js';

export const HAND = {
  volwassen: { lengte: 450, wand: 2.1, buik: 33, voet: 27 },
  kind: { lengte: 380, wand: 1.6, buik: 30, voet: 25 },
};
const VLOER = 4;      // zo dik is de bodem van de vaas
const NAAD = 0.15;    // lucht onder de dop, alleen op het scherm
const RAND = 14;      // zo ver steekt de vaas boven de buitenste buis uit; daarachter zitten de andere buizen
const SCHOUDER = 56, LIP = 12; // tussen die twee is de hals recht, daar houd je hem vast
const PEN = { in: 14, uit: 13, ruim: 0.2 }; // de pen zit 14 mm om de punt van de steel en 13 mm in de bloem
const REST = 0.4;     // zo hoog blijft de bloem boven de buizen als hij dicht is
const LETTER = 1.2;   // zo ver steken de letters uit

const BLOEMEN = new Map();

export class NaamTeLang extends Error {}

/** De naam ligt om de buik van de vaas. Een kwart van de omtrek lees je in een keer.
 *  Alleen een lange naam in kleine letters mag tot een derde. */
function naamPlan(naam, buik) {
  if (!naam?.trim()) return null;
  const s = naamStreken(naam.trim()), rond = 2 * Math.PI * buik;
  for (let h = 17; h >= 7; h -= 0.25) {
    const k = h / 10, half = Math.max(0.85, 0.1 * h);
    if (s.breedte * k + 2 * half <= rond * (h > 9 ? 0.26 : 1 / 3) && (s.boven - s.onder) * k <= 27) return { ...s, k, half, h };
  }
  throw new NaamTeLang(`De naam "${naam}" is te lang voor deze vaas.`);
}

export function maakRoos({ naam = '', hand = 'volwassen', speling = 0.4, cel = 0.5 } = {}) {
  const maat = HAND[hand];
  if (!maat) throw new Error('Kies hand kind of volwassen.');
  const steel = ontwerp({ vorm: 'rond', lengte: maat.lengte, schalen: 4, naam: '', speling });
  const omtrek = steel.aansluiting.omtrek, L = steel.maten.schaalLengte;
  const buis = Math.max(...omtrek.map(([x, y]) => hyp(x, y)));
  const plan = naamPlan(naam, maat.buik);

  // ---- vaas ----
  const bodem = VLOER, top = bodem + DOPMATEN.voet + 0.05 + NAAD + L + RAND;
  const hals = buis + 0.25 + maat.wand, buikHoog = 27;
  /** Buitenkant van de vaas: voet, bolle buik, rechte hals om vast te houden, en een lip. */
  const buiten = (z) => {
    if (z < buikHoog) return maat.voet + (maat.buik - maat.voet) * Math.sin((klem(z / buikHoog) * Math.PI) / 2);
    const naarHals = hals + (maat.buik - hals) * (1 - zacht(buikHoog, SCHOUDER, z));
    return naarHals + 6.5 * zacht(top - LIP, top, z) ** 1.4;
  };
  const vaasveld = (x, y, z) => {
    const r = hyp(x, y);
    let d = Math.max((r - buiten(klem(z, 0, top))) * 0.8, z - top);
    if (plan && z < 48 && d < 4 && d > -3 && y < 4) {
      const u = Math.atan2(x, -y) * maat.buik, midden = (plan.boven + plan.onder) / 2;
      const weg = afstandTotStreken(plan.streken, u / plan.k + plan.breedte / 2, (z - buikHoog) / plan.k + midden) * plan.k;
      d -= klem(plan.half + LETTER - weg, 0, LETTER);
    }
    return d;
  };
  const R = maat.buik + 4;
  const gat = (x, y, z) => Math.max((hyp(x, y) - buis - 0.25 - 2.6 * zacht(top - 6, top, z)) * 0.85, bodem - z);
  // de letters staan achteraan in de lijst, vanaf `letters`. Zo kan het scherm ze een eigen kleur geven.
  const net = vast(vaasveld, { x0: -R, x1: R, y0: -R, y1: R, z1: top }, cel, gat), glad = [], letter = [];
  for (let i = 0; i < net.length; i += 3) {
    const [x, y, z] = [0, 1, 2].map((k) => (net[i][k] + net[i + 1][k] + net[i + 2][k]) / 3);
    (plan && y < 0 && z > 2 && z < 48 && hyp(x, y) > buiten(z) + 0.35 * LETTER ? letter : glad).push(net[i], net[i + 1], net[i + 2]);
  }
  const vaas = [...glad, ...letter];

  // ---- pen en bloem ----
  const kern = leesSTL(naarSTL([steel.delen[3]]))[0];
  const dikte = (z) => Math.max(...snede(kern, z).flatMap((q) => q.l.map(([x, y]) => hyp(x, y))));
  const pen = dikte(L - 40) - 0.3; // smaller dan de steel, dan past hij altijd door de buizen
  const punt = Array.from({ length: PEN.in + 1 }, (_, i) => dikte(L - Math.max(i, 0.05)));
  const puntOp = (diep) => { const i = Math.min(PEN.in - 1, Math.floor(diep)); return punt[i] + (punt[i + 1] - punt[i]) * (diep - i); };
  // de pen print met de dichte kant op het bed, dus op zijn kop
  const penLang = PEN.in + REST + PEN.uit, dicht = PEN.uit + REST;
  const penveld = (x, y, z) => Math.max(hyp(x, y) - pen + 0.5 * klem(1 - z, 0, 1), z - penLang);
  const pengat = (x, y, z) => (z < dicht - 0.3 ? 9 : Math.max((hyp(x, y) - PEN.ruim - puntOp(klem(z - dicht, 0, PEN.in))) * 0.9, dicht - 0.3 - z));
  const fijn = Math.min(cel, 0.4);
  const penNet = vast(penveld, { x0: -pen - 1, x1: pen + 1, y0: -pen - 1, y1: pen + 1, z1: penLang }, fijn, pengat);
  // de bloem hangt niet van de naam af, dus die hoeft maar een keer
  const soort = `${pen} ${cel}`, bloem = BLOEMEN.get(soort) ?? maakBloem({ pen, diep: PEN.uit, cel });
  BLOEMEN.set(soort, bloem);

  const opSteel = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, L + REST];
  return {
    steel, naamhoogte: plan?.h ?? null,
    maten: { top, buis, hals, pen, handvat: [SCHOUDER, top - LIP], rust: REST, bloem: BLOEM.hoog },
    // `stand` zet een deel van de printplaat op zijn plek: de vaas om de buitenste buis, pen en bloem op de binnenste
    vaas: { naam: 'Vase', driehoeken: vaas, letters: glad.length, stand: [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, -(bodem + DOPMATEN.voet + 0.05 + NAAD)], koker: { omtrek, van: bodem, tot: bodem + DOPMATEN.voet + L } },
    bloem: { naam: 'Rose', driehoeken: bloem, stand: opSteel },
    pen: { naam: 'Pin', driehoeken: penNet, stand: [1, 0, 0, 0, 0, -1, 0, 0, 0, 0, -1, L + dicht] },
  };
}
