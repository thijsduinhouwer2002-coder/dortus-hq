/** Bouwt het hele tafereel: model met voering, binnenkant, tandjes en schuiver, en zet alles op de stand van de rits. */
import * as THREE from "three";
import { balls, core, cut, findAxis, findSeam, lining, snap, triangles3, type Axis, type Seam } from "./cut";
import { pose, type Part } from "./model";
import { GLSL, warp, type Opening, type Vec3 } from "./warp";

const THICKNESS = 0.022;
const TOOTH = 0.034;
const TAPE = 0.078;

export type Inside = "candy" | "gold" | "chrome";
const INSIDE: Record<Inside, { colors: number[]; roughness: number; metalness: number }> = {
  candy: { colors: [0xe8413c, 0xf6b52e, 0x3aa6c9, 0x4fb477, 0xf27ea9, 0xfaf3e3], roughness: 0.18, metalness: 0 },
  gold: { colors: [0xe2ad4a], roughness: 0.2, metalness: 1 },
  chrome: { colors: [0xd8dde0], roughness: 0.08, metalness: 1 },
};
const BALL = 0.082;

interface Uniforms {
  [name: string]: { value: number };
}

const metal = new THREE.MeshStandardMaterial({ color: 0xc79a4b, roughness: 0.3, metalness: 1 });

/** Laat de videokaart het model openritsen. `tape` verft het zwarte lint langs de rand. */
function zipped<T extends THREE.Material>(material: T, uniforms: Uniforms, tape: boolean): T {
  material.onBeforeCompile = (shader) => {
    Object.assign(shader.uniforms, uniforms);
    shader.vertexShader = shader.vertexShader
      .replace("#include <common>", `#include <common>\nattribute float aSide; attribute float aAxis; attribute float aRim;\nvarying vec3 vRest; varying float vAxis; varying float vRim;\n${GLSL}`)
      .replace("#include <beginnormal_vertex>", `#include <beginnormal_vertex>
        {
          vec3 t1 = normalize(abs(objectNormal.y) < 0.9 ? cross(objectNormal, vec3(0.0, 1.0, 0.0)) : cross(objectNormal, vec3(1.0, 0.0, 0.0)));
          vec3 t2 = cross(objectNormal, t1);
          vec3 at = unzip(position, aSide, aAxis);
          vec3 n = cross(unzip(position + t1 * 0.002, aSide, aAxis) - at, unzip(position + t2 * 0.002, aSide, aAxis) - at);
          if (dot(n, n) > 1e-16) objectNormal = normalize(n);
        }`)
      .replace("#include <begin_vertex>", `vec3 transformed = unzip(position, aSide, aAxis);\nvRest = position; vAxis = aAxis; vRim = aRim;`);
    shader.fragmentShader = shader.fragmentShader
      .replace("#include <common>", `#include <common>\nvarying vec3 vRest; varying float vAxis; varying float vRim;\nuniform float uTop, uBottom;`)
      .replace("#include <color_fragment>", `#include <color_fragment>\n${tape ? `
        if (vRest.z > vAxis && vRest.y < uTop && vRest.y > uBottom) {
          float away = abs(vRest.x);
          float cloth = 1.0 - smoothstep(${TAPE.toFixed(3)} - 0.003, ${TAPE.toFixed(3)}, away);
          float stitch = smoothstep(0.0035, 0.0015, abs(away - ${(TAPE * 0.78).toFixed(4)})) * step(0.35, fract((vRest.y + vRest.z) * 28.0));
          diffuseColor.rgb = mix(diffuseColor.rgb, mix(vec3(0.018, 0.02, 0.026), vec3(0.16), stitch), cloth);
        }` : `diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.022, 0.024, 0.03), step(0.5, vRim));`}`);
  };
  material.customProgramCacheKey = () => `unzip-${tape}`;
  return material;
}

