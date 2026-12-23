import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { toCreasedNormals } from "three/addons/utils/BufferGeometryUtils.js";
import type { Part } from "../model";
import type { View } from "../flavor/result";
import { CLOSE_MS, closeAt, FLICK_MS, flickAt, type Moment } from "./flick";

const CREASE_ANGLE = Math.PI / 6;
/** Kijkrichting: schuin van voren. */
const FRONT = new THREE.Vector3(0.3, -1, 0.42).normalize();
/** Zo ver draait iets ronds, zodat de naam recht naar de kijker wijst. */
const FACING = Math.atan2(FRONT.x, -FRONT.y);
/** Zo ver buigt een vorm die je aan de kopse kant herkent naar de kijker toe. Hij draait dan ook rechtop. */
const TOWARD = 1;
const TOWARD_LEAN = 0.55;

/** Ruimte in pixels die vrij blijft, boven voor de titel en onder voor de knop. */
export type Margins = { top: number; bottom: number; side: number };
const MARGINS: Margins = { top: 60, bottom: 92, side: 20 };

type Piece = { mesh: THREE.Mesh; corners: THREE.Vector3[] };

/** Draaibaar 3D-beeld dat de zwiep kan laten zien. Tekent alleen als er iets verandert. */
export class Viewer {
  private readonly renderer: THREE.WebGLRenderer;
  private readonly scene = new THREE.Scene();
  private readonly camera = new THREE.PerspectiveCamera(30, 1, 5, 6000);
  private readonly controls: OrbitControls;
  private readonly pivot = new THREE.Group();
  private pieces: Piece[] = [];
  private view?: View;
  private moment: Moment = { lean: 0, extended: 0 };
  private frame = 0;
  private playing = 0;
  private showEnd = false;
  private readonly calm = window.matchMedia("(prefers-reduced-motion: reduce)");

  constructor(private readonly host: HTMLElement, private readonly margins = MARGINS) {
    this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    host.prepend(this.renderer.domElement);

    this.camera.up.set(0, 0, 1);
    this.camera.position.copy(FRONT).multiplyScalar(500);
    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.enablePan = false;
    this.controls.minDistance = 80;
    this.controls.maxDistance = 3000;
    this.controls.addEventListener("change", () => this.requestRender());

    const generator = new THREE.PMREMGenerator(this.renderer);
    this.scene.environment = generator.fromScene(new RoomEnvironment(), 0.04).texture;
    this.scene.environmentIntensity = 0.55;
    generator.dispose();
    const key = new THREE.DirectionalLight(0xffffff, 2.1);
    key.position.set(-1.2, -1.6, 2);
    const rim = new THREE.DirectionalLight(0xbfd0ff, 1.2);
    rim.position.set(2, 1.5, 0.6);
    this.scene.add(key, rim, this.pivot);

    new ResizeObserver(() => this.resize()).observe(host);
    this.resize();
  }

  get isOpen(): boolean {
    return this.moment.extended > 0.5;
  }

  /** `finer`: hetzelfde ding, alleen mooier. Dan blijft de camera staan waar hij stond. */
  setView(view: View, finer = false): void {
    for (const { mesh } of this.pieces) {
      mesh.geometry.dispose();
      for (const material of [mesh.material].flat()) material.dispose();
    }
    this.pivot.clear();
    this.view = view;
    this.pieces = view.parts.map((part) => {
      const mesh = makeMesh(part);
      mesh.matrixAutoUpdate = false;
      this.pivot.add(mesh);
      const { min, max } = mesh.geometry.boundingBox!;
      const corners = Array.from({ length: 8 }, (_, i) =>
        new THREE.Vector3(i & 1 ? max.x : min.x, i & 2 ? max.y : min.y, i & 4 ? max.z : min.z));
      return { mesh, corners };
    });
    this.show(this.moment);
    if (!this.playing && !finer) this.look(1);
  }

