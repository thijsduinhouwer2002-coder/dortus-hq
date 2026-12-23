import type { Material, Picture, Toon } from "../model";
import type { Appender, Json } from "./glb";

/** Voor stof die zelf niets over schaduw zegt: de schaduwkant is iets donkerder dan de lichte kant. */
const plainToon = ({ color: [r, g, b], image }: Material): Toon => ({ shade: [r * 0.6, g * 0.6, b * 0.6], shadeImage: image, shift: -0.05, toony: 0.9 });

const REPEAT_LINEAR = { magFilter: 9729, minFilter: 9987, wrapS: 10497, wrapT: 10497 };

/** Voegt een stof toe die in VRM 0 en VRM 1 als tekenfilmstof (MToon) wordt getoond, en elders als gewone stof. */
export function addMaterial(json: Json, out: Appender, material: Material, name: string, version: 0 | 1): number {
  const toon = material.toon ?? plainToon(material);
  const texture = material.image && addTexture(out, material.image, name);
  // Vaak is het schaduwplaatje hetzelfde als het gewone. Dan hoeft het maar een keer in het bestand.
  const shadeTexture = toon.shadeImage && material.image && same(toon.shadeImage, material.image) ? texture : toon.shadeImage && addTexture(out, toon.shadeImage, `${name} shade`);
  const base = texture === undefined ? {} : { baseColorTexture: { index: texture } };
  const [r, g, b, a] = material.color;
  const item: Json = {
    name,
    pbrMetallicRoughness: { ...base, baseColorFactor: [r, g, b, a], metallicFactor: 0, roughnessFactor: 0.9 },
    alphaMode: material.alpha.toUpperCase(),
    ...(material.alpha === "mask" && { alphaCutoff: 0.5 }),
    doubleSided: material.doubleSided,
    extensions: { KHR_materials_unlit: {} },
  };
  use(json, "KHR_materials_unlit");

  if (version === 1) {
    use(json, "VRMC_materials_mtoon");
    item.extensions.VRMC_materials_mtoon = {
      specVersion: "1.0",
      transparentWithZWrite: false,
      renderQueueOffsetNumber: 0,
      shadeColorFactor: toon.shade,
      ...(shadeTexture !== undefined && { shadeMultiplyTexture: { index: shadeTexture } }),
      shadingShiftFactor: toon.shift,
      shadingToonyFactor: toon.toony,
      giEqualizationFactor: 0.9,
      ...(toon.outline
        ? { outlineWidthMode: "worldCoordinates", outlineWidthFactor: toon.outline.width, outlineColorFactor: toon.outline.color, outlineLightingMixFactor: 1 }
        : { outlineWidthMode: "none" }),
    };
  }

  const index = out.push("materials", item);
  if (version === 0) {
    // VRM 0 zoekt de stof op met hetzelfde nummer als in de gewone lijst, dus die twee moeten gelijk lopen.
    const list: Json[] = (json.extensions.VRM.materialProperties ??= []);
    if (list.length !== index) throw new Error("The material list in this VRM file is damaged.");
    list.push(mtoon0(material, name, toon, texture, shadeTexture));
  }
  return index;
}

function mtoon0(material: Material, name: string, toon: Toon, texture?: number, shadeTexture?: number): Json {
  const mode = { opaque: 0, mask: 1, blend: 2 }[material.alpha];
  const { shift, sharp } = shading0(toon);
  const blend = material.alpha === "blend";
  return {
    name,
    shader: "VRM/MToon",
    renderQueue: [2000, 2450, 3000][mode],
    floatProperties: {
      _Cutoff: 0.5,
      _BumpScale: 1,
      _ReceiveShadowRate: 1,
      _ShadingGradeRate: 1,
      _ShadeShift: shift,
      _ShadeToony: sharp,
      _LightColorAttenuation: 0,
      _IndirectLightIntensity: 0.1,
      _OutlineWidth: (toon.outline?.width ?? 0) * 100,
      _OutlineScaledMaxDistance: 1,
      _OutlineLightingMix: 1,
      _DebugMode: 0,
      _BlendMode: mode,
      _OutlineWidthMode: toon.outline ? 1 : 0,
      _OutlineColorMode: 0,
      _CullMode: material.doubleSided ? 0 : 2,
      _OutlineCullMode: 1,
      _SrcBlend: blend ? 5 : 1,
      _DstBlend: blend ? 10 : 0,
      _ZWrite: blend ? 0 : 1,
    },
    vectorProperties: {
      _Color: [...material.color.slice(0, 3).map(toGamma), material.color[3]],
      _ShadeColor: [...toon.shade.map(toGamma), 1],
      _MainTex: [0, 0, 1, 1],
      _ShadeTexture: [0, 0, 1, 1],
      _EmissionColor: [0, 0, 0, 1],
      _OutlineColor: [...(toon.outline?.color ?? [0, 0, 0]).map(toGamma), 1],
    },
    textureProperties: { ...(texture !== undefined && { _MainTex: texture }), ...(shadeTexture !== undefined && { _ShadeTexture: shadeTexture }) },
    keywordMap: {
      ...(toon.outline && { MTOON_OUTLINE_WIDTH_WORLD: true, MTOON_OUTLINE_COLOR_FIXED: true }),
      ...(material.alpha === "mask" && { _ALPHATEST_ON: true }), ...(blend && { _ALPHABLEND_ON: true }),
    },
    tagMap: { RenderType: ["Opaque", "TransparentCutout", "Transparent"][mode] },
  };
}

function addTexture(out: Appender, image: Picture, name: string): number {
  if (image.mime !== "image/png" && image.mime !== "image/jpeg") throw new Error(`The picture of "${name}" is not a PNG or JPG.`);
  const source = out.push("images", { name, mimeType: image.mime, bufferView: out.view(image.data) });
  const sampler = out.push("samplers", { ...REPEAT_LINEAR });
  return out.push("textures", { name, sampler, source });
}

/** VRM 0 rekent de schaduwgrens anders uit. Dit is de omgekeerde som van het inlezen. */
function shading0({ shift, toony }: Toon) {
  const old = clamp(-shift - (1 - toony), -1, 1);
  const part = 0.5 + 0.5 * old;
  return { shift: old, sharp: part < 1 ? clamp((toony - part) / (1 - part), 0, 1) : 1 };
}

const clamp = (value: number, low: number, high: number) => Math.min(high, Math.max(low, value));

const same = (a: Picture, b: Picture) => a.data.length === b.data.length && a.data.every((byte, i) => byte === b.data[i]);

/** VRM 0 bewaart kleuren zoals ze op het scherm staan, glTF bewaart de hoeveelheid licht. */
const toGamma = (value: number) => (value <= 0.0031308 ? value * 12.92 : 1.055 * value ** (1 / 2.4) - 0.055);

function use(json: Json, extension: string) {
  const used: string[] = (json.extensionsUsed ??= []);
  if (!used.includes(extension)) used.push(extension);
}
