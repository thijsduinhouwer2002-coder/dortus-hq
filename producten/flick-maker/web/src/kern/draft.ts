import type { CrossSection, Manifold } from "manifold-3d";
import type { Matrix } from "../check";
import type { Part } from "../model";
import { outlines, readable } from "../text/letters";
import { Bin, loadManifold } from "./manifold";
import { sections } from "./shapes";
import type { FitId, Flick, Kern, Options, SizeId } from "./types";

/**
 * Voorbeeldkern: kokers die in elkaar staan, elk een vaste stap kleiner en naar boven iets smaller.
 * De maten kloppen met elkaar en worden getest, maar niemand heeft deze vorm ooit geprint.
 */

const WALL = 1.2;
const HANDLE_WALL = 2;
const HEIGHT: Record<SizeId, number> = { small: 90, medium: 116, large: 150 };
const GAP: Record<FitId, number> = { tight: 0.35, normal: 0.4, loose: 0.45 };

/** Zoveel moet er in elkaar blijven steken als de printer 0,1 mm te ruim print. */
const OVERLAP = 15;
const PRINTER_ERROR = 0.1;
/** Zo ver blijven de delen op het scherm van klemmen af. */
const ALMOST = 0.03;

const CAP_PLATE = 3;
const CAP_PLUG = 6;
/** Speling onder en rond de stop van de bodem. */
const CAP_GAP = 0.4;
const LETTER_DEPTH = 0.8;

export const draftKern: Kern = {
  status: "draft",
  shapes: sections.map(({ id, name, icon, showEnd }) => ({ id, name, icon, showEnd })),
  build,
};

