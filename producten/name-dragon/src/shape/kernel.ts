import Module, { type CrossSection, type Manifold } from "manifold-3d";
import wasm from "manifold-3d/manifold.wasm?url&inline";

/** Het rekenprogramma zit ingebakken, zodat de pagina zonder server werkt. */
function decode(url: string): ArrayBuffer {
  const text = atob(url.slice(url.indexOf(",") + 1));
  const bytes = new Uint8Array(text.length);
  for (let i = 0; i < text.length; i++) bytes[i] = text.charCodeAt(i);
  return bytes.buffer;
}

type Ready = (instance: WebAssembly.Instance, module: WebAssembly.Module) => void;
type Options = { instantiateWasm(imports: WebAssembly.Imports, ready: Ready): object };

let used: WebAssembly.Memory | undefined;
const load = Module as unknown as (options: Options) => ReturnType<typeof Module>;
const kernel = await new Promise<Awaited<ReturnType<typeof Module>>>((resolve, reject) => {
  const instantiateWasm: Options["instantiateWasm"] = (imports, ready) => {
    WebAssembly.instantiate(decode(wasm), imports).then(({ instance, module }) => {
      used = Object.values(instance.exports).find((item) => item instanceof WebAssembly.Memory);
      ready(instance, module);
    }, reject);
    return {};
  };
  load({ instantiateWasm }).then(resolve, reject);
});
kernel.setup();

/** `isDeleted` bestaat wel, maar staat niet in de types van het pakket. */
type Disposable = { delete(): void; isDeleted?(): boolean };
let open: Set<Disposable> | undefined;

/** Ook vormen die met `new` ontstaan, moeten later weer weg. */
function counted<T extends new (...args: never[]) => Disposable>(type: T): T {
  return new Proxy(type, {
    construct(target, args) {
      const made = Reflect.construct(target, args) as Disposable;
      open?.add(made);
      return made;
    },
  });
}

export const Solid = counted(kernel.Manifold);
export const Flat = counted(kernel.CrossSection);
/** Maakt van driehoeken weer een vorm om mee te rekenen. */
export function solidFrom(positions: Float32Array, indices: Uint32Array): Solid {
  const mesh = new kernel.Mesh({ numProp: 3, vertProperties: positions, triVerts: indices });
  mesh.merge();
  return new Solid(mesh);
}

export type Solid = Manifold;
export type Flat = CrossSection;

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
  // De meeste functies staan een laag dieper dan de klasse zelf.
  track(Object.getPrototypeOf(type.prototype) as object);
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
    for (const item of open) if (!item.isDeleted?.()) item.delete();
    open = undefined;
  }
}

/** Hoeveel geheugen het rekenprogramma in gebruik heeft genomen, in bytes. Dat groeit alleen. */
export const memory = (): number => used!.buffer.byteLength;
