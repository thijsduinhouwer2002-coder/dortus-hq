import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { toCreasedNormals } from "three/addons/utils/BufferGeometryUtils.js";
import type { Model } from "../model";

const BED_SIZE = 256;
const CREASE_ANGLE = Math.PI / 6;

/** Draaibaar 3D-voorbeeld van een model op een printbed. Tekent alleen als er iets verandert. */
export class Viewer {
  private readonly renderer: THREE.WebGLRenderer;
  private readonly scene = new THREE.Scene();
  private readonly camera = new THREE.PerspectiveCamera(35, 1, 1, 4000);
  private readonly controls: OrbitControls;
  private readonly model = new THREE.Group();
  private readonly sun = new THREE.DirectionalLight(0xffffff, 2.2);
  private frame = 0;

  constructor(private readonly host: HTMLElement) {
    this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    this.renderer.shadowMap.enabled = true;
    host.append(this.renderer.domElement);

    this.camera.up.set(0, 0, 1);
    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.minDistance = 40;
    this.controls.maxDistance = 1500;
    this.controls.addEventListener("change", () => this.requestRender());

    this.sun.castShadow = true;
    this.sun.shadow.mapSize.set(2048, 2048);
    this.sun.shadow.normalBias = 0.5;
    const sky = new THREE.HemisphereLight(0xffffff, 0x8f989c, 1.9);
    sky.position.set(0, 0, 1);
    this.scene.add(sky, this.sun, this.sun.target, this.model);
    this.addBed();

    new ResizeObserver(() => this.resize()).observe(host);
    this.resize();
  }

  setModel(model: Model): void {
    const before = this.model.children.length > 0 ? this.bounds() : undefined;
    for (const child of this.model.children) {
      const mesh = child as THREE.Mesh<THREE.BufferGeometry, THREE.Material>;
      mesh.geometry.dispose();
      mesh.material.dispose();
    }
    this.model.clear();

    for (const part of model.parts) {
      const indexed = new THREE.BufferGeometry();
      indexed.setAttribute("position", new THREE.BufferAttribute(part.positions, 3));
      indexed.setIndex(new THREE.BufferAttribute(part.indices, 1));
      const geometry = toCreasedNormals(indexed, CREASE_ANGLE);
      const mesh = new THREE.Mesh(
        geometry,
        new THREE.MeshStandardMaterial({ color: part.color, roughness: 0.65 }),
      );
      mesh.name = part.name;
      mesh.castShadow = true;
      mesh.receiveShadow = true;
      this.model.add(mesh);
    }
    this.placeSun();
    if (before && model.parts.length > 0) this.follow(before);
    this.requestRender();
  }

  setColor(partName: string, color: string): void {
    for (const child of this.model.children) {
      if (child.name !== partName) continue;
      (child as THREE.Mesh<THREE.BufferGeometry, THREE.MeshStandardMaterial>).material.color.set(color);
    }
    this.requestRender();
  }

  /** Zet het hele model schuin van voren in beeld. */
  resetView(): void {
    const { center, radius } = this.bounds();
    const vertical = THREE.MathUtils.degToRad(this.camera.fov) / 2;
    const horizontal = Math.atan(Math.tan(vertical) * this.camera.aspect);
    const distance = (radius * 1.15) / Math.sin(Math.min(vertical, horizontal));
    const direction = new THREE.Vector3(0.55, -1, 0.62).normalize();
    this.controls.target.copy(center);
    this.camera.position.copy(center).addScaledVector(direction, distance);
    this.controls.update();
    this.requestRender();
  }

  /** Laat het beeld meegroeien met het model, met dezelfde kijkrichting en zoom. */
  private follow(before: THREE.Sphere): void {
    const after = this.bounds();
    const offset = this.camera.position.clone().sub(this.controls.target);
    this.controls.target.add(after.center).sub(before.center);
    this.camera.position
      .copy(this.controls.target)
      .addScaledVector(offset, after.radius / before.radius);
    this.controls.update();
  }

  private bounds(): THREE.Sphere {
    const box = new THREE.Box3().setFromObject(this.model);
    return box.isEmpty()
      ? new THREE.Sphere(new THREE.Vector3(), 50)
      : box.getBoundingSphere(new THREE.Sphere());
  }

  private placeSun(): void {
    const { center, radius } = this.bounds();
    this.sun.target.position.copy(center);
    this.sun.position.copy(center).add(new THREE.Vector3(-1, -1.2, 2.2).multiplyScalar(radius * 2));
    const shadow = this.sun.shadow.camera;
    shadow.left = shadow.bottom = -radius * 2;
    shadow.right = shadow.top = radius * 2;
    shadow.near = radius * 0.5;
    shadow.far = radius * 10;
    shadow.updateProjectionMatrix();
  }

  private addBed(): void {
    const grid = new THREE.GridHelper(BED_SIZE, 16, 0x9aa5a8, 0xc3cbcd);
    grid.rotation.x = Math.PI / 2;
    grid.position.z = -0.15;
    const shadow = new THREE.Mesh(
      new THREE.PlaneGeometry(BED_SIZE, BED_SIZE),
      new THREE.ShadowMaterial({ opacity: 0.18 }),
    );
    shadow.position.z = -0.1;
    shadow.receiveShadow = true;
    this.scene.add(grid, shadow);
  }

  private resize(): void {
    const { clientWidth, clientHeight } = this.host;
    if (clientWidth === 0 || clientHeight === 0) return;
    this.renderer.setSize(clientWidth, clientHeight);
    this.camera.aspect = clientWidth / clientHeight;
    this.camera.updateProjectionMatrix();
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
