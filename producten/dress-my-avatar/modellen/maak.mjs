// Maakt zelf een jas, een rok en een broek met botten, in modellen/eigen. Geen bron van een ander, dus vrij te gebruiken.
// Maten in meters, Y omhoog, het figuur kijkt naar +Z en links zit op +X.
import { mkdirSync, writeFileSync } from "node:fs";

const BONES = [
  ["Hips", null, [0, 0.98, 0]], ["Spine", "Hips", [0, 1.08, 0]], ["Chest", "Spine", [0, 1.24, -0.01]],
  ["Neck", "Chest", [0, 1.5, -0.01]], ["Head", "Neck", [0, 1.6, 0]],
  ...[["Left", 1], ["Right", -1]].flatMap(([side, s]) => [
    [`${side}Shoulder`, "Chest", [0.05 * s, 1.44, -0.01]], [`${side}UpperArm`, `${side}Shoulder`, [0.18 * s, 1.44, -0.01]],
    [`${side}LowerArm`, `${side}UpperArm`, [0.46 * s, 1.44, -0.01]], [`${side}Hand`, `${side}LowerArm`, [0.72 * s, 1.44, -0.01]],
    [`${side}UpperLeg`, "Hips", [0.095 * s, 0.93, 0]], [`${side}LowerLeg`, `${side}UpperLeg`, [0.095 * s, 0.5, 0]],
    [`${side}Foot`, `${side}LowerLeg`, [0.095 * s, 0.09, -0.02]], [`${side}Toes`, `${side}Foot`, [0.095 * s, 0.02, 0.1]],
  ]),
];
const bone = (name) => BONES.findIndex(([n]) => n === name);
const clamp = (t) => Math.min(1, Math.max(0, t));
const smooth = (from, to, v) => { const t = clamp((v - from) / (to - from)); return t * t * (3 - 2 * t); };
const table = (rows, v) => {
  let i = 0;
  while (i < rows.length - 2 && v > rows[i + 1][0]) i++;
  const [a, b] = [rows[i], rows[i + 1]], t = smooth(a[0], b[0], v);
  return a.slice(1).map((x, k) => x + (b[k + 1] - x) * t);
};

class Cloth {
  points = []; triangles = []; weights = [];
  add(point, weights) {
    const list = Object.entries(weights).filter(([, w]) => w > 1e-4).sort((a, b) => b[1] - a[1]).slice(0, 4);
    const sum = list.reduce((total, [, w]) => total + w, 0);
    this.weights.push(list.map(([name, w]) => [bone(name), w / sum]));
    return this.points.push(point) - 1;
  }
  /** Verbindt ringen van punten. `out` keert de vlakken om als de buitenkant anders binnen zit. */
  skin(rings, closed, out) {
    for (let r = 0; r + 1 < rings.length; r++) {
      const n = rings[r].length;
      for (let i = 0; i < (closed ? n : n - 1); i++) {
        const [a, b, c, d] = [rings[r][i], rings[r][(i + 1) % n], rings[r + 1][(i + 1) % n], rings[r + 1][i]];
        for (const [x, y, z] of [[a, b, c], [a, c, d]]) this.triangles.push(...(out ? [x, y, z] : [x, z, y]));
      }
    }
  }
}

const steps = (from, to, n) => Array.from({ length: n + 1 }, (_, i) => from + ((to - from) * i) / n);
const trunk = (x, y) => {
  const side = x > 0 ? "Left" : "Right", up = smooth(1.02, 1.12, y), chest = smooth(1.16, 1.3, y);
  const arm = smooth(0.12, 0.22, Math.abs(x)) * smooth(1.3, 1.42, y) * 0.6;
  return { Hips: 1 - up, Spine: up * (1 - chest), Chest: up * chest * (1 - arm), [`${side}Shoulder`]: up * chest * arm };
};
const leg = (x, y) => {
  const left = smooth(-0.04, 0.04, x), thigh = 1 - smooth(0.82, 0.98, y), shin = 1 - smooth(0.44, 0.56, y);
  const share = (k) => ({ Left: left, Right: 1 - left })[k];
  return Object.fromEntries([["Hips", 1 - thigh], ...["Left", "Right"].flatMap((k) => [
    [`${k}UpperLeg`, share(k) * thigh * (1 - shin)], [`${k}LowerLeg`, share(k) * thigh * shin]])]);
};

