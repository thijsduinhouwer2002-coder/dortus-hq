"""Klein stukje mathutils in numpy, alleen om de add-on buiten Blender te testen."""
import numpy as np


class Vector:
    def __init__(self, x=(0, 0, 0)):
        self.a = np.array(list(x), dtype=float)
    x, y, z = (property(lambda s, i=i: float(s.a[i]), lambda s, v, i=i: s.a.__setitem__(i, v)) for i in range(3))
    __getitem__ = lambda s, i: s.a[i].tolist()  # noqa: E731
    __iter__ = lambda s: iter(s.a.tolist())  # noqa: E731
    __len__ = lambda s: 3  # noqa: E731
    __add__ = lambda s, o: Vector(s.a + o.a)  # noqa: E731
    __sub__ = lambda s, o: Vector(s.a - o.a)  # noqa: E731
    __neg__ = lambda s: Vector(-s.a)  # noqa: E731
    __mul__ = lambda s, f: Vector(s.a * f)  # noqa: E731
    __rmul__ = __mul__
    __truediv__ = lambda s, f: Vector(s.a / f)  # noqa: E731
    length = property(lambda s: float(np.linalg.norm(s.a)))
    normalized = lambda s: Vector(s.a / max(s.length, 1e-20))  # noqa: E731
    cross = lambda s, o: Vector(np.cross(s.a, o.a))  # noqa: E731
    copy = lambda s: Vector(s.a)  # noqa: E731


class Matrix:
    def __init__(self, m):
        self.m = np.array(m, dtype=float)

    def __matmul__(self, o):
        return Matrix(self.m @ o.m) if isinstance(o, Matrix) else Vector(self.m[:3, :3] @ o.a + self.m[:3, 3])
    __array__ = lambda s, dtype=None, copy=None: np.array(s.m, dtype=dtype)  # noqa: E731
    __getitem__ = lambda s, i: s.m[i]  # noqa: E731
    __len__ = lambda s: 4  # noqa: E731
    copy = lambda s: Matrix(s.m)  # noqa: E731
    inverted = lambda s: Matrix(np.linalg.inv(s.m))  # noqa: E731
    Identity = staticmethod(lambda n: Matrix(np.eye(4)))

    @staticmethod
    def Translation(v):
        M = np.eye(4)
        M[:3, 3] = v.a
        return Matrix(M)

    @staticmethod
    def Rotation(h, n, as_):
        k = as_.a / np.linalg.norm(as_.a)
        K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
        M = np.eye(4)
        M[:3, :3] = np.eye(3) + np.sin(h) * K + (1 - np.cos(h)) * K @ K
        return Matrix(M)
