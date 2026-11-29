"""Pro 1.2.11, issue 455: "Figure from rig" vanuit het paneel met as-bron View direction.

De knop in het paneel heeft een 3D-weergave (gewricht.kijk_regio vindt space_data.region_3d). De rig zet de cursor
per bot langs het bot, maar de kern en het scharnier kozen bij View direction de as langs de kijkrichting: elke kogel
(schouder, heup) dwars door het lid en elk scharnier met de kijkrichting als scharnieras. Alle andere rig-toetsen
draaien zonder 3D-weergave of met as-bron 3D cursor, dus geen toets zag dit.

Figuur uit toetsen_rig_armen (lang, benen 90 mm, armen horizontaal langs X). De achtergrond heeft geen 3D-weergave,
dus kijk_regio geeft hier een vast vooraanzicht terug (kijkt naar +Y), in gewricht en in betaald.scharnier.
Eisen:
(a) referentie met as-bron 3D cursor: schouders en ellebogen geplaatst;
(b) met View direction en vooraanzicht: dezelfde gewrichten geplaatst als bij (a);
(c) elke kogel met zijn as langs het bot (< 5 graden): schouders langs X, heupen langs Z;
(d) elk scharnier met dezelfde scharnieras als bij (a) (< 5 graden), dus niet langs de kijkrichting;
(e) na afloop staat de as-bron van de koper weer op View direction.
Blender voor 4.5 (alleen Exact): bekende losse boolean-fout op deze figuur (zie toetsen_rig_armen), dus daar alleen
de gewrichten die in beide runs lukken, wel minstens de schouders en ellebogen.
Gebruik: blender -b --factory-startup --python e2e/toetsen_rig_kijk.py -- <betaalde zip>
"""
import math
import os
import sys

import bpy
from mathutils import Euler, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import toetsen_rig_armen as tra  # noqa: E402

FOUT = []
EIGEN = "bl_ext.user_default.click_joints"
KIJK = Vector((0, 1, 0))


class _Voor:
    view_rotation = Euler((math.pi / 2, 0, 0)).to_quaternion()  # vooraanzicht: kijkt naar +Y, omhoog +Z


def log(t):
    print(f"[cj-rigkijk] {t}", flush=True)


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)


def hoek(a, b, teken=False):
    """Hoek in graden tussen twee richtingen; zonder teken telt -a als dezelfde richting."""
    a, b = Vector(a).normalized(), Vector(b).normalized()
    d = a.dot(b) if teken else abs(a.dot(b))
    return math.degrees(math.acos(max(-1.0, min(1.0, d))))


def run(as_bron):
    tra.figuur(90.0)
    bpy.context.scene.click_joints.as_bron = as_bron
    r, per, delen, over, _fig = tra.uitvoeren()
    assen = {}
    for o in delen:
        naam = o.get("cj_naam")
        if naam and o.get("cj_deel") == "B" and "cj_as" in o:
            assen[naam] = (o.get("cj_soort"), Vector(o["cj_as"]), Vector(o.get("cj_scharnier_as", (0, 0, 0))),
                           o.get("cj_as_bron"))
    log(f"{as_bron}: {r}; geplaatst {sorted(per)}; overgeslagen: {over}")
    return per, assen, over


def main():
    zip_pad = sys.argv[sys.argv.index("--") + 1]
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    gewricht = sys.modules[EIGEN + ".gewricht"]
    scharnier = sys.modules[EIGEN + ".betaald.scharnier"]
    oud_g, oud_s = gewricht.kijk_regio, scharnier.kijk_regio
    oud = bpy.app.version < (4, 5, 0)
    nodig = [f"{k} {w}" for k in ("Left", "Right") for w in ("shoulder", "elbow")]

    per_c, assen_c, _ = run("CURSOR")
    check(all(n in per_c for n in nodig), f"(a) 3D cursor: schouders en ellebogen geplaatst ({sorted(per_c)})")

    gewricht.kijk_regio = lambda _context: _Voor()
    scharnier.kijk_regio = lambda _context: _Voor()
    try:
        per_k, assen_k, over_k = run("KIJK")
        inst = bpy.context.scene.click_joints
        check(inst.as_bron == "KIJK", f"(e) as-bron van de koper terug op View direction ({inst.as_bron})")
    finally:
        gewricht.kijk_regio, scharnier.kijk_regio = oud_g, oud_s

    if oud:
        check(all(n in per_k for n in nodig), f"(b) 4.2: schouders en ellebogen ook met View direction ({sorted(per_k)})")
    else:
        check(sorted(per_k) == sorted(per_c), f"(b) dezelfde gewrichten als met 3D cursor ({sorted(per_k)} / {sorted(per_c)})")

    botrichting = {"shoulder": Vector((1, 0, 0)), "hip": Vector((0, 0, 1))}
    for naam in sorted(set(per_k) & set(per_c)):
        if naam not in assen_k:
            check(False, f"{naam}: deel B met as niet gevonden")
            continue
        soort, as_, h, bron = assen_k[naam]
        wat = naam.split()[-1]
        if wat in botrichting:
            g = hoek(as_, botrichting[wat])
            check(g < 5.0, f"(c) kogel {naam}: as langs het bot ({g:.2f} graden, as {tuple(round(c, 3) for c in as_)}, "
                           f"kijkrichting {hoek(as_, KIJK):.1f} graden, bron {bron})")
        elif naam in assen_c:
            g = hoek(h, assen_c[naam][2])
            check(g < 5.0, f"(d) scharnier {naam}: scharnieras gelijk aan 3D cursor ({g:.2f} graden, "
                           f"H {tuple(round(c, 3) for c in h)}, bron {bron})")
    log(f"KLAAR {len(FOUT)} FOUT")


if __name__ == "__main__":
    main()
