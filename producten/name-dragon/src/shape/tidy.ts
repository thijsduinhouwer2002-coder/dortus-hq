/** Lager dan dit is een driehoek een streepje, daar kan een printprogramma over struikelen. */
const THIN = 0.0006;
/** Platter dan dit keuren de controles af. */
const FLAT = 0.00015;
/** Punten die zo dicht bij elkaar liggen, worden één punt. */
const NEAR = 0.0012;
/** Bij het schuiven van een punt mag de huid hooguit zoveel van zijn plek. */
const SKIN = 0.002;
/** Lukt het anders niet, dan mag een punt zoveel verschuiven. */
const LAST_RESORT = 0.02;

export type Surface = { positions: Float32Array; indices: Uint32Array; tags: Uint8Array };
export type Tidied = Surface & { /** Aantal platte driehoeken dat overbleef. */ flat: number };

/**
 * Haalt platte driehoekjes weg die overblijven als vlakken elkaar bijna in een punt snijden.
 * De huid blijft dicht en verschuift hooguit twee honderdste millimeter.
 */
export function tidy(source: Surface): Tidied {
  const { positions } = source;
  const triangles: number[][] = [];
  for (let i = 0; i < source.indices.length; i += 3) {
    triangles.push([source.indices[i]!, source.indices[i + 1]!, source.indices[i + 2]!, source.tags[i / 3]!]);
  }
  const length = (a: number, b: number) =>
    Math.hypot(positions[a * 3]! - positions[b * 3]!, positions[a * 3 + 1]! - positions[b * 3 + 1]!, positions[a * 3 + 2]! - positions[b * 3 + 2]!);
  const normal = (a: number, b: number, c: number): number[] => {
    const u = [0, 1, 2].map((k) => positions[b * 3 + k]! - positions[a * 3 + k]!);
    const v = [0, 1, 2].map((k) => positions[c * 3 + k]! - positions[a * 3 + k]!);
    return [u[1]! * v[2]! - u[2]! * v[1]!, u[2]! * v[0]! - u[0]! * v[2]!, u[0]! * v[1]! - u[1]! * v[0]!];
  };
  const area = (a: number, b: number, c: number) => Math.hypot(...normal(a, b, c));
  const height = (a: number, b: number, c: number) => area(a, b, c) / Math.max(length(a, b), length(b, c), length(c, a), 1e-12);

  /** Eén poging bij driehoek `at`. Zegt of er iets beter is geworden. */
  const improve = (at: number): boolean => {
    const around = new Map<number, number[]>();
    triangles.forEach((t, i) => {
      for (let k = 0; k < 3; k++) {
        const list = around.get(t[k]!);
        if (list) list.push(i);
        else around.set(t[k]!, [i]);
      }
    });
    const next = (v: number) => new Set(around.get(v)!.flatMap((i) => triangles[i]!.slice(0, 3)).filter((w) => w !== v));
    /** Maakt van twee punten één, als de huid daarbij heel blijft. */
    const merge = (keep: number, gone: number): boolean => {
      const near = next(keep);
      if ([...next(gone)].filter((v) => near.has(v)).length !== 2) return false;
      for (const i of around.get(gone)!) triangles[i] = triangles[i]!.map((v, k) => (k < 3 && v === gone ? keep : v));
      const kept = triangles.filter(([a, b, c]) => a !== b && b !== c && c !== a);
      triangles.length = 0;
      triangles.push(...kept);
      return true;
    };
    /** Legt de langste zijde van een plat driehoekje andersom. */
    const flip = (): boolean => {
      const flat = triangles[at]!;
      const k = [0, 1, 2].sort((p, q) => length(flat[q]!, flat[(q + 1) % 3]!) - length(flat[p]!, flat[(p + 1) % 3]!))[0]!;
      const a = flat[k]!, b = flat[(k + 1) % 3]!, top = flat[(k + 2) % 3]!;
      const other = around.get(a)!.find((i) => i !== at && [0, 1, 2].some((m) => triangles[i]![m] === b && triangles[i]![(m + 1) % 3] === a));
      if (other === undefined) return false;
      const far = triangles[other]!.slice(0, 3).find((v) => v !== a && v !== b)!;
      if (next(top).has(far)) return false;
      const thin = height(a, b, top);
      if (Math.min(height(a, far, top), height(far, b, top)) <= thin * 1.5) return false;
      const tag = triangles[other]![3]!;
      triangles[at] = [a, far, top, tag];
      triangles[other] = [far, b, top, tag];
      return true;
    };
    /** Schuift een punt langs een vlak of rand naar zijn buur, als de huid daarbij op zijn plek blijft. */
    const slide = (keep: number, gone: number): boolean => around.get(gone)!.every((i) => {
      const corners = triangles[i]!.slice(0, 3);
      if (corners.includes(keep) || height(corners[0]!, corners[1]!, corners[2]!) < FLAT) return true;
      const [old, fresh] = [corners, corners.map((v) => (v === gone ? keep : v))].map(([k, l, m]) => normal(k!, l!, m!)) as [number[], number[]];
      const shift = [0, 1, 2].reduce((sum, k) => sum + old[k]! * (positions[keep * 3 + k]! - positions[gone * 3 + k]!), 0) / Math.hypot(...old);
      const along = [0, 1, 2].reduce((sum, k) => sum + old[k]! * fresh[k]!, 0) / (Math.hypot(...old) * Math.hypot(...fresh));
      return Math.abs(shift) < SKIN && along > 0.99 && height(...(corners.map((v) => (v === gone ? keep : v)) as [number, number, number])) > THIN;
    }) && merge(keep, gone);
    const [a, b, c] = triangles[at]! as [number, number, number];
    const [p, q] = ([[a, b], [b, c], [c, a]] as [number, number][]).sort((s, t) => length(...s) - length(...t))[0]!;
    const short = length(p, q);
    return (short < NEAR && merge(p, q)) || flip()
      || ([[p, q], [q, p], [a, b], [b, a], [b, c], [c, b], [c, a], [a, c]] as [number, number][]).some(([keep, gone]) => slide(keep, gone))
      || (short < LAST_RESORT && merge(p, q));
  };
  for (let at = 0; at < triangles.length; ) {
    const [a, b, c] = triangles[at]! as [number, number, number];
    // Na elke verbetering opnieuw kijken, want de buren zijn ook veranderd.
    at = height(a, b, c) < THIN && improve(at) ? 0 : at + 1;
  }
  triangles.sort((s, t) => s[3]! - t[3]!);
  const used = [...new Set(triangles.flatMap((t) => t.slice(0, 3)))];
  const renumber = new Map(used.map((v, i) => [v, i]));
  return {
    positions: Float32Array.from(used.flatMap((v) => [positions[v * 3]!, positions[v * 3 + 1]!, positions[v * 3 + 2]!])),
    indices: Uint32Array.from(triangles.flatMap((t) => t.slice(0, 3).map((v) => renumber.get(v)!))),
    tags: Uint8Array.from(triangles, (t) => t[3]!),
    flat: triangles.filter(([a, b, c]) => height(a!, b!, c!) < FLAT).length,
  };
}
