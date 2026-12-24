// Maakt per naam een STL en keurt het bestand voordat het wordt weggeschreven.
//   node cli/name-dragon.mjs Emma "Zoë" [--size 100] [--tail 8] [--clearance 0.4] [--out map] [--check]
// Met --check wordt alleen gekeurd. Een afgekeurd bestand wordt niet geschreven, en de uitgang is dan 1.
import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { parseArgs } from "node:util";
import "./hooks.mjs";

const { values: flags, positionals: names } = parseArgs({
  allowPositionals: true,
  options: {
    size: { type: "string" }, tail: { type: "string" }, clearance: { type: "string" },
    out: { type: "string", default: "." }, check: { type: "boolean", default: false },
  },
});
if (names.length === 0) {
  console.error('Usage: node cli/name-dragon.mjs Emma "Zoë" [--size 100] [--tail 8] [--clearance 0.4] [--out folder] [--check]');
  process.exit(2);
}

const { createDragon } = await import("../src/shape/index.ts");
const { inspectFile } = await import("../src/shape/inspect.ts");
const { modelToStl } = await import("../src/export/stl.ts");
const { fileName } = await import("../src/export/fileName.ts");

const values = {};
for (const { key, min, max, default: usual } of createDragon("").settings) {
  const value = flags[key] === undefined ? usual : Number(flags[key]);
  if (!(value >= min && value <= max)) {
    console.error(`--${key} must be between ${min} and ${max}.`);
    process.exit(2);
  }
  values[key] = value;
}

const used = new Set();
for (const name of names) {
  try {
    const dragon = createDragon(name).build(values);
    const bytes = await modelToStl(dragon).arrayBuffer();
    const found = inspectFile(bytes, dragon, values);
    const mm = (value) => (value === undefined ? "-" : value.toFixed(2));
    console.log(`${found.ok ? "OK  " : "FAIL"} ${name}: ${found.bodies} bodies, wall ${mm(found.wall)}, letters ${mm(found.letterWall)}, gap ${mm(found.clearance)}, gap while bending ${found.movingClearance < 0.249 ? "" : "at least "}${mm(found.movingClearance)} mm, bed ${Math.ceil(dragon.size[0])} x ${Math.ceil(dragon.size[1])} mm, ${found.triangles} triangles`);
    for (const problem of found.problems) console.log(`     ${problem}`);
    if (!found.ok) process.exitCode = 1;
    else if (!flags.check) {
      // Twee namen kunnen dezelfde bestandsnaam geven, zoals Zoe en Zoë.
      const base = fileName(name).replace(/\.stl$/, "");
      let file = `${base}.stl`;
      for (let i = 2; used.has(file); i++) file = `${base}-${i}.stl`;
      used.add(file);
      mkdirSync(flags.out, { recursive: true });
      writeFileSync(join(flags.out, file), new Uint8Array(bytes));
    }
  } catch (error) {
    console.log(`FAIL ${name}: ${error.message}`);
    process.exitCode = 1;
  }
}
