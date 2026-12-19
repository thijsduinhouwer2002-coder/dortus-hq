"""python3 toets_free_installatie.py BLENDER ZIP (Linux, Blender 5.3).
Alleen het gecontroleerde Blender-archief van Click Joints 0.1.14.
Bronnen: https://extensions.blender.org/api/v1/extensions/ en
https://docs.blender.org/manual/en/latest/editors/preferences/extensions.html
"""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HASH = "00280f6862d0847597abbfc20efaa12147f676ff31bea774411d66e1716f6f6c"


def proef(blender, zipnaam):
    data = Path(zipnaam).read_bytes()
    if len(data) != 71857 or hashlib.sha256(data).hexdigest() != HASH:
        raise ValueError("Geen gecontroleerd Blender-archief voor 0.1.14")
    with tempfile.TemporaryDirectory() as tmp:
        archief = Path(tmp) / "click_joints-0.1.14.zip"
        archief.write_bytes(data)
        env = {k: v for k, v in os.environ.items() if not k.startswith(("BLENDER_USER_", "XDG_"))}
        env.update(HOME=tmp, TMPDIR=tmp)
        for stap in ("installatie", "herstart"):
            args = [blender, "-b", "--offline-mode"]
            if stap == "installatie":
                args.append("--factory-startup")
            subprocess.run([*args, "--python-exit-code", "1", "-P", str(Path(__file__).resolve()),
                            "--", stap, str(archief)], check=True, env=env, timeout=90)


def controle(stap, archief):
    import bpy
    import tomllib

    assert bpy.app.version[:2] == (5, 3) and not bpy.app.online_access
    root = Path(archief).parent.resolve()
    assert root == Path.home() and Path(bpy.utils.resource_path("USER")).resolve().is_relative_to(root)
    module = "bl_ext.user_default.click_joints"
    if stap == "installatie":
        assert module not in sys.modules
        assert bpy.ops.extensions.package_install_files(
            filepath=archief, repo="user_default", enable_on_install=True) == {"FINISHED"}
        assert bpy.ops.wm.save_userpref() == {"FINISHED"}
    assert module in bpy.context.preferences.addons
    mapje = Path(sys.modules[module].__file__).resolve().parent
    assert mapje.is_relative_to(root)
    manifest = tomllib.loads((mapje / "blender_manifest.toml").read_text())
    assert (manifest["id"], manifest["version"]) == ("click_joints", "0.1.14")
    assert bpy.ops.click_joints.voorbeeld() == {"FINISHED"}
    ob = bpy.context.active_object
    assert ob.type == "MESH" and ob.get("cj_voorbeeld") and len(ob.data.polygons) > 0
    print(stap, "0.1.14 actief, voorbeeld met", len(ob.data.polygons), "vlakken")


if __name__ == "__main__":
    if "--" in sys.argv:
        controle(*sys.argv[sys.argv.index("--") + 1:])
    else:
        proef(*sys.argv[1:])
