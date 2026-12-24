import { fileName } from "../export/fileName";
import type { Setting, Values } from "../model";
import type { Dragon } from "../shape";
import { cleanName, readName } from "../shape/name";
import { poseDragon } from "../shape/pose";
import { Viewer } from "./viewer";
import DragonWorker from "./worker?worker&inline";
import type { Reply, Request } from "./worker";

type Palette = { name: string; body: string; letters: string; trim: string };

/** Alleen voor het voorbeeld: een STL heeft geen kleur. */
const PALETTES: Palette[] = [
  { name: "Jade and gold", body: "#2f8f83", letters: "#ffc94a", trim: "#e8d9b0" },
  { name: "Red and cream", body: "#c23b2e", letters: "#fff0d2", trim: "#f0b04c" },
  { name: "Blue and silver", body: "#2c5f9e", letters: "#ffffff", trim: "#a9c3da" },
  { name: "Purple and lime", body: "#7a4fa3", letters: "#d3ee6a", trim: "#e3c4f2" },
  { name: "Black and orange", body: "#33383a", letters: "#ff9a3d", trim: "#c9402b" },
];

/** Uitleg bij schuiven die voor zichzelf niet duidelijk genoeg zijn. */
const HELP: Record<string, string> = {
  size: "Set the size here, not in your slicer. Scaling later also shrinks the gap in the joints.",
  tail: "Number of plain links behind the name.",
  clearance: "Space inside each joint. Raise it if your joints print stuck, lower it if they feel loose.",
};
const START_NAME = "EMMA";

function element<K extends keyof HTMLElementTagNameMap>(
  tag: K,
  props: Partial<HTMLElementTagNameMap[K]> = {},
  ...children: (Node | string)[]
): HTMLElementTagNameMap[K] {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}

