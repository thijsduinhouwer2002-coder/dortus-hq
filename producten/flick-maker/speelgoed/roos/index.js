// Een roos die uit een vaasje schiet. De steel zijn de ronde buizen van kern, de vaas en de bloem zijn losse delen.
import { hyp, klem, zacht, smelt } from '../../greep/basis.js';
import { snede } from '../../greep/toets.js';
import { DOPMATEN } from '../../kern/ontwerp.js';
import { ontwerp, naarSTL, leesSTL } from '../../kern/index.js';
import { naamStreken, afstandTotStreken } from '../../kern/letters.js';
import { BLOEM, maakBloem, vast } from './bloem.js';

// de voet is bijna zo breed als de buik: open is hij lang, en dan moet hij blijven staan
export const HAND = {
  volwassen: { lengte: 450, wand: 2.1, buik: 38, voet: 37 },
  kind: { lengte: 380, wand: 1.6, buik: 35, voet: 34 },
};
const VLOER = 4;      // zo dik is de bodem van de vaas
const NAAD = 0.15;    // lucht onder de dop, alleen op het scherm
const RAND = 14;      // zo ver steekt de vaas boven de buitenste buis uit; daarachter zitten de andere buizen
const BUIK = 30, SCHOUDER = 60, LIP = 12; // tussen die twee is de hals recht, daar houd je hem vast
const PEN = { in: 14, uit: 13, ruim: 0.2 }; // de pen zit 14 mm om de punt van de steel en 13 mm in de bloem
const REST = 0.4;     // zo hoog blijft de bloem boven de buizen als hij dicht is
const LETTERTOP = 50; // hoger zit nooit een letter
const LETTER = 1.2;   // zo ver steken de letters uit

const BLOEMEN = new Map();

export class NaamTeLang extends Error {}

/** Letters met wat extra lucht ertussen: op een bolle vaas lopen ze anders in elkaar. */
function streken(tekst) {
  const uit = { streken: [], breedte: 0, onder: 0, boven: 10 };
  for (const t of tekst.normalize('NFC').match(/\P{M}\p{M}*/gu) ?? []) {
    const s = naamStreken(t), x = uit.breedte + (uit.streken.length ? 4.3 : 0);
    uit.streken.push(...s.streken.map((lijn) => lijn.map(([a, b]) => [a + x, b])));
    uit.breedte = x + s.breedte; uit.onder = Math.min(uit.onder, s.onder); uit.boven = Math.max(uit.boven, s.boven);
  }
  return uit;
}

/** Een regel om de buik van de vaas. Een kwart van de omtrek lees je in een keer.
 *  Alleen een lange tekst in kleine letters mag tot een derde. `hoog` is de grootste letter, `z` het midden. */
function regelPlan(tekst, buik, hoog, z) {
  if (!tekst?.trim()) return null;
  const s = streken(tekst.trim()), rond = 2 * Math.PI * buik;
  for (let h = hoog; h >= 7; h -= 0.25) {
    const k = h / 10, half = Math.max(0.65, 0.075 * h);
    if (s.breedte * k + 2 * half <= rond * (h > 9 ? 0.29 : 1 / 3) && (s.boven - s.onder) * k <= 1.6 * hoog) return { ...s, k, half, h, z };
  }
  throw new NaamTeLang(`De naam "${tekst}" is te lang voor deze vaas.`);
}

/** `onder` is een korte tweede regel onder de naam, zoals een datum. */
export function maakRoos({ naam = '', onder = '', hand = 'volwassen', speling = 0.4, cel = 0.5 } = {}) {
  const maat = HAND[hand];
  if (!maat) throw new Error('Kies hand kind of volwassen.');
  const steel = ontwerp({ vorm: 'rond', lengte: maat.lengte, schalen: 4, naam: '', speling });
  const omtrek = steel.aansluiting.omtrek, L = steel.maten.schaalLengte;
  const buis = Math.max(...omtrek.map(([x, y]) => hyp(x, y)));
  const klein = regelPlan(onder, maat.buik, 10, 13), groot = regelPlan(naam, maat.buik, klein ? 15 : 18, klein ? 33 : 28);
  const regels = [groot, klein].filter(Boolean);

  // ---- vaas ----
  const bodem = VLOER, top = bodem + DOPMATEN.voet + 0.05 + NAAD + L + RAND;
  const hals = buis + 0.25 + maat.wand;
  /** Buitenkant van de vaas: voet, bolle buik, rechte hals om vast te houden, en een lip. */
  const buiten = (z) => {
    if (z < BUIK) return maat.voet + (maat.buik - maat.voet) * Math.sin((klem(z / BUIK) * Math.PI) / 2);
    const naarHals = hals + (maat.buik - hals) * (1 - zacht(BUIK, SCHOUDER, z));
    return naarHals + 6.5 * zacht(top - LIP, top, z) ** 1.4;
  };
  const vaasveld = (x, y, z) => {
    const r = hyp(x, y);
    let d = Math.max((r - buiten(klem(z, 0, top))) * 0.8, z - top);
    if (z < LETTERTOP && d < 4 && d > -3 && y < 4) {
      const u = Math.atan2(x, -y) * maat.buik;
      let uit = 0;
      for (const q of regels) {
        const weg = afstandTotStreken(q.streken, u / q.k + q.breedte / 2, (z - q.z) / q.k + (q.boven + q.onder) / 2) * q.k;
        uit = Math.max(uit, klem(2 * (q.half + LETTER / 2 - weg), 0, LETTER) /* steile kant: dan lopen letters niet in elkaar */);
      }
      d -= uit;
    }
    return d;
  };
  const R = maat.buik + 4;
  const gat = (x, y, z) => Math.max((hyp(x, y) - buis - 0.25 - 2.6 * zacht(top - 6, top, z)) * 0.85, bodem - z);
  const vaas = vast(vaasveld, { x0: -R, x1: R, y0: -R, y1: R, z1: top }, cel, gat);
  /** Negatief op de letters. Zo kan het scherm ze een eigen kleur geven. */
  const opLetter = ([x, y, z]) => (regels.length && y < 0 && z > 1.5 && z < LETTERTOP ? buiten(z) + 0.4 * LETTER - hyp(x, y) : 1);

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
    steel, naamhoogte: groot?.h ?? null,
    maten: { top, buis, hals, pen, handvat: [SCHOUDER, top - LIP], rust: REST, bloem: BLOEM.hoog },
    // `stand` zet een deel van de printplaat op zijn plek: de vaas om de buitenste buis, pen en bloem op de binnenste
    vaas: { naam: 'Vase', driehoeken: vaas, opLetter, stand: [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, -(bodem + DOPMATEN.voet + 0.05 + NAAD)], koker: { omtrek, van: bodem, tot: bodem + DOPMATEN.voet + L } },
    bloem: { naam: 'Rose', driehoeken: bloem, stand: opSteel },
    pen: { naam: 'Pin', driehoeken: penNet, stand: [1, 0, 0, 0, 0, -1, 0, 0, 0, 0, -1, L + dicht] },
  };
}
