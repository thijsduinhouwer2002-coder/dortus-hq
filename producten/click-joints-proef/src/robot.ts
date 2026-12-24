/** Leest robot.bin en zet er een robot van in elkaar waarin elk gewricht apart tevoorschijn kan komen. */
import * as THREE from "three";
import type { JointData } from "./bend";

interface Piece { naam: string; plek: number; punten: number; index: number }

export interface Joint extends JointData {
  /** Draait mee met het gewricht. Staat in het draaipunt, in millimeter. */
  node: THREE.Group;
  meshes: THREE.Mesh[];
  /** 0 is dicht, 1 is helemaal zichtbaar. */
  reveal: (amount: number) => void;
  /** 0 is gewoon, 1 is rood: voorbij de stop. */
  warn: (amount: number) => void;
}

export interface Robot { root: THREE.Group; joints: Joint[]; meshes: THREE.Mesh[] }

/** De kleuren uit het Blender-bestand, plus goud voor de vlakken die Click Joints heeft gemaakt. */
const COLORS = [[0.896, 0.88, 0.823], [1, 0.144, 0.014], [0.014, 0.058, 0.434], [0.27, 0.301, 0.366], [0.042, 0.051, 0.074], [0.007, 0.009, 0.013], [0.074, 0.871, 1], [0.95, 0.5, 0.06], [0.95, 0.5, 0.06], [0.95, 0.5, 0.06]];

export async function unpack(file: Response): Promise<{ stukken: Piece[]; gewrichten: JointData[]; data: ArrayBuffer }> {
  if (!file.ok || !file.body) throw new Error(`robot.bin: ${file.status}`);
  const all = await new Response(file.body.pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
  const length = new DataView(all).getUint32(0, true);
  return { ...JSON.parse(new TextDecoder().decode(new Uint8Array(all, 4, length))), data: all.slice(4 + length) };
}

/** De getallen zijn bewaard als verschil met de vorige. Hier komt de echte waarde terug. */
function sum<T extends Int16Array | Int8Array | Uint16Array>(array: T, step: number): T {
  for (let i = step; i < array.length; i++) array[i]! += array[i - step]!;
  return array;
}

function geometry(piece: Piece, data: ArrayBuffer): THREE.BufferGeometry {
  const pad = (n: number) => Math.ceil(n / 4) * 4;
  const position = sum(new Int16Array(data, piece.plek, piece.punten * 3), 3), after = piece.plek + pad(piece.punten * 6);
  const extra = sum(new Int8Array(data, after, piece.punten * 4), 4), index = sum(new Uint16Array(data, after + piece.punten * 4, piece.index), 1);
  const mm = new Float32Array(position.length), normal = new Int8Array(piece.punten * 3), color = new Float32Array(piece.punten * 3);
  for (let i = 0; i < position.length; i++) mm[i] = position[i]! / 100;
  for (let i = 0; i < piece.punten; i++) {
    normal.set(extra.subarray(i * 4, i * 4 + 3), i * 3);
    color.set(COLORS[extra[i * 4 + 3]!]!, i * 3);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.BufferAttribute(mm, 3));
  g.setAttribute("normal", new THREE.BufferAttribute(normal, 3, true));
  g.setAttribute("color", new THREE.BufferAttribute(color, 3));
  g.setIndex(new THREE.BufferAttribute(index, 1));
  return g;
}

/** Rond elk gewricht ligt een bol. Zolang het gewricht er niet is, zie je daarin de dichte huid. Groeit de bol, dan
 *  verdwijnt de huid en zie je wat Click Joints heeft gemaakt. Zo klopt elke combinatie van gewrichten.
 *  zone.xyz is het midden, zone.w hoever de bol nu is, size hoe groot hij wordt aan deze kant. */
interface Zone { zone: THREE.Vector4; size: { value: number }; warn: { value: number } }

function material(zones: Zone[], skin: boolean): THREE.MeshStandardMaterial {
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.42, metalness: 0 });
  m.onBeforeCompile = (shader) => {
    zones.forEach((z, i) => Object.assign(shader.uniforms, { [`zone${i}`]: { value: z.zone }, [`size${i}`]: z.size, [`warn${i}`]: z.warn }));
    shader.vertexShader = shader.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vMm;").replace("#include <begin_vertex>", "#include <begin_vertex>\nvMm = position;");
    const uniforms = zones.map((_, i) => `uniform vec4 zone${i}; uniform float size${i}; uniform float warn${i};`).join("\n");
    const steps = zones.map((_, i) => `{
      float d = distance(vMm, zone${i}.xyz);
      ${skin ? `if (d < zone${i}.w) discard;` : `if (d < size${i} && d > zone${i}.w) discard;`}
      if (zone${i}.w > 0.0 && zone${i}.w < size${i}) edge = max(edge, 1.0 - smoothstep(0.0, 1.6, abs(d - zone${i}.w)));
      hot = max(hot, warn${i} * (1.0 - smoothstep(size${i} * 0.7, size${i} * 1.5, d)));
    }`).join("\n");
    shader.fragmentShader = shader.fragmentShader.replace("#include <common>", `#include <common>\nvarying vec3 vMm;\n${uniforms}`)
      .replace("#include <color_fragment>", `#include <color_fragment>\nfloat edge = 0.0, hot = 0.0;\n${steps}\ndiffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.85, 0.02, 0.02), hot * 0.85);`)
      .replace("#include <emissivemap_fragment>", "#include <emissivemap_fragment>\ntotalEmissiveRadiance += vec3(1.0, 0.62, 0.12) * edge;");
  };
  m.customProgramCacheKey = () => `${zones.length}${skin}`;
  return m;
}

