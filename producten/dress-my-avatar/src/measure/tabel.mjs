// Meet alle 15 combinaties: node modellen/haal.mjs && node src/measure/tabel.mjs
// Met --eigen worden de outfits op hun eigen lijf gemeten, zoals de maker ze heeft bedoeld. Dan is er niets gepast.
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
  await run(root, process.argv.includes("--eigen"), () => server.ssrLoadModule("/src/fit/index.ts"));
} finally {
  await server.close();
}
