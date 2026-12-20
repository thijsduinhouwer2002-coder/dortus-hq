"""PRO-MELDING-1812 vervolg B: proef zonder Blender voor de plaatsing per figuur, sleutel en kant op ruwe records.

Draait ook de oude proef (proef.py, naar een tijdelijk pad zodat uitslag.txt blijft staan) en
samenwerking/groei/toets_schouderdelen.py als regressie. Draai: python proef_b.py (schrijft uitslag-b.txt).
"""
import ast
import json
import os
import subprocess
import sys
import tempfile

HIER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HIER, "..", "..", "..", ".."))
sys.path.insert(0, HIER)
from terugvinden import (GEPLAATST, LOS_TEKST, MELDINGEN, NUL, NVT, ONTBREEKT, ONZEKER, OPEN,  # noqa: E402
                         terugvinden, tekst)

# figuur_gewrichten letterlijk uit Pro, alleen om het verschil met de afronding te tonen (geen productwijziging).
_bron = os.path.join(ROOT, "producten/blender-gewrichten/click_joints/betaald/figuur.py")
with open(_bron, encoding="utf-8-sig") as f:
    _boom = ast.parse(f.read())
_boom.body = [n for n in _boom.body if isinstance(n, ast.FunctionDef) and n.name in ("lees", "figuur_gewrichten")]
PRO = {"json": json}
exec(compile(_boom, _bron, "exec"), PRO)

with open(os.path.join(HIER, "..", "kits-eg-opnieuw", "G-uitslag.json"), encoding="utf-8") as f:
    G = json.load(f)
G_DELEN = ["Body body", "Body head", "Body left thigh", "Body right thigh", "Body left forearm", "Body right forearm",
           "Body left shin", "Body right shin"]
R_LS, R_RS = "no clean spot for a shoulder ball", "joint outside the mesh"
SCHOUDERS = f"Left shoulder ({R_LS}); Right shoulder ({R_RS})"


def rec(nr, naam, preset, x, herkomst="preset", soort="BALL"):
    return {"nr": nr, "naam": naam, "preset": preset, "soort": soort, "graden": 20, "herkomst": herkomst,
            "punt": [x, 0.0, 0.0]}


def deel(naam, fig="Body", over=None, recs=None, kant="A"):
    o = {"name": naam, "type": "MESH", "visible": True, "cj_figuur": fig, "cj_deel": kant}
    if over is not None:
        o["cj_rig_overgeslagen"] = over
    if recs is not None:
        o["cj_gewrichten"] = json.dumps(recs)
    return o


def rapport(fig="Body", over=SCHOUDERS):
    """Het verborgen origineel: rig.py schrijft het rapport ook daarop."""
    return {"name": fig, "type": "MESH", "visible": False, "cj_figuur": fig, "cj_rig_overgeslagen": over}


gevallen, fouten = [], []


def geval(naam, uit, verwacht_status, plaatsing, extra=None):
    """plaatsing: {gewrichtnaam: GEPLAATST/ONZEKER/OPEN/n.v.t.} voor elk teruggevonden item, in volgorde."""
    echt = {g["naam"]: g.get("plaatsing") for g in uit["gewrichten"]}
    ok = uit["status"] == verwacht_status and echt == plaatsing and list(echt) == list(plaatsing) \
        and (extra is None or extra(uit))
    gevallen.append(f"== B {naam}: {'GOED' if ok else 'FOUT'}\n{tekst(uit)}")
    if not ok:
        fouten.append(naam)


# 1. 6b: Place figure joint geeft het record de naam "Shoulder" en het nieuwe deel geen rapport.
rig_recs = [rec(i + 1, n.split(" · ")[0], n.split()[1].upper() if n.split()[0] in ("Left", "Right") else "NECK",
                0.01 * i, "from rig", "HINGE" if "Hinge" in n else "BALL") for i, n in enumerate(G["gewrichten"])]
hand = rec(8, "Shoulder", "SHOULDER", 0.12)
obs = [deel(d, over=G["overgeslagen"], recs=rig_recs) for d in G_DELEN] + [rapport(over=G["overgeslagen"])]
obs.append(deel("Body left upper arm", recs=rig_recs + [hand]))
u = terugvinden(obs, "Body", [])
geval("6b gemiste handplaatsing 'Shoulder' wordt ONZEKER, niet OPEN en niet links gegokt", u, MELDINGEN,
      {"Neck": OPEN, "Left shoulder": ONZEKER},
      lambda u: u["nog_open"] == ["Neck"] and u["gewrichten"][1]["kant"] == "Left"
      and u["gewrichten"][1]["bewijs"][0]["naam"] == "Shoulder" and u["gewrichten"][1]["bewijs"][0]["kant"] is None
      and any("kant niet gegokt" in w for w in u["waarschuwingen"]) and not u["gewrichten"][1]["nu_geplaatst"])

