"""Proef voor terugvinden.py met de echte E- en G-rapporten (kits-eg-opnieuw, Pro op main be7d24276a, VRoid 30 cm).

De rapporten slaan alleen de tekst van één deel op; de delen komen uit stlc-E.txt en stlc-G.txt. Zoals rig.py schrijft,
krijgen alle delen plus het verborgen origineel "Body" dezelfde tekst. Draai: python proef.py (schrijft uitslag.txt).
"""
import json
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from terugvinden import MELDINGEN, NUL, ONTBREEKT, splits, terugvinden, tekst  # noqa: E402

BRON = os.path.join(HIER, "..", "kits-eg-opnieuw")


def lees(letter):
    with open(os.path.join(BRON, f"{letter}-uitslag.json"), encoding="utf-8") as f:
        rapport = json.load(f)
    with open(os.path.join(BRON, f"stlc-{letter}.txt"), encoding="utf-8") as f:
        delen = [r.split()[1][:-4] for r in f if r.split()[1:2] and r.split()[1].endswith(".stl")]
    assert len(delen) == rapport["delen"], (letter, len(delen), rapport["delen"])
    return rapport, delen


def scene(fig, delen, over, origineel=True):
    obs = [{"name": d, "type": "MESH", "visible": True, "cj_figuur": fig, "cj_deel": True} for d in delen]
    if origineel:
        obs.append({"name": fig, "type": "MESH", "visible": False, "cj_figuur": fig})
    if over is not None:
        for o in obs:
            o["cj_rig_overgeslagen"] = over
    return obs


E, E_delen = lees("E")
G, G_delen = lees("G")
gevallen, fouten = [], []


def geval(naam, uit, verwacht_status, verwacht_namen, extra=None):
    namen = [g["naam"] for g in uit["gewrichten"]]
    ok = uit["status"] == verwacht_status and namen == verwacht_namen and (extra is None or extra(uit))
    gevallen.append(f"== {naam}: {'GOED' if ok else 'FOUT'}\n{tekst(uit)}")
    if not ok:
        fouten.append(naam)


# 1. E: één melding, op 10 objecten (9 delen plus origineel), telt één keer.
u = terugvinden(scene("Body", E_delen, E["overgeslagen"]), "Body", E["gewrichten"])
geval("E (echt rapport, 9 delen + origineel)", u, MELDINGEN, ["Right shoulder"],
      lambda u: u["gewrichten"][0]["redenen"] == ["joint outside the mesh"] and u["aantal_rapporten"] == 1
      and u["gewrichten"][0]["op_delen"] == 10 and not u["waarschuwingen"])

# 2. G: twee meldingen; de nek-reden bevat zelf "; " en haakjes, mag niet in stukken.
u = terugvinden(scene("Body", G_delen, G["overgeslagen"]), "Body", G["gewrichten"])
geval("G (echt rapport, 8 delen + origineel)", u, MELDINGEN, ["Neck", "Left shoulder"],
      lambda u: u["gewrichten"][0]["redenen"] == ["no room for a ball joint that can move here (it would be blocked);"]
      and u["gewrichten"][1]["redenen"] == [
          "no clean spot for a shoulder ball on this upper arm (arm touches the body or is short)"])

# 3. Leeg: Figure from rig draaide, alles lukte (lege tekst op elk deel).
u = terugvinden(scene("Body", E_delen + ["Body_right_upper_arm"], ""), "Body")
geval("leeg (alles geplaatst)", u, NUL, [])

# 4. Ontbrekend rapport: delen zonder sleutel (oudere Pro, of alleen met Place joint gesneden).
u = terugvinden(scene("Body", E_delen, None), "Body")
geval("ontbrekend rapport", u, ONTBREEKT, [], lambda u: len(u["zonder_rapport"]) == 10)

