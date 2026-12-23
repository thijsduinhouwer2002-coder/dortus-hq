import { expect, test } from "vitest";
import { defaultValues, type Model, type Part } from "../model";
import { twistPot } from "../ui/example";
import { modelToStl, modelToThreeMf } from "./index";

const CUBE = [0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1];
const CUBE_FACES = [
  0, 2, 1, 0, 3, 2, 4, 5, 6, 4, 6, 7, 0, 1, 5, 0, 5, 4, 1, 2, 6, 1, 6, 5, 2, 3, 7, 2, 7, 6, 3, 0, 4, 3, 4, 7,
];

function cube(name: string, color: string, x: number, size = 10): Part {
  return {
    name,
    color,
    positions: new Float32Array(CUBE.map((v, i) => v * size + (i % 3 === 0 ? x : 0))),
    indices: new Uint32Array(CUBE_FACES),
  };
}

const threeCubes: Model = {
  parts: [cube("Red", "#e02020", 0), cube('Blue <&> "2"', "#2050e0", 20), cube("Red again", "#E02020", 40)],
};
const pot = twistPot.build(defaultValues(twistPot));

/** Leest de zip via de inhoudsopgave achterin, net als een slicer doet. */
async function unzip(blob: Blob): Promise<Map<string, string>> {
  const bytes = new Uint8Array(await blob.arrayBuffer());
  const view = new DataView(bytes.buffer);
  const text = (data: Uint8Array) => new TextDecoder().decode(data);
  const end = bytes.length - 22;
  expect(view.getUint32(end, true)).toBe(0x06054b50);
  const files = new Map<string, string>();
  let at = view.getUint32(end + 16, true);
  for (let n = view.getUint16(end + 10, true); n > 0; n--) {
    expect(view.getUint32(at, true)).toBe(0x02014b50);
    const packedSize = view.getUint32(at + 20, true);
    const size = view.getUint32(at + 24, true);
    const nameLength = view.getUint16(at + 28, true);
    const start = view.getUint32(at + 42, true) + 30 + nameLength;
    const packed = new Blob([bytes.slice(start, start + packedSize)]);
    const unpacked = packed.stream().pipeThrough(new DecompressionStream("deflate-raw"));
    const data = new Uint8Array(await new Response(unpacked).arrayBuffer());
    expect(data.length).toBe(size);
    files.set(text(bytes.slice(at + 46, at + 46 + nameLength)), text(data));
    at += 46 + nameLength;
  }
  expect(at).toBe(end);
  return files;
}

const modelFile = async (model: Model) => (await unzip(await modelToThreeMf(model))).get("3D/3dmodel.model")!;

type Mesh = { name: string; pid: string; points: string[]; triangles: number[][] };

