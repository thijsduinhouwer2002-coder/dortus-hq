import { MAX_NAMES, readNames, startBatch, zipFiles, type RunningBatch } from "../batch";
import { flavor, gripFits, grips, paint, palettes, pictures, shapeFits, shapes } from "#flavor";
import type { About } from "../flavor/type";
import { fileName, type Failure, type Made, type View } from "../flavor/result";
import { GAP } from "../kern/core";
import { gapFromTest } from "../kern/fit-test";
import { type Choice, type FitId, type HandId, type Options, type SizeId } from "../kern/types";
import licenses from "../licenses.txt?raw";
import { Calculator, type Result } from "./calculator";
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
const HANDS: Choice<HandId>[] = [
  { id: "kind", name: "Kid" },
  { id: "volwassen", name: "Adult" },
];

/** Even wachten met rekenen tot iemand klaar is met typen. */
const TYPING_PAUSE = 140;
/** Duurt het rekenen langer dan dit, dan zeggen we dat we bezig zijn. */
const PATIENCE = 250;

/** Zo heet de losse greep in het beeld. */
const LOOSE = "Grip";

const STUCK = "Then your printer puts down a bit too much plastic. Look for \"flow\" in the settings of your print app, set it a little lower and print the tubes again.";

const WRONG: Record<Failure, string> = {
  name: `This name is too long for this ${flavor.thing}. ${flavor.toys ? "Use fewer letters" : "Try a shorter name or a larger size"}.`,
  shape: `This one can't be made. Pick another ${flavor.thing} or size.`,
  grip: "This handle can't be made here. Pick another handle or size.",
  misfit: "This name doesn't fit on this handle. Try another handle or name.",
  check: "This one did not pass our check, so there is no file. Try another name, handle or size.",
};

function element<K extends keyof HTMLElementTagNameMap>(
  tag: K,
  props: Partial<HTMLElementTagNameMap[K]> = {},
  ...children: (Node | string)[]
): HTMLElementTagNameMap[K] {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}

