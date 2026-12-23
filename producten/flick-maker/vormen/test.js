// node test.js  controleert alle vormen, grepen en de schuifbeweging. Stopt met code 1 bij een fout.
import { VORMEN, AFGEVALLEN, letterhoogte } from './index.js';
import { GRAAD, diepte, kader, kruising, krimplijn, oppervlak, raster, stukken } from './gereedschap.js';
import { misfit, naarDoorsnede, naarRuimte, overhang, schuif } from './schuiven.js';

// maten uit ../onderzoek.md
export const M = { wand: 0.86, speling: 0.5, koker: 150, overlap: 45, kokers: 5 };
const uitschuif = M.koker - M.overlap, helling = M.speling / uitschuif, loop = helling * M.koker;
const buiten = (i) => i * (M.wand + M.speling);        // krimp van koker i onderaan, buitenkant
const nodig = (n) => buiten(n - 1) + loop + M.wand;    // krimp aan de top van de binnenste koker, binnenkant

let fouten = 0, gedaan = 0;
const eis = (goed, tekst) => { gedaan++; if (!goed) { fouten++; console.log('  FOUT ' + tekst); } };

function hoekpunten(p) {
  let kleinst = 180;
  p.forEach((b, i) => {
    const a = p[(i + p.length - 1) % p.length], c = p[(i + 1) % p.length];
    const u = [a[0] - b[0], a[1] - b[1]], v = [c[0] - b[0], c[1] - b[1]];
    kleinst = Math.min(kleinst, Math.acos(Math.max(-1, Math.min(1, (u[0] * v[0] + u[1] * v[1]) / Math.hypot(...u) / Math.hypot(...v)))) / GRAAD);
  });
  return kleinst;
}

function lijn(p, naam) {
  eis(p.length >= 3 && p.every((q) => q.length === 2 && q.every(Number.isFinite)), `${naam}: geen geldige punten`);
  eis(oppervlak(p) > 0, `${naam}: niet tegen de klok in`);
  const k = kruising(p);
  eis(!k, `${naam}: loopt over zichzelf heen bij zijde ${k}`);
  eis(p.every((a, i) => { const b = p[(i + 1) % p.length]; return Math.hypot(a[0] - b[0], a[1] - b[1]) > 1e-4; }), `${naam}: dubbele punten`);
  eis(hoekpunten(p) > 25, `${naam}: hoek scherper dan 25 graden (${hoekpunten(p).toFixed(0)})`);
}

/** Schuift koker 2 echt in de ruimte door koker 1 en meet de kleinste speling per stand. */
export function schuifproef(v, r, omtrek, i = 0) {
  const holte = (z) => buiten(i) + M.wand + helling * z, uit = [];
  const stand = [0, 0.25, 0.5, 0.75, 0.95, 1.05].map((f) => f * uitschuif);
  const punten = [];
  for (const z of [0, 20, 45, 75, 110, 150]) {
    const l = krimplijn(r, buiten(i + 1) + helling * z);
    l.forEach((p, q) => { if (q % 3 === 0) punten.push(naarRuimte(v.baan, p, z)); });
  }
  for (const u of stand) {
    let ruimte = Infinity;
    for (const p of punten) {
      const [x, y, z] = naarDoorsnede(v.baan, schuif(v.baan, p, u));
      if (z > M.koker + 1e-6) continue; // al buiten de mond
      ruimte = Math.min(ruimte, diepte(omtrek, x, y) - holte(z));
    }
    uit.push(ruimte);
  }
  return uit;
}

export function meet(v, maat, stap = 0.25) {
  const p = v.omtrek(maat), r = raster(p, stap);
  const heel = stukken(r, 0)[0], n = Math.max(0, Math.floor((r.diepst - 1.5 - loop - M.wand) / (M.wand + M.speling)) + 1);
  let splitst = null;
  for (let t = 0.2; t < r.diepst; t += 0.2) { const s = stukken(r, t); if (s[1] > 2) { splitst = t; break; } }
  return { p, r, heel, n, splitst };
}

