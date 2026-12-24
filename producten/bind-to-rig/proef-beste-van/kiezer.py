"""E47: plafond en eerlijke toets van 'reken er een paar uit en kies zelf de beste'.
Regels worden afgesteld zonder de maker van het figuur waarop geteld wordt (een maker eruit per keer)."""
import itertools
import math
import random
from collections import Counter

import numpy as np

from laden import GRATIS, laad20, laad98, maat

L = laad98()
V, B, MIS = maat.vergelijk, maat.bruikbaar, maat.mislukt


def score(x):
    """Alleen voor het plafond (kent het goede antwoord): lager is dichter bij het origineel."""
    return (1e9,) if MIS(x) else (x["fout_pct"], x["rek_extra_pct"])


def orakel(r, ks):
    """Meeste onderlinge winst volgens maat.vergelijk, dan minst foute punten."""
    return max(ks, key=lambda k: (sum(V(r[k], r[j]) for j in ks), tuple(-s for s in score(r[k]))))


def orakel_bruikbaar(r, ks):
    return max(ks, key=lambda k: (B(r[k]), sum(V(r[k], r[j]) for j in ks), tuple(-s for s in score(r[k]))))


def tel(keuze, LL=L, tegen=GRATIS + ("cb",)):
    """keuze: lijst van gekozen naam per figuur."""
    d = {g: tuple(sum(V(f["r"][k], f["r"][g]) == v for f, k in zip(LL, keuze)) for v in (1, 0, -1)) for g in tegen}
    return sum(B(f["r"][k]) for f, k in zip(LL, keuze)), d


def toon(naam, keuze, LL=L, tegen=GRATIS + ("cb",)):
    b, d = tel(keuze, LL, tegen)
    print(f"{naam:46s} bruikbaar {b:2d} | " + " | ".join(f"{g[:7]} {'/'.join(map(str, t))}" for g, t in d.items()), "|", dict(Counter(keuze)))


print("figuren", len(L), "makers", len({f["maker"] for f in L}))
print("\n== los en plafond (winst/gelijk/verlies)")
for k in GRATIS + ("cb",):
    toon("altijd " + k, [k] * len(L))
SETS = (("cb", "splitsen"), ("cb", "voxelkopie"), ("cb", "voxelkopie", "splitsen"), ("cb", "voxelkopie", "splitsen", "automatisch"),
        ("cb", "voxelkopie", "splitsen", "surface_heat"))
for ks in SETS:
    toon("plafond dichtst " + "+".join(k[:5] for k in ks), [orakel(f["r"], ks) for f in L])
    toon("plafond bruikbaar " + "+".join(k[:5] for k in ks), [orakel_bruikbaar(f["r"], ks) for f in L])


# ------------------------------------------------------------------ kiesregels zonder het goede antwoord
def rek(x):
    return 1e9 if MIS(x) else x["rek_max_pct"]


def minrek(r, ks, extra=()):
    """kleinste rek; extra: voorsprong in procentpunt per manier (negatief is liever kiezen)."""
    return min(ks, key=lambda k: rek(r[k]) + dict(extra).get(k, 0))


print("\n== vaste regel: kleinste rek (E45)")
for ks in SETS:
    toon("minste rek " + "+".join(k[:5] for k in ks), [minrek(f["r"], ks) for f in L])


def kenmerken(f, k, ks):
    """Alles hier is zonder het origineel te weten."""
    x, r, u = f["r"][k], f["r"], f["u"]
    a = [rek(r[j]) for j in ks if rek(r[j]) < 1e8]
    m = min(a) if a else 0
    e = 0 if rek(x) > 1e8 else x["rek_max_pct"]
    n = u["punten"]
    delen = math.log10(r["splitsen"].get("delen", 1) + 1)
    waar = len(r["cb"].get("pose_waarschuwingen") or [])
    naden, aan = u["naden"] / n, float(r["cb"].get("delen") == "on")
    awfout, leegaw = float(r["automatisch"].get("foutmeldingen", 0) > 0), r["automatisch"].get("leeg_deel", 1)
    basis = [e / 10, math.log1p(e), (e - m) / 10, 100 * min(x.get("leeg_deel", 1), .01), float(e > 10)]
    soort = [delen, math.log10(n), naden, min(waar, 6) / 3, awfout, leegaw, aan, math.log10(u["botten"])]
    v = list(basis)
    for j in ks:  # eigen helling per manier voor de eigenschappen van het figuur
        v += ([1.0] + soort if j == k else [0.0] * (1 + len(soort)))
    return v


