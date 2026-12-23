import { defineConfig } from "vitest/config";
import { viteSingleFile } from "vite-plugin-singlefile";

// Alles komt in één index.html, zodat de pagina ook werkt als je het bestand dubbelklikt.
export default defineConfig({
  base: "./",
  plugins: [viteSingleFile()],
  // Ook het rekenwerk moet in één stuk mee, anders zoekt de pagina losse bestanden.
  worker: { format: "es", rolldownOptions: { output: { codeSplitting: false } } },
  build: { target: "es2022" },
  test: { include: ["src/**/*.test.ts"] },
});
