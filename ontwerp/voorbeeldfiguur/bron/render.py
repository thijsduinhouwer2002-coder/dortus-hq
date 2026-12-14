"""Render van de voorbeeldfiguur: precies ontwerp/pro-avatar-kit-d/bron/render_kit.py, maar met een doorzichtige
achtergrond die ook echt in de PNG komt (RGBA). Met pip bpy 5.3.0 bewaarde render_kit.py RGB, dus zwart (GEZIEN 14 dec).

    python3 render.py -- <pro-zip> <kit.blend> <uitmap> [samples] [schaal%]   (zelfde AV_*-variabelen als render_kit.py)
"""
import os

HIER = os.path.dirname(os.path.abspath(__file__))
RK = os.path.abspath(os.path.join(HIER, "..", "..", "pro-avatar-kit-d", "bron", "render_kit.py"))
bron = open(RK, encoding="utf-8").read()
oud = "bpy.context.scene.render.film_transparent = True\n"
assert oud in bron, "render_kit.py veranderd: regel film_transparent niet gevonden"
bron = bron.replace(oud, oud + "bpy.context.scene.render.image_settings.color_mode = 'RGBA'\n", 1)
exec(compile(bron, RK, "exec"), {"__name__": "__main__", "__file__": RK})  # noqa: S102
