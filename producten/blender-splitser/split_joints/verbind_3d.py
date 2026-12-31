"""Pins and labels on every cut face, with the 3D checks (BVH of the model, in mm).

For each pair of neighboring cells we take the cross-section of the model on their shared plane
(doorsnede.py), let verbinders.py pick pin spots and a label spot, and check each pin in 3D here:
deep enough on both sides, enough wall around the whole hole, and not touching a hole of another face."""
import math

import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from . import doorsnede, verbinders
from .vertaal import t as vt

NUMMER_BODEM_MM = 0.6  # keep at least this much material under an engraved number
EXTRA_DIEPTE_MM = 0.3  # each hole is half a pin plus this much, so the pin always goes all the way in


def segment_afstand(p1, q1, p2, q2):
    """Shortest distance between segments p1-q1 and p2-q2 (mathutils Vectors)."""
    d1, d2, r = q1 - p1, q2 - p2, p1 - p2
    a, e, f = d1.dot(d1), d2.dot(d2), d2.dot(r)
    if a < 1e-12 and e < 1e-12:
        return (p1 - p2).length
    if a < 1e-12:
        s, t = 0.0, min(max(f / e, 0.0), 1.0)
    else:
        c = d1.dot(r)
        if e < 1e-12:
            t, s = 0.0, min(max(-c / a, 0.0), 1.0)
        else:
            b = d1.dot(d2)
            noemer = a * e - b * b
            s = min(max((b * f - c * e) / noemer, 0.0), 1.0) if noemer > 1e-12 else 0.0
            t = (b * s + f) / e
            if t < 0.0:
                t, s = 0.0, min(max(-c / a, 0.0), 1.0)
            elif t > 1.0:
                t, s = 1.0, min(max((b - c) / a, 0.0), 1.0)
    return ((p1 + d1 * s) - (p2 + d2 * t)).length


def as_vec(as_):
    v = Vector((0.0, 0.0, 0.0))
    v[as_] = 1.0
    return v


class Plaatser:
    def __init__(self, punten, driehoeken, opties):
        # tolist instead of a tuple per point: 5 s less on 1M polygons (speed test 24 nov)
        self.bvh = BVHTree.FromPolygons(np.asarray(punten).tolist(), np.asarray(driehoeken).tolist())
        self.opties = opties
        self.gaten = {}  # cell ijk -> list of (start, end, r) in mm, for the distance between holes

    def binnen_wand(self, q, wand):
        co, normaal, _i, afstand = self.bvh.find_nearest(q)
        if co is None:
            return False
        return (q - co).dot(normaal) < 0 and afstand >= wand

    def toets(self, punt, as_, r_gat, diepte, cellen):
        n = as_vec(as_)
        wand = self.opties["wand"]
        for teken in (1.0, -1.0):
            hit = self.bvh.ray_cast(punt, n * teken)
            if hit[0] is None or hit[3] < diepte + wand:
                return False
        e1 = as_vec((as_ + 1) % 3)
        e2 = as_vec((as_ + 2) % 3)
        marge = wand + 0.03  # a little more than asked: the check per piece afterwards measures the same points
        for teken in (1.0, -1.0):  # the bottom of each hole first: most spots that are wrong fail here
            if not self.binnen_wand(punt + n * (teken * diepte), marge):
                return False
        for z in np.concatenate([np.linspace(diepte, 0.0, 6), np.linspace(-diepte, 0.0, 6)[:-1]]):
            for k in range(16):
                hoek = 2 * math.pi * k / 16
                q = punt + n * float(z) + (e1 * math.cos(hoek) + e2 * math.sin(hoek)) * r_gat
                if not self.binnen_wand(q, marge):
                    return False
        a, b = punt - n * diepte, punt + n * diepte
        for ijk in cellen:
            for (p2, q2, r2) in self.gaten.get(ijk, ()):
                if segment_afstand(a, b, p2, q2) < r_gat + r2 + wand:
                    return False
        return True

    def nummer_past(self, punt, as_, breed, h, diepte, richting=None, buursnedes=()):
        """True when the model is deep enough on both sides of the cut under the whole number: an engraving through a
        thin sliver would come out on the other side. buursnedes: the other cuts on this axis (mm), a thin slab between
        two cuts is just as thin."""
        if any(0.001 < abs(s - punt[as_]) < diepte + NUMMER_BODEM_MM for s in buursnedes):
            return False
        n = as_vec(as_)
        lang = Vector(richting) if richting else as_vec((as_ + 1) % 3)
        dwars = n.cross(lang)
        for a in np.linspace(-0.5, 0.5, 7):
            for b in np.linspace(-0.5, 0.5, 4):
                p = punt + lang * float(a * breed) + dwars * float(b * h)
                for teken in (1.0, -1.0):
                    hit = self.bvh.ray_cast(p, n * teken)
                    if hit[0] is None or hit[3] < diepte + NUMMER_BODEM_MM:
                        return False
        return True

    def voeg_toe(self, punt, as_, r_gat, diepte, cellen):
        n = as_vec(as_)
        for ijk in cellen:
            self.gaten.setdefault(ijk, []).append((punt - n * diepte, punt + n * diepte, r_gat))


