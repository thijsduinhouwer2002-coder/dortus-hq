"""X89: eenmalig klaarzetten zonder venster: Pro installeren (stap 2 van de gids, hier met de operator) en de voorkeuren die het lezen van het scherm nodig heeft.
  blender -b --python voorbereid.py -- <pro.zip>"""
import sys
import bpy
bpy.ops.extensions.package_install_files(filepath=sys.argv[sys.argv.index("--") + 1], repo="user_default", enable_on_install=True)
p = bpy.context.preferences
p.view.show_splash = False
p.view.ui_scale = 1.4                                  # groter, anders leest tesseract de knoppen niet
p.view.show_tooltips = False
p.view.smooth_view = 0
p.view.filebrowser_display_type = "SCREEN"             # zonder vensterbeheer valt een los bestandsvenster half buiten beeld
p.system.use_region_overlap = False
p.inputs.use_mouse_continuous = False                  # anders springt een gesleepte schuif met onze vaste muisplekken
bpy.ops.wm.save_userpref()
print("[gids] Pro aan:", "bl_ext.user_default.click_joints" in p.addons, flush=True)
