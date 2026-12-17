"""Meet de oude strip en bouw een intern proefpakket uit de gecontroleerde kit D."""
from hashlib import sha256
from pathlib import Path
from sys import argv
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import numpy as np

def check(path, expected):
    if sha256(Path(path).read_bytes()).hexdigest() != expected:
        raise ValueError(f"Bron gewijzigd, eerst opnieuw meten: {path}")

def measure(path):
    check(path, "5c196e43174b6d6fc6678828284bf8f516cd3a6ecd5ed568b01c5da4f165463a")
    v = np.fromfile(path, "3f4,(3,3)f4,u2", offset=84)["f1"].reshape(-1, 3).astype(float)
    for x in range(10, 131, 30):
        pair = v[abs(v[:, 0] - x) < 11]
        top = pair[(pair[:, 1] < 25) & (pair[:, 2] > 38.6)]
        fit = np.linalg.lstsq(np.c_[2*top, np.ones(len(top))],
                              (top*top).sum(1), rcond=None)[0]
        radii = np.linalg.norm(top - fit[:3], axis=1)
        if np.ptp(radii) > .01 or abs(radii.mean()-6) > .01:
            raise ValueError("Kogel wijkt af")
        cup = pair[pair[:, 1] > 25]
        center = (cup.max(0) + cup.min(0))[:2]/2
        rim = cup[cup[:, 2] > 21.6, :2]
        r = np.linalg.norm(rim-center, axis=1).min()
        print(f"x={x} diameter={2*r:.3f} mm opening={100*r/radii.mean():.2f}%")

def package(source, output):
    check(source, "2a9c240d7ed8eee03d44f5ea1bd0b790dda21b0fc5d6fcccd9aeb97be8d3600f")
    with ZipFile(source) as src:
        files = {n:src.read(n) for n in src.namelist() if n.endswith(".stl")}
        if len(files) != 26:
            raise ValueError("Onvolledige proefset")
        files["README.txt"] = Path(__file__).with_name("fit-readme.txt").read_bytes()
    with ZipFile(output, "x") as dst:
        for name, data in sorted(files.items()):
            dst.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
    with ZipFile(output) as dst:
        if {n:dst.read(n) for n in dst.namelist()} != files:
            raise ValueError("Archief wijkt af")
    print(sha256(Path(output).read_bytes()).hexdigest())

if __name__ == "__main__":
    measure(argv[1])
    package(argv[2], argv[3])
