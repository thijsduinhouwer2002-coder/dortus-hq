"""Pro 1.2.30: extra plek voor de nekkogel van Figure from rig (rig._uit_rig), na alle gewone plekken.

Onderzoek 15 dec (onderzoek/2026-12-15-nek-vroid.md): op een dichte kopie met haar ligt achter de nek het weggesmolten
haar. rig.midden_doorsnede neemt het midden tussen de eerste huidtreffers en dat valt dan tegen de rug of een naad aan;
Auto koos daar 3 mm in een nek van 20 mm (AvatarSample_D met de hele figuur op 300 mm, Body 296,6 mm), terwijl het bij
Body precies 300 mm toevallig 7 mm werd. Hier het punt in het snijvlak met de meeste ruimte tot de huid, gemeten bij
het snijvlak en waar het kogelmidden komt. Komt alleen aan de beurt na een weigering: een figuur waar het al lukte
merkt niets.
"""
from .. import passing
from ..eigenschappen import eenheid_per_mm
from .rig import _binnen_bvh, bvh_van

NEK_RUIM_VOOR = 0.25  # tweede meetpunt: 0,25 keer de breedte verder langs de as (rond het kogelmidden)
NEK_RUIM_BEREIK = 0.3   # zoeken tot 0,3 keer de breedte van het midden af
NEK_RUIM_STAP_MM = 0.5


def ruimste_midden(bvh, o, m, u):
    """Punt in het vlak door o dwars op de lidas (kolom 2 van m) met de grootste kleinste afstand tot de huid, gemeten
    in o en NEK_RUIM_VOOR keer de breedte verder langs de as. Grof raster, dan fijn rond het beste punt. None als o
    buiten de mesh ligt of geen breedte heeft."""
    if not _binnen_bvh(bvh, o):
        return None
    b = passing.smalste_breedte(bvh, m)
    if not b:
        return None
    x, y = m.col[0].to_3d().normalized(), m.col[1].to_3d().normalized()
    voor = m.col[2].to_3d().normalized() * NEK_RUIM_VOOR * b

    def ruimte(p):
        a, c = bvh.find_nearest(p), bvh.find_nearest(p + voor)
        if a[0] is None or c[0] is None or not _binnen_bvh(bvh, p) or not _binnen_bvh(bvh, p + voor):
            return -1.0
        return min(a[3], c[3])

    beste, score = o, ruimte(o)
    stap = max(NEK_RUIM_STAP_MM * u, NEK_RUIM_BEREIK * b / 6)
    for bereik, s in ((NEK_RUIM_BEREIK * b, stap), (stap, stap / 4)):
        midden, n = beste, int(round(bereik / s))
        for i in range(-n, n + 1):
            for j in range(-n, n + 1):
                p = midden + x * (i * s) + y * (j * s)
                r = ruimte(p)
                if r > score:
                    beste, score = p, r
    return beste if score > 0 else None


def nek_ruim_plekken(context, doel, assen):
    """Extra kandidaten voor de nek (zie NEK_RUIM_VOOR): per (matrix, mm) uit assen dezelfde as en hoogte, met het
    kogelmidden op het ruimste punt. Alleen punten die echt anders liggen (meer dan een halve mm)."""
    bvh = bvh_van(doel, context.evaluated_depsgraph_get())
    u = eenheid_per_mm(context.scene)
    uit = []
    for k, mm in assen:
        o = k.to_translation()
        p = ruimste_midden(bvh, o, k, u)
        if p is None or (p - o).length < 0.5 * u:
            continue
        n = k.copy()
        n.col[3][:3] = p
        uit.append((n, mm))
    return uit
