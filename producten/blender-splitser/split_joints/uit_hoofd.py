"""Out of the head: another plan for a figure whose cuts go through its head (hoofd.py finds the head).

All cuts move together, because beside a head the cut goes through a thin arm, and then the pins have to come from a
better place for the other cuts. Uses the voxel model of schoon.py and the pin planner through verbindt.py. No bpy."""
import numpy as np

from . import hoofd as kop
from . import schoon
from .printers import past

# only for a plan that goes through the head (plan.maak, om_hoofd); a joint to glue costs verbindt.W_LEEG = 1.0
W_KOP = 6.0         # a cut through the head
W_ZOEK = 100.0      # the same while searching: first out of the head, then see whether it was worth it
W_GEEN = 20.0       # no connector left at all where the old plan had some: never worth it, but fine on the way to a better plan
W_LOS = 2.5         # a part that holds no connector at all: it only hangs on glue
W_MEER = 0.5        # one cut more than the old plan
W_ZONDER = 1.5      # a cut without any connector, on top of its joints to glue
W_PEN = 0.15        # every connector less than the plan through the head had: a chest holds more than an arm needs
W_DUN = 3.0         # a part that is only a sliver, on top of W_STUK
W_STUK, W_SNEDE = 1.0, 0.3  # a part more, the cut area (the whole of the old plan is 1.0)
PLEKKEN, PROEVEN, BUNDEL = 13, 3, 2  # places per cut, how many of them get the whole price, plans kept
PROEFSNEDEN, ANDERS_MM = 3, 4.0  # cut this many plans for real at most; plans closer than this count as the same
RAND_MM = 0.5       # look this far on both sides of the chosen place (van_de_rand)
MAX_GETELD = 1000   # cut faces to try from one start, so a model with many cuts does not take minutes


def prijs_pennen(verbindt, grenzen, ref, genoeg=float("inf")):
    """What this choice costs in connectors: joints to glue, cuts that hold none at all, and fewer than ref had.
    Stops as soon as the price reaches genoeg: then this choice has lost already."""
    som, n = 0.0, 0
    for as_ in range(3):
        for t in range(1, len(grenzen[as_]) + 1):
            hier = verbindt.vlak(grenzen, as_, t)
            som += verbindt.prijs_vlak(hier) + W_ZONDER * (not any(k for _opp, k, *_ in hier))
            n += sum(k for _opp, k, *_ in hier)
            if som >= genoeg:
                return som
    return som + W_PEN * max(ref - n, 0) + W_GEEN * (n == 0 < ref)


def kaal(verbindt, grenzen):
    """How many cuts hold no connector at all."""
    return sum(1 for a in range(3) for t in range(1, len(grenzen[a]) + 1)
               if not any(x[1] for x in verbindt.vlak(grenzen, a, t)))


