/** Een klein zip-bestand maken met wat de browser zelf al kan. Een 3MF is een zip met een andere naam. */

const CRC_TABLE = Uint32Array.from({ length: 256 }, (_, n) => {
  let c = n;
  for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  return c;
});

function crc32(data: Uint8Array): number {
  let crc = 0xffffffff;
  for (const byte of data) crc = CRC_TABLE[(crc ^ byte) & 0xff]! ^ (crc >>> 8);
  return (crc ^ 0xffffffff) >>> 0;
}

async function deflate(data: Uint8Array<ArrayBuffer>): Promise<Uint8Array<ArrayBuffer>> {
  const stream = new Blob([data]).stream().pipeThrough(new CompressionStream("deflate-raw"));
  return new Uint8Array(await new Response(stream).arrayBuffer());
}

const VERSION = 20;
const UTF8_NAMES = 0x0800;
const DEFLATE = 8;
/** 1 januari 1980, de vroegste datum in een zip. Zo geeft hetzelfde model altijd hetzelfde bestand. */
const DATE = 0x0021;

export async function zip(files: { path: string; text: string }[], type: string): Promise<Blob> {
  const encoder = new TextEncoder();
  const body: Uint8Array<ArrayBuffer>[] = [];
  const directory: Uint8Array<ArrayBuffer>[] = [];
  let offset = 0;
  let directorySize = 0;

  for (const { path, text } of files) {
    const name = encoder.encode(path);
    const data = encoder.encode(text);
    const packed = await deflate(data);

    // Deze 26 bytes staan zowel voor het bestand zelf als in de inhoudsopgave achterin.
    const shared = new DataView(new ArrayBuffer(26));
    shared.setUint16(0, VERSION, true);
    shared.setUint16(2, UTF8_NAMES, true);
    shared.setUint16(4, DEFLATE, true);
    shared.setUint16(8, DATE, true);
    shared.setUint32(10, crc32(data), true);
    shared.setUint32(14, packed.length, true);
    shared.setUint32(18, data.length, true);
    shared.setUint16(22, name.length, true);
    const sharedBytes = new Uint8Array(shared.buffer);

    const local = new Uint8Array(30 + name.length);
    new DataView(local.buffer).setUint32(0, 0x04034b50, true);
    local.set(sharedBytes, 4);
    local.set(name, 30);

    const entry = new Uint8Array(46 + name.length);
    const entryView = new DataView(entry.buffer);
    entryView.setUint32(0, 0x02014b50, true);
    entryView.setUint16(4, VERSION, true);
    entry.set(sharedBytes, 6);
    entryView.setUint32(42, offset, true);
    entry.set(name, 46);

    body.push(local, packed);
    directory.push(entry);
    offset += local.length + packed.length;
    directorySize += entry.length;
  }

  const end = new DataView(new ArrayBuffer(22));
  end.setUint32(0, 0x06054b50, true);
  end.setUint16(8, files.length, true);
  end.setUint16(10, files.length, true);
  end.setUint32(12, directorySize, true);
  end.setUint32(16, offset, true);

  return new Blob([...body, ...directory, end], { type });
}
