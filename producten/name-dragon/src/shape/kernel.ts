import Module, { type CrossSection, type Manifold } from "manifold-3d";
import wasm from "manifold-3d/manifold.wasm?url&inline";

/** Het rekenprogramma zit ingebakken, zodat de pagina zonder server werkt. */
function decode(url: string): ArrayBuffer {
  const text = atob(url.slice(url.indexOf(",") + 1));
  const bytes = new Uint8Array(text.length);
  for (let i = 0; i < text.length; i++) bytes[i] = text.charCodeAt(i);
  return bytes.buffer;
}

const wasmBinary = decode(wasm);
const load = Module as unknown as (options: { wasmBinary: ArrayBuffer; locateFile(): string }) => ReturnType<typeof Module>;
const kernel = await load({ wasmBinary, locateFile: () => "manifold.wasm" });
kernel.setup();

export const Solid = kernel.Manifold;
export const Flat = kernel.CrossSection;
/** Maakt van driehoeken weer een vorm om mee te rekenen. */
export function solidFrom(positions: Float32Array, indices: Uint32Array): Solid {
  const mesh = new kernel.Mesh({ numProp: 3, vertProperties: positions, triVerts: indices });
  mesh.merge();
  return new Solid(mesh);
}

export type Solid = Manifold;
export type Flat = CrossSection;

type Disposable = { delete(): void };
let open: Set<Disposable> | undefined;

/** Onthoudt elke tussenvorm, want het rekenprogramma ruimt zijn geheugen niet zelf op. */
function track(target: object): void {
  for (const name of Object.getOwnPropertyNames(target)) {
    const found = Object.getOwnPropertyDescriptor(target, name);
    if (name === "constructor" || name === "delete" || !found?.writable || typeof found.value !== "function") continue;
    const original = found.value as (...args: unknown[]) => unknown;
    Object.defineProperty(target, name, {
      ...found,
      value(this: unknown, ...args: unknown[]) {
        const result = original.apply(this, args);
        for (const item of Array.isArray(result) ? result : [result]) {
          if (item instanceof Solid || item instanceof Flat) open?.add(item);
        }
        return result;
      },
    });
  }
}
for (const type of [Solid, Flat]) {
  track(type.prototype);
  track(type);
}

/** Voert `work` uit en gooit daarna alle tussenvormen weg. Geef dus geen Solid of Flat terug. */
export function scope<T>(work: () => T): T {
  if (open) return work();
  open = new Set();
  try {
    return work();
  } finally {
    for (const item of open) item.delete();
    open = undefined;
  }
}