function jacket() {
  const cloth = new Cloth(), buttons = new Cloth();
  // Hoogte, halve breedte, halve diepte. Vooraan open: de ring loopt niet helemaal rond.
  const shape = [[0.86, 0.2, 0.14], [1.0, 0.185, 0.13], [1.12, 0.175, 0.125], [1.3, 0.2, 0.14], [1.4, 0.19, 0.125], [1.48, 0.1, 0.085], [1.53, 0.075, 0.075]];
  const at = (y, angle) => { const [w, d] = table(shape, y); return [w * Math.sin(angle), y, d * Math.cos(angle) - 0.005]; };
  const angles = steps(0.12, 2 * Math.PI - 0.12, 47);
  cloth.skin(steps(0.86, 1.53, 26).map((y) => angles.map((a) => { const p = at(y, a); return cloth.add(p, trunk(p[0], y)); })), false, true);
  for (const [side, s] of [["Left", 1], ["Right", -1]]) {
    const rings = steps(0.13, 0.7, 22).map((x) => {
      const [r] = table([[0.13, 0.075], [0.25, 0.07], [0.46, 0.056], [0.7, 0.046]], x);
      const arm = smooth(0.13, 0.23, x), low = smooth(0.41, 0.51, x);
      return steps(0, 2 * Math.PI, 20).slice(0, -1).map((a) => cloth.add([x * s, 1.42 + 0.02 * arm + r * Math.cos(a), -0.01 + r * Math.sin(a)],
        { [`${side}Shoulder`]: 1 - arm, [`${side}UpperArm`]: arm * (1 - low), [`${side}LowerArm`]: arm * low }));
    });
    cloth.skin(rings, true, s > 0);
  }
  // Harde knopen: elk een schijfje dat heel moet blijven.
  for (const y of steps(0.93, 1.33, 4)) {
    const [x, , z] = at(y, 0.22), w = trunk(x, y), ring = (r, dz) => steps(0, 2 * Math.PI, 12).slice(0, -1)
      .map((a) => buttons.add([x + r * Math.cos(a), y + r * Math.sin(a), z + dz], w));
    buttons.skin([ring(0.011, 0), ring(0.011, 0.006), ring(0.0005, 0.007)], true, true);
  }
  return [["Jacket", cloth, [0.08, 0.16, 0.3]], ["Jacket_Buttons", buttons, [0.75, 0.6, 0.25]]];
}

function skirt() {
  const cloth = new Cloth();
  const shape = [[0.52, 0.3, 0.27], [0.8, 0.225, 0.19], [0.93, 0.19, 0.145], [1.06, 0.15, 0.115]];
  cloth.skin(steps(0.52, 1.06, 24).map((y) => {
    const [w, d] = table(shape, y), fold = 0.014 * (1 - smooth(0.55, 0.9, y));
    return steps(0, 2 * Math.PI, 72).slice(0, -1).map((a) => {
      const f = 1 + (fold / w) * Math.cos(12 * a), x = w * f * Math.sin(a);
      const l = leg(x, y), hang = 0.65;
      const thigh = Object.fromEntries(Object.entries(l).map(([k, v]) => [k, k === "Hips" ? v + (1 - v) * (1 - hang) : v * hang]));
      for (const k of ["Left", "Right"]) { thigh[`${k}UpperLeg`] += thigh[`${k}LowerLeg`]; delete thigh[`${k}LowerLeg`]; }
      return cloth.add([x, y, d * f * Math.cos(a)], thigh);
    });
  }), true, true);
  return [["Skirt", cloth, [0.45, 0.06, 0.12]]];
}

function trousers() {
  const cloth = new Cloth(), half = 16, seam = 6;
  const shape = [[0.86, 0.19, 0.125], [0.95, 0.185, 0.13], [1.06, 0.155, 0.112]];
  const top = steps(1.06, 0.86, 10).map((y) => {
    const [w, d] = table(shape, y);
    return steps(0, 2 * Math.PI, half * 2).slice(0, -1).map((a) => cloth.add([w * Math.sin(a), y, d * Math.cos(a)], leg(w * Math.sin(a), y)));
  });
  cloth.skin(top, true, false);
  // Het kruis: een naad van voor naar achter, die beide pijpen delen.
  const last = top.at(-1), crotch = steps(0, 1, seam).slice(1, -1).map((t) => cloth.add(
    [0, 0.86 - 0.05 * Math.sin(Math.PI * t), 0.125 * Math.cos(Math.PI * t)], leg(0, 0.82)));
  for (const s of [1, -1]) {
    const outer = Array.from({ length: half + 1 }, (_, i) => last[(s * i + half * 2) % (half * 2)]);
    const first = [...outer, ...[...crotch].reverse()];
    const rings = [first, ...steps(0.78, 0.1, 26).map((y) => {
      const [r] = table([[0.1, 0.068], [0.45, 0.075], [0.78, 0.09]], y);
      return first.map((index, i) => {
        const on = i <= half ? (Math.PI * i) / half : Math.PI + (Math.PI * (i - half)) / seam;
        const x = s * (0.098 + r * Math.sin(on));
        return cloth.add([Math.sign(x) === s ? x : 0, y, r * Math.cos(on) * 1.05 - 0.005], leg(s * 0.1, y));
      });
    })];
    cloth.skin(rings, true, s < 0);
  }
  return [["Trousers", cloth, [0.12, 0.12, 0.13]]];
}

