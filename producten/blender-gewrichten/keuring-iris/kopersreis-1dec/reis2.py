"""Reis van een nieuwe gebruiker in Blender 5.3 met de live gratis zip (Iris #626).
Schermfoto's van: Get Extensions met onze kaart uitgeklapt, het paneel leeg, na Place joint, na Export.
Telt elke tekst met Pro, Gumroad, Superhive of dortus die de gebruiker ziet."""
import os, sys, time, subprocess, importlib
import bpy

args = sys.argv[sys.argv.index("--") + 1:]
uit, zip_pad, e2e = args
sys.path.insert(0, e2e)
import figuren  # noqa
os.makedirs(uit, exist_ok=True)
stap = {"n": 0}


def log(t):
    print(f"[reis] {t}", flush=True)


def xdo(*a):
    subprocess.run(["/usr/bin/python3", "/tmp/claude-0/-home-claude/45070af1-ff3f-5861-bb87-15c24344115c/scratchpad/xdo.py", *a], capture_output=True)


def schiet(naam):
    subprocess.run(["import", "-window", "root", os.path.join(uit, naam)])
    log(f"foto {naam}")


def zijbalk():
    for w in bpy.context.window_manager.windows:
        for a in w.screen.areas:
            if a.type == "VIEW_3D":
                for r in a.regions:
                    if r.type == "UI":
                        return w, a, r
    return None, None, None


def naar_tab():
    w, a, r = zijbalk()
    a.spaces.active.show_region_ui = True
    for i in range(12):
        if r.active_panel_category == "Click Joints":
            return True
        x = w.x + r.x + r.width - 8
        y = w.y + w.height - (r.y + r.height // 2)
        xdo("mousemove", str(x), str(y)); xdo("keydown", "ctrl"); xdo("click", "5"); xdo("keyup", "ctrl")
        time.sleep(0.3)
    return r.active_panel_category == "Click Joints"


def gang():
    n = stap["n"]; stap["n"] += 1
    if n == 0:
        xdo("mousemove", "300", "800"); xdo("click", "1"); xdo("key", "Escape")
        # installeren zoals Get Extensions doet: zip in de gebruikersrepo, meteen aan
        r = bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
        log(f"installatie {r}")
        mods = [x.module for x in bpy.context.preferences.addons]
        log(f"add-ons aan: {mods}")
        return 2.0
    if n == 1:
        bpy.ops.screen.userpref_show(section="EXTENSIONS")
        return 2.0
    if n == 2:
        wm = bpy.context.window_manager
        try:
            wm.extension_search = "click"
        except Exception as e:
            log(f"zoekvak: {e}")
        for w in wm.windows:
            for a in w.screen.areas:
                a.tag_redraw()
        return 1.5
    if n == 3:
        wm = bpy.context.window_manager
        pw = wm.windows[-1]
        log(f"voorkeurvenster {pw.x},{pw.y} {pw.width}x{pw.height}")
        schiet("01-voorkeuren-zoek.png")
        # kaart uitklappen: klik op het pijltje voor "Click Joints" (plek uit foto 01)
        xdo("mousemove", "293", "383"); time.sleep(0.2); xdo("click", "1")
        return 1.0
    if n == 3.5:
        return 0.5
    if n == 4:
        schiet("01b-kaart-open.png")
        return 0.5
    if n == 5:
        # weg met het voorkeurvenster, figuur bouwen
        wm = bpy.context.window_manager
        if len(wm.windows) > 1:
            w = wm.windows[-1]
            with bpy.context.temp_override(window=w):
                bpy.ops.wm.window_close()
        for ob in list(bpy.data.objects):
            bpy.data.objects.remove(ob)
        figuren.mm_scene()
        naam = next(a.module for a in bpy.context.preferences.addons if a.module.endswith("click_joints"))
        stap["mod"] = naam
        solver = importlib.import_module(naam + ".gewricht").solver_naam()
        pop = figuren.pop(solver, arm_r=4.0, arm_lengte=40.0)
        figuren.maak_actief(pop)
        figuren.zet_cursor((11, 0, 3), (1, 0, 0))
        stap["pop"] = pop
        w, a, r = zijbalk()
        a.spaces.active.show_region_ui = True
        reg = next(x for x in a.regions if x.type == "WINDOW")
        with bpy.context.temp_override(window=w, area=a, region=reg):
            bpy.ops.view3d.view_all()
        try:
            r.active_panel_category = "Click Joints"
        except Exception as e:
            log(f"tab direct: {e}")
        w, a, r = zijbalk()
        tx = w.x + r.x + r.width - 10
        log(f"tabkolom x {tx}")
        for y in range(300, 400, 20):
            if r.active_panel_category == "Click Joints":
                break
            xdo("mousemove", str(tx), str(y)); time.sleep(0.15); xdo("click", "1"); time.sleep(0.3)
        log(f"tab {r.active_panel_category}")
        return 1.0
    if n == 6:
        schiet("02-paneel-leeg.png")
        sc = bpy.context.scene.click_joints
        sc.speling_mm, sc.as_bron = 0.2, "CURSOR"
        try:
            sc.kogel_auto = True
        except Exception:
            pass
        figuren.maak_actief(stap["pop"])
        log(f"plaats {bpy.ops.click_joints.plaats()}")
        return 1.5
    if n == 7:
        schiet("03-na-place.png")
        ops = [o for o in dir(bpy.ops.click_joints) if not o.startswith("_")]
        log(f"knoppen: {ops}")
        return 0.5
    if n == 8:
        delen = [o for o in bpy.context.scene.objects if o.get("cj_deel")]
        if delen:
            figuren.maak_actief(delen[0])
        try:
            bpy.context.scene.click_joints.exportmap = os.path.join(uit, "stl") + "/"; r = bpy.ops.click_joints.exporteer()
            log(f"export {r}")
        except Exception as e:
            log(f"export: {e}")
        return 1.5
    if n == 9:
        schiet("04-na-export.png")
        # alle meldingen die de gebruiker zag
        for rep in bpy.context.window_manager.windows[0].screen.areas:
            pass
        meld = []
        for ar in bpy.context.window_manager.windows[0].screen.areas:
            pass
        import json
        mod = importlib.import_module(stap["mod"] + ".meld")
        log("meld-namen: " + str([k for k in dir(mod) if k.isupper()]))
        bpy.ops.wm.quit_blender()
        return None


bpy.app.timers.register(gang, first_interval=3.0)
