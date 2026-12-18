#!/usr/bin/env python3
"""PRO-STEM-1812: ruwe verticale montage (1080x1920) van de Short "eerdere proef met G", twee openingszinnen.

Bron (opdracht Codex): organisatie/codex/samenwerking/groei/pro-voorwerk-1812.md, sectie "Short · eerdere proef met G".
Beeld: alleen bestaand materiaal van deze G-versie, w-G/exploded.jpg uit dortus-lokaal/kits-eg-2026-12-17
(de exploded view die bij de kit hoort, gemaakt door Click Joints Pro op 17 dec). Geen nieuwe render, geen AI-beeld.
Stem: Kokoro-82M lokaal via commercie/filmpjes/stem/stem.py, af_heart, snelheid 1.06 (zoals informatief-1).
Zin 2 tot 4 worden één keer gemaakt en in A en B gelijk gebruikt: alleen de openingszin verschilt.
Woordtijden (voor "two", "seven", "neck", "left") met faster-whisper op de eigen stem.

Gebruik: KOKORO_MODEL=... KOKORO_VOICES=... python monteer.py <exploded.jpg> <uitmap-mp4>
Schrijft tijden.json en contactblad.jpg naast dit script."""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HIER = Path(__file__).resolve().parent
HQ = HIER.parents[3]
sys.path.insert(0, str(HQ / "commercie" / "filmpjes" / "stem"))
os.environ.setdefault("KOKORO_STEM", "af_heart")
os.environ.setdefault("KOKORO_SNELHEID", "1.06")
import stem  # noqa: E402

W, H = 1080, 1920
SR = stem.SR
BG = (40, 40, 42)
GEEL = (255, 214, 64)
F = "C:/Windows/Fonts/arialbd.ttf"

OPENING = {"A": "Can you spot the two missing joints?", "B": "Two joints are missing from this avatar."}
REST = ["On this avatar, Click Joints Pro placed seven out of nine.",
        "It skipped the neck and left shoulder.",
        "Before you export, check the joints in Blender against your rig."]
ONDERTITEL = {"On this avatar, Click Joints Pro placed seven out of nine.":
              "On this avatar, Click Joints Pro placed 7 out of 9."}
VOOR, TUSSEN, NA_NEGEN, SLOT = 0.25, 0.40, 0.70, 1.80

# exploded.jpg is 1600x1600; uitsnede en plekken in beeldpixels (zelf afgelezen, G's linkerkant = rechts in beeld)
UIT = (90, 90, 1510, 1510)
SCHAAL = W / (UIT[2] - UIT[0])
BEELD_Y = 330
NEK = (800, 348, 44)
LSCHOUDER = (925, 372, 48)
BADGE = (1180, 640)


def font(n):
    return ImageFont.truetype(F, n)


def naar_frame(x, y):
    return (x - UIT[0]) * SCHAAL, BEELD_Y + (y - UIT[1]) * SCHAAL


def tekst_rand(d, xy, t, f, kleur=(255, 255, 255), anker="mm", rand=5):
    d.text(xy, t, font=f, fill=kleur, anchor=anker, stroke_width=rand, stroke_fill=(0, 0, 0))


def ondertitel(d, zin, y=1560):
    """Ondertitel in twee regels hooguit, het woord "two" geel (nadruk)."""
    f = font(64)
    woorden, regels, r = zin.split(), [], []
    for w in woorden:
        if d.textlength(" ".join(r + [w]), font=f) > 960 and r:
            regels.append(r)
            r = []
        r.append(w)
    regels.append(r)
    for i, rg in enumerate(regels):
        breed = d.textlength(" ".join(rg), font=f)
        x = (W - breed) / 2
        for w in rg:
            kleur = GEEL if w.strip("?.,").lower() == "two" else (255, 255, 255)
            d.text((x, y + i * 82), w, font=f, fill=kleur, anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0))
            x += d.textlength(w + " ", font=f)


