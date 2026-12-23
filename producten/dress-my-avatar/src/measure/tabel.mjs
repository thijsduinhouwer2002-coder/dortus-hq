// Meet alle 15 combinaties: node modellen/haal.mjs && node src/measure/tabel.mjs
// Met --eigen worden de outfits op hun eigen lijf gemeten, zoals de maker ze heeft bedoeld. Dan is er niets gepast.
// Met --zonder-lijf krijgt het passen alleen de kleding, niet het lijf waarvoor die gemaakt is.
// Met --zelfgemaakt worden de jas, rok en broek uit modellen/eigen gemeten.
import { createServer } from "vite";

const root = new URL("../../", import.meta.url).pathname;
const server = await createServer({
  root,
  configFile: false,
  logLevel: "error",
  appType: "custom",
  server: { middlewareMode: true, hmr: false, ws: false },
  optimizeDeps: { noDiscovery: true },
});
try {
  const { run } = await server.ssrLoadModule("/src/measure/tabel.ts");
  const known = ["--eigen", "--zonder-lijf", "--zelfgemaakt", "--houdingen", "--eind"];
  const flags = process.argv.slice(2);
  const wrong = flags.find((flag) => !known.includes(flag));
  if (wrong) throw new Error(`Onbekende keuze ${wrong}. Zie LEESMIJ.md.`);
  await run(root, new Set(flags), () => server.ssrLoadModule("/src/fit/index.ts"));
} finally {
  await server.close();
}
