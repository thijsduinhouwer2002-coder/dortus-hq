"""E47: aanvulling op kiezer.py: de eigen posecontrole tegen de rek in de proefhouding, wisselen alleen bij een waarschuwing, basis 'nieuw'."""
import contextlib
import io
import re
from collections import Counter

with contextlib.redirect_stdout(io.StringIO()):
    from kiezer import B, GRATIS, KN, KS, L, T, V, minrek, rek, toon


def pose(x):
    g = [int(m) for w in (x.get("pose_waarschuwingen") or []) for m in re.findall(r"stretches (\d+)%", w)]
    return max(g, default=0)


for nm, X in (("98, cb 0.2.4", [f["r"]["cb"] for f in L]), ("34, nieuw", [f["r"]["nieuw"] for f in L if "nieuw" in f["r"]]), ("20, 0.3", [f["r"]["v030"] for f in T])):
    print(nm, "(posecontrole waarschuwt, rek in proefhouding > 10):", dict(Counter((bool(x.get("pose_waarschuwingen")), rek(x) > 10) for x in X)))
D = [f for f in L if f["ronde"] == 3]
print("\nwisselen alleen als de eigen posecontrole waarschuwt")
for LL, b, ks, nm in ((L, "cb", KS, "98 cb"), (D, "cb", KS, "34 cb"), (D, "nieuw", KN, "34 nieuw")):
    teg = GRATIS + (b,)
    toon(nm + " altijd", [b] * len(LL), LL, teg)
    toon(nm + " kleinste rek", [minrek(f["r"], ks) for f in LL], LL, teg)
    toon(nm + " bij waarschuwing", [minrek(f["r"], ks) if f["r"][b].get("pose_waarschuwingen") or rek(f["r"][b]) > 1e8 else b for f in LL], LL, teg)
    toon(nm + " bij rek > 10", [minrek(f["r"], ks) if rek(f["r"][b]) > 10 else b for f in LL], LL, teg)
print("\nnieuw tegen beste gratis: waarschuwt/verliest", dict(Counter((bool(f["r"]["nieuw"].get("pose_waarschuwingen")), any(V(f["r"]["nieuw"], f["r"][g]) < 0 for g in GRATIS)) for f in D)))
print("\ntegen ALLE vier tegelijk (nooit slechter / slechter dan minstens een)")
for nm, k in (("cb", lambda f: "cb"), ("minste rek", lambda f: minrek(f["r"], KS))):
    print(nm, dict(Counter(min(V(f["r"][k(f)], f["r"][g]) for g in GRATIS) for f in L)))
for ks in (("voxelkopie", "splitsen"),):
    t = sorted(sum(f["r"][k].get("tijd_s", 0) for k in ks) for f in L)
    print("extra tijd", ks, t[49], t[88], t[-1])
print("groepen:")
for s in sorted({f["soort"] for f in L}):
    S = [f for f in L if f["soort"] == s]
    k = [minrek(f["r"], KS) for f in S]
    print(s, len(S), "bruikbaar cb", sum(B(f["r"]["cb"]) for f in S), "keuze", sum(B(f["r"][q]) for f, q in zip(S, k)), "tegen SH cb", [sum(V(f["r"]["cb"], f["r"]["surface_heat"]) == v for f in S) for v in (1, 0, -1)], "keuze", [sum(V(f["r"][q], f["r"]["surface_heat"]) == v for f, q in zip(S, k)) for v in (1, 0, -1)], dict(Counter(k)))
