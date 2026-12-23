"""E3: een figuur in Blender. Wordt gestart door proef.py. Draait de ONGEWIJZIGDE meting van M27 (zelfde laden, houding en maten),
met drie keer Surface Heat erbij en zonder splitsen (die uitslag ligt er al).
  blender -b --factory-startup --python-exit-code 1 -P meet_shd.py -- <id> <uit.json> <map met click_bind> programma=<shd.exe> [meetcb=ja]
"""
import hashlib
import json
import os
import sys

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
M27 = os.path.abspath(os.path.join(HIER, "..", "..", "..", "organisatie", "codex", "team", "rollen-2112", "m27-bindmeting-2312"))
SHA = {"meting.py": "f0b931d6c8a6caa990cfc4df96a2c0f2bc46b1e03a6afea3080be178257bc4de",
       "maat.py": "5f5fe8fcc8f1fd125c5d8b9394b2a708e9fc5a2078617afc05292ac7b11a3207"}
sys.path[:0] = [HIER, M27]
import shd  # noqa: E402

WISSEL = (
    ('routes = [("automatisch", automatisch), ("splitsen", splitsen)]', 'routes = [("automatisch", automatisch)]'),
    ('if "shd" in OPT:\n        routes.append(("surface_heat", surface_heat))',
     'routes += [(f"surface_heat_{i + 1}", surface_heat) for i in range(KEREN)]'),
    ('routes.append(("click_bind", click_bind))', 'routes += [("click_bind", click_bind)] if OPT.get("meetcb") == "ja" else []'),
)


def bron():
    """De meting van M27 in twee stukken: alles tot en met main(), en het starten."""
    for naam, sha in SHA.items():
        with open(os.path.join(M27, naam), "rb") as f:
            if hashlib.sha256(f.read().replace(b"\r\n", b"\n")).hexdigest() != sha:
                raise shd.Kapot(f"{naam} van M27 is veranderd: de uitslagen zijn niet meer naast elkaar te zetten")
    with open(os.path.join(M27, "meting.py"), encoding="utf-8") as f:
        tekst = f.read()
    for oud, nieuw in WISSEL:
        if tekst.count(oud) != 1:
            raise shd.Kapot(f"niet precies een keer gevonden: {oud}")
        tekst = tekst.replace(oud, nieuw)
    kop, start = tekst.split("\ntry:\n    main()\n")
    return kop, "try:\n    main()\n" + start


def surface_heat(ns):
    def doe(arm, objs, kolom, n, P):
        vlakken, n0 = [], 0
        for o in objs:
            vlakken += [[i + n0 for i in p.vertices] for p in o.data.polygons]
            n0 += len(o.data.vertices)
        mw = arm.matrix_world
        botten = [(b.name, mw @ b.head_local, mw @ b.tail_local) for b in arm.data.bones if b.use_deform]
        opt = ns["OPT"]["programma"]
        programma = json.loads(opt) if opt.startswith("[") else [opt]
        W, sec = shd.bind(programma, os.path.splitext(ns["UIT"])[0] + "-werk", P, vlakken, botten, kolom)
        return W, sec, {}
    return doe


def draai():
    kop, start = bron()
    pad = os.path.join(M27, "meting.py")
    ns = {"__name__": "m27_meting", "__file__": pad, "KEREN": shd.KEREN}
    exec(compile(kop, pad, "exec"), ns)
    ns["surface_heat"] = surface_heat(ns)
    return ns, compile(start, pad, "exec")


if __name__ == "__main__":
    ns_, start_ = draai()
    exec(start_, ns_)
