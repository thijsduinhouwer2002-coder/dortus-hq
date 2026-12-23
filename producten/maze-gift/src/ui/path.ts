export type Step = { turn: number; lift: number };

/** Loopt met gelijke snelheid over een route. `radius` maakt van draaien een afstand in millimeter. */
export class Route {
  private readonly at: number[] = [0];

  constructor(
    private readonly steps: Step[],
    radius: number,
  ) {
    for (let i = 1; i < steps.length; i++) {
      const a = steps[i - 1]!;
      const b = steps[i]!;
      this.at.push(this.at[i - 1]! + Math.hypot((b.turn - a.turn) * radius, b.lift - a.lift));
    }
  }

  get length(): number {
    return this.at.at(-1)!;
  }

  /** De stand op deel `t` van de route, van 0 (dicht) tot 1 (los). */
  pose(t: number): Step {
    const first = this.steps[0] ?? { turn: 0, lift: 0 };
    if (this.length === 0) return first;
    const goal = Math.min(1, Math.max(0, t)) * this.length;
    let i = 1;
    while (i < this.at.length - 1 && this.at[i]! < goal) i++;
    const a = this.steps[i - 1]!;
    const b = this.steps[i]!;
    const span = this.at[i]! - this.at[i - 1]!;
    const f = span === 0 ? 1 : (goal - this.at[i - 1]!) / span;
    return { turn: a.turn + (b.turn - a.turn) * f, lift: a.lift + (b.lift - a.lift) * f };
  }
}