/** Schaduw moet dezelfde vorm hebben als het model. */
function shadow(uniforms: Uniforms): THREE.MeshDepthMaterial {
  const material = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking });
  material.onBeforeCompile = (shader) => {
    Object.assign(shader.uniforms, uniforms);
    shader.vertexShader = shader.vertexShader
      .replace("#include <common>", `#include <common>\nattribute float aSide; attribute float aAxis;\n${GLSL}`)
      .replace("#include <begin_vertex>", "vec3 transformed = unzip(position, aSide, aAxis);");
  };
  return material;
}

function toothShape(): THREE.BufferGeometry {
  // Een plat plaatje met een smalle kop, zoals bij een metalen rits.
  const shape = new THREE.Shape();
  const w = TOOTH * 0.72, h = TOOTH * 0.24;
  shape.moveTo(-w, -h);
  shape.lineTo(w * 0.35, -h);
  shape.lineTo(w * 0.6, -h * 0.62);
  shape.lineTo(w, -h * 0.75);
  shape.lineTo(w, h * 0.75);
  shape.lineTo(w * 0.6, h * 0.62);
  shape.lineTo(w * 0.35, h);
  shape.lineTo(-w, h);
  shape.closePath();
  const geometry = new THREE.ExtrudeGeometry(shape, { depth: TOOTH * 0.55, bevelEnabled: true, bevelSize: TOOTH * 0.08, bevelThickness: TOOTH * 0.08, bevelSegments: 1 });
  return geometry.translate(0, 0, -TOOTH * 0.12);
}

/** De schuiver: een wigvormig huis, een beugeltje en een treklipje dat kan zwaaien. y wijst naar de open kant. */
function sliderShape(): { group: THREE.Group; pull: THREE.Group } {
  const group = new THREE.Group(), pull = new THREE.Group();
  const rounded = (w1: number, w2: number, h: number, r: number) => {
    const s = new THREE.Shape();
    s.moveTo(-w2 + r, -h);
    s.lineTo(w2 - r, -h);
    s.quadraticCurveTo(w2, -h, w2, -h + r);
    s.lineTo(w1, h - r);
    s.quadraticCurveTo(w1, h, w1 - r, h);
    s.lineTo(-w1 + r, h);
    s.quadraticCurveTo(-w1, h, -w1, h - r);
    s.lineTo(-w2, -h + r);
    s.quadraticCurveTo(-w2, -h, -w2 + r, -h);
    return s;
  };
  const solid = (shape: THREE.Shape, depth: number, bevel = 0.006) =>
    new THREE.Mesh(new THREE.ExtrudeGeometry(shape, { depth, bevelEnabled: true, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 3, curveSegments: 10 }), metal);
  const front = solid(rounded(0.078, 0.052, 0.075, 0.018), 0.012);
  front.position.z = 0.032;
  const back = solid(rounded(0.078, 0.052, 0.075, 0.018), 0.008);
  back.position.z = -0.03;
  const bridge = new THREE.Mesh(new THREE.TorusGeometry(0.034, 0.009, 10, 24, Math.PI), metal);
  bridge.rotation.set(Math.PI / 2, Math.PI / 2, 0, "XYZ");
  bridge.position.set(0, 0, 0.048);
  const tab = rounded(0.032, 0.04, 0.095, 0.02);
  const slot = new THREE.Path();
  slot.absarc(0, 0.062, 0.018, 0, Math.PI * 2, true);
  tab.holes.push(slot);
  const eye = new THREE.Path();
  eye.absellipse(0, -0.045, 0.02, 0.03, 0, Math.PI * 2, true, 0);
  tab.holes.push(eye);
  const plate = solid(tab, 0.01, 0.004);
  plate.position.set(0, -0.062, -0.005);
  pull.add(plate);
  pull.position.set(0, -0.004, 0.078);
  group.add(front, back, bridge, pull);
  group.traverse((o) => { o.castShadow = o.receiveShadow = true; });
  return { group, pull };
}