def zoek(punten, driehoeken, oud, starts, bed, hoofd, verbindt=None, schillen=False, proef=None,
         slechter=None):
    """The plan goes through the head: looks for one that does not, and that holds together just as well.

    All cuts move, not only the one through the head: beside a head the cut goes through a thin arm, and then the pins
    have to come from a better place for the other cuts. oud: the plan (plan.maak) that goes through the head.
    starts: plans to start from, the same number of cuts and one more. The price counts the head, joints without a
    connector (verbindt), slivers and extra parts, all compared with oud. proef and slechter (proefsplitsing.py): the best
    plans are cut for real, and the first one that is no worse than oud wins. Returns (start, positions per axis in mm),
    or None when oud is the best there is."""
    lo, hi = oud["lo"], oud["hi"]
    m = schoon.Model(punten, driehoeken)
    if m.n == 0:
        return None

    def tel(g):
        """(parts, how many of them are slivers). Loose shells stay together per cell; otherwise every chunk is a part."""
        return m.cellen(g) if schillen else m.brokken(g)

    def rooster(uit):
        return [sorted(p for a, p in uit["snedes"] if a == as_) for as_ in range(3)]

    eerst = rooster(oud)
    ref_stuk, ref_dun = tel(eerst)
    ref_vlak = max(sum(m.vlak[a][m.laag(a, p)] for a in range(3) for p in eerst[a]), m.h ** 2)

    def zonder(g):
        """Parts without any connector."""
        return m.zonder(g, [(a, p) for a in range(3) for t in range(1, len(g[a]) + 1)
                            for _opp, _n, _cel, plekken in verbindt.vlak(g, a, t) for p in plekken], schillen)

    ref_pen, ref_los = (verbindt.aantal(eerst)[0], zonder(eerst)) if verbindt is not None else (0, 0)
    bekend = {}

    def raak(g):
        """How many cuts go through the head."""
        return sum(kop.raakt(hoofd, a, p) for a in range(3) for p in g[a])

    def vorm(g):
        """The quick part of the price: the head, slivers, parts, cuts and cut area."""
        stuk, dun = tel(g)
        return (W_ZOEK * raak(g) + W_DUN * max(dun - ref_dun, 0) + W_STUK * max(stuk - ref_stuk, 0)
                + W_MEER * max(sum(map(len, g)) - sum(map(len, eerst)), 0)
                + W_SNEDE * sum(m.vlak[a][m.laag(a, p)] for a in range(3) for p in g[a]) / ref_vlak)

    def prijs(g, genoeg=float("inf")):
        """The whole price, or something above genoeg as soon as it is sure to end there."""
        s = tuple(tuple(round(p, 3) for p in r) for r in g)
        if s not in bekend or (not bekend[s][1] and bekend[s][0] < genoeg):
            p = vorm(g)
            if verbindt is not None and p < genoeg:
                p += prijs_pennen(verbindt, g, ref_pen, genoeg - p)
                p += W_LOS * max(zonder(g) - ref_los, 0) if p < genoeg else 0.0
            bekend[s] = (p, p < genoeg)
        return bekend[s][0]

    def eigen(g, as_, t):
        """The connector price of one cut, a bit cheaper for every connector it holds."""
        if verbindt is None:
            return 0.0
        hier = verbindt.vlak(g, as_, t)
        n = sum(k for _opp, k, *_ in hier)
        return verbindt.prijs_vlak(hier) + W_ZONDER * (n == 0) - W_PEN * n

    def daal(uit):
        """Coordinate search from one start: per cut the places in the room of the bed, first on the price of that
        cut alone, and the best few on the whole price. The second round looks closer around the best places."""
        lang = [r - schoon.SPELING_MM for r in schoon.ruimte(uit["cel"], uit["n"], bed)]
        bundel = [rooster(uit)]
        klaar = verbindt.geteld + MAX_GETELD if verbindt is not None else 0
        volgorde = [(a, j) for a in range(3) for j in range(len(bundel[0][a]))]
        volgorde.sort(key=lambda aj: not kop.raakt(hoofd, aj[0], bundel[0][aj[0]][aj[1]]))
        for ronde in range(2):
            breed = BUNDEL if ronde == 0 else 1
            for as_, j in volgorde:
                goed = [(prijs(g), g) for g in bundel[:breed]]
                for g in bundel[:breed]:
                    if verbindt is not None and verbindt.geteld > klaar:
                        return bundel[0]
                    van, tot = schoon._marge(g, as_, j, lo, hi, uit["cel"], lang)
                    if tot <= van:
                        continue
                    stap = (tot - van) / (PLEKKEN - 1)
                    plek = np.linspace(van, tot, PLEKKEN) if ronde == 0 else \
                        np.clip(g[as_][j] + stap * np.array([-0.67, -0.33, 0.33, 0.67]), van, tot)
                    kan = []
                    for p in plek:
                        proef = [list(r) for r in g]
                        proef[as_][j] = float(p)
                        kan.append((vorm(proef), proef))
                    kan = [(p + eigen(proef, as_, j + 1), proef) for p, proef in sorted(kan, key=lambda x: x[0]) if p < goed[-1][0]]
                    for _p, proef in sorted(kan, key=lambda x: x[0])[:PROEVEN]:
                        grens = goed[-1][0] if len(goed) == breed else float("inf")
                        p = prijs(proef, grens)
                        if p < grens and all(proef != g2 for _p2, g2 in goed):
                            goed = sorted(goed + [(p, proef)], key=lambda x: x[0])[:breed]
                bundel = [g for _p, g in goed]
        return bundel[0]

    def van_de_rand(g, uit):
        """A pin that fits here but not half a millimeter further can still be lost while cutting: then the cut moves
        the other way, when that costs nothing."""
        lang = [r - schoon.SPELING_MM for r in schoon.ruimte(uit["cel"], uit["n"], bed)]
        for as_, j in [(a, j) for a in range(3) for j in range(len(g[a]))] * 2:
            van, tot = schoon._marge(g, as_, j, lo, hi, uit["cel"], lang)
            buren = []
            for stap in (-RAND_MM, RAND_MM):
                buur = [list(r) for r in g]
                buur[as_][j] += stap
                buren.append((eigen(buur, as_, j + 1), buur, van <= buur[as_][j] <= tot))
            hier = eigen(g, as_, j + 1)
            for (slecht, _g, _k), (_p, ander, kan) in (buren, buren[::-1]):
                if slecht >= hier + 1.0 and kan and prijs(ander) <= prijs(g) + schoon.MIN_WINST:
                    g = ander
                    break
        return g

    def eind(g):
        """The price to compare the plans with. While searching the head costs more (W_ZOEK), or the search stays in it:
        beside the head there is often no pin until the other cuts have moved too."""
        if verbindt is not None and g is not eerst and (
                verbindt.aantal(g)[0] == 0 < ref_pen or kaal(verbindt, g) > kaal(verbindt, eerst) + 1):
            return float("inf")  # glue everywhere, or on two more cuts: never, the head is not worth that
        return prijs(g) - (W_ZOEK - W_KOP) * raak(g)

    kan = []
    for uit in starts:
        eerste = van_de_rand(daal(uit), uit)
        maten = [len(r) for r in eerste]
        for s in [tuple(map(tuple, eerste))] + [s for s, (_p, heel) in bekend.items() if heel and [len(r) for r in s] == maten]:
            g = [list(r) for r in s]
            grootste = [max(b - a for a, b in zip(r, r[1:])) for r in ([lo[a]] + g[a] + [hi[a]] for a in range(3))]
            if not raak(g) and past(grootste, bed):  # one cut through the face is as bad as two: then the old plan stays
                kan.append((eind(g), len(kan), uit, g))
    grens = eind(eerst) - schoon.MIN_WINST
    gedaan, ref = [], proef(eerst) if proef is not None else None
    for p, _nr, uit, g in sorted(kan, key=lambda x: x[:2]):
        if p >= grens or len(gedaan) == PROEFSNEDEN:
            break
        if any([len(r) for r in g] == [len(r) for r in d] and all(abs(x - y) < ANDERS_MM for r, q in zip(g, d) for x, y in zip(r, q))
               for d in gedaan):
            continue  # nearly the same as one that failed
        gedaan.append(g)
        if proef is None or not slechter(proef(g), ref):
            return uit, g
    return None