def ring(d, plek, label, label_rechts=True):
    x, y = naar_frame(plek[0], plek[1])
    r = plek[2] * SCHAAL + 10
    d.ellipse((x - r, y - r, x + r, y + r), outline=GEEL, width=9)
    f = font(46)
    if label_rechts:
        tekst_rand(d, (x + r + 8, y - r - 14), label, f, GEEL, "lm")
    else:
        tekst_rand(d, (x - r - 8, y - r - 14), label, f, GEEL, "rm")


def frame(basis, toestand):
    im = basis.copy()
    d = ImageDraw.Draw(im)
    # altijd zichtbaar
    d.rounded_rectangle((150, 120, 930, 220), 24, fill=(0, 0, 0))
    tekst_rand(d, (W / 2, 170), "Earlier test · Avatar G", font(56), (255, 255, 255), "mm", 0)
    if toestand.get("badge"):
        bx, by = naar_frame(*BADGE)
        d.rounded_rectangle((bx - 165, by - 120, bx + 165, by + 120), 28, fill=(0, 0, 0), outline=GEEL, width=6)
        tekst_rand(d, (bx, by - 30), "7/9", font(120), GEEL, "mm", 0)
        tekst_rand(d, (bx, by + 70), "joints placed", font(40), (255, 255, 255), "mm", 0)
    if toestand.get("nek"):
        ring(d, NEK, "Neck", label_rechts=False)
    if toestand.get("schouder"):
        ring(d, LSCHOUDER, "Left shoulder", label_rechts=True)
    if toestand.get("slot"):
        d.rounded_rectangle((110, 1290, 970, 1430), 30, fill=GEEL)
        d.text((W / 2, 1360), "Check before export", font=font(72), fill=(0, 0, 0), anchor="mm")
    if toestand.get("zin"):
        ondertitel(d, toestand["zin"])
    return im


def woordtijden(wav):
    from faster_whisper import WhisperModel
    if not hasattr(woordtijden, "m"):
        woordtijden.m = WhisperModel("base.en", device="cpu", compute_type="int8")
    x, sr = stem.lees_wav(wav)  # als array, zodat av geen bestand hoeft te openen; whisper wil 16 kHz
    x16 = np.interp(np.arange(int(len(x) * 16000 / sr)) * sr / 16000, np.arange(len(x)), x).astype(np.float32)
    segs, _ = woordtijden.m.transcribe(x16, word_timestamps=True, language="en")
    return [(w.word.strip(" .,?").lower(), round(w.start, 3), round(w.end, 3)) for s in segs for w in s.words]


def eerste(woorden, naam, standaard):
    for w, a, _ in woorden:
        if w == naam:
            return a
    return standaard


