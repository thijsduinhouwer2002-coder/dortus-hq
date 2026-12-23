import { readdirSync, readFileSync } from "node:fs";
import { readFigure } from "../load";
import type { Figure, Fit, Fitted } from "../model";
import { LIMITS, measure, trial, type Report } from ".";
import { looks, LOOKS_LIMITS, ugly, type Looks } from "./looks";

type Row = { name: string; report?: Report; looks?: Looks; own?: Looks; error?: string };

const percent = (part: number) => `${(part * 100).toFixed(2)}%`;

function print(rows: Row[]) {
  console.log("| Combinatie | Slechtste houding | Door de stof | Tussen de punten | Bloot | Rek midden / 99% / ergste | Tijd | Uitslag | Tweede getal, niet officieel | Rok als bord | Trekt bij schouder | Stof door stof | Uiterlijk |");
  console.log("|---|---|---|---|---|---|---|---|---|---|---|---|---|");
  for (const { name, report: r, looks: l, own, error } of rows) {
    if (!r || !l) {
      console.log(`| ${name} | | | | | | | | | | | | mislukt: ${error} |`);
      continue;
    }
    const worst = r.poses.reduce((a, b) => (b.through > a.through ? b : a));
    const second = Math.max(...r.repaired.poses.map((p) => p.through));
    const between = Math.max(...r.details.map((d) => d.between));
    const bare = Math.max(...r.details.map((d) => d.bare));
    const stretch = [r.stretch.median, r.stretch99, r.stretch.worst].map((v) => v.toFixed(2)).join(" / ");
    const other = r.reasons.filter((reason) => !/through the cloth$/.test(reason));
    // Tussen haakjes: dezelfde outfit op zijn eigen lijf.
    const compare = (key: "board" | "pull" | "self") =>
      l[key] === undefined ? "geen rok" : percent(l[key]) + (own?.[key] === undefined ? "" : ` (${percent(own[key])})`);
    console.log(
      `| ${name} | ${worst.name} | ${percent(worst.through)} | ${percent(between)} | ${percent(bare)} | ${stretch} | ${(r.milliseconds / 1000).toFixed(1)} s | ${r.passed ? "goed" : ["afgekeurd", ...other].join(": ")} | ${percent(second)} ${r.repaired.passed ? "goed" : "afgekeurd"} | ${compare("board")} | ${compare("pull")} | ${compare("self")} | ${ugly(l).length ? `lelijk: ${ugly(l).join(", ")}` : "goed"} |`,
    );
  }
}

export async function run(root: string, flags: Set<string>, loadFit: () => Promise<Record<string, unknown>>) {
  const list = JSON.parse(readFileSync(`${root}modellen/modellen.json`, "utf8")) as { role: string; name: string; file: string }[];
  const read = (role: string) =>
    list.filter((m) => m.role === role).map((m) => readFigure(new Uint8Array(readFileSync(`${root}modellen/bestanden/${m.file}`)), m.name));
  const attempt = (name: string, work: () => Omit<Row, "name">): Row => {
    try {
      return { name, ...work() };
    } catch (error) {
      return { name, error: String(error) };
    }
  };
  const clothes = (g: Figure) => g.surfaces.filter((s) => s.kind === "clothes");
  const folder = `${root}modellen/eigen/`;
  const worn = (g: Figure): Fitted => ({ surfaces: clothes(g), milliseconds: 0, warnings: [] });
  let outfits = flags.has("--zelfgemaakt")
    ? readdirSync(folder)
        .filter((file) => /\.(glb|vrm|fbx)$/.test(file))
        .map((file) => readFigure(new Uint8Array(readFileSync(folder + file)), file.replace(/\.\w+$/, "")))
    : read("outfit");
  const own = new Map(outfits.filter((g) => g.surfaces.some((s) => s.kind === "body")).map((g) => [g.name, looks(g, g, worn(g))]));
  if (flags.has("--zonder-lijf")) outfits = outfits.map((g) => ({ ...g, surfaces: clothes(g) }));
  if (flags.has("--eigen")) {
    print(outfits.map((g) => attempt(g.name, () => ({ report: measure(g, g, worn(g)), looks: own.get(g.name) }))));
    return;
  }
  const module = await loadFit();
  const fit = (module.fit ?? module.default) as Fit | undefined;
  if (typeof fit !== "function") throw new Error("src/fit/index.ts heeft geen `fit`.");
  const rows = read("avatar").flatMap((a) => outfits.map((g) => attempt(`${g.name} op ${a.name}`, () => {
      const { fitted, ...report } = trial(fit, a, g);
      return { report, looks: looks(a, g, fitted), own: own.get(g.name) };
    })));
  print(rows);
  const passed = rows.filter((row) => row.report?.passed).length;
  const pretty = rows.filter((row) => row.looks && !ugly(row.looks).length);
  const both = pretty.filter((row) => row.report?.passed).length;
  const needed = flags.size ? "" : " Nodig: 12 van 15.";
  console.log(`\n${passed} van ${rows.length} goed.${needed} Grens: onder ${percent(LIMITS.through)} en onder ${LIMITS.milliseconds / 1000} seconden.`);
  const second = rows.filter((row) => row.report?.repaired.passed).length;
  console.log(
    `Tweede getal, niet officieel: ${second} van ${rows.length}. Verschil: een plooi in de knieholte telt niet als een bot buiten de stof. Wacht op goedkeuring, zie LEESMIJ.md.`,
  );
  console.log(
    `Uiterlijk, los geteld: ${pretty.length} van ${rows.length} goed, ${both} op allebei. Grens: rok ${percent(LOOKS_LIMITS.board)}, schouder ${percent(LOOKS_LIMITS.pull)}, stof door stof ${percent(LOOKS_LIMITS.self)}.`,
  );
}
