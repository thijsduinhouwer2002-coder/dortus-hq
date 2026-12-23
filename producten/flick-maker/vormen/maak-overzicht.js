// node maak-overzicht.js  tekent overzicht.svg: per vorm de doorsnede met vijf kokers, de greep en de kling uitgeschoven
import { writeFileSync } from 'node:fs';
import { VORMEN, letterhoogte } from './index.js';
import { kader, krimplijn, raster, svgPad } from './gereedschap.js';
import { naarRuimte } from './schuiven.js';

const M = { wand: 0.86, speling: 0.5, koker: 150, overlap: 45, kokers: 5 };
const uitschuif = M.koker - M.overlap, helling = M.speling / uitschuif, buiten = (i) => i * (M.wand + M.speling);
const KOL = 3, B = 640, H = 330, TOP = 84;

const kleur = (hex, f) => '#' + [1, 3, 5].map((i) => {
  const c = parseInt(hex.slice(i, i + 2), 16);
  return Math.round(Math.max(0, Math.min(255, f < 1 ? c * f : c + (255 - c) * (f - 1)))).toString(16).padStart(2, '0');
}).join('');

/** Evenveel punten op elke lijn, begin op dezelfde hoek. */
function verdeel(p, n) {
  const start = p.reduce((b, q, i) => (Math.abs(Math.atan2(q[1], q[0])) < Math.abs(Math.atan2(p[b][1], p[b][0])) ? i : b), 0);
  const l = [...p.slice(start), ...p.slice(0, start), p[start]], som = [0];
  for (let i = 1; i < l.length; i++) som.push(som[i - 1] + Math.hypot(l[i][0] - l[i - 1][0], l[i][1] - l[i - 1][1]));
  return Array.from({ length: n }, (_, k) => {
    const w = (som.at(-1) * k) / n; let i = 1;
    while (som[i] < w) i++;
    const f = (w - som[i - 1]) / (som[i] - som[i - 1] || 1);
    return [l[i - 1][0] + (l[i][0] - l[i - 1][0]) * f, l[i - 1][1] + (l[i][1] - l[i - 1][1]) * f];
  });
}

/** Lichaam als schijven [[x,y],...] op lengtes s; tekent de kanten die je van voren (vanaf -y) ziet. */
function lichaam(baan, schijven, hex, beeld) {
  const r = schijven.map(([s, p]) => p.map((q) => naarRuimte(baan, q, s))), vlak = [], n = r[0].length;
  for (let k = 0; k + 1 < r.length; k++) for (let i = 0; i < n; i++) {
    const a = r[k][i], b = r[k][(i + 1) % n], c = r[k + 1][(i + 1) % n], d = r[k + 1][i];
    const u = b.map((g, j) => g - a[j]), v = d.map((g, j) => g - a[j]);
    const nm = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], l = Math.hypot(...nm) || 1;
    if (nm[1] / l > -0.02) continue; // kijkt van ons af
    const licht = (-0.62 * nm[1] - 0.6 * nm[0] + 0.25 * nm[2]) / l;
    vlak.push({ y: a[1] + b[1] + c[1] + d[1], f: Math.round((0.62 + 0.62 * Math.max(0, licht)) * 20) / 20, p: [a, b, c, d] });
  }
  return '<g fill="currentColor" stroke="currentColor" stroke-width=".3">' + vlak.sort((a, b) => b.y - a.y).map((v) => {
    const k = kleur(hex, v.f);
    return `<path color="${k}" d="M${v.p.map((q) => beeld(q).map((g) => +g.toFixed(1)).join(' ')).join('L')}Z"/>`;
  }).join('') + '</g>';
}

