"""Meet of een nieuwe tekstproef uitsluitend het afgesproken vak verandert.
python3 toets_bijschrift.py oud.png nieuw.png [links boven rechts onder]
Vak in 390x488, rechter- en ondergrens exclusief. Geen inhoudelijke keuring.
"""
import argparse
from PIL import Image, ImageChops


def meet(oud, nieuw, vak):
    with Image.open(oud) as a, Image.open(nieuw) as b:
        if a.size != b.size or a.size not in ((390, 488), (780, 976)):
            raise ValueError("Onvergelijkbare formaten")
        schaal = a.width // 390
        verschil = ImageChops.difference(a.convert("RGBA"), b.convert("RGBA"))
        # Ook afwijkingen in RGB met ongewijzigd alfakanaal moeten meetellen.
        dozen = [k.getbbox() for k in verschil.split() if k.getbbox()]
    if not dozen:
        raise ValueError("Niets veranderd")
    x, y, r, o = [fn(d[i] for d in dozen) for i, fn in enumerate((min, min, max, max))]
    l, t, rechts, onder = (v * schaal for v in vak)
    if x < l or y < t or r > rechts or o > onder:
        raise ValueError(f"Verschil buiten tekstvak: {(x,y,r,o)}")
    return x, y, r, o


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("oud")
    p.add_argument("nieuw")
    p.add_argument("vak", nargs="*", type=int)
    args = p.parse_args()
    if len(args.vak) not in (0, 4):
        p.error("Geef vier grenzen of gebruik het standaardvak")
    print(meet(args.oud, args.nieuw, args.vak or (256, 440, 386, 480)))