/** `host` bevat al een titel, een plaatje van het zwaard en de knop, zodat er meteen iets staat. */
export function startApp(host: HTMLElement): void {
  const options: Options = {
    shape: flavor.first.shape, text: "EMMA", size: "medium", fit: "normal", hand: flavor.first.hand,
    grip: flavor.first.grip,
  };
  let shown: View | undefined;
  /** Van welke vorm dat beeld is. */
  let shownShape = options.shape;
  /** De gekozen kleurenset per vorm. */
  const colors: Record<string, string> = {};
  let failure: Failure | undefined;
  let typing = 0, patience = 0;
  /** Na het rekenen meteen laten uitschieten. */
  let flickNext = true;
  /** Een andere vorm: de camera weer recht ervoor zetten. */
  let turnNext = false;
  /** Telt elke andere keuze. Zo weten we of een bestand nog bij het scherm hoort. */
  let version = 0;

  const stage = host.querySelector<HTMLElement>(".stage")!;
  const flickButton = stage.querySelector<HTMLButtonElement>(".flick")!;
  const closeButton = element("button", { type: "button", className: "quiet", hidden: true }, "Close");
  const length = element("p", { className: "length" });
  const busy = element("p", { className: "busy", hidden: true }, "Making it…");
  flickButton.after(closeButton);
  stage.querySelector("h1")!.after(length);
  stage.append(busy);

  const nameInput = element("input", {
    type: "text", id: "name", value: options.text, maxLength: flavor.longest, autocomplete: "off", spellcheck: false,
  });
  nameInput.setAttribute("aria-describedby", "name-note");
  nameInput.setAttribute("enterkeyhint", "done");
  const nameNote = element("p", { className: "note", id: "name-note", role: "status" });

  const gripButtons = new Map(grips.map(({ id, name }) => {
    const picture = photo(id);
    const button = element("button", { type: "button", className: "grip" },
      ...(picture ? [picture] : []), element("span", {}, name));
    button.addEventListener("click", () => {
      options.grip = id;
      change();
    });
    return [id, button] as const;
  }));
  const gripList = element("div", { className: "grips" }, ...gripButtons.values());
  gripList.setAttribute("role", "group");
  gripList.setAttribute("aria-labelledby", "grip-title");
  const gripNote = element("p", { className: "note", role: "status" });

  const handPick = pick(flavor.toys ? "Size" : "Hand", "row", HANDS, options.hand!, (id) => {
    options.hand = id;
    change();
  });
  const fitPick = pick("Room between the pieces", "row", FITS, options.fit, (id) => {
    options.fit = id;
    options.gap = undefined;
    change();
    showGap();
  });

  const testButton = element("button", { type: "button", className: "second" }, "Print this first");
  const printNote = element("p", { className: "note" });
  const firstTime = element("p", { className: "first" }, "First time on this printer? Print the small tubes first.");
  const testMessage = element("p", { className: "message", role: "alert" });
  const measures = FITS.map(({ id }) => {
    const input = element("input", { type: "number", min: "0", max: "40", step: "0.5", inputMode: "decimal", id: `up-${id}` });
    input.addEventListener("input", readTest);
    return { gap: GAP[id], input, label: element("label", { htmlFor: input.id }, `Tube ${GAP[id]}`, input) };
  });
  const stuckButton = element("button", { type: "button", className: "second" }, "None came loose");
  stuckButton.addEventListener("click", () => {
    for (const { input } of measures) input.value = "";
    readTest();
    testResult.textContent = STUCK;
  });
  const testResult = element("p", { className: "note", role: "status" });

  const downloadButton = element("button", { type: "button", className: "download" }, "Download");
  const message = element("p", { className: "message", role: "alert" });
  const notes = element("div", {});
  const colorNote = element("p", { className: "note" });
  const steps = element("ol", { className: "steps" });

  const namesInput = element("textarea", { id: "names", rows: 6, spellcheck: false, placeholder: "Emma\nNoah\nMila" });
  const namesNote = element("p", { className: "note", role: "status" });
  const namesProblems = element("ul", { className: "problems" });
  const namesButton = element("button", { type: "button", className: "second", disabled: true }, "Make all files");
  const namesStop = element("button", { type: "button", className: "second", hidden: true }, "Stop");
  const list = element(
    "details", {},
    element("summary", {}, "Many names at once"),
    element("p", { className: "note" }, "Paste one name per line. You get a zip with a file for every name, all with the choices you made above."),
    element("div", { className: "field" }, element("label", { htmlFor: "names" }, "Names"), namesInput),
    namesNote, namesProblems, namesButton, namesStop,
  );
  let batch: RunningBatch | undefined;

  const nameLabel = element("label", { htmlFor: "name" }, "Your name");
  const nameField = element("div", { className: "field" }, nameLabel, nameInput, nameNote);
  const secondInput = element("input", { type: "text", id: "second", maxLength: flavor.longest, autocomplete: "off", spellcheck: false });
  secondInput.setAttribute("enterkeyhint", "done");
  const secondField = element("div", { className: "field" }, element("label", { htmlFor: "second" }, "Second line, if you like"), secondInput);
  const gripField = element("div", { className: "field" }, element("h2", { id: "grip-title" }, "Pick a handle"), gripList, gripNote);
  const shapePick = pick(flavor.shapeTitle, flavor.toys ? "shapes toys" : "shapes", shapes, options.shape, (id) => {
    options.shape = id;
    turnNext = flickNext = true;
    change();
  }, (shape) => (flavor.toys && photo(shape.id)) || icon(shape.icon));

  const colorPick = element("div", { className: "field" });

  const shapeNote = element("p", { className: "note", role: "status" });
  shapePick.append(shapeNote);

  const panel = element(
    "aside", { className: "panel" },
    element(
      "div", { className: "choose" },
      ...(flavor.toys ? [shapePick, nameField, secondField, colorPick] : [nameField, gripField, shapePick]),
      element(
        "details", {},
        element("summary", {}, "Size: kid or adult"),
        handPick,
          ...(flavor.toys ? [] : [pick("Length", "row", SIZES, options.size, (id) => {
          options.size = id;
          change();
        })]),
      ),
    ),
    element(
      "div", { className: "make" },
      element("section", { className: "get", ariaLabel: "Print it" },
        firstTime, element("div", { className: "buttons" }, testButton, downloadButton), printNote, testMessage, message),
      element(
        "details", {},
        element("summary", {}, "My tubes are printed"),
        element("p", { className: "note" },
          "Push each middle up from below until it stops, then pull it up once, firmly. How many mm does it stick out? Leave a tube empty if its middle is stuck."),
        tubeDrawing(),
        element("div", { className: "measures" }, ...measures.map(({ label }) => label)),
        stuckButton, testResult,
        fitPick,
        element("p", { className: "note" }, "Pieces stuck together? Pick Loose. Too wobbly? Pick Tight."),
      ),
      list,
      element("section", { className: "after" }, element("h2", {}, "After printing"), steps, notes,
        colorNote,
        element("p", { className: "note" }, "Lengths are calculated, and how far it opens depends on your printer.")),
      element("details", { className: "licenses" }, element("summary", {}, "Open source licenses"), element("pre", {}, licenses)),
    ),
  );
  host.append(panel);

  let viewer: Viewer | undefined;
  const calculator = new Calculator(receive, receiveEarly);

  flickButton.addEventListener("click", () => {
    if (typing) {
      flickNext = true;
      change();
    } else {
      open();
    }
  });
  closeButton.addEventListener("click", close);
  downloadButton.addEventListener("click", () => void download());
  testButton.addEventListener("click", () => void downloadTest());
  for (const input of [nameInput, secondInput]) {
    input.addEventListener("focus", () => {
      input.select();
      flickNext = false;
      close();
    });
    input.addEventListener("input", () => {
      options.text = nameInput.value;
      options.second = secondInput.value;
      clearTimeout(typing);
      typing = window.setTimeout(change, TYPING_PAUSE);
    });
    input.addEventListener("keydown", (event) => {
      if (event.key === "Enter") input.blur();
    });
  }
  namesInput.addEventListener("input", readList);
  namesButton.addEventListener("click", () => void makeList());
  namesStop.addEventListener("click", () => {
    batch?.cancel();
    endList();
    namesNote.textContent = "Stopped. There is no file.";
  });
  change();
  // Het 3D-beeld starten kost even. Eerst mag de browser het scherm met het plaatje tekenen.
  requestAnimationFrame(() => setTimeout(() => {
    viewer = createViewer(stage);
    if (shown) show(shown);
  }));

  function open(): void {
    if (!viewer || !shown) {
      flickNext = true;
      return;
    }
    closeButton.hidden = false;
    void viewer.play();
  }

  function close(): void {
    closeButton.hidden = true;
    if (viewer?.isOpen) void viewer.close();
  }

  /** Er is iets anders gekozen: opnieuw rekenen. Tot het klaar is blijft het vorige zwaard staan. */
  function change(): void {
    clearTimeout(typing);
    typing = 0;
    version++;
    failure = undefined;
    message.textContent = "";
    ready();
    offerShapes();
    offerGrips();
    clearTimeout(patience);
    patience = window.setTimeout(() => { busy.hidden = false; }, PATIENCE);
    calculator.view(options);
  }

  function receive(result: Result<{ view: View }>): void {
    clearTimeout(patience);
    busy.hidden = true;
    if ("failure" in result) {
      failure = result.failure;
      message.textContent = nameNote.textContent = WRONG[failure];
      nameNote.classList.add("wrong");
      downloadButton.disabled = true;
      return;
    }
    const { view } = result;
    shown = view;
    shownShape = options.shape;
    recolor();
    downloadButton.disabled = false;
    length.textContent = `${cm(view.closedLength)} closed, ${cm(view.openLength)} open`;
    nameNote.classList.toggle("wrong", view.nameless);
    nameNote.textContent = view.nameless
      ? flavor.toys
        ? `This text is too long for the ${about().nameOn}, so it is left off. Use fewer letters${options.hand === "kind" ? ", or try the adult size" : ""}.`
        : options.hand === "kind"
        ? "Too long for the kids handle, so the name is left off. Try the adult size, or a shorter name."
        : "Too long for this handle, so the name is left off. Try another handle, or a shorter name."
      : view.skipped.length ? `${view.skipped.join(" ")} can't go on the ${about().nameOn}. Use letters, numbers and simple signs.`
        : [...options.text].length >= flavor.longest ? `${flavor.longest} letters is the longest name that fits.` : "";
    show(view);
    void prepare();
  }

  /** Maakt het bestand alvast. Zo weten we meteen of het lukt, en wordt de greep op het scherm mooier. */
  async function prepare(): Promise<void> {
    const asked = version;
    const result = await calculator.getFiles(options);
    if (asked !== version) return;
    if ("failure" in result) {
      message.textContent = WRONG[result.failure];
      if (result.failure === "name") downloadButton.disabled = true;
      if (result.failure !== "misfit") return;
      nameNote.textContent = WRONG.misfit;
      nameNote.classList.add("wrong");
    } else if (result.made.view) {
      shown = result.made.view;
      recolor();
      viewer?.setView(shown, true);
    }
  }

  /** De kling is er al, de greep nog niet. Zolang houdt hij de oude greep. */
  function receiveEarly(view: View): void {
    const old = shown?.parts.find(({ name }) => name === LOOSE);
    if (!shown || !old) return;
    show({
      ...view, parts: [...view.parts, old],
      poses: view.poses.map((pose, i) => ({ ...pose, [LOOSE]: shown!.poses[i]![LOOSE]! })),
    });
  }

  function show(view: View): void {
    if (!viewer) return;
    const first = !stage.classList.contains("ready");
    viewer.setView(view);
    if (turnNext) viewer.face(shapes.find(({ id }) => id === options.shape)?.showEnd ?? false);
    turnNext = false;
    stage.classList.add("ready");
    if (!flickNext) return;
    flickNext = false;
    // De eerste keer kort dicht laten zien, dan is duidelijk dat hij uitschiet.
    if (first) setTimeout(() => { if (document.activeElement !== nameInput && !viewer?.isOpen) open(); }, flavor.pause);
    else open();
  }

  /** Niet elke vorm is er voor kinderen. */
  function offerShapes(): void {
    const fits = (id: string) => shapeFits(id, options.hand!);
    if (!fits(options.shape)) {
      options.shape = shapes.find(({ id }) => fits(id))!.id;
      turnNext = true;
    }
    for (const input of shapePick.querySelectorAll("input")) {
      input.disabled = !fits(input.value);
      input.checked = input.value === options.shape;
    }
    shapeNote.textContent = shapes.every(({ id }) => fits(id)) ? "" : "Gray ones only come in the adult size, under Size.";
  }

  /** Alleen grepen aanbieden die voor deze vorm en hand door de keuring kwamen. */
  function offerGrips(): void {
    const fits = (id: string) => gripFits(id, options.shape, options.hand!);
    if (!fits(options.grip)) options.grip = grips[0]!.id;
    const loose = options.grip !== grips[0]!.id;
    for (const [id, button] of gripButtons) {
      button.disabled = !fits(id);
      button.setAttribute("aria-pressed", String(id === options.grip));
    }
    handPick.hidden = !loose && !flavor.toys;
    printNote.textContent = ["Print it the way it opens, at 100% size. Designed to print without supports.", about().printing ?? "", about().youGet ?? ""].filter(Boolean).join(" ");
    const shape = shapes.find(({ id }) => id === options.shape)!.name;
    const others = grips.slice(1).filter(({ id }) => fits(id));
    gripNote.textContent = others.length === grips.length - 1 ? ""
      : others.length ? `Gray handles don't go with this ${flavor.thing}${options.hand === "kind" ? " in the kid size." : shapeFits(options.shape, "kind") ? " in the adult size. Try Kid under Size." : "."}`
        : `${shape} only comes with the smooth handle.`;
    steps.replaceChildren(...about().steps.map((text) => element("li", {}, text)));
    notes.replaceChildren(...about().notes.map((text) => element("p", { className: "note" }, text)));
    colorNote.textContent = about().colors;
    if (flavor.toys) nameLabel.textContent = `Name on the ${about().nameOn}`;
    offerColors();
    secondField.hidden = !about().second;
    secondInput.placeholder = about().second ?? "";
  }

  function offerColors(): void {
    const sets = palettes[options.shape];
    if (!sets || colorPick.dataset.shape === options.shape) return;
    colorPick.dataset.shape = options.shape;
    colorPick.replaceChildren(pick("Colors", "colors", sets, colors[options.shape] ?? sets[0]!.id, (id) => {
      colors[options.shape] = id;
      recolor();
      viewer?.recolor();
    }, ({ holder, top, stem }) => element("span", { className: "dots", ariaHidden: "true" },
      ...[holder, top, stem[1]].map((color) => {
        const dot = element("i");
        dot.style.background = color;
        return dot;
      }))));
  }

  /** Alleen verf, er wordt niets opnieuw uitgerekend. */
  function recolor(): void {
    const palette = palettes[shownShape]?.find(({ id }) => id === colors[shownShape]);
    if (shown && palette) paint(shown.parts, palette);
  }

  function about(): About {
    return flavor.about(options.shape, options.grip);
  }

  function ready(): void {
    downloadButton.textContent = "Download";
    downloadButton.disabled = false;
  }

  async function download(): Promise<void> {
    if (typing) change();
    const asked = version;
    downloadButton.disabled = true;
    downloadButton.textContent = "Making your file…";
    const result = await calculator.getFiles(options);
    // Intussen iets anders gekozen: dan hoort dit bestand niet meer bij het scherm.
    if (asked !== version) return;
    ready();
    message.textContent = "failure" in result ? WRONG[result.failure] : "";
    if ("made" in result) await saveFiles(result.made, fileName("flick", options.shape, flavor.toys ? "" : options.grip, options.text));
  }

  async function downloadTest(): Promise<void> {
    testButton.disabled = true;
    const result = await calculator.getTest(options);
    testButton.disabled = false;
    testMessage.textContent = "failure" in result ? "The test piece could not be made. Please try again." : "";
    if ("made" in result) await saveFiles(result.made, "print-this-first");
  }

  function readList(): string[] {
    const lines = readNames(namesInput.value, options);
    const good = lines.filter(({ problem }) => !problem).map(({ name }) => name);
    const tooMany = good.length > MAX_NAMES;
    showProblems(lines.filter(({ problem }) => problem).map(({ name, problem }) => ({ name, reason: problem })));
    namesNote.textContent = !lines.length ? ""
      : tooMany ? `That is ${good.length} names. ${MAX_NAMES} is the most at once.`
        : `${good.length} ${good.length === 1 ? "name" : "names"} ready.`;
    namesButton.disabled = !good.length || tooMany;
    return good;
  }

  function showProblems(problems: { name: string; reason: string }[]): void {
    namesProblems.replaceChildren(...problems.map(({ name, reason }) => element("li", {}, `${name}: ${reason}`)));
  }

  /** Maakt de hele lijst met de keuzes van dit moment. Het scherm blijft intussen gewoon werken. */
  async function makeList(): Promise<void> {
    const names = readList();
    if (!names.length) return;
    const refused = readNames(namesInput.value, options).filter(({ problem }) => problem).map(({ name, problem }) => ({ name, reason: problem }));
    const progress = (done: number) => { namesNote.textContent = `${done} of ${names.length} done…`; };
    progress(0);
    namesButton.hidden = namesInput.disabled = true;
    namesStop.hidden = false;
    batch = startBatch(names, options, progress);
    try {
      const { zip, made, skipped } = await batch.done;
      endList();
      showProblems([...refused, ...skipped]);
      if (made) save(zip, `flick-${made}-names.zip`);
      namesNote.textContent = made
        ? `${made} of ${names.length + refused.length} names made.${` ${about().listNote}`.trimEnd()}`
        : "None of these names could be made. Try another choice above.";
    } catch (error) {
      console.error(error);
      endList();
      namesNote.textContent = "The files could not be made. Please try again.";
    }
  }

  function endList(): void {
    batch = undefined;
    namesButton.hidden = namesInput.disabled = false;
    namesStop.hidden = true;
  }

  /** Rekent uit wat iemand aan de buisjes heeft gemeten en gebruikt dat meteen. */
  function readTest(): void {
    const measured = measures.filter(({ input }) => input.value !== "").map(({ gap, input }) => ({ gap, up: input.valueAsNumber }));
    const result = measured.length ? gapFromTest(measured) : undefined;
    // Meer dan 40 mm kan niet, zo hoog is een buisje. En twee metingen moeten ongeveer hetzelfde zeggen.
    const clash = measured.some(({ up }) => !(up >= 0 && up <= 40)) || (measured.length > 1 && !!result && "gap" in result && !result.sure);
    const gap = !clash && result && "gap" in result ? result.gap : undefined;
    if (gap !== options.gap) {
      options.gap = gap;
      change();
    }
    showGap();
    testResult.textContent = !result ? ""
      : clash ? "These don't match. Measure again. Leave a tube empty if its middle is stuck."
        : "gap" in result ? `Got it. Your next file uses the size for your printer (${result.gap}).${result.sure ? "" : " Measure another tube to be more sure."}`
          : result.problem === "nothing-moved" ? STUCK : "These numbers are too far off. Measure again.";
  }

  function showGap(): void {
    for (const input of fitPick.querySelectorAll("input")) input.checked = options.gap === undefined && input.value === options.fit;
    if (options.gap === undefined) testResult.textContent = "";
  }
}

