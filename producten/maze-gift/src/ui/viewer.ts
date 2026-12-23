import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { toCreasedNormals } from "three/addons/utils/BufferGeometryUtils.js";
import type { Model } from "../model";
import type { Assembly } from "./contract";
import { Route } from "./path";

const BED_SIZE = 256;
const CREASE_ANGLE = Math.PI / 6;
const GHOST = 0.2;
/** Ruimte in pixels die de knoppen boven en onder in beeld innemen. */
const TOP = 64;
const BOTTOM = 88;

export type View = "box" | "printer";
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
  private readonly sun = new THREE.DirectionalLight(0xffffff, 2.3);
  private readonly bed = new THREE.GridHelper(BED_SIZE, 16, 0x000000, 0x000000);
  private assembly: Assembly = { closed: {}, moving: [], path: [] };
  private route = new Route([], 1);
  private view: View = "box";
  private progress = 0;
  private goal = 0;
  private frame = 0;
  private lastTime = 0;
  private framed: THREE.Sphere | undefined;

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
    this.scene.add(sky, this.sun, this.sun.target, this.parts, floor, this.bed);

    new ResizeObserver(() => this.resize()).observe(host);
    this.resize();
  }

  setModel(model: Model, assembly: Assembly): void {
    for (const mesh of this.meshes()) {
      mesh.geometry.dispose();
      mesh.material.dispose();
    }
    this.parts.clear();
    this.assembly = assembly;
    for (const part of model.parts) {
      const indexed = new THREE.BufferGeometry();
      indexed.setAttribute("position", new THREE.BufferAttribute(part.positions, 3));
      indexed.setIndex(new THREE.BufferAttribute(part.indices, 1));
      const mesh = new THREE.Mesh(
        toCreasedNormals(indexed, CREASE_ANGLE),
        new THREE.MeshStandardMaterial({ color: part.color, roughness: 0.6 }),
      );
      mesh.name = part.name;
      mesh.castShadow = true;
      mesh.receiveShadow = true;
      mesh.matrixAutoUpdate = false;
      mesh.geometry.computeBoundingBox();
      this.parts.add(mesh);
    }
    const box = this.box("box", 0);
    this.route = new Route(assembly.path, box.isEmpty() ? 1 : (box.max.x - box.min.x) / 2);
    this.place();
  }

  setColor(partName: string, color: string): void {
    for (const mesh of this.meshes()) if (mesh.name === partName) mesh.material.color.set(color);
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
    const { center, radius } = this.sphere();
    const { clientHeight } = this.host;
    const free = clientHeight > 0 ? Math.max(0.4, (clientHeight - TOP - BOTTOM) / clientHeight) : 1;
    const half = Math.tan(THREE.MathUtils.degToRad(this.camera.fov) / 2);
    const vertical = Math.atan(half * free);
    const horizontal = Math.atan(half * this.camera.aspect);
    const distance = (radius * 1.08) / Math.sin(Math.min(vertical, horizontal));
    const direction =
      this.view === "box" ? new THREE.Vector3(0.12, -1, 0.42) : new THREE.Vector3(0.3, -1, 0.95);
    this.controls.target.copy(center);
    this.camera.position.copy(center).addScaledVector(direction.normalize(), distance);
    this.controls.update();
    this.requestRender();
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

  /** Bol om het model. Bij het doosje groeit die gelijkmatig mee met het openen, zodat het beeld niet schokt. */
  private sphere(): THREE.Sphere {
    const still = this.box(this.view, 0);
    if (still.isEmpty()) return new THREE.Sphere(new THREE.Vector3(0, 0, 40), 60);
    const low = still.getBoundingSphere(new THREE.Sphere());
    if (this.view === "printer") return low;
    const high = this.box("box", 1).getBoundingSphere(new THREE.Sphere());
    const f = THREE.MathUtils.smoothstep(this.progress, 0, 1);
    low.center.lerp(high.center, f);
    low.radius += (high.radius - low.radius) * f;
    return low;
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
      mesh.renderOrder = ghost ? 1 : 0;
    }
    this.bed.visible = this.view === "printer";

    const now = this.sphere();
    if (this.framed && this.parts.children.length > 0) {
      const offset = this.camera.position.clone().sub(this.controls.target);
      this.controls.target.add(now.center).sub(this.framed.center);
      this.camera.position
        .copy(this.controls.target)
        .addScaledVector(offset, now.radius / this.framed.radius);
      this.controls.update();
    }
    this.framed = this.parts.children.length > 0 ? now : this.framed;
    this.placeSun(now);
    this.requestRender();
  }

  private placeSun({ center, radius }: THREE.Sphere): void {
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
    this.camera.setViewOffset(clientWidth, clientHeight, 0, (BOTTOM - TOP) / 2, clientWidth, clientHeight);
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
