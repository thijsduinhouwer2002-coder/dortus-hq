"""Kogelsnede van de kern zonder Blender (alleen manifold3d en trimesh): twee gesloten delen, speling klopt,
dicht() sluit een doos met een gat."""
import numpy as np
import pytest

pytest.importorskip("manifold3d")
trimesh = pytest.importorskip("trimesh")

from kern import kogel, snede  # noqa: E402


def staaf():
    p, t = snede._kegel_mesh(6.0, 6.0, 60.0, n=48)
    p[:, 2] += 30.0
    return p, t


@pytest.mark.parametrize("bolnaad", [False, True])
def test_twee_gesloten_delen_en_speling(bolnaad):
    maat = kogel.maten(7.0, 0.2)
    if bolnaad:
        maat = kogel.zet_naad(maat, 6.0)
    frame = snede.frame_voor((0.0, 0.0, 30.0), (0.0, 0.0, 1.0))
    a, b = snede.snij(staaf(), frame, maat)
    for deel in (a, b):
        tm = trimesh.Trimesh(*snede.uit_manifold(deel))
        assert tm.is_watertight and tm.volume > 0
        assert len(tm.split(only_watertight=False)) == 1
    # speling: punten van deel B binnen de kom liggen op r + s van het kogelmidden
    midden = np.array([0.0, 0.0, 30.0 + maat["midden_z"]])
    pb, _ = snede.uit_manifold(b)
    d = np.linalg.norm(pb - midden, axis=1)
    kom = d[np.abs(d - (maat["r"] + maat["s"])) < 0.05]
    assert len(kom) > 100
    assert abs(kom.mean() - 3.7) < 0.01


def test_dicht_sluit_gat():
    box = trimesh.creation.box((10, 10, 10))
    open_doos = trimesh.Trimesh(box.vertices, box.faces[1:], process=False)
    assert not open_doos.is_watertight
    m = snede.dicht(open_doos.vertices, open_doos.faces)
    assert abs(m.volume() - 1000.0) < 1e-3
