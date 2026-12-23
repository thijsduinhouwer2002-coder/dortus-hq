import { giet, Lijf, opschonen } from "./kern";
import { holte, knop, maten, rondom, type Maten } from "./gewricht";
import { koppen, type KopNaam } from "./koppen";
import { bol, boog, kiel, paal, samen, spiegel, staaf, vel, type V3, type Vorm } from "./vorm";

export type Keuze = {
  kop: KopNaam;
  /** Aantal wervels, zonder kop en staartpunt. */
  lengte: number;
  /** Lengte van de langste rib in mm. */
  ribben: number;
  staart: "pijl" | "vin" | "ratel";
  vinnen: "vleugels" | "vinnen" | "geen";
};

export type Stuk = {
  naam: string;
  lijf: Lijf;
  /** Plek van het gewricht aan de voorkant (de kop: aan de achterkant). */
  as: V3;
};

/** Gewricht j zit tussen stuk j en stuk j + 1. */
export type Skelet = { stukken: Stuk[]; assen: V3[]; maten: Maten[] };

const zacht = (a: number, b: number, t: number) => {
  const u = Math.min(1, Math.max(0, (t - a) / (b - a)));
  return u * u * (3 - 2 * u);
};

type Extra = "vleugel" | "borstvin" | "rugvin" | undefined;

function wervel(voor: Maten, na: Maten, steek: number, rib: number, extra: Extra): Lijf {
  const p = -steek;
  const delen: Vorm[] = [
    paal(p, na.kom, na.hoog, 1.6),
    staaf([-voor.kom - 1, 0, 1.5], [p, 0, 1.5], 3.6 * na.s, 4.4 * na.s),
  ];
  // Het stekeltje bovenop, tussen de twee gewrichten in.
  if (extra !== "rugvin") {
    const x = (-voor.kom + p + na.kom) / 2 - 0.6;
    delen.push(staaf([x + 0.5, 0, 4], [x - 1, 0, voor.hoog + 0.9], 1.9 * na.s, 0.9));
  }
  const zij: Vorm[] = [
    boog([p + 1, na.kom - 2, 1.2], [p + 1, rib * 0.62, 1.2], [p - rib * 0.34, rib, 0.7], 2.2 * na.s, 1.05, 10),
  ];
  let breed = rib + 4, vooruit = 2;
  if (extra === "vleugel") {
    const pols: V3 = [p + 17, 38, 1.4];
    const elleboog: V3 = [p + 6, 23, 1.4];
    zij.length = 0;
    zij.push(
      staaf([p + 1, 4, 1.6], elleboog, 3.3, 2.3), bol([elleboog[0], elleboog[1], 0.8], [3.1, 3.1, 3.2]),
      staaf(elleboog, pols, 2.3, 2), bol([pols[0], pols[1], 0.8], [3, 3, 3.1]),
      boog(pols, [p + 24, 39, 1.2], [p + 27, 44, 0.6], 1.8, 0.6),
      boog(pols, [p + 16, 62, 1.2], [p - 6, 80, 0.8], 1.9, 0.9, 12),
      boog(pols, [p + 8, 56, 1.2], [p - 16, 66, 0.8], 1.8, 0.9, 12),
      boog(pols, [p + 3, 48, 1.2], [p - 19, 51, 0.8], 1.7, 0.9, 12),
      // Dun vlies met holle rand tussen de vingers.
      vel([
        [pols[0], pols[1]], [p + 13, 56], [p + 5, 70], [p - 6, 80], [p - 6, 72], [p - 16, 66],
        [p - 11, 58], [p - 19, 51], [p - 9, 44], [p - 5, 35], [p + 6, 23],
      ], 0.8),
    );
    breed = 84; vooruit = 30 + p;
  }
  if (extra === "borstvin") {
    const tip = (i: number): V3 => [p - 5 - i * 3, 40 - i * 4.4, 0.8];
    zij.push(
      ...[0, 1, 2, 3].map((i) => boog([p + 1.5 - i * 0.6, 5, 1.4], [p + 4 - i * 3, 21 - i, 1.4], tip(i), 2.2, 0.9)),
      vel([[p + 2, 5], [p + 3, 18], [p - 1, 31], [p - 6, 40], ...[1, 2, 3].map((i) => [tip(i)[0], tip(i)[1]] as [number, number]), [p - 3, 7]], 1.2),
    );
    breed = 44;
  }
  const helften = spiegel(samen(1.4, ...zij));
  delen.push(helften);
  let hoog = 13;
  if (extra === "rugvin") {
    const voet = -voor.kom - 1.2, eind = p + na.kom - 0.6;
    const top: [number, number] = [eind - 13, 33];
    delen.push(kiel([[voet, 3], [voet - 1, 9], [voet - 8, 22], [top[0] + 4, 31.5], top, [eind - 5, 20], [eind, 9], [eind, 3]], 1));
    for (const i of [0, 1, 2, 3]) {
      const t = (i + 0.3) / 3.6;
      const x = voet - 1 + (eind - voet) * t;
      delen.push(staaf([x, 0, 4], [x + (top[0] + 3.4 - i * 0.9 - x) * 0.93, 0, 31 - i * 3.6], 1.9, 1.2));
    }
    hoog = 36;
  }
  const achter = p - Math.max(na.kom + 2, rib * 0.42 + 4, extra === "vleugel" ? 23 : 0, extra === "borstvin" ? 22 : 0, extra === "rugvin" ? 16 : 0);
  return afwerken(() => giet(samen(1.6, ...delen), [achter, -breed, 0], [vooruit, breed, hoog]), voor, na, p);
}

