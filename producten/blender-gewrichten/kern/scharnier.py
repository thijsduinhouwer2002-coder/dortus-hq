"""Scharnier met eindstop zonder Blender: assen, maten (knokkel, wangen, stopvlakken), reik van de snede, echte
eindstop en de doorsneden van de snede. Overgenomen uit Pro 1.2.16 (click_joints/betaald/scharnier_vorm.py),
uitkomst gelijk (kern/tests/test_pro_gelijk.py).

Frame: numpy 4x4 met oorsprong op het scharnierpunt, X = scharnieras H, Y = buigkant, Z = lidas (rechtshandig).
Maten die de vorm van het model nodig hebben, vragen een `huid` (zie kern/__init__.py).
"""
import math

import numpy as np

STANDEN = (90, 115, 135)
STAND_STANDAARD = 115
ACHTER = 0.15     # e = ACHTER keer de dikte langs de buigkant
KNOKKEL = 0.35    # R = KNOKKEL keer de halve dikte
WANG = 0.20       # Rn = R + s + WANG keer de halve dikte
MARGE = 0.0       # graden onder de stand
TE_DUN = "Too thin here for a hinge. Try a thicker spot."
BUITEN = "Put the 3D cursor inside the mesh to place a hinge."
VOORKEUR_MIN = 0.05
SCHUIN = 44.0       # graden: schuine onderkant van de wang van A aan de voorkant (hoogstens 45 overhang)
SCHUIN_MARGE = 4.0
BIJDRAAI_GRADEN = (0.2, -0.2, 0.7, -0.7)


def _eenheid(v):
    v = np.asarray(v, dtype=float)
    n = np.linalg.norm(v)
    return v / n if n > 0 else v


def frame_scharnier(punt, h, buig, lid):
    """Matrix met oorsprong op het punt, X = H, Y = buigkant, Z = lidas (rechtshandig)."""
    m = np.eye(4)
    m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = h, buig, lid, punt
    return m


def scharnier_assen(lid, kijk=None, omhoog=None, cursor_x=None, cursor_y=None, omdraaien=False):
    """(H, buigkant, lidas, hoek tussen kijkrichting en lidas in graden) of None als de kijkhoek te klein is.
    Met een kijkrichting komt H uit de kijkrichting en de buigkant uit omhoog; zonder (as-bron Cursor) uit de X- en
    Y-as van de cursor. omdraaien (Flip bend) keert H en de buigkant samen om."""
    lid = _eenheid(lid)
    if kijk is not None:
        kijk = np.asarray(kijk, dtype=float)
        if np.linalg.norm(kijk) > 0:
            hoek = math.degrees(math.acos(max(-1.0, min(1.0, float(np.dot(lid, _eenheid(kijk)))))))
        else:
            hoek = 0.0
        hoek = min(hoek, 180.0 - hoek)
        if hoek < 30.0:
            return None
        h = _eenheid(kijk - lid * np.dot(kijk, lid))
        voorkeur = omhoog
    else:
        hoek = 90.0
        cursor_x = np.asarray(cursor_x, dtype=float)
        h = _eenheid(cursor_x - lid * np.dot(cursor_x, lid))
        voorkeur = cursor_y
    buig = _eenheid(np.cross(lid, h))
    if voorkeur is not None and np.linalg.norm(voorkeur) > 0 and np.dot(buig, _eenheid(voorkeur)) < -VOORKEUR_MIN:
        h, buig = -h, -buig
    if omdraaien:
        h, buig = -h, -buig
    return h, buig, lid, hoek


def _punt(frame, p):
    return frame[:3, :3] @ np.asarray(p, dtype=float) + frame[:3, 3]


def _richting(frame, r):
    return _eenheid(frame[:3, :3] @ np.asarray(r, dtype=float))


def straal_tot_huid(huid, frame, richting):
    """Afstand van de oorsprong van het frame tot de huid langs een richting in het frame, of None. Mist de straal
    (precies langs een ribbe van een laagpoly lid), dan een fractie om de lidas gedraaid opnieuw."""
    oorsprong = frame[:3, 3]
    t = huid.ray_cast(oorsprong, _richting(frame, richting))
    if t is not None:
        return t
    x, y, z = richting
    for graden in BIJDRAAI_GRADEN:
        a = math.radians(graden)
        r = (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), z)
        t = huid.ray_cast(oorsprong, _richting(frame, r))
        if t is not None:
            return t
    return None


