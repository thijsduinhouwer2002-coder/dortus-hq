import { expect, test } from "vitest";
import { isUnlocked, unlock } from "./unlock";

test("de download gaat pas open met de goede code", () => {
  expect(isUnlocked()).toBe(false);
  for (const wrong of ["", " ", "TEST", "test-2025"]) expect(unlock(wrong)).toBe(false);
  expect(isUnlocked()).toBe(false);
  expect(unlock(" test-2026 ")).toBe(true);
  expect(isUnlocked()).toBe(true);
});