function afwerken(maak: () => Lijf, voor: Maten, na?: Maten, p = 0): Lijf {
  return opschonen(() => {
    const uitkomst = Lijf.union([maak().subtract(rondom(voor)), knop(voor)]);
    return na ? uitkomst.subtract(holte(na).translate([p, 0, 0])) : uitkomst;
  });
}

function staartpunt(soort: Keuze["staart"], voor: Maten): Lijf {
  const x = -voor.kom - 1;
  const steel = staaf([x, 0, 1.4], [x - 6, 0, 1.4], 3.2 * voor.s, 2.6);
  if (soort === "pijl") {
    const vorm = samen(1.2, steel, staaf([x - 4, 0, 1.4], [x - 34, 0, 0.8], 2.8, 0.9),
      spiegel(samen(1,
        vel([[x - 8, -1], [x - 12, 5], [x - 13, 14], [x - 20, 9.5], [x - 35, 0], [x - 35, -1]], 2),
        boog([x - 9, 1, 1.2], [x - 11, 7, 1.2], [x - 13, 15, 0.7], 2.1, 0.9),
        boog([x - 13, 15, 0.7], [x - 20, 9, 1.2], [x - 35, 0, 0.7], 1, 1),
      )));
    return afwerken(() => giet(vorm, [x - 39, -18, 0], [0, 18, 10]), voor);
  }
  if (soort === "vin") {
    const vorm = samen(1.2, steel,
      kiel([[x, 0], [x - 1, 5], [x - 9, 9], [x - 17, 21], [x - 27, 36], [x - 29, 36], [x - 23, 20], [x - 18, 11], [x - 23, 4], [x - 29, 0]], 1.1),
      staaf([x - 3, 0, 3], [x - 27, 0, 35], 2.4, 1.1),
      staaf([x - 6, 0, 3], [x - 23, 0, 23], 1.9, 1.1),
      staaf([x - 6, 0, 1.2], [x - 28, 0, 0.7], 2.4, 1.1));
    return afwerken(() => giet(vorm, [x - 33, -6, 0], [0, 6, 39]), voor);
  }
  const kralen = [4.9, 4.6, 4.2, 3.7, 3.1, 2.4];
  let plek = x - 5;
  const vorm = samen(0.8, steel, ...kralen.map((r) => {
    const kraal = bol([plek - r * 0.5, 0, r * 0.35], [r * 0.72, r * 1.15, r]);
    plek -= r * 1.12;
    return kraal;
  }));
  return afwerken(() => giet(vorm, [plek - 5, -8, 0], [0, 8, 9]), voor);
}

