import type { Figure, Fit, Fitted, Surface } from "../model";
import { TriangleTree } from "./bvh";
import { follow, influences, takeWeights } from "./field";
import { gather, humanOf, type Mesh, normalsOf, partsOf, triangleParts, unlike } from "./mesh";
import { TRY } from "./poses";
import { hardParts, keepShape, oneWeight } from "./rigid";
import { boneMoves, fillWeights, poseMoves, skin } from "./skeleton";

/** Hoever de stof hooguit opschuift voor beweging, als deel van de lengte van de figuur. */
const POSE_ROOM = 0.008;

/** Trekt kleding aan een ander lijf aan. Stap voor stap: botten, verschil tussen de lijven, naar buiten zetten, gewichten. */
export const fit: Fit = (avatar, garment) => {
  const begin = performance.now();
  const warnings: string[] = [];
  const cloth = gather(garment, ["clothes"]);
  if (cloth.count === 0) return { surfaces: [], milliseconds: performance.now() - begin, warnings: ["No clothes found in this file."] };
  const body = gather(avatar, ["body"]);
  const height = heightOf(avatar.surfaces.filter((s) => s.kind === "body" || s.kind === "face"), avatar.surfaces);
  const root = Math.max(0, avatar.bones.findIndex((bone) => bone.human === "hips"));
  fillWeights(body, root);

  // 1. Botten op elkaar.
  const { moves, missing, scale } = boneMoves(garment, avatar);
  const lost = missing.filter((name) => !/Thumb|Index|Middle|Ring|Little|Eye|jaw/i.test(name));
  if (lost.length) warnings.push(`Your avatar has no ${lost.join(", ")}. The nearest bone was used.`);
  if (garment.bones.length === 0 || humanOf(garment.bones).every((h) => h < 0))
    warnings.push("The clothes have no known bones, so they may sit in the wrong place.");
  const old = gather(garment, ["body"]);
  fitFeet(garment, avatar, old, body, moves);
  const points = new Float64Array(cloth.count * 3);
  if (garment.bones.length) skin(cloth.positions, cloth.joints, cloth.weights, moves, points);
  else points.set(cloth.positions);

  const clothParts = partsOf(cloth, garment.bones);
  const skip = clothParts.map(unlike);
  const hard = hardParts(cloth, garment, height / scale);

  if (body.count === 0) {
    warnings.push("No body was found on your avatar, so the clothes only follow its bones.");
    return finish(new Uint16Array(cloth.count * 4).fill(root), onlyFirst(cloth.count));
  }

  // 2. Verschil tussen het lijf waar de kleding voor gemaakt is en dit lijf.
  const bodyParts = partsOf(body, avatar.bones);
  const bodyTree = new TriangleTree(body.positions, body.indices, triangleParts(body, bodyParts));
  if (old.count > 200) {
    const oldParts = partsOf(old, garment.bones);
    const oldTree = new TriangleTree(old.positions, old.indices, triangleParts(old, oldParts));
    const warped = new Float64Array(old.count * 3);
    skin(old.positions, old.joints, old.weights, moves, warped);
    const shift = register(old, oldParts, toesOf(garment, old), warped, bodyTree, body, height);
    follow(influences(cloth.positions, cloth.count, skip, old, oldParts, oldTree, height / scale), shift, points);
  }
  keepShape(hard, cloth.positions, points);

  // 3. Gewichten van het lijf, daarna alles wat door de stof komt naar buiten, ook als de figuur beweegt.
  let field = influences(points, cloth.count, skip, body, bodyParts, bodyTree, height);
  let taken = takeWeights(field, body, cloth.count);
  oneWeight(hard, taken.joints, taken.weights);
  const margin = height * 0.0015;
  const outward = calm(body);
  const inside = new Float64Array(body.count);
  for (let i = 0; i < body.count; i++) {
    const p = i * 3;
    const n = body.normals;
    const e = height * 1e-4;
    const d = bodyTree.ray(body.positions[p] - n[p] * e, body.positions[p + 1] - n[p + 1] * e, body.positions[p + 2] - n[p + 2] * e, -n[p], -n[p + 1], -n[p + 2], height);
    inside[i] = d < 0 ? height : d;
  }
  const poses = TRY.map((pose) => poseMoves(avatar, pose));
  const posedBody = poses.map((m) => {
    const p = new Float64Array(body.count * 3);
    const n = new Float64Array(body.count * 3);
    skin(body.positions, body.joints, body.weights, m, p);
    normalsOf(p, body.indices, n);
    return { p, n };
  });
  const posed = new Float64Array(cloth.count * 3);
  const total = new Float64Array(body.count);
  const moving = new Float64Array(body.count);
  for (let round = 0; round < 14; round++) {
    const need = new Float64Array(body.count);
    const cover = new Int32Array(body.count).fill(-1);
    const coverV = new Float64Array(body.count);
    const coverW = new Float64Array(body.count);
    // Eerst alleen in rust, dan pas in beweging.
    const last = round < 4 ? 1 : poses.length;
    for (let k = 0; k < last; k++) {
      skin(points, taken.joints, taken.weights, poses[k], posed);
      const tree = new TriangleTree(posed, cloth.indices);
      const { p, n } = posedBody[k];
      for (let i = 0; i < body.count; i++) {
        if (k > 0 && cover[i] < 0) continue;
        const a = i * 3;
        const e = height * 1e-4;
        const out = tree.ray(p[a] - n[a] * e, p[a + 1] - n[a + 1] * e, p[a + 2] - n[a + 2] * e, n[a], n[a + 1], n[a + 2], height * 0.12);
        if (out >= 0) {
          if (k === 0) remember(i);
          if (out < margin) need[i] = Math.max(need[i], margin - out);
          continue;
        }
        const deep = tree.ray(p[a], p[a + 1], p[a + 2], -n[a], -n[a + 1], -n[a + 2], Math.min(height * 0.03, inside[i] * 0.45));
        if (deep >= 0) {
          if (k === 0) remember(i);
          need[i] = Math.max(need[i], deep + margin);
        } else if (k > 0) {
          // De stof die in rust boven dit punt lag, kan ver achter het lijf gebleven zijn, zoals een rok bij een opgetild been.
          const t = cover[i] * 3;
          let above = 0;
          for (let c = 0; c < 3; c++) {
            const at = (corner: number) => posed[cloth.indices[t + corner] * 3 + c];
            above += (at(0) * (1 - coverV[i] - coverW[i]) + at(1) * coverV[i] + at(2) * coverW[i] - p[a + c]) * n[a + c];
          }
          if (above < 0) need[i] = Math.max(need[i], margin - above);
        }
        function remember(point: number): void {
          cover[point] = tree.struck.tri;
          coverV[point] = tree.struck.v;
          coverW[point] = tree.struck.w;
        }
      }
    }
    let any = false;
    for (let i = 0; i < body.count; i++) {
      // In rust mag de stof ver opzij. In beweging een klein beetje, anders krijgt de ruststand bulten voor een plooi in de oksel of lies.
      need[i] = last === 1 ? Math.min(need[i], height * 0.035 - total[i]) : Math.min(need[i], height * POSE_ROOM - moving[i]);
      if (need[i] > 1e-5) any = true;
      else need[i] = 0;
    }
    if (!any) {
      if (round >= 4) break;
      round = 3;
      continue;
    }
    for (let i = 0; i < body.count; i++) {
      const a = i * 3;
      const straight = outward[a] * body.normals[a] + outward[a + 1] * body.normals[a + 1] + outward[a + 2] * body.normals[a + 2];
      need[i] = Math.min(need[i] / Math.max(straight, 0.4), height * 0.035);
    }
    const push = spread(body, need);
    const shift = new Float64Array(body.count * 3);
    for (let i = 0; i < body.count; i++) {
      total[i] += push[i];
      if (last > 1) moving[i] += push[i];
      for (let c = 0; c < 3; c++) shift[i * 3 + c] = outward[i * 3 + c] * push[i];
    }
    follow(field, shift, points);
    keepShape(hard, cloth.positions, points);
    if (round === 3) {
      field = influences(points, cloth.count, skip, body, bodyParts, bodyTree, height);
      taken = takeWeights(field, body, cloth.count);
      oneWeight(hard, taken.joints, taken.weights);
    }
  }
  return finish(taken.joints, taken.weights);

  function finish(joints: Uint16Array, weights: Float64Array): Fitted {
    return { surfaces: write(), milliseconds: performance.now() - begin, warnings };

    function write(): Surface[] {
      const after = new Float64Array(cloth.count * 3);
      normalsOf(points, cloth.indices, after);
      return cloth.origin.map(({ surface, map }) => {
        const s = garment.surfaces[surface];
        const count = map.length;
        const out: Surface = {
          ...s,
          positions: new Float32Array(count * 3),
          normals: new Float32Array(count * 3),
          joints: new Uint16Array(count * 4),
          weights: new Float32Array(count * 4),
        };
        const spare = Math.max(0, map.find((at) => at >= 0) ?? 0);
        for (let i = 0; i < count; i++) {
          const at = map[i] >= 0 ? map[i] : spare;
          for (let c = 0; c < 3; c++) out.positions[i * 3 + c] = points[at * 3 + c];
          for (let c = 0; c < 4; c++) {
            out.joints[i * 4 + c] = joints[at * 4 + c];
            out.weights[i * 4 + c] = weights[at * 4 + c];
          }
          turnNormal(s.normals, i, cloth.normals, after, at, out.normals);
        }
        return out;
      });
    }
  }
};

