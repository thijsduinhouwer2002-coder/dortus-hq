// 3MF met losse onderdelen, namen en kleuren. Waarom het bestand er zo uitziet, met bronregels: LEESMIJ.md.
import { bereidVoor, ExportFout, omvang } from './net.js';
import { maakZip, leesZip } from './zip.js';

export const MIME_3MF = 'model/3mf';
const KERN = 'http://schemas.microsoft.com/3dmanufacturing/core/2015/02';
const MATERIAAL = 'http://schemas.microsoft.com/3dmanufacturing/material/2015/02';
const KOP = '<?xml version="1.0" encoding="UTF-8"?>\n';
const STANDAARDKLEUREN = ['#1F6FEB', '#F2F2F2'];
const MAX_KLEUREN = 16;
const INSTELLINGEN = 'Metadata/model_settings.config';

const veilig = (s) => String(s).toWellFormed().replace(/[\u0000-\u001f\u007f\ufffe\uffff]+/g, ' ').trim()
  .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

/** Kortste schrijfwijze die precies hetzelfde 32-bits getal teruggeeft. */
function getal(x) {
  for (let p = 6; p < 9; p++) { const s = Number(x.toPrecision(p)); if (Math.fround(s) === x) return String(s); }
  return String(Number(x.toPrecision(9)));
}

