import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import type { Model, Part } from "../model";
import type { Assembly } from "../shape";
import type { Size } from "../shape/size";
import { shade } from "./normals";
import { Route } from "./path";

const BED_SIZE = 256;
const CREASE_ANGLE = Math.PI / 6;
const GHOST = 0.2;
/** Ruimte in pixels die de knoppen boven en onder in beeld innemen. */
const INSETS = {
  wide: { top: 64, bottom: 88 },
  /** Op een telefoon staan de keuzeknoppen naast het doosje in plaats van erboven. */
  small: { top: 14, bottom: 76 },
};
const GUIDE = "#0b7bff";

export type View = "box" | "printer";
/** Laat het deksel aan het eind nog een stukje zweven, zodat je ziet dat het los is. */
function liftClear(path: Assembly["path"]): Assembly["path"] {
  const end = path.at(-1);
  return end ? [...path, { turn: end.turn, lift: end.lift + 14 }] : path;
}

/** Waar de camera naar kijkt en van hoe ver, zodat alles precies past. */
type Frame = { center: THREE.Vector3; radius: number; distance: number };

/** Dicht zie je van de doos alleen de voet. Die driehoeken staan vooraan, zodat de rest dan weg kan blijven. */
function footFirst(part: Part, base: number): Part {
  const foot: number[] = [];
  const rest: number[] = [];
  for (let i = 0; i < part.indices.length; i += 3) {
    const corners = part.indices.subarray(i, i + 3);
    const inFoot = corners.every((point) => part.positions[point * 3 + 2]! <= base + 0.01);
    (inFoot ? foot : rest).push(...corners);
  }
  return { ...part, indices: new Uint32Array([...foot, ...rest]) };
}

/** Aantal punten vooraan dat bij de voet hoort. */
function footLength(positions: Float32Array, base: number): number {
  for (let i = 0; i < positions.length; i += 9) {
    if (Math.max(positions[i + 2]!, positions[i + 5]!, positions[i + 8]!) > base + 0.01) return i / 3;
  }
  return positions.length / 3;
}

type PartMesh = THREE.Mesh<THREE.BufferGeometry, THREE.MeshStandardMaterial>;

/** Het 3D-voorbeeld: het doosje dat open en dicht gaat, of de delen zoals ze op het printbed liggen. */
export class Viewer {
  /** Wordt aangeroepen als het openen of sluiten een stukje verder is, van 0 (dicht) tot 1 (open). */
  onProgress: (progress: number, playing: boolean) => void = () => {};

