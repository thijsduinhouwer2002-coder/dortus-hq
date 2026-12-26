"""Pro 1.2.25 (R9, 12 dec): dunne kleding (rok, cape, frutsels) blijft, met dikte, in plaats van weg te vallen.

Waarom (GEZIEN 12 dec, 5.3.0, AvatarSample_D op 300 mm, Pro 1.2.24): naden.vrije_vellen_weg haalde de rokpanelen weg
vóór de remesh (#979). In de STL's lag 92% van de rok verder dan 1 mm van het origineel: de koper kreeg een figuur in
ondergoed, zonder melding. Nu krijgen zulke vellen standaard een dikte en blijven ze. Wie ze toch weg wil, kiest
"Leave it out" bij Thin clothing (Pro-paneel, boven stap 1).

Dikte: VEL_DIK van de langste zijde, minstens VEL_VOXELS voxels (anders valt het vel alsnog weg in de remesh).
Proef 12 dec (GEZIEN, D op 300 mm, Figure from rig): 0,0025 (0,75 mm) gaf 9 van 9 en de rok helemaal in de delen;
0,004 (1,2 mm) gaf 7 van 9 (de rok wordt een schil om de dijen, beide heupen vallen af, zoals #979 al zag).
bmesh.ops.solidify gaf op D twee punten in de schoenvellen 100 mm onder de voet (schilfactor bij een scherpe hoek,
GEZIEN): daarom hier een eigen schil met een vaste afstand langs de normaal.
"""
import bmesh
import bpy

VEL_DIK = 0.0025
VEL_VOXELS = 1.5

# Gezet door naden.dichte_kopie vlak voor Make watertight: voxel in de eigen eenheden van de mesh, en wat er gebeurde.
STAND = {"voxel": 0.0, "dik": 0, "weg": 0, "dikte": 0.0}

KEUZES = (("KEEP", "Add thickness", "Keep it: thin clothing like a skirt, cape or frill gets a little thickness and "
           "stays in the figure, instead of being lost"),
          ("LEAVE", "Leave it out", "Leave thin clothing out of the figure (as before 1.2.25)"))


def houden():
    """True als dunne kleding dikte krijgt (standaard), False bij "Leave it out"."""
    wm = getattr(bpy.context, "window_manager", None)
    return getattr(wm, "cj_dunne_kleding", "KEEP") != "LEAVE"


def begin(voxel_eigen):
    STAND.update(voxel=float(voxel_eigen), dik=0, weg=0, dikte=0.0)


def dikte(lang):
    # keuring K2: gesloten.veilige_voxel maakt de voxel groter bij een groot model (lang / MAX_VOXELS); dan ook de schil
    from .. import gesloten
    return max(VEL_DIK * lang, VEL_VOXELS * max(STAND["voxel"], lang / gesloten.MAX_VOXELS))


def dik_maken(bm, vlakken, t):
    """Vellen (vlakken zonder dikte) een dichte schil van dikte t geven, naar binnen (tegen de normaal in).

    Elk punt schuift precies t langs zijn eigen normaal: geen schilfactor, dus geen pieken bij scherpe hoeken.
    Open randen krijgen een zijkant. Uitkomst: elke rand van het vel heeft daarna twee vlakken."""
    if not vlakken:
        return
    bm.normal_update()
    vlak_set = set(vlakken)
    randen = []  # (a, b) zoals het vlak ze doorloopt, voor elke open rand van het vel
    for f in vlakken:
        for lp in f.loops:
            e = lp.edge
            if sum(1 for g in e.link_faces if g in vlak_set) == 1:
                randen.append((lp.vert, lp.link_loop_next.vert))
    # Geen set: de volgorde daarvan hangt aan het geheugenadres, dus dezelfde knop op hetzelfde model gaf elke keer een
    # iets andere mesh en soms een ander gewricht (23 dec, goblin 150 mm).
    punten = list(dict.fromkeys(v for f in vlakken for v in f.verts))
    nieuw = {}
    for v in punten:
        n = v.normal.copy()
        if n.length < 0.5:  # punt zonder bruikbare normaal: gemiddelde van zijn vlakken in het vel
            for f in v.link_faces:
                if f in vlak_set:
                    n += f.normal
        if n.length > 1e-9:
            n.normalize()
        nieuw[v] = bm.verts.new(v.co - n * t)
    for f in vlakken:
        try:
            bm.faces.new([nieuw[v] for v in reversed(f.verts)])
        except ValueError:  # vlak bestaat al (dubbel vlak in het vel)
            pass
    for a, b in randen:
        try:
            bm.faces.new((b, a, nieuw[a], nieuw[b]))
        except ValueError:
            pass
    bm.normal_update()


