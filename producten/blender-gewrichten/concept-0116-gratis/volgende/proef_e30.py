"""Draait e30-proef.py (de routes van een beginner) op 0.1.15-c en op dit concept, naast elkaar. e30-proef.py zelf blijft zoals hij is;
dit script leest hem en voegt wat toe (zie EXTRA), en stopt als e30-proef.py intussen zo veranderd is dat dat niet meer past.
Vanuit de repomap, met geen andere Blender open:
  python -X utf8 producten/blender-gewrichten/concept-0116-gratis/proef_e30.py --alleen a     eerst dit, het voorbeeldfiguur in 5.3
  python -X utf8 producten/blender-gewrichten/concept-0116-gratis/proef_e30.py                alle negen routes in 5.3
  python -X utf8 producten/blender-gewrichten/concept-0116-gratis/proef_e30.py --blender 4.2  hetzelfde in 4.2
  ... droog (zonder Blender)  ... tabel (uitslag van wat er ligt)  ... --opnieuw
Erbij: route c-join (dichte delen, alles gekozen met de startkubus erbij, klik op Join), een klik op Open export folder (de map wordt
gevonden maar er gaat geen venster open), en na Make watertight eerst nog een klik zonder de cursor te verzetten.
Route los (kort, hoort 2 gewrichten te geven): klik met het skelet gekozen, een eigen romp die "Cube" heet, een blokpop, en Ctrl + Z na Join.
Uitvoer: dortus-uitgaven/e44-0116. Het concept heet in de tabel naar zijn zip, dus een nieuwe zip draait vanzelf opnieuw."""
import hashlib
import os
import shutil
import sys
import types
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = HIER
while not os.path.isdir(os.path.join(REPO, "organisatie", "codex")):      # werkt ook vanuit de submap volgende
    if os.path.dirname(REPO) == REPO:
        sys.exit("FOUT: de repo is niet gevonden boven " + HIER)
    REPO = os.path.dirname(REPO)
ZIP = os.path.join(HIER, "click_joints-0.1.16.zip")
PROEF = os.path.join(REPO, "organisatie", "codex", "team", "rollen-2112", "e30-proef.py")

