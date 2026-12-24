import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { readParts, triangles, type Part } from "./model";
import { FileProblem, openFile } from "./open";
import { SAMPLES } from "./samples";
import { Zipper, type Inside } from "./zipper";

/** Zet hier de winkelpagina neer zodra de add-on te koop is, met een eigen utm_source. Leeg betekent: nog niet te koop. */
const SHOP_URL: string = "";
const MAX_INPUT = 1_500_000;

const page = (samples: string) => `
<section class="stage">
  <canvas aria-label="3D model with a zipper. Drag the zipper to open it."></canvas>
  <header><h1>Unzip your model.</h1><p class="hint">Grab the zipper and pull. This is <strong>Zipper Anything</strong>, our Blender add-on.</p></header>
  <p class="message" role="status" hidden></p>
  <div class="panel">
    <label class="pull"><span class="hidden">Zipper</span><input type="range" min="0" max="1000" value="0" aria-label="Zipper, closed to open"></label>
    <div class="row models" role="group" aria-label="Model">${samples}<button class="own" type="button">Your model</button></div>
    <div class="row">
      <button type="button" class="turn">Move zipper</button><button type="button" class="tip" hidden>Tip over</button>
      <button type="button" class="play">Play</button>
      <span class="inside" role="group" aria-label="Filling">Filling
        <button type="button" data-inside="candy" style="--c:conic-gradient(#e8413c 0 25%,#f6b52e 0 50%,#3aa6c9 0 75%,#4fb477 0)" aria-label="Candy"></button>
        <button type="button" data-inside="gold" style="--c:linear-gradient(135deg,#fbe3a6,#b27a21)" aria-label="Gold"></button>
        <button type="button" data-inside="chrome" style="--c:linear-gradient(135deg,#fff,#7f8a90)" aria-label="Chrome"></button>
      </span>
    </div>
    ${SHOP_URL ? `<a class="buy near" href="${SHOP_URL}">Get Zipper Anything for Blender</a>` : ""}
    <input type="file" accept=".glb,.stl,.obj,.fbx,.ply" hidden>
  </div>
</section>
<section class="about">
  <div>
    <h2>Do this in Blender, on your own scene</h2>
    <p>Zipper Anything is a Blender add-on. Pick a model and it gets a real zipper: teeth, tape, slider and lining, animated and ready to render.</p>
    ${SHOP_URL ? `<a class="buy" href="${SHOP_URL}">Get Zipper Anything</a>` : `<p class="soon">The add-on is coming soon.</p>`}
  </div>
  <div>
    <h3>About this page</h3>
    <p>This is a live preview made for the browser, not Blender itself. Your file stays on your device: nothing is uploaded.</p>
    <p>It reads GLB, STL, OBJ, FBX and PLY. Closed, rounded shapes open best. Zipper in an odd place? Press "Move zipper". Model lying down? Press "Tip over". Flat or very thin models don't work well.</p>
  </div>
</section>`;

