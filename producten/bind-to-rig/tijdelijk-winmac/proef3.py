"""Tijdelijke proef: gratis en Pro van Click Joints op eigen vormen. args: <soort> <zip> <map met e2e>"""
import json
import os
import platform
import sys
import traceback

a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
SOORT, ZIP, E2E = a[0], os.path.abspath(a[1]), a[2]
HIER = os.path.dirname(os.path.abspath(__file__))
os.makedirs("plek", exist_ok=True)
sys.argv = ["x", ZIP, os.path.abspath("uit.json"), "plek"]
src = open(os.path.join(HIER, "vn.py"), encoding="utf-8").read()
exec(src[:src.index("if not MOD or MOD")])
uit = {}


def regel(g):
    if "m" not in g:
        return g["r"][:4] + ("!" + g["r"][-120:] if g["r"][:4] in ("ERR ", "CRAS") and "watertight" not in g["r"] else "")
    x, y = g["m"]
    return f"{x['n']}/{y['n']} o{x['open'] + y['open']} v{x['vol']:.0f}/{y['vol']:.0f} b{g['buig']:.0f}"


if SOORT == "gratis":
    e = eigen()
    bpy.context.view_layer.update()
    for naam, (ob, pl) in e.items():
        for dicht in (False, True):
            if dicht and naam not in ("open_doos", "knopen_erin", "armband", "binnenstebuiten"):
                continue
            k = naam + ("+" if dicht else "")
            try:
                proef(k, ob, pl, dicht)
                R = res[k]
                uit[k] = [R["gesloten"], R.get("elkaar"), R.get("stukken")] + ([round(R["dichtmaat"]["vol"]), R["dichtmaat"]["open"]] if dicht else []) + [regel(g) for g in R["g"]]
            except Exception:
                uit[k] = "FOUT " + traceback.format_exc()[-300:]
else:
    t = open(os.path.join(E2E, "toetsen_rig_armen.py"), encoding="utf-8").read()
    M = {"__name__": "x", "__file__": os.path.join(E2E, "toetsen_rig_armen.py")}
    exec(t[:t.index("\ndef ", t.index("def figuur(B)") + 5)], M)
    for B in (90, 110):
        try:
            M["figuur"](B)
            mesh = next(o for o in bpy.data.objects if o.type == "MESH")
            kies(mesh)
            d = {}
            if hasattr(bpy.types, "CLICK_JOINTS_OT_snede_vooraf"):
                d["vooraf"] = [op(bpy.ops.click_joints.snede_vooraf)[0], sum("cj_vooraf" in o for o in bpy.data.objects)]
            r, tijd = op(bpy.ops.click_joints.figuur_uit_rig, meer=False)
            dl = sorted((o for o in bpy.data.objects if o.get("cj_deel")), key=lambda o: o.name)
            d.update(r=r[-200:], tijd=tijd, delen=len(dl), over=next((o["cj_rig_overgeslagen"] for o in dl if o.get("cj_rig_overgeslagen")), ""),
                     schijven=sum("cj_vooraf" in o for o in bpy.data.objects))
            d["d"] = [f"{o.name} {s['n']} o{s['open']} v{s['vol']:.0f} b{min(o.get('cj_buig_graden') or [-1]):.0f}" for o in dl for s in (stukken(o),)]
            uit[str(B)] = d
        except Exception:
            uit[str(B)] = "FOUT " + traceback.format_exc()[-300:]
print("UITSLAG " + json.dumps({"soort": SOORT, "zip": os.path.basename(ZIP), "sys": platform.system(), "bl": bpy.app.version_string[:3], "u": uit}, separators=(",", ":")), flush=True)
os._exit(0)