function normals({ points, triangles }) {
  const out = new Float32Array(points.length * 3);
  for (let t = 0; t < triangles.length; t += 3) {
    const [a, b, c] = triangles.slice(t, t + 3).map((i) => points[i]);
    const u = b.map((v, k) => v - a[k]), w = c.map((v, k) => v - a[k]);
    const n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
    for (const i of triangles.slice(t, t + 3)) for (let k = 0; k < 3; k++) out[i * 3 + k] += n[k];
  }
  for (let i = 0; i < out.length; i += 3) {
    const l = Math.hypot(out[i], out[i + 1], out[i + 2]) || 1;
    for (let k = 0; k < 3; k++) out[i + k] /= l;
  }
  return out;
}

function glb(parts) {
  const views = [], accessors = [], chunks = [];
  let length = 0;
  const put = (array, type, componentType, extra = {}) => {
    const bytes = Buffer.from(array.buffer, array.byteOffset, array.byteLength), size = { SCALAR: 1, VEC3: 3, VEC4: 4, MAT4: 16 }[type];
    views.push({ buffer: 0, byteOffset: length, byteLength: bytes.length });
    const pad = Buffer.alloc((4 - (bytes.length % 4)) % 4);
    chunks.push(bytes, pad);
    length += bytes.length + pad.length;
    return accessors.push({ bufferView: views.length - 1, componentType, count: array.length / size, type, ...extra }) - 1;
  };
  const nodes = BONES.map(([name, parent, at]) => ({
    name, translation: at.map((v, k) => v - (parent ? BONES[bone(parent)][2][k] : 0)),
    children: BONES.flatMap(([, p], i) => (p === name ? [i] : [])),
  })).map(({ children, ...node }) => (children.length ? { ...node, children } : node));
  const inverse = new Float32Array(BONES.flatMap(([, , [x, y, z]]) => [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, -x, -y, -z, 1]));
  const skins = [{ joints: BONES.map((_, i) => i), skeleton: 0, inverseBindMatrices: put(inverse, "MAT4", 5126) }];
  const materials = [], meshes = [];
  for (const [name, cloth, color] of parts) {
    const axis = (pick) => [0, 1, 2].map((k) => cloth.points.reduce((v, p) => pick(v, Math.fround(p[k])), cloth.points[0][k]));
    const four = (pick) => cloth.weights.flatMap((w) => [0, 1, 2, 3].map((i) => (w[i] ? w[i][pick] : 0)));
    materials.push({ name, doubleSided: true, pbrMetallicRoughness: { baseColorFactor: [...color, 1], metallicFactor: 0, roughnessFactor: 0.9 } });
    meshes.push({ name, primitives: [{ material: materials.length - 1, indices: put(new Uint32Array(cloth.triangles), "SCALAR", 5125), attributes: {
      POSITION: put(new Float32Array(cloth.points.flat()), "VEC3", 5126, { min: axis(Math.min), max: axis(Math.max) }),
      NORMAL: put(normals(cloth), "VEC3", 5126), JOINTS_0: put(new Uint16Array(four(0)), "VEC4", 5123), WEIGHTS_0: put(new Float32Array(four(1)), "VEC4", 5126),
    } }] });
    nodes.push({ name, mesh: meshes.length - 1, skin: 0 });
  }
  const json = Buffer.from(JSON.stringify({ asset: { version: "2.0" }, scene: 0,
    scenes: [{ nodes: [0, ...meshes.map((_, i) => BONES.length + i)] }], nodes, skins, meshes, materials, accessors, bufferViews: views, buffers: [{ byteLength: length }] }));
  const text = Buffer.concat([json, Buffer.alloc((4 - (json.length % 4)) % 4, 32)]);
  const header = Buffer.alloc(20), second = Buffer.alloc(8);
  header.write("glTF"); header.writeUInt32LE(2, 4); header.writeUInt32LE(28 + text.length + length, 8); header.writeUInt32LE(text.length, 12); header.write("JSON", 16);
  second.writeUInt32LE(length, 0); second.write("BIN\0", 4);
  return Buffer.concat([header, text, second, ...chunks]);
}

const here = new URL("./eigen/", import.meta.url).pathname;
mkdirSync(here, { recursive: true });
for (const [name, parts] of Object.entries({ jacket: jacket(), skirt: skirt(), trousers: trousers() })) {
  writeFileSync(`${here}${name}.glb`, glb(parts));
  console.log(name, parts.map(([, c]) => c.points.length).join(" + "), "punten");
}
