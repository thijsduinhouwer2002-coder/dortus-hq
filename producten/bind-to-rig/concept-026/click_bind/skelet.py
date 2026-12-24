"""Click Bind: read a skeleton the way it moves, for the pose tests only (posecontrole.py and drie.py).

Rig generators split a limb into several deforming bones (Rigify: DEF-upper_arm.L and DEF-upper_arm.L.001) and hang them
on control bones without Deform. The elbow is then not the second bone, and the fingers are not below the hand. The
weights do not use this file. A rig with one bone per limb comes out unchanged."""
import re

import numpy as np

DEEL = re.compile(r"(?i)(?<![a-z])(twist|roll|tweak|bend|seg|segment|part)(?![a-z])|(?<=[a-z])(Twist|Roll|Tweak|Bend|Seg|Segment|Part)(?![a-z])|\d+")
RECHT = 0.966           # pieces of one limb lie in line: less than 15 degrees apart
VERHOUDING = 0.5        # upper and lower limb: the shorter one is at least this share of the longer one
MIN_DEEL = 0.5          # and together they are at least this share of the whole limb, so a hand and a finger do not count
MIN_TWEELING = 4        # from this many bones on control bones it counts as a generated rig

MIDDEN = 0.15           # both collarbones start within this share of the height from each other
KORTER = 0.75           # and are at most this share of the upper arm


class _Bot:
    def __init__(self, b):
        self.name, self.head_local, self.tail_local, self.use_deform = b.name, b.head_local, b.tail_local, b.use_deform
        self.parent, self.children = None, []

    @property
    def children_recursive(self):
        return [x for c in self.children for x in [c, *c.children_recursive]]

    @property
    def parent_recursive(self):
        return [self.parent, *self.parent.parent_recursive] if self.parent else []


class _Botten:
    def __init__(self, bots):
        self._lijst, self._naam = bots, {b.name: b for b in bots}

    def __iter__(self):
        return iter(self._lijst)

    def __len__(self):
        return len(self._lijst)

    def __contains__(self, n):
        return n in self._naam

    def __getitem__(self, n):
        return self._naam[n] if isinstance(n, str) else self._lijst[n]


class _Rig:
    """Looks like an armature object, as far as the pose tests need."""
    def __init__(self, arm, bots):
        self.matrix_world, self.data = arm.matrix_world, self
        self.bones = _Botten(bots)


def beweegt_als(arm):
    """The armature, or a copy of its bone tree in which every deforming bone hangs on the deforming bone that moves it.
    A control bone is replaced by the deforming bone in the same place and direction (ORG-hand.L by DEF-hand.L)."""
    bs = list(arm.data.bones)
    if all(b.use_deform for b in bs) or not any(b.use_deform and b.parent and not b.parent.use_deform for b in bs):
        return arm
    kop, staart = np.array([b.head_local[:] for b in bs]), np.array([b.tail_local[:] for b in bs])
    as_ = staart - kop
    lengte = np.maximum(np.linalg.norm(as_, axis=1), 1e-12)
    as_ /= lengte[:, None]
    dicht = 1e-4 * max(float(np.ptp(np.concatenate([kop, staart]), axis=0).max()), 1e-9)
    mee, nr, tweeling = np.array([b.use_deform for b in bs]), {b.name: i for i, b in enumerate(bs)}, {}

    def zelfde_plek(i):
        if i not in tweeling:
            ok = np.flatnonzero(mee & (np.linalg.norm(kop - kop[i], axis=1) < dicht) & (as_ @ as_[i] > RECHT))
            tweeling[i] = int(ok[np.linalg.norm(staart[ok] - staart[i], axis=1).argmin()]) if len(ok) else -1
        return tweeling[i]
    ouder, anders = {}, 0
    for i, b in enumerate(bs):
        p = b.parent
        if mee[i]:
            while p is not None and not p.use_deform:
                j = zelfde_plek(nr[p.name])
                if j >= 0 and j != i:
                    p, anders = bs[j], anders + 1
                    break
                p = p.parent
            if p is None:
                p = b.parent  # nothing deforming above it: leave it where it hangs
        ouder[b.name] = p.name if p is not None else None
    if anders < MIN_TWEELING:
        return arm
    for n in ouder:  # a circle would never end: then use the skeleton as it is
        x, stap = n, 0
        while x is not None:
            x, stap = ouder[x], stap + 1
            if stap > len(bs):
                return arm
    nieuw = {b.name: _Bot(b) for b in bs}
    for b in bs:
        if ouder[b.name] is not None:
            nieuw[b.name].parent = nieuw[ouder[b.name]]
            nieuw[ouder[b.name]].children.append(nieuw[b.name])
    return _Rig(arm, [nieuw[b.name] for b in bs])


