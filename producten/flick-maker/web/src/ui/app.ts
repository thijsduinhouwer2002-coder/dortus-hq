import { checkModel } from "../check";
import { build, GAP, grips, MAX_LETTERS, NameTooLong, shapes, type Choice, type FitId, type Flick, type Options, type SizeId } from "../kern";
import licenses from "../licenses.txt?raw";
import { Viewer } from "./viewer";

const SIZES: Choice<SizeId>[] = [
  { id: "small", name: "Small" },
  { id: "medium", name: "Medium" },
  { id: "large", name: "Large" },
];
const FITS: Choice<FitId>[] = (["tight", "normal", "loose"] as const).map((id) => ({ id, name: `${GAP[id]} mm` }));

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
  const options: Options = { shape: shapes[0]!.id, text: "EMMA", size: "medium", fit: "normal", grip: grips[0]!.id };
  let flick: Flick | undefined;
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
    element(
      "details", {},
      element("summary", {}, "Grip, size and fit"),
      pick("Grip", "row", grips, options.grip, (id) => {
        options.grip = id;
        rebuild();
      }),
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
    element("div", { className: "field" }, downloadButton, message,
      element("p", { className: "note" }, "Preview colors. The file has no colors."),
      element("p", { className: "note" }, "The cap is a loose piece next to the handle. Slide the pieces free first, then glue the cap into the bottom."),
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
    try {
      flick = build(options);
      viewer?.setFlick(flick);
      message.textContent = "";
      length.textContent = `${cm(flick.closedLength)} closed, ${cm(flick.openLength)} open`;
      nameNote.textContent = flick.skipped.length
        ? `${flick.skipped.join(" ")} can't go on the handle. Use letters, numbers and simple signs.`
        : [...options.text].length >= MAX_LETTERS ? `${MAX_LETTERS} letters is the longest name that fits.` : "";
    } catch (error) {
      flick = undefined;
      if (!(error instanceof NameTooLong)) console.error(error);
      message.textContent = error instanceof NameTooLong
        ? "This name is too long for this shape. Try a shorter name or a larger size."
        : "This one can't be made. Pick another shape or size.";
    }
    downloadButton.disabled = !flick;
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
      const url = URL.createObjectURL(new Blob([flick.file()], { type: "model/stl" }));
      element("a", { href: url, download: fileName(options) }).click();
      setTimeout(() => URL.revokeObjectURL(url), 10_000);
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

function fileName(options: Options): string {
  const name = options.text.normalize("NFD").replace(/[^a-z0-9]+/gi, "").toLowerCase();
  return `${["flick", options.shape, name].filter(Boolean).join("-")}.stl`;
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