JOIN = '''
        if route == "c-join":      # alles kiezen (A) in een nieuw bestand, dus met de startkubus erbij
            delen_, kub = figuur(), bpy.data.objects.get("Cube")
            for o in delen_ + [kub]:
                o.select_set(True)
            C.view_layer.objects.active = delen_[0]
            C.view_layer.update()
            if any(r[0] == "op" and r[2] == "Convert to mm" for r in paneel_nu()):      # staat er boven, dus eerst
                klik("alles gekozen, klikt Convert to mm", "zet_om_mm")
            knop = next((r[2] for r in paneel_nu() if r[0] == "op" and str(r[2]).startswith("Join ")), None)
            R["join"] = {"knop": knop, "delen": len(delen_)}
            if knop is None:
                R["let_op"].append("geen knop Join in het paneel")
            else:
                lo_, hi_ = kader(delen_)
                s = klik(f"alles gekozen, klikt {knop}", "maak_gesloten")
                nieuw = C.view_layer.objects.active
                l2, h2 = kader([nieuw])
                R["join"].update(antwoord=s["antwoord"], hoogte_voor=round(hi_[2] - lo_[2], 3), hoogte_na=round(h2[2] - l2[2], 3),
                                 breedte_na=round(h2[0] - l2[0], 3), voxel=round(nieuw.get("cj_voxel", 0), 5), randen_fout=randen_fout(nieuw),
                                 kubus_nog_te_zien=kub.visible_get(), delen_verborgen=sum(not o.visible_get() for o in delen_))
                if knop != f"Join {len(delen_)} parts into one" or not kub.visible_get() or abs(R["join"]["hoogte_na"] / R["join"]["hoogte_voor"] - 1) > 0.05:
                    s["muren"].append("Join nam de startkubus mee of raakte een deel kwijt")
            bewaar()
'''
MAP = '''
        lo, hi = kader(figuur())
        hoog = (hi[2] - lo[2]) * sc.unit_settings.scale_length * 1000
        if paden and hoog > 500:
            R["stappen"][-1]["muren"].append(f"snijdt en exporteert een figuur van {hoog:.0f} mm zonder dat iemand daarvoor koos")
        paneel_nu()
        if "Open export folder" in KNOPPEN:      # echte knop met het pad uit het paneel, zonder dat de Verkenner opengaat
            pad, geopend, echt = getattr(KNOPPEN["Open export folder"], "filepath", ""), [], getattr(os, "startfile", None)
            os.startfile = lambda p, *a_: geopend.append(p)
            try:
                antwoord = ",".join(bpy.ops.wm.path_open(filepath=pad))
            except RuntimeError as e:
                antwoord = "ERROR " + str(e).strip()[:200]
            finally:
                os.startfile = echt
            inhoud = sorted(os.listdir(geopend[0])) if geopend and os.path.isdir(geopend[0]) else []
            R["map_geopend"] = {"antwoord": antwoord, "geopend": len(geopend), "alle_bestanden_erin": bool(paden) and all(os.path.basename(p) in inhoud for p in paden)}
            if not R["map_geopend"]["alle_bestanden_erin"]:
                R["stappen"][-1]["muren"].append("Open export folder opent niet de map met de bestanden")
'''
LOS = '''
        if route == "los":      # drie korte gevallen in een nieuw bestand: skelet gekozen, eigen Cube als romp, Ctrl + Z na Join
            kub = bpy.data.objects["Cube"]

            def ruim():
                for o_ in [o_ for o_ in bpy.data.objects if o_.type in ("MESH", "ARMATURE") and o_.name != "Cube"]:
                    bpy.data.objects.remove(o_)
                kub.hide_set(False)
                C.view_layer.update()

            def vorm(naam_, plek_, maat_):
                bm = bmesh.new()
                bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=1.0)
                bm.transform(Matrix.Translation(plek_) @ Matrix.Diagonal((*maat_, 1.0)))
                me = bpy.data.meshes.new(naam_)
                bm.to_mesh(me)
                bm.free()
                o_ = bpy.data.objects.new(naam_, me)
                sc.collection.objects.link(o_)
                C.view_layer.update()
                return o_

            def kies_alle(eerste_):
                for o_ in C.view_layer.objects:
                    o_.select_set(o_.type == "MESH" and o_.visible_get())
                C.view_layer.objects.active = eerste_
                C.view_layer.update()

            def join_knop():
                return next((r_[2] for r_ in paneel_nu() if r_[0] == "op" and str(r_[2]).startswith("Join ")), None)

            # 1. skelet gekozen, cursor op de knie
            klik("klikt Load sample character", "voorbeeld")
            kub.hide_set(True)
            skelet = bpy.data.objects.new("Armature", bpy.data.armatures.new("Armature"))
            sc.collection.objects.link(skelet)
            kies(skelet)
            ob, sc.cursor.location = prik(0.011, 0.026)
            staat["cursor_op"] = ob.name
            R["na_laden"] = {"gekozen": skelet.name, "soort": skelet.type, "gekozen_mm": 0}
            s = plaats("skelet gekozen, wijst de knie aan, klikt Place joint")
            if not s["gesneden"]:
                s["muren"].append("skelet gekozen: geen gewricht op de knie")

            # 2. eigen romp die nog Cube heet, met armen
            ruim()
            kub.scale = (0.05, 0.04, 0.08)
            C.view_layer.update()
            for i, x_ in ((1, 0.065), (2, -0.065)):
                arm_ = bpy.data.objects.new(f"Cube.{i:03d}", kub.data.copy())
                arm_.scale, arm_.location = (0.03, 0.02, 0.02), (x_, 0, 0.04)
                sc.collection.objects.link(arm_)
            kies(kub)
            ob, sc.cursor.location = prik(0.0, 0.0)
            staat["cursor_op"] = ob.name
            s = plaats("eigen romp heet Cube, wijst hem aan, klikt Place joint")
            if ob is not kub or not s["gesneden"]:
                s["muren"].append("eigen romp die Cube heet wordt niet gesneden")

            # 3. onveranderde kubus als romp met een bol erdoorheen: beide horen bij Join
            ruim()
            kub.scale = (1, 1, 1)
            bol = vorm("Sphere", (0, 0, 1.2), (0.6, 0.6, 0.6))
            kies_alle(kub)
            R["blokpop"] = {"knop": join_knop()}
            if R["blokpop"]["knop"] not in (None, "Join 2 parts into one"):
                R["stappen"][-1]["muren"].append("Join laat de romp van een blokpop weg")

            # 4. Ctrl + Z na Join, met de startkubus erbij. Als laatste, want daarna zijn oude verwijzingen ongeldig.
            ruim()
            deel_a = vorm("Part_a", (0, 0, 0.1), (0.05, 0.05, 0.1))
            vorm("Part_b", (0.04, 0, 0.1), (0.05, 0.03, 0.03))
            kies_alle(deel_a)
            deel_a = kub = bol = skelet = ob = None
            bpy.ops.ed.undo_push(message="voor Join")
            s = klik("twee delen en de startkubus gekozen, klikt Join", "maak_gesloten")
            na_ = sorted(o_.name for o_ in C.view_layer.objects if o_.type == "MESH" and o_.visible_get())
            bpy.ops.ed.undo_push(message="Join")
            antwoord = ",".join(bpy.ops.ed.undo())
            sc = C.scene
            C.view_layer.update()
            terug = sorted(o_.name for o_ in C.view_layer.objects if o_.type == "MESH" and o_.visible_get())
            R["undo"] = {"na_join": na_, "antwoord": antwoord, "na_ctrl_z": terug, "alle_objecten": sorted(o_.name for o_ in bpy.data.objects if o_.type == "MESH")}
            if s["geweigerd"] or R["undo"]["alle_objecten"] != ["Cube", "Part_a", "Part_b"] or terug != ["Cube", "Part_a", "Part_b"]:
                s["muren"].append("Ctrl + Z na Join geeft niet alles terug zoals het was")
            R["hoogte_eind_mm"], R["rode_bollen_over"], R["klaar"] = 0, len(bollen()), True
            return
'''
EXTRA = (  # (oud stuk van e30-proef.py, nieuw stuk); elk oud stuk moet er precies een keer staan
    ('"c-een": (B + "Knight.glb", 0.12, 0.30),', '"c-een": (B + "Knight.glb", 0.12, 0.30), "c-join": (B + "Knight.glb", 0.12, 0.30), "los": (None, 0.22, 0.265),'),
    ('route == "c-een", route == "c-dicht", os.path', 'route == "c-een", route in ("c-dicht", "c-join"), os.path'),
    ('''        self.log.append(["op", idname, text])
        return SimpleNamespace()
''', '''        self.log.append(["op", idname, text])
        KNOPPEN[text] = SimpleNamespace()
        return KNOPPEN[text]
'''),
    ('        if route == "a":\n            klik("klikt Load', LOS.lstrip("\n") + '        if route == "a":\n            klik("klikt Load'),
    ('LANG_S = 5.0\n', 'LANG_S = 5.0\nKNOPPEN = {}      # tekst op de knop: wat het paneel eraan meegaf\n'),
    ('any("Too thin" in r for r in redenen)', 'any("too thin" in r.lower() for r in redenen)'),      # de nieuwe tekst begint anders
    ('''        # 1. Meteen op de grote knop''', JOIN.lstrip("\n") + '''        # 1. Meteen op de grote knop'''),
    ('''            volg_paneel()
            cursor(plek["knie 1"], False)
            if not plaats("wijst de knie weer aan, klikt Place joint")["gesneden"]:
                cursor(plek["knie 1"], True)
                plaats("kiest eerst het deel onder de knie, klikt Place joint")
''', '''            volg_paneel()
            if not plaats("klikt weer Place joint, cursor niet verzet")["gesneden"]:
                cursor(plek["knie 1"], False)
                if not plaats("wijst de knie weer aan, klikt Place joint")["gesneden"]:
                    cursor(plek["knie 1"], True)
                    plaats("kiest eerst het deel onder de knie, klikt Place joint")
'''),
    ('''        lo, hi = kader(figuur())
        R["hoogte_eind_mm"]''', MAP.lstrip("\n") + '''        lo, hi = kader(figuur())
        R["hoogte_eind_mm"]'''),
    ('"kubus_voor_de_knie", "export") if k in u]', '"kubus_voor_de_knie", "join", "export", "map_geopend", "blokpop", "undo") if k in u]'),
)


