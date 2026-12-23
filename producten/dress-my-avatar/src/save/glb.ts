/** GLB uit elkaar halen en weer in elkaar zetten. Alles wat we niet kennen blijft staan zoals het was. */

const MAGIC = 0x46546c67; // "glTF"
const JSON_CHUNK = 0x4e4f534a;
const BIN_CHUNK = 0x004e4942;

// eslint-disable-next-line @typescript-eslint/no-explicit-any
export type Json = Record<string, any>;

export type Glb = {
  json: Json;
  bin: Uint8Array;
  /** Onbekende stukken achteraan het bestand. */
  rest: { type: number; data: Uint8Array }[];
};

export function readGlb(file: Uint8Array): Glb {
  const view = new DataView(file.buffer, file.byteOffset, file.byteLength);
  if (file.byteLength < 20 || view.getUint32(0, true) !== MAGIC) throw new Error("This is not a GLB or VRM file.");
  if (view.getUint32(4, true) !== 2) throw new Error("This file uses an old format (glTF 1). Please export it again.");

  let json: Json | undefined;
  let bin: Uint8Array | undefined;
  const rest: Glb["rest"] = [];
  const end = Math.min(view.getUint32(8, true), file.byteLength);
  for (let at = 12; at + 8 <= end; ) {
    const length = view.getUint32(at, true);
    const type = view.getUint32(at + 4, true);
    if (at + 8 + length > end) throw new Error("This file is damaged.");
    const data = file.subarray(at + 8, at + 8 + length);
    if (type === JSON_CHUNK && !json) json = JSON.parse(new TextDecoder().decode(data));
    else if (type === BIN_CHUNK && !bin) bin = data;
    else rest.push({ type, data });
    at += 8 + length;
  }
  if (!json) throw new Error("This file is damaged.");
  return { json, bin: bin ?? new Uint8Array(0), rest };
}

export function writeGlb({ json, bin, rest }: Glb): Uint8Array {
  const chunks = [
    { type: JSON_CHUNK, data: new TextEncoder().encode(JSON.stringify(json)), fill: 0x20 },
    { type: BIN_CHUNK, data: bin, fill: 0 },
    ...rest.map((chunk) => ({ ...chunk, fill: 0 })),
  ];
  const size = chunks.reduce((sum, { data }) => sum + 8 + pad(data.byteLength), 12);
  const out = new Uint8Array(size);
  const view = new DataView(out.buffer);
  view.setUint32(0, MAGIC, true);
  view.setUint32(4, 2, true);
  view.setUint32(8, size, true);
  let at = 12;
  for (const { type, data, fill } of chunks) {
    const length = pad(data.byteLength);
    view.setUint32(at, length, true);
    view.setUint32(at + 4, type, true);
    out.set(data, at + 8);
    out.fill(fill, at + 8 + data.byteLength, at + 8 + length);
    at += 8 + length;
  }
  return out;
}

export const pad = (length: number) => (length + 3) & ~3;

/** Zet nieuwe gegevens achter de bestaande, zodat alle oude verwijzingen blijven kloppen. */
export class Appender {
  private parts: Uint8Array[] = [];
  private length: number;
  private readonly glb: Glb;

  constructor(glb: Glb) {
    this.glb = glb;
    const { json, bin } = glb;
    json.buffers ??= [{ byteLength: 0 }];
    if (json.buffers[0].uri !== undefined) throw new Error("This avatar keeps its data in a separate file. Please use a single VRM file.");
    this.length = json.buffers[0].byteLength;
    if (this.length > bin.byteLength) throw new Error("This file is damaged.");
  }

  push(list: "accessors" | "images" | "materials" | "meshes" | "nodes" | "samplers" | "skins" | "textures" | "bufferViews", item: Json): number {
    return ((this.glb.json[list] ??= []) as Json[]).push(item) - 1;
  }

  view(data: Uint8Array, target?: number): number {
    const start = pad(this.length);
    this.parts.push(new Uint8Array(start - this.length), data);
    this.length = start + data.byteLength;
    return this.push("bufferViews", { buffer: 0, byteOffset: start, byteLength: data.byteLength, ...(target && { target }) });
  }

  accessor(data: Float32Array | Uint32Array | Uint16Array, type: "SCALAR" | "VEC2" | "VEC3" | "VEC4" | "MAT4", target?: number, bounds = false): number {
    const size = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4, MAT4: 16 }[type];
    const item: Json = {
      bufferView: this.view(new Uint8Array(data.buffer, data.byteOffset, data.byteLength), target),
      componentType: data instanceof Float32Array ? 5126 : data instanceof Uint32Array ? 5125 : 5123,
      count: data.length / size,
      type,
    };
    if (bounds) {
      item.min = new Array(size).fill(Infinity);
      item.max = new Array(size).fill(-Infinity);
      data.forEach((value, i) => {
        item.min[i % size] = Math.min(item.min[i % size], value);
        item.max[i % size] = Math.max(item.max[i % size], value);
      });
    }
    return this.push("accessors", item);
  }

  /** Leest een lijst hele getallen die al in het bestand stond. */
  integers(index: number): number[] {
    const { json, bin } = this.glb;
    const { bufferView, byteOffset = 0, componentType, count, sparse } = json.accessors[index];
    const size = ({ 5121: 1, 5123: 2, 5125: 4 } as Record<number, number>)[componentType];
    if (bufferView === undefined || sparse || !size) throw new Error("This file stores its shapes in a way we can't change.");
    const { byteOffset: start = 0, byteStride = size } = json.bufferViews[bufferView];
    const view = new DataView(bin.buffer, bin.byteOffset + start + byteOffset);
    return Array.from({ length: count }, (_, i) => {
      const at = i * byteStride;
      return size === 1 ? view.getUint8(at) : size === 2 ? view.getUint16(at, true) : view.getUint32(at, true);
    });
  }

  finish(): Uint8Array {
    const bin = new Uint8Array(pad(this.length));
    const before = this.glb.json.buffers[0].byteLength as number;
    bin.set(this.glb.bin.subarray(0, before));
    let at = before;
    for (const part of this.parts) {
      bin.set(part, at);
      at += part.byteLength;
    }
    this.glb.json.buffers[0].byteLength = this.length;
    return writeGlb({ ...this.glb, bin });
  }
}
