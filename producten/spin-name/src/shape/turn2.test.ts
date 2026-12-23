import { beforeAll, expect, test } from "vitest";
import { ready } from "./index";
import { NAMES, checkFullTurn } from "./testing";

beforeAll(() => ready);

test.each(NAMES.filter((_, i) => i % 3 === 1))("%s is dicht en blijft een hele draai lang vrij, per graad", { timeout: 600_000 }, checkFullTurn);