def ridge(X, y, lam):
    mu, sd = X.mean(0), X.std(0) + 1e-9
    Z = (X - mu) / sd
    w = np.linalg.solve(Z.T @ Z + lam * np.eye(Z.shape[1]), Z.T @ (y - y.mean()))
    return lambda q: (q - mu) / sd @ w + y.mean()


def doelwaarde(f, k, ks, soort):
    x = f["r"][k]
    if soort == "fout":
        return -min(100, x["fout_pct"] if not MIS(x) else 100) / 10
    if soort == "winst":
        return sum(V(x, f["r"][j]) for j in ks) + 0.0
    return 1.0 * B(x)


def vouwen(LL):
    for mk in sorted({f["maker"] for f in LL}):
        yield [i for i, f in enumerate(LL) if f["maker"] != mk], [i for i, f in enumerate(LL) if f["maker"] == mk]


def leer_kies(LL, tr, te, ks, soort, lam, alleen=None):
    sel = (lambda v: v) if alleen is None else (lambda v: [v[i] for i in alleen])
    X = np.array([sel(kenmerken(LL[i], k, ks)) for i in tr for k in ks])
    y = np.array([doelwaarde(LL[i], k, ks, soort) for i in tr for k in ks])
    g = ridge(X, y, lam)
    return {i: max(ks, key=lambda k: float(g(np.array([sel(kenmerken(LL[i], k, ks))]))[0]) - (1e9 if MIS(LL[i]["r"][k]) else 0)) for i in te}


def nut(f, k):
    """Waarop de afstelling van drempels let: bruikbaar plus dichterbij dan de vier gratis wegen."""
    return B(f["r"][k]) + sum(V(f["r"][k], f["r"][g]) for g in GRATIS) / 4


ROOSTER = [-12, -8, -5, -3, 0, 3, 5, 8, 12, 20, 99]


def drempel_kies(LL, tr, te, ks):
    """kleinste rek met een voorsprong per manier; voorsprong afgesteld op tr."""
    beste = max(itertools.product(ROOSTER, repeat=len(ks) - 1),
                key=lambda p: (sum(nut(LL[i], minrek(LL[i]["r"], ks, zip(ks[1:], p))) for i in tr), -sum(map(abs, p))))
    return {i: minrek(LL[i]["r"], ks, zip(ks[1:], beste)) for i in te}


print("\n== eerlijke toets: afgesteld zonder de maker van het figuur")
KS = ("cb", "voxelkopie", "splitsen")
UIT = {}
for ks in (("cb", "voxelkopie"), KS):
    k = {}
    for tr, te in vouwen(L):
        k.update(drempel_kies(L, tr, te, ks))
    toon("rek met voorsprong " + "+".join(x[:5] for x in ks), [k[i] for i in range(len(L))])
    for soort in ("fout", "winst", "bruikbaar"):
        for lam in (10, 100):
            k = {}
            for tr, te in vouwen(L):
                k.update(leer_kies(L, tr, te, ks, soort, lam))
            UIT[ks, soort, lam] = [k[i] for i in range(len(L))]
            toon(f"geleerd {soort} lam {lam} " + "+".join(x[:5] for x in ks), UIT[ks, soort, lam])

print("\n== per ronde: afgesteld op ronde 1 en 2 (64), geteld op ronde 3 (34)")
tr, te = [i for i, f in enumerate(L) if f["ronde"] < 3], [i for i, f in enumerate(L) if f["ronde"] == 3]
D = [L[i] for i in te]
for k in GRATIS + ("cb", "nieuw"):
    toon("altijd " + k, [k] * len(D), D)
toon("minste rek", [minrek(f["r"], KS) for f in D], D)
q = drempel_kies(L, tr, te, KS)
toon("rek met voorsprong", [q[i] for i in te], D)
for soort in ("fout", "winst", "bruikbaar"):
    q = leer_kies(L, tr, te, KS, soort, 10)
    toon("geleerd " + soort, [q[i] for i in te], D)
toon("plafond", [orakel(f["r"], KS) for f in D], D)
KN = ("nieuw", "voxelkopie", "splitsen")
toon("nieuw+vox+split minste rek", [minrek(f["r"], KN) for f in D], D, GRATIS + ("cb", "nieuw"))
toon("nieuw+vox+split plafond", [orakel(f["r"], KN) for f in D], D, GRATIS + ("cb", "nieuw"))

