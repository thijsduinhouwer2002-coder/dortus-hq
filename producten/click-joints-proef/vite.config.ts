import { defineConfig } from "vitest/config";

// De site heeft geen bouwstap. Daarom vaste namen: try.js (piepklein, laadt meteen) en robot-3d.js (pas na de eerste aanraking).
export default defineConfig({
  base: "./",
  publicDir: "pagina",
  build: {
    target: "es2022",
    modulePreload: false,
    rolldownOptions: {
      input: "src/try.ts",
      output: { entryFileNames: "try.js", chunkFileNames: "robot-3d.js" },
    },
  },
  test: { include: ["src/**/*.test.ts"] },
});
