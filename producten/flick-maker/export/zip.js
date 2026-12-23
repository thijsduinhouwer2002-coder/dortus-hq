// Klein zip-gereedschap, eigen code. Inpakken doet de browser zelf (CompressionStream, ook in Node).
const TABEL = Uint32Array.from({ length: 256 }, (_, n) => { for (let k = 0; k < 8; k++) n = n & 1 ? 0xedb88320 ^ (n >>> 1) : n >>> 1; return n >>> 0; });
export function crc32(b) {
  let c = 0xffffffff;
  for (let i = 0; i < b.length; i++) c = TABEL[(c ^ b[i]) & 255] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}

const door = async (bytes, stroom) => new Uint8Array(await new Response(new Blob([bytes]).stream().pipeThrough(stroom)).arrayBuffer());

/** bestanden: [{ naam (gewone letters), tekst }]. Kan de browser niet inpakken, dan gaat het er onverpakt in. */
export async function maakZip(bestanden) {
  const stukken = [], lijst = [], enc = new TextEncoder();
  let plek = 0;
  for (const { naam, tekst } of bestanden) {
    const ruw = enc.encode(tekst), n = enc.encode(naam);
    let data = ruw, soort = 0;
    try { const klein = await door(ruw, new CompressionStream('deflate-raw')); if (klein.length < ruw.length) { data = klein; soort = 8; } } catch { /* oude browser */ }
    const kop = new DataView(new ArrayBuffer(26));
    // versie, vlag, soort, tijd, datum (vast op 1 jan 1980, zodat hetzelfde ontwerp hetzelfde bestand geeft)
    [[0, 20], [2, 0], [4, soort], [6, 0], [8, 33]].forEach(([o, x]) => kop.setUint16(o, x, true));
    kop.setUint32(10, crc32(ruw), true); kop.setUint32(14, data.length, true); kop.setUint32(18, ruw.length, true);
    kop.setUint16(22, n.length, true); kop.setUint16(24, 0, true);
    const k = new Uint8Array(kop.buffer);
    lijst.push({ k, n, plek });
    stukken.push(Uint8Array.of(0x50, 0x4b, 3, 4), k, n, data);
    plek += 30 + n.length + data.length;
  }
  const begin = plek;
  for (const { k, n, plek: p } of lijst) {
    const staart = new DataView(new ArrayBuffer(14)); staart.setUint32(10, p, true);
    stukken.push(Uint8Array.of(0x50, 0x4b, 1, 2, 20, 0), k, new Uint8Array(staart.buffer), n);
    plek += 46 + n.length;
  }
  const eind = new DataView(new ArrayBuffer(22));
  eind.setUint32(0, 0x06054b50, true); eind.setUint16(8, lijst.length, true); eind.setUint16(10, lijst.length, true);
  eind.setUint32(12, plek - begin, true); eind.setUint32(16, begin, true);
  stukken.push(new Uint8Array(eind.buffer));
  const uit = new Uint8Array(plek + 22);
  let o = 0;
  for (const s of stukken) { uit.set(s, o); o += s.length; }
  return uit;
}

/** Zip openen en elk bestand op lengte en controlegetal nakijken. Geeft Map naam -> tekst. */
export async function leesZip(bytes) {
  const v = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength), dec = new TextDecoder('utf-8', { fatal: true });
  const e = bytes.length - 22;
  if (e < 0 || v.getUint32(e, true) !== 0x06054b50) throw new Error('Geen geldig zip-bestand.');
  const uit = new Map();
  let o = v.getUint32(e + 16, true);
  for (let i = v.getUint16(e + 10, true); i > 0; i--) {
    if (v.getUint32(o, true) !== 0x02014b50) throw new Error('De inhoudslijst van de zip klopt niet.');
    const soort = v.getUint16(o + 10, true), crc = v.getUint32(o + 16, true), klein = v.getUint32(o + 20, true), groot = v.getUint32(o + 24, true);
    const nl = v.getUint16(o + 28, true), p = v.getUint32(o + 42, true), naam = dec.decode(bytes.subarray(o + 46, o + 46 + nl));
    if (v.getUint32(p, true) !== 0x04034b50) throw new Error(`Zip: "${naam}" staat niet op zijn plek.`);
    const d = p + 30 + v.getUint16(p + 26, true) + v.getUint16(p + 28, true);
    let data = bytes.subarray(d, d + klein);
    if (soort === 8) data = await door(data, new DecompressionStream('deflate-raw'));
    else if (soort) throw new Error('Zip: onbekende manier van inpakken.');
    if (data.length !== groot || crc32(data) !== crc) throw new Error(`Zip: "${naam}" is beschadigd.`);
    uit.set(naam, dec.decode(data));
    o += 46 + nl + v.getUint16(o + 30, true) + v.getUint16(o + 32, true);
  }
  return uit;
}
