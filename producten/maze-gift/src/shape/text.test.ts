import { beforeAll, expect, test } from "vitest";
import { checkModel } from "../check";
import { defaultValues, type Part } from "../model";
import { glyphs } from "./font";
import { COVER, maxMessage, maxName, mazeGift, ready, unsupported } from "./index";

const empty = { name: "", message: "" };
const start = defaultValues(mazeGift(empty));

beforeAll(() => ready);

function build(name: string, message: string, change = {}): Part {
  const model = mazeGift({ name, message }).build({ ...start, ...change });
  const wrong = checkModel(model).issues.map((issue) => issue.message);
  expect(wrong, `${name} / ${message}`).toEqual([]);
  return model.parts.find((part) => part.name === COVER)!;
}

const names = [
  "Emma", "Jo", "I", ".", "Maximiliaan van Dijk", "Jean-Pierre O'Neill", "Zoë & Łukasz", "Đặng Thị Ngọc", "Нина Щербакова",
  "1234567890", "iiiiiiiiiiiiiiiiiiii", "@#%&*{}[]", "ÅÆŒßÞ€", "____", "A♥B", "“Bo”", "%%%%%%",
];

test.each(names)('"%s" geeft een goed printbestand', { timeout: 60_000 }, (name) => {
  for (const size of [36, 60]) for (const gap of [0.3, 0.6]) build(name, name, { size, gap });
});

test("een lange boodschap past, ook over meer regels", () => {
  build("", "Happy birthday to the best dad ever ♥");
  build("", "Gefeliciteerd met je verjaardag!");
});

test("lege tekst mag, en spaties tellen als leeg", () => {
  const plain = build("", "");
  expect(build("   ", "\n\t")).toEqual(plain);
  expect(build("\u200b", "\ufe0f")).toEqual(plain);
});

test("spaties en onzichtbare tekens maken niets uit", () => {
  expect(build("  Anna   Bo ", "")).toEqual(build("Anna Bo", ""));
  expect(build("Zoe\u0308", "❤\ufe0f")).toEqual(build("Zoë", "♥"));
});

test("naam en boodschap komen echt op de deksel", () => {
  const plain = build("", ""), named = build("Emma", ""), engraved = build("", "Emma");
  expect(volume(named)).toBeGreaterThan(volume(plain) + 50);
  expect(volume(engraved)).toBeLessThan(volume(plain) - 50);
});

test("wat niet kan, geeft een duidelijke zin", () => {
  const attempt = (name: string, message = "", change = {}) => () => mazeGift({ name, message }).build({ ...start, ...change });
  expect(attempt("Emma 😀")).toThrow('Sorry, "😀" can\'t be printed. Please leave it out.');
  expect(attempt("愛")).toThrow("can't be printed");
  expect(attempt("محمد")).toThrow("can't be printed");
  expect(attempt("constructor")).not.toThrow();
  expect(attempt("a".repeat(maxName + 1))).toThrow(`keep the name to ${maxName} characters`);
  expect(attempt("", "a ".repeat(maxMessage))).toThrow(`keep the message to ${maxMessage} characters`);
  expect(attempt("W".repeat(maxName), "", { size: 30 })).toThrow("This name is too long for this box");
  expect(attempt("", "W".repeat(maxMessage))).toThrow("This message is too long for this lid");
});

test("elk teken van het lettertype geeft een dicht onderdeel", { timeout: 120_000 }, () => {
  const letters = Object.keys(glyphs).filter((letter) => letter.normalize("NFC") === letter && letter.trim() !== "");
  const wrong: string[] = [];
  // Vier op een deksel: genoeg om ze allemaal te zien zonder dat het lang duurt.
  for (let i = 0; i < letters.length; i += 4) {
    const name = letters.slice(i, i + 4).join("");
    const model = mazeGift({ name, message: "" }).build({ ...start, height: 40 });
    for (const issue of checkModel({ parts: model.parts.filter((part) => part.name === COVER) }).issues) wrong.push(`${name}: ${issue.message}`);
  }
  expect(wrong).toEqual([]);
});

test("accenten, ß, streepje en apostrof vallen niet weg", { timeout: 60_000 }, () => {
  // Elk paar verschilt alleen in het accent of leesteken, dus de deksel moet ook verschillen.
  const pairs = [["Zoë", "Zoe"], ["José", "Jose"], ["Groß", "Gro"], ["Anne-Fleur", "AnneFleur"], ["D'Arcy", "DArcy"], ["D’Arcy", "DArcy"], ["Łukasz", "Lukasz"], ["Çağla", "Cagla"]] as const;
  for (const [full, stripped] of pairs) {
    expect(unsupported(full)).toEqual([]);
    expect(volume(build(full, "")), full).not.toBeCloseTo(volume(build(stripped, "")), 0);
    expect(volume(build("", full)), full).not.toBeCloseTo(volume(build("", stripped)), 0);
  }
});

test("de lijst met tekens die niet kunnen klopt", () => {
  expect(unsupported("Zoë 😀 愛愛 José")).toEqual(["😀", "愛"]);
  expect(unsupported("")).toEqual([]);
});

function volume({ positions: p, indices }: Part): number {
  let sum = 0;
  for (let t = 0; t < indices.length; t += 3) {
    const [a, b, c] = [indices[t]! * 3, indices[t + 1]! * 3, indices[t + 2]! * 3] as [number, number, number];
    sum += p[a]! * (p[b + 1]! * p[c + 2]! - p[b + 2]! * p[c + 1]!)
      - p[a + 1]! * (p[b]! * p[c + 2]! - p[b + 2]! * p[c]!)
      + p[a + 2]! * (p[b]! * p[c + 1]! - p[b + 1]! * p[c]!);
  }
  return sum / 6;
}
