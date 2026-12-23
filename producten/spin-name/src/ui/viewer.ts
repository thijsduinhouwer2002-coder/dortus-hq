import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { toCreasedNormals } from "three/addons/utils/BufferGeometryUtils.js";
import type { Built } from "./builder";

const CREASE_ANGLE = Math.PI / 6;
/** Bijna van boven, want zo lees je de letters. */
const VIEW_DIRECTION = new THREE.Vector3(0, -0.5, 1).normalize();

type PartMesh = THREE.Mesh<THREE.BufferGeometry, THREE.MeshStandardMaterial>;

/** Draaibaar 3D-voorbeeld. Tekent alleen als er iets verandert. */
export class Viewer {
  /** Wordt aangeroepen als iemand het draaiwiel met de vinger of muis draait, in graden. */
  onWheel: (degrees: number) => void = () => {};
  onGrab: () => void = () => {};
  /** Of iemand de camera zelf heeft verplaatst. */
  onMoved: (moved: boolean) => void = () => {};

  private readonly renderer: THREE.WebGLRenderer;
  private readonly scene = new THREE.Scene();
  private readonly camera = new THREE.PerspectiveCamera(30, 1, 1, 6000);
  private readonly controls: OrbitControls;
  private readonly model = new THREE.Group();
  private readonly sun = new THREE.DirectionalLight(0xffffff, 2.4);
  private readonly raycaster = new THREE.Raycaster();
  private readonly box = new THREE.Box3();
  private driver = "";
  private touched = false;
  private frame = 0;
  private grabbed: { pointer: number; angle: number; plane: THREE.Plane; center: THREE.Vector3 } | undefined;

  constructor(private readonly host: HTMLElement) {
    this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    this.renderer.shadowMap.enabled = true;
    const canvas = this.renderer.domElement;
    host.prepend(canvas);

    // Eerst het wiel, dan pas de camera: daarom luisteren we op de omhullende, vóór het canvas.
    host.addEventListener("pointerdown", (event) => this.grab(event), true);
    canvas.addEventListener("pointermove", (event) => this.drag(event));
    for (const type of ["pointerup", "pointercancel"] as const) {
      canvas.addEventListener(type, (event) => this.release(event));
    }

    this.camera.up.set(0, 0, 1);
    this.controls = new OrbitControls(this.camera, canvas);
    this.controls.enablePan = false;
    // De naam blijft altijd van voren te zien.
    this.controls.maxPolarAngle = THREE.MathUtils.degToRad(72);
    this.controls.minAzimuthAngle = THREE.MathUtils.degToRad(-70);
    this.controls.maxAzimuthAngle = THREE.MathUtils.degToRad(70);
    this.controls.addEventListener("start", () => this.setTouched(true));
    this.controls.addEventListener("change", () => this.requestRender());

    this.sun.castShadow = true;
    this.sun.shadow.mapSize.set(2048, 2048);
    this.sun.shadow.normalBias = 0.3;
    const sky = new THREE.HemisphereLight(0xffffff, 0xb9b4c4, 1.9);
    sky.position.set(0, 0, 1);
    const floor = new THREE.Mesh(new THREE.PlaneGeometry(3000, 3000), new THREE.ShadowMaterial({ opacity: 0.2 }));
    floor.position.z = -0.1;
    floor.receiveShadow = true;
    this.scene.add(sky, this.sun, this.sun.target, this.model, floor);

    new ResizeObserver(() => this.resize()).observe(host);
    this.resize();
  }

  setDesign(design: Built, colors: Map<string, string>): void {
    for (const mesh of this.meshes()) {
      mesh.geometry.dispose();
      mesh.material.dispose();
    }
    this.model.clear();
    this.driver = design.driver;

    const origins = new Map<string, readonly number[]>();
    for (const { part, letterPart, origin } of design.gears) {
      origins.set(part, origin);
      if (letterPart) origins.set(letterPart, origin);
    }
    for (const part of design.view.parts) {
      const [x = 0, y = 0, z = 0] = origins.get(part.name) ?? [];
      const indexed = new THREE.BufferGeometry();
      indexed.setAttribute("position", new THREE.BufferAttribute(part.positions.slice(), 3));
      indexed.setIndex(new THREE.BufferAttribute(part.indices, 1));
      indexed.translate(-x, -y, -z);
      const mesh: PartMesh = new THREE.Mesh(
        toCreasedNormals(indexed, CREASE_ANGLE),
        new THREE.MeshStandardMaterial({ color: colors.get(part.name) ?? part.color, roughness: 0.6 }),
      );
      mesh.name = part.name;
      mesh.position.set(x, y, z);
      mesh.castShadow = mesh.receiveShadow = true;
      this.model.add(mesh);
    }
    this.model.updateMatrixWorld(true);
    this.box.setFromObject(this.model);
    this.placeSun();
    if (this.touched) this.requestRender();
    else this.resetView();
  }

  setColors(colors: Map<string, string>): void {
    for (const mesh of this.meshes()) mesh.material.color.set(colors.get(mesh.name) ?? "#ffffff");
    this.requestRender();
  }

  /** Graden per onderdeel, positief is tegen de klok in. */
  setAngles(angles: Record<string, number>): void {
    for (const mesh of this.meshes()) mesh.rotation.z = THREE.MathUtils.degToRad(angles[mesh.name] ?? 0);
    this.requestRender();
  }

