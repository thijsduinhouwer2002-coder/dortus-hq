// Alle vormen van Flick Maker. Elke vorm:
//   id, naam, en, kleur
//   maat    { min, standaard, max } in mm, grootste breedte of hoogte van de buitenste koker
//   omtrek(maat)          [[x, y], ...] in mm, tegen de klok in, gesloten zonder herhaald eindpunt
//   baan    recht, boog of schroef (zie schuiven.js)
//   punt    top van de binnenste koker: 'schaal' [hoogte, factor] rond `naar` (deel van de halve maat), of 'krimp' [hoogte, mm]
//   greep(maat, keuzes)   omtrek, profiel, naamvlak, stootplaat en knop (zie greep.js)
import rechteKling from './rechte-kling.js';
import sabel from './sabel.js';
import boogkling from './boogkling.js';
import hart from './hart.js';
import ster from './ster.js';
import kattenpoot from './kattenpoot.js';
import bliksem from './bliksem.js';
import roos from './roos.js';
import sneeuwvlok from './sneeuwvlok.js';
import toverstaf from './toverstaf.js';
import paraplu from './paraplu.js';
import potlood from './potlood.js';
import wortel from './wortel.js';
import vis from './vis.js';
import kaars from './kaars.js';

export const VORMEN = [rechteKling, sabel, boogkling, hart, ster, kattenpoot, bliksem, roos, sneeuwvlok, toverstaf, paraplu, potlood, wortel, vis, kaars];
export const vorm = (id) => VORMEN.find((v) => v.id === id);
export { letterhoogte } from './greep.js';

/** Wat niet kan schuiven, met de reden. */
export const AFGEVALLEN = [
  { naam: 'Golvende kling', reden: 'De kromming wisselt van kant. Opgeschoven past de golf niet meer in zichzelf.' },
  { naam: 'Sabel die naar de punt toe krommer wordt', reden: 'Alleen een vaste cirkelboog past op elke stand in zichzelf.' },
  { naam: 'Kling die naar de punt breder wordt', reden: 'Het brede stuk kan niet door de smallere mond van de koker eronder.' },
  { naam: 'Bliksem die in de lengte zigzagt', reden: 'Een knik in de lengte loopt vast. Daarom is de bliksem hier de doorsnede.' },
  { naam: 'Open paraplu, vis of wortel van opzij', reden: 'Die worden langs de lengte dikker en dunner. Als doorsnede kan het wel.' },
  { naam: 'Sneeuwvlok met dunne takken', reden: 'Een holle koker met spelingen past niet in takken van een paar mm. Daarom brede armen.' },
];
