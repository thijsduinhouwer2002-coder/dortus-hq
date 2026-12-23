const P1 = 0x9e3779b185ebca87n, P2 = 0xc2b2ae3d27d4eb4fn, P3 = 0x165667b19e3779f9n, P4 = 0x85ebca77c2b2ae63n, P5 = 0x27d4eb2f165667c5n;
const MASK = (1n << 64n) - 1n;
const times = (a: bigint, b: bigint) => (a * b) & MASK;
const turn = (v: bigint, by: bigint) => ((v << by) | (v >> (64n - by))) & MASK;
const mix = (sum: bigint, lane: bigint) => times(turn((sum + times(lane, P2)) & MASK, 31n), P1);

/** xxHash64 met zaad 0. */
export function xxh64(data: Uint8Array): bigint {
  const view = new DataView(data.buffer, data.byteOffset, data.byteLength);
  let at = 0;
  let hash: bigint;
  if (data.length >= 32) {
    const lanes = [(P1 + P2) & MASK, P2, 0n, -P1 & MASK];
    for (; at + 32 <= data.length; at += 32) lanes.forEach((v, i) => (lanes[i] = mix(v, view.getBigUint64(at + i * 8, true))));
    hash = [1n, 7n, 12n, 18n].reduce((sum, by, i) => (sum + turn(lanes[i]!, by)) & MASK, 0n);
    for (const lane of lanes) hash = (times(hash ^ mix(0n, lane), P1) + P4) & MASK;
  } else hash = P5;
  hash = (hash + BigInt(data.length)) & MASK;
  for (; at + 8 <= data.length; at += 8) hash = (times(turn(hash ^ mix(0n, view.getBigUint64(at, true)), 27n), P1) + P4) & MASK;
  if (at + 4 <= data.length) {
    hash = (times(turn(hash ^ times(BigInt(view.getUint32(at, true)), P1), 23n), P2) + P3) & MASK;
    at += 4;
  }
  for (; at < data.length; at++) hash = times(turn(hash ^ times(BigInt(data[at]!), P5), 11n), P1);
  hash = times(hash ^ (hash >> 33n), P2);
  hash = times(hash ^ (hash >> 29n), P3);
  return hash ^ (hash >> 32n);
}

const hashed = (what: string) => BigInt.asIntN(64, xxh64(new TextEncoder().encode(what))).toString();

/**
 * Unity noemt een onderdeel van een FBX niet bij naam maar bij een getal, gemaakt van soort en plek.
 * Voor het hoofdonderdeel en voor vormen is dit nagekeken aan prefabs uit openbare projecten, zie ids.test.ts.
 */
export const objectId = (path: string) => hashed(`Type:GameObject->//RootNode/root${path}0`);
export const partId = (type: string, path: string) => hashed(`Type:${type}->//RootNode/root${path}/${type}0`);
export const meshId = (name: string) => hashed(`Type:Mesh->${name}0`);

/** Het getal dat iets uit een ander bestand krijgt als dat bestand als geheel in een prefab hangt. */
export const nestedId = (instance: string, inner: string) =>
  BigInt.asUintN(63, BigInt(instance) ^ BigInt(inner)).toString();
