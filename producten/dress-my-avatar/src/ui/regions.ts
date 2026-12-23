import type { Figure, Surface } from "../model";

type Region = "head" | "torso" | "legs" | "feet";

const regionOf = (human: string): Region =>
  /Foot|Toes/.test(human) ? "feet" : /Leg|hips/.test(human) ? "legs" : /head|neck|Eye|jaw/.test(human) ? "head" : "torso";

/** Op welke delen van het lichaam een kledingstuk vooral zit. */
function regions(figure: Figure, { joints, weights }: Surface): Set<Region> {
  const place: Region[] = [];
  figure.bones.forEach(({ human, parent }) => place.push(human ? regionOf(human) : (place[parent] ?? "torso")));
  const share = new Map<Region, number>();
  joints.forEach((joint, i) => share.set(place[joint]!, (share.get(place[joint]!) ?? 0) + weights[i]!));
  const total = [...share.values()].reduce((a, b) => a + b, 0);
  return new Set([...share].filter(([, part]) => part > total * 0.2).map(([region]) => region));
}

/** Nummers van de kleding die de avatar al aan had en die op dezelfde plek zit als wat hij nu aantrekt. */
export function replaced(avatar: Figure, garment: Figure): Set<number> {
  const covered = new Set(garment.surfaces.filter((s) => s.kind === "clothes").flatMap((s) => [...regions(garment, s)]));
  return new Set(avatar.surfaces.flatMap((s, i) => (s.kind === "clothes" && [...regions(avatar, s)].some((r) => covered.has(r)) ? [i] : [])));
}
