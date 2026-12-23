// Maakt de plaatjes en de GIF opnieuw, met de echte pagina: node modellen/haal.mjs && node beeld/maak.mjs
// Een deel: node beeld/maak.mjs 3 gif. Een andere combinatie, naar /tmp: node beeld/maak.mjs Seed-san+Victoria_Rubin
// Nodig buiten package.json: playwright met Chromium, en ffmpeg voor de GIF.
import { execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { tmpdir } from "node:os";
import { createServer } from "vite";

const { chromium } = createRequire(import.meta.url)("playwright");
const here = new URL("./", import.meta.url).pathname;
const models = `${here}../modellen/bestanden/`;
/** Lijf en outfit. Welke waarom gekozen is, staat in LEESMIJ.md. */
const COMBINATIONS = JSON.parse(readFileSync(`${here}combinaties.json`, "utf8"));
const POSES = ["Stand", "Sit", "Arms up"];
const CREDIT = "Seed-san model by VirtualCast, Inc.";
const PANEL = { width: 340 }, STAGE = { width: 520, height: 620 };

const wanted = process.argv.slice(2);
const server = await createServer({ root: `${here}..`, logLevel: "error", server: { port: 0, hmr: false } });
await server.listen();
const browser = await chromium.launch({ args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"] });
try {
  const loose = wanted.filter((w) => w.includes("+")).map((w) => ({ file: `/tmp/${w}.jpg`, pair: w.split("+") }));
  const fixed = COMBINATIONS.map((pair, i) => ({ file: `${here}${i + 1}-${pair.join("-met-")}.jpg`, pair })).filter(
    (_, i) => wanted.length === 0 || wanted.includes(String(i + 1)),
  );
  for (const { file, pair } of [...fixed, ...loose]) {
    await strip(file, ...pair);
    console.log(file);
  }
  if (wanted.length === 0 || wanted.includes("gif")) await gif(...COMBINATIONS[1]);
} finally {
  await browser.close();
  await server.close();
}

async function open(avatar, outfit, viewport) {
  const page = await browser.newPage({ viewport });
  page.on("pageerror", (error) => console.error(error.message));
  await page.goto(server.resolvedUrls.local[0]);
  await page.getByLabel("Your avatar").setInputFiles(`${models}${avatar}.vrm`);
  await page.getByLabel("The outfit").setInputFiles(`${models}${outfit}.vrm`);
  await page.locator("button:enabled", { hasText: "Put it on" }).waitFor();
  await still(page);
  return page;
}

/** Wacht tot het beeld niet meer verandert: plaatjes op de stof komen later binnen. */
async function still(page) {
  for (let last, same = 0; same < 2; ) {
    await page.waitForTimeout(120);
    const now = (await page.locator(".stage").screenshot()).toString("base64");
    same = now === last ? same + 1 : 0;
    last = now;
  }
}

async function dress(page) {
  await page.getByRole("button", { name: "Put it on" }).click();
  await page.locator(".poses").waitFor({ timeout: 60_000 });
}

/** Schuin van voren: recht van voren zie je niet dat een rok opstaat bij het zitten. */
async function turn(page) {
  const { x, y, width, height } = await page.locator(".stage").boundingBox();
  await page.mouse.move(x + width / 2, y + height / 2);
  await page.mouse.down();
  await page.mouse.move(x + width / 2 - height * 0.1, y + height / 2, { steps: 4 });
  await page.mouse.up();
  // Iets verder weg, anders vallen opgestoken handen buiten beeld.
  await page.mouse.wheel(0, 200);
}

async function strip(file, avatar, outfit) {
  const page = await open(avatar, outfit, { width: STAGE.width + PANEL.width, height: STAGE.height });
  const shot = async () => (await page.locator(".stage").screenshot()).toString("base64");
  const shots = [["Before", await shot()]];
  await dress(page);
  await turn(page);
  for (const pose of POSES) {
    await page.locator(".poses label", { hasText: pose }).click();
    await still(page);
    shots.push([`After: ${pose.toLowerCase()}`, await shot()]);
  }
  const credit = [avatar, outfit].includes("Seed-san") ? CREDIT : "";
  const image = await page.evaluate(async ({ shots, title, credit, size }) => {
    const head = 68, foot = credit ? 32 : 0;
    const canvas = Object.assign(document.createElement("canvas"), { width: size.width * shots.length, height: size.height + head + foot });
    const pen = canvas.getContext("2d");
    pen.fillStyle = "white";
    pen.fillRect(0, 0, canvas.width, canvas.height);
    pen.fillStyle = "#221b33";
    pen.font = "600 20px system-ui, sans-serif";
    pen.fillText(title, 12, 28);
    pen.font = "17px system-ui, sans-serif";
    for (const [i, [label, data]] of shots.entries()) {
      const picture = new Image();
      picture.src = `data:image/png;base64,${data}`;
      await picture.decode();
      pen.drawImage(picture, i * size.width, head);
      pen.fillText(label, i * size.width + 12, 56);
    }
    if (credit) pen.fillText(credit, 12, canvas.height - 10);
    return canvas.toDataURL("image/jpeg", 0.8).split(",")[1];
  }, { shots, title: `${avatar} in the clothes of ${outfit}`, credit, size: STAGE });
  writeFileSync(file, Buffer.from(image, "base64"));
  await page.close();
}

/** De tijd in de GIF is ingekort: wachten op het rekenen duurt echt langer. */
async function gif(avatar, outfit) {
  const page = await open(avatar, outfit, { width: 960, height: 620 });
  const folder = mkdtempSync(`${tmpdir()}/beeld-`);
  const list = [];
  const frame = async (seconds) => {
    const file = `${folder}/${list.length}.png`;
    await page.screenshot({ path: file });
    list.push([file, seconds]);
  };
  await page.evaluate(() => {
    const hand = Object.assign(document.createElement("div"), { id: "hand" });
    hand.style.cssText = "position:fixed;z-index:9;width:26px;height:26px;margin:-13px;border-radius:50%;background:#221b3399;border:3px solid white;pointer-events:none;left:560px;top:520px";
    document.body.append(hand);
    addEventListener("mousemove", (e) => Object.assign(hand.style, { left: `${e.clientX}px`, top: `${e.clientY}px` }), true);
  });
  const go = async (target) => {
    const { x, y, width, height } = await target.boundingBox();
    const from = await page.locator("#hand").evaluate((hand) => [parseFloat(hand.style.left), parseFloat(hand.style.top)]);
    for (let i = 1; i <= 5; i++) {
      const part = i / 5;
      await page.mouse.move(from[0] + (x + width / 2 - from[0]) * part, from[1] + (y + height / 2 - from[1]) * part);
      await frame(0.08);
    }
  };
  await frame(1.2);
  await go(page.getByRole("button", { name: "Put it on" }));
  await page.mouse.down();
  await page.mouse.up();
  await frame(0.9);
  await page.locator(".poses").waitFor({ timeout: 60_000 });
  await still(page);
  await frame(1.6);
  for (const pose of [...POSES.slice(1), POSES[0]]) {
    await go(page.locator(".poses label", { hasText: pose }));
    await page.mouse.down();
    await page.mouse.up();
    await still(page);
    await frame(1.2);
  }
  writeFileSync(`${folder}/lijst.txt`, [...list, list.at(-1)].map(([file, seconds]) => `file '${file}'\nduration ${seconds}`).join("\n"));
  const target = `${here}put-it-on.gif`;
  execFileSync("ffmpeg", [
    "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", `${folder}/lijst.txt`, "-vf",
    "fps=12,scale=800:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=none:diff_mode=rectangle", target,
  ]);
  rmSync(folder, { recursive: true });
  await page.close();
  console.log(target);
}
