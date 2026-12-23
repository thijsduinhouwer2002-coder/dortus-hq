import { readGlb } from "./glb";

/**
 * Wat de maker van een avatar of kledingstuk zelf in het bestand heeft gezet over aanpassen en delen.
 * Geeft een lege lijst als het mag, en ook als er niets in staat: een GLB of FBX zegt hier nooit iets over.
 */
export function permissionWarnings(file: Uint8Array, name: string): string[] {
  const magic = new DataView(file.buffer, file.byteOffset, file.byteLength);
  if (file.byteLength < 4 || magic.getUint32(0, true) !== 0x46546c67) return [];
  const { extensions } = readGlb(file).json;
  const warnings: string[] = [];

  const v1 = extensions?.VRMC_vrm?.meta;
  if (v1) {
    // Staat het er niet, dan geldt volgens VRM 1 het strengste.
    const change = v1.modification ?? "prohibited";
    if (change === "prohibited") warnings.push(`The maker of ${name} does not allow changes to it.`);
    else if (change === "allowModification") warnings.push(`You may change ${name}, but its maker does not allow sharing the changed version.`);
    if ((v1.avatarPermission ?? "onlyAuthor") === "onlyAuthor") warnings.push(`Only the maker of ${name} may use it as an avatar.`);
    if (v1.creditNotation !== "unnecessary") warnings.push(`Please credit the maker of ${name}: ${(v1.authors ?? []).join(", ")}`);
    return warnings;
  }

  const v0 = extensions?.VRM?.meta;
  if (v0) {
    if (v0.licenseName === "Redistribution_Prohibited") warnings.push(`The maker of ${name} does not allow sharing it.`);
    if (/_ND$/.test(v0.licenseName ?? "")) warnings.push(`The maker of ${name} does not allow sharing a changed version.`);
    if (v0.allowedUserName === "OnlyAuthor") warnings.push(`Only the maker of ${name} may use it as an avatar.`);
    if (/^CC_BY/.test(v0.licenseName ?? "")) warnings.push(`Please credit the maker of ${name}${v0.author ? `: ${v0.author}` : ""}`);
  }
  return warnings;
}
