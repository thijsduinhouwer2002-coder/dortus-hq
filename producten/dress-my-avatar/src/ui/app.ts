import { missingBones, readFigure } from "../load";
import type { Figure, Fitted, Surface } from "../model";
import { readPackage, type Outfit } from "../package";
import { openZip } from "../package/zip";
import { permissionWarnings, save } from "../save";
import { POSES } from "./poses";
import { replaced } from "./regions";
import { Viewer, type Slot } from "./viewer";
import type { Answer, Ask } from "./worker";
import FitWorker from "./worker?worker&inline";

function element<K extends keyof HTMLElementTagNameMap>(
  tag: K, props: Partial<HTMLElementTagNameMap[K]> = {}, ...children: (Node | string)[]
): HTMLElementTagNameMap[K] {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}

const TEXT: Record<Slot, { label: string; hint: string }> = {
  avatar: { label: "Your avatar", hint: "VRM file" },
  outfit: { label: "The outfit", hint: "Unity package, zip, FBX, VRM or GLB" },
};

/** Rekent buiten beeld, zodat de pagina blijft reageren. Plaatjes blijven hier. */
function fitAside(avatar: Figure, garment: Figure): Promise<Fitted> {
  const bare = (figure: Figure): Figure => ({ ...figure, materials: figure.materials.map(({ image: _, toon: __, ...rest }) => rest) });
  const worker = new FitWorker();
  return new Promise<Fitted>((resolve, reject) => {
    worker.onmessage = ({ data }: MessageEvent<Answer>) => ("fitted" in data ? resolve(data.fitted) : reject(new Error(data.error)));
    worker.onerror = () => reject(new Error("This outfit could not be fitted."));
    worker.postMessage({ avatar: bare(avatar), garment: bare(garment) } satisfies Ask);
  }).finally(() => worker.terminate());
}

type Loaded = { name: string; bytes: Uint8Array; figure: Figure; notes: string[] };

const isClothes = (s: Surface) => s.kind === "clothes";

/** Een lijstje met vinkjes. Eén vinkje zegt niets, dus dan blijft het weg. */
class Checklist {
  readonly host: HTMLElement;
  private boxes: HTMLInputElement[] = [];

  constructor(private readonly title: string, private readonly smallest: number, private readonly changed: () => void) {
    this.host = element("fieldset", { className: "checks", hidden: true });
  }

  fill(items: { label: string; on: boolean }[]): void {
    this.boxes = items.map(({ on }) => {
      const box = element("input", { type: "checkbox", checked: on });
      box.addEventListener("change", this.changed);
      return box;
    });
    this.host.replaceChildren(element("legend", {}, this.title), ...items.map(({ label }, i) => element("label", {}, this.boxes[i]!, label)));
    this.host.hidden = items.length < this.smallest;
  }

  get on(): boolean[] {
    return this.boxes.map((box) => box.checked);
  }
}