/** Richting om stof naar buiten te duwen: de normaal zonder kleine bochten, zodat tenen en vingers geen pieken geven. */
function calm(body: Mesh): Float64Array {
  let now = Float64Array.from(body.normals);
  for (let sweep = 0; sweep < 12; sweep++) {
    const next = Float64Array.from(now);
    for (let i = 0; i < body.count; i++)
      for (let k = body.from[i]; k < body.from[i + 1]; k++) for (let c = 0; c < 3; c++) next[i * 3 + c] += now[body.links[k] * 3 + c];
    for (let i = 0; i < next.length; i += 3) {
      const l = Math.hypot(next[i], next[i + 1], next[i + 2]) || 1;
      for (let c = 0; c < 3; c++) next[i + c] /= l;
    }
    now = next;
  }
  return now;
}

const onlyFirst = (count: number) => Float64Array.from({ length: count * 4 }, (_, i) => (i % 4 === 0 ? 1 : 0));

function heightOf(wanted: Surface[], all: Surface[]): number {
  let low = Infinity;
  let high = -Infinity;
  for (const s of wanted.length ? wanted : all)
    for (let i = 1; i < s.positions.length; i += 3) {
      low = Math.min(low, s.positions[i]);
      high = Math.max(high, s.positions[i]);
    }
  return high > low ? high - low : 1.6;
}

