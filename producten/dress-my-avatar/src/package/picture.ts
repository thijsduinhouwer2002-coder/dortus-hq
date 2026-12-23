import { TGALoader } from "three/addons/loaders/TGALoader.js";
import type { Picture } from "../model";

/** VRM kent alleen PNG en JPG. TGA en PSD zetten we om naar PNG. Lukt dat niet, dan komt er niets terug. */
export async function toPicture(data: Uint8Array): Promise<Picture | undefined> {
  const starts = (...bytes: number[]) => bytes.every((byte, i) => data[i] === byte);
  if (starts(0x89, 0x50, 0x4e, 0x47)) return { mime: "image/png", data: data.slice() };
  if (starts(0xff, 0xd8, 0xff)) return { mime: "image/jpeg", data: data.slice() };
  try {
    if (starts(0x38, 0x42, 0x50, 0x53)) {
      const { width, height, pixels } = readPsd(data);
      return { mime: "image/png", data: await writePng(width, height, pixels) };
    }
    // TGA heeft geen herkenbaar begin, dus die komt als laatste.
    const { width, height, data: pixels } = new TGALoader().parse(data.slice().buffer) as { width: number; height: number; data: Uint8Array };
    if (!(width > 0 && height > 0 && pixels?.length === width * height * 4)) return undefined;
    return { mime: "image/png", data: await writePng(width, height, pixels) };
  } catch {
    return undefined;
  }
}

type Raw = { width: number; height: number; pixels: Uint8Array };

/** Leest alleen het samengevoegde plaatje achter in een PSD, niet de lagen. */
export function readPsd(data: Uint8Array): Raw {
  const view = new DataView(data.buffer, data.byteOffset, data.byteLength);
  const channels = view.getUint16(12), height = view.getUint32(14), width = view.getUint32(18);
  const depth = view.getUint16(22), mode = view.getUint16(24);
  if (depth !== 8 || mode !== 3 || channels < 3) throw new Error("Only 8 bit RGB pictures.");
  let at = 26;
  let transparent = false;
  for (let part = 0; part < 3; part++) {
    const size = view.getUint32(at);
    // Een negatief aantal lagen betekent: het vierde kanaal is doorzichtigheid en geen masker.
    if (part === 2 && size > 6 && view.getUint32(at + 4) > 2) transparent = view.getInt16(at + 8) < 0;
    at += 4 + size;
  }
  const packed = view.getUint16(at);
  if (packed > 1) throw new Error("Unknown compression.");
  at += 2;
  const area = width * height;
  const pixels = new Uint8Array(area * 4).fill(255);
  const used = transparent && channels > 3 ? 4 : 3;
  let rows = at;
  if (packed === 1) at += channels * height * 2;
  for (let channel = 0; channel < used; channel++) {
    let to = channel;
    if (packed === 0) {
      for (let i = 0; i < area; i++, to += 4) pixels[to] = data[at++]!;
      continue;
    }
    for (let y = 0; y < height; y++, rows += 2) {
      const end = at + view.getUint16(rows);
      while (at < end) {
        const n = view.getInt8(at++);
        if (n >= 0) for (let i = 0; i <= n; i++, to += 4) pixels[to] = data[at++]!;
        else if (n !== -128) {
          const value = data[at++]!;
          for (let i = 0; i < 1 - n; i++, to += 4) pixels[to] = value;
        }
      }
    }
  }
  return { width, height, pixels };
}

export async function writePng(width: number, height: number, pixels: ArrayLike<number>): Promise<Uint8Array> {
  const row = width * 4;
  const lines = new Uint8Array((row + 1) * height);
  for (let y = 0; y < height; y++) for (let x = 0; x < row; x++) lines[y * (row + 1) + 1 + x] = pixels[y * row + x]!;
  const packed = new Uint8Array(await new Response(new Blob([lines]).stream().pipeThrough(new CompressionStream("deflate"))).arrayBuffer());
  const header = new Uint8Array(13);
  const view = new DataView(header.buffer);
  view.setUint32(0, width);
  view.setUint32(4, height);
  header.set([8, 6, 0, 0, 0], 8);
  const parts = [Uint8Array.of(0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a), chunk("IHDR", header), chunk("IDAT", packed), chunk("IEND", new Uint8Array())];
  const out = new Uint8Array(parts.reduce((sum, part) => sum + part.length, 0));
  let at = 0;
  for (const part of parts) {
    out.set(part, at);
    at += part.length;
  }
  return out;
}

function chunk(name: string, data: Uint8Array): Uint8Array {
  const out = new Uint8Array(data.length + 12);
  const view = new DataView(out.buffer);
  view.setUint32(0, data.length);
  out.set(new TextEncoder().encode(name), 4);
  out.set(data, 8);
  let sum = 0xffffffff;
  for (let i = 4; i < data.length + 8; i++) {
    sum ^= out[i]!;
    for (let k = 0; k < 8; k++) sum = sum & 1 ? (sum >>> 1) ^ 0xedb88320 : sum >>> 1;
  }
  view.setUint32(data.length + 8, (sum ^ 0xffffffff) >>> 0);
  return out;
}