# 1b. Zelfde, maar het record heeft een zekere kant ("Left shoulder"): dan wel GEPLAATST.
obs[-1] = deel("Body left upper arm", recs=rig_recs + [rec(8, "Left shoulder", "SHOULDER", 0.12)])
u = terugvinden(obs, "Body", [])
geval("6b met zekere kant 'Left shoulder' wordt GEPLAATST", u, MELDINGEN, {"Neck": OPEN, "Left shoulder": GEPLAATST},
      lambda u: u["nog_open"] == ["Neck"])

# 1c. Nek zonder kant: elk NECK-record telt.
obs[-1] = deel("Body head 2", recs=rig_recs + [rec(8, "Neck", "NECK", 0.3)])
u = terugvinden(obs, "Body", [])
geval("nek (sleutel zonder kant) met record wordt GEPLAATST", u, MELDINGEN, {"Neck": GEPLAATST, "Left shoulder": OPEN},
      lambda u: u["nog_open"] == ["Left shoulder"])

# 2. Beide kanten overgeslagen: elke kant los getoetst.
for wat, recs, verwacht in (
        ("alleen links gezet", [rec(1, "Left shoulder", "SHOULDER", 0.1)], {"Left shoulder": GEPLAATST, "Right shoulder": OPEN}),
        ("alleen rechts gezet", [rec(1, "Right shoulder", "SHOULDER", -0.1)], {"Left shoulder": OPEN, "Right shoulder": GEPLAATST}),
        ("beide gezet", [rec(1, "Left shoulder", "SHOULDER", 0.1), rec(2, "Right shoulder", "SHOULDER", -0.1)],
         {"Left shoulder": GEPLAATST, "Right shoulder": GEPLAATST}),
        ("één handmatige 'Shoulder'", [rec(1, "Shoulder", "SHOULDER", 0.1)], {"Left shoulder": ONZEKER, "Right shoulder": ONZEKER}),
        ("andere sleutel (elleboog links)", [rec(1, "Left elbow", "ELBOW", 0.2, soort="HINGE")],
         {"Left shoulder": OPEN, "Right shoulder": OPEN})):
    u = terugvinden([rapport(), deel("Body body", over=SCHOUDERS, recs=recs)], "Body", [])
    geval(f"beide kanten, {wat}", u, MELDINGEN, verwacht)

# 3. Botsende punten (x 0,1231 en 0,1234, y = z = 0, zelfde figuur), in beide volgordes.
links, rechts, vaag = (rec(1, "Left shoulder", "SHOULDER", 0.1231), rec(2, "Right shoulder", "SHOULDER", 0.1234),
                       rec(2, "Shoulder", "SHOULDER", 0.1234))
for wat, paar, verwacht in (("links en rechts", (links, rechts), {"Left shoulder": GEPLAATST, "Right shoulder": GEPLAATST}),
                            ("links en handmatige 'Shoulder'", (links, vaag),
                             {"Left shoulder": GEPLAATST, "Right shoulder": ONZEKER})):
    for volgorde in (paar, paar[::-1]):
        obs = [rapport(), deel("Body p", over=SCHOUDERS, recs=[volgorde[0]]),
               deel("Body q", over=SCHOUDERS, recs=[volgorde[1]], kant="B")]
        afgerond = [r["naam"] for r in PRO["figuur_gewrichten"](obs, "Body")]
        u = terugvinden(obs, "Body", afgerond)
        geval(f"botsend {wat}, volgorde {volgorde[0]['naam']} eerst (afgerond houdt Pro alleen {afgerond})", u,
              MELDINGEN, verwacht, lambda u, a=afgerond: len(a) == 1 and u["ruwe_records"] == 2)
# Controle dat de proef de afronding echt raakt: 0,1231 en 0,1241 blijven in Pro beide.
obs = [rapport(), deel("Body p", over=SCHOUDERS, recs=[links]),
       deel("Body q", over=SCHOUDERS, recs=[rec(2, "Right shoulder", "SHOULDER", 0.1241)], kant="B")]
n = len(PRO["figuur_gewrichten"](obs, "Body"))
gevallen.append(f"== B controle afronding Pro: 0,1231 en 0,1241 geven {n} records: {'GOED' if n == 2 else 'FOUT'}")
if n != 2:
    fouten.append("controle afronding")