  /** De onderdelen hebben andere kleuren gekregen. */
  recolor(): void {
    for (const [i, part] of (this.view?.parts ?? []).entries()) {
      const [main, second] = this.pieces[i]!.mesh.material as THREE.MeshStandardMaterial[];
      main!.color.set(part.color);
      second!.color.set(part.accentColor ?? part.color);
    }
    this.requestRender();
  }

  /** Speelt de zwiep af. Staat hij al open, dan gaat hij eerst dicht. */
  async play(): Promise<void> {
    this.stop();
    if (this.moment.extended > 0) await this.close();
    const rest = this.restingLean();
    await this.run(FLICK_MS, (ms) => flickAt(ms, rest));
  }

  async close(): Promise<void> {
    this.stop();
    const from = this.moment;
    await this.run(CLOSE_MS, (ms) => closeAt(ms, from));
  }

  /** Terug naar schuin van voren. `showEnd`: laat de open vorm naar de kijker wijzen. */
  face(showEnd: boolean): void {
    this.showEnd = showEnd;
    this.show(this.moment);
    this.camera.position.copy(this.controls.target).addScaledVector(FRONT, 500);
    this.look(1);
  }

  private stop(): void {
    cancelAnimationFrame(this.playing);
    this.playing = 0;
  }

  private run(length: number, at: (ms: number) => Moment): Promise<void> {
    if (this.calm.matches) {
      this.show(at(length));
      this.look(1);
      return Promise.resolve();
    }
    return new Promise((done) => {
      let start: number | undefined;
      const tick = (now: number) => {
        start ??= now;
        const ms = Math.min(length, now - start);
        this.show(at(ms));
        // Vloeiend overnemen van waar de kijker zelf naartoe had gedraaid.
        this.look(ms >= length ? 1 : Math.min(1, 0.12 + ms / 700));
        if (ms < length) {
          this.playing = requestAnimationFrame(tick);
        } else {
          this.playing = 0;
          done();
        }
      };
      this.playing = requestAnimationFrame(tick);
    });
  }

  /** Op een breed scherm gaat hij schuiner liggen, op een smal scherm staat hij meer rechtop. */
  private restingLean(): number {
    if (this.showEnd) return TOWARD_LEAN;
    const { clientWidth, clientHeight } = this.host;
    return THREE.MathUtils.clamp(Math.atan2(clientWidth - 2 * this.margins.side, clientHeight - this.margins.top - this.margins.bottom), 0.3, 1.1);
  }

  private show(moment: Moment): void {
    this.moment = moment;
    if (!this.view) return;
    const { poses, turn, round } = this.view;
    const step = Math.min(poses.length - 2, Math.floor(moment.extended * (poses.length - 1)));
    const part = moment.extended * (poses.length - 1) - step;
    for (const { mesh } of this.pieces) {
      const from = poses[step]![mesh.name], to = poses[step + 1]![mesh.name];
      const m = from && to && from.map((v, i) => v + (to[i]! - v) * part);
      if (m) mesh.matrix.set(m[0]!, m[1]!, m[2]!, m[3]!, m[4]!, m[5]!, m[6]!, m[7]!, m[8]!, m[9]!, m[10]!, m[11]!, 0, 0, 0, 1);
      else mesh.matrix.identity();
    }
    const toward = this.showEnd ? moment.extended : 0;
    this.pivot.rotation.set(toward * TOWARD, moment.lean, (round ? FACING : 0) - toward * Math.atan2(Math.sin(turn), Math.cos(turn)));
    this.pivot.updateMatrixWorld(true);
    this.requestRender();
  }

