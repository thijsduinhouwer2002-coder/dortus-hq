"""REIS-D-2112-C, python3 toets_reis_schaal.py PAD_NAAR_click_joints (NumPy).

Bron 48a0f6370, eigenschappen.py:94 en gesloten.py:139,211-239,351.
Meet de invoer van Solidify en de eerste remesh, geen Blender-geometrie.
De afmetingen zijn synthetische begrenzingen. 303,8 mm komt uit
proef/2026-12-16-watertight/toetsen_vroid_haar.log:6 NA de remesh.
Het is hier een rekenvoorbeeld, geen gemeten invoer van de reis.
"""
import ast
from math import isclose
from pathlib import Path
import sys
from types import SimpleNamespace as NS
from unittest.mock import MagicMock

import numpy as np


def laad(pad):
    prop, dicht = (ast.parse((pad / f).read_text(encoding="utf8"))
                   for f in ("eigenschappen.py", "gesloten.py"))
    delen = [n for n in prop.body + dicht.body
             if (isinstance(n, ast.FunctionDef) and n.name in
                 {"eenheid_per_mm", "veilige_voxel", "dichte_kopie"})
             or (isinstance(n, ast.Assign) and ast.unparse(n.targets[0]) in
                 {"MAX_VOXELS", "SCHIL_VOXELS"})]
    aanroep, = [n for n in ast.walk(dicht) if isinstance(n, ast.Call)
                 and ast.unparse(n.func) == "dichte_kopie"]
    env = {"np": np}
    exec(compile(ast.Module(delen, []), "product", "exec"), env)
    return env, compile(ast.Expression(aanroep.args[2]), "voxel", "eval")


class VoorRemesh(Exception):
    pass


def meet(env, invoer, lang_mm, eenheid, schaal, aantal):
    # Zelfde fysieke lengte bij elke scène-eenheid en uniforme objectschaal.
    mm_per_lokaal = 1000 * eenheid * schaal
    context, matrix, basis = MagicMock(), MagicMock(), MagicMock()
    context.scene.unit_settings.scale_length = eenheid
    matrix.to_scale.return_value = (schaal,) * 3
    basis.vertices.__len__.return_value = 2

    def punten(veld, doel):
        if veld != "co":
            raise ValueError(veld)
        doel[:] = [0, 0, 0, 0, 0, lang_mm / mm_per_lokaal]

    basis.vertices.foreach_get.side_effect = punten
    bpy = MagicMock()
    bpy.data.meshes.new_from_object.return_value = basis
    schil = MagicMock()
    remesh = MagicMock(side_effect=VoorRemesh)
    env.update(bpy=bpy, echte_matrix=lambda _: matrix, samen_mesh=lambda *_: basis,
               dicht_mesh=lambda _: None, is_gesloten=lambda _: (False, 1),
               schil_erbij=schil, _remesh=remesh)
    voxel = eval(invoer, env, dict(context=context, inst=NS(voxel_mm=0.5)))
    try:
        env["dichte_kopie"](context, [MagicMock() for _ in range(aantal)], voxel, "D")
    except VoorRemesh:
        pass
    schil.assert_called_once()
    remesh.assert_called_once()
    if len(schil.call_args.args[2]) != aantal:
        raise AssertionError("Aantal open delen wijkt af")
    return tuple(m.call_args.args[-1] * mm_per_lokaal for m in (remesh, schil))


def toets(pad):
    env, invoer = laad(pad)
    for lang in (280, 296.6, 300, 303.8):
        verwacht = max(0.5, lang / 600)
        for aantal in (1, 3):
            for schaal in (1.0, 0.17):
                for eenheid in (0.001, 1.0):
                    v, d = meet(env, invoer, lang, eenheid, schaal, aantal)
                    if not isclose(v, verwacht) or not isclose(d, 2 * verwacht):
                        raise AssertionError((lang, aantal, schaal, eenheid, v, d))
        print(f"{lang:g} mm, 8 combinaties goed, voxel {verwacht:.5f}, schil {2*verwacht:.5f} mm")


if __name__ == "__main__":
    toets(Path(sys.argv[1]))
