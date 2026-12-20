"""python3 toets_sleep_blender.py /pad/naar/blender
Linux, Blender 5.3. URL-herkenning en pakketkeuze na synchronisatie met een lokale cataloguskopie.
Bron: 5.3/scripts/addons_core/bl_pkg/bl_extension_ops.py, _invoke_for_drop
en EXTENSIONS_OT_package_install._draw_override_after_sync. Geen installatie of echte gebruikersmap.
"""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit


def buiten(blender):
    from toets_sleeplink import API, SITE, Pagina, lees

    data = lees(API)
    item, = [e for e in json.loads(data)["data"] if e["id"] == "click_joints"]
    huidig = Pagina(lees(SITE).decode()).sleep["href"]
    nieuw = item["archive_url"] + "?" + urlsplit(huidig).query
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        cache = root / ".config/blender/5.3/extensions/blender_org/.blender_ext"
        cache.mkdir(parents=True)
        (cache / "index.json").write_bytes(data)
        env = {k: v for k, v in os.environ.items() if not k.startswith("BLENDER_USER_")}
        env.update(HOME=tmp, XDG_CONFIG_HOME=str(root / ".config"), TMPDIR=tmp)
        subprocess.run([blender, "-b", "--factory-startup", "--offline-mode",
                        "--python-exit-code", "1", "-P", str(Path(__file__).resolve()),
                        "--", huidig, nieuw, item["version"], API], env=env, check=True)


def binnen(huidig, nieuw, versie, api):
    from types import SimpleNamespace
    import bpy
    from bl_pkg import bl_extension_ops as ops, bl_extension_utils as utils

    assert bpy.app.version[:2] == (5, 3) and not bpy.app.online_access
    repo, _ = ops._preferences_repo_find_by_remote_url(bpy.context, api)
    assert repo and Path(repo.directory).is_relative_to(Path.home())

    def zoek(label, link):
        url, params = utils.url_parse_for_blender(ops.url_normalize(link))
        assert params["repository"].rstrip("/") == api.rstrip("/")
        assert params["blender_version_min"] == "4.2.0"
        index, naam, code, pakket, lokaal = ops.extension_url_find_repo_index_and_pkg_id(url)
        assert lokaal is None
        # Alleen de dialoogstatus nabootsen. Blender beslist zelf over het pakket.
        operator = ops.EXTENSIONS_OT_package_install
        staat = SimpleNamespace(_draw_override_errors=operator._draw_override_errors)
        klaar = operator._draw_override_after_sync(
            staat, context=bpy.context, remote_url=api, repo_from_url_name=repo.name, url=url)
        if pakket is None:
            assert not klaar and staat._draw_override[0] is operator._draw_override_errors
            assert "The extension dropped was not found in the remote repository." in staat._draw_override[1]["errors"]
            print(label, "pakket niet gevonden")
        else:
            assert klaar and staat._draw_override is None
            assert (staat.repo_index, staat.pkg_id) == (index, code)
            assert staat._drop_variables[3].version == versie
            print(label, "pakket gekozen", naam, code, pakket.version)
        return code, pakket.version if pakket else None

    assert zoek("kandidaat", nieuw) == ("click_joints", versie)
    assert zoek("controle", nieuw.replace(".zip?", "-onbekend.zip?")) == ("", None)
    zoek("gepubliceerd", huidig)


if __name__ == "__main__":
    if "--" in sys.argv:
        binnen(*sys.argv[sys.argv.index("--") + 1:])
    else:
        buiten(sys.argv[1])
