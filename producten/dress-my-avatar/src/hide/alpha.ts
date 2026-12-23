import type { Material, Surface } from "../model";

/** Hoe dicht de stof is op een plek van een driehoek: `v` en `w` zijn de aandelen van de tweede en derde hoek. */
export type Solid = (triangle: number, v: number, w: number) => boolean;

type Mask = { width: number; height: number; alpha: Uint8Array };

/**
 * Kant, scheuren en franjes staan vaak alleen als doorzichtige plekken in het plaatje. Daar kijk je dwars door de stof.
 * Een plaatje dat we niet kunnen lezen telt als overal doorzichtig: liever huid te veel laten staan dan een gat maken.
 */
export async function solidity({ indices, uvs }: Surface, { alpha, color, image }: Material, masks: Map<Uint8Array, Promise<Mask | "solid" | "unknown">>): Promise<Solid | "solid" | "unknown"> {
  if (alpha === "opaque") return "solid";
  const least = alpha === "mask" ? 0.5 : 0.98;
  if (color[3] < least) return () => false;
  if (!image) return "solid";
  let reading = masks.get(image.data);
  if (!reading) masks.set(image.data, (reading = readAlpha(image.data)));
  const mask = await reading;
  if (typeof mask === "string") return mask;
  if (uvs.length === 0) return "unknown";
  const { width, height, alpha: values } = mask;
  const wrap = (value: number, size: number) => Math.min(size - 1, Math.floor((value - Math.floor(value)) * size));
  return (triangle, v, w) => {
    const [a, b, c] = [indices[triangle * 3]! * 2, indices[triangle * 3 + 1]! * 2, indices[triangle * 3 + 2]! * 2] as const;
    const u = 1 - v - w;
    const x = wrap(uvs[a]! * u + uvs[b]! * v + uvs[c]! * w, width);
    const y = wrap(uvs[a + 1]! * u + uvs[b + 1]! * v + uvs[c + 1]! * w, height);
    return (values[y * width + x]! / 255) * color[3] >= least;
  };
}

/** Leest alleen de doorzichtigheid uit een PNG. Werkt overal hetzelfde: in de pagina, in een rekenwerker en in de tests. */
export async function readAlpha(file: Uint8Array): Promise<Mask | "solid" | "unknown"> {
  if (file[0] === 0xff && file[1] === 0xd8) return "solid"; // JPG kent geen doorzichtigheid.
  const view = new DataView(file.buffer, file.byteOffset, file.byteLength);
  if (file.length < 33 || view.getUint32(0) !== 0x89504e47) return "unknown";
  const width = view.getUint32(16), height = view.getUint32(20);
  const [depth, type, , , interlaced] = file.subarray(24, 29);
  const parts: Uint8Array[] = [];
  let clear: Uint8Array | undefined;
  for (let at = 8; at + 12 <= file.length; ) {
    const length = view.getUint32(at), name = view.getUint32(at + 4);
    const data = file.subarray(at + 8, at + 8 + length);
    if (name === 0x49444154) parts.push(data); // IDAT
    if (name === 0x74524e53) clear = data; // tRNS
    at += 12 + length;
  }
  if ((type === 0 || type === 2 || type === 3) && !clear) return "solid";
  const channels = { 3: 1, 4: 2, 6: 4 }[type!];
  if (!channels || depth !== 8 || interlaced) return "unknown";

  let raw: Uint8Array;
  try {
    const stream = new Blob(parts.map((part) => part.slice())).stream().pipeThrough(new DecompressionStream("deflate"));
    raw = new Uint8Array(await new Response(stream).arrayBuffer());
  } catch {
    return "unknown";
  }
  const row = width * channels;
  if (raw.length < (row + 1) * height) return "unknown";
  const alpha = new Uint8Array(width * height);
  // Elke regel is opgeslagen als verschil met de pixel links en de regel erboven. Kanalen staan los van elkaar.
  let above = new Uint8Array(width), here = new Uint8Array(width);
  for (let y = 0; y < height; y++) {
    const start = y * (row + 1), filter = raw[start]!;
    for (let x = 0; x < width; x++) {
      const value = raw[start + 1 + x * channels + channels - 1]!;
      const left = x > 0 ? here[x - 1]! : 0, up = above[x]!, corner = x > 0 ? above[x - 1]! : 0;
      here[x] = value + (filter === 0 ? 0 : filter === 1 ? left : filter === 2 ? up : filter === 3 ? (left + up) >> 1 : paeth(left, up, corner));
    }
    if (type === 3) for (let x = 0; x < width; x++) alpha[y * width + x] = clear![here[x]!] ?? 255;
    else alpha.set(here, y * width);
    [above, here] = [here, above];
  }
  return { width, height, alpha };
}

function paeth(a: number, b: number, c: number): number {
  const p = a + b - c;
  const pa = Math.abs(p - a), pb = Math.abs(p - b), pc = Math.abs(p - c);
  return pa <= pb && pa <= pc ? a : pb <= pc ? b : c;
}