def _per_paar(us, vs, binnen, kl, delen, ijk_p, ijk_q, as_, c, punt3):
    """(key p, key q, labels, islands, clearance) per pair of parts on this face. Without delen: the two cells."""
    if delen is None:
        return [(ijk_p, ijk_q, *doorsnede.eilanden(binnen), kl)]
    if len(delen.in_cel(ijk_p)) == 1 == len(delen.in_cel(ijk_q)):
        sl_p, sl_q = delen.in_cel(ijk_p)[0], delen.in_cel(ijk_q)[0]
        return [(sl_p, sl_q, *doorsnede.eilanden(binnen), kl)] if sl_p != sl_q else []
    # several parts in one cell: ask per grid point. Two legs less than a grid step apart look like one island, and
    # then one of them got no pin and no note (review of 25 dec 2026)
    paren = {}
    for i, j in zip(*np.nonzero(binnen)):
        punt = punt3(float(us[j]), float(vs[i]))
        sl_p, sl_q = delen.van(ijk_p, as_, c, punt), delen.van(ijk_q, as_, c, punt)
        if sl_p is not None and sl_q is not None and sl_p != sl_q:
            paren.setdefault((sl_p, sl_q), []).append((i, j))
    uit = []
    for (sl_p, sl_q), plek in sorted(paren.items()):
        eigen = np.zeros_like(binnen)
        eigen[tuple(np.array(plek).T)] = True
        uit.append((sl_p, sl_q, *doorsnede.eilanden(eigen), doorsnede.klaring(us, vs, eigen)))
    return uit


