/** Eén bestand uit een Unity-pakket. `meta` is het tekstje van Unity zelf over dat bestand. */
export type Asset = { guid: string; path: string; data: Uint8Array; meta: string };

/** Een .unitypackage is een ingepakt tar-bestand met per bestand een map: asset, asset.meta en pathname. */
export async function openPackage(file: Uint8Array): Promise<Map<string, Asset>> {
  if (file[0] !== 0x1f || file[1] !== 0x8b) throw new Error("This is not a Unity package.");
  let tar: Uint8Array;
  try {
    tar = new Uint8Array(await new Response(new Blob([file.slice()]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer());
  } catch {
    throw new Error("This Unity package is damaged. Try to download it again.");
  }
  const found = new Map<string, { path?: string; data?: Uint8Array; meta?: string }>();
  for (const { name, data } of untar(tar)) {
    const [guid, part] = name.replace(/^\.\//, "").split("/");
    if (!guid || !part) continue;
    const entry = found.get(guid) ?? {};
    // Onder het pad kan nog een regel met 00 staan.
    if (part === "pathname") entry.path = text(data).split("\n")[0]!.trim();
    if (part === "asset") entry.data = data;
    if (part === "asset.meta") entry.meta = text(data);
    found.set(guid, entry);
  }
  const assets = new Map<string, Asset>();
  for (const [guid, { path, data, meta }] of found) {
    // Een map heeft geen inhoud.
    if (path && data) assets.set(guid, { guid, path, data, meta: meta ?? "" });
  }
  if (assets.size === 0) throw new Error("We found no files in this Unity package.");
  return assets;
}

export const text = (data: Uint8Array): string => new TextDecoder().decode(data).replace(/\0/g, "");

function* untar(tar: Uint8Array): Generator<{ name: string; data: Uint8Array }> {
  let longName: string | undefined;
  for (let at = 0; at + 512 <= tar.length; ) {
    const header = tar.subarray(at, at + 512);
    if (header.every((byte) => byte === 0)) return;
    const field = (from: number, to: number) => text(header.subarray(from, to));
    const size = Number.parseInt(field(124, 136).trim() || "0", 8);
    const type = field(156, 157);
    const start = at + 512;
    if (!Number.isFinite(size) || start + size > tar.length) throw new Error("This Unity package is damaged. Try to download it again.");
    const data = tar.subarray(start, start + size);
    at = start + Math.ceil(size / 512) * 512;
    // L en x geven een lange naam aan het bestand dat erna komt.
    if (type === "L") longName = text(data);
    else if (type === "x") longName = /\d+ path=(.*)\n/.exec(text(data))?.[1];
    else {
      const folder = field(257, 262) === "ustar" ? field(345, 500) : "";
      if (type === "0" || type === "") yield { name: longName ?? (folder ? `${folder}/` : "") + field(0, 100), data };
      longName = undefined;
    }
  }
}