def lees_e30():
    with open(PROEF, encoding="utf-8") as f:
        t = f.read()
    for oud, nieuw in EXTRA:
        if t.count(oud) != 1:
            sys.exit(f"FOUT: e30-proef.py is veranderd, dit stuk staat er {t.count(oud)} keer: {oud[:80]!r}")
        t = t.replace(oud, nieuw)
    m = types.ModuleType("e30_proef")
    m.__file__ = PROEF
    exec(compile(t, PROEF + " (met proef_e30.py)", "exec"), m.__dict__)
    m.__file__ = os.path.abspath(__file__)      # Blender krijgt dit script, niet het kale e30-proef.py
    return m


e30 = lees_e30()


def buiten():
    with open(ZIP, "rb") as f:
        naam = "16-" + hashlib.sha256(f.read()).hexdigest()[:4]
    e30.VERSIES += (naam,)
    e30.UIT = os.environ.get("E44_UIT") or os.path.join(e30.UITG, "e44-0116")
    oud_bouw = e30.bouw

    def bouw(versie):
        if versie != naam:
            return oud_bouw(versie)
        kaart = os.path.join(e30.UIT, "bron-" + naam)
        shutil.rmtree(kaart, ignore_errors=True)
        with zipfile.ZipFile(ZIP) as z:
            z.extractall(os.path.join(kaart, "click_joints"))
        return kaart
    e30.bouw = bouw
    if "--versie" not in sys.argv:
        sys.argv += ["--versie", "c," + naam]
    return e30.buiten()


if __name__ == "__main__":
    if "--" in sys.argv:
        e30.binnen()
    else:
        sys.exit(buiten())
