"""Bindfilm: echte schermopname van Click Bind 0.2.3 in Blender 5.3 met VRoid D (AvatarSample_D). Starten met bind_opname.sh, niet los.
Een opname per formaat, alle scenes achter elkaar: heel, rig, kies, menu, klik_auto, melding, stil, elleboog_stil, schouder_stil, paneel, naar_knop,
klik_bind, verslag, arm, elleboog, arm2, vingers, schouder, knie, rond, zwaai. Daarna, in gewone Python zonder Blender:
  python bind_opname.py film <ruwmap> <knippen.json> <uit.mp4>      (`controle` in plaats van `film`: kijkt alleen of alle knippen passen)
Echt: Ctrl+P, With Automatic Weights en Bind to rig zijn echte toetsen en klikken in Blender, met Blenders eigen melding en onze eigen uitkomst.
Door het script gezet: camera, de draaiing van de botten (de muis loopt met de hand mee) en de stand Object of Pose tussen twee scenes in.
Vooraf: D komt met eigen gewichten uit VRoid. Die haalt het script weg, zodat beide knoppen vanaf nul beginnen. ZET DAT IN HET ONDERSCHRIFT, samen
met "Processing time cut": tijdens het rekenen maakt het script geen beelden. Botten van haar en rok zijn verborgen; dat raakt het binden niet.
De statusbalk toont alleen de melding (de toetshulp ernaast is uit). Die melding staat stil in beeld, want in echte tijd is hij na een paar tellen weg.
Het script stopt als Automatic Weights bij D toch lukt, als de arm ervoor toch beweegt, of als hij na Click Bind niet meebeweegt.
Leest short_a_opname.py in (muis, klikken, camera) en verandert daar niets aan.
Omgeving: VENSTER=1920x1080|1080x1920  BEELDEN=60 (6 = proef)  ECHT=1|0  UI  CB_VERSIE=0.2.3  KNIE=22  ZWAAI=seconden  BOT=OCTAHEDRAL|STICK"""
import json, math, os, sys


# ====================================================================== film en controle: gewone Python met Pillow, geen Blender

def plan(info, K):
    """Knippenlijst naar beeldnummers. Stopt als een knip niet in de opname past."""
    fps, uit, fout = info["fps"], [], []
    n, delen_, sprongen = len(info["beelden"]), info["delen"], info.get("sprongen", [])
    for nr, k in enumerate(K["knippen"], 1):
        if k["deel"] not in delen_:
            fout.append(f"knip {nr}: deel {k['deel']} bestaat niet; er zijn: {', '.join(delen_)}")
            continue
        aantal, tempo = round(k.get("sec", k.get("tellen", 0) * K.get("tel", 0.6)) * K["fps"]), k.get("tempo", 1.0)
        s = delen_[k["deel"]] / fps + k.get("van", 0.0)
        rij = [round((s + i / K["fps"] * tempo) * fps) for i in range(aantal)]
        if not rij or rij[0] < 0 or rij[-1] > n - 1 + fps / 20:
            fout.append(f"knip {nr} ({k['deel']}) loopt van {s:.2f} tot {s + aantal / K['fps'] * tempo:.2f} s, de opname duurt {n / fps:.2f} s")
            continue
        over = [q for q in sprongen if rij[0] < q <= rij[-1]]
        if over:
            print(f"[bindfilm] LET OP knip {nr} ({k['deel']}): beeld verspringt {over[0] / fps - s:.2f} s na het begin")
        uit.append((k, [min(v, n - 1) for v in rij]))
    if fout:
        sys.exit("[bindfilm] FOUT\n  " + "\n  ".join(fout))
    tot = sum(len(r) for _, r in uit) / K["fps"]
    if abs(tot - K["duur"]) > 0.05:
        sys.exit(f"[bindfilm] FOUT: de knippen zijn samen {tot:.2f} s, bedoeld is {K['duur']} s")
    return uit