export function start(root: HTMLElement): void {
  root.innerHTML = page(SAMPLES.map((s, i) => `<button type="button" data-sample="${i}">${s.name}</button>`).join(""));
  const $ = <T extends HTMLElement>(query: string) => root.querySelector<T>(query)!;
  const stage = $(".stage"), canvas = $<HTMLCanvasElement>("canvas"), range = $<HTMLInputElement>("input[type=range]");
  const message = $(".message"), hint = $(".hint"), picker = $<HTMLInputElement>("input[type=file]"), play = $<HTMLButtonElement>(".play");

  let renderer: THREE.WebGLRenderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
  } catch {
    say("This browser can't show 3D. Try Chrome, Edge, Firefox or Safari with hardware acceleration switched on.");
    return;
  }
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;
  renderer.toneMapping = THREE.NeutralToneMapping;
  const scene = new THREE.Scene();
  const light = new THREE.PMREMGenerator(renderer);
  scene.environment = light.fromScene(new RoomEnvironment(), 0.03).texture;
  scene.environmentIntensity = 0.62;
  const sun = new THREE.DirectionalLight(0xfff4e4, 2.1);
  sun.position.set(-2.2, 3.4, 3.2);
  sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  sun.shadow.radius = 5;
  sun.shadow.normalBias = 0.02;
  sun.shadow.bias = -0.0005;
  Object.assign(sun.shadow.camera, { left: -2.2, right: 2.2, top: 2.2, bottom: -2.2, near: 1, far: 10 });
  scene.add(sun);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(40, 40).rotateX(-Math.PI / 2), new THREE.ShadowMaterial({ opacity: 0.2 }));
  floor.receiveShadow = true;
  scene.add(floor);
  const camera = new THREE.PerspectiveCamera(28, 1, 0.1, 60);
  const controls = new OrbitControls(camera, canvas);
  // Omhoog en omlaag vegen blijft gewoon scrollen, ook als je op het model begint.
  canvas.style.touchAction = "pan-y";
  controls.enableDamping = true;
  controls.enablePan = false;
  controls.enableZoom = false;
  controls.minPolarAngle = 0.5;
  controls.maxPolarAngle = 1.75;

  let parts: Part[] = [], zipper: Zipper | undefined, upIsZ = false, turns = 0, inside: Inside = "candy", views = [0, 1, 2, 3, 4, 5, 6, 7];
  let builds = 0, target = 0, auto = false, direction = 1, touched = false, swing = 0, swingSpeed = 0, busy = 0;

  function say(text: string): void {
    message.textContent = text;
    message.hidden = !text;
  }

  /** Terug naar het vooraanzicht, anders begint een nieuw model met de achterkant naar je toe. */
  function face(): void {
    touched = false;
    camera.position.setFromSphericalCoords(Math.max(camera.position.length(), 1), 1.32, 0);
    controls.update();
  }

  function frame(): void {
    const { width, height } = stage.getBoundingClientRect();
    renderer.setSize(width, height, false);
    camera.aspect = width / height;
    // Op een smal scherm verder weg, en het model boven het bedieningspaneel.
    const size = zipper ? zipper.size : new THREE.Vector3(2, 2, 2);
    // Op een liggende telefoon staat het paneel rechts naast het model in plaats van eronder.
    const beside = height < 520 && width > height, panel = $(".panel");
    const free = { top: width > 760 ? 0.12 : 0.2, bottom: beside ? 0.06 : panel.offsetHeight / height + 0.03, right: beside ? panel.offsetWidth / width : 0 };
    const share = 1 - free.top - free.bottom;
    const tan = Math.tan((camera.fov * Math.PI) / 360);
    const across = Math.max(Math.hypot(size.x, size.z) * 0.85, 1) * 1.15;
    const distance = Math.max((size.y * 1.12) / (2 * tan * share), across / (2 * tan * camera.aspect * (1 - free.right))) + size.z / 2;
    const heading = controls.getAzimuthalAngle(), tilt = touched ? controls.getPolarAngle() : 1.32;
    camera.position.setFromSphericalCoords(distance, tilt, heading);
    controls.target.set(0, 0, 0);
    camera.setViewOffset(width, height, (free.right / 2) * width, ((free.bottom - free.top) / 2) * height, width, height);
    controls.update();
  }

  function build(value: number): void {
    const old = zipper;
    zipper = new Zipper(parts, upIsZ, turns, inside);
    builds++;
    if (old) {
      scene.remove(old.group);
      old.dispose();
    }
    scene.add(zipper.group);
    floor.position.y = -zipper.size.y / 2 - 0.002;
    zipper.set(value);
    say(zipper.works ? "" : "No front to put a zipper on from this side. Press \"Move zipper\".");
    frame();
  }

  function mark(): void {
    root.querySelectorAll<HTMLElement>("[data-inside]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.inside === inside)));
  }

  async function show(load: () => Promise<{ root: THREE.Object3D; upIsZ: boolean }>, first: { turns: number[]; wall: string; inside?: Inside; button: HTMLElement }): Promise<void> {
    const mine = ++busy;
    say("Opening…");
    const before = { parts, upIsZ, turns, inside };
    try {
      const { root: loaded, upIsZ: z } = await load();
      if (mine !== busy) return;
      const found = readParts(loaded);
      const count = triangles(found);
      if (count === 0) throw new FileProblem("There is no 3D shape in this file.");
      if (count > MAX_INPUT) throw new FileProblem(`This model has ${(count / 1e6).toFixed(1)} million triangles. Up to 1.5 million works here.`);
      // Even tekenen, zodat "Opening…" zichtbaar is voordat het rekenen begint.
      await new Promise((done) => setTimeout(done, 30));
      if (mine !== busy) return;
      [parts, upIsZ, turns, inside] = [found, z, first.turns[0]!, first.inside ?? inside];
      views = first.turns;
      $(".tip").hidden = first.button !== $(".own");
      face();
      build(0);
    } catch (problem) {
      if (mine !== busy) return;
      ({ parts, upIsZ, turns, inside } = before);
      say(problem instanceof FileProblem ? problem.message : "This model couldn't be opened. Try exporting it again as GLB.");
      if (!(problem instanceof FileProblem)) console.error(problem);
      return;
    }
    stage.style.setProperty("--wall", first.wall);
    scene.background = new THREE.Color(first.wall);
    root.querySelectorAll(".models button").forEach((b) => b.setAttribute("aria-pressed", String(b === first.button)));
    mark();
    target = zipper!.value;
    run(true);
  }

  function run(on: boolean): void {
    if (zipper?.works) say("");
    auto = on;
    direction = target > 0.95 ? -1 : 1;
    play.textContent = on ? "Pause" : "Play";
  }

  const sample = (i: number) => {
    const s = SAMPLES[i]!;
    return show(async () => ({ root: await s.load(), upIsZ: false }), { ...s, button: $(`[data-sample="${i}"]`) });
  };
  const own = (file: File | undefined) => file && show(() => openFile(file), { turns: [0, 1, 2, 3, 4, 5, 6, 7], wall: "#9aa7ad", button: $(".own") });

  root.querySelectorAll<HTMLElement>("[data-sample]").forEach((b) => b.addEventListener("click", () => void sample(Number(b.dataset.sample))));
  root.querySelectorAll<HTMLElement>("[data-inside]").forEach((b) => b.addEventListener("click", () => {
    inside = b.dataset.inside as Inside;
    zipper?.setInside(inside);
    mark();
  }));
  $(".own").addEventListener("click", () => picker.click());
  picker.addEventListener("change", () => {
    void own(picker.files?.[0]);
    picker.value = "";
  });
  stage.addEventListener("dragover", (e) => e.preventDefault());
  stage.addEventListener("drop", (e) => {
    e.preventDefault();
    void own(e.dataTransfer?.files[0]);
  });
  /** Zware modellen kosten even. Zeg dat eerst, dan pas rekenen. */
  const again = (change: () => void) => {
    if (!parts.length) return;
    change();
    say("Moving the zipper…");
    const mine = ++busy;
    setTimeout(() => { if (mine !== busy) return; face(); build(Math.max(zipper?.value ?? 0, 0.001)); }, 30);
  };
  $(".turn").addEventListener("click", () => again(() => { turns = views[(views.indexOf(turns) + 1) % views.length]!; }));
  $(".tip").addEventListener("click", () => again(() => { upIsZ = !upIsZ; }));
  play.addEventListener("click", () => run(!auto));
  range.addEventListener("input", () => {
    run(false);
    target = Number(range.value) / 1000;
  });

  // De schuiver zelf vastpakken.
  const ray = new THREE.Raycaster(), mouse = new THREE.Vector2();
  let held: { y: number; from: number; pixels: number } | undefined;
  const place = (e: PointerEvent) => {
    const box = canvas.getBoundingClientRect();
    return { x: e.clientX - box.left, y: e.clientY - box.top, width: box.width, height: box.height };
  };
  const onScreen = (p: THREE.Vector3) => {
    const v = p.clone().project(camera), box = canvas.getBoundingClientRect();
    return { x: ((v.x + 1) / 2) * box.width, y: ((1 - v.y) / 2) * box.height };
  };
  const near = (e: PointerEvent): boolean => {
    if (!zipper?.works) return false;
    const at = place(e), s = onScreen(zipper.slider.position), tab = onScreen(zipper.slider.localToWorld(new THREE.Vector3(0, -0.12, 0.08)));
    const reach = e.pointerType === "touch" ? 32 : 26;
    if (Math.min(Math.hypot(at.x - s.x, at.y - s.y), Math.hypot(at.x - tab.x, at.y - tab.y)) > reach) return false;
    // Achter het model? Dan niet.
    ray.setFromCamera(mouse.set((at.x / at.width) * 2 - 1, 1 - (at.y / at.height) * 2), camera);
    return ray.ray.direction.z < 0;
  };
  // Een foutmelding heeft zijn werk gedaan zodra iemand verdergaat. "Opening…" blijft staan.
  root.addEventListener("pointerdown", () => { if (zipper?.works && !message.textContent!.endsWith("…")) say(""); }, { capture: true });
  canvas.addEventListener("pointerdown", (e) => {
    // Met een vinger alleen opzij draaien: omhoog en omlaag is scrollen.
    const tilt = controls.getPolarAngle(), touch = e.pointerType === "touch";
    [controls.minPolarAngle, controls.maxPolarAngle] = touch ? [tilt, tilt] : [0.5, 1.75];
    if (!near(e)) return;
    e.stopImmediatePropagation();
    canvas.setPointerCapture(e.pointerId);
    run(false);
    const first = onScreen(new THREE.Vector3(...zipper!.seam.points[0]!.at)), last = onScreen(new THREE.Vector3(...zipper!.seam.points.at(-1)!.at));
    held = { y: e.clientY, from: zipper!.value, pixels: Math.max(last.y - first.y, 80) };
    target = zipper!.value;
    controls.enabled = false;
  }, { capture: true });
  // Wie de schuiver vastheeft, scrolt niet.
  canvas.addEventListener("touchstart", (e) => { if (held) e.preventDefault(); }, { passive: false });
  canvas.addEventListener("pointermove", (e) => {
    canvas.style.cursor = held ? "grabbing" : near(e) ? "grab" : "";
    if (held) target = Math.min(Math.max(held.from + (e.clientY - held.y) / held.pixels, 0), 1);
  });
  for (const name of ["pointerup", "pointercancel"] as const) canvas.addEventListener(name, () => {
    if (held) hint.classList.add("done");
    held = undefined;
    controls.enabled = true;
  });
  controls.addEventListener("start", () => { touched = true; });

  new ResizeObserver(frame).observe(stage);
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let before = performance.now(), drawn = "", fresh = 3;
  function step(dt: number): void {
    if (!zipper) return;
    if (auto) {
      target += direction * dt * 0.42;
      if (target >= 1.25) direction = -1;
      if (target <= -0.12 && direction < 0) direction = 1;
      if (calm && target >= 0.7) run(false);
    }
    const goal = Math.min(Math.max(target, 0), 1), now = zipper.value;
    const next = Math.abs(goal - now) < 0.0004 ? goal : now + (goal - now) * Math.min(1, dt * 14);
    if (next !== now) zipper.set(next);
    if (!(document.activeElement === range && !auto)) range.value = String(Math.round(next * 1000));
    // Het lipje zwaait mee met de beweging.
    swingSpeed += (-(next - now) * 90 - swing * 60 - swingSpeed * 7) * dt;
    swing += swingSpeed * dt;
    zipper.pull.rotation.x = THREE.MathUtils.clamp(-0.12 + swing, -0.9, 0.05);
    controls.update();
  }
  renderer.setAnimationLoop((time) => {
    const dt = Math.min((time - before) / 1000, 0.05);
    before = time;
    step(Math.max(dt, 0));
    // Alleen tekenen als er iets beweegt. Dat spaart de accu van een telefoon.
    const now = [zipper?.value, zipper?.pull.rotation.x.toFixed(3), inside, ...camera.position.toArray().map((v) => v.toFixed(4)), stage.clientWidth, stage.clientHeight, builds].join();
    if (now !== drawn || fresh > 0) renderer.render(scene, camera);
    fresh = now !== drawn ? 3 : fresh - 1;
    drawn = now;
  });
  // Voor tests en films: zelf de klok zetten.
  Object.assign(window, { unzip: { sample, pause: () => { renderer.setAnimationLoop(null); run(false); }, draw: (value: number, azimuth = 0, polar = 1.32) => {
    zipper!.set(value);
    target = value;
    range.value = String(Math.round(value * 1000));
    zipper!.pull.rotation.x = -0.12;
    camera.position.setFromSphericalCoords(camera.position.length(), polar, azimuth);
    controls.update();
    renderer.render(scene, camera);
  }, where: () => { const p = onScreen(zipper!.slider.localToWorld(new THREE.Vector3(0, -0.1, 0.08))), box = canvas.getBoundingClientRect(); return { x: p.x + box.left, y: p.y + box.top }; }, state: () => ({ works: zipper?.works, value: zipper?.value, message: message.textContent, triangles: renderer.info.render.triangles, points: zipper?.seam.points.length }) } });

  void sample(0);
}
