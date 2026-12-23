import { beforeAll, expect, test } from "vitest";
import { checkModel } from "../check";
import { design, ready, settings } from "./index";

beforeAll(() => ready);

const stops = (key: string): number[] => {
  const { min, max, step } = settings.find((s) => s.key === key)!;
  return Array.from({ length: Math.round((max - min) / step) + 1 }, (_, i) => Number((min + i * step).toFixed(6)));
};

/** De twee keuzes op de pagina: een bed van 180 en van 256 mm. */
test.each([170, 240].flatMap((bed) => stops("gap").map((gap) => [bed, gap] as const)))(
  "bed %i, ruimte %f: goed bestand bij elke letterhoogte", { timeout: 300_000 }, (bed, gap) => {
    for (const letter of stops("letter")) {
      // Bij twaalf letters is de naam altijd breder dan het bed, dan maakt de gevraagde hoogte niets meer uit.
      for (const name of letter === 10 || letter === 22 ? ["EMMA", "BARTHOLOMEUS"] : ["EMMA"]) {
        const { model, size } = design(name, { letter, gap, bed });
        const report = checkModel(model);
        expect(report.issues, `${name} ${letter}`).toEqual([]);
        expect(report.clearance, `${name} ${letter}`).toBeGreaterThan(gap - 0.005);
        expect(Math.max(...size), `${name} ${letter}`).toBeLessThanOrEqual(bed + 0.01);
      }
    }
  });
