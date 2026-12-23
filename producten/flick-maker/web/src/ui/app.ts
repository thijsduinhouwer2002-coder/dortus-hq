import { checkModel } from "../check";
import {
  build, GAP, gripFits, grips, MAX_LETTERS, NameTooLong, shapes, withGrip,
  type Choice, type FitId, type Flick, type HandId, type MadeGrip, type Options, type SizeId,
} from "../kern";
import licenses from "../licenses.txt?raw";
import { Viewer } from "./viewer";
import type { GripAnswer } from "./worker";
import GripWorker from "./worker?worker&inline";

const SIZES: Choice<SizeId>[] = [
  { id: "small", name: "Small" },
  { id: "medium", name: "Medium" },
  { id: "large", name: "Large" },
];
const FITS: Choice<FitId>[] = (["tight", "normal", "loose"] as const).map((id) => ({ id, name: `${GAP[id]} mm` }));

const HANDS: Choice<HandId>[] = [
  { id: "volwassen", name: "Adult" },
  { id: "kind", name: "Kid" },
];

const PROMISE = "Pick a shape, add a name, flick your wrist.";

/** Even wachten met rekenen tot iemand klaar is met typen. */
const TYPING_PAUSE = 140;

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
  const options: Options = { shape: shapes[0]!.id, text: "EMMA", size: "medium", fit: "normal", grip: grips[0]!.id, hand: HANDS[0]!.id };
  let flick: Flick | undefined;
  /** De losse greep op het scherm. `file` pas als hij af en gekeurd is. */
  let grip: { made?: MadeGrip; file?: Uint8Array<ArrayBuffer>; key: string } = { key: "" };
  let gripWorker: Worker | undefined;
  let timer = 0;

  const stage = element("section", { className: "stage", ariaLabel: "3D preview" });
  const flickButton = element("button", { type: "button", className: "flick" }, "Flick");
  const closeButton = element("button", { type: "button", className: "quiet", hidden: true }, "Close");
  const length = element("p", { className: "length" });
  stage.append(
    element("header", {}, element("h1", {}, "Flick Maker"), length, element("p", { className: "tagline" }, PROMISE)),
    element("div", { className: "actions" }, flickButton, closeButton),
  );

  const nameInput = element("input", {
    type: "text", id: "name", value: options.text, maxLength: MAX_LETTERS, autocomplete: "off", spellcheck: false,
  });
  nameInput.setAttribute("aria-describedby", "name-note");
  const nameNote = element("p", { className: "note", id: "name-note", role: "status" });
  const message = element("p", { className: "message", role: "alert" });
  const downloadButton = element(
    "button", { type: "button", className: "download" }, "Download STL",
  );
  const gripButton = element("button", { type: "button", className: "download", hidden: true }, "Download grip STL");
  const gripMessage = element("p", { className: "message", role: "alert" });
  const capNote = element("p", { className: "note" });
  const gripPick = pick("Grip", "row", grips, options.grip, (id) => {
    options.grip = id;
    rebuild();
  });
  const handPick = pick("Hand", "row", HANDS, options.hand!, (id) => {
    options.hand = id;
    rebuild();
  });
  const gripNote = element("p", { className: "note" });

  const panel = element(
    "aside", { className: "panel" },
    element("p", { className: "promise" }, PROMISE),
    pick("Shape", "shapes", shapes, options.shape, (id) => {
      options.shape = id;
      rebuild();
      viewer?.face(shapes.find((shape) => shape.id === id)?.showEnd ?? false);
      open();
    }, (shape) => icon(shape.icon)),
    element("div", { className: "field" }, element("label", { htmlFor: "name" }, "Name on the handle"), nameInput, nameNote),
    element("div", { className: "field" }, gripPick, gripNote),
    handPick,
    element(
      "details", {},
      element("summary", {}, "Size and fit"),
      pick("Size", "row", SIZES, options.size, (id) => {
        options.size = id;
        rebuild();
      }),
      pick("Room between the pieces", "row", FITS, options.fit, (id) => {
        options.fit = id;
        rebuild();
      }),
      element("p", { className: "note" }, "Pieces stuck together after printing? Try 0.5 mm."),
    ),
    element("div", { className: "field" }, downloadButton, message, gripButton, gripMessage,
      element("p", { className: "note" }, "Preview colors. The file has no colors."),
      capNote,
      element("p", { className: "note" }, "Lengths are calculated. How far it opens depends on your printer.")),
    element("details", { className: "licenses" }, element("summary", {}, "Open source licenses"), element("pre", {}, licenses)),
  );
  host.append(stage, panel);
  const viewer = createViewer(stage);
  if (!viewer) flickButton.disabled = true;

  flickButton.addEventListener("click", () => {
    if (timer) rebuild();
    open();
  });
  closeButton.addEventListener("click", close);
  downloadButton.addEventListener("click", download);
  gripButton.addEventListener("click", () => {
    if (timer) rebuild();
    if (grip.file) save(grip.file, fileName(options, "grip"));
  });
  nameInput.addEventListener("focus", () => {
    nameInput.select();
    close();
  });
  nameInput.addEventListener("input", () => {
    options.text = nameInput.value;
    clearTimeout(timer);
    timer = window.setTimeout(rebuild, TYPING_PAUSE);
  });
  nameInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter") nameInput.blur();
  });

  // Meteen één keer voordoen, dan is zonder uitleg duidelijk wat het is.
  rebuild();
  setTimeout(() => {
    if (document.activeElement !== nameInput && viewer && !viewer.isOpen) open();
  }, 500);

  function open(): void {
    if (!viewer || !flick) return;
    closeButton.hidden = false;
    void viewer.play();
  }

  function close(): void {
    closeButton.hidden = true;
    if (viewer?.isOpen) void viewer.close();
  }

  function rebuild(): void {
    clearTimeout(timer);
    timer = 0;
    offerGrips();
    try {
      flick = build(options);
      message.textContent = "";
      startGrip(flick);
      show();
      nameNote.textContent = flick.skipped.length
        ? `${flick.skipped.join(" ")} can't go on the handle. Use letters, numbers and simple signs.`
        : [...options.text].length >= MAX_LETTERS ? `${MAX_LETTERS} letters is the longest name that fits.` : "";
    } catch (error) {
      flick = undefined;
      if (!(error instanceof NameTooLong)) console.error(error);
      message.textContent = error instanceof NameTooLong
        ? "This name is too long for this shape. Try a shorter name or a larger size."
        : "This one can't be made. Pick another shape or size.";
      stopGrip();
      gripButton.disabled = true;
    }
    downloadButton.disabled = !flick;
  }

  /** Alleen grepen aanbieden die voor deze vorm en hand door de keuring kwamen. */
  function offerGrips(): void {
    const fits = (id: string) => gripFits(id, options.shape, options.hand!);
    if (!fits(options.grip)) options.grip = grips[0]!.id;
    const loose = options.grip !== grips[0]!.id;
    for (const input of gripPick.querySelectorAll("input")) {
      input.disabled = !fits(input.value);
      input.checked = input.value === options.grip;
    }
    handPick.hidden = !loose;
    gripButton.hidden = !loose;
    downloadButton.textContent = loose ? "Download blade STL" : "Download STL";
    const shape = shapes.find(({ id }) => id === options.shape)!.name;
    gripNote.textContent = grips.every(({ id }) => fits(id)) ? ""
      : grips.some(({ id }) => id !== grips[0]!.id && fits(id)) ? `Grayed out grips don't go with ${shape} in this hand size.` : `${shape} only comes with the smooth grip.`;
    capNote.textContent = "The cap is a loose piece next to the handle. Slide the pieces free first, then press the cap all the way into the bottom."
      + (loose ? " Then glue the handle into the grip. Thin points on a grip can be sharp, so not for small children." : "");
  }

  function show(): void {
    if (!flick) return;
    const shown = flick.grip && grip.made ? withGrip(flick, grip.made) : flick;
    viewer?.setFlick(shown);
    length.textContent = `${cm(shown.closedLength)} closed, ${cm(shown.openLength)} open`;
  }

  function stopGrip(): void {
    gripWorker?.terminate();
    gripWorker = undefined;
    gripMessage.textContent = "";
    grip = { key: "" };
  }

  /** Rekent de losse greep uit in de achtergrond. Bij een andere naam blijft de vorige zolang staan. */
  function startGrip({ grip: job }: Flick): void {
    if (!job) return stopGrip();
    const { handle: _, name, ...rest } = job;
    const key = JSON.stringify([rest, options.fit, options.size]);
    const wanted = `${key} ${name}`;
    if (grip.key === wanted) return;
    const kept = grip.key.startsWith(`${key} `) ? grip.made : undefined;
    stopGrip();
    grip = { key: wanted, made: kept };
    gripButton.disabled = true;
    gripButton.textContent = "Making the grip…";
    const failed = (text: string) => {
      stopGrip();
      grip.key = wanted;
      gripButton.textContent = "Download grip STL";
      gripMessage.textContent = text;
      show();
    };
    const worker = gripWorker = new GripWorker();
    worker.onerror = () => failed("The grip could not be made. Try another grip.");
    worker.onmessage = ({ data }: MessageEvent<GripAnswer>) => {
      if (worker !== gripWorker) return;
      if ("error" in data) {
        return failed(data.error.startsWith("De naam")
          ? "This name is too long for this grip. Try a shorter name." : "This grip can't be made here. Pick another grip or size.");
      }
      if (data.grip.faults.length) {
        console.error(data.grip.faults);
        return failed("This grip did not pass our check, so there is no file. Try another grip, name or size.");
      }
      grip.made = data.grip;
      show();
      if (!data.fine) return;
      grip.file = data.grip.file;
      gripButton.textContent = "Download grip STL";
      gripButton.disabled = false;
      worker.terminate();
    };
    worker.postMessage(job);
  }

  function download(): void {
    downloadButton.disabled = true;
    message.textContent = "";
    try {
      if (timer) rebuild();
      if (!flick) return;
      const report = checkModel(flick.print, { minClearance: flick.clearance - 0.002 });
      if (!report.ok) {
        console.error(report.issues);
        message.textContent = "This one did not pass our check, so there is no file. Try another name or size.";
        return;
      }
      save(flick.file(), fileName(options));
    } catch (error) {
      console.error(error);
      message.textContent = "The file could not be made. Please try again.";
    } finally {
      downloadButton.disabled = !flick;
    }
  }
}

