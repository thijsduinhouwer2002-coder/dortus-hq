"""Schrijft de 10 delen van de hond als STL in mm en keurt elk bestand: dicht, 1 stuk, maten, volume. De .blend blijft zoals hij is.
blender -b --factory-startup C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212/figuren/hond.blend \
        --python m54-gratishond-2312.py -- <lege uitmap>
Alleen de keuring, zonder Blender: python m54-gratishond-2312.py --keur <map met stl>
Eindigt met GOED (code 0) of FOUT (code 1)."""
import glob
import os
import sys

import numpy as np

DELEN = {  # naam in de .blend -> bestandsnaam
    "head": "dog_head", "body": "dog_body",
    "left upper arm": "dog_front_left_upper_leg", "right upper arm": "dog_front_right_upper_leg",
    "left forearm": "dog_front_left_lower_leg", "right forearm": "dog_front_right_lower_leg",
    "left thigh": "dog_back_left_upper_leg", "right thigh": "dog_back_right_upper_leg",
    "left shin": "dog_back_left_lower_leg", "right shin": "dog_back_right_lower_leg",
}
MAAT = (51.5, 189.2, 172.5)  # hele hond volgens figuren/hond.log, mm
BED = 220.0                  # kleinste bed dat we in de tekst noemen, mm


def lees_stl(pad):
    """Binaire STL: driehoeken als (n, 3, 3) in mm."""
    with open(pad, "rb") as f:
        f.seek(80)
        n = int(np.frombuffer(f.read(4), "<u4")[0])
        soort = np.dtype([("normaal", "<f4", 3), ("punt", "<f4", (3, 3)), ("rest", "<u2")])
        ruw = f.read()
    if len(ruw) != n * soort.itemsize:
        raise ValueError(f"{pad}: geen hele binaire STL")
    return np.frombuffer(ruw, soort)["punt"].astype(np.float64)


def keur(pad):
    t = lees_stl(pad)
    if not len(t):
        return {"fout": ["leeg bestand"], "min": np.zeros(3), "max": np.zeros(3)}
    # + 0.0 maakt van -0.0 een gewone 0, anders lijkt hetzelfde punt er twee
    punten, idx = np.unique(t.reshape(-1, 3).astype(np.float32) + 0.0, axis=0, return_inverse=True)
    v = idx.reshape(-1, 3)
    plat = (v[:, 0] == v[:, 1]) | (v[:, 1] == v[:, 2]) | (v[:, 2] == v[:, 0])
    v = v[~plat]
    n = len(punten)
    a, b = v.reshape(-1), v[:, [1, 2, 0]].reshape(-1)
    _, keer = np.unique(np.minimum(a, b) * n + np.maximum(a, b), return_counts=True)
    _, richting = np.unique(a * n + b, return_counts=True)
    # losse stukken: elk punt neemt het laagste nummer van zijn buren over
    groep = np.arange(n)
    while True:
        oud = groep.copy()
        laag = np.minimum(groep[a], groep[b])
        np.minimum.at(groep, a, laag)
        np.minimum.at(groep, b, laag)
        groep = groep[groep]
        if np.array_equal(oud, groep):
            break
    stukken = len(np.unique(groep[v[:, 0]]))
    d = punten[v].astype(np.float64)
    volume = float(np.einsum("ij,ij->i", d[:, 0], np.cross(d[:, 1], d[:, 2])).sum() / 6)
    lo, hi = punten.min(0).astype(float), punten.max(0).astype(float)
    maat = hi - lo
    open_r, dubbel = int((keer == 1).sum()), int((keer > 2).sum())
    fout = []
    if open_r: fout.append(f"{open_r} open randen")
    if dubbel: fout.append(f"{dubbel} randen met meer dan 2 vlakken")
    if (richting > 1).any(): fout.append("vlakken met de verkeerde kant naar buiten")
    if stukken != 1: fout.append(f"{stukken} losse stukken")
    if volume <= 0: fout.append("volume niet positief")
    if max(maat) > BED: fout.append(f"groter dan {BED:.0f} mm")
    print(f"[hond] {os.path.basename(pad):32s} {maat[0]:6.1f} x {maat[1]:6.1f} x {maat[2]:6.1f} mm  "
          f"{volume / 1000:7.2f} cm3  {len(t):7d} driehoeken  {os.path.getsize(pad) / 1e6:5.1f} MB  "
          f"{'dicht' if not fout else 'FOUT: ' + ', '.join(fout)}", flush=True)
    return {"fout": fout, "min": lo, "max": hi, "volume": volume}


def keur_map(map_):
    fouten, uitslag = [], []
    for naam in sorted(DELEN.values()):
        pad = os.path.join(map_, naam + ".stl")
        if not os.path.exists(pad):
            fouten.append(f"{naam} ontbreekt")
            continue
        r = keur(pad)
        uitslag.append(r)
        fouten += [f"{naam}: {f}" for f in r["fout"]]
    extra = {os.path.basename(p)[:-4] for p in glob.glob(os.path.join(map_, "*.stl"))} - set(DELEN.values())
    if extra: fouten.append(f"onbekende bestanden {sorted(extra)}")
    if uitslag:
        heel = np.max([r["max"] for r in uitslag], 0) - np.min([r["min"] for r in uitslag], 0)
        print(f"[hond] samen {heel[0]:.1f} x {heel[1]:.1f} x {heel[2]:.1f} mm (bedoeld {MAAT}), "
              f"{sum(r.get('volume', 0) for r in uitslag) / 1000:.1f} cm3", flush=True)
        if np.abs(heel - np.array(MAAT)).max() > 1.0:
            fouten.append("hele hond wijkt meer dan 1 mm af: delen staan uit elkaar, in een pose of in een andere maat")
    print("[hond] " + ("GOED" if not fouten else "FOUT\n  " + "\n  ".join(fouten)), flush=True)
    return not fouten


def exporteer(map_):
    import bpy
    os.makedirs(map_, exist_ok=True)
    if os.listdir(map_):
        print(f"[hond] FOUT: {map_} is niet leeg, kies een nieuwe map", flush=True)
        return False
    sc, laag = bpy.context.scene, bpy.context.view_layer
    schaal = sc.unit_settings.scale_length * 1000.0  # Blender-eenheden naar mm
    delen = {}
    for o in laag.objects:
        if o.type == "MESH" and o.get("cj_deel") and o.get("cj_figuur") and o.visible_get():
            delen[o.name.replace("Figuur ", "", 1)] = o
    if set(delen) != set(DELEN):
        print(f"[hond] FOUT: verkeerde delen, mist {sorted(set(DELEN) - set(delen))}, "
              f"te veel {sorted(set(delen) - set(DELEN))}", flush=True)
        return False
    for naam, o in delen.items():
        for x in laag.objects:
            x.select_set(False)
        o.select_set(True)
        laag.objects.active = o
        bpy.ops.wm.stl_export(filepath=os.path.join(map_, DELEN[naam] + ".stl"), export_selected_objects=True,
                              global_scale=schaal, use_scene_unit=False, ascii_format=False, apply_modifiers=True)
    return keur_map(map_)


if __name__ == "__main__":
    try:
        if "--keur" in sys.argv:
            ok = keur_map(sys.argv[sys.argv.index("--keur") + 1])
        else:
            ok = exporteer(os.path.abspath(sys.argv[sys.argv.index("--") + 1]))
    except Exception as e:  # Blender eindigt anders met code 0
        print(f"[hond] FOUT: {type(e).__name__}: {e}", flush=True)
        ok = False
    sys.stdout.flush()
    os._exit(0 if ok else 1)
