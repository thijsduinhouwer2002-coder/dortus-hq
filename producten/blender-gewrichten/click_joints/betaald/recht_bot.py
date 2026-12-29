"""Botten die niet langs hun lid liggen rechtgezet, alleen voor het rekenen: het bestand van de koper verandert niet.

28 dec (VRoid AvatarSample_D, 300 mm, Pro 1.2.32, Blender 5.3, GEZIEN): met Bone Dir "Temperance" bij het importeren
kwamen er 9 gewrichten, met de standaard "Blender" maar 4. Die standaard laat elk bot recht omhoog wijzen. rig.py ving
dat per gewricht op, maar anders dan bij een bot dat goed ligt (elleboog altijd met omhulsel H, knie met de lidas
omhoog), en daardoor bleef er geen plek over voor de schouders, heupen en nek.

Hier krijgt zo'n bot dezelfde kwartslag die de glTF-importeur van Blender met "Temperance" geeft: Y naar het midden van
de kinderen, afgerond op de eigen assen van het bot. Kop en lengte blijven. Een bot dat minder dan 45 graden naast zijn
lid ligt blijft precies zoals het is, dus een rig die goed stond merkt niets. Alleen bij een rig met voeten (daaruit
komt de voorkant), en nooit bij een bot met eigen grenzen: die gelden om de eigen X-as."""
import itertools
import math

from mathutils import Matrix, Vector

RECHT_MAX = 45.0  # graden naast de lijn naar de kinderen


def _kwartslag(d):
    """De draaiing uit kwartslagen (determinant 1) die het dichtst bij de kleinste draaiing van Y naar d ligt."""
    q = Vector((0.0, 1.0, 0.0)).rotation_difference(d).to_matrix()
    beste, score = None, None
    for perm in itertools.permutations(range(3)):
        for tekens in itertools.product((1.0, -1.0), repeat=3):
            k = Matrix(((0.0,) * 3,) * 3)
            for rij, (kol, teken) in enumerate(zip(perm, tekens)):
                k[rij][kol] = teken
            if k.determinant() < 0:
                continue
            s = sum(k[r][c] * q[r][c] for r in range(3) for c in range(3))
            if score is None or s > score + 1e-6:
                beste, score = k, s
    return beste


class _Bot:
    """Een pose-bot met een andere stand; al het andere (kop, naam, grenzen) komt van het echte bot."""

    def __init__(self, rig, pb, draai):
        self._rig, self._pb, self._draai = rig, pb, draai

    def __getattr__(self, naam):
        return getattr(self._pb, naam)

    @property
    def cj_recht(self):
        """Is dit bot rechtgezet? Dan zegt zijn lengte niets over het lid (rig.driekwart)."""
        return self._draai is not None

    @property
    def matrix(self):
        return self._pb.matrix @ self._draai.to_4x4() if self._draai is not None else self._pb.matrix

    @property
    def tail(self):
        pb = self._pb
        if self._draai is None:
            return pb.tail
        y = (self.matrix.to_3x3() @ Vector((0.0, 1.0, 0.0))).normalized()
        return pb.head + y * (pb.tail - pb.head).length

    @property
    def parent(self):
        ouder = self._pb.parent
        return None if ouder is None else self._rig.bot(ouder.name)

    @property
    def children(self):
        return [self._rig.bot(k.name) for k in self._pb.children]

    @property
    def children_recursive(self):
        return [self._rig.bot(k.name) for k in self._pb.children_recursive]


class _Botten:
    def __init__(self, botten):
        self._botten = botten

    def __iter__(self):
        return iter(self._botten.values())

    def __len__(self):
        return len(self._botten)

    def __contains__(self, naam):
        return naam in self._botten

    def __getitem__(self, naam):
        return self._botten[naam]

    def get(self, naam, anders=None):
        return self._botten.get(naam, anders)


class _Pose:
    def __init__(self, botten):
        self.bones = _Botten(botten)


class RechteRig:
    """De armature zoals rig.py hem leest (matrix_world, data, name, pose.bones), met rechtgezette botten."""

    def __init__(self, arm, draaien):
        self._arm = arm
        self._botten = {pb.name: _Bot(self, pb, draaien.get(pb.name)) for pb in arm.pose.bones}
        self.pose = _Pose(self._botten)

    def __getattr__(self, naam):
        return getattr(self._arm, naam)

    def bot(self, naam):
        return self._botten[naam]


def _y(pb):
    return (pb.matrix.to_3x3() @ Vector((0.0, 1.0, 0.0))).normalized()


def draaien(arm, heeft_grens):
    """{botnaam: 3x3 kwartslagen} voor elk bot dat RECHT_MAX graden of meer naast de lijn naar zijn kinderen ligt.
    heeft_grens(pb): True voor een bot dat moet blijven zoals het is (rig._houd_stand).
    Een laatste bot dat net zo ligt als zijn ouder krijgt diens draaiing, zoals bij de importeur."""
    uit = {}
    for pb in arm.pose.bones:  # Blender geeft ouders voor kinderen
        if heeft_grens(pb):
            continue
        ver = [k.head - pb.head for k in pb.children]
        ver = [v for v in ver if v.length > 1e-6]
        if ver:
            d = sum(ver, Vector((0.0, 0.0, 0.0)))
            verst = max(ver, key=lambda v: v.length)  # dezelfde lijn als rig.naar_kind: die moet er ook naast liggen
            if d.length < 1e-6 or math.degrees(min(_y(pb).angle(d), _y(pb).angle(verst))) < RECHT_MAX:
                continue
            lokaal = pb.matrix.to_3x3().normalized().inverted() @ d.normalized()
            k = _kwartslag(lokaal)
            if k != Matrix.Identity(3):
                uit[pb.name] = k
        elif pb.parent is not None and pb.parent.name in uit and _y(pb).angle(_y(pb.parent)) < 0.02:
            uit[pb.name] = uit[pb.parent.name]
    return uit


def recht(arm, heeft_grens):
    """arm zelf als elk bot al langs zijn lid ligt, anders een RechteRig."""
    d = draaien(arm, heeft_grens)
    if d:
        print(f"[cj-rig] {len(d)} bones point away from their limb: straightened for the calculation", flush=True)
    return RechteRig(arm, d) if d else arm
