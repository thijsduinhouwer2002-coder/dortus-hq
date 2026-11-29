#!/usr/bin/env python3
"""Montage lange Click Cuts-video zonder stem (#527, Regisseur 29 nov 2026).

Gebruikt de bouwstenen van regisseur-32/monteer_lang.py (echte muispijl uit muis.txt, hoofdstuklabel, srt en
hoofdstukken), met drie verschillen: (1) de tekst uit tekst.md staat groter in beeld, met de regelbreuk " / " uit
tekst.md, de hele regel in één keer; (2) geen stem: onder het beeld rustige muziek (Mixkit 623 "Deep Urban", Mixkit
Free License, vanaf MUZIEK_BEGIN s, het gelijkmatige stuk) met een zacht tikje bij elke echte klik; (3) loudnorm -16 LUFS.
    python3 monteer_stil.py <opnamemap> <tijdenmap> <muziek.mp3> <uit.mp4>"""
import json
import os
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER.parent / "regisseur-32"))
import monteer_lang as ml  # noqa: E402

ml.GROOT = int(os.environ.get("GROOT", "58"))
ml.ONDER_Y = 1020
MUZIEK_BEGIN = float(os.environ.get("MUZIEK_BEGIN", "128.0"))
MUZIEK_GAIN = 0.55


def stukken_stil(z):
    return [{"regels": z["tekst"].split(" / "), "begin": z["begin"], "eind": z["eind"]}]


ml.ondertitel_stukken = stukken_stil
MIDDEN_X = 604   # midden van het 3D-venster (x 74 tot 1135): de tekst bedekt het N-paneel met de knoppen niet


def tekst_vak(rs):
    """Tekst onderin het 3D-venster, links van het N-paneel, zodat elke geklikte knop in beeld blijft."""
    f = ml.font(ml.GROOT)
    im = ml.Image.new("RGBA", (ml.W, ml.H), (0, 0, 0, 0))
    d = ml.ImageDraw.Draw(im)
    lh = int(ml.GROOT * 1.22)
    breed = max(d.textlength(r, font=f) for r in rs)
    assert breed <= 1030, f"regel te breed voor het 3D-venster: {rs}"
    hoog = lh * len(rs)
    y0 = ml.ONDER_Y - hoog
    d.rounded_rectangle([MIDDEN_X - breed / 2 - 24, y0 - 14, MIDDEN_X + breed / 2 + 24, y0 + hoog + 8], radius=18,
                        fill=(12, 12, 14, 205))
    y = y0
    for r in rs:
        d.text((MIDDEN_X - d.textlength(r, font=f) / 2, y), r, font=f, fill=(255, 255, 255), stroke_width=3,
               stroke_fill=(0, 0, 0))
        y += lh
    return im


ml.tekst_png = tekst_vak


def main():
    opn, tmap, muziek, uit = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
    tijden = json.loads((tmap / "tijden.json").read_text())
    film = json.loads((opn / "film.json").read_text())
    W, H, FPS, SR = ml.W, ml.H, ml.FPS, ml.SR
    n = int(round(tijden["lengte"] * FPS))
    muis, lagen, pl = ml.muis_lees(opn), ml.Lagen(tijden), ml.pijl()
    tmp = uit.with_suffix(".beeld.mp4")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                            "-pix_fmt", "yuv420p", "-r", str(FPS), str(tmp)], stdin=subprocess.PIPE)
    laatst = None
    for i, b in enumerate(ml.beelden(opn / "scherm-ruw.ts", n)):
        im, laatst = ml.maak_beeld(b, i, muis, laatst, lagen, pl)
        enc.stdin.write(im.tobytes())
    enc.stdin.close()
    enc.wait()
    ns = n * SR // FPS
    ruw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{MUZIEK_BEGIN:.3f}", "-i", str(muziek), "-t",
                          f"{n / FPS + 0.5:.2f}", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    mz = np.frombuffer(ruw, np.float32)[:ns] * MUZIEK_GAIN
    mix = np.zeros(ns, np.float32)
    mix[:len(mz)] = mz
    fi, fo = int(1.0 * SR), int(2.0 * SR)
    mix[:fi] *= np.linspace(0, 1, fi)
    mix[-fo:] *= np.linspace(1, 0, fo)
    for kt in film["kliks"]:
        ml.g.plak(mix, kt, ml.g.tik() * 1.6)
    st = np.stack([mix, mix], axis=1)
    wav = uit.with_suffix(".wav")
    with wave.open(str(wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((np.clip(st, -0.98, 0.98) * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-i", str(wav), "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-ar", "48000", "-t", f"{n / FPS:.3f}", "-movflags", "+faststart", str(uit)], check=True)
    tmp.unlink()
    wav.unlink()
    srt = []
    for k, s in enumerate(lagen.subs, 1):
        srt.append(f"{k}\n{ml.srt_tijd(s['begin'])} --> {ml.srt_tijd(s['eind'])}\n" + "\n".join(s["regels"]) + "\n")
    uit.with_suffix(".srt").write_text("\n".join(srt))
    hs = [f"{int(h['begin'] if i else 0) // 60}:{int(h['begin'] if i else 0) % 60:02d} {h['naam']}"
          for i, h in enumerate(tijden["hoofdstukken"])]
    Path(str(uit.with_suffix("")) + "-hoofdstukken.txt").write_text("\n".join(hs) + "\n")
    print(json.dumps({"duur": round(n / FPS, 2), "kliks": len(film["kliks"]), "vangnet": film["vangnet"],
                      "laat": film.get("laat", []), "hoofdstukken": hs}))


if __name__ == "__main__":
    main()