function kleur(k, naam) {
  if (!/^#[0-9a-f]{6}$/i.test(k)) throw new ExportFout([`"${naam}": kleur moet als #RRGGBB.`]);
  return k.toUpperCase();
}

/**
 * delen: [{ naam, driehoeken, kleur? }] in mm. Geeft de bytes van het 3MF-bestand.
 * opties.titel: naam van het geheel. opties.kleuren: een kleur per deel, op volgorde (gaat voor deel.kleur).
 * Elke kleur wordt een filament; het eerste deel krijgt filament 1.
 */
export async function naar3MF(delen, { titel = 'Flick Maker', kleuren = [] } = {}) {
  const netten = bereidVoor(delen), gezien = new Map(), bekend = new Map();
  const onderdelen = netten.map((d, i) => {
    const k = kleur(kleuren[i] ?? d.kleur ?? STANDAARDKLEUREN[i % 2], d.naam);
    if (!gezien.has(k)) gezien.set(k, gezien.size + 1);
    const n = (bekend.get(d.naam) ?? 0) + 1;
    bekend.set(d.naam, n);
    return { ...d, naam: veilig(n > 1 ? `${d.naam} ${n}` : d.naam) || `deel ${i + 1}`, filament: gezien.get(k) };
  });
  if (gezien.size > MAX_KLEUREN) throw new ExportFout([`Hooguit ${MAX_KLEUREN} kleuren, dit zijn er ${gezien.size}.`]);
  const K = gezien.size, geheel = K + onderdelen.length + 1, naam = veilig(titel) || 'Flick Maker';
  // alleen verschuiven, en alleen in <item>: de punten in het bestand blijven de punten van het ontwerp
  const { lo } = omvang(onderdelen.flatMap((d) => [d.keuring.lo, d.keuring.hi]));
  const plek = lo.map((x, i) => getal(Math.fround((i < 2 ? 10 : 0) - x)));

  const x = [KOP, `<model unit="millimeter" xml:lang="en-US" xmlns="${KERN}" xmlns:m="${MATERIAAL}">\n`,
    ` <metadata name="Title">${naam}</metadata>\n <metadata name="Application">Flick Maker</metadata>\n <resources>\n`];
  // een groep per kleur: OrcaSlicer onthoudt van elke groep maar een kleur
  for (const [k, nr] of gezien) x.push(`  <m:colorgroup id="${nr}"><m:color color="${k}FF"/></m:colorgroup>\n`);
  onderdelen.forEach((d, i) => {
    x.push(`  <object id="${K + i + 1}" type="model" name="${d.naam}" pid="${d.filament}" pindex="0">\n   <mesh>\n    <vertices>\n`);
    for (const p of d.punten) x.push(`     <vertex x="${getal(p[0])}" y="${getal(p[1])}" z="${getal(p[2])}"/>\n`);
    x.push('    </vertices>\n    <triangles>\n');
    for (const t of d.vlakken) x.push(`     <triangle v1="${t[0]}" v2="${t[1]}" v3="${t[2]}"/>\n`);
    x.push('    </triangles>\n   </mesh>\n  </object>\n');
  });
  // een geheel met onderdelen: zo blijven ze op hun plek in elkaar staan en kun je per deel een filament kiezen
  x.push(`  <object id="${geheel}" type="model" name="${naam}">\n   <components>\n`);
  onderdelen.forEach((_, i) => x.push(`    <component objectid="${K + i + 1}"/>\n`));
  x.push('   </components>\n  </object>\n </resources>\n <build>\n',
    `  <item objectid="${geheel}" transform="1 0 0 0 1 0 0 0 1 ${plek.join(' ')}"/>\n </build>\n</model>\n`);

  const s = [KOP, `<config>\n <object id="${geheel}">\n  <metadata key="name" value="${naam}"/>\n  <metadata key="extruder" value="1"/>\n`];
  onderdelen.forEach((d, i) => s.push(`  <part id="${K + i + 1}" subtype="normal_part">\n   <metadata key="name" value="${d.naam}"/>\n   <metadata key="extruder" value="${d.filament}"/>\n  </part>\n`));
  s.push(' </object>\n</config>\n');

  return maakZip([
    { naam: '[Content_Types].xml', tekst: `${KOP}<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
 <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
 <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
 <Default Extension="config" ContentType="application/xml"/>
</Types>\n` },
    { naam: '_rels/.rels', tekst: `${KOP}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
 <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>\n` },
    { naam: '3D/3dmodel.model', tekst: x.join('') },
    { naam: INSTELLINGEN, tekst: s.join('') },
  ]);
}

// ---------- teruglezen (voor de toets, en om na het opslaan te controleren) ----------
const los = (s) => s.replace(/&(lt|gt|quot|apos|amp);/g, (_, n) => ({ lt: '<', gt: '>', quot: '"', apos: "'", amp: '&' })[n]);

/** Strenge kleine xml-lezer: loopt alle labels langs en gooit een fout als er iets niet sluit. */
function loopXML(tekst, open) {
  const stapel = [], label = /<(?:\?xml[^>]*\?|(\/?)([\w:.-]+)((?:\s+[\w:.-]+="[^"<]*")*)\s*(\/?))>/y;
  let i = 0, hoofd = 0;
  while (i < tekst.length) {
    const w = tekst.indexOf('<', i), tussen = tekst.slice(i, w < 0 ? undefined : w);
    if (/&(?!(?:lt|gt|quot|apos|amp);)/.test(tussen) || (!stapel.length && tussen.trim())) throw new Error('XML: tekst op een verkeerde plek.');
    if (w < 0) break;
    label.lastIndex = w;
    const m = label.exec(tekst);
    if (!m) throw new Error(`XML: fout label bij teken ${w}.`);
    i = label.lastIndex;
    if (!m[2]) { if (w) throw new Error('XML: kop niet vooraan.'); continue; }
    if (m[1]) { if (stapel.pop() !== m[2]) throw new Error(`XML: </${m[2]}> sluit niets.`); continue; }
    const a = {};
    for (const [, k, v] of m[3].matchAll(/([\w:.-]+)="([^"]*)"/g)) {
      if (k in a || /&(?!(?:lt|gt|quot|apos|amp);)/.test(v)) throw new Error(`XML: fout kenmerk ${k}.`);
      a[k] = los(v);
    }
    if (!stapel.length && hoofd++) throw new Error('XML: meer dan een hoofdlabel.');
    open(m[2], a, stapel);
    if (!m[4]) stapel.push(m[2]);
  }
  if (stapel.length || !hoofd) throw new Error('XML: niet alles is gesloten.');
}

/** Leest een 3MF van onszelf terug: { titel, eenheid, plek, delen: [{ naam, kleur, filament, driehoeken }] }. */
export async function lees3MF(bytes) {
  const zip = await leesZip(bytes);
  for (const n of ['[Content_Types].xml', '_rels/.rels']) { if (!zip.has(n)) throw new Error(`3MF: ${n} ontbreekt.`); loopXML(zip.get(n), () => {}); }
  const groep = new Map(), ding = new Map(), bouw = [], inst = new Map();
  let eenheid, g, o;
  loopXML(zip.get('3D/3dmodel.model') ?? '', (n, a) => {
    if (n === 'model') eenheid = a.unit;
    else if (n === 'm:colorgroup') groep.set(a.id, g = []);
    else if (n === 'm:color') g.push(a.color);
    else if (n === 'object') { if (ding.has(a.id) || groep.has(a.id)) throw new Error('3MF: nummer dubbel.'); ding.set(a.id, o = { ...a, p: [], t: [], c: [] }); }
    else if (n === 'vertex') o.p.push([a.x, a.y, a.z].map((q) => Math.fround(Number(q))));
    else if (n === 'triangle') o.t.push([a.v1, a.v2, a.v3].map(Number));
    else if (n === 'component') { if (!ding.has(a.objectid)) throw new Error('3MF: onderdeel bestaat niet.'); o.c.push(a.objectid); }
    else if (n === 'item') bouw.push(a);
  });
  let deel;
  loopXML(zip.get(INSTELLINGEN) ?? '', (n, a, stapel) => {
    if (n === 'object') deel = null;
    else if (n === 'part') inst.set(a.id, deel = {});
    else if (n === 'metadata' && deel && stapel.at(-1) === 'part') deel[a.key] = a.value;
  });
  if (bouw.length !== 1) throw new Error('3MF: er hoort een geheel op de plaat te staan.');
  const geheel = ding.get(bouw[0].objectid);
  return {
    titel: geheel.name, eenheid, plek: bouw[0].transform.split(' ').slice(9).map(Number),
    delen: geheel.c.map((id) => {
      const d = ding.get(id), s = inst.get(id);
      if (d.t.some((t) => t.some((i) => !d.p[i]))) throw new Error('3MF: vlak wijst naar een punt dat er niet is.');
      return {
        naam: d.name, kleur: groep.get(d.pid)[Number(d.pindex)].slice(0, 7), filament: Number(s.extruder), naamInstelling: s.name,
        groep: Number(d.pid), driehoeken: d.t.flatMap((t) => t.map((i) => d.p[i])),
      };
    }),
  };
}
