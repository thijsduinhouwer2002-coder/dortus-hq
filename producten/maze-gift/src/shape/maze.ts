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

/** Per moeilijkheid: waar hij staat tussen de kortste en de langste weg, en hoe vaak je minstens terug omlaag moet. */
const LEVELS = [
  { place: 0, down: 1 },
  { place: 0.4, down: 2 },
  { place: 1, down: 3 },
];
/** Minder vaak van richting wisselen dan dit is geen puzzel. */
const TURNS = 4;

/**
 * Tussen elk paar vakjes loopt precies één weg, dus er is altijd één oplossing. Die gaat altijd ergens
 * terug omlaag. Wie alleen trekt en draait, krijgt het doosje dus niet per ongeluk open.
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
  const { place, down } = LEVELS[Math.min(3, Math.max(1, Math.round(difficulty))) - 1]!;
  // Bijna recht omhoog is geen puzzel.
  const shortest = rows + Math.ceil(columns / 2);
  const list = options.filter(({ solution }) =>
    solution.length >= shortest && countTurns(solution) >= TURNS && countDown(solution) >= LEVELS[0]!.down);
  // Vanaf de gekozen plek de eerste die vaak genoeg omlaag gaat, eerst langere wegen en dan kortere.
  const from = Math.round(place * (list.length - 1));
  const choice = [...list.slice(from), ...list.slice(0, Math.max(0, from)).reverse()].find(({ solution }) => countDown(solution) >= down);
  if (!choice) throw new Error("There is no room for a maze in this size. Make the box taller or wider.");
  return choice;
}

/** Hoe vaak de weg een rij terug omlaag gaat. */
export function countDown(solution: Cell[]): number {
  return solution.filter((cell, i) => i > 0 && cell.row < solution[i - 1]!.row).length;
}

/** Hoe vaak de weg van richting wisselt. */
export function countTurns(solution: Cell[]): number {
  const direction = (i: number) => `${solution[i]!.column - solution[i - 1]!.column},${solution[i]!.row - solution[i - 1]!.row}`;
  return solution.filter((_, i) => i > 1 && direction(i) !== direction(i - 1)).length;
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
