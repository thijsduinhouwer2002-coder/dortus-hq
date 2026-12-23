import { expect, test } from "vitest";
import { Route } from "./path";

const steps = [
  { turn: 0, lift: 0 },
  { turn: 1, lift: 0 },
  { turn: 1, lift: 10 },
];

test("route begint dicht, eindigt los en loopt gelijkmatig", () => {
  const route = new Route(steps, 10);
  expect(route.length).toBe(20);
  expect(route.pose(0)).toEqual({ turn: 0, lift: 0 });
  expect(route.pose(0.25)).toEqual({ turn: 0.5, lift: 0 });
  expect(route.pose(0.5)).toEqual({ turn: 1, lift: 0 });
  expect(route.pose(0.75)).toEqual({ turn: 1, lift: 5 });
  expect(route.pose(1)).toEqual({ turn: 1, lift: 10 });
  expect(route.pose(3)).toEqual({ turn: 1, lift: 10 });
});

test("route zonder lengte blijft staan", () => {
  expect(new Route([{ turn: 2, lift: 3 }], 10).pose(0.5)).toEqual({ turn: 2, lift: 3 });
});
