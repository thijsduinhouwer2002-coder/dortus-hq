"""Proef voor claimscan.py --zinnen (A1, A2). Draaien vanuit de repo-wortel:
python -I organisatie/codex/team/rollen-2112/n5-proef/claimzinnen_proef.py"""
import importlib.util
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HIER = Path(__file__).resolve().parent
ROL = HIER.parent


def laad(naam, pad):  # op pad laden: in deze map staat ook een andere claimscan.py (van een andere rol)
    spec = importlib.util.spec_from_file_location(naam, pad)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


c = laad("claimscan_controle", HIER.parents[4] / "organisatie/controle/claimscan.py")
n = laad("pakket_tegen_tekst", HIER / "pakket_tegen_tekst.py")
REGELS = json.loads(c.ZINNEN.read_text(encoding="utf-8"))["regels"]
hit = lambda t: c.zin_scan(c.naar_tekst(t), REGELS)

# 1. N5-proefset: hier staat geen A1 of A2 in, dus elk alarm is vals.
n5 = [a for _, _, a, _ in n.K3 if a] + [b for _, _, _, b in n.K3] + [z for _, _, z in n.BLIJF]
o, x = n.patch_regels(n.PATCH_JA)
n5 += o + x
v = [t for t in n5 if hit(t)]
print(f"N5-proefset: {len(v)} van {len(n5)} met alarm (verwacht 0)")
for t in v:
    print("   VALS", hit(t))

# 2. Letterlijk uit claimlijst.md (A1, A2, A2-live): verboden moet alarm geven, toegestaan niet.
verboden = {
    "A1": ["Pro does the whole figure in one click.", "Pro does the whole figure from its rig.",
           "Figure from rig: the whole figure in one click"],
    "A2": ["Pro tells you which joint it skipped and why.", "A joint that doesn't fit is skipped, and Pro tells you why.",
           "A joint that does not fit is skipped, and the list tells you why.", "Then the list tells you which.",
           "Joints it cannot place are listed in the message after Skipped: with the reason.",
           "places the main joints for you (it tells you which ones to place by hand)",
           "A joint that does not fit is skipped, and the list tells you why and what to try.",
           "it skips it and tells you which joint and why"],
}
toegestaan = ["Pro reads your character's rig and places the joints in one click. Results vary by model.",
              "Figure from rig: joints from your rig in one click",
              "Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning.",
              "Results vary by model: some joints may be skipped, so check every joint, even if you see no warning."]
for regel, zinnen in verboden.items():
    gevonden = [z for z in zinnen if any(a[0] == regel for a in hit(z))]
    print(f"claimlijst {regel} verboden: {len(gevonden)} van {len(zinnen)} gevonden")
    for z in zinnen:
        if z not in gevonden:
            print("   GEMIST", z)
vt = [z for z in toegestaan if hit(z)]
print(f"claimlijst toegestaan: {len(vt)} van {len(toegestaan)} met alarm (verwacht 0)")

# 3. Patches met oude en nieuwe tekst: oude regels met treffer, nieuwe regels met alarm (moet 0 zijn).
for pad in [ROL / "claims-hero.patch", ROL / "site/ja-a2.patch"]:
    oud, nieuw = n.patch_regels(pad)
    t_o = [r for r in oud if hit(r)]
    t_n = [r for r in nieuw if hit(r)]
    print(f"{pad.name}: oud {len(t_o)} van {len(oud)} regels met treffer; nieuw {len(t_n)} van {len(nieuw)} met alarm (verwacht 0)")
    for r in t_n:
        print("   VALS", [a[3][:120] for a in hit(r)])
