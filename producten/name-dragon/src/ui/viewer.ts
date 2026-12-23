import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { toCreasedNormals } from "three/addons/utils/BufferGeometryUtils.js";
import type { Dragon } from "../shape";
import { anglesAt, poseFrom, readingHeading, settle, straightHeading } from "./pose";

export type Poser = (dragon: Dragon, angles: number[]) => Record<string, ArrayLike<number>>;
type Frame = { center: THREE.Vector3; half: THREE.Vector3 };

const CREASE_ANGLE = Math.PI / 5;
/** Seconden om van stilliggen naar vol kronkelen te gaan, en terug. */
const EASE = 1.4;

/** Draaibaar 3D-voorbeeld. Tekent alleen als er iets beweegt of verandert. */
export class Viewer {
  private readonly renderer: THREE.WebGLRenderer;
  private readonly scene = new THREE.Scene();
  private readonly camera = new THREE.PerspectiveCamera(32, 1, 1, 6000);
  private readonly controls: OrbitControls;
  private readonly dragon = new THREE.Group();
  private readonly sun = new THREE.DirectionalLight(0xffffff, 2.6);
  private readonly body = new THREE.MeshStandardMaterial({ roughness: 0.55 });
  private readonly accent = new THREE.MeshStandardMaterial({ roughness: 0.45 });
  private readonly trim = new THREE.MeshStandardMaterial({ roughness: 0.5 });
  private model: Dragon | undefined;
  private poser: Poser = () => ({});
  private heading = 0;
  private reading = 0;
  private printed: Frame = { center: new THREE.Vector3(), half: new THREE.Vector3(50, 50, 10) };
  private stretched: Frame = this.printed;
  private frame = 0;
  private last = 0;
  private seconds = 0;
  private strength = 0;
  private moving = false;
  private touched = false;

  constructor(private readonly host: HTMLElement) {
    this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    this.renderer.shadowMap.enabled = true;
    host.prepend(this.renderer.domElement);

    this.camera.up.set(0, 0, 1);
    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.minDistance = 40;
    this.controls.maxDistance = 2500;
    this.controls.maxPolarAngle = Math.PI * 0.49;
    this.controls.addEventListener("start", () => (this.touched = true));
    this.controls.addEventListener("change", () => this.requestRender());

    this.sun.castShadow = true;
    this.sun.shadow.mapSize.set(2048, 2048);
    this.sun.shadow.normalBias = 0.4;
    const sky = new THREE.HemisphereLight(0xffffff, 0x9aa79d, 1.7);
    sky.position.set(0, 0, 1);
    const floor = new THREE.Mesh(new THREE.PlaneGeometry(6000, 6000), new THREE.ShadowMaterial({ opacity: 0.2 }));
    floor.position.z = -0.1;
    floor.receiveShadow = true;
    this.scene.add(sky, this.sun, this.sun.target, this.dragon, floor);

    new ResizeObserver(() => this.resize()).observe(host);
    document.addEventListener("visibilitychange", () => this.requestRender());
    this.resize();
  }

  setModel(model: Dragon, poser: Poser): void {
    for (const child of this.dragon.children) (child as THREE.Mesh).geometry.dispose();
    this.dragon.clear();
    this.model = model;
    this.poser = poser;

    for (const part of model.parts) {
      const indexed = new THREE.BufferGeometry();
      indexed.setAttribute("position", new THREE.BufferAttribute(part.positions, 3));
      indexed.setIndex(new THREE.BufferAttribute(part.indices, 1));
      // De volgorde van de driehoeken blijft gelijk, dus de kleurgroepen kloppen daarna nog.
      const geometry = toCreasedNormals(indexed, CREASE_ANGLE);
      const runs = [
        ...(model.accents[part.name] ?? []).map(([start, count]) => ({ start, count, material: 1 })),
        ...(model.trims[part.name] ?? []).map(([start, count]) => ({ start, count, material: 2 })),
      ].sort((a, b) => a.start - b.start);
      let done = 0;
      for (const { start, count, material } of runs) {
        if (start > done) geometry.addGroup(done, start - done, 0);
        geometry.addGroup(start, count, material);
        done = start + count;
      }
      if (done < part.indices.length) geometry.addGroup(done, part.indices.length - done, 0);
      const mesh = new THREE.Mesh(geometry, [this.body, this.accent, this.trim]);
      mesh.name = part.name;
      mesh.matrixAutoUpdate = false;
      mesh.castShadow = mesh.receiveShadow = true;
      this.dragon.add(mesh);
    }

    const straight = poseFrom(poser(model, model.joints.map(() => 0)));
    this.heading = straightHeading(model, straight);
    this.reading = readingHeading(model);
    this.printed = this.frameAt(0);
    this.stretched = this.frameAt(1);
    this.placeSun();
    if (!this.touched) this.fit();
    this.requestRender();
  }

  setColors(body: string, accent: string, trim: string): void {
    this.body.color.set(body);
    this.accent.color.set(accent);
    this.trim.color.set(trim);
    this.requestRender();
  }