export function assemble(file: { stukken: Piece[]; gewrichten: JointData[]; data: ArrayBuffer }): Robot {
  const { stukken, gewrichten, data } = file;
  const root = new THREE.Group(), meshes: THREE.Mesh[] = [], parts = new Map<string, { node: THREE.Object3D; middle: THREE.Vector3 }>();
  const shape = (name: string) => geometry(stukken.find((s) => s.naam === name.replaceAll(" ", "_"))!, data);
  const zones = gewrichten.map((g) => {
    const zone = new THREE.Vector4(...g.midden, 0), warn = { value: 0 };
    return { parent: { zone, warn, size: { value: g.straal_ouder } }, child: { zone, warn, size: { value: g.straal_deel } }, full: Math.max(g.straal_ouder, g.straal_deel) + 2 };
  });
  const add = (name: string, part: string, material: THREE.Material, node: THREE.Object3D, middle: THREE.Vector3) => {
    const mesh = new THREE.Mesh(shape(name), material);
    mesh.name = part;
    mesh.position.copy(middle).negate();
    mesh.castShadow = mesh.receiveShadow = true;
    node.add(mesh);
    meshes.push(mesh);
    return mesh;
  };
  const own = (part: string) => gewrichten.flatMap((g, i) => (g.ouder === part ? [zones[i]!.parent] : g.deel === part ? [zones[i]!.child] : []));
  parts.set("body", { node: root, middle: new THREE.Vector3() });
  add("body", "body", material(own("body"), false), root, new THREE.Vector3());
  const joints = gewrichten.map((g, i): Joint => {
    const above = parts.get(g.ouder)!, middle = new THREE.Vector3(...g.midden), node = new THREE.Group(), zone = zones[i]!;
    node.position.copy(middle).sub(above.middle);
    above.node.add(node);
    parts.set(g.deel, { node, middle });
    const mesh = add(g.deel, g.deel, material(own(g.deel), false), node, middle);
    const skin = add(`huid_${i}`, g.deel, material([zone.child], true), above.node, above.middle);
    return {
      ...g, node, meshes: [mesh, skin],
      reveal: (amount) => {
        zone.parent.zone.w = amount >= 1 ? 1000 : amount * zone.full;
        skin.visible = amount < 1;
      },
      warn: (amount) => { zone.parent.warn.value = amount; },
    };
  });
  return { root, joints, meshes };
}
