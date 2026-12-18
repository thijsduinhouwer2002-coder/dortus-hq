"""MakeHuman-figuur (base.obj, CC0) met Mixamo- of MMD-botnamen door Figure from rig, via e2e/proef_mens.py zonder dat
bestand te wijzigen. CJ_RIG_NAMEN=mmd zet de namen zoals MMD Tools ze importeert (腕.L, ひじ.L, 足.L, ひざ.L, 首;
肩.L is het sleutelbeen). Leeg: Mixamo (mixamorig:LeftArm ...).
Gebruik: blender -b --factory-startup --python mens_namen.py -- <zip> <uitmap> <base.obj>"""
import os
E2E = "C:/Users/thijs/Projects/dortus-hq/producten/blender-gewrichten/e2e"
pad = os.path.join(E2E, "proef_mens.py")
src = open(pad, encoding="utf-8").read()
MMD = '''
MMD = {"Hips": "センター", "Spine": "上半身", "Spine1": "上半身2", "Spine2": "上半身3", "Neck": "首", "Head": "頭"}
for _kn, _k in (("Left", "L"), ("Right", "R")):
    MMD.update({_kn + "UpLeg": f"足.{_k}", _kn + "Leg": f"ひざ.{_k}", _kn + "Foot": f"足首.{_k}",
                _kn + "Shoulder": f"肩.{_k}", _kn + "Arm": f"腕.{_k}", _kn + "ForeArm": f"ひじ.{_k}", _kn + "Hand": f"手首.{_k}"})
NAMEN_SETS["mmd"] = MMD
'''
anker = 'NAMEN_SETS = {"arp": ARP, "cats": CATS, "unity": UNITY}\n'
assert src.count(anker) == 1
src = src.replace(anker, anker + MMD)
exec(compile(src, pad, "exec"), {"__name__": "__main__", "__file__": pad})
