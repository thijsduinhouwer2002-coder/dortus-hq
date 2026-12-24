/** Het 3D-deel. Wordt pas geladen als iemand de robot aanraakt. */
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { ballTurn, hingeTurn, inward, keepOut, OVER } from "./bend";
import { assemble, unpack, type Joint } from "./robot";

export interface State { index: number; degrees: number; limit: number; hinge: boolean; over: boolean; placed: number }

export interface View {
  place: (index: number, wiggle: boolean) => void;
  placeAll: () => void;
  apart: (on: boolean) => void;
  reset: () => void;
  bend: (index: number, degrees: number) => void;
  /** Begint te slepen op het scherm, eventueel met een vast gewricht (als je op een stip drukt). */
  grab: (event: PointerEvent, index?: number) => boolean;
  /** Alleen voor tests en de stilstaande foto. */
  draw: () => void;
  screen: (index: number, along?: number) => { x: number; y: number };
}

interface Live extends Joint {
  shown: number;
  placed: boolean;
  turn: THREE.Quaternion;
  goal: THREE.Quaternion;
  degrees: number;
  home: THREE.Vector3;
  axis: THREE.Vector3;
}

const HEAD_SPIN = 60;
/** Zoveel graden samen kunnen de benen naar elkaar toe voor de voeten elkaar raken. */
const LEG_ROOM = 5;
/** Zo dichtbij, in pixels, telt een aanraking nog mee voor een lid dat al een gewricht heeft. */
const NEAR = 18;

