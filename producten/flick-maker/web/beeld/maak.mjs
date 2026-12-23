// Maakt alle plaatjes opnieuw: `node beeld/maak.mjs`. Nodig: playwright en ffmpeg op deze computer.
// Zwaarden, of het speelgoed met `node beeld/maak.mjs toys`.
// 1. de grepen op de keuzeknoppen en het zwaard dat er al staat voor het 3D-beeld klaar is (src/flavor)
// 2. het eerste scherm op telefoon en computer, en het uitschieten als GIF (beeld), uit het gebouwde programma
// 3. alleen met `node beeld/maak.mjs toys staand`: de roos die uitschiet, staand 1080 x 1920, als GIF en MP4
import { execFileSync } from "node:child_process";
import { mkdirSync, mkdtempSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { pathToFileURL } from "node:url";
import { build, createServer } from "vite";

const { chromium } = createRequire(import.meta.url)("playwright");
const root = join(import.meta.dirname, ".."), mode = process.argv.includes("toys") ? "toys" : "swords", only = process.argv.find((word) => ["knoppen", "scherm", "staand"].includes(word));
const home = join(root, "src/flavor", mode), end = mode === "toys" ? "-toys" : "", temp = mkdtempSync(join(tmpdir(), "flick-"));
const browser = await chromium.launch({ args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"] });

if (only !== "scherm" && only !== "staand") {
  mkdirSync(join(home, "pictures"), { recursive: true });
  const server = await createServer({ root, mode, server: { port: 5199, hmr: false, watch: null }, logLevel: "error" });
  await server.listen();
  const page = await browser.newPage({ deviceScaleFactor: 4, viewport: { width: 900, height: 700 }, reducedMotion: "reduce" });
  await page.goto("http://localhost:5199/beeld/leeg.html");
  const draw = async (what, width, height, to) => {
    await page.evaluate(async ({ what, width, height }) => {
      const { makeView } = await import("/src/ui/make.ts");
      const { Viewer } = await import("/src/ui/viewer.ts");
      document.body.innerHTML = `<div id="foto" style="width:${width}px;height:${height}px"></div>`;
      const { view } = makeView({ shape: "blade", text: "", size: "medium", fit: "normal", hand: "kind", ...what });
      if (what.text === undefined) {
        view.parts = view.parts.filter(({ name }) => name === (what.grip === "smooth" ? "Handle" : "Grip"));
        // Liggend past een greep het best op de knop.
        for (const pose of view.poses) for (const key in pose) pose[key] = turned(pose[key]);
      }
      const viewer = new Viewer(document.querySelector("#foto"), { top: 2, bottom: 2, side: 2 });
      viewer.setView(view);
      await new Promise((done) => setTimeout(done, 300));

      function turned(m) {
        const angle = 1.25, c = Math.cos(angle), s = Math.sin(angle);
        return [0, 1, 2, 3].map((k) => c * m[k] + s * m[8 + k]).concat(m.slice(4, 8), [0, 1, 2, 3].map((k) => -s * m[k] + c * m[8 + k]));
      }
    }, { what, width, height });
    const shot = await page.locator("#foto").screenshot({ omitBackground: true });
    // De lege rand eraf, dan is het zwaard zo groot als het kan.
    const picture = await page.evaluate(async ({ shot, width, height }) => {
      const image = await createImageBitmap(await (await fetch(`data:image/png;base64,${shot}`)).blob());
      const all = new OffscreenCanvas(image.width, image.height).getContext("2d");
      all.drawImage(image, 0, 0);
      const { data } = all.getImageData(0, 0, image.width, image.height);
      let left = image.width, top = image.height, right = 0, bottom = 0;
      for (let y = 0; y < image.height; y++) for (let x = 0; x < image.width; x++) {
        if (data[(y * image.width + x) * 4 + 3] < 8) continue;
        left = Math.min(left, x); right = Math.max(right, x + 1); top = Math.min(top, y); bottom = Math.max(bottom, y + 1);
      }
      const canvas = document.createElement("canvas");
      const scale = Math.min(2 * width / (right - left), 2 * height / (bottom - top));
      canvas.width = Math.round((right - left) * scale);
      canvas.height = Math.round((bottom - top) * scale);
      canvas.getContext("2d").drawImage(image, left, top, right - left, bottom - top, 0, 0, canvas.width, canvas.height);
      return canvas.toDataURL("image/webp", 0.85).split(",")[1];
    }, { shot: shot.toString("base64"), width, height });
    writeFileSync(to, Buffer.from(picture, "base64"));
  };
  const { grips, shapes, first } = await page.evaluate(async (path) => {
    const { flavor, grips, shapes } = await import(path);
    return { first: flavor.first, grips: grips.map(({ id }) => id), shapes: shapes.map(({ id }) => id) };
  }, `/src/flavor/${mode}/index.ts`);
  const picture = (id) => join(home, "pictures", `${id}.webp`);
  if (mode === "toys") for (const shape of shapes) await draw({ shape, grip: grips[0], text: "" }, 120, 100, picture(shape));
  else for (const grip of grips) await draw({ grip }, 120, 64, picture(grip));
  await draw({ ...first, text: "EMMA" }, 150, 420, join(home, "poster.webp"));
  await page.close();
  await server.close();
}

if (only !== "knoppen" && only !== "staand") {
  await build({ root, mode: mode === "toys" ? "toys" : "production", logLevel: "error" });
  const address = pathToFileURL(join(root, mode === "toys" ? "dist-toys/index.html" : "dist/index.html")).href;
  for (const [name, viewport] of [["telefoon", { width: 375, height: 812 }], ["computer", { width: 1440, height: 900 }]]) {
    const page = await browser.newPage({ viewport, deviceScaleFactor: 2, reducedMotion: "reduce" });
    await page.goto(address);
    await page.locator(".quiet").waitFor({ timeout: 30_000 });
    await page.waitForTimeout(500);
    await page.screenshot({ path: join(root, "beeld", `eerste-scherm-${name}${end}.png`) });
    await page.close();
  }

  // De klok staat stil en gaat steeds één beeldje verder, zodat de GIF niet hapert.
  const page = await browser.newPage({ viewport: { width: 375, height: 812 }, deviceScaleFactor: 1.5 });
  await page.addInitScript(() => {
    let time = 0, queue = new Map(), next = 1;
    const real = window.requestAnimationFrame.bind(window);
    window.requestAnimationFrame = (work) => (queue.set(next, work), next++);
    window.cancelAnimationFrame = (id) => queue.delete(id);
    window.step = (ms) => new Promise((done) => {
      time += ms;
      const now = [...queue.values()];
      queue = new Map();
      for (const work of now) work(time);
      real(() => real(done));
    });
  });
  await page.goto(address);
  await page.evaluate(() => window.step(40)); // hierna start het 3D-beeld
  await page.locator(".stage.ready").waitFor({ timeout: 30_000 });
  await page.waitForTimeout(1500);
  const frames = [];
  const film = async (count, ms = 40) => {
    for (let i = 0; i < count; i++) {
      await page.evaluate((t) => window.step(t), ms);
      const path = join(temp, `beeld-${String(frames.length).padStart(3, "0")}.png`);
      await page.locator(".stage").screenshot({ path });
      frames.push(path);
    }
  };
  // Het eerste zwiepje is al begonnen. Dicht, even stil, dan uitschieten.
  for (let i = 0; i < 40; i++) await page.evaluate(() => window.step(40));
  await page.locator(".quiet").click();
  for (let i = 0; i < 20; i++) await page.evaluate(() => window.step(40));
  await film(14);
  await page.locator(".flick").click();
  await film(62);
  execFileSync("ffmpeg", ["-v", "error", "-y", "-framerate", "25", "-i", join(temp, "beeld-%03d.png"),
    "-vf", "split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4", join(root, "beeld", `uitschieten${end}.gif`)]);
}
if (only === "staand") {
  const server = await createServer({ root, mode, server: { port: 5199, hmr: false, watch: null }, logLevel: "error" });
  await server.listen();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  // Ook hier gaat de klok per beeldje.
  await page.addInitScript(() => {
    let time = 0, queue = new Map(), next = 1;
    window.requestAnimationFrame = (work) => (queue.set(next, work), next++);
    window.cancelAnimationFrame = (id) => queue.delete(id);
    window.step = (ms) => {
      time += ms;
      const now = [...queue.values()];
      queue = new Map();
      for (const work of now) work(time);
    };
  });
  await page.goto("http://localhost:5199/beeld/leeg.html");
  await page.evaluate(async (path) => {
    const [{ files, flavor }, { Viewer }] = await Promise.all([import(path), import("/src/ui/viewer.ts")]);
    document.body.innerHTML = `<div id="foto" style="width:1080px;height:1920px;background:radial-gradient(#fff,#dfe7ff)"></div>`;
    const { view } = files({ ...flavor.first, text: "EMMA", size: "medium", fit: "normal" });
    window.viewer = new Viewer(document.querySelector("#foto"), { top: 170, bottom: 170, side: 90 });
    window.viewer.setView(view);
  }, `/src/flavor/${mode}/index.ts`);
  await page.waitForTimeout(500);
  let count = 0;
  const film = async (frames) => {
    for (let i = 0; i < frames; i++) {
      await page.evaluate(() => { window.step(40); window.step(0); });
      await page.screenshot({ path: join(temp, `staand-${String(count++).padStart(3, "0")}.jpg`), type: "jpeg", quality: 95 });
    }
  };
  await film(2);
  await page.evaluate(() => void window.viewer.play());
  await film(50);
  await page.evaluate(() => void window.viewer.close());
  await film(30);
  await server.close();
  // Dicht en open blijven even staan, zodat je de naam kunt lezen.
  const input = ["-v", "error", "-y", "-framerate", "25", "-i", join(temp, "staand-%03d.jpg")];
  const hold = "loop=30:1:0,setpts=N/25/TB,loop=30:1:81,setpts=N/25/TB";
  const to = (kind) => join(root, "beeld", `staand${end}.${kind}`);
  execFileSync("ffmpeg", [...input, "-vf", `${hold},split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle`, to("gif")]);
  execFileSync("ffmpeg", [...input, "-vf", hold, "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart", to("mp4")]);
}
await browser.close();
