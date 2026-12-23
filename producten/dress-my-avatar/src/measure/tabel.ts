import { readdirSync, readFileSync } from "node:fs";
import { readFigure } from "../load";
import type { Figure, Fit } from "../model";
import { LIMITS, measure, trial, type Report } from ".";

type Row = { name: string; report?: Report; error?: string };

const percent = (part: number) => `${(part * 100).toFixed(2)}%`;

function print(rows: Row[]) {
  console.log("| Combinatie | Slechtste houding | Door de stof | Tussen de punten | Bloot | Rek midden / 99% / ergste | Tijd | Uitslag |");
  console.log("|---|---|---|---|---|---|---|---|");
  for (const { name, report: r, error } of rows) {
    if (!r) {
      console.log(`| ${name} | | | | | | | mislukt: ${error} |`);
      continue;
    }
    const worst = r.poses.reduce((a, b) => (b.through > a.through ? b : a));
    const between = Math.max(...r.details.map((d) => d.between));
    const bare = Math.max(...r.details.map((d) => d.bare));
    const stretch = [r.stretch.median, r.stretch99, r.stretch.worst].map((v) => v.toFixed(2)).join(" / ");
    const other = r.reasons.filter((reason) => !/through the cloth$/.test(reason));
    console.log(
      `| ${name} | ${worst.name} | ${percent(worst.through)} | ${percent(between)} | ${percent(bare)} | ${stretch} | ${(r.milliseconds / 1000).toFixed(1)} s | ${r.passed ? "goed" : ["afgekeurd", ...other].join(": ")} |`,
    );
  }
}

export async function run(root: string, flags: Set<string>, loadFit: () => Promise<Record<string, unknown>>) {
  const list = JSON.parse(readFileSync(`${root}modellen/modellen.json`, "utf8")) as { role: string; name: string; file: string }[];
  const read = (role: string) =>
    list.filter((m) => m.role === role).map((m) => readFigure(new Uint8Array(readFileSync(`${root}modellen/bestanden/${m.file}`)), m.name));
  const attempt = (name: string, work: () => Report): Row => {
    try {
      return { name, report: work() };
    } catch (error) {
      return { name, error: String(error) };
    }
  };
  const clothes = (g: Figure) => g.surfaces.filter((s) => s.kind === "clothes");
  const folder = `${root}modellen/eigen/`;
  let outfits = flags.has("--zelfgemaakt")
    ? readdirSync(folder)
        .filter((file) => /\.(glb|vrm|fbx)$/.test(file))
        .map((file) => readFigure(new Uint8Array(readFileSync(folder + file)), file.replace(/\.\w+$/, "")))
    : read("outfit");
  if (flags.has("--zonder-lijf")) outfits = outfits.map((g) => ({ ...g, surfaces: clothes(g) }));
  if (flags.has("--eigen")) {
    print(outfits.map((g) => attempt(g.name, () => measure(g, g, { surfaces: clothes(g), milliseconds: 0, warnings: [] }))));
    return;
  }
  const module = await loadFit();
  const fit = (module.fit ?? module.default) as Fit | undefined;
  if (typeof fit !== "function") throw new Error("src/fit/index.ts heeft geen `fit`.");
  const rows = read("avatar").flatMap((a) => outfits.map((g) => attempt(`${g.name} op ${a.name}`, () => trial(fit, a, g))));
  print(rows);
  const passed = rows.filter((row) => row.report?.passed).length;
  const needed = flags.size ? "" : " Nodig: 12 van 15.";
  console.log(`\n${passed} van ${rows.length} goed.${needed} Grens: onder ${percent(LIMITS.through)} en onder ${LIMITS.milliseconds / 1000} seconden.`);
}