# 5. Dubbel: Shift+D kopieert de eigenschap; nog steeds één gewricht, één rapport.
obs = scene("Body", E_delen, E["overgeslagen"])
obs.append(dict(obs[0], name=obs[0]["name"] + ".001"))
u = terugvinden(obs, "Body", E["gewrichten"])
geval("dubbel (deel gekopieerd)", u, MELDINGEN, ["Right shoulder"],
      lambda u: u["aantal_rapporten"] == 1 and len(u["gewrichten"]) == 1)

# 6. Verouderd: na G zet de koper de linkerschouder met de hand; de tekst zegt nog steeds overgeslagen.
u = terugvinden(scene("Body", G_delen, G["overgeslagen"]), "Body",
                G["gewrichten"] + ["Left shoulder · Ball · ±20°"])
geval("verouderd (schouder later met de hand gezet)", u, MELDINGEN, ["Neck", "Left shoulder"],
      lambda u: u["gewrichten"][1]["nu_geplaatst"] and any("verouderd" in w for w in u["waarschuwingen"]))

# 6b. Echt geval (keuring V2): Place figure joint noemt het gewricht "Shoulder" en geeft het nieuwe deel geen
# rapport. De naamvergelijking mist dit; alleen "delen zonder rapport" waarschuwt. Bekende grens, geen GOED-claim.
obs = scene("Body", G_delen, G["overgeslagen"])
obs.append({"name": "Body_left_upper_arm", "type": "MESH", "visible": True, "cj_figuur": "Body", "cj_deel": True})
u = terugvinden(obs, "Body", G["gewrichten"] + ["Shoulder · Ball · ±20°"])
geval("verouderd, echte naam 'Shoulder' (grens: niet als verouderd herkend)", u, MELDINGEN, ["Neck", "Left shoulder"],
      lambda u: not u["gewrichten"][1]["nu_geplaatst"] and any("zonder rapport" in w for w in u["waarschuwingen"]))

# 7. Verouderd: delen uit twee runs van dezelfde figuur met een ander rapport.
obs = scene("Body", G_delen, G["overgeslagen"])
obs += [dict(o, name=o["name"] + ".oud", cj_rig_overgeslagen=E["overgeslagen"])
        for o in scene("Body", E_delen[:2], None, origineel=False)]
u = terugvinden(obs, "Body")
geval("twee runs, twee rapporten op één figuur", u, MELDINGEN, ["Neck", "Left shoulder", "Right shoulder"],
      lambda u: u["aantal_rapporten"] == 2 and any("verschillende rapporten" in w for w in u["waarschuwingen"]))

# 8. Andere figuur in de scène: E-rapport op "Body.001" telt niet mee voor "Body" (leeg).
obs = scene("Body", G_delen, "") + scene("Body.001", E_delen, E["overgeslagen"])
u = terugvinden(obs, "Body")
geval("andere figuur niet meetellen", u, NUL, [], lambda u: u["andere_figuren_met_rapport"] == ["Body.001"])

# 9. Splitsen: redenen uit redenen.leesbaar bevatten zelf "; " (letterlijke tekst uit betaald/redenen.py regel 30).
# Bij G is het toevallig goed (de ";" daar staat voor een ")"), bij deze tekst niet.
lees_tekst = ("Left knee (the cut gave no watertight parts here; place it by hand a few mm along the bone); "
              + G["overgeslagen"])
naief = len(lees_tekst.split("; "))
goed = splits(lees_tekst)
ok9 = len(goed) == 3 and goed[0].startswith("Left knee (") and goed[0].endswith("along the bone)")
gevallen.append(f"== splitsen met leesbaar-reden: naief {naief} stukken, buiten haakjes {len(goed)}: "
                f"{'GOED' if ok9 else 'FOUT'}")
if not ok9:
    fouten.append("splitsen")

uitslag = "\n\n".join(gevallen) + f"\n\nTOTAAL: {len(gevallen) - len(fouten)}/{len(gevallen)} goed\n"
# Vervolg B: een ander uitvoerpad als eerste argument, zodat uitslag.txt van de eerste versie blijft staan.
with open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HIER, "uitslag.txt"), "w", encoding="utf-8") as f:
    f.write(uitslag)
print(uitslag)
sys.exit(1 if fouten else 0)
