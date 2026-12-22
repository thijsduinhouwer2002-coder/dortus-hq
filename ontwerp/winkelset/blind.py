"""Zet ronde 3 van de blinde test voor het hoofdbeeld klaar: 1d met VRoid G tegen het live hoofdbeeld van Gumroad Pro, Cleave en Pose to Print.

  python blind.py [map]      map = waar 1d-en-1920x1080.jpg staat (gewoon: winkel). Maakt twee bladen met A tot D op tegelgrootte, in twee volgordes,
                             een aparte sleutel, en de set voor organisatie/blindtest. Weigert als G nog niet in 1d zit.
Bladen en sleutel staan in dortus-uitgaven (niet openbaar, want de beelden van anderen zijn niet van ons). Ronde 2 (1c.jpg, 1d.jpg) blijft ongemoeid."""
import json, random, sys, urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HIER = Path(__file__).resolve().parent; REPO = HIER.parents[1]; SET = REPO.parent / "dortus-uitgaven" / "winkelset-2212"
WINKEL, UIT, OPENBAAR = SET / "winkel", SET / "blindtest-r3", HIER / "blindtest"
RAUW = "https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/ontwerp/winkelset/blindtest/"
CLEAVE = "https://public-files.gumroad.com/pzicqk6vp8tfimzqkzg2ef72jemg"   # eerste cover van Cleave op Gumroad, curl 22 dec
LIVE = "https://public-files.gumroad.com/xz5jtywf7tmv84q6r1xezr2ng3e8"     # onze eerste cover, curl 22 dec, zelfde bestand als oud-live
POSE = "https://assets.superhivemarket.com/store/product/268298/image/xlarge-e3d5552d6a10daf29fc66e2c0c1dca1a.jpeg"  # derde concurrent, zelfde als in de sets van 21 dec
KAND = ("1d",)
TW, TH = 360, 203  # een cover op een telefoon


def main():
    if (REPO / "organisatie/blindtest/sets/winkelset-hoofdbeeld-2212-r3.json").exists(): sys.exit("Ronde 3 is al gemaakt en ingestuurd (1d en 1e). Dit script overschrijft hem niet; geef een nieuwe ronde eerst een nieuwe naam")
    UIT.mkdir(exist_ok=True); OPENBAAR.mkdir(exist_ok=True); cl = UIT / "cleave.png"
    if not cl.exists(): cl.write_bytes(urllib.request.urlopen(urllib.request.Request(CLEAVE, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())
    bron = Path(sys.argv[1]) if len(sys.argv) > 1 else WINKEL
    items = {"live hoofdbeeld Gumroad Pro": SET / "oud-live/gumroad/click-joints-pro_cover-1.jpg", "Cleave": cl, **{f"nieuw beeld {k}": bron / f"{k}-en-1920x1080.jpg" for k in KAND}}
    if not any(items[f"nieuw beeld {k}"].exists() for k in KAND): sys.exit(f"FOUT: geen van {KAND} staat in {bron}")
    g = SET / "renders" / "paneel-vroid-d.png"
    if not g.exists() or items["nieuw beeld 1d"].stat().st_mtime < g.stat().st_mtime: sys.exit("FOUT: G zit nog niet in 1d. Eerst render paneel-vroid-d, dan opmaak.py --beeld 1d")
    if not (UIT / "pose.jpg").exists():
        try: (UIT / "pose.jpg").write_bytes(urllib.request.urlopen(urllib.request.Request(POSE, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())
        except OSError as e: print(f"let op: Pose to Print niet op het blad ({e}); in de set staat het wel")
    if (UIT / "pose.jpg").exists(): items["Pose to Print"] = UIT / "pose.jpg"
    er = {k: v for k, v in items.items() if v.exists()}; sleutel = {}; f = ImageFont.load_default(22); R = random.Random(f"winkelset-r3-{len(er)}")
    for ronde in (1, 2):
        rij = list(er)
        while True:  # de tweede volgorde zet elk beeld op een andere plek
            R.shuffle(rij)
            if ronde == 1 or all(a != b for a, b in zip(rij, sleutel["blad 1"].values())): break
        sleutel[f"blad {ronde}"] = dict(zip("ABCD", rij)); vel = Image.new("RGB", (3 * 20 + 2 * TW, 20 + 2 * (TH + 50)), "white"); t = ImageDraw.Draw(vel)
        for i, n in enumerate(rij):
            x, y = 20 + (i % 2) * (TW + 20), 20 + (i // 2) * (TH + 50); im = Image.open(er[n]).convert("RGB"); h = min(im.height, round(im.width * TH / TW)); boven = (im.height - h) // 2
            vel.paste(im.crop((0, boven, im.width, boven + h)).resize((TW, TH), Image.LANCZOS), (x, y)); t.text((x, y + TH + 6), "ABCD"[i], fill="black", font=f)
        vel.save(UIT / f"blad-{ronde}.png")
    (UIT / "SLEUTEL-niet-meesturen.json").write_text(json.dumps(sleutel, ensure_ascii=False, indent=1), encoding="utf-8")
    ons = []
    for kort, naam in ((k, f"nieuw beeld {k}") for k in KAND):
        if naam in er: Image.open(er[naam]).convert("RGB").resize((1024, 576), Image.LANCZOS).save(OPENBAAR / f"r3-{kort}.jpg", quality=90); ons.append({"naam": f"beeld {kort} met VRoid G", "url": RAUW + f"r3-{kort}.jpg"})
    s = {"titel": "Winkelset 22 dec, hoofdbeeld Click Joints Pro op Gumroad: ronde 3, 1d met VRoid G in het midden tegen het live hoofdbeeld, Cleave en Pose to Print",
         "rol": "You have a 3D printer and want to turn your own character into a poseable figure. You are browsing Blender add-ons on Gumroad on your phone. The images are small, as in the store.",
         "ons": ons, "concurrenten": [{"naam": "Live hoofdbeeld Gumroad Pro (curl 22 dec)", "url": LIVE}, {"naam": "Cleave (eerste cover Gumroad, curl 22 dec)", "url": CLEAVE}, {"naam": "Pose to Print (Superhive)", "url": POSE}]}
    (REPO / "organisatie/blindtest/sets/winkelset-hoofdbeeld-2212-r3.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(er)} beelden, bladen in {UIT}; set met {len(ons)} van ons")


if __name__ == "__main__":
    main()
