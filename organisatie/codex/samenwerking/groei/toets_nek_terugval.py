"""REIS-D-2112-B. Voer uit met python3 toets_nek_terugval.py PAD_NAAR_betaald.

Bronnen op 1c83ade45: rig.py 1237-1321, nek_ruim.py 49-64.
Echte binnenlus en maatlog, gesimuleerde sneden en Blender-objecten.
Geen uitspraak over de geometrie of kandidaatvolgorde in de CI-run.
"""
import ast
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys
from types import SimpleNamespace as NS
from unittest.mock import MagicMock, patch


def laad(pad):
    rig, ruim = (ast.parse((pad / f).read_text(encoding="utf8"))
                 for f in ("rig.py", "nek_ruim.py"))
    lus, = [n for n in ast.walk(rig) if isinstance(n, ast.For)
            and ast.unparse(n.target) == "(i, (m, _mm))"
            and ast.unparse(n.iter) == "enumerate(kandidaten)"]
    delen = [n for n in rig.body + ruim.body
             if (isinstance(n, ast.FunctionDef) and n.name in
                 {"_log_maat", "kogel_te_klein", "nek_ruim_plekken"})
             or (isinstance(n, ast.Assign) and ast.unparse(n.targets[0]) in
                 {"KOGEL_MIN_DEEL_NEK", "VERLOREN_MAX"})]
    env = {"__package__": "proef", "eenheid_per_mm": lambda scene: 1}
    exec(compile(ast.Module(delen, []), "maat", "exec"), env)
    return env, compile(ast.Module([lus], []), "kandidaten", "exec")


def grens(env):
    env["bvh_van"] = lambda *_: None
    as1 = MagicMock()
    for mm, aantal in [(0.499, 0), (0.500, 1), (0.501, 1)]:
        punt = MagicMock()
        punt.__sub__.return_value.length = mm
        env["ruimste_midden"] = lambda *_: punt
        uit = env["nek_ruim_plekken"](MagicMock(), None, [(as1, 0)])
        if len(uit) != aantal:
            raise AssertionError(mm)


class Deel(dict):
    type = "MESH"


def proef(env, lus, reeks, precies=None):
    bezocht, herstel = [], []
    cursor = NS()

    def plaats(*args):
        bezocht.append(cursor.matrix.index)
        maat = reeks[cursor.matrix.index]
        if isinstance(maat, str):
            return False, maat, []
        return True, "", [Deel(cj_deel="A", cj_kogel_r=maat / 2, cj_breedte_mm=19.52)]

    scope = dict(env, kandidaten=[(NS(index=i, to_translation=lambda: None), 0) for i in range(len(reeks))],
                 sla_tot=0, precies_vanaf=precies, eerste_kand=None, vangnet=None,
                 geblokkeerd=False, schuin_vanaf=len(reeks), eigen_n=len(reeks),
                 context=MagicMock(), doel=MagicMock(), cursor=cursor, bpy=MagicMock(),
                 een_lid_diep=NS(ALTIJD_H=[False]), naar_voren=False, stop=None,
                 figuur=NS(plaats_gewricht=plaats), sleutel="NECK", naam="Neck",
                 soort="KOGEL", arm=None, herkomst=None, vang_lengte=20, stukken=lambda d: 1,
                 kogel_vast=lambda d: False, verloren_stuk=lambda *_: 0,
                 steel_te_dun=lambda *_: False, kogel_fout=lambda *_: None,
                 draai_terug=lambda *_: herstel.append(cursor.matrix.index))
    log = StringIO()
    with patch.dict(sys.modules, {"proef.snippers": NS(ruim_snippers=None)}), redirect_stdout(log):
        exec(lus, scope)
    return bezocht, herstel, scope["ok"], log.getvalue()


def toets(pad):
    env, lus = laad(pad)
    grens(env)
    stop = "too thin here for a ball joint"
    door = "no watertight parts"
    enkel = proef(env, lus, [4.5])
    if enkel[:3] != ([0], [0], False) or "only a tiny ball" not in enkel[3]:
        raise AssertionError(enkel)
    for reeks, precies, volgorde, lukt in [
        ([4.5, 9], None, [0, 1], True),
        ([4.5, stop, 9], None, [0, 1], False),
        ([4.5, door, stop], None, [0, 1, 2], False),
        ([4.5, door, 9], None, [0, 1, 2], True),
        ([4.5, stop, stop, 9], 3, [0, 1, 3], True),
    ]:
        stap, terug, ok, log = proef(env, lus, reeks, precies)
        verwacht = enkel[3] + (proef(env, lus, [9])[3] if lukt else "")
        if (stap, terug, ok, log) != (volgorde, [0], lukt, verwacht):
            raise AssertionError((reeks, stap, terug, ok, log))
    print("3 grensgevallen en 6 routes goed. Dezelfde logregel bij 1, 2 en 3 bezochte plekken.")


if __name__ == "__main__":
    toets(Path(sys.argv[1]))
