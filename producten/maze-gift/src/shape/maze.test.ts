import { expect, test } from "vitest";
import { countDown, countTurns, isOpen, makeMaze, type Maze } from "./maze";

const sizes: [columns: number, rows: number][] = [[16, 4], [17, 9], [20, 10], [25, 5], [31, 16]];

/** Alle verschillende routes van start naar uitgang, zonder een vakje twee keer te bezoeken. */
function countRoutes(maze: Maze): number {
  const { columns, rows } = maze;
  const target = (rows - 1) * columns + maze.exit;
  const seen = new Set<number>();
  const walk = (cell: number): number => {
    if (cell === target) return 1;
    seen.add(cell);
    const column = cell % columns, start = cell - column;
    let routes = 0;
    if (isOpen(maze, cell, "right")) routes += visit(start + ((column + 1) % columns));
    if (isOpen(maze, cell, "left")) routes += visit(start + ((column + columns - 1) % columns));
    if (isOpen(maze, cell, "up")) routes += visit(cell + columns);
    if (isOpen(maze, cell, "down")) routes += visit(cell - columns);
    seen.delete(cell);
    return routes;
  };
  const visit = (cell: number) => (seen.has(cell) ? 0 : walk(cell));
  return walk(maze.start);
}

test.each(sizes)("100 doolhoven van %i bij %i hebben elk precies één route", (columns, rows) => {
  for (let seed = 1; seed <= 100; seed++) {
    const maze = makeMaze(columns, rows, (seed % 3) + 1, seed);
    expect(countRoutes(maze), `seed ${seed}`).toBe(1);
  }
});

test.each(sizes)("de oplossing van %i bij %i loopt alleen door open gangen", (columns, rows) => {
  for (let seed = 1; seed <= 100; seed++) {
    const maze = makeMaze(columns, rows, (seed % 3) + 1, seed);
    const { solution } = maze;
    const wrap = (column: number) => ((column % columns) + columns) % columns;
    expect(solution[0]).toEqual({ column: maze.start, row: 0 });
    expect(solution.at(-1)!.row).toBe(rows - 1);
    expect(wrap(solution.at(-1)!.column)).toBe(maze.exit);
    for (let i = 1; i < solution.length; i++) {
      const from = solution[i - 1]!, to = solution[i]!;
      const across = to.column - from.column, along = to.row - from.row;
      expect(Math.abs(across) + Math.abs(along)).toBe(1);
      const side = across > 0 ? "right" : across < 0 ? "left" : along > 0 ? "up" : "down";
      expect(isOpen(maze, from.row * columns + wrap(from.column), side)).toBe(true);
    }
  }
});

test("moeilijker is een langere weg", () => {
  for (const [columns, rows] of sizes) {
    for (let seed = 1; seed <= 50; seed++) {
      const [easy, medium, hard] = [1, 2, 3].map((level) => makeMaze(columns, rows, level, seed).solution.length);
      expect(easy).toBeGreaterThan(rows);
      expect(medium).toBeGreaterThan(easy!);
      expect(hard).toBeGreaterThan(medium!);
    }
  }
});

test("hetzelfde nummer geeft hetzelfde doolhof, een ander nummer een ander", () => {
  expect(makeMaze(20, 10, 2, 7)).toEqual(makeMaze(20, 10, 2, 7));
  const different = new Set(Array.from({ length: 200 }, (_, seed) => JSON.stringify(makeMaze(20, 10, 2, seed))));
  expect(different.size).toBe(200);
});

test("alleen trekken en draaien is nooit genoeg: elke oplossing gaat ook omlaag", () => {
  for (const [columns, rows] of sizes) {
    for (let seed = 1; seed <= 200; seed++) {
      for (const [level, down] of [[1, 1], [2, 2], [3, 3]] as const) {
        const { solution } = makeMaze(columns, rows, level, seed);
        expect(countDown(solution), `${columns}x${rows}, level ${level}, seed ${seed}`).toBeGreaterThanOrEqual(down);
        expect(countTurns(solution)).toBeGreaterThanOrEqual(4);
      }
    }
  }
});