async function hoofd() {
  eis(VORMEN.length === 15, 'er horen vijftien vormen te zijn');
  eis(new Set(VORMEN.map((v) => v.id)).size === VORMEN.length, 'dubbele id');
  console.log(`Koker ${M.koker}, wand ${M.wand}, speling ${M.speling}, uitschuif ${uitschuif}, schuinte ${(Math.atan(helling) / GRAAD).toFixed(3)} graden\n`);
  console.log('vorm           maat  punten  diepst  kokers  valt uiteen na   overhang  letters');
  for (const v of VORMEN) {
    let regel;
    for (const maat of [v.maat.min, v.maat.standaard, v.maat.max]) {
      const naam = `${v.id} ${maat}`, { p, r, n, splitst } = meet(v, maat, maat === v.maat.standaard ? 0.25 : 0.5), k = kader(p);
      lijn(p, naam);
      eis(Math.abs(Math.max(k.x1 - k.x0, k.y1 - k.y0) - maat) < 0.01, `${naam}: grootste maat klopt niet`);
      eis(r.diepst >= nodig(3) + 0.8, `${naam}: geen plek voor drie kokers`);
      if (maat === v.maat.standaard) {
        eis(n >= M.kokers, `${naam}: maar ${n} kokers mogelijk`);
        // de vorm moet in een stuk blijven bij de vijfde koker
        eis(splitst === null || splitst > nodig(M.kokers), `${naam}: valt in stukken bij ${splitst?.toFixed(1)} mm krimp`);
      }

      // punt: elke doorsnede hogerop past binnen de vorige, anders blijft hij hangen
      const f = v.punt.profiel;
      eis(f[0][0] === 0 && f.every((q, i) => !i || q[0] > f[i - 1][0]), `${naam}: puntprofiel loopt niet op`);
      const t = buiten(Math.min(n, M.kokers) - 1) + loop, top = krimplijn(r, t);
      if (v.punt.soort === 'schaal') {
        const [ax, ay] = v.punt.naar.map((a) => (a * maat) / 2);
        eis(f[0][1] === 1 && f.every(([, s]) => s > 0 && s <= 1), `${naam}: punt wordt breder dan de koker`);
        const slecht = Math.min(...f.slice(1).flatMap(([, s]) => top.map(([x, y]) => diepte(p, ax + (x - ax) * s, ay + (y - ay) * s) - t)));
        eis(slecht > -0.1, `${naam}: punt steekt ${(-slecht).toFixed(2)} mm uit`);
      } else eis(f.every((q, i) => !i || q[1] >= f[i - 1][1]) && t + f.at(-1)[1] < r.diepst, `${naam}: punt krimpt te ver`);

      // greep
      const g = v.greep(maat), gr = raster(g.omtrek, 2);
      lijn(g.omtrek, `${naam} greep`);
      const rest = Math.min(...(v.baan.soort === 'schroef' ? Array.from({ length: 24 }, (_, i) => (i * 15) * GRAAD) : [0])
        .flatMap((h) => p.map(([x, y]) => diepte(g.omtrek, x * Math.cos(h) - y * Math.sin(h), x * Math.sin(h) + y * Math.cos(h)))));
      eis(rest >= g.speling + g.wand - 0.02, `${naam}: greepwand te dun (${(rest - g.speling).toFixed(2)})`);
      const nv = g.naamvlak, by = nv.midden[1];
      for (const x of [-0.5, 0, 0.5]) eis(Math.abs(diepte(g.omtrek, nv.midden[0] + x * nv.breedte * 0.99, by)) < 0.05, `${naam}: naamvlak ligt niet op de rand`);
      eis(kader(g.omtrek).y0 >= by - 0.001, `${naam}: iets steekt voor het naamvlak uit`);
      eis(g.wand - nv.diepte >= 1.2, `${naam}: te weinig wand achter de letters`);
      eis(letterhoogte(g, 'EMMA') >= 10 && letterhoogte(g, 'ALEXANDER') >= 8, `${naam}: naam past niet`);
      g.profiel.forEach(([z, e], i) => {
        const w = g.profiel[i + 1];
        eis(e >= 0 && z >= 0 && z <= g.lengte, `${naam}: greepprofiel buiten bereik`);
        if (!w) return;
        eis(w[0] >= z && Math.abs(w[1] - e) <= w[0] - z + 1e-9, `${naam}: greepprofiel steiler dan 45 graden bij ${z}`);
        eis(!(w[0] > nv.van && z < nv.tot && (e > 0 || w[1] > 0)), `${naam}: ring over de naam bij ${z}`);
      });
      if (g.stootplaat) {
        lijn(g.stootplaat.omtrek, `${naam} stootplaat`);
        const ring = Math.min(...g.omtrek.map(([x, y]) => diepte(g.stootplaat.omtrek, x, y))) - g.stootplaat.gat;
        eis(ring >= 2, `${naam}: stootplaat te smal (${ring.toFixed(2)})`);
      }
      lijn(g.knop.omtrek, `${naam} knop`);
      const kk = kader(g.knop.omtrek), voet = g.knop.omtrek.filter((q) => q[1] > -0.01).map((q) => q[0]);
      eis(Math.abs(kk.y1) < 0.01 && Math.max(...voet) - Math.min(...voet) >= 8, `${naam}: knop heeft geen brede voet`);
      eis(gr.diepst > 0, `${naam}: greep is leeg`);

      if (maat === v.maat.standaard) {
        // echte schuifproef voor de buitenste en de een na binnenste koker
        for (const i of [0, M.kokers - 2]) {
          const s = schuifproef(v, r, p, i);
          eis(s[0] > M.speling - 0.12, `${naam} koker ${i}: ingeschoven te weinig speling (${s[0].toFixed(2)})`);
          for (let q = 1; q < s.length; q++) eis(s[q] < s[q - 1] + 0.05, `${naam} koker ${i}: speling neemt niet af`);
          eis(s[4] > -0.09, `${naam} koker ${i}: klemt te vroeg (${s[4].toFixed(2)})`);
          eis(s[5] < 0.03, `${naam} koker ${i}: klemt niet vast (${s[5].toFixed(2)})`);
        }
        const straal = Math.max(...p.map(([x, y]) => Math.hypot(x, y))), o = overhang(v.baan, straal, M.koker);
        eis(o <= 35, `${naam}: overhang ${o.toFixed(0)} graden`);
        const ml = [...Array(30)].filter((_, i) => letterhoogte(g, 'M'.repeat(i + 1))).length;
        regel = `${v.id.padEnd(14)} ${String(maat).padStart(4)}  ${String(p.length).padStart(6)}  ${r.diepst.toFixed(1).padStart(6)}  ${String(n).padStart(6)}  ${(splitst ? splitst.toFixed(1) + ' mm' : 'nooit').padStart(14)}  ${o.toFixed(0).padStart(6)} gr  ${String(ml).padStart(7)}`;
      }
    }
    console.log(regel);
  }

  // Tegenproef: de toets moet foute lijnen ook echt afkeuren.
  eis(kruising([[0, 0], [10, 10], [10, 0], [0, 10]]), 'toets mist een kruising');
  eis(kruising([[0, 0], [10, 0], [10, 10], [5, 0], [0, 10]]), 'toets mist een rakend punt');
  for (const fout of [0, -5, NaN]) { let ving = false; try { VORMEN[0].omtrek(fout); } catch { ving = true; } eis(ving, `maat ${fout} wordt niet geweigerd`); }

  // Kromming: alleen een vaste boog past; de rest moet hier vastlopen.
  const proef = [
    ['vaste boog, straal 600', () => 1 / 600, true],
    ['boog die van straal 900 naar 450 gaat over 5 kokers', (s) => 1 / 900 + (s / (M.koker + 4 * uitschuif)) * (1 / 450 - 1 / 900), null],
    ['golf van 3 mm hoog, elke 100 mm', (s) => 3 * (2 * Math.PI / 100) ** 2 * Math.sin((2 * Math.PI * s) / 100), false],
    ['S-bocht binnen de koker, straal 600', (s) => (s % 150 < 75 ? 1 : -1) / 600, false],
  ];
  console.log('\nKromming: ruimte die elke koker mist (mag hooguit de speling zijn, in het begin 0,5 mm en bij het klemmen 0)');
  for (const [naam, k, past] of proef) {
    const m = misfit(k, M.koker, uitschuif);
    console.log(`  ${naam}: ${m.toFixed(2)} mm`);
    if (past === true) eis(m < 0.001, `${naam} zou moeten passen`);
    if (past === false) eis(m > M.speling, `${naam} zou moeten vastlopen`);
  }
  // Past de krimpmethode van F1 (../kern/contour.js) ook op deze vormen? Alleen ter informatie.
  try {
    const { naarLijnen, overgebleven, lus, enkelvoudig } = await import('../kern/contour.js');
    const slecht = [];
    for (const v of VORMEN) {
      let l = naarLijnen(v.omtrek(v.maat.standaard)), d = 0, goed = true;
      for (let t = 0.25; t <= nodig(M.kokers) && goed; t += 0.25) { l = overgebleven(l, d, t); d = t; goed = !!l && enkelvoudig(lus(l, t)); }
      if (!goed) slecht.push(`${v.id} (tot ${d.toFixed(1)} mm)`);
    }
    console.log(`\nKern van F1, krimpen tot ${nodig(M.kokers).toFixed(1)} mm: ${slecht.length ? 'lukt niet bij ' + slecht.join(', ') : 'lukt bij alle vormen'}`);
  } catch (e) { console.log('\nKern van F1 niet gekeken: ' + e.message.split('\n')[0]); }
  eis(AFGEVALLEN.every((a) => a.naam && a.reden), 'afgevallen vorm zonder reden');
  console.log(`\n${gedaan} controles, ${fouten} fouten`);
  process.exitCode = fouten ? 1 : 0;
}

if (process.argv[1] && import.meta.url.endsWith(process.argv[1].replace(/\\/g, '/').split('/').pop())) await hoofd();
