"""Tekst, beeldkeuze en bordjes per scene. python3 maak_film.py <beeldmap> <houdingenmap> <film.json> [--concept]
<beeldmap>: ui/T1..T7/<merk>.mp4 en film.json (knip.py), render/*.jpg en render/draai/ (renders.py).
De seconden in de stem en in beeld komen uit de opname zelf; past een zin niet bij de meting, dan stopt het script."""
import json, os, sys
M, HOU, UIT = sys.argv[1:4]; CONCEPT = "--concept" in sys.argv; fout = []


def eis(goed, zin):
    if not goed: fout.append(zin); print("LET OP:" if CONCEPT else "FOUT:", zin)


EEN = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TIEN = "- - twenty thirty forty fifty sixty seventy eighty ninety".split()
def woord(n): return EEN[n] if n < 20 else TIEN[n // 10] + ("-" + EEN[n % 10] if n % 10 else "") if n < 100 else str(n)
def duur(s): return f"{woord(s)} seconds" if s < 100 else f"about {woord(round(s / 60))} minutes"


def meting(opname, naam, anders):
    try: return json.load(open(f"{M}/ui/{opname}/film.json"))["metingen"][naam]
    except (OSError, KeyError): eis(False, f"meting {naam} van {opname} ontbreekt"); return anders


SEC = meting("T3", "seconden", 60); eis(5 <= SEC <= 900, f"de tijd in T3 is vreemd: {SEC}")
for t in ("T4", "T5", "T6"): eis(str(meting(t, "melding", "")).startswith("They touch"), f"{t}: de add-on zegt niet They touch")
H = {n: json.load(open(f"{HOU}/{f}.json")) for n, f in (("handshake", "G_D_handshake_0"), ("highfive", "G_D_highfive_0"), ("punch", "G_D_punch_0"), ("hug", "G_D_hug_0"), ("schouder", "D_G_shoulder_0"))}
eis(all(H[n]["goed"] for n in ("handshake", "highfive", "punch", "hug")), "een van de vier andere houdingen raakt niet"); eis(not H["schouder"]["goed"], "arm op schouder lukt nu wel: scene eerlijk klopt niet meer")
KNUFFEL = round(H["hug"]["seconden"] / 60); eis(KNUFFEL == 5, "de knuffel duurde geen vijf minuten")

still = lambda n, van=(0, 0, 1920), naar=(80, 45, 1760), **k: dict(bron=f"render/{n}.jpg", van=list(van), naar=list(naar), **k)
def ui(opname, merk, start=None, **k): return dict(bron=f"ui/{opname}/{merk}.mp4", snelheid="passend", **({"start": start} if start is not None else {}), **{"overgang": 0, **k})
def b(kop, regel=None, nr=None, **k): return {**({"nr": nr} if nr else {}), "kop": kop, **({"regel": regel} if regel else {}), **k}
HEEL, PANEEL = [0, 0, 1920], [380, 20, 1260]; R3D, NA = "3D render", "Recreated in Blender"; WACHT = dict(tekst="Waiting time cut", plek=[820, 64])
S = [
 dict(id="haak", hoofdstuk="Two characters holding hands", tekst="These two hold hands, and nobody posed a single finger. Here's how to do that in Blender, with a free add-on.",
      shots=[still("slot", (160, 0, 1680), (220, 20, 1560)), still("draai/000107", (380, 230, 1400), (560, 330, 1000), start="and nobody-0.1", overgang=0), still("highfive", (0, 0, 1920), (160, 60, 1640), start="Here's how-0.1")],
      label=dict(tekst=R3D), bordje=[b("The hands touch", start="and nobody", eind="Here's how-0.2"), b("Free add-on: Click Together", "Blender 4.2 and newer", start="with a")]),
 dict(id="mis", tekst="Because normally, the hands float. Or the fingers go straight through each other.",
      shots=[still("zweven", (0, 0, 1920), (150, 80, 1620)), still("erdoor", (60, 30, 1800), (330, 180, 1260), start="Or the-0.1", overgang=0)],
      label=dict(tekst=NA), bordje=[b("The hands float", start=.3, eind="Or the-0.2"), b("The fingers go through", start="Or the")]),
 dict(id="gewoon", hoofdstuk="Why it goes wrong by hand", tekst="Say you rotate both arms, until the hands meet. From the front, it looks fine. Now turn the view. There's a gap. Move the hand closer, and the fingers go through. You can fix that with IK, but it takes a while, for every pose.",
      shots=[ui("T7", "arm"), ui("T7", "voorkant", "From the front-0.1"), ui("T7", "gat", "Now turn-0.1"), ui("T7", "erdoor", "Move the hand-0.1")],
      bordje=[b("Rotate both arms", "Pose Mode, then R", start=.3, eind="From the front-0.2"), b("Looks fine from the front", start="From the front", eind="Now turn-0.1"), b("But there's a gap", start="Now turn+0.4", eind="Move the hand-0.2"), b("Closer: fingers go through", start="Move the hand")]),
 dict(id="installeren", hoofdstuk="Install the free add-on", tekst="So let an add-on do the searching. It's called Click Together. Get the zip from the link below, no account needed. In Preferences, open Get Extensions. Click the small arrow at the top right, and choose Install from Disk. Then pick the zip.",
      shots=[still("highfive", (0, 0, 1920), (240, 90, 1500)), ui("T1", "open", "In Preferences-0.2"), ui("T1", "pijl", "Click the small-0.1", kaders=[["Click the small-0.1", *HEEL], ["Click the small+0.8", 560, 20, 1300], ["Then pick-0.5", 560, 20, 1300], ["Then pick-0.1", *HEEL]]), ui("T1", "zip", "Then pick-0.1")], na=1.6,
      label=dict(tekst=R3D, eind="In Preferences-0.4"), bordje=[b("Click Together", "Free test version, link below", start="It's called", eind="In Preferences-0.4"), b("Edit > Preferences > Get Extensions", "Small arrow, top right > Install from Disk", nr="1", start="In Preferences")]),
 dict(id="figuren", hoofdstuk="Bring in two characters", tekst="Now bring in two characters. VRoid files end in VRM, and Blender can't open those by itself. So make a copy, and change VRM to GLB. Then go to File, Import, glTF, and pick both. They land on the same spot, so move one aside.", na=.9,
      shots=[still("start"), dict(bron={"kaart": "character.vrm  →  character.glb", "regels": ["Make a copy, then change the end of the name", "Windows hides the ending? Turn on File name extensions"]}, start="So make-0.1"), ui("T2", "menu", "Then go-0.1"), ui("T2", "kies", "and pick-0.3"), ui("T2", "opzij", "They land-0.1")],
      label=dict(tekst=R3D, eind="So make-0.3"), bordje=[b("Two VRoid characters", "Plain skeletons, no control rig", nr="2", start=.3, eind="So make-0.3"), b("File > Import > glTF 2.0", nr="2", start="Then go", eind="They land-0.2"), b("Move one aside", "Press G, then X, and move the mouse", nr="2", start="They land")]),
 dict(id="knop", hoofdstuk="Make them hold hands", tekst="Click one, then hold Shift, and click the other. Press N, and open the Click Together tab. Click Use Selected. Choose Holding Hands. And click Make Them Touch.",
      shots=[ui("T3", "beide"), ui("T3", "tab", "Press N-0.1"), ui("T3", "use", "Click Use-0.1", kaders=[["Click Use-0.1", *HEEL], ["Click Use+0.7", *PANEEL]]), ui("T3", "houding", "Choose Holding-0.1", van=PANEEL, naar=PANEEL), ui("T3", "druk", "And click#2-0.1", van=PANEEL, naar=PANEEL)],
      bordje=[b("Select both", "Shift + click the second one", nr="3", start=.3, eind="Press N-0.2"), b("Press N > Click Together", nr="3", start="Press N", eind="Click Use-0.2"), b("Use Selected, then pick a pose", "Holding Hands, then Make Them Touch", nr="3", start="Click Use")]),
 dict(id="zoeken", tekst=f"Now it tries a lot of positions, and keeps the best one. That took {duur(SEC)} here. A slower computer can need a minute. It replaces the pose you had. So save your file first.", na=1.0,
      shots=[ui("T3", "zoeken", van=PANEEL, naar=PANEEL), ui("T3", "raakt", "That took-0.3", kaders=[["That took-0.3", *PANEEL], ["It replaces-0.3", *PANEEL], ["It replaces+0.8", *HEEL]])],
      label=dict(WACHT, start=.4, eind="That took-0.4"), bordje=[b("The panel tells you when they touch", nr="3", start=.4, eind="It replaces-0.2"), b("Save your file first", "It replaces the current pose", start="It replaces")]),
 dict(id="controleren", hoofdstuk="Check the hands", tekst="Always check from more than one side. The hands touch, and the fingers hook together. Very close up, a few edges still cross.", na=.9,
      shots=[ui("T4", "erheen"), ui("T4", "rond", "The hands touch-0.2"), ui("T4", "dichtbij", "Very close-0.2")],
      bordje=[b("Turn around the hands", nr="4", start=.3, eind="Very close-0.2"), b("Up close: a few edges still cross", nr="4", start="Very close")]),
 dict(id="variatie", tekst="Want it a little different? Change the Variation, and click the button again. Do the same when the panel says: Not quite.", na=.9,
      shots=[ui("T5", "getal", van=[300, 0, 1620], naar=[480, 20, 1240], beweging=[.2, 1.4]), ui("T5", "weer", "and click-0.1", van=[480, 20, 1240], naar=[480, 20, 1240]), ui("T5", "klaar", "Do the same-0.2", van=[480, 20, 1240], naar=[480, 20, 1240])],
      label=dict(WACHT, start="and click", eind="Do the same+1.2"), bordje=b("Not happy?", "Another Variation, then the button again", nr="4", start=.3)),
 dict(id="aanpassen", hoofdstuk="Change it, or pick another pose", tekst="What you get is a normal pose, on the normal bones. So you can still turn their heads. But if you move a body or an arm, check the hands again.",
      shots=[ui("T6", "pose"), ui("T6", "hoofd1", "So you can-0.2"), ui("T6", "hoofd2", "their heads+0.3"), ui("T6", "samen", "check the-0.6")],
      bordje=[b("A normal pose", "On the normal bones", nr="5", start=.3, eind="So you can-0.2"), b("Turn the heads", "Pose Mode: click the head bone, press R, then Z", nr="5", start="So you can", eind="But if-0.2"), b("Moved an arm? Check the hands", nr="5", start="But if")]),
 dict(id="meer", tekst="And it does more than holding hands. A handshake, for example. Or a high five. And a punch, caught in the hand.", na=1.1,
      shots=[still("slot", (220, 20, 1560), (160, 0, 1680)), still("handshake", (0, 0, 1920), (200, 110, 1520), start="A handshake-0.1", overgang=0), still("highfive", (0, 0, 1920), (200, 80, 1520), start="Or a high-0.1", overgang=0), still("punch", (0, 0, 1920), (160, 60, 1600), start="And a punch-0.1", overgang=0)],
      label=dict(tekst=R3D), bordje=[b("Handshake", start="A handshake", eind="Or a high-0.05"), b("High five", start="Or a high", eind="And a punch-0.05"), b("Caught punch", start="And a punch")]),
 dict(id="eerlijk", hoofdstuk="What still goes wrong", tekst=f"Now, what still goes wrong. This hug worked. But hugs take longer, {woord(KNUFFEL)} minutes on our laptop, and they fail about half of the time. An arm around the shoulder failed on these two. The arm still cuts into the body.", na=.8,
      shots=[still("hug", (0, 0, 1920), (200, 80, 1520)), still("schouder", start="An arm-0.1", overgang=0), still("schouder-dicht", (0, 0, 1920), (200, 100, 1500), start="The arm-0.1")],
      label=dict(tekst=R3D), bordje=[b("Hug: hit and miss", f"{KNUFFEL} minutes on our laptop", start="This hug", eind="An arm-0.2"), b("Arm around the shoulder: failed", start="An arm")]),
 dict(id="grenzen", tekst="Big heads, long loose hair, and wide clothes are hard too. Control rigs, like Rigify, don't work yet. And you get one still pose, not an animation.",
      shots=[still("schouder", (80, 45, 1760), (300, 100, 1300)), still("start", start="Control rigs-0.1"), still("slot", (160, 0, 1680), (220, 20, 1560), start="And you get-0.1")],
      label=dict(tekst=R3D), bordje=[b("Hard for now", "Big heads, long hair, wide clothes", start=.3, eind="Control rigs-0.2"), b("Not yet", "Rigify and other control rigs", start="Control rigs", eind="And you get-0.2"), b("One still pose", "Not an animation", start="And you get")]),
 dict(id="eind", hoofdstuk="Try it on your own two", na=4.5, tekst="Click Together is a free test version. Try it on your own two characters, and tell us which pose breaks. The link is below.",
      shots=[still("slot", (180, 60, 1640), (0, 0, 1920)), dict(bron={"kaart": "Click Together", "regels": ["Free test version for Blender 4.2 and newer", "dortus.com/touch"]}, start="@stem+0.4", overgang=.6)],
      label=dict(tekst=R3D, eind="@stem+0.3"), bordje=b("Which pose breaks?", "Tell us in the comments", start="and tell", eind="@stem+0.3")),
]
if fout and not CONCEPT: sys.exit(f"{len(fout)} zinnen kloppen niet met de meting; zie hierboven")
UITSPRAAK = {"VRoid": "V-Roid", "IK": "I K", "VRM": "V R M", "GLB": "G L B", "glTF": "G L T F"}
json.dump(dict(beeldmap=os.path.abspath(M), overgang=.35, zwart=False, stem=dict(naam="am_michael", snelheid=.98, zinspauze=.4, uitspraak=UITSPRAAK), muziek=dict(aan=False), seconden=SEC, scenes=S), open(UIT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(S), "scenes,", sum(len(x["tekst"].split()) for x in S), "woorden; handen vasthouden", SEC, "s, knuffel", KNUFFEL, "min")
