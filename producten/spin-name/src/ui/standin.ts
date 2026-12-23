import * as THREE from "three";
import type { Generator, Model, Part, Values } from "../model";

/** Tijdelijke vorm met dezelfde afspraak als src/shape, zodat het scherm alvast werkt. */

type Point = [number, number, number];
export type Gear = {
  part: string;
  letterPart?: string;
  letter: string;
  origin: Point;
  axis: Point;
  teeth: number;
  ratio: number;
};
export type Design = {
  model: Model;
  view: Model;
  gears: Gear[];
  driver: string;
  angles(turn: number): Record<string, number>;
  letterHeight: number;
  size: Point;
  skipped: string[];
};

export const MAX_LETTERS = 12;
export const ready: Promise<unknown> = Promise.resolve();
export const cleanName = (text: string) =>
  text.normalize("NFD").replace(/[^a-z0-9]/gi, "").toUpperCase().slice(0, MAX_LETTERS);

export function createSpinName(name: string): Generator {
  return {
    id: "spin-name",
    name: "Spin Name",
    settings: [
      { key: "letter", label: "Letter height", min: 10, max: 30, step: 1, default: 18, unit: "mm" },
      { key: "gap", label: "Gap between parts", min: 0.25, max: 0.6, step: 0.05, default: 0.35, unit: "mm" },
    ],
    build: (values) => design(name, values).model,
  };
}

export function design(name: string, values: Values): Design {
  const height = values.letter!;
  const radius = height * 0.8;
  const letters = [...name];
  const parts: Part[] = [];
  const gears: Gear[] = [];
  const end: Record<string, number> = {};
  const width = letters.length * radius * 2;
  const plate = new THREE.BoxGeometry(width + 8, radius * 4.6, 2).translate(0, -radius * 0.9, 1);
  parts.push(toPart("Frame", "#333333", plate));

  letters.forEach((letter, i) => {
    const x = (i - (letters.length - 1) / 2) * radius * 2;
    const start = 70 + i * 67;
    const direction = i % 2 ? 1 : -1;
    const turn = THREE.MathUtils.degToRad(-direction * start);
    const gear = `Gear ${i + 1}`;
    const text = `${gear} letter`;
    parts.push(toPart(gear, "#ffffff", cog(radius, 14).rotateZ(turn).translate(x, 0, 2.4)));
    parts.push(toPart(text, "#ffffff", glyph(letter, height).rotateZ(turn).translate(x, 0, 6.4)));
    gears.push({ part: gear, letterPart: text, letter, origin: [x, 0, 0], axis: [0, 0, 1], teeth: 14, ratio: 1 });
    end[gear] = end[text] = direction * start;
  });
  parts.push(toPart("Wheel", "#ffffff", cog(radius * 1.3, 20).translate(0, -radius * 2.3, 2.4)));
  end.Wheel = -360;
  gears.push({ part: "Wheel", letter: "", origin: [0, -radius * 2.3, 0], axis: [0, 0, 1], teeth: 20, ratio: 1 });

  const model = { parts };
  return {
    model,
    view: model,
    gears,
    driver: "Wheel",
    angles: (turn) => Object.fromEntries(Object.entries(end).map(([part, angle]) => [part, angle * turn])),
    letterHeight: height,
    size: [width + 8, radius * 4.6, 8],
    skipped: [],
  };
}

function cog(radius: number, teeth: number): THREE.BufferGeometry {
  const shape = new THREE.Shape();
  for (let i = 0; i < teeth * 4; i++) {
    const r = i % 4 < 2 ? radius * 1.04 : radius * 0.9;
    const a = (i / (teeth * 4)) * Math.PI * 2;
    if (i) shape.lineTo(Math.cos(a) * r, Math.sin(a) * r);
    else shape.moveTo(r, 0);
  }
  if (teeth === 20) {
    shape.holes.push(new THREE.Path().absarc(0, -radius * 0.55, radius * 0.24, 0, Math.PI * 2, true));
  }
  return new THREE.ExtrudeGeometry(shape, { depth: 4, bevelEnabled: false });
}

function glyph(letter: string, height: number): THREE.BufferGeometry {
  const size = 40;
  const canvas = Object.assign(document.createElement("canvas"), { width: size * 2, height: size * 2 });
  const context = canvas.getContext("2d")!;
  context.font = `900 ${size * 1.35}px sans-serif`;
  context.textAlign = "center";
  context.textBaseline = "alphabetic";
  context.fillText(letter, size, size * 1.5);
  const { data } = context.getImageData(0, 0, size * 2, size * 2);
  const step = height / size;
  const positions: number[] = [];
  for (let y = 0; y < size * 2; y++) {
    for (let x = 0; x < size * 2; x++) {
      const from = x;
      while (x < size * 2 && data[(y * size * 2 + x) * 4 + 3]! > 128) x++;
      if (x === from) continue;
      const box = new THREE.BoxGeometry((x - from) * step, step, 1.6)
        .translate(((x + from) / 2 - size) * step, (size - y) * step, 0.8)
        .toNonIndexed();
      positions.push(...box.getAttribute("position").array);
    }
  }
  return new THREE.BufferGeometry().setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
}

function toPart(name: string, color: string, geometry: THREE.BufferGeometry): Part {
  const positions = geometry.getAttribute("position").array as Float32Array;
  const indices = geometry.index
    ? Uint32Array.from(geometry.index.array)
    : Uint32Array.from({ length: positions.length / 3 }, (_, i) => i);
  return { name, color, positions, indices };
}
