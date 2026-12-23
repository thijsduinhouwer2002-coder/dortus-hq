import { defineConfig } from "vitest/config";
import { viteSingleFile } from "vite-plugin-singlefile";

/** src/shape geeft het wasm-bestand zelf mee. Zonder dit komt het nog een tweede keer in de pagina. */
const wasmOnce = {
  name: "wasm-once",
  enforce: "pre" as const,
  transform: (code: string, id: string) =>
    id.includes("manifold-3d/manifold.js")
      ? code.replace('new URL("manifold.wasm",import.meta.url).href', '"manifold.wasm"')
      : undefined,
};

// Alles komt in één index.html, zodat de pagina ook werkt als je het bestand dubbelklikt.
export default defineConfig({
  base: "./",
  plugins: [viteSingleFile()],
  worker: { plugins: () => [wasmOnce] },
  test: { include: ["src/**/*.test.ts"] },
});