def _stam(naam):
    """Name without number and without words like twist, so that the pieces of one limb share it."""
    return re.sub(r"[\W_]+", "", DEEL.sub("", naam)).lower()


def lid(b, mw):
    """[upper, lower, hand or foot] if this limb is split into more bones, otherwise None. Pieces of one limb follow each
    other, lie in line and have the same name apart from a number. A numbered rig with one bone per limb (leg_1, leg_2,
    leg_3) does not count: what is left there is not an upper and a lower limb of about the same length."""
    keten = [b]
    while True:
        kids = [c for c in keten[-1].children if c.use_deform]
        if not kids:
            break
        keten.append(max(kids, key=lambda c: len(c.children_recursive)))
    kop = [np.array((mw @ x.head_local)[:]) for x in keten] + [np.array((mw @ keten[-1].tail_local)[:])]
    stuk = [kop[i + 1] - kop[i] for i in range(len(keten))]
    groepen = [[0]]
    for i in range(1, len(keten)):
        a, c = stuk[i - 1], stuk[i]
        recht = float(a @ c) > RECHT * float(np.linalg.norm(a) * np.linalg.norm(c))
        if recht and _stam(keten[i].name) and _stam(keten[i].name) == _stam(keten[i - 1].name):
            groepen[-1].append(i)
        else:
            groepen.append([i])
    lang = [float(np.linalg.norm(kop[g[-1] + 1] - kop[g[0]])) for g in groepen]
    paren = [i for i in range(len(groepen) - 1) if min(lang[i], lang[i + 1]) >= VERHOUDING * max(lang[i], lang[i + 1])
             and lang[i] + lang[i + 1] >= MIN_DEEL * sum(lang)]
    for nodig in (2, 1):  # both split first, then one of the two
        for i in paren:
            if (len(groepen[i]) > 1) + (len(groepen[i + 1]) > 1) >= nodig:
                return [keten[groepen[j][0]] for j in range(i, min(i + 3, len(groepen)))]
    return None


def voorbij_schouder(armen, volgende, hoogte, mw):
    """[[upper, lower], ...] for the arms. A long collarbone can pass for the upper arm, and then the shoulder bends as if
    it were the elbow. It is a collarbone if both start close to the middle, are clearly shorter than the next bone, and
    another long bone follows. volgende(bone) gives the next bone down the arm."""
    kop = lambda b: np.array((mw @ b.head_local)[:])  # noqa: E731
    if len(armen) != 2 or any(len(kt) != 2 for kt in armen):
        return armen
    if np.linalg.norm(kop(armen[0][0]) - kop(armen[1][0])) > MIDDEN * hoogte:
        return armen
    uit = []
    for a, b in armen:
        c = volgende(b)
        if c is None:
            return armen
        d = volgende(c)
        eind = kop(d) if d is not None else np.array((mw @ c.tail_local)[:])
        la, lb, lc = (float(np.linalg.norm(x)) for x in (kop(b) - kop(a), kop(c) - kop(b), eind - kop(c)))
        if la > KORTER * lb or lc < VERHOUDING * lb:
            return armen
        uit.append([b, c])
    return uit
