// Eigen grepen voor een uitschuifzwaard. maakGreep() geeft een los, gesloten deel in printstand.
import { naamStreken, afstandTotStreken } from '../kern/letters.js';
import { hyp, V2, klem, zacht, rond, smelt, lijnveld } from './basis.js';
import { GREPEN } from './grepen.js';
import { bemonster, zelfDragend, snijd, bed, naarNet, dunUit, grootste } from './net.js';

export { GREPEN };
export const STIJLEN = Object.keys(GREPEN);
// a en b: halve breedte en diepte van het handvat. ruimte: lengte waar de hand om past.
export const HAND = {
  kind: { s: 0.8, a: 13.5, b: 11, ruimte: 72, minst: 62, insteek: 30 },
  volwassen: { s: 1, a: 16.5, b: 13.5, ruimte: 90, minst: 80, insteek: 34 },
};
export const STANDAARD = { stijl: 'ridder', hand: 'volwassen', naam: '', passing: 0.25, wand: 1.8, letterDiepte: 1.4, cel: 0.5, maxHoogte: 178, bed: 178 };

/** De aansluitmaat uit kern (ontwerp(...).aansluiting), gecentreerd. Dop en koker samen vallen er 34 mm in, 30 mm bij kind.
 *  Staat er een naam laag op de koker, dan past de bus niet: zet hem op de greep en geef kern naam: ''. */
export function kokerUit(ontwerp) {
  const a = ontwerp.aansluiting;
  if (!a?.omtrek) throw new Error('Dit ontwerp heeft geen aansluitmaat.');
  if (!a.vrij) throw new Error('De naam op de koker zit in de weg. Zet de naam alleen op de greep.');
  const X = a.omtrek.map((p) => p[0]), Y = a.omtrek.map((p) => p[1]), mx = (Math.min(...X) + Math.max(...X)) / 2, my = (Math.min(...Y) + Math.max(...Y)) / 2;
  return { omtrek: a.omtrek.map(([x, y]) => [x - mx, y - my]), midden: [mx, my], hoogte: a.hoogte };
}

function naamPlan(naam, H, a, D) {
  if (!naam?.trim()) return null;
  const s = naamStreken(naam.trim());
  for (let h = Math.min(20, 1.3 * a); h >= 6.5; h -= 0.25) {
    const k = h / 10, half = Math.max(0.8, 0.1 * h), arm = half + D, lang = s.breedte * k + 2 * arm, hoog = (s.boven - s.onder) * k + 2 * arm;
    if (lang > H - 13 || hoog > 1.62 * a) continue;
    return { streken: s.streken, k, h, half, arm, lang, hoog, D, z0: H / 2 - (s.breedte * k) / 2, z1: H / 2 + (s.breedte * k) / 2, om: ((s.boven + s.onder) / 2) * k };
  }
  throw new Error(`De naam "${naam}" is te lang om leesbaar op deze greep te zetten. Kies een kortere naam${a < HAND.volwassen.a ? ', of de maat volwassen' : ''}.`);
}

