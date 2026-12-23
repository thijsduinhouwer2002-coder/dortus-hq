import { missingBones, readFigure } from "../load";
import type { Figure } from "../model";
import { Viewer, type Slot } from "./viewer";

function element<K extends keyof HTMLElementTagNameMap>(
  tag: K, props: Partial<HTMLElementTagNameMap[K]> = {}, ...children: (Node | string)[]
): HTMLElementTagNameMap[K] {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}

const TEXT: Record<Slot, { label: string; hint: string }> = {
  avatar: { label: "Your avatar", hint: "VRM file" },
  outfit: { label: "The outfit", hint: "VRM, GLB or FBX file" },
};

export function startApp(host: HTMLElement): void {
  const stage = element("section", { className: "stage", ariaLabel: "3D preview" });
  const message = element("p", { className: "message", role: "alert" });
  const panel = element(
    "section", { className: "panel" },
    element("h1", {}, "Dress My Avatar"),
    element("p", { className: "lead" }, "Test version. Your files stay on this device."),
    picker("avatar"), picker("outfit"), message,
  );
  host.append(stage, panel);
  const viewer = new Viewer(stage);

  function picker(slot: Slot): HTMLElement {
    const { label, hint } = TEXT[slot];
    const status = element("span", { className: "status" }, hint);
    const input = element("input", { type: "file", accept: ".vrm,.glb,.fbx", ariaLabel: label });
    const box = element("label", { className: "drop" }, element("strong", {}, label), status, input);
    const take = async (file?: File) => {
      if (!file) return;
      message.textContent = "";
      status.textContent = "Reading the file";
      try {
        const figure = readFigure(new Uint8Array(await file.arrayBuffer()), file.name);
        load(slot, figure);
        status.textContent = file.name;
      } catch (error) {
        console.error(error);
        status.textContent = hint;
        message.textContent = error instanceof Error ? error.message : "This file could not be read.";
      }
    };
    input.addEventListener("change", () => void take(input.files?.[0]));
    box.addEventListener("dragover", (event) => event.preventDefault());
    box.addEventListener("drop", (event) => {
      event.preventDefault();
      void take(event.dataTransfer?.files[0]);
    });
    return box;
  }

  function load(slot: Slot, figure: Figure): void {
    if (slot === "avatar" && missingBones(figure).length > 0) {
      throw new Error("This avatar has no skeleton we recognise. Try a VRM file.");
    }
    const surfaces = slot === "avatar" ? figure.surfaces : figure.surfaces.filter((s) => s.kind === "clothes");
    if (surfaces.length === 0) throw new Error("We found no clothes in this file.");
    viewer.show(slot, figure, [{ surfaces, materials: figure.materials }]);
  }
}
