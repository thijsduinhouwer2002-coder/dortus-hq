// Kleine server om de klaargezette site te bekijken: node kijk.mjs <map van de site>   daarna http://localhost:8123/tools/maze-puzzle-box/
import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { extname, join, normalize } from "node:path";
const map = process.argv[2] ?? ".", poort = Number(process.env.POORT ?? 8123);
const soort = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".wasm": "application/wasm", ".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".woff2": "font/woff2", ".txt": "text/plain; charset=utf-8" };
createServer(async (vraag, antwoord) => {
  let pad = normalize(decodeURIComponent(new URL(vraag.url, "http://x").pathname)).replace(/^([\\/]|\.\.)+/, "");
  if (pad === "" || /[\\/]$/.test(pad)) pad = join(pad, "index.html");
  try { const b = await readFile(join(map, pad)); antwoord.writeHead(200, { "content-type": soort[extname(pad)] ?? "application/octet-stream" }).end(b); }
  catch { antwoord.writeHead(404).end("404"); }
}).listen(poort, "127.0.0.1", () => console.log(`http://localhost:${poort}/tools/maze-puzzle-box/   (stoppen met Ctrl C)`));
