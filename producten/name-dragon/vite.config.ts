import { readFileSync } from "node:fs";
import { defineConfig } from "vitest/config";
import { viteSingleFile } from "vite-plugin-singlefile";

const LICENSES = ["node_modules/three/LICENSE", "node_modules/manifold-3d/LICENSE", "src/shape/LICENSE-letters.txt"];

/** De licenties van three.js, manifold-3d en de letters moeten met de pagina meereizen. */
const licenses = {
  name: "licenses",
  transformIndexHtml: (html: string) =>
    html.replace("</html>", `<!--\n${LICENSES.map((file) => readFileSync(file, "utf8").replaceAll("--", "- -")).join("\n\n")}\n-->\n</html>`),
};

// Alles komt in één index.html, zodat de pagina ook werkt als je het bestand dubbelklikt.
export default defineConfig({
  base: "./",
  plugins: [licenses, viteSingleFile()],
  // Ook het rekenwerk moet in één stuk mee, anders zoekt de pagina losse bestanden.
  worker: { format: "es", rolldownOptions: { output: { codeSplitting: false } } },
  build: { target: "es2022" },
  test: { include: ["src/**/*.test.ts"] },
});
