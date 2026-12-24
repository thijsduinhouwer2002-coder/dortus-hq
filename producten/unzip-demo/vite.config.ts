import { readFileSync } from "node:fs";
import { defineConfig } from "vitest/config";
import { viteSingleFile } from "vite-plugin-singlefile";

const LICENSES = ["node_modules/three/LICENSE", "node_modules/@fontsource-variable/bricolage-grotesque/LICENSE", "modellen/BRONNEN.txt"];

/** De licenties van three.js, de letter en de voorbeeldmodellen reizen met de pagina mee. */
const licenses = {
  name: "licenses",
  transformIndexHtml: (html: string) =>
    html.replace("</html>", `<!--\n${LICENSES.map((file) => readFileSync(file, "utf8").replaceAll("--", "- -")).join("\n\n")}\n-->\n</html>`),
};

// Alles komt in één index.html, zodat de pagina ook werkt als je het bestand dubbelklikt.
export default defineConfig({
  base: "./",
  assetsInclude: ["**/*.glb"],
  plugins: [licenses, viteSingleFile()],
  build: { target: "es2022", assetsInlineLimit: 100_000_000 },
  test: { include: ["src/**/*.test.ts"] },
});
