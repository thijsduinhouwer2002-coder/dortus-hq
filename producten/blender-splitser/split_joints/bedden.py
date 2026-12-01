"""Lay out parts on beds (issue #729, lat: Print Prep Smart Pack, MaxRects, a next bed beside it when full).

No bpy here, so test_logica.py can load it directly. Sizes in millimeters.
Every part keeps its own footprint (width, depth) and may turn 90 degrees. A part that fits no empty bed is never
left out (Print Prep skips it silently, `pack_group` r. 216): it gets a bed of its own and its number comes back
in `te_groot`, so Export can say which one."""

TUSSEN = 4.0  # mm between two parts, like Print Prep Smart Pack


def stap_x(bed_xy, marge):
    """Distance in X from one bed to the next: the whole plate plus a fifth of it as a gap, so the beds stand
    apart in the slicer like its own plates do."""
    vol = bed_xy[0] + 2.0 * marge
    return vol * 1.2


def _past(w, d, vrij):
    return w <= vrij[2] + 1e-9 and d <= vrij[3] + 1e-9


def _snij(vrije, x, y, w, d):
    """MaxRects: every free rectangle that overlaps the placed one is split into up to four, then the rectangles
    that lie inside another are removed."""
    nieuw = []
    for fx, fy, fw, fd in vrije:
        if x >= fx + fw or x + w <= fx or y >= fy + fd or y + d <= fy:
            nieuw.append((fx, fy, fw, fd))
            continue
        if x > fx:
            nieuw.append((fx, fy, x - fx, fd))
        if x + w < fx + fw:
            nieuw.append((x + w, fy, fx + fw - x - w, fd))
        if y > fy:
            nieuw.append((fx, fy, fw, y - fy))
        if y + d < fy + fd:
            nieuw.append((fx, y + d, fw, fy + fd - y - d))
    nieuw = [r for r in nieuw if r[2] > 1e-9 and r[3] > 1e-9]
    uit = []
    for i, a in enumerate(nieuw):
        binnen = False
        for j, b in enumerate(nieuw):
            if i != j and b[0] <= a[0] + 1e-9 and b[1] <= a[1] + 1e-9 and a[0] + a[2] <= b[0] + b[2] + 1e-9 \
                    and a[1] + a[3] <= b[1] + b[3] + 1e-9 and (a != b or j < i):
                binnen = True
                break
        if not binnen:
            uit.append(a)
    return uit


def _beste(vrije, w, d):
    """Best short side fit over every free rectangle, straight and turned. (score, x, y, turned) or None."""
    beste = None
    for r in vrije:
        for gedraaid, (a, b) in ((False, (w, d)), (True, (d, w))):
            if _past(a, b, r):
                score = (min(r[2] - a, r[3] - b), max(r[2] - a, r[3] - b))
                if beste is None or score < beste[0]:
                    beste = (score, r[0], r[1], gedraaid)
    return beste


def pak(maten, bed_xy, tussen=TUSSEN):
    """maten: (width, depth) per part in mm. bed_xy: usable bed (x, y) in mm.
    Returns (plekken, n_bedden, te_groot): plekken[i] = (bed, x, y, turned) with x, y the lower left corner of
    part i inside its bed (0 to bed size), turned = 90 degrees around Z. te_groot: indexes that fit no empty bed.
    Every part is grown by `tussen` and the bed too, so two parts keep `tussen` apart and the edge needs none."""
    W, D = bed_xy[0] + tussen, bed_xy[1] + tussen
    volgorde = sorted(range(len(maten)), key=lambda i: (-max(maten[i]), -maten[i][0] * maten[i][1], i))
    bedden = []  # free rectangles per bed
    plekken = [None] * len(maten)
    te_groot = []
    for i in volgorde:
        w, d = maten[i][0] + tussen, maten[i][1] + tussen
        if _beste([(0.0, 0.0, W, D)], w, d) is None:
            te_groot.append(i)
            bedden.append([])  # a bed of its own, nothing else goes on it
            plekken[i] = (len(bedden) - 1, 0.0, 0.0, False)
            continue
        for b, vrije in enumerate(bedden):
            keus = _beste(vrije, w, d)
            if keus is not None:
                break
        else:
            bedden.append([(0.0, 0.0, W, D)])
            b = len(bedden) - 1
            keus = _beste(bedden[b], w, d)
        _score, x, y, gedraaid = keus
        a, c = (d, w) if gedraaid else (w, d)
        bedden[b] = _snij(bedden[b], x, y, a, c)
        plekken[i] = (b, x, y, gedraaid)
    return plekken, len(bedden), sorted(te_groot)