/** Punten van de voet. Die volgen de maat van de hele voet en niet elke teen apart. */
function toesOf(figure: Figure, mesh: Mesh): Uint8Array {
  const human = humanOf(figure.bones);
  const foot = figure.bones.map((_, i) => human[i] >= 0 && /Foot|Toes/.test(figure.bones[human[i]].human!));
  return Uint8Array.from({ length: mesh.count }, (_, i) => {
    let mass = 0;
    for (let k = 0; k < 4; k++) if (foot[mesh.joints[i * 4 + k]]) mass += mesh.weights[i * 4 + k];
    return mass > 0.5 ? 1 : 0;
  });
}

/** Voeten verschillen in lengte en breedte zonder dat een bot dat vertelt. Schoenen krijgen daarom de maat van de hele voet. */
function fitFeet(garment: Figure, avatar: Figure, old: Mesh, body: Mesh, moves: Float64Array): void {
  for (const side of ["left", "right"]) {
    const a = footOf(garment, old, side);
    const b = footOf(avatar, body, side);
    if (!a || !b) continue;
    const m = new Float64Array(12);
    for (let c = 0; c < 3; c++) {
      m[c * 5] = (b.high[c] - b.low[c]) / (a.high[c] - a.low[c]);
      m[c * 4 + 3] = b.low[c] - m[c * 5] * a.low[c];
    }
    for (const bone of a.bones) moves.set(m, bone * 12);
  }
}

function footOf(figure: Figure, mesh: Mesh, side: string): { bones: number[]; low: number[]; high: number[] } | undefined {
  const human = humanOf(figure.bones);
  const bones = figure.bones.flatMap((_, i) => (human[i] >= 0 && [`${side}Foot`, `${side}Toes`].includes(figure.bones[human[i]].human!) ? [i] : []));
  const ankle = figure.bones.find((bone) => bone.human === `${side}Foot`)?.rest[13];
  if (ankle === undefined) return undefined;
  const low = [Infinity, Infinity, Infinity];
  const high = [-Infinity, -Infinity, -Infinity];
  let count = 0;
  for (let i = 0; i < mesh.count; i++) {
    let mass = 0;
    for (let k = 0; k < 4; k++) if (bones.includes(mesh.joints[i * 4 + k])) mass += mesh.weights[i * 4 + k];
    if (mass < 0.5 || mesh.positions[i * 3 + 1] > ankle) continue;
    count++;
    for (let c = 0; c < 3; c++) {
      low[c] = Math.min(low[c], mesh.positions[i * 3 + c]);
      high[c] = Math.max(high[c], mesh.positions[i * 3 + c]);
    }
  }
  return count > 20 && high.every((h, c) => h - low[c] > 0.01) ? { bones, low, high } : undefined;
}

