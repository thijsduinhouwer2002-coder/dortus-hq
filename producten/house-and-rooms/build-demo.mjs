// Zet de demo klaar voor de site: node build-demo.mjs /pad/naar/dortus/house-and-rooms
import fs from 'node:fs/promises';
import path from 'node:path';
const out = process.argv[2];
if (!out) throw new Error('Geef de map van de pagina op.');
const read = (f) => fs.readFile(new URL(f, import.meta.url), 'utf8');
// Alles in een bestand: de site stuurt dan maar een script, en .mjs-bestanden zijn niet nodig.
const part = (src) => src.replace(/^import .*$/gm, '').replace(/^export (async )?(function|const)/gm, '$1$2');
const mod = async (name, src, deps) => `const ${name} = (() => {\n${deps}${part(src)}\nreturn { ${[...src.matchAll(/^export (?:async )?(?:function|const) (\w+)/gm)].map((m) => m[1]).join(', ')} };\n})();\n`;
const js = '// Gemaakt door build-demo.mjs in dortus-hq/producten/house-and-rooms. Niet met de hand wijzigen.\n'
  + await mod('I', await read('ics.mjs'), '')
  + await mod('E', await read('engine.mjs'), 'const { parseIcs, buildIcs, nightsBetween, localDate, addDays } = I;\n')
  + await mod('S', await read('sim.mjs'), 'const { nightsBetween, parseIcs } = I;\nconst { ranges } = E;\n')
  + 'const { addDays } = I;\n' + part(await read('web/demo.js'));
await fs.writeFile(path.join(out, 'demo.js'), js);
await fs.writeFile(path.join(out, 'demo.css'), await read('web/demo.css'));