export function startApp(host: HTMLElement): void {
  const stage = element("section", { className: "stage", ariaLabel: "3D preview" });
  const message = element("p", { className: "message", role: "alert" });
  const result = element("p", { className: "lead", role: "status" });
  const dress = element("button", { type: "button", disabled: true }, "Put it on");
  const poses = element("fieldset", { className: "poses", hidden: true }, element("legend", {}, "Try a pose"));
  const versions = element("select", { ariaLabel: "Version" });
  const version = element("label", { className: "version", hidden: true }, "This package has more than one version. Pick the body closest to yours.", versions);
  const parts = new Checklist("Wear these parts", 2, () => preview());
  const keep = new Checklist("Keep from your avatar", 1, () => dressed && showDressed());
  const download = element("button", { type: "button", hidden: true }, "Save as VRM");
  const panel = element(
    "section", { className: "panel" },
    element("h1", {}, "Dress My Avatar"),
    element("p", { className: "lead" }, "Test version. Your files stay on this device."),
    picker("avatar"), picker("outfit"), version, parts.host, keep.host, dress, message, result, poses, download,
  );
  host.append(stage, panel);
  const viewer = new Viewer(stage);
  const loaded = new Map<Slot, Loaded>();
  /** Wat er in het gekozen Unity-pakket zit. */
  let pack: { name: string; bytes: Uint8Array; outfits: Outfit[] } | undefined;
  let dressed: { avatar: Loaded; outfit: Loaded; fitted: Fitted } | undefined;

  POSES.forEach(({ name, turns }, i) => {
    const choice = element("input", { type: "radio", name: "pose", checked: i === 0 });
    choice.addEventListener("change", () => viewer.pose("avatar", turns));
    poses.append(element("label", {}, choice, name));
  });
  dress.addEventListener("click", () => void putOn());
  versions.addEventListener("change", () => void attempt(() => openVersion(Number(versions.value))));
  download.addEventListener("click", () => saveFile());

  async function putOn(): Promise<void> {
    const avatar = loaded.get("avatar"), chosen = loaded.get("outfit");
    if (!avatar || !chosen) return;
    const outfit = { ...chosen, figure: worn(chosen.figure) };
    dress.disabled = true;
    dress.textContent = "Fitting the clothes";
    message.textContent = "";
    try {
      const fitted = await fitAside(avatar.figure, outfit.figure);
      // Intussen kan er een ander bestand gekozen zijn.
      if (loaded.get("avatar") !== avatar || loaded.get("outfit") !== chosen) return;
      dressed = { avatar, outfit, fitted };
      viewer.hide("outfit");
      const gone = replaced(avatar.figure, outfit.figure);
      keep.fill(clothesOf(avatar.figure).map((i) => ({ label: avatar.figure.surfaces[i]!.name, on: !gone.has(i) })));
      showDressed();
      poses.hidden = false;
      download.hidden = !avatar.figure.format.startsWith("vrm");
      result.replaceChildren(...[
        `Done in ${(fitted.milliseconds / 1000).toFixed(1)} seconds.`, ...fitted.warnings, ...outfit.notes,
        ...[avatar, outfit].flatMap(({ bytes, name }) => permissionWarnings(bytes, name)),
        ...(outfit.figure.format === "fbx" ? ["Read the shop's terms before you share this avatar. The clothes are inside the file."] : []),
      ].map((line) => element("span", {}, line)));
    } catch (error) {
      message.textContent = error instanceof Error ? error.message : "This outfit could not be fitted.";
    } finally {
      dress.textContent = "Put it on";
      dress.disabled = loaded.size < 2;
    }
  }

  const clothesOf = (figure: Figure) => figure.surfaces.flatMap((s, i) => (isClothes(s) ? [i] : []));

  /** De outfit zonder de delen die uit staan. */
  function worn(figure: Figure): Figure {
    const off = new Set(clothesOf(figure).filter((_, i) => !parts.on[i]));
    return { ...figure, surfaces: figure.surfaces.filter((_, i) => !off.has(i)) };
  }

  /** Nummers van de eigen kleding van de avatar die weg moet. */
  function leftOut(avatar: Figure): number[] {
    return clothesOf(avatar).filter((_, i) => !keep.on[i]);
  }

  function showDressed(): void {
    const { avatar: { figure: avatar }, outfit, fitted } = dressed!;
    const gone = leftOut(avatar);
    viewer.show("avatar", avatar, [
      { surfaces: avatar.surfaces.filter((_, i) => !gone.includes(i)), materials: avatar.materials },
      { surfaces: fitted.surfaces, materials: outfit.figure.materials },
    ]);
    const chosen = [...poses.querySelectorAll("input")].findIndex((input) => input.checked);
    viewer.pose("avatar", POSES[chosen]!.turns);
  }

  function saveFile(): void {
    const { avatar, outfit, fitted } = dressed!;
    message.textContent = "";
    try {
      const bytes = save(avatar.bytes, avatar.figure, outfit.figure, fitted, leftOut(avatar.figure));
      const url = URL.createObjectURL(new Blob([bytes.slice()], { type: "model/gltf-binary" }));
      element("a", { href: url, download: `${avatar.name.replace(/\.[^.]+$/, "")}-dressed.vrm` }).click();
      setTimeout(() => URL.revokeObjectURL(url), 10_000);
    } catch (error) {
      console.error(error);
      message.textContent = error instanceof Error ? error.message : "The file could not be saved.";
    }
  }

  async function attempt(work: () => Promise<void>): Promise<void> {
    message.textContent = "";
    try {
      await work();
    } catch (error) {
      console.error(error);
      message.textContent = error instanceof Error ? error.message : "This file could not be read.";
    }
  }

  function picker(slot: Slot): HTMLElement {
    const { label, hint } = TEXT[slot];
    const status = element("span", { className: "status" }, hint);
    const input = element("input", { type: "file", accept: slot === "avatar" ? ".vrm,.glb,.fbx,.zip" : ".unitypackage,.zip,.vrm,.glb,.fbx", ariaLabel: label });
    const box = element("label", { className: "drop" }, element("strong", {}, label), status, input);
    const take = async (file?: File) => {
      if (!file) return;
      const before = status.textContent;
      status.textContent = "Reading the file";
      await attempt(async () => {
        try {
          await open(slot, file.name, new Uint8Array(await file.arrayBuffer()));
          status.textContent = file.name;
        } catch (error) {
          status.textContent = before;
          throw error;
        }
      });
      // Zo kan hetzelfde bestand nog eens gekozen worden.
      input.value = "";
    };
    input.addEventListener("change", () => void take(input.files?.[0]));
    box.addEventListener("dragover", (event) => event.preventDefault());
    box.addEventListener("drop", (event) => {
      event.preventDefault();
      void take(event.dataTransfer?.files[0]);
    });
    return box;
  }

  async function open(slot: Slot, name: string, bytes: Uint8Array): Promise<void> {
    if (bytes[0] === 0x50 && bytes[1] === 0x4b) {
      const inside = await openZip(bytes, (file) => (slot === "outfit" ? /\.(unitypackage|fbx|vrm|glb)$/i : /\.(vrm|glb|fbx)$/i).test(file) && !/__MACOSX/.test(file));
      const packages = inside.filter((file) => /\.unitypackage$/i.test(file.name));
      if (packages.length > 0) return openPack(name, bytes, packages.map((file) => file.data));
      if (!inside[0]) throw new Error("We found no outfit or avatar in this zip file.");
      return open(slot, inside[0].name.split("/").pop()!, inside[0].data);
    }
    if (slot === "outfit" && bytes[0] === 0x1f && bytes[1] === 0x8b) return openPack(name, bytes, [bytes]);
    const figure = readFigure(bytes, name);
    if (slot === "avatar" && missingBones(figure).length > 0) {
      throw new Error("This avatar has no skeleton we recognise. Try a VRM file.");
    }
    if (slot === "outfit" && !figure.surfaces.some(isClothes)) {
      // Zonder herkenbare naam is alles wat geen lijf, gezicht of haar is kleding.
      for (const s of figure.surfaces) if (s.kind === "other") s.kind = "clothes";
    }
    load(slot, { name, bytes, figure, notes: [] });
    if (slot === "outfit") {
      pack = undefined;
      version.hidden = true;
    }
  }

  async function openPack(name: string, bytes: Uint8Array, files: Uint8Array[]): Promise<void> {
    const before = pack;
    pack = { name, bytes, outfits: await readPackage(...files) };
    try {
      await openVersion(0);
    } catch (error) {
      pack = before;
      throw error;
    }
    versions.replaceChildren(...pack.outfits.map(({ label }, i) => element("option", { value: String(i) }, label)));
    version.hidden = pack.outfits.length < 2;
  }

  async function openVersion(index: number): Promise<void> {
    const { name, bytes, outfits } = pack!;
    const { figure, on, notes } = await outfits[index]!.load();
    load("outfit", { name, bytes, figure, notes }, on);
  }

  function load(slot: Slot, file: Loaded, on?: boolean[]): void {
    if (slot === "outfit") {
      const clothes = clothesOf(file.figure);
      if (clothes.length === 0) throw new Error("We found no clothes in this file.");
      parts.fill(clothes.map((i) => ({ label: file.figure.surfaces[i]!.name, on: on?.[i] ?? true })));
    }
    loaded.set(slot, file);
    preview();
  }

  /** Avatar en outfit los naast elkaar, voor het aantrekken. */
  function preview(): void {
    dressed = undefined;
    for (const [place, { figure }] of loaded) {
      const surfaces = place === "avatar" ? figure.surfaces : worn(figure).surfaces.filter(isClothes);
      viewer.show(place, figure, [{ surfaces, materials: figure.materials }]);
    }
    keep.host.hidden = poses.hidden = download.hidden = true;
    result.textContent = "";
    dress.disabled = loaded.size < 2 || !parts.on.includes(true);
  }
}