export function maakGreep(keuzes = {}) {
  const i = { ...STANDAARD, ...keuzes }, g = GREPEN[i.stijl], hand = HAND[i.hand];
  if (!g) throw new Error(`Onbekende greep: ${i.stijl}`);
  if (!hand) throw new Error('Kies hand kind of volwassen.');
  if (!(i.wand >= 1.2) && !i.proef) throw new Error('De wand moet minstens 1,2 mm zijn.');
  if (!(i.passing >= 0.1 && i.passing <= 0.6)) throw new Error('Kies een passing van 0,1 tot 0,6 mm per kant.');
  if (!i.koker?.omtrek) throw new Error('Geef de buitenlijn van de koker mee, bijvoorbeeld kokerUit(ontwerp(...)).');
  const { s, a, b, insteek } = hand, o = i.koker.omtrek, rand = i.passing + i.wand;
  const m = { s, a, b, insteek, kx: Math.max(...o.map((p) => Math.abs(p[0]))) + rand, ky: Math.max(...o.map((p) => Math.abs(p[1]))) + rand };
  const plaat = g.plaat(m), over = Math.max(m.kx - a, m.ky - b, 0), extra = g.omsluit || over < 2.5 ? 0 : Math.max(0, insteek - plaat) + 1.3 * over;
  const lang = (g.lang ?? 0) * s, onder = g.onder * s, boven = Math.max(plaat, (g.boven ?? 0) * s);
  const H = Math.min(hand.ruimte + lang, i.maxHoogte - onder - boven - extra);
  if (H < hand.minst) throw new Error(`Bij deze koker (${(2 * (m.kx - rand)).toFixed(0)} bij ${(2 * (m.ky - rand)).toFixed(0)} mm) blijft er te weinig greep over voor de hand. Kies een smallere kling.`);
  // omgekeerd geprint gaat er 1,2 mm van de bovenkant af, zodat hij plat op het bed ligt
  const mond = H + extra + plaat - (g.stand === 'omgekeerd' ? 1.2 : 0);
  Object.assign(m, { H, G: H + extra, top: H + extra + plaat, bodem: H + extra + plaat - insteek }); // bodem: tot hier zakt de koker
  const veld = lijnveld(o), { bodem } = m;
  m.kr = (x, y) => veld(x, y) - rand;
  const n = naamPlan(i.naam, H, a, i.letterDiepte * (i.hand === 'kind' ? 0.85 : 1));
  // naamveld: daar geen versiering. Is er boven en onder de naam weinig over, dan blijft de hele voorkant glad.
  const strook = n && H - n.lang < 34 ? 1e3 : 6;
  m.vrij = n ? (z, x) => zacht(0, 1, Math.max((Math.abs(x) - n.hoog / 2) / 2.5, (n.z0 - n.arm - strook - z) / 2, (z - n.z1 - n.arm - strook) / 2)) : () => 1;

  m.naamMidden = H / 2; m.naamHalf = n ? n.lang / 2 : -9;
  // bus om de koker: loopt onderaan schuin weg in het handvat
  m.bus = (x, y, z) => { const c = m.kr(x, y); return Math.max(c, g.omsluit ? (c + bodem - i.wand - z) / V2 : (c + (bodem - i.wand * 0.6 - z) * 0.62) / 1.177); };
  const vorm = g.vorm(m);
  const f = (x, y, z) => {
    let d = vorm(x, y, z);
    if (n && d < 4 && d > -3 && z > n.z0 - n.arm && z < n.z1 + n.arm && Math.abs(x) < n.hoog / 2 + 0.5) {
      const r = klem(n.arm - afstandTotStreken(n.streken, (z - n.z0) / n.k, ((y < 0 ? -x : x) + n.om) / n.k) * n.k, 0, n.D);
      if (r > 0) d -= r;
    }
    return smelt(d, rond(m.bus(x, y, z), z - m.top, 0.8), 1.5);
  };
  // scherpe hoeken van de koker krijgen een rond uitsparinkje, daar print een gat altijd te krap
  const hoeken = o.filter((p, k) => { const q = o[(k + o.length - 1) % o.length], r = o[(k + 1) % o.length], h = Math.atan2(r[1] - p[1], r[0] - p[0]) - Math.atan2(p[1] - q[1], p[0] - q[0]); return Math.abs(Math.sin(h / 2)) > 0.2; });
  const gat = (x, y) => { let c = veld(x, y) - i.passing; if (c > -1.2 && c < 1.2) for (const [u, v] of hoeken) c = Math.min(c, hyp(x - u, y - v) - i.passing - 0.35); return c; };
  const holte = (x, y, z) => {
    const c = gat(x, y) - klem((z - mond + 0.8) * 0.65, 0, 0.5); // schuin mondje van een halve mm
    return g.stand === 'omgekeerd' ? Math.max(c, (c + 0.74 * (bodem - z)) / 1.244) : Math.max(c, bodem - z);
  };
  const om = g.stand === 'omgekeerd';
  const F = (X, Y, Z) => (om ? f(X, -Y, mond - Z) : f(X, Y, Z - onder));
  const doos = { x0: 0, x1: 0, y0: 0, y1: 0, z1: 0 };
  for (let Z = 0; Z < 215; Z += 3) for (let Y = -96; Y <= 96; Y += 3) for (let X = -96; X <= 96; X += 3) if (F(X, Y, Z) < 4) {
    doos.x0 = Math.min(doos.x0, X - 3); doos.x1 = Math.max(doos.x1, X + 3); doos.y0 = Math.min(doos.y0, Y - 3); doos.y1 = Math.max(doos.y1, Y + 3); doos.z1 = Math.max(doos.z1, Z + 3);
  }
  const r = bemonster(F, doos, i.cel);
  bed(r);
  if (i.steunvrij !== false) { zelfDragend(r); bed(r); } // alleen de toets zet dit uit, om te zien of hij het merkt
  snijd(r, om ? (X, Y, Z) => -holte(X, -Y, mond - Z) : (X, Y, Z) => -holte(X, Y, Z - onder));
  bed(r);
  const net = dunUit(grootste(naarNet(r)), 0.03 * i.cel), driehoeken = net.t.map((q) => net.p[q]);
  const as = (k) => { let lo = Infinity, hi = -Infinity; for (const p of net.p) { lo = Math.min(lo, p[k]); hi = Math.max(hi, p[k]); } return hi - lo; };
  const maten = { breed: as(0), diep: as(1), hoog: as(2), handruimte: H, omtrekHand: Math.PI * (3 * (a + b) - Math.sqrt((3 * a + b) * (a + 3 * b))), insteek: mond - bodem, wand: i.wand, passing: i.passing, letter: n?.h ?? null };
  // bladeren of scherven steken soms iets verder uit dan geschat: dan een keer opnieuw met een iets korter handvat
  if (maten.hoog > 180 && !i.opnieuw) return maakGreep({ ...i, maxHoogte: i.maxHoogte - (maten.hoog - 179), opnieuw: true });
  if (maten.hoog > 180 || maten.breed > i.bed || maten.diep > i.bed) throw new Error(`Deze greep wordt ${maten.breed.toFixed(0)} bij ${maten.diep.toFixed(0)} bij ${maten.hoog.toFixed(0)} mm en past niet op het bed.`);
  return {
    instellingen: i, stand: g.stand, kleur: g.kleur, maten,
    delen: [{ naam: `greep ${i.stijl}`, soort: 'greep', driehoeken }], // schoon te bewaren met naarSTL uit kern
    koker: { omtrek: o, van: om ? 0 : onder + bodem, tot: om ? mond - bodem : onder + mond }, // waar de koker zit, in printstand
    naarPrint: om ? ([x, y, z]) => [x, -y, mond - z] : ([x, y, z]) => [x, y, z + onder],
    naarHand: om ? ([x, y, z]) => [x, -y, mond - z] : ([x, y, z]) => [x, y, z - onder], bodem, top: mond,
  };
}