  setMoving(moving: boolean): void {
    this.moving = moving;
    this.touched = false;
    this.fit();
  }

  /** Terug naar het beginbeeld, dat daarna weer met de draak meegroeit. */
  resetView(): void {
    this.touched = false;
    this.fit();
  }

  /** Zet alle schakels neer. `strength` 0 is de printstand, 1 is kronkelen. */
  private place(strength: number): void {
    const { model } = this;
    if (!model) return;
    const angles = anglesAt(model.joints, this.seconds, strength);
    const pose = poseFrom(this.poser(model, angles));
    const spot = settle(model, pose, angles, this.heading, strength);
    for (const mesh of this.dragon.children) {
      mesh.matrix.multiplyMatrices(spot, pose[mesh.name]!);
      mesh.matrixWorldNeedsUpdate = true;
    }
  }

  private frameAt(strength: number): Frame {
    this.place(strength);
    this.dragon.updateMatrixWorld(true);
    const box = new THREE.Box3().setFromObject(this.dragon);
    if (box.isEmpty()) return this.printed;
    return { center: box.getCenter(new THREE.Vector3()), half: box.getSize(new THREE.Vector3()).multiplyScalar(0.5) };
  }

  /** Zet de hele draak schuin van voren in beeld, met ruimte om te kronkelen. */
  private fit(): void {
    const t = this.eased();
    const center = this.printed.center.clone().lerp(this.stretched.center, t);
    const half = this.printed.half.clone().lerp(this.stretched.half, t);
    // Op een smal scherm ligt een lange draak schuin de diepte in, dan blijft hij groot.
    const narrow = this.camera.aspect < 1;
    // In de printstand kijkt de camera zo dat de naam rechtop staat.
    const side = THREE.MathUtils.lerp(this.reading, narrow ? -Math.PI / 4 : -0.22, t);
    const height = THREE.MathUtils.lerp(1.15, 0.95, t);
    const direction = new THREE.Vector3(Math.sin(side), -Math.cos(side), height).normalize();
    this.camera.position.copy(center).add(direction);
    this.camera.lookAt(center);
    this.camera.updateMatrixWorld();
    const right = new THREE.Vector3().setFromMatrixColumn(this.camera.matrixWorld, 0);
    const up = new THREE.Vector3().setFromMatrixColumn(this.camera.matrixWorld, 1);
    const tall = Math.tan(THREE.MathUtils.degToRad(this.camera.fov) / 2);
    let distance = 60;
    for (const x of [-1, 1]) for (const y of [-1, 1]) for (const z of [-1, 1]) {
      const corner = new THREE.Vector3(x * half.x, y * half.y, z * half.z);
      const near = corner.dot(direction);
      distance = Math.max(
        distance,
        near + (Math.abs(corner.dot(right)) * 1.1) / (tall * this.camera.aspect),
        near + (Math.abs(corner.dot(up)) * 1.25) / tall,
      );
    }
    this.controls.target.copy(center);
    this.camera.position.copy(center).addScaledVector(direction, distance);
    this.controls.update();
    this.requestRender();
  }

  private placeSun(): void {
    const { center } = this.stretched;
    const radius = Math.max(this.printed.half.length(), this.stretched.half.length()) * 1.1;
    this.sun.target.position.copy(center);
    this.sun.position.copy(center).add(new THREE.Vector3(-0.7, -0.9, 2.2).multiplyScalar(radius * 1.5));
    const shadow = this.sun.shadow.camera;
    shadow.left = shadow.bottom = -radius * 1.2;
    shadow.right = shadow.top = radius * 1.2;
    shadow.near = radius * 0.3;
    shadow.far = radius * 7;
    shadow.updateProjectionMatrix();
  }

  private resize(): void {
    const { clientWidth, clientHeight } = this.host;
    if (clientWidth === 0 || clientHeight === 0) return;
    this.renderer.setSize(clientWidth, clientHeight);
    this.camera.aspect = clientWidth / clientHeight;
    this.camera.updateProjectionMatrix();
    if (!this.touched) this.fit();
    this.requestRender();
  }

  private requestRender(): void {
    this.frame ||= requestAnimationFrame((now) => this.render(now));
  }

  private eased(): number {
    return THREE.MathUtils.smoothstep(this.strength, 0, 1);
  }

  private render(now: number): void {
    this.frame = 0;
    const step = this.last ? Math.min((now - this.last) / 1000, 0.05) : 0;
    this.strength = THREE.MathUtils.clamp(this.strength + (this.moving ? step : -step) / EASE, 0, 1);
    this.seconds += step;
    this.place(this.eased());
    if (!this.touched && this.strength > 0 && this.strength < 1) this.fit();
    this.renderer.render(this.scene, this.camera);

    const busy = (this.moving || this.strength > 0) && !document.hidden;
    this.last = busy ? now : 0;
    if (busy) this.requestRender();
  }
}
