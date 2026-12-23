import type { CrossSection, Manifold, ManifoldToplevel } from "manifold-3d";

let loading: Promise<ManifoldToplevel> | undefined;

/** Laadt de rekenbibliotheek één keer. In de browser zit die in de pagina zelf. */
export function loadManifold(): Promise<ManifoldToplevel> {
  loading ??= load().catch((error) => {
    loading = undefined;
    throw error;
  });
  return loading;
}

async function load(): Promise<ManifoldToplevel> {
  const { default: create } = await import("manifold-3d");
  let options = {};
  if (typeof document !== "undefined") {
    const { default: url } = await import("manifold-3d/manifold.wasm?url");
    if (url.startsWith("data:")) {
      const text = atob(url.slice(url.indexOf(",") + 1));
      options = { wasmBinary: Uint8Array.from(text, (c) => c.charCodeAt(0)) };
    } else {
      options = { locateFile: () => url };
    }
  }
  const wasm = await create(options as Parameters<typeof create>[0]);
  wasm.setup();
  return wasm;
}

type Owned = Manifold | CrossSection;

/** Onthoudt alles wat onderweg gemaakt wordt en geeft het geheugen na afloop terug. */
export class Bin {
  private readonly items = new Set<Owned>();

  keep = <T extends Owned>(item: T): T => {
    this.items.add(item);
    return item;
  };

  empty(): void {
    for (const item of this.items) item.delete();
    this.items.clear();
  }
}
