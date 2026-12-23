/** De voorbeelden op de pagina. Herkomst en licenties staan in modellen/BRONNEN.txt. */
import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { OBJLoader } from "three/addons/loaders/OBJLoader.js";
import avocadoUrl from "../modellen/avocado.glb?inline";
import cowText from "../modellen/spot.obj?raw";
import { divide } from "./cut";
import { soften } from "./open";
import type { Inside } from "./zipper";

export interface Sample {
  name: string;
  wall: string;
  /** Kijkrichtingen waarbij de rits goed zit, in achtste slagen. */
  turns: number[];
  inside: Inside;
  load(): Promise<THREE.Object3D>;
}

function bytes(url: string): ArrayBuffer {
  const text = atob(url.slice(url.indexOf(",") + 1));
  return Uint8Array.from(text, (c) => c.charCodeAt(0)).buffer;
}

const glb = async (url: string): Promise<THREE.Object3D> => (await new GLTFLoader().parseAsync(bytes(url), "")).scene;

/** Vaste, gladde ruis voor de vlekken van de koe. */
function blob(x: number, y: number, z: number): number {
  return Math.sin(x * 5.1 + 1.3 * Math.sin(y * 3.7 + 0.8)) + Math.sin(y * 4.3 + 1.1 * Math.sin(z * 4.1 + 2.1)) + Math.sin(z * 4.7 + 1.2 * Math.sin(x * 4.4 + 4));
}

async function cow(): Promise<THREE.Object3D> {
  const root = soften(new OBJLoader().parse(cowText));
  root.traverse((object) => {
    const mesh = object as THREE.Mesh;
    if (!mesh.isMesh) return;
    const rough = mesh.geometry, fine = divide({
      position: rough.getAttribute("position").array as Float32Array, normal: rough.getAttribute("normal").array as Float32Array, extra: new Float32Array(), extraSize: 0,
    }, 0.026);
    mesh.geometry = new THREE.BufferGeometry();
    mesh.geometry.setAttribute("position", new THREE.BufferAttribute(fine.position, 3));
    mesh.geometry.setAttribute("normal", new THREE.BufferAttribute(fine.normal, 3));
    const at = mesh.geometry.getAttribute("position"), color = new Float32Array(at.count * 3);
    const cream = new THREE.Color(0xf4ead9), dark = new THREE.Color(0x3a2a24), pink = new THREE.Color(0xe7a59a), black = new THREE.Color(0x0d0b0b), white = new THREE.Color(0xffffff), mixed = new THREE.Color();
    for (let i = 0; i < at.count; i++) {
      const x = at.getX(i), y = at.getY(i), z = at.getZ(i), head = THREE.MathUtils.smoothstep(-z, 0.18, 0.28) * THREE.MathUtils.smoothstep(y, 0.1, 0.16);
      const near = (cx: number, cy: number, r: number) => (z < -0.3 ? 1 - THREE.MathUtils.smoothstep(Math.hypot(Math.abs(x) - cx, y - cy), r * 0.72, r * 1.12) : 0);
      mixed.copy(cream).lerp(dark, THREE.MathUtils.smoothstep(blob(x * 1.7 + 0.4, y * 1.5, z * 1.4), 0.7, 0.8) * (1 - head));
      mixed.lerp(dark, near(0.34, 0.62, 0.17) * (x > 0 ? 1 : 0));
      mixed.lerp(pink, THREE.MathUtils.smoothstep(-z, 0.4, 0.43) * (1 - THREE.MathUtils.smoothstep(y, 0.36, 0.38)));
      mixed.lerp(black, near(0.26, 0.6, 0.055)).lerp(white, near(0.243, 0.622, 0.017)).lerp(black, near(0.13, 0.29, 0.032));
      mixed.toArray(color, i * 3);
    }
    mesh.geometry.setAttribute("color", new THREE.BufferAttribute(color, 3));
    mesh.material = new THREE.MeshStandardMaterial({ roughness: 0.55 });
  });
  return root;
}

async function pumpkin(): Promise<THREE.Object3D> {
  const root = new THREE.Group();
  const body = new THREE.SphereGeometry(1, 180, 90), at = body.getAttribute("position");
  const color = new Float32Array(at.count * 3), low = new THREE.Color(0xb84a0c), high = new THREE.Color(0xf08a24), c = new THREE.Color();
  for (let i = 0; i < at.count; i++) {
    const x = at.getX(i), y = at.getY(i), z = at.getZ(i), around = Math.atan2(x, z);
    const lobe = Math.abs(Math.cos(around * 5)) ** 0.7, ring = Math.sqrt(Math.max(0, 1 - y * y));
    const r = 1 - 0.13 * (1 - lobe) * ring ** 0.5;
    const dip = 0.24 * Math.exp(-((ring / 0.32) ** 2));
    at.setXYZ(i, x * r * 1.12, y * 0.84 - Math.sign(y) * dip, z * r * 1.12);
    c.copy(low).lerp(high, lobe).toArray(color, i * 3);
  }
  body.setAttribute("color", new THREE.BufferAttribute(color, 3));
  body.computeVertexNormals();
  root.add(new THREE.Mesh(body, new THREE.MeshStandardMaterial({ roughness: 0.42 })));
  const path = new THREE.CatmullRomCurve3([[0, 0.5, 0], [0, 0.7, 0], [0, 0.86, 0], [0, 0.98, -0.02]].map(([x, y, z]) => new THREE.Vector3(x, y, z)));
  root.add(new THREE.Mesh(new THREE.TubeGeometry(path, 24, 0.1, 24), new THREE.MeshStandardMaterial({ color: 0x55702e, roughness: 0.8 })));
  return root;
}

export const SAMPLES: Sample[] = [
  { name: "Cow", wall: "#7fa3a0", turns: [4, 0], inside: "candy", load: cow },
  { name: "Avocado", wall: "#d9a441", turns: [0, 4], inside: "chrome", load: () => glb(avocadoUrl) },
  { name: "Pumpkin", wall: "#8fb0b5", turns: [0, 1, 2], inside: "gold", load: pumpkin },
];