function naast(keuze: Keuze, i: number): number {
  if (i === 0) return 9;
  if (keuze.vinnen === "vleugels") return i === 1 ? 11 : i === 3 ? 13 : Infinity;
  if (keuze.vinnen === "vinnen") return i === 2 ? 11 : i === 3 ? 15 : Infinity;
  return Infinity;
}

export function maakSkelet(keuze: Keuze): Skelet {
  const n = keuze.lengte;
  if (!Number.isInteger(n) || n < 8 || n > 30) throw new Error("Kies 8 tot 30 wervels");
  if (keuze.ribben < 9 || keuze.ribben > 24) throw new Error("Kies ribben van 9 tot 24 mm");
  // Gewrichten worden naar de staart toe kleiner, de ruimte blijft overal gelijk.
  const gewrichten = Array.from({ length: n + 1 }, (_, i) => maten(1 - 0.24 * zacht(0.45, 1, i / n)));
  const kop = koppen[keuze.kop];
  const stukken: Stuk[] = [{ naam: "kop", lijf: opschonen(() => giet(kop.vorm, kop.laag, kop.hoog).subtract(holte(gewrichten[0]!))), as: [0, 0, 0] }];
  const assen: V3[] = [[0, 0, 0]];
  const rugvin = Math.round(n * 0.4);
  let x = 0;
  for (let i = 0; i < n; i++) {
    const t = i / (n - 1);
    let extra: Extra;
    if (keuze.vinnen === "vleugels" && i === 2) extra = "vleugel";
    if (keuze.vinnen === "vinnen" && i === 1) extra = "borstvin";
    if (keuze.vinnen === "vinnen" && i === rugvin) extra = "rugvin";
    const voor = gewrichten[i]!, na = gewrichten[i + 1]!;
    const steek = extra === "rugvin" ? 21 : extra === "vleugel" ? 17 : 13.6 * (voor.s + na.s) / 2;
    const vol = na.kom + 1 + (keuze.ribben - na.kom - 1) * zacht(-0.12, 0.22, t) * (1 - zacht(0.42, 0.95, t));
    // Naast een vleugel of borstvin is minder plaats, dus daar zijn de ribben korter.
    const rib = Math.min(vol, naast(keuze, i));
    stukken.push({ naam: `wervel ${i + 1}`, lijf: wervel(voor, na, steek, rib, extra).translate([x, 0, 0]), as: [x, 0, 0] });
    x -= steek;
    assen.push([x, 0, 0]);
  }
  stukken.push({ naam: "staart", lijf: staartpunt(keuze.staart, gewrichten[n]!).translate([x, 0, 0]), as: [x, 0, 0] });
  return { stukken, assen, maten: gewrichten };
}

/** Draait elk gewricht `hoeken[j]` graden, zodat het hele dier in een bocht ligt. */
export function buig(skelet: Skelet, hoeken: number[]): Lijf[] {
  let plek: V3 = [0, 0, 0], hoek = 0;
  return skelet.stukken.map((stuk, i) => {
    if (i > 0) {
      const vorige = skelet.assen[Math.max(0, i - 2)]!, nu = skelet.assen[i - 1]!;
      const d = nu[0] - vorige[0], r = (hoek * Math.PI) / 180;
      plek = [plek[0] + d * Math.cos(r), plek[1] + d * Math.sin(r), 0];
      hoek += hoeken[i - 1] ?? 0;
    }
    return stuk.lijf.translate([-stuk.as[0], 0, 0]).rotate([0, 0, hoek]).translate(plek);
  });
}

/** Kleinste gelijke bocht per gewricht waarmee het hele dier op het bed past, of niets als dat niet lukt. */
export function bedstand(skelet: Skelet, bed = 250): { hoek: number; lijven: Lijf[] } | undefined {
  for (let hoek = 0; hoek <= 18; hoek++) {
    const lijven = buig(skelet, skelet.assen.map(() => hoek));
    const dozen = lijven.map((l) => l.boundingBox());
    const past = [0, 1].every((i) => Math.max(...dozen.map((d) => d.max[i]!)) - Math.min(...dozen.map((d) => d.min[i]!)) <= bed);
    if (past) return { hoek, lijven };
    for (const l of lijven) l.delete();
  }
  return undefined;
}
