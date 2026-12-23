import { defineConfig } from "vitest/config";
import { viteSingleFile } from "vite-plugin-singlefile";
import { flavor as swords } from "./src/flavor/swords/words.ts";
import { flavor as toys } from "./src/flavor/toys/words.ts";

/**
 * Twee uitvoeringen van hetzelfde scherm: `vite build` maakt de zwaarden in `dist`, `vite build --mode toys`
 * het speelgoed in `dist-toys`. Alleen wat aan `#flavor` hangt, komt in de pagina.
 */
export default defineConfig(({ mode }) => {
  const name = mode === "toys" ? "toys" : "swords";
  const { title, tagline, description } = name === "toys" ? toys : swords;
  const words: Record<string, string> = { flavor: name, title, tagline, description };
  return {
    // Alles komt in één index.html, zodat de pagina ook werkt als je het bestand dubbelklikt.
    base: "./",
    resolve: { alias: { "#flavor": new URL(`src/flavor/${name}/index.ts`, import.meta.url).pathname } },
    build: { outDir: name === "toys" ? "dist-toys" : "dist" },
    plugins: [
      {
        name: "flavor-words",
        transformIndexHtml: { order: "pre", handler: (html) => html.replace(/%(\w+)%/g, (all, key: string) => words[key] ?? all) },
      },
      viteSingleFile(),
    ],
    test: { include: ["src/**/*.test.ts"] },
  };
});
