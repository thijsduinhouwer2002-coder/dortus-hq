"""E34 proef 1: met de hand geschilderde gewichten, en een zwaard dat vastzit aan een wapenbot. Druk op de knop.
OK: de knop weigert en alles staat er nog, OF beide oude groepen zijn ergens in het bestand terug te vinden (een groep of een bewaarde kopie van de mesh).
FOUT: het oude werk staat nergens meer in het bestand; na opslaan en sluiten is het dan weg."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import basis as b  # noqa: E402
import bpy  # noqa: E402


def overal():
    """Alle groepen in het bestand, ook van meshes die aan geen object hangen."""
    uit = []
    for me in list(bpy.data.meshes):
        t = bpy.data.objects.new("lees", me)
        uit += [(me.name, g.name, b.groep(t, g.name)) for g in t.vertex_groups]
        bpy.data.objects.remove(t)
    return uit


def proef():
    b.leeg()
    o = b.mesh("Lijf", b.LIJF + [((-1.0, 0, 1.5), (-1.0, -.8, 1.5), .03)])
    arm = b.rig("Rig", b.MENS + [("weapon_socket.R", "Hand.R", (-.95, 0, 1.5), (-.95, -.2, 1.5))])
    n = len(o.data.vertices)
    zwaard = range(n - 134, n)  # de laatste buis: 11 ringen van 12 en 2 middelpunten
    o.vertex_groups.new(name="Onderarm.L").add(list(range(140, 180)), 0.77, "REPLACE")
    o.vertex_groups.new(name="weapon_socket.R").add(list(zwaard), 1.0, "REPLACE")
    oud = {k: b.groep(o, k) for k in ("Onderarm.L", "weapon_socket.R")}
    b.kies(arm, o)
    gelukt, tekst = b.knop()
    alles = overal()
    kwijt = [k for k, w in oud.items() if not any(x == w for _m, _g, x in alles)]
    socket = "bestaat nog" if o.vertex_groups.get("weapon_socket.R") else "is verwijderd"
    return not kwijt, f"kwijt: {kwijt or 'niets'}; groep weapon_socket.R {socket}; knop {'klaar' if gelukt else 'geweigerd'}: {tekst[:300]}"


b.draai("p1 oude gewichten", proef)
