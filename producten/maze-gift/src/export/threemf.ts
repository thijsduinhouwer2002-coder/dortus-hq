import type { Exporter, Model } from "../model";
import { cleanModel, type CleanPart } from "./mesh";
import { zip } from "./zip";

/**
 * 3MF met een kleur per onderdeel, volgens de open 3MF-standaard.
 *
 * - De kleur staat in "m:colorgroup". Bambu Studio opent daar zelf een venster mee om de kleuren
 *   aan filament te koppelen. Elke kleur krijgt een eigen groep, omdat sommige programma's maar
 *   één kleur per groep onthouden.
 * - Alle onderdelen zitten samen in één object, zodat losse delen van een gewricht op hun plek blijven.
 * - Zet er geen Metadata/model_settings.config bij. Bambu Studio 2.9.2 ziet het bestand dan aan voor
 *   een eigen project, slaat het kleurvenster over en maakt alles één kleur.
 */
const CORE = "http://schemas.microsoft.com/3dmanufacturing/core/2015/02";
const MATERIAL = "http://schemas.microsoft.com/3dmanufacturing/material/2015/02";
const XML = '<?xml version="1.0" encoding="UTF-8"?>\n';

/** Midden van een printbed van 256 bij 256 mm. */
const BED_CENTER = 128;

const CONTENT_TYPES = `${XML}<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
 <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
 <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
</Types>
`;

const RELATIONSHIPS = `${XML}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
 <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>
`;

function escapeXml(text: string): string {
  return text
    .replace(/[\u0000-\u001f\ufffe\uffff]/g, " ")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

/** Getal zonder e-notatie, hooguit 5 cijfers achter de komma. */
function decimal(value: number): string {
  return Math.abs(value) < 1e-3 ? value.toFixed(5) : String(value);
}

type Numbered = CleanPart & { objectId: number; colorId: number };

function modelXml(parts: Numbered[], colors: string[], assemblyId: number): string {
  let minX = Infinity, minY = Infinity, minZ = Infinity, maxX = -Infinity, maxY = -Infinity;
  const lines = [
    `${XML}<model unit="millimeter" xml:lang="en-US" xmlns="${CORE}" xmlns:m="${MATERIAL}">`,
    " <resources>",
  ];
  colors.forEach((color, i) => {
    lines.push(`  <m:colorgroup id="${i + 1}"><m:color color="${color}"/></m:colorgroup>`);
  });

  for (const { name, objectId, colorId, positions: p, indices } of parts) {
    lines.push(`  <object id="${objectId}" type="model" name="${escapeXml(name)}" pid="${colorId}" pindex="0">`);
    lines.push("   <mesh>", "    <vertices>");
    for (let i = 0; i < p.length; i += 3) {
      const x = p[i]!, y = p[i + 1]!, z = p[i + 2]!;
      minX = Math.min(minX, x);
      maxX = Math.max(maxX, x);
      minY = Math.min(minY, y);
      maxY = Math.max(maxY, y);
      minZ = Math.min(minZ, z);
      lines.push(`     <vertex x="${decimal(x)}" y="${decimal(y)}" z="${decimal(z)}"/>`);
    }
    lines.push("    </vertices>", "    <triangles>");
    for (let t = 0; t < indices.length; t += 3) {
      lines.push(`     <triangle v1="${indices[t]}" v2="${indices[t + 1]}" v3="${indices[t + 2]}"/>`);
    }
    lines.push("    </triangles>", "   </mesh>", "  </object>");
  }

  const title = parts.length === 1 ? parts[0]!.name : "Model";
  lines.push(`  <object id="${assemblyId}" type="model" name="${escapeXml(title)}">`, "   <components>");
  for (const { objectId } of parts) lines.push(`    <component objectid="${objectId}"/>`);
  lines.push("   </components>", "  </object>", " </resources>");

  const move = [BED_CENTER - (minX + maxX) / 2, BED_CENTER - (minY + maxY) / 2, -minZ];
  const transform = `1 0 0 0 1 0 0 0 1 ${move.map((value) => decimal(Number(value.toFixed(5)))).join(" ")}`;
  lines.push(" <build>", `  <item objectid="${assemblyId}" transform="${transform}"/>`, " </build>", "</model>", "");
  return lines.join("\n");
}

export async function modelToThreeMf(model: Model): Promise<Blob> {
  const clean = cleanModel(model);
  const colors = [...new Set(clean.map((part) => part.color))];
  const parts = clean.map(
    (part, i): Numbered => ({ ...part, objectId: colors.length + 1 + i, colorId: colors.indexOf(part.color) + 1 }),
  );
  const assemblyId = colors.length + parts.length + 1;

  return zip(
    [
      { path: "[Content_Types].xml", text: CONTENT_TYPES },
      { path: "_rels/.rels", text: RELATIONSHIPS },
      { path: "3D/3dmodel.model", text: modelXml(parts, colors, assemblyId) },
    ],
    "model/3mf",
  );
}

export const threeMfExporter: Exporter = { label: "Download 3MF", extension: "3mf", export: modelToThreeMf };