def _vlak_stralen(x, e, s, alfa):
    ca, sa = math.cos(alfa), math.sin(alfa)
    return (("A", (x, -e - s / 2 * sa, -s / 2 * ca), (0, ca, -sa)),
            ("B", (x, -e - s / 2 * sa, s / 2 * ca), (0, ca, sa)))


def vlak_lengte(huid, frame, e, s, alfa, wx, t_min):
    """Grootste min(t_A, t_B) over doorsneden x = 0 en +-0,4 wx, of None als een straal mist. Een treffer korter
    dan t_min telt als misser."""
    beste = None
    for x in (0.0, -0.4 * wx, 0.4 * wx):
        lengtes = []
        for _letter, start, richting in _vlak_stralen(x, e, s, alfa):
            t = huid.ray_cast(_punt(frame, start), _richting(frame, richting))
            if t is None or t < t_min:
                break
            lengtes.append(t)
        if len(lengtes) == 2:
            t = min(lengtes)
            beste = t if beste is None else max(beste, t)
    return beste


def vlak_reik(huid, frame, e, s, alfa, wx, t_min, kant=None):
    """Langste treffer van de stopvlakken over vijf doorsneden langs H, alleen vanaf een voet binnen de huid, of
    None. Met kant "A" of "B" alleen het stopvlak van dat deel."""
    beste = None
    for x in (0.0, -0.4 * wx, 0.4 * wx, -0.8 * wx, 0.8 * wx):
        for letter, start, richting in _vlak_stralen(x, e, s, alfa):
            if kant is not None and letter != kant:
                continue
            o = _punt(frame, start)
            if huid.buiten(o):
                continue
            t = huid.ray_cast(o, _richting(frame, richting))
            if t is not None and t >= t_min:
                beste = t if beste is None else max(beste, t)
    return beste


def maten(huid, frame, s, stand, u=1.0):
    """Maten van het scharnier, of (None, reden) als het lid te dun is of het punt buiten het model ligt.
    s: speling in eenheden, stand: eindstop in graden (90, 115 of 135), u: eenheden per mm."""
    zij = [straal_tot_huid(huid, frame, r) for r in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0))]
    if any(z is None for z in zij):
        return None, BUITEN
    wx = min(zij[0], zij[1])
    wy = min(zij[2], zij[3])
    e = ACHTER * 2 * wy
    r = KNOKKEL * wy
    rn = r + s + WANG * wy
    tw = wx / 3 - s / 2
    if tw < 0.6 * u or (wy - e) - (rn + s / 2) < 0.3 * u or r < 0.6 * u:
        return None, TE_DUN
    r_buiten = zij[2] + e
    alfa = math.radians(stand - MARGE) / 2
    t = r_buiten / math.cos(alfa)
    for _ in range(8):
        t_nieuw = vlak_lengte(huid, frame, e, s, alfa, wx, rn + s)
        if t_nieuw is not None:
            t = t_nieuw
        theta_s = s / t
        alfa = (math.radians(stand - MARGE) - theta_s) / 2
    r_lip = zij[3] - e
    return {"t_reik": vlak_reik(huid, frame, e, s, alfa, wx, rn + s),
            "t_reik_a": vlak_reik(huid, frame, e, s, alfa, wx, rn + s, "A"),
            "t_reik_b": vlak_reik(huid, frame, e, s, alfa, wx, rn + s, "B"), "s": s, "e": e, "r_lip": r_lip,
            "r": r, "rn": rn, "tw": tw, "wx": wx, "wy": wy, "stand": stand,
            "alfa": alfa, "theta_s": theta_s, "r_buiten": r_buiten, "t_vlak": t}, ""


def reik(m):
    """Hoe ver het scharnier langs de lidas van de snede reikt, naar beide kanten."""
    return max(m["t_vlak"] * math.sin(m["alfa"]), m["rn"], m["lip"]) + m["s"]