def main():
    bron, uitmap = Path(sys.argv[1]), Path(sys.argv[2])
    uitmap.mkdir(parents=True, exist_ok=True)
    werk = uitmap / "werk"
    werk.mkdir(exist_ok=True)

    basis = Image.new("RGB", (W, H), BG)
    g = Image.open(bron).convert("RGB").crop(UIT).resize((W, W), Image.LANCZOS)
    basis.paste(g, (0, BEELD_Y))

    rest, info = stem.maak_zinnen([{"tekst": t} for t in REST], werk / "rest")
    for c, t in zip(rest, REST):
        c["tekst"] = t
    tijden = {"stem": info, "varianten": {}}
    contact = []
    for v, open_zin in OPENING.items():
        op, _ = stem.maak_zinnen([{"tekst": open_zin}], werk / f"open-{v}")
        op[0]["tekst"] = open_zin
        clips = op + rest
        # tijdlijn
        t, plan = VOOR, []
        for i, c in enumerate(clips):
            plan.append({"tekst": c["tekst"], "start": round(t, 3), "duur": round(c["duur"], 3),
                         "woorden": woordtijden(c["wav"])})
            t += c["duur"] + (NA_NEGEN if i == 1 else TUSSEN)
        eind = plan[-1]["start"] + plan[-1]["duur"] + SLOT
        audio = np.zeros(int(eind * SR) + SR, np.float32)
        for p, c in zip(plan, clips):
            x, _ = stem.lees_wav(c["wav"])
            i0 = int(p["start"] * SR)
            audio[i0:i0 + len(x)] += x
        audio = audio[:int(eind * SR)]
        wav = werk / f"stem-{v}.wav"
        stem.schrijf_wav(wav, audio)

        z2, z3, z4 = plan[1], plan[2], plan[3]
        t_badge = z2["start"] + eerste(z2["woorden"], "seven", z2["duur"] * 0.7)
        t_nek = z3["start"] + eerste(z3["woorden"], "neck", z3["duur"] * 0.4)
        t_sch = z3["start"] + eerste(z3["woorden"], "left", z3["duur"] * 0.6)
        t_slot = z4["start"] + z4["duur"] + 0.15
        wissels = sorted({0.0, z2["start"], t_badge, z3["start"], t_nek, t_sch, z4["start"], t_slot})

        def toestand(t):
            zin = ONDERTITEL.get(plan[0]["tekst"], plan[0]["tekst"])  # openingszin vanaf het eerste beeld
            for p in plan:
                if t >= p["start"] - 0.05:
                    zin = ONDERTITEL.get(p["tekst"], p["tekst"])
            return {"zin": zin, "badge": t >= t_badge, "nek": t >= t_nek, "schouder": t >= t_sch, "slot": t >= t_slot}

        lijst = []
        for i, a in enumerate(wissels):
            b = wissels[i + 1] if i + 1 < len(wissels) else eind
            if b - a < 0.01:
                continue
            png = werk / f"{v}-{i:02d}.png"
            frame(basis, toestand(a + 0.001)).save(png)
            lijst.append((png, b - a))
            if v == "A" or i in (0, len(wissels) - 1):
                contact.append((f"{v} {a:.1f}s", png))
        cl = werk / f"concat-{v}.txt"
        cl.write_text("".join(f"file '{p.as_posix()}'\nduration {d:.3f}\n" for p, d in lijst)
                      + f"file '{lijst[-1][0].as_posix()}'\n", encoding="utf8")
        mp4 = uitmap / f"pro-stem-1812-{v}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(cl), "-i", str(wav),
                        "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k",
                        "-shortest", "-movflags", "+faststart", str(mp4)], check=True)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                                   capture_output=True, text=True).stdout)
        tijden["varianten"][v] = {
            "openingszin": open_zin, "openingszin_duur_s": plan[0]["duur"],
            "spraak_totaal_s": round(sum(p["duur"] for p in plan), 3), "video_duur_s": round(dur, 3),
            "zinnen": [{k: p[k] for k in ("tekst", "start", "duur")} for p in plan],
            "aanwijzers_s": {"7/9": round(t_badge, 2), "nek": round(t_nek, 2), "linkerschouder": round(t_sch, 2),
                             "check_before_export": round(t_slot, 2)},
            "mp4": f"C:/Users/thijs/dortus-lokaal/pro-stem-1812/{mp4.name}"}
        print(v, "video", round(dur, 2), "s, opening", plan[0]["duur"], "s")

    (HIER / "tijden.json").write_text(json.dumps(tijden, indent=1, ensure_ascii=False), encoding="utf8")
    # contactblad: alle beeldwissels van A plus de eerste van B
    k = 270
    blad = Image.new("RGB", (k * 4 + 50, (len(contact) + 3) // 4 * (k * 16 // 9 + 50) + 10), (20, 20, 20))
    d = ImageDraw.Draw(blad)
    for i, (naam, png) in enumerate(contact):
        x, y = 10 + (i % 4) * (k + 10), 10 + (i // 4) * (k * 16 // 9 + 50)
        blad.paste(Image.open(png).resize((k, k * 16 // 9)), (x, y))
        d.text((x, y + k * 16 // 9 + 6), naam, font=font(26), fill=(255, 255, 255))
    blad.save(HIER / "contactblad.jpg", quality=85)


if __name__ == "__main__":
    main()
