"""PRO-MELDING-1812. Python zonder Blender. E-rapport met fictieve nasnede.
Controleer uitsluitend het laatste paar vóór verdere sneden. Een eerdere
snede kan zijn records aan meer delen doorgeven (figuur.plaats_gewricht).
"""
import ast
import json
from pathlib import Path
import runpy
import sys


def proef(root):
    team = root / "organisatie/codex/team"
    e = json.loads((team / "kits-eg-opnieuw/E-uitslag.json").read_text(encoding="utf-8-sig"))
    if e["overgeslagen"] != "Right shoulder (joint outside the mesh)":
        raise ValueError("Andere referentie")
    vind = runpy.run_path(str(team / "pro-melding/terugvinden.py"))["terugvinden"]
    bron = root / "producten/blender-gewrichten/click_joints/betaald/figuur.py"
    boom = ast.parse(bron.read_text(encoding="utf-8-sig"))
    boom.body = [f for f in boom.body if isinstance(f, ast.FunctionDef)
                 and f.name in ("lees", "figuur_gewrichten")]
    module = {"json": json}
    exec(compile(boom, str(bron), "exec"), module)
    rapport = dict(name="Body", type="MESH", cj_figuur="Body", cj_rig_overgeslagen=e["overgeslagen"])
    # Geef de naamvergelijking de gunstigste situatie, met zekere kant.
    rec = dict(nr=len(e["gewrichten"]) + 1, naam="Right shoulder", preset="SHOULDER",
               soort="BALL", herkomst="preset", graden=20, punt=[0.03, 0, 0.19])

    def deel(kant, fig="Body"):
        return dict(name=fig + "_" + kant, cj_deel=kant, cj_figuur=fig,
                    cj_gewrichten=json.dumps([rec]))

    a, b = deel("A"), deel("B")
    gevallen = [([], False, False), ([a], True, False), ([b], True, False),
                ([a, dict(a, name="kopie")], True, False),
                ([a, deel("B", "ander")], True, False),
                ([a, b], True, True), ([b, a], True, True)]
    for delen, verwacht, compleet in gevallen:
        obs = [rapport, *delen]
        namen = [r["naam"] for r in module["figuur_gewrichten"](obs, "Body")]
        item, = vind(obs, "Body", namen)["gewrichten"]
        # Extra bewijs in deze geïsoleerde proef. Geen algemene reconstructie van sneden.
        kanten = sorted(o["cj_deel"] for o in delen if o["cj_figuur"] == "Body"
                        and rec in module["lees"](o))
        paar = kanten == ["A", "B"]
        if item["nu_geplaatst"] != verwacht or paar != compleet:
            raise ValueError((delen, item, paar))
        print([o["name"] for o in delen], "naam gevonden", verwacht, "paar aanwezig", paar)


if __name__ == "__main__":
    proef(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[4])
