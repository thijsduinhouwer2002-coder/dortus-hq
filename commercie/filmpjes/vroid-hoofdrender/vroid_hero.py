"""Hoofdrender vroid-pagina: proef_a.py (recept-video) met een eigen staande pose en driekwart camera.
blender -b figuur-1225-def.blend --python vroid_hero.py -- <uitmap>
Omgeving: AZ (graden), AFSTAND, HOOGTE_CAM (fractie), DOEL_Z, POSE_NAAM, plus alles van proef_a.py."""
import os
REC = r"C:/Users/thijs/Projects/dortus-hq/commercie/filmpjes/recept"
src = open(os.path.join(REC, "proef_a.py"), encoding="utf-8").read()
src = src.replace('HIER = os.path.dirname(os.path.abspath(__file__))', f'HIER = r"{REC}"')
src = src.replace('az = math.radians(18 - 6 * k)', 'az = math.radians(float(os.environ.get("AZ", "18")))')
src = src.replace("d = float(os.environ.get(\"AFSTAND\", \"0.68\")) - 0.03 * k", "d = float(os.environ.get(\"AFSTAND\", \"0.68\"))")
src = src.replace('pos = Vector((math.sin(az) * d, math.cos(az) * d, FIG_H * 0.95))',
                  'pos = Vector((math.sin(az) * d, math.cos(az) * d, FIG_H * float(os.environ.get("HOOGTE_CAM", "0.95"))))')
src = src.replace('doel = Vector((0, 0, FIG_H * 0.42))', 'doel = Vector((0, 0, FIG_H * float(os.environ.get("DOEL_Z", "0.42"))))')
extra = '''
# eigen poses voor de vroid-pagina (binnen de gemeten grenzen: kogels +-20, scharnieren 0..max)
HEUP = {"neck": (float(os.environ.get("NEK_TW", "22")), float(os.environ.get("NEK_OP", "8")), 0),
        "left shoulder": (TW_L_DN, -10, 8), "left elbow": 115,
        "right shoulder": (TW_R_DN, -19, 0), "right elbow": float(os.environ.get("R_EL", "75")),
        "right hip": float(os.environ.get("R_HEUP", "10")), "right knee": float(os.environ.get("R_KNIE", "24"))}
log(f"pose HEUP {HEUP}")
'''
src = src.replace('laad_gltf("stationery_supplies"', 'if os.environ.get("GEEN_MOK"):\n    for _o in mok: bpy.data.objects.remove(_o)\nlaad_gltf("stationery_supplies"')
src = src.replace('STAP_S = 0.5', extra + 'STAP_S = 0.5')
__file__ = os.path.join(REC, "proef_a.py")
exec(compile(src, os.path.join(REC, "proef_a.py"), "exec"))