async function build(options: Options): Promise<Flick> {
  const section = sections.find((s) => s.id === options.shape);
  if (!section) throw new Error(`Unknown shape: ${options.shape}`);
  const wasm = await loadManifold();
  const { CrossSection, Manifold } = wasm;
  const bin = new Bin();
  const { keep } = bin;

  const gap = GAP[options.fit];
  const height = HEIGHT[options.size];
  const step = WALL + gap;
  const taper = (gap + PRINTER_ERROR) / (height - OVERLAP);
  const slide = (gap - ALMOST) / taper;
  const lift = CAP_PLUG + CAP_GAP;
  const handleHeight = height + lift;

  /** Schuift een omtrek overal evenveel naar binnen of buiten. */
  const inset = (shape: CrossSection, by: number): CrossSection => {
    if (by === 0) return shape;
    const result = keep(keep(shape.offset(-by, "Miter", 4)).simplify(0.01));
    if (result.numContour() !== 1) throw new Error(`${section.name} is too thin for this many pieces.`);
    return result;
  };

  /**
   * Trekt een omtrek omhoog en laat hem daarbij overal even hard smaller worden.
   * De bovenkant wordt eerst gemaakt en de onderkant daaruit teruggerekend. Zo hebben beide evenveel
   * punten en klapt geen enkel randje om, ook niet in een scherpe hoek.
   */
  const column = (shape: CrossSection, tall: number): Manifold => {
    const by = taper * tall;
    const top = inset(shape, by);
    const bottom = new Map<string, [number, number]>();
    for (const polygon of top.toPolygons()) {
      const normal = (from: number, to: number) => {
        const a = polygon.at(from % polygon.length)!, b = polygon.at(to % polygon.length)!;
        const length = Math.hypot(b[0] - a[0], b[1] - a[1]);
        return [(b[1] - a[1]) / length, -(b[0] - a[0]) / length] as const;
      };
      polygon.forEach((point, i) => {
        const before = normal(i - 1, i), after = normal(i, i + 1);
        const scale = by / (1 + before[0] * after[0] + before[1] * after[1]);
        bottom.set(point.join(), [point[0] + (before[0] + after[0]) * scale, point[1] + (before[1] + after[1]) * scale]);
      });
    }
    return keep(
      keep(top.extrude(tall)).warp((v) => {
        if (v[2] > tall / 2) return;
        const moved = bottom.get(`${v[0]},${v[1]}`);
        if (!moved) throw new Error("A point went missing while shaping.");
        [v[0], v[1]] = moved;
      }),
    );
  };

  try {
    const raw = keep(keep(new CrossSection([section.outline])).simplify(0.01));
    // Alleen houden wat overblijft als je er alle stappen af haalt. Dan hebben alle kokers dezelfde
    // hoeken en is de ruimte ertussen overal gelijk.
    const depth = section.pieces * step + taper * handleHeight;
    const base = inset(inset(raw, depth), -depth);

    // Het handvat met daarop de naam.
    const cavity = base;
    const outer = keep(keep(base.offset(HANDLE_WALL, "Round", 2, 48)).simplify(0.01));
    const { max } = outer.bounds();
    const solids = [column(outer, handleHeight)];
    const plateTop = section.sword ? handleHeight - 24 : handleHeight - 4;
    const front = plateFront(outer, section.plate);
    solids.push(keep(keep(Manifold.cube([section.plate, -front, plateTop])).translate([-section.plate / 2, front, 0])));
    if (section.sword) solids.push(guard());
    const body = keep(Manifold.union(solids));

    const { text, skipped } = readable(options.text);
    let letterId = -1;
    let grip = body;
    if (text) {
      const flat = keep(CrossSection.nonZero(outlines(text)));
      const box = flat.bounds();
      const high = Math.max(box.max[1], 1) - Math.min(box.min[1], 0);
      const size = Math.min((section.plate - 3) / high, (plateTop - 8) / (box.max[0] - box.min[0]));
      const middle = [(box.min[0] + box.max[0]) / 2, (Math.max(box.max[1], 1) + Math.min(box.min[1], 0)) / 2] as const;
      const placed = keep(keep(keep(flat.translate([-middle[0], -middle[1]])).scale(size)).simplify(0.02));
      const sunk = 0.4;
      // Plat neerleggen, rechtop zetten met de voorkant naar -y, en dan een kwartslag: van onder naar boven.
      const letters = keep(
        keep(keep(keep(placed.rotate(90)).extrude(LETTER_DEPTH + sunk)).rotate([90, 0, 0]))
          .translate([0, front + sunk, plateTop / 2]),
      );
      const original = keep(letters.asOriginal());
      letterId = original.originalID();
      grip = keep(body.add(original));
    }
    const handle = keep(grip.subtract(column(cavity, handleHeight)));

    const parts: Part[] = [toPart("Handle", "#2f3b52", handle, letterId)];

    // De kokers, van buiten naar binnen. De binnenste is massief.
    for (let i = 1; i <= section.pieces; i++) {
      const last = i === section.pieces;
      const shell = inset(base, i * step - WALL);
      const solid = column(shell, height);
      const piece = last
        ? keep(solid.add(tip(shell)))
        : keep(solid.subtract(column(inset(base, i * step), height)));
      parts.push(toPart(last ? "Tip" : `Piece ${i}`, shade(section.colors, (i - 1) / (section.pieces - 1)), piece));
    }

    // De bodem ligt naast het handvat op het bed.
    const plug = inset(cavity, CAP_GAP / 2);
    const aside = 2 * max[0] + (section.sword ? 16 : 0) + 8;
    const cap = keep(
      keep(keep(outer.extrude(CAP_PLATE)).add(keep(column(plug, CAP_PLATE + CAP_PLUG)))).translate([aside, 0, 0]),
    );
    parts.push(toPart("Cap", "#2f3b52", cap));

    const pose = (extended: number): Record<string, Matrix> => {
      const result: Record<string, Matrix> = { Cap: shift(-aside, 0, -CAP_PLATE - 0.05) };
      for (let i = 1; i <= section.pieces; i++) {
        const name = i === section.pieces ? "Tip" : `Piece ${i}`;
        result[name] = shift(0, 0, lift + extended * (i * slide - lift));
      }
      return result;
    };
    const point = section.sword ? TIP : 0;
    return {
      print: { parts },
      pose,
      handle: "Handle",
      clearance: gap,
      closedLength: CAP_PLATE + lift + height + point,
      openLength: CAP_PLATE + section.pieces * slide + height + point,
      skipped,
    };

    /** Stootplaat: loopt schuin uit, zodat hij zonder steun op het handvat past. */
    function guard(): Manifold {
      const wide = 13, thick = 6, z = handleHeight - wide - thick;
      const slice = (grow: number, from: number, to: number) =>
        keep(keep(keep(outer.scale([1 + grow / max[0], 1 + (grow * 0.15) / max[1]])).extrude(to - from)).translate([0, 0, from]));
      return keep(Manifold.hull([slice(0, z, z + 0.1), slice(wide, handleHeight - thick, handleHeight)]));
    }

    /** Punt van het zwaard, met een stompe top. Bij andere vormen alleen een klein schuin randje. */
    function tip(shell: CrossSection): Manifold {
      const top = inset(shell, taper * height);
      const tall = section!.sword ? TIP : 0.8;
      return keep(keep(top.extrude(tall, 0, 0, section!.sword ? [0.16, 0.6] : 0.9)).translate([0, 0, height]));
    }
  } finally {
    bin.empty();
  }

  function toPart(name: string, color: string, solid: Manifold, accentId = -1): Part {
    const mesh = solid.getMesh();
    const accent: [number, number][] = [];
    if (accentId >= 0) {
      mesh.runOriginalID.forEach((id, run) => {
        if (id === accentId) accent.push([mesh.runIndex[run]!, mesh.runIndex[run + 1]!]);
      });
    }
    const positions = new Float32Array((mesh.vertProperties.length / mesh.numProp) * 3);
    for (let i = 0; i < positions.length / 3; i++) {
      for (let k = 0; k < 3; k++) positions[i * 3 + k] = mesh.vertProperties[i * mesh.numProp + k]!;
    }
    return { name, color, positions, indices: mesh.triVerts.slice(), accent: accent.length ? accent : undefined };
  }
}

const TIP = 26;

/** Hoe ver naar voren het naamplaatje moet liggen om plat te zijn en niet weg te zakken tussen twee punten. */
function plateFront(outer: CrossSection, width: number): number {
  const points = outer.toPolygons().flat().filter(([x, y]) => y < 0 && Math.abs(x) <= width * 1.2);
  return Math.min(...points.map(([, y]) => y)) - 0.6;
}

function shift(x: number, y: number, z: number): Matrix {
  return [1, 0, 0, x, 0, 1, 0, y, 0, 0, 1, z];
}

/** Een kleur tussen twee kleuren in, van handvat naar punt. */
function shade(colors: [string, string], t: number): string {
  const [from, to] = colors.map((c) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16))) as [number[], number[]];
  return `#${from.map((v, k) => Math.round(v + (to[k]! - v) * t).toString(16).padStart(2, "0")).join("")}`;
}
