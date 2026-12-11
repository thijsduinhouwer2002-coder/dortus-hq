"""Zet de tipvideo's in elkaar: beeld (renders.py en echte opnames van Click Joints) + stem (stem.py) + onderschrift.
    python maak.py <rendermap> <stemmap> <uitmap>
Opnames uit de repo: ontwerp/click-joints/pro/film/staand/ (Blender 5.3.0, gratis 0.1.1 en Pro 1.0.1, zonder tekst)
en het slot van marketing/wachtrij/2026-12-01-yt-short-gratis-stl-knie.mp4 (gratis versie installeren, met eigen tekst).
Schrijft tipN-geluid.mp4 (1080x1920, 30 fps, loudnorm -16)."""
import json
import os
import subprocess
import sys
import textwrap

HIER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HIER, "..", "..", "..", ".."))
ST = os.path.join(ROOT, "ontwerp/click-joints/pro/film/staand")
SLOT = os.path.join(ROOT, "marketing/wachtrij/2026-12-01-yt-short-gratis-stl-knie.mp4")
FONT = os.path.join(HIER, "Poppins-Bold.ttf").replace("\\", "/").replace(":", "\\:")
RENDER, STEM, UIT = sys.argv[1:4]
os.makedirs(UIT, exist_ok=True)


def st(n):
    namen = {1: "1-knie-buigt", 2: "2-plaatsen", 3: "3-buigen", 4: "4-rood", 5: "5-kogel", 6: "6-proefje-spelingen"}
    return os.path.join(ST, f"click-joints-staand-{namen[n]}.mp4")


def rd(naam):
    return ("png", os.path.join(RENDER, naam, "b%04d.png"))


# per tip: kop (bovenin vanaf beeld 1), clips (bron, van, duur) en de zin waar het slot begint
TIPS = {
    "tip1": {"kop": "Ball joint stuck\nor too loose?", "slotzin": 5,
             "clips": [(st(5), 0, 3.3), (st(6), 3.0, 5.0), (st(6), 8.0, 5.0)]},
    "tip2": {"kop": "Which clearance\ndo joints need?", "slotzin": 4,
             "clips": [(st(6), 0, 3.0), (st(5), 0, 3.3), (st(6), 3.0, 5.0), (st(6), 10.5, 2.5)]},
    "tip3": {"kop": "Knee flops\nsideways?", "slotzin": 5,
             "clips": [(rd("wiebel"), 0.3, 3.7), (st(1), 0, 2.0), (st(3), 0, 4.5), (st(4), 0, 3.2)]},
    "tip4": {"kop": "One piece\nor in parts?", "slotzin": 3,
             "clips": [(rd("delen_dicht"), 0, 3.0), (rd("delen"), 0.8, 4.2), (st(5), 0, 3.3), (st(6), 10.5, 2.5)]},
    "tip5": {"kop": "Where does a\nprinted figure break?", "slotzin": 6,
             "clips": [(rd("staand"), 0, 11.0), (rd("liggend"), 0, 3.0), (st(5), 0, 3.3), (st(6), 0, 3.0)]},
}
SLOTDUUR = 20.9  # lengte van de bron van het slot


def zinnen(naam):
    return json.load(open(os.path.join(STEM, naam + ".json")))


def tekstbestand(pad, tekst):
    with open(pad, "w", encoding="utf8") as f:
        f.write(tekst)
    return pad.replace("\\", "/").replace(":", "\\:")


def maak(naam, tip):
    z = zinnen(naam)
    totaal = z[-1]["tot"] + 0.8
    slot_van = z[tip["slotzin"]]["van"] - 0.1
    slot_duur = min(totaal - slot_van, SLOTDUUR - 12.0)
    slot_van = totaal - slot_duur
    ingangen, filters, n = [], [], 0
    duur_voor = 0.0
    for bron, van, duur in tip["clips"]:
        if duur_voor >= slot_van:
            break
        duur = min(duur, slot_van - duur_voor)
        if isinstance(bron, tuple):
            ingangen += ["-framerate", "30", "-start_number", str(1 + int(van * 30)), "-i", bron[1]]
        else:
            ingangen += ["-ss", str(van), "-i", bron]
        filters.append(f"[{n}:v]trim=duration={duur:.3f},setpts=PTS-STARTPTS,fps=30,"
                       f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,format=yuv420p[v{n}]")
        duur_voor += duur
        n += 1
    rest = slot_van - duur_voor
    if rest > 0.02:  # laatste clip vasthouden tot het slot
        filters[-1] = filters[-1].replace(f"[v{n - 1}]", f",tpad=stop_mode=clone:stop_duration={rest:.3f}[v{n - 1}]")
    ingangen += ["-ss", f"{SLOTDUUR - slot_duur:.3f}", "-i", SLOT]
    filters.append(f"[{n}:v]trim=duration={slot_duur:.3f},setpts=PTS-STARTPTS,fps=30,scale=1080:1920,setsar=1,format=yuv420p[v{n}]")
    n += 1
    filters.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[beeld]")
    # tekst: kop bovenin tot de tweede zin, daarna per zin een onderschrift (niet in het slot, dat heeft eigen tekst)
    tekst = []

    def regels(tekstje, groot, y0, van, tot, nr):
        hoogte = int(groot * 1.32)
        for j, regel in enumerate(tekstje.split(chr(10))):
            tf = tekstbestand(os.path.join(UIT, f"{naam}-{nr}-{j}.txt"), regel)
            tekst.append(f"drawtext=fontfile='{FONT}':textfile='{tf}':fontsize={groot}:fontcolor=white:"
                         f"x=(w-text_w)/2:y={y0 + j * hoogte}:box=1:boxcolor=0x14161c@0.8:boxborderw=16:"
                         f"enable='between(t,{van:.2f},{tot:.2f})'")

    regels(tip["kop"], 96, 230, 0, z[1]["van"], "kop")
    for i, zin in enumerate(z[1:], start=1):
        if z[i]["van"] >= slot_van - 0.05:
            break
        eind = min(z[i + 1]["van"] if i + 1 < len(z) else totaal, slot_van)
        t = zin["zin"]
        for woord, getal in (("zero point two means zero point two", "0.2 mm means 0.2 mm"), ("zero point one", "0.1"), ("zero point two", "0.2"), ("zero point three", "0.3")):
            t = t.replace(woord, getal)
        regels(chr(10).join(textwrap.wrap(t, 22)), 66, 1400, zin["van"], eind, f"z{i}")
    filters.append("[beeld]" + ",".join(tekst) + "[uitbeeld]")
    stem = os.path.join(STEM, naam + ".wav")
    filters.append(f"[{n}:a]apad,atrim=duration={totaal:.3f},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[uitgeluid]")
    uit = os.path.join(UIT, f"{naam}-geluid.mp4")
    cmd = ["ffmpeg", "-v", "error", "-y", *ingangen, "-i", stem, "-filter_complex", ";".join(filters),
           "-map", "[uitbeeld]", "-map", "[uitgeluid]", "-t", f"{totaal:.3f}", "-r", "30",
           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", uit]
    subprocess.run(cmd, check=True)
    print(naam, f"{totaal:.2f} s", "slot vanaf", f"{slot_van:.2f}")


for naam in (sys.argv[4:] or TIPS):
    maak(naam, TIPS[naam])
