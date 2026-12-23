import type { Material, Picture, Toon } from "../model";
import { LILTOON } from "./liltoon";
import { type Node, listOf, readDocuments, reference } from "./unity-yaml";

type Color = [number, number, number];
type FindPicture = (guid: string) => Promise<Picture | undefined>;

const linear = (v: number) => (v <= 0.04045 ? Math.max(0, v) / 12.92 : ((v + 0.055) / 1.055) ** 2.4);
const clamp = (v: number) => Math.min(1, Math.max(0, v));

/**
 * Zet een materiaal van Unity om. lilToon en Poiyomi rekenen de schaduw bijna gelijk uit; andere stoffen
 * krijgen alleen hun kleur en plaatje. Glans, patronen en kleurbewerking gaan niet mee.
 */
export async function readMaterial(source: string, findPicture: FindPicture): Promise<Material> {
  const body = readDocuments(source, ["21"])[0]?.body ?? {};
  const saved = body.m_SavedProperties ?? {};
  // Unity schrijft een lijst met per regel één naam, oudere versies een gewone lijst met namen.
  const table = (value: unknown): Node => (Array.isArray(value) ? Object.assign({}, ...value) : (value as Node) ?? {});
  const floats = { ...table(saved.m_Floats), ...table(saved.m_Ints) }, colors = table(saved.m_Colors), textures = table(saved.m_TexEnvs);
  const number = (name: string, other: number) => {
    const value = Number.parseFloat(floats[name]);
    return Number.isFinite(value) ? value : other;
  };
  const color = (name: string, other: [number, number, number, number]) => {
    const value = colors[name];
    return value ? (["r", "g", "b", "a"].map((k, i) => Number.parseFloat(value[k] ?? other[i])) as typeof other) : other;
  };
  const picture = async (name: string) => {
    const guid = reference(textures[name]?.m_Texture)?.guid;
    return guid ? findPicture(guid) : undefined;
  };

  const shader = LILTOON[reference(body.m_Shader)?.guid ?? ""];
  const isLil = shader !== undefined || "_lilToonVersion" in floats || "_ShadowColorTex" in textures;
  const isPoiyomi = !isLil && ("_ShadingEnabled" in floats || "_LightingMode" in floats);

  const base = color("_Color", color("_BaseColor", [1, 1, 1, 1]));
  const rgb = base.slice(0, 3).map((v) => clamp(linear(v))) as Color;
  const image = (await picture("_MainTex")) ?? (await picture("_BaseMap"));
  return {
    name: body.m_Name ?? "Material", color: [...rgb, clamp(base[3])], image,
    alpha: shader?.alpha ?? alphaOf(body, number, isLil), doubleSided: number("_Cull", number("_CullMode", 2)) === 0,
    toon: isLil || isPoiyomi ? await toonOf() : undefined,
  };

  async function toonOf(): Promise<Toon> {
    const shaded = isLil ? number("_UseShadow", 0) === 1 : number("_ShadingEnabled", 1) === 1 && [0, 1].includes(number("_LightingMode", 5));
    const outlined = shader?.outline ?? (isLil ? number("_UseOutline", 0) === 1 : number("_EnableOutlines", 0) === 1);
    const ramp = isPoiyomi && number("_LightingMode", 5) === 0;
    const tint = ramp ? color("_LightingShadowColor", [1, 1, 1, 1]) : color("_ShadowColor", [0.82, 0.76, 0.85, 1]);
    const strength = shaded ? clamp(number("_ShadowStrength", 1)) : 0;
    const border = ramp ? 0.5 : number("_ShadowBorder", 0.5), blur = ramp ? 0.1 : number("_ShadowBlur", 0.1);
    const line = isLil ? color("_OutlineColor", [0.6, 0.56, 0.73, 1]) : color("_LineColor", [0.79, 0.77, 0.87, 1]);
    // Beide geven de dikte in centimeters.
    const width = (isLil ? number("_OutlineWidth", 0.08) : number("_LineWidth", 1)) * 0.01;
    return {
      shade: rgb.map((v, i) => clamp(v * (1 + (linear(tint[i]!) - 1) * strength))) as Color,
      shadeImage: image,
      // De grens ligt daar op een schaal van 0 tot 1, in VRM van -1 tot 1.
      shift: shaded ? 1 - 2 * border : 1, toony: clamp(1 - blur),
      outline: outlined && width > 0 ? { width, color: line.slice(0, 3).map((v) => clamp(linear(v))) as Color } : undefined,
    };
  }
}

function alphaOf(body: Node, number: (name: string, other: number) => number, isLil: boolean): Material["alpha"] {
  const kind = listOf(body.stringTagMap).concat(body.stringTagMap ?? []).find((tag) => tag?.RenderType)?.RenderType;
  if (/cutout/i.test(kind ?? "")) return "mask";
  if (/transparent|fade/i.test(kind ?? "")) return "blend";
  const mode = number(isLil ? "_TransparentMode" : "_Mode", 0);
  if (mode === 1 || (!isLil && mode === 9)) return "mask";
  if (mode > 1) return "blend";
  const queue = Number(body.m_CustomRenderQueue ?? -1);
  return queue >= 3000 ? "blend" : queue >= 2450 ? "mask" : "opaque";
}