export function startApp(host: HTMLElement): void {
  let name = START_NAME;
  let palette = PALETTES[0]!;
  let model: Dragon | undefined;
  /** Er wordt gerekend aan een draak die nog niet in beeld staat. */
  let busy = false;
  /** Tijdens het rekenen is er weer iets veranderd. */
  let stale = false;
  let saveWhenReady = false;
  /** Er wordt een bestand gemaakt en gekeurd, met deze naam. */
  let making: string | undefined;
  let timer = 0;
  let ready = false;
  /** De uitleg onder het naamveld gaat over tekens die zijn weggevallen. */
  let dropped = false;
  const values: Values = {};

  const stage = element("section", { className: "stage", ariaLabel: "3D preview" });
  const input = element("input", {
    id: "name",
    type: "text",
    value: name,
    autocomplete: "off",
    spellcheck: false,
    enterKeyHint: "done",
  });
  input.setAttribute("autocapitalize", "characters");
  const hint = element("p", { className: "hint", id: "name-hint", role: "status" });
  input.setAttribute("aria-describedby", hint.id);
  const swatches = element("div", { className: "swatches" });
  const extra = element("div", { className: "sliders" });
  const more = element("details", { hidden: true }, element("summary", {}, "Fine-tune"), extra);
  const sliders = element("div", { className: "sliders" });
  const size = element("p", { className: "size" });
  const message = element("p", { className: "message", role: "alert" });
  const download = element("button", { type: "button", className: "download", disabled: true }, "Download STL");

  host.append(
    stage,
    element(
      "aside",
      { className: "panel" },
      element("header", {}, element("h1", {}, "Name Dragon"), element("p", {}, "Type a name. Get a dragon with a joint behind every letter.")),
      element("div", { className: "field" }, element("label", { htmlFor: "name" }, "Name"), input, hint),
      sliders,
      element("fieldset", {}, element("legend", {}, "Preview color"), swatches),
      more,
      element("div", { className: "finish" }, size, message, download),
    ),
  );

  for (const option of PALETTES) {
    const radio = element("input", { type: "radio", name: "palette", checked: option === palette, ariaLabel: option.name });
    radio.addEventListener("change", () => {
      palette = option;
      paint();
    });
    const dot = element("span", { title: option.name });
    dot.style.background = `linear-gradient(135deg, ${option.body} 58%, ${option.letters} 58%)`;
    swatches.append(element("label", {}, radio, dot));
  }

  const viewer = createViewer(stage);
  if (viewer) {
    const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const move = element("button", { type: "button" });
    const setMoving = (moving: boolean) => {
      viewer.setMoving(moving);
      move.textContent = moving ? "Show as printed" : "Make it move";
      move.dataset["moving"] = String(moving);
    };
    move.addEventListener("click", () => setMoving(move.dataset["moving"] !== "true"));
    setMoving(!still);
    const reset = element("button", { type: "button" }, "Reset view");
    reset.addEventListener("click", () => viewer.resetView());
    stage.append(element("div", { className: "tools" }, move, reset));
  }

  input.addEventListener("input", (event) => {
    if ((event as InputEvent).isComposing) return;
    readField();
  });
  input.addEventListener("compositionend", readField);
  input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") input.blur();
  });
  download.addEventListener("click", save);

  paint();
  const loading = element("p", { className: "loading", role: "status" }, "Waking up the dragon…");
  stage.append(loading);
  const worker = startWorker();
  worker.addEventListener("message", ({ data }: MessageEvent<Reply>) => receive(data));
  worker.addEventListener("error", (event) => {
    console.error(event);
    loading.remove();
    busy = false;
    making = undefined;
    message.textContent = "The dragon could not load. Refresh the page or try another browser.";
  });

  function receive(reply: Reply): void {
    if ("settings" in reply) {
      for (const setting of reply.settings) values[setting.key] = setting.default;
      const [first, ...rest] = reply.settings.map(slider);
      if (first) sliders.append(first);
      extra.append(...rest);
      more.hidden = rest.length === 0;
      ready = true;
      readField();
      rebuild();
      return;
    }
    busy = false;
    loading.remove();
    const wanted = making;
    making = undefined;
    if (stale) {
      // Tijdens het keuren is er iets veranderd: eerst de nieuwe draak, en daarna daarvan het bestand.
      if (wanted !== undefined) saveWhenReady = true;
      return rebuild();
    }
    if (wanted !== undefined) {
      if ("file" in reply) deliver(reply.file, wanted);
      else fail("problems" in reply ? reply.problems.join("\n") : "error" in reply ? reply.error : "no file");
      return showDownload();
    }
    if (!("model" in reply)) {
      console.error("error" in reply ? reply.error : reply);
      model = undefined;
      size.textContent = "";
      message.textContent = "This dragon could not be made. Try another name or move a slider back.";
    } else {
      model = reply.model;
      message.textContent = "";
      size.textContent = sizeText(model.size, model.length);
      viewer?.setModel(model, poseDragon);
    }
    showDownload();
    if (saveWhenReady) save();
  }

  function readField(): void {
    const typed = input.value;
    const clean = cleanName(typed);
    const caret = input.selectionStart ?? typed.length;
    if (clean !== typed) {
      input.value = clean;
      const place = Math.min(cleanName(typed.slice(0, caret)).length, clean.length);
      input.setSelectionRange(place, place);
    }
    // Blijf uitleggen wat er wegviel, ook als je gewoon doortypt.
    const problem = nameHint(typed);
    if (problem || !dropped || clean.length < name.length) {
      hint.textContent = problem;
      dropped = problem !== "" && clean.trim() !== "";
    }
    if (clean === name) return;
    name = clean;
    if (ready) schedule();
  }

  function slider(setting: Setting): HTMLElement {
    const text = (value: number) => `${value}${setting.unit === "%" || setting.unit === "°" ? "" : " "}${setting.unit ?? ""}`.trim();
    const output = element("output", {}, text(setting.default));
    const range = element("input", { type: "range" });
    range.min = String(setting.min);
    range.max = String(setting.max);
    range.step = String(setting.step);
    range.value = String(setting.default);
    range.addEventListener("input", () => {
      values[setting.key] = range.valueAsNumber;
      output.textContent = text(range.valueAsNumber);
      schedule();
    });
    const help = HELP[setting.key];
    return element(
      "label",
      { className: "slider" },
      element("span", {}, setting.label),
      output,
      range,
      ...(help ? [element("small", {}, help)] : []),
    );
  }

  /** Even wachten tijdens het typen of schuiven, zodat het scherm soepel blijft. */
  function schedule(): void {
    clearTimeout(timer);
    timer = window.setTimeout(rebuild, 120);
    showDownload();
  }

  function rebuild(): void {
    clearTimeout(timer);
    timer = 0;
    // Zonder naam blijft de vorige draak staan, maar die kun je dan niet downloaden.
    if (name.trim() === "") {
      saveWhenReady = false;
      return showDownload();
    }
    stale = busy;
    if (busy) return;
    busy = true;
    worker.postMessage({ name: name.trim(), values: { ...values } } satisfies Request);
    showDownload();
  }

  function showDownload(): void {
    download.disabled = name.trim() === "" || !model;
    download.textContent = saveWhenReady || making !== undefined ? "Checking your file…" : "Download STL";
  }

  function paint(): void {
    viewer?.setColors(palette.body, palette.letters, palette.trim);
  }

  function save(): void {
    if (timer) rebuild();
    // Er is al een bestand onderweg. Is er sindsdien iets veranderd, dan regelt `receive` het nieuwe.
    if (making !== undefined) return;
    // Nooit een oude draak meegeven: eerst afmaken wat er nu op de pagina staat.
    saveWhenReady = busy;
    showDownload();
    if (busy || !model || name.trim() === "") return;
    message.textContent = "";
    making = name.trim();
    busy = true;
    worker.postMessage({ name: making, values: { ...values }, file: true } satisfies Request);
    showDownload();
  }

  function deliver(file: ArrayBuffer, title: string): void {
    const url = URL.createObjectURL(new Blob([file], { type: "model/stl" }));
    element("a", { href: url, download: fileName(title) }).click();
    setTimeout(() => URL.revokeObjectURL(url), 10_000);
  }

  function fail(reason: string): void {
    console.error(reason);
    message.textContent = "This file did not pass our checks, so we did not save it. Try another name or move a slider back.";
  }
}

