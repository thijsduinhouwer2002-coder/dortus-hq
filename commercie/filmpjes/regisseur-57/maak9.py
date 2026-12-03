"""Maakt verloop9.py uit regisseur-30b/verloop8.py plus fit_stuk.py (regisseur-57). python3 maak9.py"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s = open("../regisseur-30b/verloop8.py").read()
kop = '''# Verloop 9 (regisseur-57, Pro-Short Fit test strip, 3 dec 2026): verloop8.py van regisseur-30b met vooraf de echte klik
# op "Fit test: ball" (vijf kogels van 0.10 tot 0.30 mm met het getal erop), bovenaanzicht met de echte toets numpad 7,
# echt inzoomen met het muiswiel op de getallen, echt een speling typen in Clearance, numpad 1 en Home, dan zoals v8:
# Figure from rig, Exploded view, kleur en pose. De knie-demo staat uit (CJ9_GEEN_KNIE=1). Gemaakt met maak9.py.
'''
s = kop + s
a = '    pr.inputs.use_auto_perspective = False\n'
assert s.count(a) == 1
s = s.replace(a, a + '    pr.inputs.use_zoom_to_mouse = True        # regisseur-57: het wiel zoomt naar de plek van de muis\n    pr.view.smooth_view = 0\n', 1)
o = '    deel("start")\n    yield from tot(0.15)\n'
assert s.count(o) == 1
s = s.replace(o, open("fit_stuk.py").read(), 1)
o = '    deel("knop")\n    vangnet = []\n'
assert s.count(o) == 1
s = s.replace(o, '    deel("knop")\n', 1)
o = '    if b is not None:\n        bb = [b.matrix_world @ Vector(c) for c in b.bound_box]'
assert s.count(o) == 1
s = s.replace(o, '    if b is not None and os.environ.get("CJ9_GEEN_KNIE") != "1":\n        bb = [b.matrix_world @ Vector(c) for c in b.bound_box]', 1)
open("verloop9.py", "w").write(s)