print("\n== voorspelt een los signaal de betere van twee? (alleen paren met een echte winnaar)")


def paren(a, b, sig):
    g = f_ = o = 0
    for f in L:
        v = V(f["r"][a], f["r"][b])
        if not v or MIS(f["r"][a]) or MIS(f["r"][b]):
            continue
        s = sig(f["r"][b]) - sig(f["r"][a])
        if s == 0:
            o += 1
        elif (s > 0) == (v > 0):
            g += 1
        else:
            f_ += 1
    n = g + f_
    p = sum(math.comb(n, i) for i in range(max(g, f_), n + 1)) / 2 ** n * 2 if n else 1
    return f"goed {g} fout {f_} gelijk {o} ({100 * g / max(n, 1):.0f}%, p {min(p, 1):.3f})"


for a, b in itertools.combinations(("cb", "voxelkopie", "splitsen", "surface_heat"), 2):
    print(f"{a} tegen {b}: kleinste rek", paren(a, b, lambda x: x["rek_max_pct"]), "| minste lege punten", paren(a, b, lambda x: x["leeg"]))

print("\n== waarschuwt de posecontrole van 0.2.4 op de goede figuren?")
for nm, slecht in (("cb verliest van beste gratis", lambda f: any(V(f["r"]["cb"], f["r"][g]) < 0 for g in GRATIS)),
                   ("cb verliest van surface heat", lambda f: V(f["r"]["cb"], f["r"]["surface_heat"]) < 0),
                   ("cb verliest van voxelkopie", lambda f: V(f["r"]["cb"], f["r"]["voxelkopie"]) < 0),
                   ("cb niet bruikbaar", lambda f: not B(f["r"]["cb"]))):
    t = Counter((bool(f["r"]["cb"].get("pose_waarschuwingen")), bool(slecht(f))) for f in L)
    print(f"{nm}: waarschuwt en waar {t[1, 1]}, waarschuwt onterecht {t[1, 0]}, mist {t[0, 1]}, stil en goed {t[0, 0]}")

print("\n== de 20 met 0.3 (HP)")
T = laad20()
for ks in (("v030",), ("cb",), ("v030", "splitsen"), ("v030", "cb"), ("v030", "splitsen", "cb"), ("v030", "splitsen", "cb", "automatisch")):
    toon("minste rek " + "+".join(k[:5] for k in ks), [minrek(f["r"], ks) for f in T], T, ("automatisch", "splitsen", "v030"))
    toon("   plafond", [orakel(f["r"], ks) for f in T], T, ("automatisch", "splitsen", "v030"))
for f in T:
    r = f["r"]
    print(f["id"], len(r["v030"].get("pose_waarschuwingen") or []), {k: (x.get("fout_pct"), x.get("rek_max_pct"), B(x)) for k, x in r.items()})

print("\n== tijd (s): midden, p90, langste")
for ks in (("cb",), ("voxelkopie",), ("splitsen",), ("surface_heat",), KS):
    t = sorted(sum(f["r"][k].get("tijd_s", 0) for k in ks) for f in L)
    print("+".join(ks), t[len(t) // 2], t[int(.9 * len(t))], t[-1])

print("\n== onzekerheid (makers opnieuw getrokken, 2000 keer): bruikbaar erbij tegen altijd cb, en netto tegen surface heat")
random.seed(1)
mk = sorted({f["maker"] for f in L})
per = {m: [i for i, f in enumerate(L) if f["maker"] == m] for m in mk}
for nm, keuze in (("minste rek", [minrek(f["r"], KS) for f in L]), ("geleerd winst", UIT[KS, "winst", 10]), ("geleerd fout", UIT[KS, "fout", 10])):
    a = [B(f["r"][k]) - B(f["r"]["cb"]) for f, k in zip(L, keuze)]
    b = [V(f["r"][k], f["r"]["surface_heat"]) for f, k in zip(L, keuze)]
    c = [V(f["r"][k], f["r"]["cb"]) for f, k in zip(L, keuze)]
    trek = [[i for m in random.choices(mk, k=len(mk)) for i in per[m]] for _ in range(2000)]
    for lab, z in (("bruikbaar erbij", a), ("netto tegen surface heat", b), ("netto dichterbij dan 0.2.4", c)):
        s = sorted(98 * sum(z[i] for i in t) / len(t) for t in trek)
        print(f"{nm}: {lab} {sum(z)}, 95% tussen {s[50]:.0f} en {s[1949]:.0f}")
