// Laat node de TypeScript-bron rechtstreeks draaien, zonder vite: vult .ts en index.ts aan en
// geeft manifold.wasm als data-adres terug. MANIFOLD_DIR wijst naar een uitgepakt manifold-3d,
// voor als `npm install` niet gedaan is.
import { existsSync, readFileSync, statSync } from "node:fs";
import { registerHooks } from "node:module";
import { join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const outside = process.env.MANIFOLD_DIR;

registerHooks({
  resolve(specifier, context, next) {
    if (specifier.startsWith("manifold-3d")) {
      const [name, query] = specifier.split("?");
      const file = name === "manifold-3d" ? "manifold.js" : name.slice("manifold-3d/".length);
      const url = outside ? pathToFileURL(join(outside, file)).href : next(name, context).url;
      return { url: query ? `${url}?${query}` : url, shortCircuit: true };
    }
    if (specifier.startsWith(".") && context.parentURL?.startsWith("file:")) {
      const base = fileURLToPath(new URL(specifier, context.parentURL));
      for (const file of [base, `${base}.ts`, join(base, "index.ts")]) {
        if (existsSync(file) && statSync(file).isFile()) return { url: pathToFileURL(file).href, shortCircuit: true };
      }
    }
    return next(specifier, context);
  },
  load(url, context, next) {
    if (url.includes(".wasm?")) {
      const bytes = readFileSync(fileURLToPath(url.slice(0, url.indexOf("?"))));
      return { format: "module", shortCircuit: true, source: `export default "data:application/wasm;base64,${bytes.toString("base64")}";` };
    }
    return next(url, context);
  },
});
