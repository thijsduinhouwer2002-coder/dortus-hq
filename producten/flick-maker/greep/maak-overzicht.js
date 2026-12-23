// Tekent overzicht.png: alle grepen met ingeschoven kling. node maak-overzicht.js [cel] [bestand] [hand]
import { writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { ontwerp } from '../kern/index.js';
import { naamStreken, afstandTotStreken } from '../kern/letters.js';
import { maakGreep, kokerUit, GREPEN } from './index.js';
import { Doek } from './teken.js';

const cel = Number(process.argv[2] ?? 0.5), uit = process.argv[3] ?? fileURLToPath(new URL('./overzicht.png', import.meta.url)), hand = process.argv[4] ?? 'volwassen';
const NAMEN = { ridder: 'SAM', katana: 'YUKI', piraat: 'FINN', elf: 'LUNA', hart: 'NOOR', bot: 'REX', kristal: 'MILA', raket: 'NOAH' };
const kern = ontwerp({ vorm: 'kling', ...(hand === 'kind' ? { lengte: 450, schalen: 4 } : { lengte: 600, schalen: 5 }), naam: '' }), koker = kokerUit(kern);
const B = 760, H = 1500, K = 3.3, doek = new Doek(B * 4, H * 2, [247, 245, 240]);
// schuin van links voor, iets van boven
const dr = 0.34, kn = 0.2, c = Math.cos(dr), s = Math.sin(dr), ck = Math.cos(kn), sk = Math.sin(kn);
Object.keys(GREPEN).forEach((stijl, i) => {
  const t0 = Date.now(), g = maakGreep({ stijl, hand, naam: NAMEN[stijl], koker, cel });
  console.log(stijl, JSON.stringify(g.maten, (k, v) => (typeof v === 'number' ? Math.round(v * 10) / 10 : v)), g.delen[0].driehoeken.length / 3, 'driehoeken', Date.now() - t0, 'ms');
  const X = B * (i % 4) + B / 2, Y = H * Math.floor(i / 4) + H - 235;
  const kijk = ([x, y, z]) => { const u = x * c - y * s, v = x * s + y * c, w = z; return [X + u * K, Y - (w * ck - v * sk * -1 * -1) * K, (-v * ck + w * sk) * K]; };
  doek.net(g.delen[0].driehoeken.map(g.naarHand), g.kleur, kijk);
  const kling = kern.delen.slice(0, kern.instellingen.schalen).map((d, k) => d.driehoeken.map(([x, y, z]) => [x - koker.midden[0], y - koker.midden[1], z + g.bodem + (k ? k * 26 : 0)]));
  kling.forEach((d, k) => doek.net(d, stijl === 'raket' ? [252, 206 - k * 30, 64 - k * 6] : [214, 218, 224], kijk)); // raket: de kling is de vlam
});
doek.diepteschaduw();
Object.keys(GREPEN).forEach((stijl, i) => { const p = naamStreken(GREPEN[stijl].naam), k = 3.6; doek.streken(p, B * (i % 4) + B / 2 - (p.breedte * k) / 2, H * Math.floor(i / 4) + H - 40, k, 3.2, [40, 40, 48], afstandTotStreken); });
writeFileSync(uit, doek.png(2));
