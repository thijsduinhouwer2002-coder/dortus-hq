import { mkdirSync, writeFileSync } from "node:fs";
import { naarDeel, type Lijf } from "./kern";
import { bedstand, buig, maakSkelet } from "./skelet";
import { negen } from "./negen";

/** Schrijft per dier twee STL-bestanden in uit/: zoals hij op een bed van 256 mm past, en gebogen voor het plaatje. */
function stl(pad: string, lijven: Lijf[]) {
  const delen = lijven.map((l) => naarDeel("deel", l));
  const aantal = delen.reduce((som, d) => som + d.indices.length / 3, 0);
  const uit = Buffer.alloc(84 + aantal * 50);
  uit.writeUInt32LE(aantal, 80);
  let plek = 84;
  for (const d of delen) for (let t = 0; t < d.indices.length; t += 3) {
    for (let k = 0; k < 3; k++) for (let as = 0; as < 3; as++)
      uit.writeFloatLE(d.positions[d.indices[t + k]! * 3 + as]!, plek + 12 + k * 12 + as * 4);
    plek += 50;
  }
  writeFileSync(pad, uit);
}

mkdirSync("uit", { recursive: true });
const alleen = process.argv.slice(2).map(Number);
for (const { nummer, keuze, hoeken } of negen) {
  if (alleen.length && !alleen.includes(nummer)) continue;
  const skelet = maakSkelet(keuze);
  const n = skelet.assen.length;
  stl(`uit/${nummer}-print.stl`, bedstand(skelet)?.lijven ?? skelet.stukken.map((s) => s.lijf));
  stl(`uit/${nummer}-gebogen.stl`, buig(skelet, Array.from({ length: n }, (_, j) => hoeken(j, n))));
  console.log(nummer, "klaar", skelet.stukken.reduce((a, s) => a + s.lijf.numTri(), 0), "driehoeken");
}
