import { mkdirSync, writeFileSync } from 'node:fs';
import { ontwerp } from '../kern/ontwerp.js';
import { naarSTL, naar3MF } from './index.js';

export const VOORBEELD = { naam: 'Emma' };
export const KLEUREN = ['#1F6FEB', '#F2F2F2', '#F5B301'];
/** Greep en dop blauw, de schalen om en om wit en geel. */
export const inKleur = (delen) => delen.map((d, i) => ({ ...d, kleur: i === 0 || d.soort === 'dop' ? KLEUREN[0] : KLEUREN[1 + ((i - 1) % 2)] }));

if (process.argv[1]?.endsWith('maak-voorbeelden.js')) {
  const map = new URL('./voorbeelden/', import.meta.url), { delen } = ontwerp(VOORBEELD);
  mkdirSync(map, { recursive: true });
  writeFileSync(new URL('flick-emma.stl', map), naarSTL(delen));
  writeFileSync(new URL('flick-emma-3-kleuren.3mf', map), await naar3MF(inKleur(delen), { titel: 'Flick Emma' }));
  console.log(`2 bestanden in voorbeelden/, ${delen.length} delen`);
}
