import { checkModel } from "../check";
import { modelToStl } from "../export/stl";
import { MAX_LETTERS, type Choice, type FitId, type Flick, type Kern, type Options, type SizeId } from "../kern";
import licenses from "../licenses.txt?raw";
import { Viewer } from "./viewer";

const SIZES: Choice<SizeId>[] = [
  { id: "small", name: "Small" },
  { id: "medium", name: "Medium" },
  { id: "large", name: "Large" },
];
const FITS: Choice<FitId>[] = [
  { id: "tight", name: "Tight" },
  { id: "normal", name: "Normal" },
  { id: "loose", name: "Loose" },
];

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

export function startApp(host: HTMLElement, kern: Kern): void {
  const options: Options = { shape: kern.shapes[0]!.id, text: "EMMA", size: "medium", fit: "normal" };
  let flick: Flick | undefined;
  /** Verandert bij elke nieuwe keuze, zodat een oud antwoord een nieuw nooit overschrijft. */
  let wanted = 0;
  let timer = 0;
  let building: Promise<void> = Promise.resolve();

  const stage = element("section", { className: "stage", ariaLabel: "3D preview" });
  const flickButton = element("button", { type: "button", className: "flick" }, "Flick");
  const closeButton = element("button", { type: "button", className: "quiet", hidden: true }, "Close");
  const length = element("p", { className: "length" });
  stage.append(
    element("header", {}, element("h1", {}, "Flick Maker"), length),
    element("div", { className: "actions" }, flickButton, closeButton),
  );

  const nameInput = element("input", {
    type: "text", id: "name", value: options.text, maxLength: MAX_LETTERS, autocomplete: "off", spellcheck: false,
  });
  nameInput.setAttribute("aria-describedby", "name-note");
  const nameNote = element("p", { className: "note", id: "name-note", role: "status" });
  const message = element("p", { className: "message", role: "alert" });
  const downloadButton = element(
    "button", { type: "button", className: "download" }, kern.status === "ready" ? "Download STL" : "Download preview STL",
  );
  const contents = element("p", { className: "note" });

  const panel = element(
    "aside", { className: "panel" },
    element("p", { className: "promise" }, "Pick a shape, add a name, flick your wrist."),
    pick("Shape", "shapes", kern.shapes, options.shape, (id) => {
      options.shape = id;
      void rebuild().then(() => {
        viewer?.face(kern.shapes.find((shape) => shape.id === id)?.showEnd ?? false);
        open();
      });
    }, (shape) => icon(shape.icon)),
    element("div", { className: "field" }, element("label", { htmlFor: "name" }, "Name on the handle"), nameInput, nameNote),
    element(
      "details", {},
      element("summary", {}, "Size and fit"),
      pick("Size", "row", SIZES, options.size, (id) => {
        options.size = id;
        void rebuild();
      }),
      pick("Room between the pieces", "row", FITS, options.fit, (id) => {
        options.fit = id;
        void rebuild();
      }),
    ),
    element("div", { className: "field" }, downloadButton, message, contents),
    element("details", { className: "licenses" }, element("summary", {}, "Open source licenses"), element("pre", {}, licenses)),
  );
  if (kern.status === "draft") {
    downloadButton.after(
      element("p", { className: "draft" }, "Early preview. This sample shows how it will work. It is not the final print file."),
    );
  }
  host.append(stage, panel);
  const viewer = createViewer(stage);
  if (!viewer) flickButton.disabled = true;

  flickButton.addEventListener("click", () => void settled().then(open));
  closeButton.addEventListener("click", close);
  downloadButton.addEventListener("click", () => void download());
  nameInput.addEventListener("focus", () => {
    nameInput.select();
    close();
  });
  nameInput.addEventListener("input", () => {
    options.text = nameInput.value;
    clearTimeout(timer);
    timer = window.setTimeout(() => void rebuild(), TYPING_PAUSE);
  });
  nameInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter") nameInput.blur();
  });

  // Meteen één keer voordoen, dan is zonder uitleg duidelijk wat het is.
  void rebuild().then(() => setTimeout(() => {
    if (document.activeElement !== nameInput && viewer && !viewer.isOpen) open();
  }, 500));

  function open(): void {
    if (!viewer || !flick) return;
    closeButton.hidden = false;
    void viewer.play();
  }

  function close(): void {
    closeButton.hidden = true;
    if (viewer?.isOpen) void viewer.close();
  }

  function rebuild(): Promise<void> {
    clearTimeout(timer);
    timer = 0;
    const turn = ++wanted;
    building = kern.build({ ...options }).then(
      (built) => {
        if (turn !== wanted) return;
        flick = built;
        viewer?.setFlick(built);
        message.textContent = "";
        downloadButton.disabled = false;
        length.textContent = `${cm(built.closedLength)} closed, ${cm(built.openLength)} open`;
        const loose = built.print.parts.length;
        contents.textContent = `One file with ${loose} pieces. The cap closes the bottom of the handle.`;
        nameNote.textContent = built.skipped.length
          ? `${built.skipped.join(" ")} can't go on the handle. Use letters, numbers and simple signs.`
          : [...options.text].length >= MAX_LETTERS ? `${MAX_LETTERS} letters is the longest name that fits.` : "";
      },
      (error) => {
        if (turn !== wanted) return;
        console.error(error);
        flick = undefined;
        downloadButton.disabled = true;
        message.textContent = "This one can't be made. Pick another shape or size.";
      },
    );
    return building;
  }

  /** Wacht tot de laatste keuze is uitgerekend, ook als iemand net nog typte. */
  async function settled(): Promise<void> {
    if (timer) void rebuild();
    let current: Promise<void>;
    do {
      current = building;
      await current;
    } while (current !== building);
  }

  async function download(): Promise<void> {
    downloadButton.disabled = true;
    message.textContent = "";
    try {
      await settled();
      if (!flick) return;
      const report = checkModel(flick.print, { minClearance: flick.clearance - 0.05 });
      if (!report.ok) {
        console.error(report.issues);
        message.textContent = "This one did not pass our check, so there is no file. Try another name or size.";
        return;
      }
      const url = URL.createObjectURL(modelToStl(flick.print));
      element("a", { href: url, download: fileName(options, kern.status) }).click();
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

function fileName(options: Options, status: Kern["status"]): string {
  const name = options.text.normalize("NFD").replace(/[^a-z0-9]+/gi, "").toLowerCase();
  return `${["flick", options.shape, name, status === "draft" ? "preview" : ""].filter(Boolean).join("-")}.stl`;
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