function cm(mm: number): string {
  return `${Math.round(mm / 10)} cm`;
}

/** Eén bestand gaat los, meer bestanden gaan samen in een zip. */
async function saveFiles({ files }: Made, name: string): Promise<void> {
  const [first] = files;
  if (files.length === 1) save(new Blob([first!.bytes], { type: "model/stl" }), first!.name);
  else save(await zipFiles(files), `${name}.zip`);
}

function save(blob: Blob, name: string): void {
  const url = URL.createObjectURL(blob);
  element("a", { href: url, download: name }).click();
  setTimeout(() => URL.revokeObjectURL(url), 10_000);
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

/** Het plaatje op een keuzeknop, als dat er is. */
function photo(id: string): HTMLImageElement | undefined {
  const src = pictures[`./pictures/${id}.webp`];
  return src ? element("img", { src, alt: "", width: 120, height: 64 }) : undefined;
}

/** Buisje met het midden eruit, en waar je meet. */
function tubeDrawing(): HTMLElement {
  const drawing = element("div", { className: "drawing" });
  drawing.innerHTML = `<svg viewBox="0 0 220 120" role="img" aria-label="Measure from the top of the tube to the top of the middle.">
    <path d="M62 24h36v46H62z" fill="#ffcd5c"/><path d="M50 62h60v50H50z" fill="#2f3b52"/>
    <path d="M80 118v-9m-5 4 5-5 5 5" fill="none" stroke="#fff" stroke-width="2.5"/>
    <path d="M118 24h22m-22 38h22m-11-36v34m-4-30 4-4 4 4m-8 26 4 4 4-4" fill="none" stroke="#d9481c" stroke-width="2.5"/>
    <text x="148" y="48">mm</text><text x="4" y="92">tube</text><text x="4" y="42">middle</text></svg>`;
  return drawing;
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