function cm(mm: number): string {
  return `${Math.round(mm / 10)} cm`;
}

function save(bytes: Uint8Array<ArrayBuffer>, name: string): void {
  const url = URL.createObjectURL(new Blob([bytes], { type: "model/stl" }));
  element("a", { href: url, download: name }).click();
  setTimeout(() => URL.revokeObjectURL(url), 10_000);
}

function fileName(options: Options, what = "flick"): string {
  const name = options.text.normalize("NFD").replace(/[^a-z0-9]+/gi, "").toLowerCase();
  return `${[what, what === "grip" ? options.grip : options.shape, name].filter(Boolean).join("-")}.stl`;
}

/** Een rij keuzes waarvan er één aan staat. */
function pick<T extends Choice>(
  title: string, className: string, choices: T[], chosen: string, choose: (id: T["id"]) => void, picture?: (choice: T) => Node,
): HTMLElement {
  const group = element("fieldset", { className });
  group.append(element("legend", {}, title));
  for (const choice of choices) {
    const input = element("input", { type: "radio", name: title, value: choice.id, checked: choice.id === chosen });
    input.addEventListener("change", () => choose(choice.id));
    group.append(element("label", {}, input, ...(picture ? [picture(choice)] : []), element("span", {}, choice.name)));
  }
  return group;
}

function icon(path: string): SVGSVGElement {
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("viewBox", "0 0 24 24");
  svg.setAttribute("aria-hidden", "true");
  const shape = document.createElementNS("http://www.w3.org/2000/svg", "path");
  shape.setAttribute("d", path);
  svg.append(shape);
  return svg;
}

function createViewer(stage: HTMLElement): Viewer | undefined {
  try {
    return new Viewer(stage);
  } catch (error) {
    console.error(error);
    stage.append(element("p", { className: "fallback" }, "Your browser can't show the 3D preview. You can still download the file."));
    return undefined;
  }
}