export class Zipper {
  readonly group = new THREE.Group();
  /** Breedte, hoogte en diepte van het dichte model. Het midden ligt op 0. */
  readonly size: THREE.Vector3;
  readonly seam: Seam;
  readonly opening: Opening;
  readonly pull: THREE.Group;
  readonly slider: THREE.Group;
  /** Rits gevonden? Zo niet, dan is er op deze lijn geen voorkant. */
  readonly works: boolean;
  private readonly axis: Axis;
  private readonly uniforms: Uniforms;
  private readonly teeth: THREE.InstancedMesh | undefined;
  private readonly inside = new THREE.MeshStandardMaterial();
  private readonly balls: THREE.InstancedMesh;
  private at = 0;

  constructor(parts: Part[], upIsZ: boolean, turns: number, inside: Inside) {
    const posed = pose(parts, upIsZ, turns);
    const soups = posed.map(({ soup }) => soup);
    soups.forEach((soup) => snap(soup));
    this.size = soups.reduce((box, { position }) => box.union(new THREE.Box3().setFromArray(position)), new THREE.Box3()).getSize(new THREE.Vector3());
    this.axis = findAxis(soups);
    this.seam = findSeam(soups, this.axis, TOOTH);
    this.works = this.seam.length > 0.3;
    const top = this.seam.points[0]?.at[1] ?? 1, bottom = this.seam.points.at(-1)?.at[1] ?? -1;
    this.opening = { slider: top, angle: 1.05, reach: 0.75, ramp: 0.42, curl: 0.05 };
    const o = this.opening;
    this.uniforms = {
      uSlider: { value: o.slider }, uAngle: { value: o.angle }, uReach: { value: o.reach }, uRamp: { value: o.ramp }, uCurl: { value: o.curl },
      uTop: { value: this.works ? top + 0.01 : -9 }, uBottom: { value: bottom - 0.01 },
    };
    const depth = shadow(this.uniforms);
    const cloth = zipped(new THREE.MeshStandardMaterial({ color: 0xb3262b, roughness: 0.85, side: THREE.DoubleSide }), this.uniforms, false);
    const heavy = triangles3(soups);
    const pieces = posed.map(({ soup, material }) => ({ material, piece: cut(soup, this.axis, heavy > 120_000 ? 0.12 : 0.05) }));
    const filling = balls(core(pieces.map(({ piece }) => piece), this.axis, o.angle, top), this.axis, bottom, BALL);
    this.balls = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 20, 14), this.inside, filling.length);
    filling.forEach(({ at, radius }, i) => this.balls.setMatrixAt(i, new THREE.Matrix4().makeScale(radius, radius, radius).setPosition(...at)));
    this.setInside(inside);
    this.balls.frustumCulled = false;
    this.balls.receiveShadow = true;
    this.group.add(this.balls);
    for (const { piece, material } of pieces) {
      const geometry = new THREE.BufferGeometry();
      const count = piece.side.length;
      const color = new Float32Array(count * 3), uv = new Float32Array(count * 2);
      for (let v = 0; v < count; v++) {
        color.set(piece.extra.subarray(v * 5, v * 5 + 3), v * 3);
        uv.set(piece.extra.subarray(v * 5 + 3, v * 5 + 5), v * 2);
      }
      const set = (g: THREE.BufferGeometry, name: string, array: Float32Array, size: number) => g.setAttribute(name, new THREE.BufferAttribute(array, size));
      set(geometry, "position", piece.position, 3);
      set(geometry, "normal", piece.normal, 3);
      set(geometry, "color", color, 3);
      set(geometry, "uv", uv, 2);
      set(geometry, "aSide", piece.side, 1);
      set(geometry, "aAxis", piece.axis, 1);
      set(geometry, "aRim", new Float32Array(count), 1);
      const skin = new THREE.Mesh(geometry, zipped(material.clone(), this.uniforms, true));
      skin.customDepthMaterial = depth;
      (skin.material as THREE.Material).shadowSide = THREE.FrontSide;

      const back = lining(piece, THICKNESS);
      const inner = new THREE.BufferGeometry();
      set(inner, "position", back.position, 3);
      set(inner, "aSide", back.side, 1);
      set(inner, "aAxis", back.axis, 1);
      set(inner, "aRim", back.rim, 1);
      inner.computeVertexNormals();
      const lined = new THREE.Mesh(inner, cloth);

      this.add(skin);
      this.add(lined);
      // De buitenkant geeft al schaduw. Twee lagen vlak op elkaar geven strepen.
      lined.castShadow = false;
    }

    const { group, pull } = sliderShape();
    this.slider = group;
    this.pull = pull;
    if (this.works) {
      this.teeth = new THREE.InstancedMesh(toothShape(), metal, (this.seam.points.length - 1) * 2);
      this.teeth.frustumCulled = false;
      this.group.add(this.teeth, group);
    }
    this.set(0);
  }

  private add(mesh: THREE.Mesh): void {
    mesh.frustumCulled = false;
    mesh.castShadow = mesh.receiveShadow = true;
    this.group.add(mesh);
  }

  setInside(inside: Inside): void {
    const { colors, roughness, metalness } = INSIDE[inside], color = new THREE.Color();
    for (let i = 0; i < this.balls.count; i++) this.balls.setColorAt(i, color.setHex(colors[(i * 7 + (i >> 3)) % colors.length]!));
    if (this.balls.instanceColor) this.balls.instanceColor.needsUpdate = true;
    this.inside.roughness = roughness;
    this.inside.metalness = metalness;
  }

  get value(): number {
    return this.at;
  }

  /** 0 = dicht, 1 = open. */
  set(value: number): void {
    this.at = Math.min(Math.max(value, 0), 1);
    if (!this.works) return;
    const last = this.seam.points.length - 1;
    const t = (0.02 + this.at * 0.96) * last, i = Math.min(Math.floor(t), last - 1), f = t - i;
    const a = this.seam.points[i]!, b = this.seam.points[i + 1]!;
    const mix = (p: Vec3, q: Vec3) => new THREE.Vector3(0, p[1] + (q[1] - p[1]) * f, p[2] + (q[2] - p[2]) * f);
    const at = mix(a.at, b.at), out = mix(a.out, b.out).normalize();
    this.opening.slider = at.y;
    this.uniforms.uSlider!.value = this.at === 0 ? 9 : at.y;
    const closed = this.at === 0;
    const up = new THREE.Vector3(0, out.z, -out.y), x = new THREE.Vector3(1, 0, 0);
    this.slider.position.copy(at);
    this.slider.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, up, out));
    this.placeTeeth(closed);
  }

  private placeTeeth(closed: boolean): void {
    const opening = closed ? { ...this.opening, slider: 9 } : this.opening;
    const matrix = new THREE.Matrix4(), e = 0.004;
    const to = (p: Vec3) => new THREE.Vector3(...p);
    for (let i = 0; i < this.seam.points.length - 1; i++) {
      for (const side of [-1, 1]) {
        const p = this.seam.points[i]!, q = this.seam.points[i + 1]!;
        const f = side < 0 ? 0.25 : 0.75;
        const base: Vec3 = [0, p.at[1] + (q.at[1] - p.at[1]) * f, p.at[2] + (q.at[2] - p.at[2]) * f];
        const axis = this.axis(base[1]);
        // De tand zit met zijn voet op het lint en steekt met zijn kop net over de rand.
        const put = (dx: number, dn: number): Vec3 => warp([side * dx, base[1] + p.out[1] * dn, base[2] + p.out[2] * dn], side, axis, opening);
        const at = to(put(TOOTH * 0.45, 0));
        const x = at.clone().sub(to(put(TOOTH * 0.45 + e, 0))).normalize();
        const normal = to(put(TOOTH * 0.45, e)).sub(at);
        normal.addScaledVector(x, -normal.dot(x)).normalize();
        const y = new THREE.Vector3().crossVectors(normal, x);
        this.teeth!.setMatrixAt(i * 2 + (side + 1) / 2, matrix.makeBasis(x, y, normal).setPosition(at));
      }
    }
    this.teeth!.instanceMatrix.needsUpdate = true;
  }

  dispose(): void {
    this.group.traverse((object) => {
      const mesh = object as THREE.Mesh;
      if (mesh.isMesh) mesh.geometry.dispose();
    });
  }
}