/** Schuift het oude lijf stap voor stap op het nieuwe, eerst stijf en dan soepeler. Geeft de verschuiving per punt. */
function register(old: Mesh, parts: Uint8Array, toes: Uint8Array, warped: Float64Array, tree: TriangleTree, body: Mesh, height: number): Float64Array {
  const d = new Float64Array(old.count * 3);
  const now = new Float64Array(old.count * 3);
  const normals = new Float64Array(old.count * 3);
  const goal = new Float64Array(old.count * 3);
  const trust = new Float64Array(old.count);
  const next = new Float64Array(old.count * 3);
  for (let round = 0; round < 12; round++) {
    const stiff = 30 * 0.7 ** round + 1;
    for (let i = 0; i < now.length; i++) now[i] = warped[i] + d[i];
    normalsOf(now, old.indices, normals);
    for (let i = 0; i < old.count; i++) {
      trust[i] = 0;
      if (toes[i]) continue;
      const a = i * 3;
      const hit = tree.closest(now[a], now[a + 1], now[a + 2], height * 0.08, unlike(parts[i]));
      if (!hit) continue;
      const t = hit.tri * 3;
      let same = 0;
      for (let c = 0; c < 3; c++) {
        const n = body.normals;
        const corner = [body.indices[t], body.indices[t + 1], body.indices[t + 2]];
        same += normals[a + c] * (hit.u * n[corner[0] * 3 + c] + hit.v * n[corner[1] * 3 + c] + hit.w * n[corner[2] * 3 + c]);
      }
      if (same < 0.3) continue;
      trust[i] = same;
      goal[a] = hit.x - warped[a];
      goal[a + 1] = hit.y - warped[a + 1];
      goal[a + 2] = hit.z - warped[a + 2];
    }
    for (let sweep = 0; sweep < 12; sweep++) {
      for (let i = 0; i < old.count; i++) {
        const links = old.from[i + 1] - old.from[i];
        const pull = links ? stiff : 0;
        const sum = trust[i] + pull;
        for (let c = 0; c < 3; c++) {
          let mean = 0;
          for (let k = old.from[i]; k < old.from[i + 1]; k++) mean += d[old.links[k] * 3 + c];
          next[i * 3 + c] = sum > 0 ? (trust[i] * goal[i * 3 + c] + (links ? (pull * mean) / links : 0)) / sum : d[i * 3 + c];
        }
      }
      d.set(next);
    }
  }
  return d;
}

/** Maakt van losse pieken een vloeiende bult die nergens lager is dan nodig. */
function spread(body: Mesh, need: Float64Array): Float64Array {
  let now = Float64Array.from(need);
  for (let sweep = 0; sweep < 8; sweep++) {
    const next = new Float64Array(body.count);
    for (let i = 0; i < body.count; i++) {
      let mean = 0;
      const links = body.from[i + 1] - body.from[i];
      for (let k = body.from[i]; k < body.from[i + 1]; k++) mean += now[body.links[k]];
      next[i] = Math.max(need[i], links ? (now[i] + mean) / (links + 1) : 0);
    }
    now = next;
  }
  return now;
}

/** Draait een normaal mee met hoe het vlak op die plek gedraaid is. */
function turnNormal(source: Float32Array, i: number, before: Float64Array, after: Float64Array, at: number, out: Float32Array): void {
  const b = [before[at * 3], before[at * 3 + 1], before[at * 3 + 2]];
  const a = [after[at * 3], after[at * 3 + 1], after[at * 3 + 2]];
  const n = [source[i * 3] ?? b[0], source[i * 3 + 1] ?? b[1], source[i * 3 + 2] ?? b[2]];
  const c = b[0] * a[0] + b[1] * a[1] + b[2] * a[2];
  if (c < -0.9) {
    out.set(a, i * 3);
    return;
  }
  // v draaien met de kortste draai van b naar a: v - (b+a)·((b+a)·v)/(1+c) + 2a(b·v)
  const s = [b[0] + a[0], b[1] + a[1], b[2] + a[2]];
  const sv = (s[0] * n[0] + s[1] * n[1] + s[2] * n[2]) / (1 + c);
  const bv = 2 * (b[0] * n[0] + b[1] * n[1] + b[2] * n[2]);
  const r = [n[0] - s[0] * sv + a[0] * bv, n[1] - s[1] * sv + a[1] * bv, n[2] - s[2] * sv + a[2] * bv];
  const l = Math.hypot(r[0], r[1], r[2]) || 1;
  out.set([r[0] / l, r[1] / l, r[2] / l], i * 3);
}