  /** Zet het hele model zo groot mogelijk in beeld. */
  resetView(): void {
    this.setTouched(false);
    if (this.box.isEmpty()) return;
    const center = this.box.getCenter(new THREE.Vector3());
    this.camera.position.copy(center).add(VIEW_DIRECTION);
    this.camera.lookAt(center);
    this.camera.updateMatrixWorld();

    // De tekst bovenin en de knoppen onderin mogen niet over het model vallen.
    const { clientWidth: width, clientHeight: height } = this.host;
    const above = Math.min(48, height * 0.2);
    const below = Math.min(height < 420 ? 80 : 96, height * 0.35);
    const reserved = (above + below) / Math.max(1, height);
    const tanY = Math.tan(THREE.MathUtils.degToRad(this.camera.fov) / 2);
    const tanX = tanY * this.camera.aspect;
    const roomX = tanX * 0.92;
    const roomY = tanY * (1 - reserved) * 0.92;
    const inverse = this.camera.quaternion.clone().invert();
    const { min, max } = this.box;
    let distance = 0;
    for (const x of [min.x, max.x]) {
      for (const y of [min.y, max.y]) {
        for (const z of [min.z, max.z]) {
          const corner = new THREE.Vector3(x, y, z).sub(center).applyQuaternion(inverse);
          distance = Math.max(distance, corner.z + Math.abs(corner.x) / roomX, corner.z + Math.abs(corner.y) / roomY);
        }
      }
    }
    this.controls.minDistance = distance * 0.25;
    this.controls.maxDistance = distance * 3;
    this.controls.target.copy(center);
    this.camera.position.copy(center).addScaledVector(VIEW_DIRECTION, distance);
    this.camera.setViewOffset(width, height, 0, (below - above) / 2, width, height);
    this.controls.update();
    this.requestRender();
  }

  private setTouched(touched: boolean): void {
    this.touched = touched;
    this.onMoved(touched);
  }

  private meshes(): PartMesh[] {
    return this.model.children as PartMesh[];
  }

  private aim(event: PointerEvent): void {
    const area = this.renderer.domElement.getBoundingClientRect();
    this.raycaster.setFromCamera(
      new THREE.Vector2(
        ((event.clientX - area.left) / area.width) * 2 - 1,
        1 - ((event.clientY - area.top) / area.height) * 2,
      ),
      this.camera,
    );
  }

  private hit(): THREE.Intersection | undefined {
    const first = this.raycaster.intersectObjects(this.model.children, false)[0];
    if (first?.object.name === this.driver) return first;
    // In het vingergat raak je het wiel zelf niet: kijk of het punt binnen de rand ligt.
    const wheel = this.meshes().find((mesh) => mesh.name === this.driver);
    if (!wheel) return undefined;
    wheel.geometry.computeBoundingBox();
    const bounds = wheel.geometry.boundingBox!;
    const center = wheel.position.clone().setZ(wheel.position.z + bounds.max.z);
    const point = this.raycaster.ray.intersectPlane(new THREE.Plane(new THREE.Vector3(0, 0, 1), -center.z), new THREE.Vector3());
    if (!point || point.distanceTo(center) > bounds.max.x * 0.95) return undefined;
    if (first && first.point.z > center.z + 0.5) return undefined;
    return { point, object: wheel, distance: 0 };
  }

  private grab(event: PointerEvent): void {
    if (event.target !== this.renderer.domElement || this.grabbed || event.button !== 0) return;
    this.aim(event);
    const hit = this.hit();
    if (!hit) return;
    event.stopPropagation();
    this.renderer.domElement.setPointerCapture(event.pointerId);
    const center = hit.object.position.clone();
    const plane = new THREE.Plane(new THREE.Vector3(0, 0, 1), -hit.point.z);
    this.grabbed = {
      pointer: event.pointerId,
      angle: Math.atan2(hit.point.y - center.y, hit.point.x - center.x),
      plane,
      center,
    };
    this.onGrab();
  }

  private drag(event: PointerEvent): void {
    this.aim(event);
    const { grabbed } = this;
    if (!grabbed) {
      if (event.pointerType === "mouse" && event.buttons === 0) {
        this.renderer.domElement.classList.toggle("on-wheel", this.hit() !== undefined);
      }
      return;
    }
    if (event.pointerId !== grabbed.pointer) return;
    const point = this.raycaster.ray.intersectPlane(grabbed.plane, new THREE.Vector3());
    if (!point) return;
    const angle = Math.atan2(point.y - grabbed.center.y, point.x - grabbed.center.x);
    const change = Math.atan2(Math.sin(angle - grabbed.angle), Math.cos(angle - grabbed.angle));
    grabbed.angle = angle;
    this.onWheel(THREE.MathUtils.radToDeg(change));
  }

  private release(event: PointerEvent): void {
    if (event.pointerId === this.grabbed?.pointer) this.grabbed = undefined;
  }

  private placeSun(): void {
    const { center, radius } = this.box.getBoundingSphere(new THREE.Sphere());
    this.sun.target.position.copy(center);
    this.sun.position.copy(center).add(new THREE.Vector3(-0.8, 0.9, 2.4).multiplyScalar(radius * 2));
    const shadow = this.sun.shadow.camera;
    shadow.left = shadow.bottom = -radius * 1.2;
    shadow.right = shadow.top = radius * 1.2;
    shadow.near = radius * 0.5;
    shadow.far = radius * 10;
    shadow.updateProjectionMatrix();
  }

  private resize(): void {
    const { clientWidth, clientHeight } = this.host;
    if (clientWidth === 0 || clientHeight === 0) return;
    this.renderer.setSize(clientWidth, clientHeight);
    this.camera.aspect = clientWidth / clientHeight;
    this.camera.updateProjectionMatrix();
    if (this.touched) {
      this.camera.clearViewOffset();
      this.requestRender();
    } else {
      this.resetView();
    }
  }

  private requestRender(): void {
    this.frame ||= requestAnimationFrame(() => {
      this.frame = 0;
      this.renderer.render(this.scene, this.camera);
    });
  }
}
