/** Een vakje van het doolhof. Kolommen lopen rond, rij 0 is onderaan. */
export type Cell = { column: number; row: number };

export type Maze = {
  columns: number;
  rows: number;
  /** Per vakje: is de weg naar de volgende kolom open? */
  right: boolean[];
  /** Per vakje: is de weg naar de rij erboven open? */
  up: boolean[];
  /** Kolom waar de pen begint, in rij 0. */
  start: number;
  /** Kolom waar de bovenste rij open is. */
  exit: number;
  /**
   * De enige weg van start tot uitgang. Kolommen tellen hier door als de weg rondgaat, dus -1 is
   * één stap links van kolom 0.
   */
  solution: Cell[];
};

const DRAWS = 6;

/**
 * Tussen elk paar vakjes loopt precies één weg, dus er is altijd één oplossing.
 * `difficulty` 1 kiest een korte weg, 3 de langste die er te vinden is.
 */
export function makeMaze(columns: number, rows: number, difficulty: number, seed: number): Maze {
  const random = dice(seed);
  const options: Maze[] = [];
  for (let i = 0; i < DRAWS; i++) {
    const open = carve(columns, rows, random);
    const routes = findRoutes(open, 0);
    for (let exit = 0; exit < columns; exit++) {
      options.push({ ...open, start: 0, exit, solution: routes((rows - 1) * columns + exit) });
    }
  }
  options.sort((a, b) => a.solution.length - b.solution.length);
  // Bijna recht omhoog is geen puzzel.
  const shortest = rows + Math.ceil(columns / 2);
  const puzzles = options.filter((option) => option.solution.length >= shortest);
  const list = puzzles.length > 0 ? puzzles : options;
  const place = [0, 0.4, 1][Math.min(3, Math.max(1, Math.round(difficulty))) - 1]!;
  return list[Math.round(place * (list.length - 1))]!;
}

type Open = Pick<Maze, "columns" | "rows" | "right" | "up">;

function carve(columns: number, rows: number, random: () => number): Open {
  const right = new Array<boolean>(columns * rows).fill(false);
  const up = new Array<boolean>(columns * rows).fill(false);
  const seen = new Array<boolean>(columns * rows).fill(false);
  const first = Math.floor(random() * columns * rows);
  seen[first] = true;
  const active = [first];
  while (active.length > 0) {
    // Meestal verder vanaf het laatste vakje: dat geeft lange gangen. Soms ergens anders, voor zijwegen.
    const pick = random() < 0.85 ? active.length - 1 : Math.floor(random() * active.length);
    const cell = active[pick]!;
    const choices = neighbours(columns, rows, cell).filter(({ to }) => !seen[to]);
    if (choices.length === 0) {
      active.splice(pick, 1);
      continue;
    }
    const { to, side } = choices[Math.floor(random() * choices.length)]!;
    if (side === "right") right[cell] = true;
    else if (side === "left") right[to] = true;
    else if (side === "up") up[cell] = true;
    else up[to] = true;
    seen[to] = true;
    active.push(to);
  }
  return { columns, rows, right, up };
}

type Side = "right" | "left" | "up" | "down";

function neighbours(columns: number, rows: number, cell: number): { to: number; side: Side }[] {
  const column = cell % columns, row = Math.floor(cell / columns);
  const list: { to: number; side: Side }[] = [
    { to: row * columns + ((column + 1) % columns), side: "right" },
    { to: row * columns + ((column + columns - 1) % columns), side: "left" },
  ];
  if (row + 1 < rows) list.push({ to: cell + columns, side: "up" });
  if (row > 0) list.push({ to: cell - columns, side: "down" });
  return list;
}

/** Kan de pen vanuit dit vakje die kant op? */
export function isOpen(maze: Open, cell: number, side: Side): boolean {
  const { columns } = maze;
  const column = cell % columns;
  if (side === "right") return maze.right[cell]!;
  if (side === "left") return maze.right[cell - column + ((column + columns - 1) % columns)]!;
  if (side === "up") return maze.up[cell]!;
  return cell >= columns && maze.up[cell - columns]!;
}

function findRoutes(open: Open, start: number): (to: number) => Cell[] {
  const { columns, rows } = open;
  const cameFrom = new Map<number, { from: number; cell: Cell }>();
  cameFrom.set(start, { from: -1, cell: { column: start, row: 0 } });
  // Een Map onthoudt de volgorde, dus wat er tijdens het lopen bij komt, wordt vanzelf ook bezocht.
  for (const [at, { cell }] of cameFrom) {
    for (const { to, side } of neighbours(columns, rows, at)) {
      if (cameFrom.has(to) || !isOpen(open, at, side)) continue;
      const column = cell.column + (side === "right" ? 1 : side === "left" ? -1 : 0);
      const row = cell.row + (side === "up" ? 1 : side === "down" ? -1 : 0);
      cameFrom.set(to, { from: at, cell: { column, row } });
    }
  }
  return (to) => {
    const route: Cell[] = [];
    for (let at = to; at !== -1; at = cameFrom.get(at)!.from) route.push(cameFrom.get(at)!.cell);
    return route.reverse();
  };
}

/** Toeval dat bij hetzelfde getal altijd hetzelfde uitpakt (mulberry32). */
function dice(seed: number): () => number {
  let state = Math.imul(seed, 0x9e3779b1) | 0;
  return () => {
    state = (state + 0x6d2b79f5) | 0;
    let t = Math.imul(state ^ (state >>> 15), 1 | state);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