  private readonly renderer: THREE.WebGLRenderer;
  private readonly scene = new THREE.Scene();
  private readonly camera = new THREE.PerspectiveCamera(30, 1, 1, 5000);
  private readonly controls: OrbitControls;
  private readonly parts = new THREE.Group();
  private readonly turntable = new THREE.Group();
  private readonly sun = new THREE.DirectionalLight(0xffffff, 2.3);
  private readonly bed = new THREE.GridHelper(BED_SIZE, 16, 0x000000, 0x000000);
  private assembly: Assembly = { closed: {}, moving: [], path: [] };
  private route = new Route([], 1);
  /** De pen en de weg door het doolhof. Alleen in het voorbeeld, niet in het bestand. */
  private readonly pin = new THREE.Mesh(
    new THREE.SphereGeometry(2.3, 24, 16),
    new THREE.MeshStandardMaterial({ color: GUIDE, roughness: 0.4 }),
  );
  private readonly pinHome = new THREE.Matrix4();
  private readonly line = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.MeshBasicMaterial({ color: GUIDE }));
  /** Voering achter de wand van het deksel. Vult de kier onder het deksel en dekt dunne naden af. */
  private readonly lining = new THREE.Mesh(
    new THREE.BufferGeometry(),
    new THREE.MeshStandardMaterial({ roughness: 0.6 }),
  );
  private view: View = "box";
  private progress = 0;
  private goal = 0;
  private frame = 0;
  private lastTime = 0;
  private framed: Frame | undefined;

  constructor(private readonly host: HTMLElement) {
    this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    this.renderer.shadowMap.enabled = true;
    host.append(this.renderer.domElement);

    this.camera.up.set(0, 0, 1);
    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.enablePan = false;
    this.controls.minDistance = 60;
    this.controls.maxDistance = 1800;
    this.controls.addEventListener("change", () => this.requestRender());

    this.sun.castShadow = true;
    this.sun.shadow.mapSize.set(2048, 2048);
    this.sun.shadow.normalBias = 0.3;
    const sky = new THREE.HemisphereLight(0xffffff, 0xb8a9a0, 1.7);
    sky.position.set(0, 0, 1);
    const floor = new THREE.Mesh(
      new THREE.PlaneGeometry(3000, 3000),
      new THREE.ShadowMaterial({ opacity: 0.16 }),
    );
    floor.position.z = -0.1;
    floor.receiveShadow = true;
    this.bed.rotation.x = Math.PI / 2;
    this.bed.position.z = -0.15;
    this.bed.material.transparent = true;
    this.bed.material.opacity = 0.13;
    this.pin.matrixAutoUpdate = this.lining.matrixAutoUpdate = false;
    this.turntable.add(this.parts, this.pin, this.line, this.lining);
    this.scene.add(sky, this.sun, this.sun.target, this.turntable, floor, this.bed);

    new ResizeObserver(() => this.resize()).observe(host);
    this.resize();
  }

  setModel(model: Model, assembly: Assembly, size: Size): void {
    for (const mesh of this.meshes()) {
      mesh.geometry.dispose();
      mesh.material.dispose();
    }
    this.parts.clear();
    this.assembly = assembly;
    for (const part of model.parts) {
      const { positions, normals } = shade(assembly.moving.includes(part.name) ? part : footFirst(part, size.base), CREASE_ANGLE);
      const geometry = new THREE.BufferGeometry();
      geometry.userData.foot = footLength(positions, size.base);
      geometry.setAttribute("position", new THREE.BufferAttribute(positions, 3));
      geometry.setAttribute("normal", new THREE.BufferAttribute(normals, 3));
      const mesh = new THREE.Mesh(
        geometry,
        new THREE.MeshStandardMaterial({ color: part.color, roughness: 0.6 }),
      );
      mesh.name = part.name;
      mesh.castShadow = true;
      mesh.receiveShadow = true;
      mesh.matrixAutoUpdate = false;
      mesh.geometry.computeBoundingBox();
      this.parts.add(mesh);
      if (part.name === assembly.moving[0]) this.lining.material.color.set(part.color);
    }
    const box = this.box("box", 0);
    this.route = new Route(liftClear(assembly.path), box.isEmpty() ? 1 : (box.max.x - box.min.x) / 2);
    this.setGuides(assembly.path, size);
    this.place();
  }

  setColor(partName: string, color: string): void {
    for (const mesh of this.meshes()) if (mesh.name === partName) mesh.material.color.set(color);
    if (partName === this.assembly.moving[0]) this.lining.material.color.set(color);
    this.requestRender();
  }

  setView(view: View): void {
    if (view === this.view) return;
    this.view = view;
    this.framed = undefined;
    this.goal = this.progress;
    this.place();
    this.resetView();
  }

  /** Speelt het openen (1) of sluiten (0) af. */
  play(goal: 0 | 1): void {
    this.goal = goal;
    this.lastTime = 0;
    this.requestRender();
    this.onProgress(this.progress, this.goal !== this.progress);
  }

  /** Zet het openen stil op een vaste plek. */
  seek(progress: number): void {
    this.progress = this.goal = progress;
    this.place();
    this.onProgress(progress, false);
  }

  /** Zet alles schuin van voren in beeld. */
  resetView(): void {
    const { center, distance } = this.frameNow();
    this.controls.target.copy(center);
    this.camera.position.copy(center).addScaledVector(this.direction(), distance);
    this.controls.update();
    this.requestRender();
  }

  private direction(): THREE.Vector3 {
    return (this.view === "box" ? new THREE.Vector3(0.12, -1, 0.42) : new THREE.Vector3(0.3, -1, 0.95)).normalize();
  }

  /** Kleinste afstand waarbij de hele doos om het model binnen het vrije deel van het beeld valt. */
  private fit(box: THREE.Box3): Frame {
    const center = box.getCenter(new THREE.Vector3());
    const { clientHeight } = this.host;
    const { top, bottom } = this.insets();
    const free = clientHeight > 0 ? Math.max(0.4, (clientHeight - top - bottom) / clientHeight) : 1;
    const half = Math.tan(THREE.MathUtils.degToRad(this.camera.fov) / 2);
    const back = this.direction();
    const right = new THREE.Vector3(0, 0, 1).cross(back).normalize();
    const up = back.clone().cross(right);
    let distance = 0;
    for (let i = 0; i < 8; i++) {
      const corner = new THREE.Vector3(
        i & 1 ? box.max.x : box.min.x,
        i & 2 ? box.max.y : box.min.y,
        i & 4 ? box.max.z : box.min.z,
      ).sub(center);
      const near = corner.dot(back);
      distance = Math.max(
        distance,
        near + Math.abs(corner.dot(up)) / (half * free),
        near + Math.abs(corner.dot(right)) / (half * this.camera.aspect * 0.92),
      );
    }
    return { center, distance, radius: box.getBoundingSphere(new THREE.Sphere()).radius };
  }

  private setGuides(path: Assembly["path"], size: Size): void {
    const at = (turn: number, lift: number, radius: number) => {
      const angle = size.front + turn;
      return new THREE.Vector3(radius * Math.cos(angle), radius * Math.sin(angle), size.firstRow + lift);
    };
    this.pinHome.setPosition(at(0, 0, size.outer - size.depth / 2));

    const inGroove = size.outer - size.depth + 0.8;
    const points: THREE.Vector3[] = [];
    for (let i = 1; i < path.length; i++) {
      const a = path[i - 1]!;
      const b = path[i]!;
      const steps = Math.max(1, Math.ceil(Math.abs(b.turn - a.turn) / 0.06));
      for (let s = i === 1 ? 0 : 1; s <= steps; s++) {
        const lift = Math.min(a.lift + ((b.lift - a.lift) * s) / steps, size.top - size.firstRow);
        points.push(at(a.turn + ((b.turn - a.turn) * s) / steps, lift, inGroove));
      }
    }
    const route = new THREE.CurvePath<THREE.Vector3>();
    for (let i = 1; i < points.length; i++) {
      if (!points[i]!.equals(points[i - 1]!)) route.add(new THREE.LineCurve3(points[i - 1]!, points[i]!));
    }
    this.line.geometry.dispose();
    this.line.geometry = new THREE.TubeGeometry(route, points.length * 3, 0.7, 8);

    const height = size.ceiling - size.base - 0.2;
    this.lining.geometry.dispose();
    this.lining.geometry = new THREE.CylinderGeometry(size.sleeve + 0.05, size.sleeve + 0.05, height, 128, 1, true)
      .rotateX(Math.PI / 2)
      .translate(0, 0, size.base + height / 2);
  }

  private meshes(): PartMesh[] {
    return this.parts.children as PartMesh[];
  }

  private matrix(name: string, view: View, progress: number): THREE.Matrix4 {
    const matrix = new THREE.Matrix4();
    const m = this.assembly.closed[name];
    if (view === "printer" || !m) return matrix;
    matrix.set(
      m[0]!, m[1]!, m[2]!, m[3]!,
      m[4]!, m[5]!, m[6]!, m[7]!,
      m[8]!, m[9]!, m[10]!, m[11]!,
      0, 0, 0, 1,
    );
    if (this.assembly.moving.includes(name)) {
      const { turn, lift } = this.route.pose(progress);
      const move = new THREE.Matrix4().makeRotationZ(turn).setPosition(0, 0, lift);
      matrix.premultiply(move);
    }
    return matrix;
  }

  private box(view: View, progress: number): THREE.Box3 {
    const box = new THREE.Box3();
    for (const mesh of this.meshes()) {
      box.union(mesh.geometry.boundingBox!.clone().applyMatrix4(this.matrix(mesh.name, view, progress)));
    }
    return box;
  }

  /** Bij het doosje groeit het kader gelijkmatig mee met het openen, zodat het beeld niet schokt. */
  private frameNow(): Frame {
    const still = this.box(this.view, 0);
    if (still.isEmpty()) return { center: new THREE.Vector3(0, 0, 40), distance: 300, radius: 60 };
    const low = this.fit(still);
    if (this.view === "printer") return low;
    const high = this.fit(this.box("box", 1));
    const f = THREE.MathUtils.smoothstep(this.progress, 0, 1);
    return {
      center: low.center.lerp(high.center, f),
      distance: low.distance + (high.distance - low.distance) * f,
      radius: low.radius + (high.radius - low.radius) * f,
    };
  }

  private place(): void {
    // Tijdens het openen kijk je door het deksel heen, anders zie je het doolhof niet.
    const fade = Math.min(this.progress / 0.04, (1 - this.progress) / 0.04, 1);
    const opacity = this.view === "printer" ? 1 : 1 - (1 - GHOST) * Math.max(0, fade);
    for (const mesh of this.meshes()) {
      mesh.matrix.copy(this.matrix(mesh.name, this.view, this.progress));
      mesh.matrixWorldNeedsUpdate = true;
      const ghost = opacity < 1 && this.assembly.moving.includes(mesh.name);
      if (mesh.material.transparent !== ghost) {
        mesh.material.transparent = ghost;
        mesh.material.depthWrite = !ghost;
        mesh.material.needsUpdate = true;
      }
      mesh.material.opacity = ghost ? opacity : 1;
      mesh.castShadow = !ghost;
      const onlyFoot = this.view === "box" && this.progress === 0 && !this.assembly.moving.includes(mesh.name);
      mesh.geometry.setDrawRange(0, onlyFoot ? (mesh.geometry.userData.foot as number) : Infinity);
      mesh.renderOrder = ghost ? 1 : 0;
    }
    this.placeGuides(opacity < 1);
    this.bed.visible = this.view === "printer";

    const now = this.frameNow();
    if (this.framed && this.parts.children.length > 0) {
      const offset = this.camera.position.clone().sub(this.controls.target);
      this.controls.target.add(now.center).sub(this.framed.center);
      this.camera.position
        .copy(this.controls.target)
        .addScaledVector(offset, now.distance / this.framed.distance);
      this.controls.update();
    }
    this.framed = this.parts.children.length > 0 ? now : this.framed;
    this.placeSun(now);
    this.requestRender();
  }

  private placeGuides(seeThrough: boolean): void {
    const opening = this.view === "box";
    // Het doosje draait onder het deksel, zodat de naam en de pen steeds vooraan blijven.
    this.turntable.rotation.z = opening ? -this.route.pose(this.progress).turn : 0;
    this.pin.visible = opening && seeThrough;
    this.line.visible = opening && this.progress > 0;
    this.lining.visible = !seeThrough;

    const cover = this.assembly.moving[0];
    if (cover === undefined) return;
    const fromClosed = this.matrix(cover, this.view, this.progress)
      .multiply(this.matrix(cover, "box", 0).invert());
    this.lining.matrix.copy(fromClosed);
    this.pin.matrix.copy(fromClosed).multiply(this.pinHome);
    this.lining.matrixWorldNeedsUpdate = this.pin.matrixWorldNeedsUpdate = true;
  }

  private insets(): { top: number; bottom: number } {
    return this.host.clientHeight < 440 ? INSETS.small : INSETS.wide;
  }

  private placeSun({ center, radius }: Frame): void {
    this.sun.target.position.copy(center);
    this.sun.position.copy(center).add(new THREE.Vector3(-1, -1.3, 2).multiplyScalar(radius * 2));
    const shadow = this.sun.shadow.camera;
    shadow.left = shadow.bottom = -radius * 1.8;
    shadow.right = shadow.top = radius * 1.8;
    shadow.near = radius * 0.5;
    shadow.far = radius * 10;
    shadow.updateProjectionMatrix();
  }

  private resize(): void {
    const { clientWidth, clientHeight } = this.host;
    if (clientWidth === 0 || clientHeight === 0) return;
    const before = this.camera.aspect;
    this.renderer.setSize(clientWidth, clientHeight);
    this.camera.aspect = clientWidth / clientHeight;
    const { top, bottom } = this.insets();
    this.camera.setViewOffset(clientWidth, clientHeight, clientWidth < 360 ? -20 : 0, (bottom - top) / 2, clientWidth, clientHeight);
    if (Math.abs(before - this.camera.aspect) > 0.2) this.resetView();
    this.requestRender();
  }

  private requestRender(): void {
    this.frame ||= requestAnimationFrame((time) => {
      this.frame = 0;
      this.advance(time);
      this.renderer.render(this.scene, this.camera);
    });
  }

  private advance(time: number): void {
    if (this.goal === this.progress) return;
    const passed = this.lastTime ? Math.min(time - this.lastTime, 100) / 1000 : 0;
    this.lastTime = time;
    const seconds = Math.min(9, Math.max(3.5, this.route.length / 45));
    const step = passed / (this.goal === 1 ? seconds : seconds / 2.5);
    this.progress =
      this.goal > this.progress
        ? Math.min(this.goal, this.progress + step)
        : Math.max(this.goal, this.progress - step);
    this.place();
    this.onProgress(this.progress, this.goal !== this.progress);
  }
}