def snede_reik(m):
    """Hoe ver de snede het lid echt in gaat: het langste stopvlak tot de huid, hoogstens 1,2 keer de reik plus s."""
    r = reik(m)
    t = m.get("t_reik")
    if t is None:
        return r
    return min(max(r, t * math.sin(m["alfa"]) + m["s"]), 1.2 * r + m["s"])


def snede_reik_kant(m, kant):
    """Reik van de snede aan één kant ("A" of "B"), nooit meer dan snede_reik en nooit minder dan reik."""
    volle = snede_reik(m)
    t = m.get("t_reik_a" if kant == "A" else "t_reik_b")
    if t is None:
        return volle
    r = reik(m)
    return min(volle, min(max(r, t * math.sin(m["alfa"]) + m["s"]), 1.2 * r + m["s"]))


def stop_graden(alfa, theta_s):
    """De echte eindstop in graden: 2a + s/t."""
    return math.degrees(2 * alfa + theta_s)


def in_veelhoek(y, z, punten):
    """Ligt (y, z) binnen de veelhoek? (straal naar +y, oneven aantal kruisingen)."""
    binnen = False
    for i in range(len(punten)):
        (y1, z1), (y2, z2) = punten[i], punten[(i + 1) % len(punten)]
        if (z1 > z) != (z2 > z) and y < y1 + (z - z1) * (y2 - y1) / (z2 - z1):
            binnen = not binnen
    return binnen


def onder_b(m, g):
    """Doorsnede (y, z) van alles onder deel B (achterstop op +s/2, wig op hoek +a), in een vierkant van 2g."""
    yp, s, ta = -m["e"], m["s"], math.tan(m["alfa"])
    c = s / (2 * math.cos(m["alfa"]))
    y_top = yp + (g - c) / ta
    if y_top < g - 1e-3:
        return [(-g, -g), (g, -g), (g, g), (y_top, g), (yp, c), (yp, s / 2), (-g, s / 2)]
    return [(-g, -g), (g, -g), (g, c + (g - yp) * ta), (yp, c), (yp, s / 2), (-g, s / 2)]


def boven_a(m, g):
    """Doorsnede (y, z) van alles boven deel A (achterstop op -s/2, wig op hoek -a)."""
    yp, s, ta = -m["e"], m["s"], math.tan(m["alfa"])
    c = s / (2 * math.cos(m["alfa"]))
    y_bodem = yp + (g - c) / ta
    if y_bodem < g - 1e-3:
        return [(-g, -s / 2), (yp, -s / 2), (yp, -c), (y_bodem, -g), (g, -g), (g, g), (-g, g)]
    return [(-g, -s / 2), (yp, -s / 2), (yp, -c), (g, -c - (g - yp) * ta), (g, g), (-g, g)]


def afschuin(m, g):
    """Doorsnede (y, z) van de schuine snede onder de wang van A aan de voorkant (hoogstens SCHUIN graden
    overhang als A rechtop print), of None als die niet nodig is."""
    rho, s = m["rn"] - m["s"] / 2, m["s"]
    phi = math.radians(SCHUIN)
    theta_j = m["alfa"] + math.asin(min(1.0, s / (2 * rho)))
    if theta_j <= phi:
        return None
    d = rho * math.cos(theta_j + math.radians(SCHUIN_MARGE) - phi)
    ny, nz, ty, tz = math.cos(phi), -math.sin(phi), math.sin(phi), math.cos(phi)
    cy, cz = -m["e"] + ny * d, nz * d
    return [(cy - ty * g, cz - tz * g), (cy + ty * g, cz + tz * g),
            (cy + (ty + ny) * g, cz + (tz + nz) * g), (cy + (ny - ty) * g, cz + (nz - tz) * g)]


def kant(frame, m, p):
    """"A" of "B": op welk deel een punt p (wereld) na deze snede ligt."""
    q = np.linalg.inv(np.asarray(frame, dtype=float)) @ np.append(np.asarray(p, dtype=float), 1.0)
    g = 2.0 * max(abs(q[1]), abs(q[2])) + 20.0 * m["rn"] + 1.0
    return "A" if in_veelhoek(q[1], q[2], onder_b(m, g)) else "B"
