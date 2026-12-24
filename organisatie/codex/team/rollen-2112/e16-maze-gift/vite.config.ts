import postcss from "postcss";
import { defineConfig, type Plugin } from "vite";

/** Vervangt tekst in de bron en stopt als die tekst er niet meer staat. */
function swap(code: string, from: string, to: string, file: string): string {
  if (!code.includes(from)) throw new Error(`${file} is veranderd: "${from}" staat er niet meer. Pas vite.config.ts van E16 aan.`);
  return code.replace(from, to);
}

/** Losse bestanden in plaats van alles in een pagina: de browser bewaart ze, en ze passen bij de regels (CSP) van de site. */
const looseFiles: Plugin = {
  name: "losse-bestanden",
  enforce: "pre",
  transform(code, id) {
    const file = id.replaceAll("\\", "/").split("?")[0]!;
    if (file.endsWith("/src/ui/maker.ts")) return swap(code, "./worker?worker&inline", "./worker?worker", file);
    if (file.endsWith("/src/shape/kernel.ts")) {
      const loose = swap(code, "manifold.wasm?url&inline", "manifold.wasm?url", file);
      return swap(loose, 'wasmBinary: decode(wasmData), locateFile: () => "manifold.wasm"', "locateFile: () => new URL(wasmData, import.meta.url).href", file);
    }
    if (file.endsWith("manifold-3d/manifold.js")) {
      const once = swap(code, 'new URL("manifold.wasm",import.meta.url).href', '"manifold.wasm"', file);
      return swap(once, 'await import("node:module")', "{}", file); // alleen nodig in node, en GitHub Pages slaat bestanden met _ vooraan over
    }
    return undefined;
  },
};

/** Zet elke stijlregel van het programma onder #app, zodat de rest van de site hetzelfde blijft. */
const onlyInApp: Plugin = {
  name: "alleen-in-app",
  enforce: "pre",
  transform(code, id) {
    if (!id.replaceAll("\\", "/").split("?")[0]!.endsWith("/src/ui/style.css")) return undefined;
    const sheet = postcss.parse(code);
    sheet.walkRules((rule) => {
      if (rule.parent?.type === "atrule" && /keyframes$/.test((rule.parent as { name: string }).name)) return;
      const selectors = rule.selectors.filter((s) => !/^(html|body)$/.test(s)).map((s) => {
        if (s === ":root") return "#app";
        return s.startsWith("#app") ? s : `#app ${s}`;
      });
      if (selectors.length > 0) rule.selectors = selectors;
      else rule.remove();
    });
    return sheet.toString();
  },
};

export default defineConfig({
  base: "./",
  cacheDir: ".vite",
  plugins: [looseFiles, onlyInApp],
  worker: { format: "es", plugins: () => [looseFiles], rollupOptions: { output: { entryFileNames: "worker-[hash].js", assetFileNames: "[name]-[hash][extname]" } } },
  build: {
    outDir: "dist-site",
    assetsDir: "",
    assetsInlineLimit: 0,
    cssCodeSplit: false,
    modulePreload: false,
    target: "es2022",
    rollupOptions: {
      input: { app: "src/site/main.ts" },
      output: { entryFileNames: "app-[hash].js", chunkFileNames: "[name]-[hash].js", assetFileNames: "[name]-[hash][extname]" },
    },
  },
});
