const PLAIN: Record<string, string> = { ø: "o", ł: "l", đ: "d", ð: "d", þ: "th", æ: "ae", œ: "oe", ß: "ss", ı: "i" };

/** Alleen gewone letters: sommige browsers gooien een bestandsnaam met accenten helemaal weg. */
export function fileName(name: string): string {
  const slug = name
    .toLowerCase()
    .normalize("NFD")
    .replace(/\p{M}/gu, "")
    .replace(/[^a-z0-9]/g, (sign) => PLAIN[sign] ?? "-")
    .replace(/-+/g, "-")
    .replace(/^-|-$/g, "");
  return slug ? `name-dragon-${slug}.stl` : "name-dragon.stl";
}
