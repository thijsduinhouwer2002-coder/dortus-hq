import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { toCreasedNormals } from "three/addons/utils/BufferGeometryUtils.js";
import type { DragonModel, Link } from "../dragon";
import { poseLinks, waveAngles } from "./pose";

const CREASE_ANGLE = Math.PI / 5;
/** Seconden om van stilliggen naar vol kronkelen te gaan, en terug. */
const EASE = 0.9;

/** Draaibaar 3D-voorbeeld. Tekent alleen als er iets beweegt of verandert. */
export class Viewer {
  private readonly renderer: THREE.WebGLRenderer;
  private readonly scene = new THREE.Scene();
  private readonly camera = new THREE.PerspectiveCamera(32, 1, 1, 6000);
  private readonly controls: OrbitControls;
  private readonly dragon = new THREE.Group();
  private readonly sun = new THREE.DirectionalLight(0xffffff, 2.6);
  private links: Link[] = [];
  private bounds = new THREE.Box3(new THREE.Vector3(-50, -50, 0), new THREE.Vector3(50, 50, 10));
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

  setModel(model: DragonModel): void {
    this.dragon.traverse((child) => {
      if (!(child instanceof THREE.Mesh)) return;
      child.geometry.dispose();
      child.material.dispose();
    });
    this.dragon.clear();
    this.links = model.links;

    for (const link of model.links) {
      const group = new THREE.Group();
      group.matrixAutoUpdate = false;
      for (const index of link.parts) {
        const part = model.parts[index]!;
        const indexed = new THREE.BufferGeometry();
        indexed.setAttribute("position", new THREE.BufferAttribute(part.positions, 3));
        indexed.setIndex(new THREE.BufferAttribute(part.indices, 1));
        const mesh = new THREE.Mesh(
          toCreasedNormals(indexed, CREASE_ANGLE),
          new THREE.MeshStandardMaterial({ color: part.color, roughness: 0.55 }),
        );
        mesh.name = part.name;
        mesh.castShadow = mesh.receiveShadow = true;
        group.add(mesh);
      }
      this.dragon.add(group);
    }
    this.bounds.setFromObject(this.dragon);
    this.placeSun();
    if (!this.touched) this.fit();
    this.requestRender();
  }

  setColor(partName: string, color: string): void {
    this.dragon.traverse((child) => {
      if (child instanceof THREE.Mesh && child.name === partName) child.material.color.set(color);
    });
    this.requestRender();
  }

  setMoving(moving: boolean): void {
    this.moving = moving;
    this.requestRender();
  }

  /** Terug naar het beginbeeld, dat daarna weer met de draak meegroeit. */
  resetView(): void {
    this.touched = false;
    this.fit();
  }

  /** Zet de hele draak schuin van voren in beeld, met ruimte om te kronkelen. */
  private fit(): void {
    if (this.bounds.isEmpty()) return;
    const center = this.bounds.getCenter(new THREE.Vector3());
    const half = this.bounds.getSize(new THREE.Vector3()).multiplyScalar(0.5);
    half.y = Math.max(half.y, half.x * 0.22);
    // Op een smal scherm ligt een lange draak schuin de diepte in, dan blijft hij groot.
    const narrow = this.camera.aspect < 1;
    const long = half.x > half.y * 2;
    const direction = (narrow && long ? new THREE.Vector3(-0.62, -0.62, 0.95) : new THREE.Vector3(-0.22, -1, 0.95)).normalize();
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
    const { center, radius } = this.bounds.getBoundingSphere(new THREE.Sphere());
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

  private render(now: number): void {
    this.frame = 0;
    const step = this.last ? Math.min((now - this.last) / 1000, 0.05) : 0;
    this.strength = THREE.MathUtils.clamp(this.strength + (this.moving ? step : -step) / EASE, 0, 1);
    this.seconds += step;
    const eased = THREE.MathUtils.smoothstep(this.strength, 0, 1);
    const pose = poseLinks(this.links, waveAngles(this.links, this.seconds, eased));
    pose.forEach((matrix, i) => {
      const group = this.dragon.children[i]!;
      group.matrix.copy(matrix);
      group.matrixWorldNeedsUpdate = true;
    });
    this.renderer.render(this.scene, this.camera);

    const busy = (this.moving || this.strength > 0) && !document.hidden;
    this.last = busy ? now : 0;
    if (busy) this.requestRender();
  }
}