def tel(dik, weg, t):
    STAND["dik"] += dik
    STAND["weg"] += weg
    if dik:
        STAND["dikte"] = t


def dubbel_tekst(ob):
    """R10 (1.2.26): welke dubbele meshes (zelfde vorm op dezelfde plek) niet mee gingen; leeg als er geen waren."""
    namen = list(ob.get("cj_dubbel", None) or [])
    if not namen:
        return ""
    from .dubbel import lijst
    return (f"Skipped {len(namen)} duplicate mesh{'es' if len(namen) > 1 else ''} (same shape in the same place: "
            f"{lijst(namen)})")


def tekst(ob, overgeslagen=()):
    """Melding voor de koper over dunne kleding op deze dichte kopie (object of dict); leeg als er geen was."""
    t = _tekst(ob, overgeslagen)
    d = dubbel_tekst(ob)
    return f"{d}. {t}" if d and t else (d or t)


def _tekst(ob, overgeslagen=()):
    dik, weg = int(ob.get("cj_vellen_dik", 0)), int(ob.get("cj_vellen_weg", 0))
    if dik:
        mm = float(ob.get("cj_vel_dikte_mm", 0.0))
        t = (f"Thin clothing kept: {dik} thin piece{'s' if dik > 1 else ''} (skirt, cape or frill) got "
             f"{mm:.2f} mm thickness and {'stay' if dik > 1 else 'stays'} in the figure")
        if overgeslagen:
            t += ". If a hip or shoulder was skipped, the thickened clothing may cover it: set Thin clothing to " \
                 "Leave it out and try again"
        return t
    if weg:
        return (f"{weg} thin piece{'s' if weg > 1 else ''} of clothing (skirt, cape or frill) left out, as set under "
                "Thin clothing")
    return ""


def teken(layout, context):
    """Pro-paneel boven stap 1: de keuze vóór Make watertight of Figure from rig, de uitkomst erna."""
    ob = getattr(context, "active_object", None)
    wm = getattr(context, "window_manager", None)
    if ob is None or ob.type != "MESH" or ob.get("cj_deel") or wm is None or not hasattr(wm, "cj_dunne_kleding"):
        return
    if ob.get("cj_bron"):  # al een dichte kopie: laat zien wat er met dunne kleding gebeurde
        dik, weg = int(ob.get("cj_vellen_dik", 0)), int(ob.get("cj_vellen_weg", 0))
        if dik:
            layout.label(text=f"Thin clothing kept, {float(ob.get('cj_vel_dikte_mm', 0.0)):.2f} mm thick",
                         icon="MOD_SOLIDIFY")
        elif weg:
            layout.label(text="Thin clothing left out", icon="INFO")
        n = len(ob.get("cj_dubbel", None) or [])
        if n:  # R10: zo ziet de koper dat zijn tweede kopie niet meetelde
            layout.label(text=f"Skipped {n} duplicate mesh{'es' if n > 1 else ''}", icon="INFO")
        return
    from . import rig
    if rig.zoek_armature(ob) is None and not ("cj_gesloten" in ob and not ob["cj_gesloten"]):
        return
    vak = layout.box().column(align=True)  # schermbeeld 12 dec: "Keep it (add thickn..." viel af in de smalle zijbalk
    vak.label(text="Thin clothing (skirt, cape):", icon="MOD_SOLIDIFY")
    vak.row(align=True).prop(wm, "cj_dunne_kleding", expand=True)


def register():
    bpy.types.WindowManager.cj_dunne_kleding = bpy.props.EnumProperty(
        name="Thin clothing", items=KEUZES, default="KEEP",
        description="What Make watertight and Figure from rig do with clothing that has no thickness")


def unregister():
    if hasattr(bpy.types.WindowManager, "cj_dunne_kleding"):
        del bpy.types.WindowManager.cj_dunne_kleding