/** Zegt in gewone woorden wat er met de getypte naam gebeurt. Leeg als alles past. */
export function nameHint(typed: string): string {
  return readName(typed).problem ?? "";
}

/** Lengte en hoeveel plek hij op het printbed inneemt. */
export function sizeText([width, depth]: [number, number, number], length: number): string {
  const text = `${Math.round(length / 10)} cm long. Prints curled up: ${Math.round(width)} × ${Math.round(depth)} mm.`;
  const longest = Math.max(width, depth);
  if (longest > 250) return `${text} Too big for a 256 mm bed.`;
  return longest > 176 ? `${text} Too big for a 180 mm bed.` : text;
}

/**
 * Dubbelgeklikt als bestand weigert Chrome een module-worker uit een blob, maar niet uit een data-adres.
 * Vite kiest dat data-adres zelf zodra een blob-adres niet lukt, dus dat laten we hier niet lukken.
 */
function startWorker(): Worker {
  if (location.protocol !== "file:") return new DragonWorker();
  const original = URL.createObjectURL;
  URL.createObjectURL = () => "";
  try {
    return new DragonWorker();
  } finally {
    URL.createObjectURL = original;
  }
}

function createViewer(stage: HTMLElement): Viewer | undefined {
  try {
    return new Viewer(stage);
  } catch (error) {
    console.error(error);
    stage.append(
      element("p", { className: "fallback" }, "Your browser cannot show the 3D preview. Turn on WebGL or try another browser. You can still download the file."),
    );
    return undefined;
  }
}