# 4. Dubbele dragers: deel A, deel B en een Shift+D-kopie dragen hetzelfde record; telt één keer.
r = rec(1, "Left shoulder", "SHOULDER", 0.1)
obs = [rapport(), deel("Body body", over=SCHOUDERS, recs=[r]), deel("Body left upper arm", over=SCHOUDERS, recs=[r], kant="B"),
       deel("Body left upper arm.001", over=SCHOUDERS, recs=[r], kant="B")]
u = terugvinden(obs, "Body", [])
geval("dubbele dragers (A, B en Shift+D)", u, MELDINGEN, {"Left shoulder": GEPLAATST, "Right shoulder": OPEN},
      lambda u: u["ruwe_records"] == 1 and u["gewrichten"][0]["bewijs"][0]["dragers"] == 3)

# 5. Andere figuur: een linkerschouder op Body.001 zegt niets over Body.
obs = [rapport(), deel("Body body", over=SCHOUDERS, recs=[]),
       rapport("Body.001", over=""), deel("Body.001 body", fig="Body.001", over="", recs=[r])]
u = terugvinden(obs, "Body", [])
geval("andere figuur telt niet mee", u, MELDINGEN, {"Left shoulder": OPEN, "Right shoulder": OPEN},
      lambda u: u["ruwe_records"] == 0 and u["nog_open"] == ["Left shoulder", "Right shoulder"])

# 6. Leeg rapport: Figure from rig sloeg niets over; records veranderen daar niets aan.
u = terugvinden([rapport(over=""), deel("Body body", over="", recs=[r])], "Body", [])
geval("leeg rapport", u, NUL, {}, lambda u: u["nog_open"] == [] and u["ruwe_records"] == 1)

# 7. Ontbrekend rapport: geen sleutel cj_rig_overgeslagen; niets als open melden.
u = terugvinden([deel("Body body", recs=[r]), {"name": "Body", "type": "MESH", "cj_figuur": "Body"}], "Body", [])
geval("ontbrekend rapport", u, ONTBREEKT, {}, lambda u: u["nog_open"] == [] and u["ruwe_records"] == 1)

# 8. Los stuk met haakjes in de objectnaam (keuring A6): naam heel, geen gewricht, niets te plaatsen.
over = f"Body (1) chest ({LOS_TEKST}); Left shoulder ({R_LS})"
u = terugvinden([rapport(over=over), deel("Body (1) chest", over=over, recs=[])], "Body", [])
geval("los stuk met haakjes in de naam", u, MELDINGEN, {"Body (1) chest": NVT, "Left shoulder": OPEN},
      lambda u: u["gewrichten"][0]["soort"] == "los stuk" and u["gewrichten"][0]["redenen"] == [LOS_TEKST])

# 9. Onleesbare cj_gewrichten: geen stille GEPLAATST of OPEN zonder waarschuwing.
bad = deel("Body body", over=SCHOUDERS)
bad["cj_gewrichten"] = "{kapot"
u = terugvinden([rapport(), bad], "Body", [])
geval("onleesbare records geven een waarschuwing", u, MELDINGEN, {"Left shoulder": OPEN, "Right shoulder": OPEN},
      lambda u: any("onleesbare" in w for w in u["waarschuwingen"]))

# Regressie: oude proef en toets_schouderdelen, ongewijzigde verwachtingen.
regressie = []
with tempfile.TemporaryDirectory() as tmp:
    oud = subprocess.run([sys.executable, os.path.join(HIER, "proef.py"), os.path.join(tmp, "uitslag-oud.txt")],
                         capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
regressie.append(("proef.py (oud, 10 gevallen)", oud))
schouder = subprocess.run([sys.executable, os.path.join(ROOT, "organisatie/codex/samenwerking/groei/toets_schouderdelen.py"),
                           ROOT], capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
regressie.append(("samenwerking/groei/toets_schouderdelen.py", schouder))
for naam, p in regressie:
    gevallen.append(f"== REGRESSIE {naam}: {'GOED' if p.returncode == 0 else 'FOUT'} (exit {p.returncode})\n"
                    + (p.stdout + p.stderr).strip())
    if p.returncode != 0:
        fouten.append(naam)

uitslag = "\n\n".join(gevallen) + f"\n\nTOTAAL: {len(gevallen) - len(fouten)}/{len(gevallen)} goed\n"
with open(os.path.join(HIER, "uitslag-b.txt"), "w", encoding="utf-8") as f:
    f.write(uitslag)
print(uitslag)
sys.exit(1 if fouten else 0)
