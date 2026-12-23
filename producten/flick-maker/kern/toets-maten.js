// node toets-maten.js [vorm ...] : elke vorm, van de kleinste maat die past tot 110 mm, in stappen van 1 mm.
// Vangt af dat het maken stopt op een vlak dat niet te vullen is, dat een deel niet dicht is, en dat de kop te spits is.
// Of een deel door zichzelf loopt kost de meeste tijd: dat gebeurt op elke vijfde maat.
// Zonder letters en zonder uitschuiven: dat keurt test.js. Een proces, onder 1 GB.
import { ontwerp, naarSTL, leesSTL, VORMEN } from './index.js';
import { doorZichzelf, doorsnede, grootsteCirkel, uitsteeksel, GRENS } from './toetsen.js';

export const KAT = [[0, -1], [0.7, -0.8], [1, -0.1], [0.95, 0.95], [0.4, 0.6], [-0.4, 0.6], [-0.95, 0.95], [-1, -0.1], [-0.7, -0.8]];
// de standaard, de testkling (4 schalen, 350 mm) en 3 schalen: hier ging het mis op maat 32 tot 44
export const SETS = [{}, { lengte: 350, schalen: 4 }, { lengte: 350, schalen: 3 }];
export const TOT = 110;

/** Fouten in het net zelf: open randen, platte driehoeken, of door zichzelf heen. */
export function netFouten(delen, zelf = true) {
  const uit = [];
  leesSTL(naarSTL(delen)).forEach((d, n) => {
    const r = new Map();
    let vol = 0, fout = 0;
    for (const t of d.t) {
      const [a, b, c] = t.map((i) => d.p[i]), u = b.map((x, k) => x - a[k]), v = c.map((x, k) => x - a[k]);
      const k = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
      vol += a[0] * k[0] + a[1] * k[1] + a[2] * k[2];
      if (new Set(t).size < 3 || Math.hypot(...k) < 1e-9) fout++;
      for (let q = 0; q < 3; q++) { const s = `${t[q]},${t[(q + 1) % 3]}`; r.set(s, (r.get(s) ?? 0) + 1); }
    }
    for (const [s, x] of r) { const [a, b] = s.split(','); if (x !== 1 || r.get(`${b},${a}`) !== 1) fout++; }
    if (fout || !(vol > 0)) uit.push(`deel ${n + 1} niet dicht (${fout})`);
    else if (zelf && doorZichzelf(d)) uit.push(`deel ${n + 1} loopt door zichzelf heen`);
  });
  return uit;
}

/** Is de top van de kern ergens te smal of te scherp? Gemeten in de STL. */
export function topFout(o) {
  const l = doorsnede(leesSTL(naarSTL([o.delen[o.instellingen.schalen - 1]]))[0], o.maten.schaalLengte - 0.0007).lussen[0], dik = grootsteCirkel(l), uit = uitsteeksel(l);
  return dik < GRENS.puntEigen || uit > GRENS.uitsteek ? [`punt te spits: ${dik.toFixed(1)} mm dik, hoek steekt ${uit.toFixed(1)} mm uit`] : [];
}

/** Loopt alle hele maten langs. Geeft {gemaakt, fouten: [[maat, tekst], ...]}. */
export function alleMaten(vorm, set, extra = {}) {
  const basis = { vorm, ...set, ...extra, ...(vorm === 'tekening' ? { punten: KAT } : {}) }, fouten = [];
  let gemaakt = 0, begin = null;
  for (let maat = 10; maat <= (begin === null ? 170 : Math.max(TOT, begin + 10)); maat++) { // bliksem begint pas bij 128
    try {
      const o = ontwerp({ ...basis, maat });
      begin ??= maat; gemaakt++;
      const f = netFouten(o.delen, maat % 5 === 0).concat(topFout(o));
      if (f.length) fouten.push([maat, f.join('; ')]);
    } catch (e) {
      if (begin === null && e.message.includes('pas vanaf')) continue; // te klein voor deze vorm: dat is een nette weigering
      fouten.push([maat, e.message]);
    }
  }
  return { begin, gemaakt, fouten };
}

if (process.argv[1]?.replace(/\\/g, '/').endsWith('/toets-maten.js')) {
  const kies = process.argv.slice(2), vormen = kies.length ? kies : [...Object.keys(VORMEN), 'tekening'];
  let mis = 0, totaal = 0;
  for (const vorm of vormen) for (const set of SETS) {
    const t0 = performance.now(), r = alleMaten(vorm, set);
    mis += r.fouten.length; totaal += r.gemaakt;
    console.log(`${r.fouten.length || !r.gemaakt ? 'FOUT' : 'goed'} ${vorm.padEnd(9)} ${JSON.stringify(set).padEnd(28)} van ${r.begin} tot ${Math.max(TOT, r.begin + 10)} mm: ${r.gemaakt} gemaakt, ${r.fouten.length} fout, ${((performance.now() - t0) / 1000).toFixed(0)} s`);
    const per = new Map(); for (const [m, t] of r.fouten) per.set(t, [...(per.get(t) ?? []), m]);
    for (const [t, m] of per) console.log(`     ${t}: ${m.join(' ')}`);
  }
  console.log(`${totaal} modellen, ${mis} fout`);
  process.exit(mis ? 1 : 0);
}
