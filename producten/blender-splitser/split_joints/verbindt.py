"""Clean cuts asks: do the chosen pins, magnets or rods fit on this cut? The answer comes from the real planner
(verbind_3d.plan_alles), so what is promised here is what Split makes. Review of 25 dec 2026: a neck is a small cut,
but when no pin fits there the buyer has to glue."""
from . import plan, verbind_3d

W_LEEG = 1.0      # a cut face between two cells without any connector, as bad as one loose chunk
W_ENKEL = 0.15    # one connector where the face is big enough for two or more
MAX_VLAKKEN = 800  # cut faces to try in one plan; a model with 40 parts asked for 4,700 and took minutes
KLEIN_MM2 = 20.0  # a face this small never holds a connector, and hardly holds glue


class Verbindt:
    def __init__(self, punten, tri, opties):
        self.punten, self.tri, self.opties = punten, tri, opties
        self.lo, self.hi = tuple(punten.min(axis=0)), tuple(punten.max(axis=0))
        self.pl = verbind_3d.Plaatser(punten, tri, opties)
        self.bekend = {}
        self.geteld = 0  # cut faces tried so far

    def vlak(self, grenzen, as_, t):
        """[(area in mm2, connectors, the two cells, places of the connectors)] per face on cut t (1..) of this axis."""
        g = [[round(p, 3) for p in r] for r in grenzen]
        s = (as_, tuple(g[as_][max(0, t - 2):t + 1]), t == 1, t == len(g[as_]), *(tuple(g[a]) for a in range(3) if a != as_))
        if s not in self.bekend:
            lijst, vol = plan.cellen(self.lo, self.hi, [(a, p) for a in range(3) for p in grenzen[a]])
            cellen = {ijk: (mn, mx) for ijk, mn, mx in lijst}
            telling = []
            self.pl.gaten = {}
            verbind_3d.plan_alles(self.punten, self.tri, cellen, {k: i + 1 for i, k in enumerate(cellen)}, vol, self.opties,
                                  False, alleen=(as_, t), pl=self.pl, telling=telling)
            self.bekend[s] = telling
            self.geteld += len(telling)
        return self.bekend[s]

    def prijs(self, grenzen, genoeg=float("inf")):
        """What the cuts cost in connectors that do not fit. grenzen: per axis the sorted cut positions. Stops as
        soon as the price reaches genoeg: then this choice has lost already. After MAX_VLAKKEN faces every new choice
        loses, so the cuts stay at the best places found so far."""
        if genoeg < float("inf") and self.geteld > MAX_VLAKKEN:
            return genoeg
        som = 0.0
        for as_ in range(3):
            for t in range(1, len(grenzen[as_]) + 1):
                if som >= genoeg:
                    return som
                som += self.prijs_vlak(self.vlak(grenzen, as_, t))
        return som

    def prijs_vlak(self, vlakken):
        """The same price for the faces of one cut (vlak)."""
        return sum(W_LEEG if n == 0 else W_ENKEL if n == 1 and opp >= 36.0 * self.opties["pen_d"] ** 2 else 0.0
                   for opp, n, *_ in vlakken if opp >= KLEIN_MM2)

    def aantal(self, grenzen):
        """(connectors on all cuts together, cut faces without any)."""
        alle = [x for a in range(3) for t in range(1, len(grenzen[a]) + 1) for x in self.vlak(grenzen, a, t)]
        return sum(n for _opp, n, *_ in alle), sum(1 for opp, n, *_ in alle if n == 0 and opp >= KLEIN_MM2)
