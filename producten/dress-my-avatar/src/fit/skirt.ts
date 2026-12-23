import type { Figure } from "../model";
import { TriangleTree } from "./bvh";
import { putTop } from "./field";
import { humanOf, normalsOf, type Mesh } from "./mesh";
import { jointsOf } from "./skeleton";

/**
 * Hoeveel ruimte de rok om het been houdt, als deel van de lengte van de figuur.
 * Minder: de rok ligt platter op schoot maar het been prikt er eerder door. Meer: andersom.
 */
const ROOM = 0.027;

/** Over deze afstand, als deel van de lengte van de figuur, mag de stof van stil hangen naar helemaal meedraaien gaan. */
const BLEND = 0.17;

/** In zoveel stapjes draait de stof minder mee, tot het lijf hem raakt. */
const STEPS = 10;

/**
 * Welke punten horen bij een rok, jurk of lange jas: stof die onder het kruis om beide benen samen hangt.
 * Een broekspijp hangt daar los van de andere en telt niet mee. Van 0 (geen rok) tot 1.
 */
export function hangingCloth(points: Float64Array, cloth: Mesh, avatar: Figure, body: Mesh, height: number): Float64Array {
  const out = new Float64Array(cloth.count);
  const at = jointsOf(avatar);
  const left = at.get("leftUpperLeg");
  const right = at.get("rightUpperLeg");
  const knee = at.get("leftLowerLeg");
  if (!left || !right || !knee) return out;
  const center = (left[0] + right[0]) / 2;
  let crotch = left[1];
  for (let i = 0; i < body.count; i++) {
    const y = body.positions[i * 3 + 1];
    if (Math.abs(body.positions[i * 3] - center) < 0.006 * height && y > (knee[1] + left[1]) / 2 && y < crotch) crotch = y;
  }
  // Het kruis van een ruime broek hangt een eind lager dan het lijf, maar daaronder zijn de pijpen los.
  const low = (i: number) => points[i * 3 + 1] < crotch - 0.022 * height;
  const seen = new Uint8Array(cloth.count);
  for (let s = 0; s < cloth.count; s++) {
    if (seen[s] || !low(s)) continue;
    seen[s] = 1;
    const part = [s];
    let from = Infinity;
    let to = -Infinity;
    for (let q = 0; q < part.length; q++) {
      const x = points[part[q] * 3];
      from = Math.min(from, x);
      to = Math.max(to, x);
      for (let k = cloth.from[part[q]]; k < cloth.from[part[q] + 1]; k++) {
        const j = cloth.links[k];
        if (!seen[j] && low(j)) {
          seen[j] = 1;
          part.push(j);
        }
      }
    }
    if (from < Math.min(left[0], right[0]) && to > Math.max(left[0], right[0])) for (const i of part) out[i] = 1;
  }
  // Naar boven toe laten uitlopen tot net boven het heupgewricht, via de stof zelf.
  const queue = [...out.keys()].filter((i) => out[i] === 1);
  for (let q = 0; q < queue.length; q++)
    for (let k = cloth.from[queue[q]]; k < cloth.from[queue[q] + 1]; k++) {
      const j = cloth.links[k];
      if (out[j] > 0) continue;
      const t = (left[1] + 0.06 * height - points[j * 3 + 1]) / (0.04 * height);
      if (t <= 0) continue;
      out[j] = Math.min(1, t);
      queue.push(j);
    }
  return out;
}

/** Een hangende rok, met per punt hoe ver het minstens met het bovenbeen meedraait. */
export type Hanging = { skirt: Float64Array; toward(at: number, mass: Map<number, number>, pull: number): void; done(): void };

/** Een houding om in te proberen: waar elk bot heen gaat en waar het lijf dan is. */
export type Trial = { moves: Float64Array; body: Float64Array };

/**
 * Laat een rok hangen. Elk punt draait zo min mogelijk met het bovenbeen mee: net genoeg dat het lijf er in geen enkele houding doorheen komt.
 * Wat voor hangt komt zo zittend op schoot te liggen, wat achter hangt blijft hangen.
 */
