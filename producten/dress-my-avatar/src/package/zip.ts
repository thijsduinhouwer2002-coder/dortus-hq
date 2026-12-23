/** Winkels leveren een pakket vaak in een zip. Geeft de bestanden erin waarvan de naam door `wanted` komt. */
export async function openZip(file: Uint8Array, wanted: (name: string) => boolean): Promise<{ name: string; data: Uint8Array }[]> {
  const view = new DataView(file.buffer, file.byteOffset, file.byteLength);
  let end = file.length - 22;
  while (end >= 0 && view.getUint32(end, true) !== 0x06054b50) end--;
  if (end < 0) throw new Error("This zip file is damaged. Try to download it again.");
  const found: { name: string; data: Uint8Array }[] = [];
  let at = view.getUint32(end + 16, true);
  for (let i = view.getUint16(end + 10, true); i > 0; i--) {
    if (at + 46 > file.length || view.getUint32(at, true) !== 0x02014b50) throw new Error("This zip file is damaged. Try to download it again.");
    const flags = view.getUint16(at + 8, true), method = view.getUint16(at + 10, true), size = view.getUint32(at + 20, true);
    const nameSize = view.getUint16(at + 28, true), start = view.getUint32(at + 42, true);
    const name = new TextDecoder().decode(file.subarray(at + 46, at + 46 + nameSize));
    at += 46 + nameSize + view.getUint16(at + 30, true) + view.getUint16(at + 32, true);
    if (!wanted(name)) continue;
    if (flags & 1) throw new Error("This zip file has a password. Unpack it first.");
    if (method !== 0 && method !== 8) throw new Error("We cannot open this kind of zip file. Unpack it first.");
    const from = start + 30 + view.getUint16(start + 26, true) + view.getUint16(start + 28, true);
    const packed = file.slice(from, from + size);
    const data = method === 0 ? packed
      : new Uint8Array(await new Response(new Blob([packed]).stream().pipeThrough(new DecompressionStream("deflate-raw"))).arrayBuffer());
    found.push({ name, data });
  }
  return found;
}
