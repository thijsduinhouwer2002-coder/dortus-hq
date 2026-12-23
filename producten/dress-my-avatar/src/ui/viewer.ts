import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import type { Bone, Figure, Material, Pose, Surface } from "../model";

/** Een figuur in beeld: de botten, met oppervlakken die eraan hangen. */
class Doll {
  readonly root = new THREE.Group();
  private readonly bones: THREE.Bone[];
  private readonly rest: THREE.Matrix4[];
  private readonly skeleton: THREE.Skeleton;
  private readonly made: { dispose(): void }[] = [];

  constructor(private readonly source: Bone[]) {
    this.rest = source.map((bone) => new THREE.Matrix4().fromArray(bone.rest));
    // De botten staan los van elkaar met hun stand in de wereld. Zo hoeft er niets ontbonden te worden.
    this.bones = this.rest.map((rest) => {
      const bone = new THREE.Bone();
      bone.matrixAutoUpdate = false;
      bone.matrix.copy(rest);
      return bone;
    });
    this.root.add(...this.bones);
    this.skeleton = new THREE.Skeleton(this.bones, this.rest.map((rest) => rest.clone().invert()));
  }

  add(surfaces: Surface[], materials: Material[]): void {
    for (const s of surfaces) {
      const geometry = new THREE.BufferGeometry();
      geometry.setAttribute("position", new THREE.BufferAttribute(s.positions, 3));
      geometry.setAttribute("normal", new THREE.BufferAttribute(s.normals, 3));
      if (s.uvs.length > 0) geometry.setAttribute("uv", new THREE.BufferAttribute(s.uvs, 2));
      geometry.setAttribute("skinIndex", new THREE.BufferAttribute(s.joints, 4));
      geometry.setAttribute("skinWeight", new THREE.BufferAttribute(s.weights, 4));
      geometry.setIndex(new THREE.BufferAttribute(s.indices, 1));
      const mesh = new THREE.SkinnedMesh(geometry, this.paint(materials[s.material]!));
      mesh.bind(this.skeleton, new THREE.Matrix4());
      mesh.frustumCulled = false;
      this.root.add(mesh);
      this.made.push(geometry);
    }
  }

  private paint({ color, image, alpha, doubleSided }: Material): THREE.Material {
    const material = new THREE.MeshLambertMaterial({
      color: new THREE.Color(color[0], color[1], color[2]), opacity: alpha === "blend" ? color[3] : 1,
      transparent: alpha === "blend", alphaTest: alpha === "mask" ? 0.5 : 0, side: doubleSided ? THREE.DoubleSide : THREE.FrontSide,
    });
    this.made.push(material);
    if (image) {
      const url = URL.createObjectURL(new Blob([image.data.slice()], { type: image.mime }));
      const texture = new THREE.TextureLoader().load(url, () => {
        URL.revokeObjectURL(url);
        this.onPicture();
      });
      texture.flipY = false;
      texture.colorSpace = THREE.SRGBColorSpace;
      texture.wrapS = texture.wrapT = THREE.RepeatWrapping;
      material.map = texture;
      this.made.push(texture);
    }
    return material;
  }

  onPicture: () => void = () => {};

  /** Draait botten om hun eigen gewricht. Wat eraan vastzit, draait mee. */
  pose(turns: Pose["turns"]): void {
    const moved: THREE.Matrix4[] = [];
    this.source.forEach((bone, i) => {
      const parent = bone.parent < 0 ? new THREE.Matrix4() : moved[bone.parent]!;
      const turn = bone.human ? turns[bone.human] : undefined;
      const change = parent.clone();
      if (turn) {
        const at = new THREE.Vector3().setFromMatrixPosition(this.rest[i]!);
        change
          .multiply(new THREE.Matrix4().makeTranslation(at))
          .multiply(new THREE.Matrix4().makeRotationFromQuaternion(new THREE.Quaternion(...turn)))
          .multiply(new THREE.Matrix4().makeTranslation(at.negate()));
      }
      moved.push(change);
      this.bones[i]!.matrix.copy(change).multiply(this.rest[i]!);
    });
  }

  dispose(): void {
    for (const thing of this.made) thing.dispose();
  }
}

export type Slot = "avatar" | "outfit";

/** Beide figuren naast elkaar, of na het passen alleen de aangeklede avatar. */
export class Viewer {
  private readonly renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  private readonly scene = new THREE.Scene();
  private readonly camera = new THREE.PerspectiveCamera(28, 1, 0.05, 60);
  private readonly controls: OrbitControls;
  private readonly dolls = new Map<Slot, Doll>();
  private waiting = false;

  constructor(private readonly host: HTMLElement) {
    this.renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
    host.append(this.renderer.domElement);
    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.enablePan = false;
    this.controls.addEventListener("change", () => this.draw());
    const sun = new THREE.DirectionalLight(0xffffff, 2);
    sun.position.set(1, 2, 3);
    this.scene.add(new THREE.HemisphereLight(0xffffff, 0xc9c2d8, 2.2), sun);
    new ResizeObserver(() => this.resize()).observe(host);
    this.resize();
  }

  /** `surfaces` hangt aan de botten van `figure`, maar mag eigen materialen hebben. */
  show(slot: Slot, figure: Figure, layers: { surfaces: Surface[]; materials: Material[] }[]): void {
    this.hide(slot);
    const doll = new Doll(figure.bones);
    doll.onPicture = () => this.draw();
    for (const { surfaces, materials } of layers) doll.add(surfaces, materials);
    this.dolls.set(slot, doll);
    this.scene.add(doll.root);
    this.arrange();
  }

  hide(slot: Slot): void {
    const old = this.dolls.get(slot);
    if (!old) return;
    this.scene.remove(old.root);
    old.dispose();
    this.dolls.delete(slot);
    this.arrange();
  }

  pose(slot: Slot, turns: Pose["turns"]): void {
    this.dolls.get(slot)?.pose(turns);
    this.draw();
  }

  private arrange(): void {
    const both = this.dolls.size > 1;
    this.dolls.forEach((doll, slot) => doll.root.position.setX(both ? (slot === "avatar" ? -0.85 : 0.85) : 0));
    this.controls.target.set(0, 0.85, 0);
    const wide = both ? 3.4 : 1.8;
    const half = Math.tan((this.camera.fov * Math.PI) / 360);
    this.camera.position.set(0, 1, Math.max(1.05 / half, wide / 2 / (half * this.camera.aspect)) + 0.3);
    this.controls.update();
    this.draw();
  }

  private resize(): void {
    const { clientWidth: width, clientHeight: height } = this.host;
    if (width === 0 || height === 0) return;
    this.renderer.setSize(width, height);
    this.camera.aspect = width / height;
    this.camera.updateProjectionMatrix();
    this.arrange();
  }

  private draw(): void {
    if (this.waiting) return;
    this.waiting = true;
    requestAnimationFrame(() => {
      this.waiting = false;
      this.renderer.render(this.scene, this.camera);
    });
  }
}