const uit = [];
VORMEN.forEach((v, nr) => {
  const maat = v.maat.standaard, p = v.omtrek(maat), r = raster(p, 0.25), g = v.greep(maat);
  const X = (nr % KOL) * B, Y = TOP + Math.floor(nr / KOL) * H, stuk = [];
  stuk.push(`<rect x="8" y="8" width="${B - 16}" height="${H - 16}" rx="14" fill="#fff"/>`);
  stuk.push(`<text x="26" y="40" font-size="21" font-weight="700" fill="#1d2733">${nr + 1}. ${v.naam}</text>`);
  const soort = { recht: 'schuift recht', boog: `cirkelboog, straal ${v.baan.straal} mm`, schroef: `draait, 1 slag per ${v.baan.spoed} mm` }[v.baan.soort];
  stuk.push(`<text x="26" y="61" font-size="14" fill="#5b6876">${maat} mm, ${soort}</text>`);

  // doorsnede met vijf kokers
  const D = 2.35, cx = 318, cy = 98, op = ([x, y]) => [cx + x * D, cy - y * D];
  for (let i = 0; i < M.kokers; i++) {
    const a = i ? krimplijn(r, buiten(i)) : p, b = krimplijn(r, buiten(i) + M.wand);
    stuk.push(`<path fill-rule="evenodd" fill="${kleur(v.kleur, 0.75 + i * 0.17)}" d="${svgPad(verdeel(a, 160), op)}${svgPad(verdeel(b, 160), op)}"/>`);
  }
  // greep: buitenrand, holte, stootplaat
  const cx2 = 512, op2 = ([x, y]) => [cx2 + x * D * 0.85, cy - y * D * 0.85];
  if (g.stootplaat) stuk.push(`<path d="${svgPad(g.stootplaat.omtrek, op2)}" fill="#e8ecf0" stroke="#9aa7b4"/>`);
  stuk.push(`<path d="${svgPad(g.omtrek, op2)}" fill="${kleur(v.kleur, 0.62)}"/><path d="${svgPad(p, op2)}" fill="#fff"/>`);
  const nv = g.naamvlak, [nx, ny] = op2(nv.midden), nb = (nv.breedte / 2) * D * 0.85;
  stuk.push(`<path d="M${nx - nb} ${ny}H${nx + nb}" stroke="#d62839" stroke-width="3.5"/>`);

  // uitgeschoven, liggend; de boog wordt gekanteld zodat hij in het vak past
  const totaal = g.lengte + M.kokers * uitschuif + 36, S = (B - 100) / (totaal + 30);
  const hoek = v.baan.soort === 'boog' ? (totaal / v.baan.straal) / 2 : 0, x0 = 62;
  const y0 = v.baan.soort === 'boog' ? 224 : 246;
  const beeld = ([x, , z]) => { const c = Math.cos(hoek), s = Math.sin(hoek); return [x0 + (z * c - x * s) * S, y0 + (x * c + z * s) * S]; };
  const N = 34, stap = v.baan.soort === 'recht' ? 150 : v.baan.soort === 'boog' ? 30 : 15;
  for (let i = M.kokers - 1; i >= 0; i--) {
    const s0 = (i + 1) * uitschuif, sch = [], n = Math.ceil(M.koker / stap);
    for (let k = 0; k <= n; k++) { const z = (M.koker * k) / n; sch.push([s0 + z, verdeel(krimplijn(r, buiten(i) + helling * z), N)]); }
    if (i === M.kokers - 1) {
      const top = sch.at(-1)[1], [ax, ay] = (v.punt.naar || [0, 0]).map((a) => (a * maat) / 2);
      for (const [h, w] of v.punt.profiel.slice(1)) sch.push([s0 + M.koker + h, v.punt.soort === 'schaal' ? top.map(([x, y]) => [ax + (x - ax) * w, ay + (y - ay) * w]) : verdeel(krimplijn(r, buiten(i) + helling * M.koker + w), N)]);
    }
    stuk.push(lichaam(v.baan, sch, kleur(v.kleur, 1 + i * 0.1), beeld));
  }
  const donker = kleur(v.kleur, 0.55), go = verdeel(g.omtrek, 40), gm = kader(g.omtrek), mx = (gm.x0 + gm.x1) / 2;
  const groter = (e) => go.map(([x, y]) => { const l = Math.hypot(x - mx, y) || 1; return [x + ((x - mx) / l) * e, y + (y / l) * e]; });
  // knop: plat onderdeel, in beeld [x, z]
  const knop = g.knop.omtrek.map(([x, z]) => beeld(naarRuimte(g.buitenBaan, [mx + x, 0], z)));
  stuk.push(`<path d="${svgPad(knop)}" fill="${kleur(v.kleur, 0.8)}"/>`);
  const prof = g.profiel.filter(([z], i, l) => !i || z > l[i - 1][0]), schG = [];
  prof.forEach(([z, e], i) => {
    if (i && g.buitenBaan.soort === 'boog') { const [za, ea] = prof[i - 1]; for (let q = za + 12; q < z; q += 12) schG.push([q, groter(ea + ((e - ea) * (q - za)) / (z - za))]); }
    schG.push([z, groter(e)]);
  });
  stuk.push(lichaam(g.buitenBaan, schG, donker, beeld));
  if (g.stootplaat) {
    const q = verdeel(g.stootplaat.omtrek, 40), z = g.stootplaat.op;
    stuk.push(lichaam(g.buitenBaan, [[z, q], [z + g.stootplaat.dikte, q]], kleur(v.kleur, 0.9), beeld));
  }
  // naam op het naamvlak
  const h = letterhoogte(g, 'EMMA'), zm = (nv.van + nv.tot) / 2, [tx, ty] = beeld(naarRuimte(g.buitenBaan, nv.midden, zm));
  const draai = g.buitenBaan.soort === 'boog' ? ((hoek - zm / v.baan.straal) * 180) / Math.PI : 0;
  stuk.push(`<text transform="translate(${tx.toFixed(1)} ${ty.toFixed(1)}) rotate(${draai.toFixed(1)})" text-anchor="middle" dominant-baseline="central" font-size="${((h * S) / 0.72).toFixed(1)}" font-weight="700" letter-spacing="1" fill="#fff">EMMA</text>`);
  uit.push(`<g transform="translate(${X} ${Y})">${stuk.join('')}</g>`);
});

const W = KOL * B, HT = TOP + Math.ceil(VORMEN.length / KOL) * H + 12;
const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${HT}" width="${W}" height="${HT}" font-family="Segoe UI, Arial, sans-serif"><rect width="${W}" height="${HT}" fill="#e9edf1"/><text x="26" y="42" font-size="28" font-weight="700" fill="#1d2733">Flick Maker, vijftien vormen</text><text x="26" y="68" font-size="16" fill="#5b6876">Links de doorsnede met vijf kokers in elkaar, rechts de greep met stootplaat (rood: vlak voor de naam), onder de staf uitgeschoven. Getekend uit de vormgegevens, niet geprint.</text>${uit.join('\n')}</svg>`;
writeFileSync(new URL('./overzicht.svg', import.meta.url), svg);
console.log(`overzicht.svg, ${(svg.length / 1024).toFixed(0)} KB`);
