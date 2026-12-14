"""Render van de voorbeeldfiguur: precies ontwerp/pro-avatar-kit-d/bron/render_kit.py, maar met een doorzichtige
achtergrond die ook echt in de PNG komt (RGBA) en smooth shading in de render. Met pip bpy 5.3.0 bewaarde render_kit.py RGB, dus zwart (GEZIEN 14 dec).

    python3 render.py -- <pro-zip> <kit.blend> <uitmap> [samples] [schaal%]   (zelfde AV_*-variabelen als render_kit.py)
"""
import os

HIER = os.path.dirname(os.path.abspath(__file__))
RK = os.path.abspath(os.path.join(HIER, "..", "..", "pro-avatar-kit-d", "bron", "render_kit.py"))
bron = open(RK, encoding="utf-8").read()
oud = "bpy.context.scene.render.film_transparent = True\n"
assert oud in bron, "render_kit.py veranderd: regel film_transparent niet gevonden"
bron = bron.replace(oud, oud + "bpy.context.scene.render.image_settings.color_mode = 'RGBA'\n", 1)
# Smooth shading alleen in de render (keuring 15 dec: hoekig net). De STL's in de release blijven zoals ze zijn; dit
# raakt alleen het .blend in het geheugen. Scherpe randen boven 35 graden (snedes, gewrichten) blijven scherp.
open_oud = "bpy.ops.wm.open_mainfile(filepath=BLEND)\n"
assert open_oud in bron, "render_kit.py veranderd: open_mainfile niet gevonden"
bron = bron.replace(open_oud, open_oud + (
    "import math as _m\n"
    "for _me in bpy.data.meshes:\n"
    "    _me.shade_smooth()\n"
    "    _me.set_sharp_from_angle(angle=_m.radians(35))\n"
    "print('[kit] smooth shading op', len(bpy.data.meshes), 'meshes', flush=True)\n"), 1)
bron = bron.replace('"AvatarSample_D (VRoid sample avatar, CC0 volgens opengameart)"',
                    'os.environ.get("AV_FIGUUR", "AvatarSample_D (VRoid sample avatar, CC0 volgens opengameart)")', 1)
exec(compile(bron, RK, "exec"), {"__name__": "__main__", "__file__": RK})  # noqa: S102
