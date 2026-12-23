/**
 * De afspraak tussen inlezen, passen, meten en opslaan. Alleen gewone getallenlijsten, dus elk deel
 * is los te testen en kan in een rekenwerker draaien.
 *
 * - Maten in meter, Y omhoog, de figuur kijkt naar +Z, voeten rond y = 0. Inlezen zet alles zo neer.
 * - Alles staat in de ruststand (T-houding of bijna). Punten staan al in de wereld, niet per bot.
 * - Driehoeken staan van buitenaf gezien tegen de klok in.
 * - Matrixen zijn 16 getallen, kolom voor kolom, net als in three.js.
 */

/** Namen van menselijke botten volgens VRM 1.0, bijvoorbeeld "hips", "leftUpperArm" of "rightFoot". */
export type HumanBone = string;

export type Bone = {
  /** Naam in het bestand. */
  name: string;
  /** Welk menselijk bot dit is. Leeg voor haar, rokken en andere extra botten. */
  human?: HumanBone;
  /** Nummer van het bot erboven in dezelfde lijst, -1 voor het bovenste. Een ouder staat altijd eerder in de lijst. */
  parent: number;
  /** Stand in de wereld in de ruststand. */
  rest: Float32Array;
  /** Nummer in `nodes` van het GLB- of VRM-bestand. Ontbreekt bij FBX en zelfgemaakte figuren. */
  node?: number;
};

export type Kind = "body" | "face" | "hair" | "clothes" | "other";

export type Surface = {
  name: string;
  kind: Kind;
  /** Nummer in `Figure.materials`. */
  material: number;
  /** x, y, z per punt. */
  positions: Float32Array;
  normals: Float32Array;
  /** u, v per punt met de oorsprong linksboven, zoals in glTF. Mag leeg zijn. */
  uvs: Float32Array;
  indices: Uint32Array;
  /** Vier botnummers per punt, uit `Figure.bones`. */
  joints: Uint16Array;
  /** Vier gewichten per punt, samen 1. */
  weights: Float32Array;
};

export type Material = {
  name: string;
  /** Rood, groen, blauw en dekking, van 0 tot 1, lineair zoals in glTF. */
  color: [number, number, number, number];
  /** Plaatje als PNG of JPG, zoals het in het bestand zat. */
  image?: Picture;
  alpha: "opaque" | "mask" | "blend";
  doubleSided: boolean;
  toon?: Toon;
};

/** Tekenfilmschaduw (MToon) in de maten van VRM 1: kleuren lineair, breedte in meters. */
export type Toon = {
  shade: [number, number, number];
  shadeImage?: Picture;
  shift: number;
  toony: number;
  outline?: { width: number; color: [number, number, number] };
};

export type Picture = { mime: string; data: Uint8Array };

export type Figure = {
  name: string;
  format: "vrm0" | "vrm1" | "glb" | "fbx";
  bones: Bone[];
  surfaces: Surface[];
  materials: Material[];
};

/**
 * Een kledingstuk is een figuur waarvan alleen `kind: "clothes"` wordt aangetrokken. Zit het lijf waarvoor
 * het gemaakt is er ook in ("body"), dan mag het passen dat gebruiken. Het moet ook zonder kunnen.
 */
export type Fit = (avatar: Figure, garment: Figure) => Fitted;

export type Fitted = {
  /** Alleen de aangetrokken kleding. `joints` wijst naar `avatar.bones`, `material` naar `garment.materials`. */
  surfaces: Surface[];
  /** Hoelang het rekenen duurde. */
  milliseconds: number;
  /** Wat de gebruiker moet weten, bijvoorbeeld een bot dat niet herkend is. */
  warnings: string[];
};

/**
 * Eén houding: per menselijk bot een draaiing (quaternion x, y, z, w) om de assen van de wereld, om het gewricht heen,
 * vanuit de ruststand. Kinderen draaien mee met hun ouder.
 */
export type Pose = { name: string; turns: Record<HumanBone, [number, number, number, number]> };

export type Measured = {
  /** Per houding welk deel (0 tot 1) van de lijfpunten onder de kleding door de stof steekt. */
  poses: { name: string; through: number }[];
  /** Grootste en middelste rek van de randen van de stof, 1 is ongewijzigd. */
  stretch: { worst: number; median: number };
  milliseconds: number;
  /** Onder 60 seconden en in elke houding onder 0,01. Deze grenzen staan vast. */
  passed: boolean;
};

export type Measure = (avatar: Figure, garment: Figure, fitted: Fitted) => Measured;

/** Huid die onder de kleding nooit te zien hoort te zijn. */
export type Hidden = {
  /** Per nummer in `avatar.surfaces` welke driehoeken weg mogen: 0 is de eerste drie getallen van `indices`. */
  triangles: Map<number, Uint32Array>;
  milliseconds: number;
  warnings: string[];
};

/**
 * Maakt van het oorspronkelijke avatarbestand een nieuw VRM met de kleding erbij. De rest van het bestand blijft
 * zoals het was. `avatar` is hetzelfde bestand zoals het is ingelezen: `Bone.node` wijst terug naar het bestand.
 * `hidden` is huid onder de kleding die niet mee hoeft.
 * `leaveOut` zijn nummers in `avatar.surfaces` die niet meer mee moeten, zoals de kleding die de avatar al aan had.
 */
export type Save = (avatarFile: Uint8Array, avatar: Figure, garment: Figure, fitted: Fitted, leaveOut?: number[], hidden?: Hidden) => Uint8Array;