export async function open(canvas: HTMLCanvasElement, robotUrl: string, changed: (state: State) => void, moved: (dots: { x: number; y: number; hidden: boolean }[]) => void): Promise<View> {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;
  renderer.toneMapping = THREE.NeutralToneMapping;
  const scene = new THREE.Scene();
  scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.03).texture;
  scene.environmentIntensity = 0.55;
  const sun = new THREE.DirectionalLight(0xfff1dc, 2.3);
  sun.position.set(-1.6, 4.6, 3.4);
  sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  sun.shadow.radius = 4;
  sun.shadow.normalBias = 0.012;
  sun.shadow.bias = -0.0004;
  Object.assign(sun.shadow.camera, { left: -2.4, right: 2.4, top: 2.4, bottom: -2.4, near: 1, far: 12 });
  scene.add(sun);
  const floor = new THREE.Mesh(new THREE.CircleGeometry(30, 48).rotateX(-Math.PI / 2), new THREE.ShadowMaterial({ opacity: 0.34 }));
  floor.position.y = -1.5;
  floor.receiveShadow = true;
  scene.add(floor);

  const robot = assemble(await unpack(await fetch(robotUrl)));
  // Millimeter en z omhoog wordt 3 hoog en y omhoog.
  robot.root.rotation.x = -Math.PI / 2;
  robot.root.scale.setScalar(0.01);
  robot.root.position.y = -1.5;
  scene.add(robot.root);
  const joints: Live[] = robot.joints.map((joint) => ({ ...joint, shown: 0, placed: false, turn: new THREE.Quaternion(), goal: new THREE.Quaternion(), degrees: 0, home: joint.node.position.clone(), axis: new THREE.Vector3(...joint.as).normalize() }));

  const camera = new THREE.PerspectiveCamera(24, 1, 0.1, 60);
  const controls = new OrbitControls(camera, canvas);
  canvas.style.touchAction = "pan-y";
  controls.enableDamping = true;
  controls.enablePan = controls.enableZoom = false;
  controls.minPolarAngle = 0.6;
  controls.maxPolarAngle = 1.62;
  const START = { azimuth: 0.5, polar: 1.4 };
  camera.position.setFromSphericalCoords(8.6, START.polar, START.azimuth);
  controls.update();

  let pose: { goal: THREE.Quaternion; degrees: number }[] = [], told = 0;
  let spread = 0, spreadGoal = 0, dirty = 3, before = performance.now();
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

  function resize(): void {
    const { clientWidth: width, clientHeight: height } = canvas.parentElement!;
    renderer.setSize(width, height, false);
    camera.aspect = width / height;
    // Het vierkant in het midden toont altijd hetzelfde stuk, zodat de foto en het 3D-beeld op elkaar passen.
    const square = 24 * (Math.PI / 360);
    camera.fov = width >= height ? 24 : (Math.atan(Math.tan(square) / camera.aspect) * 360) / Math.PI;
    camera.updateProjectionMatrix();
    dirty = 3;
  }

  function show(joint: Live): void {
    joint.placed = true;
    joint.reveal(joint.shown);
  }

  const tell = (index: number) => {
    const j = joints[index]!;
    told = index;
    changed({ index, degrees: Math.min(j.degrees, j.graden + OVER), limit: j.graden, hinge: !j.kogel, over: j.degrees > j.graden + 0.5, placed: joints.filter((k) => k.placed).length });
  };

  function aim(index: number, degrees: number): void {
    const j = joints[index]!;
    j.degrees = degrees;
    // Een kogel buigt met de schuif naar voren of opzij, waar je het het beste ziet.
    const forward = j.deel === "head" ? new THREE.Vector3(0, -1, 0) : j.deel.endsWith("arm") ? new THREE.Vector3(Math.sign(j.midden[0]), 0, 0) : new THREE.Vector3(0, -1, 0);
    j.goal.copy(j.kogel ? new THREE.Quaternion().setFromAxisAngle(j.axis.clone().cross(forward).normalize(), (degrees * Math.PI) / 180) : hingeTurn(j, degrees));
    dirty = 3;
  }

  /** Terug tot de stop als je erover trok. */
  function settle(j: Live): void {
    if (j.degrees <= j.graden) return;
    j.degrees = j.graden;
    j.goal.copy(j.kogel ? ballTurn(j, j.goal, 0, HEAD_SPIN).turn : hingeTurn(j, j.graden));
    dirty = 3;
  }

  const ray = new THREE.Raycaster(), pointer = new THREE.Vector2();
  const toScreen = (world: THREE.Vector3) => {
    const v = world.clone().project(camera), box = canvas.getBoundingClientRect();
    return new THREE.Vector2(((v.x + 1) / 2) * box.width, ((1 - v.y) / 2) * box.height);
  };
  const aimRay = (x: number, y: number) => {
    const box = canvas.getBoundingClientRect();
    ray.setFromCamera(pointer.set((x / box.width) * 2 - 1, 1 - (y / box.height) * 2), camera);
  };
  const inCanvas = (e: PointerEvent) => {
    const box = canvas.getBoundingClientRect();
    return new THREE.Vector2(e.clientX - box.left, e.clientY - box.top);
  };
  function hitAt(x: number, y: number): { index: number; world: THREE.Vector3 } | undefined {
    aimRay(x, y);
    const hit = ray.intersectObjects(robot.meshes.filter((m) => m.visible), false)[0];
    const index = hit ? joints.findIndex((j) => j.deel === hit.object.name) : -1;
    return index < 0 ? undefined : { index, world: hit!.point };
  }
  /** Het lid zelf, of anders het gewricht erboven waar het nog aan vastzit: een onderarm zonder elleboog beweegt mee met de schouder. */
  function mover(index: number): number {
    for (let i = index; i >= 0; i = joints.findIndex((j) => j.deel === joints[i]!.ouder)) if (joints[i]!.placed) return i;
    return -1;
  }
  /** Welk gewricht hoort bij de plek die je aanraakt? `tapped` is het lid onder je vinger, `index` wat er dan beweegt. */
  function under(at: THREE.Vector2): { index: number; tapped: number; world: THREE.Vector3 } | undefined {
    const hit = hitAt(at.x, at.y);
    if (hit && mover(hit.index) >= 0) return { ...hit, tapped: hit.index, index: mover(hit.index) };
    // Net naast een hand of voet die al kan bewegen: dan bedoel je die. Behalve op het lid er vlak boven.
    for (let i = 0; i < 8; i++) {
      const near = hitAt(at.x + NEAR * Math.cos((i * Math.PI) / 4), at.y + NEAR * Math.sin((i * Math.PI) / 4));
      if (near && joints[near.index]!.placed && !(hit && joints[near.index]!.ouder === joints[hit.index]!.deel)) return { ...near, tapped: near.index };
    }
    return hit && { ...hit, tapped: hit.index };
  }

  let held: { index: number; tapped: number; id: number; grip: THREE.Vector3; shift: THREE.Vector2; from: THREE.Quaternion; start: THREE.Vector3; moved: boolean; at: THREE.Vector2; fresh: boolean } | undefined;

  function follow(at: THREE.Vector2): void {
    const j = joints[held!.index]!, wanted = at.clone().sub(held!.shift), above = j.node.parent!;
    above.updateWorldMatrix(true, false);
    if (!j.kogel) {
      let best = j.degrees, least = Infinity;
      for (let degrees = 0; degrees <= j.graden + OVER; degrees++) {
        const spot = held!.grip.clone().applyQuaternion(hingeTurn(j, degrees)).add(j.node.position).applyMatrix4(above.matrixWorld);
        const off = toScreen(spot).distanceTo(wanted) + Math.abs(degrees - j.degrees) * 0.05;
        if (off < least) [least, best] = [off, degrees];
      }
      aim(held!.index, best);
    } else {
      const direction = spotOnBall(j, wanted, held!.grip.length());
      const turn = new THREE.Quaternion().setFromUnitVectors(held!.start, direction).multiply(held!.from);
      const { turn: kept, degrees } = ballTurn(j, turn, OVER, j.deel === "head" ? HEAD_SPIN : 0);
      j.goal.copy(kept);
      j.degrees = degrees;
      if (j.deel.endsWith("thigh")) {
        const side = Math.sign(j.midden[0]), other = joints.find((k) => k !== j && k.deel.endsWith("thigh"))!;
        j.goal.copy(keepOut(kept, j, side, LEG_ROOM - inward(other.goal, other, -side)));
        j.degrees = Math.min(degrees, ballTurn(j, j.goal, OVER, 0).degrees);
      }
    }
    tell(held!.index);
    dirty = 3;
  }

  /** Waar raakt de vinger de bol rond een kogelgewricht? In de richting van het bovenliggende deel. */
  function spotOnBall(j: Live, at: THREE.Vector2, radius: number): THREE.Vector3 {
    aimRay(at.x, at.y);
    const above = j.node.parent!;
    const local = ray.ray.clone().applyMatrix4(above.matrixWorld.clone().invert());
    local.direction.normalize();
    const nearest = local.closestPointToPoint(j.node.position, new THREE.Vector3()), gap = nearest.distanceTo(j.node.position);
    if (gap < radius) {
      const half = Math.sqrt(radius * radius - gap * gap);
      const options = [-half, half].map((d) => nearest.clone().addScaledVector(local.direction, d).sub(j.node.position).normalize());
      const now = held ? held.grip.clone().applyQuaternion(j.goal).normalize() : options[0]!;
      return options[0]!.distanceTo(now) <= options[1]!.distanceTo(now) ? options[0]! : options[1]!;
    }
    return nearest.sub(j.node.position).normalize();
  }

  function grab(event: PointerEvent, index?: number): boolean {
    const at = inCanvas(event);
    if (spreadGoal) {
      // Uit elkaar kun je alleen rondkijken.
      if (index !== undefined) { show(joints[index]!); tell(index); }
      return false;
    }
    let hit: { index: number; tapped: number; world: THREE.Vector3 | undefined } | undefined;
    if (index === undefined) hit = under(at);
    else {
      // Een stip is klein, maar je mag er ruim omheen drukken. Zit daar al een los lid, dan gaat dat voor.
      const far = at.distanceTo(toScreen(joints[index]!.node.getWorldPosition(new THREE.Vector3()))) > 13, below = far ? hitAt(at.x, at.y) : undefined;
      hit = below && mover(below.index) >= 0 ? { ...below, tapped: below.index, index: mover(below.index) } : { index, tapped: index, world: undefined };
    }
    if (!hit) return false;
    const j = joints[hit.index]!;
    // Dicht bij het draaipunt heeft trekken geen zin. Pak dan het lid zelf, een stuk verderop.
    const grip = hit.world ? j.node.worldToLocal(hit.world.clone()) : j.axis.clone().multiplyScalar(45);
    if (grip.length() < 28) grip.copy(j.axis).multiplyScalar(45);
    const world = j.node.localToWorld(grip.clone());
    const fresh = !j.placed;
    if (fresh) show(j);
    j.goal.copy(j.turn);
    held = { index: hit.index, tapped: hit.tapped, id: event.pointerId, grip, shift: at.clone().sub(toScreen(world)), from: j.turn.clone(), start: grip.clone().applyQuaternion(j.turn).normalize(), moved: false, at, fresh };
    if (j.kogel) held.start = spotOnBall(j, at.clone().sub(held.shift), grip.length());
    try { canvas.setPointerCapture(event.pointerId); } catch { /* De vinger is al weg. */ }
    controls.enabled = false;
    canvas.style.cursor = "grabbing";
    tell(hit.index);
    dirty = 3;
    return true;
  }

  canvas.addEventListener("pointerdown", (e) => {
    if (held) return;
    // Met een vinger alleen opzij draaien: omhoog en omlaag vegen is scrollen.
    const polar = controls.getPolarAngle();
    [controls.minPolarAngle, controls.maxPolarAngle] = e.pointerType === "touch" ? [polar, polar] : [0.6, 1.62];
    if (grab(e)) e.stopImmediatePropagation();
  }, { capture: true });
  // Wie een lid vasthoudt, scrolt niet.
  canvas.addEventListener("touchstart", (e) => { if (held) e.preventDefault(); }, { passive: false });
  addEventListener("pointermove", (e) => {
    if (!held) {
      if (e.target === canvas && e.pointerType === "mouse" && e.buttons === 0) canvas.style.cursor = under(inCanvas(e)) ? "grab" : "";
      return;
    }
    if (e.pointerId !== held.id) return;
    const at = inCanvas(e);
    if (!held.moved && at.distanceTo(held.at) < 5) return;
    held.moved = true;
    follow(at);
  });
  const release = (e: PointerEvent) => {
    if (!held || e.pointerId !== held.id) return;
    const { index, tapped, moved, fresh } = held;
    held = undefined;
    controls.enabled = true;
    canvas.style.cursor = "";
    if (moved) settle(joints[index]!);
    else if (fresh) wiggle(index);
    else if (!joints[tapped]!.placed) {
      // Getikt op een lid dat nog geen eigen gewricht had.
      show(joints[tapped]!);
      wiggle(tapped);
      return;
    }
    tell(index);
  };
  addEventListener("pointerup", release);
  addEventListener("pointercancel", release);

  /** Tikken zonder slepen: laat zien dat het beweegt. */
  function wiggle(index: number): void {
    if (spreadGoal) return;
    aim(index, joints[index]!.graden * (joints[index]!.kogel ? 0.9 : 0.45));
    tell(index);
  }

  const tint = new THREE.Vector3();
  function step(dt: number): boolean {
    let busy = false;
    const ease = calm ? 1 : 1 - Math.exp(-dt * 14);
    for (const j of joints) {
      const goal = j.placed ? 1 : 0;
      if (j.shown !== goal) {
        j.shown = calm ? goal : THREE.MathUtils.clamp(j.shown + Math.sign(goal - j.shown) * dt * 2.4, 0, 1);
        j.reveal(j.shown);
        busy = true;
      }
      if (j.turn.angleTo(j.goal) > 1e-4) {
        j.turn.slerp(j.goal, ease);
        busy = true;
      } else j.turn.copy(j.goal);
      j.node.quaternion.copy(j.turn);
      j.warn(THREE.MathUtils.smoothstep(j.degrees, j.graden + 0.5, j.graden + 5));
      j.node.position.copy(j.home).addScaledVector(tint.copy(j.axis), spread * j.shown * (j.kogel ? 26 : 20));
    }
    if (Math.abs(spread - spreadGoal) > 1e-3) {
      spread += (spreadGoal - spread) * (calm ? 1 : 1 - Math.exp(-dt * 7));
      busy = true;
    } else spread = spreadGoal;
    // Uit elkaar zakken de benen lager dan de vloer. Schuif de robot dan mee omhoog.
    robot.root.position.y = -1.5 + spread * 0.3;
    robot.root.scale.setScalar(0.01 * (1 - spread * 0.2));
    return controls.update() || busy;
  }

  function dots(): void {
    robot.root.updateWorldMatrix(true, true);
    moved(joints.map((j) => ({ ...plain(toScreen(j.node.getWorldPosition(new THREE.Vector3()))), hidden: j.placed })));
  }
  const plain = ({ x, y }: THREE.Vector2) => ({ x, y });

  function draw(): void {
    renderer.render(scene, camera);
    dots();
  }

  new ResizeObserver(resize).observe(canvas.parentElement!);
  resize();
  let visible = true;
  new IntersectionObserver(([entry]) => { visible = entry!.isIntersecting; }).observe(canvas);
  renderer.setAnimationLoop((time) => {
    const dt = Math.min(Math.max((time - before) / 1000, 0), 0.05);
    before = time;
    if (!visible) return;
    if (step(dt)) dirty = 3;
    if (dirty-- > 0) draw();
  });
  draw();

  return {
    grab, draw,
    place: (index, moveIt) => {
      show(joints[index]!);
      if (moveIt) wiggle(index);
      tell(index);
      dirty = 3;
    },
    placeAll: () => {
      joints.forEach((j, i) => setTimeout(() => { show(j); tell(i); dirty = 3; }, calm ? 0 : i * 90));
    },
    apart: (on) => {
      if (on === Boolean(spreadGoal)) return;
      spreadGoal = on ? 1 : 0;
      // Recht uit elkaar ziet er rustig uit. Bij het terugzetten krijg je je eigen houding weer.
      if (on) pose = joints.map((j) => ({ goal: j.goal.clone(), degrees: j.degrees }));
      joints.forEach((j, i) => { if (on) aim(i, 0); else { j.goal.copy(pose[i]!.goal); j.degrees = pose[i]!.degrees; } });
      if (!on) tell(told);
      dirty = 3;
    },
    bend: (index, degrees) => { show(joints[index]!); aim(index, degrees); tell(index); },
    reset: () => {
      spreadGoal = 0;
      joints.forEach((j, i) => { j.placed = false; aim(i, 0); });
      camera.position.setFromSphericalCoords(8.6, START.polar, START.azimuth);
      controls.update();
      dirty = 3;
    },
    screen: (index, along = 0) => {
      const j = joints[index]!, box = canvas.getBoundingClientRect();
      robot.root.updateWorldMatrix(true, true);
      const p = toScreen(j.node.localToWorld(j.axis.clone().multiplyScalar(along)));
      return { x: p.x + box.left, y: p.y + box.top };
    },
  };
}