def plan_alles(punten, driehoeken, cellen, nummers, grenzen, opties, label_aan, delen=None, alleen=None, pl=None,
               telling=None):
    """cellen: ijk -> (mn, mx) mm. nummers: key -> piece number; the key is the cell ijk, unless delen
    (brokken.Delen) is given: it knows which part has a point on its cut face. Then one
    face between two cells can belong to several pairs of parts, and to no pair where a part goes on past the cut.
    alleen: only this (axis, cut number); pl: a Plaatser to use again; telling: list that gets (area, connectors, cells,
    places) per face (these three for verbindt.py).
    Returns (gaten per ijk, labels per ijk, pennen [(d, vorm, count)] with vorm "rond" or "D", meldingen)."""
    pl = pl or Plaatser(punten, driehoeken, opties)
    gaten, labels, meldingen, pennen = {}, {}, [], {}
    # pins: half a pin plus a little per side; magnets: the magnet plus a little (opties["diepte"])
    diepte = opties.get("diepte", opties.get("pen_lengte", 0.0) / 2.0 + EXTRA_DIEPTE_MM)
    soort = opties.get("soort", "pen")
    for as_ in range(3):
        ua, va = doorsnede.assen(as_)
        for t in range(1, len(grenzen[as_]) - 1):
            if alleen is not None and alleen != (as_, t):
                continue
            c = grenzen[as_][t]
            segs = doorsnede.snijlijnen(punten, driehoeken, as_, c)
            if len(segs) == 0:
                continue
            smin, smax = segs.reshape(-1, 2).min(axis=0), segs.reshape(-1, 2).max(axis=0)
            for ijk_p in sorted(cellen):
                if ijk_p[as_] != t - 1:
                    continue
                ijk_q = tuple(t if i == as_ else ijk_p[i] for i in range(3))
                if ijk_q not in cellen:
                    continue
                mn_p, mx_p = cellen[ijk_p]
                mn_q, mx_q = cellen[ijk_q]
                rect = (max(mn_p[ua], smin[0]), max(mn_p[va], smin[1]), min(mx_p[ua], smax[0]), min(mx_p[va], smax[1]))
                if rect[2] - rect[0] <= 0 or rect[3] - rect[1] <= 0:
                    continue
                h = min(2.0, max(0.3, max(rect[2] - rect[0], rect[3] - rect[1]) / 150.0))
                us, vs, binnen = doorsnede.raster(segs, rect, h)
                if not binnen.any():
                    continue
                # the cell edges inside the plane are cut faces too: keep the pins away from them
                kl_vlak = (doorsnede.klaring_1121 if opties.get("als_1121") else doorsnede.klaring)(us, vs, binnen)
                dik = min(c - mn_p[as_], mx_q[as_] - c)

                def punt3(u_, v_):
                    p = [0.0, 0.0, 0.0]
                    p[as_], p[ua], p[va] = c, u_, v_
                    return Vector(p)

                for sl_p, sl_q, lab, n_eil, kl in _per_paar(us, vs, binnen, kl_vlak, delen, ijk_p, ijk_q, as_, c, punt3):
                    np_, nq = nummers[sl_p], nummers[sl_q]
                    naam = vt("Cut {}-{}", np_, nq)

                    def toets(u_, v_, r_gat):
                        if dik < diepte + opties["wand"]:
                            return False
                        return pl.toets(punt3(u_, v_), as_, r_gat, diepte, (ijk_p, ijk_q))

                    tekst_p, tekst_q = verbinders.label_tekst(np_, nq), verbinders.label_tekst(nq, np_)
                    uitslag = verbinders.plan_vlak(us, vs, lab > 0, kl, lab, n_eil, opties, toets, tekst_p)
                    # thin wall: pins in inner bosses (binnenblok.py), not magnets or rods
                    if opties.get("naven") and soort == "pen":
                        from . import binnenblok  # here, not on top: Pin Cut shares this file and has no binnenblok.py
                        binnenblok.vul_aan(pl, uitslag, us, vs, lab, kl, punt3, as_, rect, dik, diepte, opties,
                                           (ijk_p, ijk_q), naam)
                    if opties.get("smal_mm"):  # curved cut: a sliver beside the real face is no joint, so no note either
                        breed = [2.0 * float(kl[lab == eil["eiland"]].max()) for eil in uitslag]
                        if breed and max(breed) >= opties["smal_mm"]:
                            uitslag = [eil for eil, br in zip(uitslag, breed) if br >= opties["smal_mm"]]
                    if telling is not None:
                        telling += [(eil["oppervlak"], len(eil["pennen"]), (ijk_p, ijk_q), [tuple(punt3(u_, v_)) for u_, v_, _d in eil["pennen"]])
                                    for eil in uitslag]
                    for eil in uitslag:
                        naaf_van = {(round(q[ua], 6), round(q[va], 6)): list(maat) for q, *maat in eil.get("naven", ())}
                        for (u_, v_, d) in eil["pennen"]:
                            r_gat = d / 2.0 + opties["speling"]
                            p3 = punt3(u_, v_)
                            naaf = naaf_van.get((round(u_, 6), round(v_, 6)))
                            if naaf is None:  # a boss is in pl already, with its own radius
                                pl.voeg_toe(p3, as_, r_gat, diepte, (ijk_p, ijk_q))
                            gat = {"p": list(p3), "as": as_, "r_gat": r_gat, "diepte": diepte, "pen_d": d,
                                   "snede": c}
                            if naaf is not None:
                                gat["naaf"] = naaf
                            if soort in ("magneet", "staaf"):
                                gat["soort"], gat[soort] = soort, opties[soort]
                            vorm = "D" if eil.get("d_pen") else "rond"
                            if vorm == "D":  # one hole shape through both pieces: the flat lines up by itself
                                gat["vorm"], gat["vlak_as"] = "D", ua
                                gat["vlak"] = verbinders.d_vlak_gat(d, opties["speling"])
                            gaten.setdefault(sl_p, []).append(dict(gat, teken=1, buur=nq))
                            gaten.setdefault(sl_q, []).append(dict(gat, teken=-1, buur=np_))
                            if soort == "pen":  # magnets and rods are bought, not printed: no pin plate
                                pennen[(d, vorm)] = pennen.get((d, vorm), 0) + 1
                        if eil["melding"]:
                            if eil.get("naven"):
                                meldingen.append(eil["melding"])
                            elif dik < diepte + opties["wand"]:
                                wat = vt({"magneet": "a magnet", "staaf": "a rod"}.get(soort, "a pin"))
                                meldingen.append(vt("{}: piece only {:.1f} mm thick here, {} needs {:.1f} mm. Glue this joint", naam, dik, wat, diepte + opties['wand']))
                            else:
                                meldingen.append(vt("{}: {}", naam, eil['melding']))
                        if label_aan and eil["label"] and not opties.get("als_1121"):
                            lu, lv, lh, ld = eil["label"]
                            r3 = [0.0, 0.0, 0.0]
                            r3[ua], r3[va] = ld or (1.0, 0.0)
                            lb = verbinders.label_maat(max(tekst_p, tekst_q, key=len), lh)[0]
                            if not pl.nummer_past(punt3(lu, lv), as_, lb, lh, opties.get("label_diepte", 0.6), r3,
                                                   grenzen[as_]):
                                eil["label"] = None
                        if label_aan and eil["label"]:
                            u_, v_, hh, d2 = eil["label"]
                            p3 = list(punt3(u_, v_))
                            richting = None
                            if d2 is not None:
                                r3 = [0.0, 0.0, 0.0]
                                r3[ua], r3[va] = d2
                                richting = r3
                            breed = verbinders.label_maat(max(tekst_p, tekst_q, key=len), hh)[0]
                            for sl, tk, tt in ((sl_p, 1, tekst_p), (sl_q, -1, tekst_q)):
                                labels.setdefault(sl, []).append({"tekst": tt, "p": p3, "as": as_, "teken": tk, "h": hh,
                                                                   "richting": richting, "breed": breed})
                        elif label_aan and eil["oppervlak"] > 4.0:
                            meldingen.append(vt("{}: no room for the number on a part of this face", naam))
    return gaten, labels, [(d, vorm, n) for (d, vorm), n in sorted(pennen.items())], meldingen
