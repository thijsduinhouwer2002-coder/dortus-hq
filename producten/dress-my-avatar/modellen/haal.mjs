// Haalt de testfiguren op naar modellen/bestanden. Ze staan niet in de repo.
import { createHash } from "node:crypto";
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, rmSync } from "node:fs";

const here = new URL("./", import.meta.url).pathname;
mkdirSync(`${here}bestanden`, { recursive: true });
for (const { file, url, sha256 } of JSON.parse(readFileSync(`${here}modellen.json`, "utf8"))) {
  const target = `${here}bestanden/${file}`;
  const good = () => existsSync(target) && createHash("sha256").update(readFileSync(target)).digest("hex") === sha256;
  if (!good()) execFileSync("curl", ["-sSfL", "-m", "120", "-o", target, url], { stdio: "inherit" });
  if (!good()) {
    rmSync(target, { force: true });
    throw new Error(`${file} is niet het bestand dat we verwachten.`);
  }
  console.log("goed", file);
}