  /** Zet alles passend in beeld vanuit de huidige kijkrichting. `weight` 1 is meteen, kleiner is geleidelijk. */
  private look(weight: number): void {
    if (this.pieces.length === 0) return;
    const { clientWidth: width, clientHeight: height } = this.host;
    if (!width || !height) return;
    const back = this.camera.position.clone().sub(this.controls.target).normalize();
    const right = new THREE.Vector3().crossVectors(this.camera.up, back).normalize();
    const up = new THREE.Vector3().crossVectors(back, right);
    const points = this.pieces.flatMap(({ mesh, corners }) => corners.map((c) => c.clone().applyMatrix4(mesh.matrixWorld)));
    const range = (axis: THREE.Vector3) => {
      const values = points.map((p) => p.dot(axis));
      return [Math.min(...values), Math.max(...values)] as const;
    };
    const [left, rightmost] = range(right), [low, high] = range(up), [near, far] = range(back);
    const { top, bottom, side } = this.margins;
    const tan = Math.tan(THREE.MathUtils.degToRad(this.camera.fov) / 2);
    const usableHeight = Math.max(0.3, (height - top - bottom) / height);
    const usableWidth = Math.max(0.3, (width - 2 * side) / width);
    const distance = 1.04 * Math.max(
      (high - low) / 2 / (tan * usableHeight),
      (rightmost - left) / 2 / (tan * this.camera.aspect * usableWidth),
    ) + (far - near) / 2;
    const raise = ((top - bottom) / height) * tan * distance;
    const target = new THREE.Vector3()
      .addScaledVector(right, (left + rightmost) / 2)
      .addScaledVector(up, (low + high) / 2 + raise)
      .addScaledVector(back, (near + far) / 2);
    const now = this.camera.position.distanceTo(this.controls.target);
    this.controls.target.lerp(target, weight);
    this.camera.position.copy(this.controls.target).addScaledVector(back, now + (distance - now) * weight);
    this.controls.update();
    this.requestRender();
  }

  private resize(): void {
    const { clientWidth, clientHeight } = this.host;
    if (clientWidth === 0 || clientHeight === 0) return;
    this.renderer.setSize(clientWidth, clientHeight);
    this.camera.aspect = clientWidth / clientHeight;
    this.camera.updateProjectionMatrix();
    if (!this.playing) {
      if (this.isOpen) this.show({ ...this.moment, lean: this.restingLean() });
      this.look(1);
    }
    this.requestRender();
  }

  private requestRender(): void {
    if (this.frame) return;
    this.frame = requestAnimationFrame(() => {
      this.frame = 0;
      this.renderer.render(this.scene, this.camera);
    });
  }
}

function makeMesh(part: Part): THREE.Mesh {
  // Eerst de gewone driehoeken, daarna die met de tweede kleur.
  const accent = part.accent ?? [];
  const rest: number[] = [], marked: number[] = [];
  let at = 0;
  for (const [from, to] of [...accent].sort((a, b) => a[0] - b[0])) {
    for (let i = at; i < from; i++) rest.push(part.indices[i]!);
    for (let i = from; i < to; i++) marked.push(part.indices[i]!);
    at = to;
  }
  for (let i = at; i < part.indices.length; i++) rest.push(part.indices[i]!);

  const indexed = new THREE.BufferGeometry();
  indexed.setAttribute("position", new THREE.BufferAttribute(part.positions, 3));
  indexed.setIndex([...rest, ...marked]);
  const geometry = toCreasedNormals(indexed, CREASE_ANGLE);
  geometry.clearGroups();
  geometry.addGroup(0, rest.length, 0);
  if (marked.length) geometry.addGroup(rest.length, marked.length, 1);
  geometry.computeBoundingBox();
  // Heel smalle driehoekjes klappen op het scherm soms om. Van twee kanten getekend vallen er dan geen gaatjes.
  const material = (color: string) => new THREE.MeshStandardMaterial({ color, roughness: 0.42, side: THREE.DoubleSide });
  const mesh = new THREE.Mesh(geometry, [material(part.color), material(part.accentColor ?? part.color)]);
  mesh.name = part.name;
  return mesh;
}