def film(ruw, lijst, uit, alleen_kijken=False):
    import subprocess
    info, K = (json.load(open(p, encoding="utf-8")) for p in (os.path.join(ruw, "opname.json"), lijst))
    if not info.get("klaar"):
        sys.exit("[bindfilm] opname.json zegt niet 'klaar'")
    if info["venster"] != K["venster"]:
        sys.exit(f"[bindfilm] opname is {info['venster']}, deze knippenlijst hoort bij {K['venster']}")
    knippen = plan(info, K)
    if alleen_kijken:
        return print(f"[bindfilm] GOED: {len(knippen)} knippen, {K['duur']} s, alles past in de opname van {len(info['beelden']) / info['fps']:.1f} s")
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
    stam = os.path.splitext(uit)[0]
    for p in (uit, stam + "-poster.jpg", stam + "-blad.jpg"):
        if os.path.exists(p):
            sys.exit(f"[bindfilm] {p} bestaat al, ik overschrijf niets")
    (b, h), (ub, uh), s = K["venster"], K["maat"], 8
    k = K.get("pijl", 2.3)
    vorm, maat, pijlen = [(0, 0), (0, 17), (4, 13.2), (6.8, 19.4), (9.6, 18.2), (6.9, 12.2), (12.4, 12.2)], int(24 * k), {}

    def pijl(fx, fy):                               # zelfde pijl als opname_vloeiend.py: op 8x getekend, op een achtste pixel geplaatst
        if (fx, fy) not in pijlen:
            im = Image.new("RGBA", (maat * s, maat * s), (14, 19, 27, 0))
            p = [((x + 2) * k * s + fx, (y + 2) * k * s + fy) for x, y in vorm]
            d = ImageDraw.Draw(im)
            d.polygon(p, fill=(255, 255, 255, 255))
            d.line(p + p[:2], fill=(14, 19, 27, 255), width=int(1.5 * k * s), joint="curve")
            pijlen[fx, fy] = im.resize((maat, maat), Image.LANCZOS)
        return pijlen[fx, fy]

    def melding(im):
        """De melding uit de statusbalk onderin: het stuk dat afwijkt van de kale balk."""
        hoog = max(8, info["statusbalk"])
        a = np.asarray(im.crop((0, h - hoog + 2, b, h - 2)), dtype=np.int16)
        kaal = np.median(a[:, :max(8, b // 60)].reshape(-1, 3), axis=0)
        kol = np.flatnonzero((np.abs(a - kaal).max(axis=2) > 12).sum(axis=0) > 2)
        if len(kol) < 100:
            sys.exit("[bindfilm] geen melding gevonden in de statusbalk van scene 'melding': kijk naar dat beeld in de ruwe map")
        return im.crop((max(0, int(kol[0]) - 14), h - hoog, min(b, int(kol[-1]) + 15), h))

    def zin(t):
        im, sch = Image.new("RGBA", (ub, uh), (0, 0, 0, 0)), Image.new("L", (ub, uh), 0)
        f = ImageFont.truetype("C:/Windows/Fonts/seguisb.ttf", t["maat"])
        ImageDraw.Draw(sch).text((t["x"], t["y"] + 1), t["zin"], font=f, fill=255, stroke_width=2)
        im.putalpha(sch.filter(ImageFilter.GaussianBlur(5)).point(lambda v: min(170, int(v * 1.1))))
        ImageDraw.Draw(im).text((t["x"], t["y"]), t["zin"], font=f, fill=(255, 255, 255, 255))
        return im
    tekst = [(zin(t), round(t["van_s"] * K["fps"]), round(t["tot_s"] * K["fps"])) for t in K.get("tekst", [])]
    klad = {"nr": None, "im": None}

    def teken(kn, nr):
        r = info["beelden"][nr]
        if klad["nr"] != r["png"]:
            klad["im"], klad["nr"] = Image.open(os.path.join(ruw, r["png"])).convert("RGB"), r["png"]
            if klad["im"].size != (b, h):
                sys.exit(f"[bindfilm] {r['png']} is {klad['im'].size}, verwacht {(b, h)}")
        im = klad["im"].copy()
        x, y = r["muis"][0] - 2 * k, r["muis"][1] - 2 * k
        ix, iy = math.floor(x), math.floor(y)
        q = pijl(int((x - ix) * s), int((y - iy) * s))
        im.paste(q, (ix, iy), q)
        vx, vy, vb = kn.get("vak") or (0, 0, b)
        vh = vb * uh / ub
        if vx + vb > b or vy + vh > h + 1:
            sys.exit(f"[bindfilm] vak {kn['vak']} valt buiten {b}x{h}")
        uitb = im if (vb, ub, uh) == (b, b, h) else im.resize((ub, uh), Image.LANCZOS, box=(vx, vy, vx + vb, min(h, vy + vh)))
        if kn.get("loep"):                          # dezelfde melding, vergroot in het midden: onderin een Short staan knoppen en titel
            lx, ly, lb = kn["loep"]
            m = melding(klad["im"])
            m = m.resize((lb, round(m.height * lb / m.width)), Image.LANCZOS)
            ImageDraw.Draw(uitb).rectangle((lx - 3, ly - 3, lx + lb + 2, ly + m.height + 2), fill=(230, 230, 230))
            uitb.paste(m, (lx, ly))
        return uitb

    cmd = ["ffmpeg", "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ub}x{uh}", "-r", str(K["fps"]), "-i", "-", "-vf",
           "scale=out_color_matrix=bt709:out_range=tv", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", str(K.get("crf", 17)), "-threads", "2",
           "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-movflags", "+faststart", uit]
    f, t, blad, poster = subprocess.Popen(cmd, stdin=subprocess.PIPE), 0, [], round(K.get("poster_s", 0) * K["fps"])
    for kn, rij in knippen:
        for i, nr in enumerate(rij):
            im = teken(kn, nr)
            for z, van, tot in tekst:
                if van <= t < tot:
                    im.paste(z, (0, 0), z)
            if i == len(rij) // 2:
                blad.append(im.resize((ub // 5, uh // 5), Image.LANCZOS))
            if t == poster:
                im.save(stam + "-poster.jpg", quality=90)
            f.stdin.write(im.tobytes())
            t += 1
    f.stdin.close()
    if f.wait():
        sys.exit("[bindfilm] ffmpeg gaf een fout")
    br = 8 if uh > ub else 4
    vel = Image.new("RGB", (br * (ub // 5), -(-len(blad) // br) * (uh // 5)))
    for i, im in enumerate(blad):
        vel.paste(im, (i % br * (ub // 5), i // br * (uh // 5)))
    vel.save(stam + "-blad.jpg", quality=88)
    print(f"[bindfilm] KLAAR {uit}: {t / K['fps']:.1f} s, {len(knippen)} knippen, {os.path.getsize(uit) / 1e6:.1f} MB; nakijken: {stam}-blad.jpg")


if len(sys.argv) > 1 and sys.argv[1] in ("film", "controle"):
    film(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "", sys.argv[1] == "controle")
    sys.exit(0)

# ====================================================================== in Blender
os.environ.setdefault("VENSTER", "1920x1080")
os.environ.setdefault("KNIP", os.environ["VENSTER"].split("x")[0])       # pas() mag de hele breedte gebruiken
os.environ.setdefault("UI", "1.5" if os.environ["VENSTER"] == "1080x1920" else "1.25")
_HB = os.path.dirname(os.path.abspath(__file__))
_A = open(os.path.join(_HB, "short_a_opname.py"), encoding="utf-8").read()
_GR = "\n# ---------- de drie opnames"
for _m in (_GR, "\ndef thema():", "\ndef vind(", "\ndef kader(", "\ndef druk_op(", "\ndef naar(", "\ndef paneel(", "\ndef op_scherm("):
    assert _A.count(_m) == 1, f"short_a_opname.py is veranderd: {_m!r} niet precies een keer gevonden"
exec(compile(_A[:_A.index(_GR)], "short_a_opname.py", "exec"), globals())
from mathutils import Quaternion                    # noqa: E402

CB = os.environ.get("CB_VERSIE", "0.2.3")
INFO.update(product="Click Bind", meting={})
F = {}                                              # figuur: rig, meshes, hoogte, richtingen, draaiassen
HOEK = {}


def getal(naam, anders):
    return float(os.environ.get(naam, anders))


def cb_versie():
    import tomllib
    pad = os.path.join(bpy.utils.user_resource("EXTENSIONS"), "user_default", "click_bind", "blender_manifest.toml")
    if not os.path.exists(pad):
        return None
    with open(pad, "rb") as f:
        return tomllib.load(f).get("version")


def cb_aan():
    if cb_versie() == CB:
        bpy.ops.preferences.addon_enable(module="bl_ext.user_default.click_bind")
    if "click_bind" not in dir(bpy.ops.object) or cb_versie() != CB:
        bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    log(f"Click Bind {cb_versie()}, knop aanwezig: {'click_bind' in dir(bpy.ops.object)}")
    if cb_versie() != CB or "click_bind" not in dir(bpy.ops.object):
        raise RuntimeError(f"Click Bind {CB} niet actief (gevonden: {cb_versie()})")


# ---------- uiterlijk: gewone Blender

def thema_bind():
    v3 = bpy.context.preferences.themes[0].view_3d
    oud = [(n, tuple(getattr(v3, n))) for n in ("bone_solid", "wire") if hasattr(v3, n)]
    thema()                                         # die van short_a: gewone achtergrond, UI-schaal, geen tips
    for n, w in oud:
        probeer(v3, n, w)

    def balk(self, _context):
        self.layout.separator_spacer()
        self.layout.template_reports_banner()
        self.layout.separator_spacer()
    bpy.types.STATUSBAR_HT_header.draw = balk


_weergave_a = weergave


def weergave():
    _weergave_a()
    sp = gebied().spaces.active
    sp.clip_start, sp.clip_end = 0.01, 1000.0       # D staat op ware grootte in meters, niet op 300 mm
    sp.shading.color_type = "TEXTURE"
    if os.environ.get("ECHT", "1") == "1":          # de vlakke weergave maakt VRoid-ogen zwart
        sp.shading.type = "MATERIAL"


def tabblad():                                      # vervangt tabblad() uit opname_blender.py
    for _ in range(12):
        ui = regio("UI")
        try:
            if ui.active_panel_category == "Click Bind":
                return
            ui.active_panel_category = "Click Bind"
        except (TypeError, AttributeError) as e:
            log(f"tabblad nog niet klaar: {e}")
        ui.tag_redraw()
        yield 0.4
    raise RuntimeError("Tabblad Click Bind niet gevonden")


def open_scherm():
    """Als in opname_vloeiend.py, maar met de statusbalk erbij: daar zet Blender zijn waarschuwing neer."""
    w = venster()
    if STAAND:
        hoog_venster()
    for _ in range(12):
        if (w.width, w.height) == VENSTER:
            break
        yield 0.4
    if (w.width, w.height) != VENSTER:
        raise RuntimeError(f"{'HOOG MISLUKT: ' if STAAND else ''}venster is {w.width}x{w.height}, verwacht {VENSTER}")
    with bpy.context.temp_override(window=w, area=gebied(), region=regio()):
        bpy.ops.screen.screen_full_area(use_hide_panels=False)
    yield 0.6
    weergave()
    yield 0.8
    INFO["statusbalk"] = gebied().y
    log(f"statusbalk {INFO['statusbalk']} px, 3D-venster {gebied().width}x{gebied().height}")
    if INFO["statusbalk"] < 12:
        raise RuntimeError("De statusbalk is niet in beeld, dus de waarschuwing van Blender ook niet")
    if STAAND:
        onderkant_getekend()
    yield from tabblad()
    yield 0.6


# ---------- figuur

def bot(z, deel_):
    return f"J_Bip_{z}_{deel_}"


def haal_figuur():
    """VRoid D op ware grootte. Eigen gewichten eraf, want anders valt er niets te binden."""
    sc = bpy.context.scene
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    with hier():
        bpy.ops.import_scene.gltf(filepath=BLEND, bone_heuristic="TEMPERANCE")
    rig = max((o for o in sc.objects if o.type == "ARMATURE"), key=lambda a: len(a.data.bones))
    rig.animation_data_clear()
    meshes = [o for o in sc.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == rig for m in o.modifiers)]
    for o in [o for o in sc.objects if o is not rig and o not in meshes]:
        bpy.data.objects.remove(o)
    bpy.context.view_layer.update()
    F.update(rig=rig, meshes=meshes, plek={o.name: o.matrix_world.copy() for o in meshes},
             vervormt={b.name for b in rig.data.bones if b.use_deform})
    los()
    rig.show_in_front, rig.data.display_type = True, os.environ.get("BOT", "OCTAHEDRAL")
    p = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
    F["z0"], F["H"] = min(q.z for q in p), max(q.z for q in p) - min(q.z for q in p)
    F["mid"] = Vector(((min(q.x for q in p) + max(q.x for q in p)) / 2, (min(q.y for q in p) + max(q.y for q in p)) / 2, 0))
    d = kop("L", "ToeBase") - kop("L", "Foot")
    if abs(d.y) < 2 * abs(d.x):
        raise RuntimeError(f"Kan niet zien waar het figuur naar kijkt: voet wijst {tuple(d)}")
    F["voor"] = Vector((0, 1 if d.y > 0 else -1, 0))
    F["rechts"] = F["voor"].cross(Vector((0, 0, 1)))
    F["az"] = 180.0 if d.y > 0 else 0.0
    log(f"figuur: {[o.name for o in meshes]}, hoogte {F['H']:.2f} m, {sum(len(o.data.vertices) for o in meshes)} punten, {len(rig.data.bones)} botten")
    for pb in rig.pose.bones:                       # alleen weergave: Automatic Weights en Click Bind kijken in Object Mode niet naar verborgen botten
        if not pb.name.startswith("J_Bip") or pb.name.endswith("_end"):
            if hasattr(pb, "hide"):
                pb.hide = True
            else:
                pb.bone.hide = True
        pb.rotation_mode = "QUATERNION"
    assen()
    pols = kop("R", "Hand")                         # het huidpunt bij de rechterpols: daarmee meten we of de arm meebeweegt
    F["toets"] = min(((o, v.index) for o in meshes for v in o.data.vertices),
                     key=lambda q: (q[0].matrix_world @ q[0].data.vertices[q[1]].co - pols).length)
    F["toets_rust"] = huidpunt()


def kop(z, deel_):
    bpy.context.view_layer.update()
    return F["rig"].matrix_world @ F["rig"].pose.bones[bot(z, deel_)].head


def los():
    """Meshes zonder gewichten, zonder ouder, op hun plek."""
    for o in F["meshes"]:
        for m in [m for m in o.modifiers if m.type == "ARMATURE"]:
            o.modifiers.remove(m)
        o.vertex_groups.clear()
        o.parent = None
        o.matrix_world = F["plek"][o.name]
    bpy.context.view_layer.update()


def leeg():
    """Per mesh [punten zonder gewicht, alle punten]."""
    n = {}
    for o in F["meshes"]:
        idx = {g.index for g in o.vertex_groups if g.name in F["vervormt"]}
        n[o.name] = [sum(1 for v in o.data.vertices if sum(g.weight for g in v.groups if g.group in idx) <= 1e-6), len(o.data.vertices)]
    return n


def huidpunt():
    bpy.context.view_layer.update()
    o, i = F["toets"]
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return e.matrix_world @ e.data.vertices[i].co


def verplaatst():
    return (huidpunt() - F["toets_rust"]).length / F["H"]


def assen():
    """Per bot de as waar het omheen draait, in het eigen assenstelsel van het bot: plus draait van de rustrichting naar `doel`."""
    omhoog, voor_ = Vector((0, 0, 1)), F["voor"]
    lijst = {}
    for z in "RL":
        lijst[bot(z, "UpperArm")] = (bot(z, "LowerArm"), omhoog)
        lijst[bot(z, "LowerArm")] = (bot(z, "Hand"), omhoog)
        lijst[bot(z, "UpperLeg")] = (bot(z, "LowerLeg"), voor_)
        lijst[bot(z, "LowerLeg")] = (bot(z, "Foot"), -voor_)
        lijst[bot(z, "Foot")] = (bot(z, "ToeBase"), omhoog)
        for v in ("Thumb", "Index", "Middle", "Ring", "Little"):
            for i in (1, 2, 3):                     # de handpalm wijst in de T-houding naar beneden
                lijst[bot(z, f"{v}{i}")] = (bot(z, f"{v}{i + 1}" if i < 3 else f"{v}3_end"), -omhoog)
    rig, terug = F["rig"], F["rig"].matrix_world.to_3x3().inverted()
    F["as"] = {}
    for naam, (kind, doel) in lijst.items():
        b, c = rig.data.bones.get(naam), rig.data.bones.get(kind)
        if b is None or c is None:
            raise RuntimeError(f"bot {naam} of {kind} ontbreekt")
        as_ = (c.head_local - b.head_local).cross(terug @ doel)
        F["as"][naam] = (b.matrix_local.to_3x3().inverted() @ as_).normalized()


def zet(hoeken_):
    HOEK.update(hoeken_)
    for naam, g in hoeken_.items():
        F["rig"].pose.bones[naam].rotation_quaternion = Quaternion(F["as"][naam], math.radians(g))
    bpy.context.view_layer.update()


def nul():
    zet({n: 0.0 for n in F["as"]})


def beweeg(doelen, sec, volg=None, later=None):
    """Botten zacht naar hun hoek. volg = functie met het punt dat de muis meeneemt. later = {bot: 0..0.5}: dat bot begint later."""
    n, van = max(1, round(sec * BEELDEN)), {b: HOEK.get(b, 0.0) for b in doelen}
    later = later or {}
    r = max(later.values(), default=0.0)
    q0 = op_scherm(volg()) if volg else None
    dx, dy = (MUIS[0] - q0[0], MUIS[1] - q0[1]) if q0 else (0, 0)
    for i in range(1, n + 1):
        zet({b: van[b] + (g - van[b]) * hand((i / n - later.get(b, 0.0)) / (1 - r)) for b, g in doelen.items()})
        q = op_scherm(volg()) if volg else None
        if q:
            MUIS[0], MUIS[1] = q[0] + dx, q[1] + dy
            stuur("MOUSEMOVE")
        neem(0.1 < i / n < 0.9)
        yield 0.0


def houd(sec, x, y):
    """Een schermafdruk die blijft staan terwijl de muispijl (die komt er pas in de film op) doorloopt."""
    neem(False)
    r, (x0, y0) = INFO["beelden"][-1], MUIS
    n = max(1, round(sec * BEELDEN) - 1)
    for i in range(1, n + 1):
        e = hand(i / n)
        MUIS[0], MUIS[1] = x0 + (x - x0) * e, y0 + (y - y0) * e
        INFO["beelden"].append({"png": r["png"], "muis": [round(MUIS[0], 3), round(MUIS[1], 3)], "beweegt": False})
    yield 0.0


# ---------- stand, toetsen en menu

def stand(pose, botjes):
    if (F["rig"].mode == "POSE") != pose:
        kies([F["rig"], *F["meshes"]], F["rig"])
        with hier():
            bpy.ops.object.mode_set(mode="POSE" if pose else "OBJECT")
    gebied().spaces.active.overlay.show_bones = botjes


def pak(naam):
    """Bot kiezen: Blender geeft het zijn eigen oplichtende kleur."""
    for pb in F["rig"].pose.bones:
        for ding in (pb, pb.bone):
            if hasattr(ding, "select"):
                ding.select = pb.name == naam
                break
    F["rig"].data.bones.active = F["rig"].data.bones[naam]


def toets(soort, ctrl=False):
    for waarde in ("PRESS", "RELEASE"):
        venster().event_simulate(type=soort, value=waarde, x=int(round(MUIS[0])), y=int(round(VENSTER[1] - 1 - MUIS[1])), ctrl=ctrl)


def laatste():
    """Wat Blender als laatste uitvoerde, bijvoorbeeld 'OBJECT_OT_parent_set ARMATURE_AUTO False'."""
    ops = bpy.context.window_manager.operators
    if not len(ops):
        return ""
    e = ops[-1].properties
    return f"{ops[-1].bl_idname} {getattr(e, 'type', '')} {getattr(e, 'keep_transform', '')}"


def oefen_menu():
    """Buiten beeld: With Automatic Weights opzoeken in het menu van Ctrl+P. Blender onthoudt die keuze en opent het menu daarna met die regel onder de
    muis, zoals bij iemand die dit vaker doet. Elke poging wordt teruggezet met los()."""
    vorig, onthoudt = None, True
    for n in range(16):
        los()
        kies([F["rig"], *F["meshes"]], F["rig"])
        stuur("MOUSEMOVE")
        yield 0.1
        toets("P", ctrl=True)
        yield 0.4
        for _ in range((1 if onthoudt else n) if n else 0):
            toets("DOWN_ARROW")
            yield 0.08
        toets("RET")
        yield 0.5
        nu = laatste()
        log(f"menu, poging {n + 1}: {nu or 'niets'}")
        if n > 1 and nu == vorig:                   # Blender begint toch steeds bovenaan: dan tellen vanaf de eerste regel
            onthoudt = False
        vorig = nu
        if "ARMATURE_AUTO" in nu:
            INFO["menu"] = {"omlaag": n, "onthoudt": onthoudt}
            los()
            kies([F["rig"], *F["meshes"]], F["rig"])
            return
    raise RuntimeError("With Automatic Weights niet gevonden in het menu van Ctrl+P")


# ---------- camera: alles in delen van de lichaamslengte; rechts = de rechterkant van het figuur, dus links in beeld

def blok(r0, r1, z0, z1, diep=0.12):
    return [F["mid"] + F["rechts"] * (r * F["H"]) + F["voor"] * (d * F["H"]) + Vector((0, 0, F["z0"] + z * F["H"]))
            for r in (r0, r1) for d in (-diep, diep) for z in (z0, z1)]


def zicht(punten, draai, hoogte, breedte):
    HEL[0] = 84.0
    az = F["az"] + draai
    a, d = kader(punten, az, hoogte, breedte, 0.03 if STAAND else 0.0)
    camera(az, a, d)


def in_vak(x, y):
    """Punt in het 3D-venster, in delen van breedte en hoogte, y van boven."""
    rw = regio()
    return rw.x + rw.width * x, VENSTER[1] - (rw.y + rw.height * (1 - y))


HEEL = (-0.50, 0.50, 0.0, 1.03)
BOVEN = (-0.36, 0.56, 0.52, 1.30)                   # ruimte voor de geheven arm


def arm_scene(naam, naam2):
    """Precies dezelfde beweging voor en na het binden: rechterarm omhoog, elleboog buigt."""
    def pols():
        return kop("R", "Hand")
    zicht(blok(*BOVEN), 10, 0.86, 0.98)
    pak(bot("R", "UpperArm"))
    q = op_scherm(pols())
    MUIS[:] = [q[0] + 60, q[1] + 170]
    camera()
    yield 0.4
    scene(naam)
    yield from rust(0.10)
    yield from naar(q[0] + 8, q[1] + 6, 0.35)
    yield from beweeg({bot("R", "UpperArm"): 25.0}, 0.9, pols)
    pak(bot("R", "LowerArm"))
    scene(naam2, False)
    yield from beweeg({bot("R", "LowerArm"): 60.0}, 0.8, pols)
    yield from rust(0.15)
    yield from beweeg({bot("R", "LowerArm"): 30.0}, 0.45, pols)
    yield from beweeg({bot("R", "LowerArm"): 58.0}, 0.45, pols)
    yield from rust(0.30)


# ---------- het verloop

def eerst():
    """Automatic Weights: de echte melding, en een arm die blijft staan."""
    yield from paneel(False)
    stand(False, False)
    kies([], F["rig"])
    zicht(blok(*HEEL), 24, 0.80, 0.95)
    MUIS[:] = in_vak(0.62, 0.60)
    camera()
    yield 0.5
    scene("heel")
    yield from rust(0.15)
    yield from sleep(-VENSTER[1] * 0.12, 8, 1.1)
    yield from stil()
    yield from sleep(VENSTER[1] * 0.10, -8, 0.9)
    yield from rust(0.15)
    stand(False, True)
    yield 0.3
    scene("rig")
    yield from rust(0.15)
    yield from sleep(VENSTER[1] * 0.05, 0, 0.9)
    yield from rust(0.1)
    scene("kies", False)
    toets("A")                                      # alles kiezen; de rig was al actief
    yield 0.3
    if not all(o.select_get() for o in (F["rig"], *F["meshes"])) or bpy.context.view_layer.objects.active is not F["rig"]:
        log("LET OP: toets A koos niet alles, script kiest rig en meshes")
        kies([F["rig"], *F["meshes"]], F["rig"])
    yield from rust(0.30)
    yield from naar(*in_vak(0.60, 0.50))
    onthoudt = INFO["menu"]["onthoudt"]
    toets("P", ctrl=True)
    yield 0.4
    if onthoudt:
        yield from wijs(*MUIS)
    else:
        for _ in range(INFO["menu"]["omlaag"]):
            toets("DOWN_ARROW")
            yield 0.05
    scene("menu")
    yield from rust(0.60)
    scene("klik_auto", False)
    if onthoudt:
        yield from klik(max(1, round(BEELDEN / 10)))
    else:
        toets("RET")
    yield 0.8                                       # komt pas terug als Blender klaar is met rekenen; daarna schuift de melding nog open
    if "ARMATURE_AUTO" not in laatste() or not all(any(m.type == "ARMATURE" for m in o.modifiers) for o in F["meshes"]):
        raise RuntimeError(f"De klik in het menu deed iets anders: {laatste()}")
    INFO["meting"]["automatic_weights_leeg"] = n = leeg()
    log(f"Automatic Weights, [punten zonder gewicht, alle punten]: {n}")
    o = F["toets"][0]
    if n[o.name][0] < 0.5 * n[o.name][1]:
        raise RuntimeError("Automatic Weights lukte hier wel: dan klopt dit verhaal niet en maken we de film niet")
    scene("melding")
    yield from houd(2.6, VENSTER[0] * 0.56, VENSTER[1] * 0.95 - INFO["statusbalk"])
    stand(True, True)
    yield 0.3
    yield from arm_scene("stil", "elleboog_stil")
    m = INFO["meting"]["arm_voor"] = round(verplaatst(), 4)
    log(f"arm na Automatic Weights: {m} van de lichaamslengte verplaatst (hoort 0 te zijn)")
    if m > 0.02:
        raise RuntimeError("De arm beweegt al mee na Automatic Weights: film gestopt")
    s = kop("R", "UpperArm")
    zicht(rond(s + F["rechts"] * 0.08 * F["H"], 0.12 * F["H"]), 14, 0.60, 0.95)
    MUIS[:] = in_vak(0.40, 0.70)
    pak(bot("R", "UpperArm"))
    camera()
    yield 0.4
    scene("schouder_stil")
    yield from beweeg({bot("R", "UpperArm"): -25.0}, 0.7)
    yield from beweeg({bot("R", "UpperArm"): 30.0}, 0.8)
    yield from rust(0.2)
    nul()


def binden():
    stand(False, True)
    kies([F["rig"], *F["meshes"]], F["rig"])
    yield from paneel(True)
    zicht(blok(*HEEL), 12, 0.80, 0.95)
    MUIS[:] = in_vak(0.55, 0.55)
    k = yield from vind("object.click_bind", niet="click_bind_helpers")
    if not k:
        raise RuntimeError("Knop Bind to rig niet gevonden")
    INFO["knop"] = [round(v) for v in k]
    camera()
    yield 0.4
    scene("paneel")
    yield from rust(0.65)
    scene("naar_knop", False)
    yield from naar(*k)
    yield from rust(0.40)
    wm = bpy.context.window_manager
    wm["click_bind_last"] = ""
    t0 = time.time()
    yield from druk_op("object.click_bind", "klik_bind")
    for _ in range(40):
        if wm.get("click_bind_last"):
            break
        yield 0.25
    INFO["rekentijd_s"], INFO["meting"]["click_bind"] = round(time.time() - t0, 1), str(wm.get("click_bind_last"))
    INFO["meting"]["click_bind_leeg"] = n = leeg()
    log(f"Click Bind klaar na {INFO['rekentijd_s']} s: {INFO['meting']['click_bind']}")
    if any(v[0] for v in n.values()):
        raise RuntimeError(f"Click Bind liet punten zonder gewicht: {n}")
    camera()
    yield 0.4
    scene("verslag")
    yield from rust(0.40)
    yield from ga(k[0] - 30, k[1] + VENSTER[1] * 0.08, 0.6)
    yield from rust(0.30)


def daarna():
    """Dezelfde beweging als bij `stil`, nu met huid. Daarna vingers, schouder, knie, rondje en zwaaien."""
    yield from paneel(False)
    stand(True, True)
    nul()
    yield 0.3
    yield from arm_scene("arm", "elleboog")
    m = INFO["meting"]["arm_na"] = round(verplaatst(), 4)
    log(f"arm na Click Bind: {m} van de lichaamslengte verplaatst")
    if m < 0.10:
        raise RuntimeError("De arm beweegt na Click Bind niet mee: film gestopt")

    def pols():
        return kop("L", "Hand")

    def knie():
        return kop("R", "LowerLeg")
    zicht(blok(-0.52, 0.50, 0.42, 1.25), 8, 0.86, 0.98)
    pak(bot("L", "UpperArm"))
    q = op_scherm(pols())
    MUIS[:] = [q[0] + 6, q[1] + 6]
    camera()
    yield 0.3
    scene("arm2")
    yield from beweeg({bot("L", "UpperArm"): -50.0, bot("L", "LowerArm"): -10.0}, 1.0, pols)
    yield from rust(0.2)
    # vingers: een voor een dicht en weer open
    zicht(rond(kop("R", "Middle1") + Vector((0, 0, 0.012 * F["H"])), 0.062 * F["H"]), 22, 0.66, 0.95)
    pak(bot("R", "Index1"))
    MUIS[:] = in_vak(0.66, 0.72)
    camera()
    yield 0.4
    scene("vingers")
    rij = ("Index", "Middle", "Ring", "Little")
    dicht = {bot("R", f"{v}{i}"): g for v in rij for i, g in ((1, 62.0), (2, 70.0), (3, 45.0))}
    dicht.update({bot("R", "Thumb1"): 8.0, bot("R", "Thumb2"): 16.0, bot("R", "Thumb3"): 16.0})
    later = {b: 0.10 * j for j, v in enumerate(rij) for b in dicht if v in b}
    yield from rust(0.08)
    yield from beweeg(dicht, 1.15, later=later)
    yield from rust(0.08)
    yield from beweeg({b: 6.0 for b in dicht}, 0.85, later=later)
    yield from rust(0.15)
    # schouder van achteren
    zicht(blok(-0.20, 0.42, 0.60, 1.20), 160, 0.80, 0.98)
    pak(bot("R", "UpperArm"))
    MUIS[:] = in_vak(0.66, 0.60)
    camera()
    yield 0.4
    scene("schouder")
    yield from beweeg({bot("R", "UpperArm"): -30.0}, 0.8)
    yield from beweeg({bot("R", "UpperArm"): 25.0}, 0.8)
    yield from rust(0.15)
    # knie: de voet blijft onder de heup, dus een kleine beweging. De schoen blijft in beeld: niets verstoppen
    kn = getal("KNIE", 22)
    zicht(blok(-0.24, 0.24, -0.02, 0.62, 0.16), 52, 0.86, 0.95)
    pak(bot("R", "UpperLeg"))
    q = op_scherm(knie())
    MUIS[:] = [q[0] + 10, q[1] + 8]
    camera()
    yield 0.4
    scene("knie")
    for g, sec in ((kn, 0.75), (kn * 0.3, 0.6), (kn, 0.6)):
        yield from beweeg({bot("R", "UpperLeg"): g, bot("R", "LowerLeg"): 2 * g, bot("R", "Foot"): g}, sec, knie)
    yield from rust(0.15)
    zet({bot("R", n): 0.0 for n in ("UpperLeg", "LowerLeg", "Foot")})
    # rondje, zonder botten
    stand(True, False)
    zicht(blok(-0.36, 0.44, 0.0, 1.22), 30, 0.84, 0.95)
    MUIS[:] = in_vak(0.70, 0.66)
    camera()
    yield 0.4
    scene("rond")
    yield from sleep(-VENSTER[1] * 0.16, 6, 1.5)
    yield from rust(0.2)
    # rustig zwaaien, vaste camera
    zet({bot("R", "LowerArm"): 45.0, bot("L", "UpperArm"): -46.0})
    zicht(blok(-0.36, 0.44, 0.0, 1.22) if STAAND else blok(-0.40, 0.46, 0.34, 1.25), 14, 0.84, 0.95)
    MUIS[:] = in_vak(0.86, 0.88)
    camera()
    yield 0.4
    scene("zwaai")
    n = round(getal("ZWAAI", 10.6 if STAAND else 4.0) * BEELDEN)
    for i in range(n):
        t, door = i / BEELDEN, hand(i / max(1, n - 1))
        zacht = hand(min(1.0, t / 0.8))
        golf = zacht * math.sin(2 * math.pi * t / 1.6)
        krul = 6.0 + 5.0 * zacht * (1 - math.cos(2 * math.pi * t / 1.6))
        zet({bot("R", "LowerArm"): 45.0 + 15.0 * golf, bot("R", "UpperArm"): 25.0 + 2.5 * golf, bot("L", "UpperArm"): -46.0 - 12.0 * door,
             bot("L", "LowerArm"): -10.0 - 6.0 * door, **{bot("R", f"{v}{j}"): krul for v in rij for j in (1, 2, 3)}})
        neem(True)
        yield 0.0


def verloop():
    yield from open_scherm()
    haal_figuur()
    yield 1.0
    yield from paneel(False)
    stand(False, True)
    zicht(blok(*HEEL), 12, 0.80, 0.95)
    MUIS[:] = in_vak(0.60, 0.50)
    yield 0.4
    yield from oefen_menu()
    yield 0.4
    yield from eerst()
    yield from binden()
    yield from daarna()


def einde(goed):                                    # vervangt einde() uit opname_vloeiend.py
    INFO["klaar"], INFO["blender"], INFO["click_bind"] = goed, bpy.app.version_string, cb_versie()
    with open(os.path.join(ARG[3], "opname.json"), "w", encoding="utf-8") as f:
        json.dump(INFO, f, indent=1)
    log(f"{'KLAAR' if goed else 'MISLUKT'}: {len(INFO['beelden'])} beelden, {len(INFO['beelden']) / BEELDEN:.1f} s, in {ARG[3]}")
    bpy.context.window_manager.clipboard = KLADBLOK
    bpy.ops.wm.quit_blender()


if MODUS != "bind" or "--enable-event-simulate" not in sys.argv:
    log("STOP: gebruik bind_opname.sh")
    os._exit(2)
os.makedirs(ARG[3], exist_ok=True)
if os.listdir(ARG[3]):
    log(f"STOP: {ARG[3]} is niet leeg")
    os._exit(2)
try:
    try:
        import ctypes
        ctypes.windll.user32.DisableProcessWindowsGhosting()
    except (AttributeError, OSError):
        pass
    cb_aan()
    thema_bind()
except Exception:       # noqa: BLE001
    import traceback
    traceback.print_exc()
    os._exit(1)
KLADBLOK = bpy.context.window_manager.clipboard
GANG = verloop()
bpy.app.timers.register(tik, first_interval=2.0, persistent=True)