function meshes(xml: string): Mesh[] {
  return [...xml.matchAll(/<object id="\d+" type="model" name="([^"]*)" pid="(\d+)" pindex="0">(.*?)<\/object>/gs)].map(
    ([, name, pid, body]) => ({
      name: name!,
      pid: pid!,
      points: [...body!.matchAll(/<vertex x="([^"]*)" y="([^"]*)" z="([^"]*)"\/>/g)].map((m) => m.slice(1).join()),
      triangles: [...body!.matchAll(/<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"\/>/g)].map((m) => m.slice(1).map(Number)),
    }),
  );
}

/** Dicht: elke rand komt precies één keer voor, en precies één keer andersom. */
function expectClosed(triangles: (string | number)[][]) {
  const edges = new Set<string>();
  for (const [a, b, c] of triangles) {
    for (const edge of [`${a}>${b}`, `${b}>${c}`, `${c}>${a}`]) {
      expect(edges.has(edge)).toBe(false);
      edges.add(edge);
    }
  }
  for (const edge of edges) expect(edges.has(edge.split(">").reverse().join(">"))).toBe(true);
}

async function readStl(blob: Blob) {
  const view = new DataView(await blob.arrayBuffer());
  const count = view.getUint32(80, true);
  expect(view.byteLength).toBe(84 + count * 50);
  return Array.from({ length: count }, (_, t) => {
    const numbers = Array.from({ length: 12 }, (_, i) => view.getFloat32(84 + t * 50 + i * 4, true));
    return { normal: numbers.slice(0, 3), corners: [3, 6, 9].map((i) => numbers.slice(i, i + 3)) };
  });
}

test("3MF: elke kleur één groep, elk onderdeel wijst naar zijn eigen kleur", async () => {
  const xml = await modelFile(threeCubes);
  const colors = new Map(
    [...xml.matchAll(/<m:colorgroup id="(\d+)"><m:color color="([^"]*)"\/><\/m:colorgroup>/g)].map((m) => [m[1], m[2]]),
  );
  expect([...colors.values()]).toEqual(["#E02020", "#2050E0"]);
  expect(meshes(xml).map((mesh) => [mesh.name, colors.get(mesh.pid)])).toEqual([
    ["Red", "#E02020"],
    ["Blue &lt;&amp;&gt; &quot;2&quot;", "#2050E0"],
    ["Red again", "#E02020"],
  ]);
});

test("3MF: alle onderdelen zitten in één object, op het bed en in millimeters", async () => {
  const xml = await modelFile(threeCubes);
  expect(xml).toContain('unit="millimeter"');
  expect(xml.match(/<component objectid=/g)).toHaveLength(3);
  expect(xml.match(/<item /g)).toHaveLength(1);
  // Het model loopt van x 0 tot 50 en y 0 tot 10, het midden komt op 128, 128.
  expect(xml).toContain('transform="1 0 0 0 1 0 0 0 1 103 123 0.00000"');
  const ids = [...xml.matchAll(/<(?:m:colorgroup|object) id="(\d+)"/g)].map((m) => m[1]);
  expect(new Set(ids).size).toBe(ids.length);
});

test("3MF: geen Bambu-projectbestand erin, anders opent Bambu Studio alles in één kleur", async () => {
  const files = await unzip(await modelToThreeMf(threeCubes));
  expect([...files.keys()]).toEqual(["[Content_Types].xml", "_rels/.rels", "3D/3dmodel.model"]);
});

test("3MF: het voorbeeldmodel blijft dicht", async () => {
  const found = meshes(await modelFile(pot));
  expect(found).toHaveLength(pot.parts.length);
  found.forEach((mesh, i) => {
    expect(mesh.triangles).toHaveLength(pot.parts[i]!.indices.length / 3);
    expect(new Set(mesh.points).size).toBe(mesh.points.length);
    expectClosed(mesh.triangles);
  });
});

test("STL: zelfde driehoeken, dicht, en elke normaal wijst naar buiten", async () => {
  const triangles = await readStl(modelToStl({ parts: [cube("Cube", "#ffffff", 5)] }));
  expect(triangles).toHaveLength(12);
  expectClosed(triangles.map(({ corners }) => corners.map(String)));
  for (const { normal, corners } of triangles) {
    const outward = [0, 1, 2].map((k) => (corners[0]![k]! + corners[1]![k]! + corners[2]![k]!) / 3 - [10, 5, 5][k]!);
    expect(Math.hypot(...normal)).toBeCloseTo(1);
    expect(normal.reduce((sum, n, k) => sum + n * outward[k]!, 0)).toBeGreaterThan(0);
  }
  expect(await readStl(modelToStl(pot))).toHaveLength(pot.parts.reduce((n, p) => n + p.indices.length / 3, 0));
});

test("losse punten worden samengevoegd en ingeklapte driehoeken vallen weg, zonder gaten", async () => {
  // Een kubus met losse punten per driehoek, plus een rand die in tweeën is geknipt op dezelfde plek.
  const solid = cube("Loose", "#00ff00", 0);
  const positions = [...solid.indices].flatMap((i) => [...solid.positions.slice(i * 3, i * 3 + 3)]);
  positions.push(0, 0, 0, 0.000001, 0, 0, 10, 0, 0);
  const loose: Part = {
    ...solid,
    positions: new Float32Array(positions),
    indices: Uint32Array.from({ length: positions.length / 3 }, (_, i) => i),
  };
  const [mesh] = meshes(await modelFile({ parts: [loose] }));
  expect(mesh!.points).toHaveLength(8);
  expect(mesh!.triangles).toHaveLength(12);
  expectClosed(mesh!.triangles);
  expect(await readStl(modelToStl({ parts: [loose] }))).toHaveLength(12);
});

test("fout invoer geeft een duidelijke melding in plaats van een kapot bestand", async () => {
  const good = cube("Cube", "#ffffff", 0);
  expect(() => modelToStl({ parts: [] })).toThrow("nothing to export");
  expect(() => modelToStl({ parts: [{ ...good, color: "red" }] })).toThrow("invalid color");
  expect(() => modelToStl({ parts: [{ ...good, positions: good.positions.map(() => NaN) }] })).toThrow("valid position");
  expect(() => modelToStl({ parts: [{ ...good, indices: new Uint32Array([0, 1, 99]) }] })).toThrow("missing point");
  await expect(modelToThreeMf({ parts: [] })).rejects.toThrow("nothing to export");
});
