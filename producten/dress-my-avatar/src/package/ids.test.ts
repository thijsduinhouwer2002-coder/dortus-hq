import { expect, test } from "vitest";
import { meshId, objectId, partId, xxh64 } from "./ids";

const hex = (text: string) => xxh64(new TextEncoder().encode(text)).toString(16);

test("xxHash64 geeft de bekende uitkomsten", () => {
  expect(hex("")).toBe("ef46db3751d8e999");
  expect(hex("a")).toBe("d24ec4f1a98c6e5b");
  expect(hex("Nobody inspects the spammish repetition")).toBe("fbcea83c8a378bf1");
});

// Uit SCDefaultAnimation.prefab en shape keys.fbx.meta van bdunderscore/modular-avatar (MIT).
test("getallen zijn gelijk aan die van Unity zelf", () => {
  expect(objectId("")).toBe("919132149155446097");
  expect(partId("Transform", "")).toBe("-8679921383154817045");
  expect(partId("SkinnedMeshRenderer", "")).toBe("-3887185075125053422");
  expect(meshId("barrel")).not.toBe(meshId("Barrel"));
});