export function hang(points: Float64Array, cloth: Mesh, skirt: Float64Array, avatar: Figure, body: Mesh, trials: Trial[], joints: Uint16Array, weights: Float64Array, height: number): Hanging | undefined {
  if (!skirt.some((s) => s > 0)) return undefined;
  const human = humanOf(avatar.bones);
  const hips = avatar.bones.findIndex((bone) => bone.human === "hips");
  const sideOf = avatar.bones.map((_, i) => (human[i] >= 0 && /(UpperLeg|LowerLeg|Foot|Toes)/.test(avatar.bones[human[i]].human!) ? 1 : 0));
  const ownJoints = joints.slice();
  const own = weights.slice();
  const share = new Float64Array(cloth.count);
  const least = new Float64Array(cloth.count);
  for (let i = 0; i < cloth.count; i++) for (let k = 0; k < 4; k++) if (sideOf[ownJoints[i * 4 + k]]) share[i] += own[i * 4 + k];
  // En hoe ver hoogstens: vlak bij de lies trekt het bovenbeen de stof anders de buik in.
  const most = share.slice();
  const thighs = ["leftUpperLeg", "rightUpperLeg"].map((name) => avatar.bones.findIndex((bone) => bone.human === name));
  for (const { moves, body: posed } of trials) {
    // Alleen houdingen waarin een been ten opzichte van de heup draait.
    if (!thighs.some((bone) => [0, 1, 2, 4, 5, 6, 8, 9, 10].some((c) => Math.abs(moves[bone * 12 + c] - moves[hips * 12 + c]) > 0.1))) continue;
    const tree = new TriangleTree(posed, body.indices);
    const normals = new Float64Array(posed.length);
    normalsOf(posed, body.indices, normals);
    /** Afstand tot het lijf in deze houding, onder nul als het punt erin zit. */
    const room = (x: number, y: number, z: number) => {
      const hit = tree.closest(x, y, z, 0.05 * height);
      if (!hit) return Infinity;
      let side = 0;
      const at = [x - hit.x, y - hit.y, z - hit.z];
      const part = [hit.u, hit.v, hit.w];
      for (let corner = 0; corner < 3; corner++) for (let c = 0; c < 3; c++) side += part[corner] * normals[body.indices[hit.tri * 3 + corner] * 3 + c] * at[c];
      return side < 0 ? -hit.distance : hit.distance;
    };
    for (let i = 0; i < cloth.count; i++) {
      if (skirt[i] <= 0 || share[i] <= least[i]) continue;
      const leg = [0, 0, 0];
      const rest = [0, 0, 0];
      for (let k = 0; k < 4; k++) {
        const w = own[i * 4 + k];
        if (w <= 0) continue;
        const m = ownJoints[i * 4 + k] * 12;
        const to = sideOf[ownJoints[i * 4 + k]] ? leg : rest;
        for (let c = 0; c < 3; c++) to[c] += w * (moves[m + c * 4] * points[i * 3] + moves[m + c * 4 + 1] * points[i * 3 + 1] + moves[m + c * 4 + 2] * points[i * 3 + 2] + moves[m + c * 4 + 3]);
      }
      for (let c = 0; c < 3; c++) {
        leg[c] /= share[i] || 1;
        const m = hips * 12 + c * 4;
        rest[c] = share[i] < 1 - 1e-6 ? rest[c] / (1 - share[i]) : moves[m] * points[i * 3] + moves[m + 1] * points[i * 3 + 1] + moves[m + 2] * points[i * 3 + 2] + moves[m + 3];
      }
      const at = (s: number) => room(rest[0] + s * (leg[0] - rest[0]), rest[1] + s * (leg[1] - rest[1]), rest[2] + s * (leg[2] - rest[2]));
      let before = at(share[i]);
      let found = share[i];
      for (let step = STEPS - 1; step >= 0; step--) {
        const s = (share[i] * step) / STEPS;
        if (s < least[i]) break;
        const now = at(s);
        if (now < ROOM * height && now < before + 1e-5) break;
        if (before < 0 && now >= 0) most[i] = Math.min(most[i], s);
        before = now;
        found = s;
      }
      least[i] = Math.max(least[i], Math.min(found, share[i]));
    }
  }
  for (let i = 0; i < cloth.count; i++) least[i] = Math.min(least[i], most[i]);
  even();
  turn();
  return {
    skirt,
    /** Hier kwam het lijf er in een houding toch doorheen. Is dat het been, dan draait de stof verder mee, is dat de heup, dan juist minder. */
    toward(i, mass, pull) {
      let leg = 0;
      let all = 0;
      for (const [bone, w] of mass) {
        all += w;
        if (sideOf[bone]) leg += w;
      }
      const now = Math.min(1, Math.max(0, least[i]));
      least[i] = most[i] = now + pull * (leg / all - now);
    },
    done() {
      even();
      turn();
    },
  };

  function even(): void {
    // Geen sprongen tussen buren: een punt draait bijna zo ver mee als de stof ernaast, anders komen er punten in de zoom.
    for (let round = 0, moved = true; moved && round < 60; round++) {
      moved = false;
      for (let n = 0; n < cloth.count; n++) {
        const i = round % 2 ? cloth.count - 1 - n : n;
        if (skirt[i] <= 0) continue;
        for (let k = cloth.from[i]; k < cloth.from[i + 1]; k++) {
          const j = cloth.links[k];
          const apart = Math.hypot(points[i * 3] - points[j * 3], points[i * 3 + 1] - points[j * 3 + 1], points[i * 3 + 2] - points[j * 3 + 2]);
          // Nooit verder dan het lijf zelf, anders draait de stof in de lies de buik in.
          const floor = Math.min(most[i], least[j] - apart / (BLEND * height));
          if (skirt[j] > 0 && floor > least[i] + 1e-4) {
            least[i] = floor;
            moved = true;
          }
        }
      }
    }
  }

  function turn(): void {
    const mix = new Map<number, number>();
    for (let i = 0; i < cloth.count; i++) {
      if (skirt[i] <= 0 || share[i] < 0.02) continue;
      const goal = share[i] + skirt[i] * (least[i] - share[i]);
      mix.clear();
      mix.set(hips, 0);
      for (let k = 0; k < 4; k++) {
        const bone = ownJoints[i * 4 + k];
        const w = own[i * 4 + k];
        if (w <= 0) continue;
        if (sideOf[bone]) mix.set(bone, (mix.get(bone) ?? 0) + (w * goal) / share[i]);
        else mix.set(hips, mix.get(hips)! + (w * (1 - goal)) / Math.max(1 - share[i], 1e-9));
      }
      if (1 - share[i] < 1e-6) mix.set(hips, 1 - goal);
      putTop(mix, joints, weights, i);
    }
  }
}
