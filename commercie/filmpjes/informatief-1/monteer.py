#!/usr/bin/env python3
"""Montage van de informatieve pilot (15 dec 2026). Twee stappen:

1. python monteer.py tijdlijn <script.json> <stemmap> <tijdlijn.json>
   Legt de zinnen achter elkaar (stem eerst, beeld volgt), maakt per zin twee shots (snede halverwege, zodat
   geen beeld langer dan ±2 s blijft staan) en zoekt met faster-whisper de woordtijden voor de ondertitels.
2. python monteer.py film <tijdlijn.json> <beeldenmap> <uit.mp4>
   Ondertitels per 2 tot 3 woorden (gesproken woord geel), een chip met het getal van het shot, label Render
   rechtsboven in elk beeld, een kleine zoompunch op elke snede, stem genormaliseerd naar -14 LUFS.

Regels: ../formule-informatief.md. Veilige zone 1080x1920: boven 240, onder 660, links 120, rechts 160 vrij."""
import json
import os
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HIER, "..", "regisseur-31", "fonts", "Poppins-ExtraBold.ttf")
W, H, FPS, SR = 1080, 1920, 30, 24000
VEILIG = (120, 240, W - 160, H - 660)
LEAD, PAUZE, STAART = 0.05, 0.22, 1.5

CHIPS = {  # tekst bovenin per shot (kort, alleen wat de stem al zegt)
    "fout_a": ("FUSED", (230, 40, 40)), "fout_b": ("FUSED", (230, 40, 40)), "fig_fout_a": ("FUSED", (230, 40, 40)),
    "snijbol_b": ("0.35 mm gap", (30, 140, 70)), "vrij_a": ("0.35 mm gap", (30, 140, 70)),
    "fout_zoom_a": ("0 mm gap", (230, 40, 40)), "fout_zoom_b": ("0 mm gap", (230, 40, 40)),
    "spleet_a": ("0.2 mm", (40, 40, 40)), "spleet_b": (None, (40, 40, 40)),   # None: volgt de spleet in beeld
    "lagen_b": ("mid-air layers", (230, 40, 40)),
    "zakken_a": ("0.2 mm: can stick", (230, 40, 40)), "zakken_b": ("0.4 mm: more room", (40, 40, 40)),
    "opening_a": ("opening < ball", (40, 40, 40)),
    "test_a": ("gap test 0.2 to 0.4 mm", (40, 40, 40)), "test_b": ("gap test 0.2 to 0.4 mm", (40, 40, 40)),
}


def lees_wav(p):
    with wave.open(p, "rb") as w:
        return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32768.0


def tijdlijn(script_pad, stemmap, uit):
    script = json.load(open(script_pad, encoding="utf8"))
    stem = json.load(open(os.path.join(stemmap, "stem.json"), encoding="utf8"))
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    t, zinnen, shots, woorden = LEAD, [], [], []
    for i, (z, s) in enumerate(zip(script["zinnen"], stem["zinnen"])):
        x = lees_wav(s["wav"])
        a = np.interp(np.arange(int(len(x) * 16000 / SR)) * SR / 16000, np.arange(len(x)), x).astype(np.float32)
        segs, _ = m.transcribe(a, word_timestamps=True, language="en")
        gw = [(w.start, w.end) for sg in segs for w in sg.words]
        toon = z["tekst"].split()
        for j, wd in enumerate(toon):   # getoond woord j -> gesproken woord (proportioneel; "0.2" is "point two")
            k = min(len(gw) - 1, round(j * len(gw) / len(toon))) if gw else 0
            st = gw[k][0] if gw else s["duur"] * j / len(toon)
            woorden.append({"w": wd, "t": round(t + st, 3), "zin": i})
        zinnen.append({"wav": s["wav"], "van": round(t, 3), "duur": s["duur"], "tekst": z["tekst"]})
        eind = t + s["duur"]
        t = eind + PAUZE
    eind_film = zinnen[-1]["van"] + zinnen[-1]["duur"] + STAART
    grenzen = [0.0] + [zn["van"] - 0.04 for zn in zinnen[1:]] + [eind_film]
    for i, z in enumerate(script["zinnen"]):
        a, b = grenzen[i], grenzen[i + 1]
        mid = (a + b) / 2
        na, nb = z.get("shots") or (z["shot"] + "_a", z["shot"] + "_b")   # "shots": eigen namen per helft
        shots += [{"naam": na, "van": round(a, 3), "tot": round(mid, 3)},
                  {"naam": nb, "van": round(mid, 3), "tot": round(b, 3)}]
    json.dump({"duur": round(eind_film, 3), "zinnen": zinnen, "shots": shots, "woorden": woorden,
               "stem": stem["info"]}, open(uit, "w", encoding="utf8"), indent=1)
    print("duur", round(eind_film, 2), "s,", len(shots), "shots, langste",
          round(max(s["tot"] - s["van"] for s in shots), 2), "s")


def groepen(woorden):
    """2 tot 3 woorden per kaart, nooit over een zin heen; een kaart eindigt op een leesteken."""
    uit, cur = [], []
    for w in woorden:
        if cur and (cur[-1]["zin"] != w["zin"] or len(cur) == 3):
            uit.append(cur)
            cur = []
        cur.append(w)
        if w["w"][-1] in ".,?!" and len(cur) >= 2:
            uit.append(cur)
            cur = []
    if cur:
        uit.append(cur)
    return uit


def film(tl_pad, beelden, uit):
    tl = json.load(open(tl_pad, encoding="utf8"))
    f_ond = ImageFont.truetype(FONT, 84)
    f_chip = ImageFont.truetype(FONT, 58)
    f_label = ImageFont.truetype(FONT, 40)
    gr = groepen(tl["woorden"])
    kaarten = []
    for i, g in enumerate(gr):
        van = g[0]["t"] - 0.05
        tot = gr[i + 1][0]["t"] - 0.05 if i + 1 < len(gr) else tl["duur"]
        zin = tl["zinnen"][g[0]["zin"]]
        tot = min(tot, zin["van"] + zin["duur"] + 0.15) if i + 1 < len(gr) and gr[i + 1][0]["zin"] != g[0]["zin"] else tot
        kaarten.append((van, tot, g))
    n = round(tl["duur"] * FPS)
    # achtergrond: zacht verloop (boven koel donker, onder warm), zoals een bureau in de avond
    yy = np.linspace(0, 1, H)[:, None, None]
    boven, onder = np.array([34, 38, 48]), np.array([74, 62, 54])
    rgb = (boven * (1 - yy) + onder * yy) * np.ones((1, W, 1))
    xx = np.linspace(-1, 1, W)[None, :, None]
    rgb = rgb * (1 - 0.18 * xx ** 2)
    achter = Image.fromarray(np.dstack([rgb.astype(np.uint8)[:, :, :3], np.full((H, W, 1), 255, np.uint8)]), "RGBA")
    tmp = os.path.join(os.path.dirname(os.path.abspath(uit)), "_beelden")
    os.makedirs(tmp, exist_ok=True)
    for f in range(n):
        t = f / FPS
        sh = next(s for s in tl["shots"] if s["van"] <= t + 1e-6 < s["tot"] + 1e-6)
        img = Image.open(os.path.join(beelden, f"b{f:04d}.png")).convert("RGBA")
        img = Image.alpha_composite(achter, img).convert("RGB")
        dt = t - sh["van"]
        z = 1.0 + 0.035 * max(0.0, 1 - dt / 0.22) ** 2      # zoompunch op de snede
        if z > 1.0001:
            w2, h2 = int(W / z), int(H / z)
            img = img.crop(((W - w2) // 2, (H - h2) // 2, (W - w2) // 2 + w2, (H - h2) // 2 + h2)).resize((W, H))
        d = ImageDraw.Draw(img)
        # label Render, rechtsboven, altijd
        l, tp, r, bt = d.textbbox((0, 0), "Render", font=f_label)
        x0, y0 = VEILIG[2] - (r - l) - 16, VEILIG[1] + 6
        d.rounded_rectangle((x0 - 16, y0 - 8, x0 + (r - l) + 16, y0 + (bt - tp) + 14), 14, fill=(0, 0, 0))
        d.text((x0 - l, y0 - tp), "Render", font=f_label, fill=(255, 255, 255))
        # chip met het getal
        chip = CHIPS.get(sh["naam"])
        if chip and chip[0] is None:   # zelfde formule als beelden.py (spleet_b): 0,2 naar 0,4 mm
            u = dt / max(1e-6, sh["tot"] - sh["van"])
            v = min(1.0, max(0.0, (u - 0.15) / 0.45))
            gg = 0.2 + 0.2 * v * v * (3 - 2 * v)
            chip = (f"{round(gg * 20) / 20:.2f}".rstrip("0") + " mm", chip[1])
        if chip:
            l, tp, r, bt = d.textbbox((0, 0), chip[0], font=f_chip)
            cw, ch = r - l + 48, bt - tp + 30
            cx, cy = (W - cw) // 2, VEILIG[1] + 90
            assert cx >= VEILIG[0] - 2, chip[0]
            d.rounded_rectangle((cx, cy, cx + cw, cy + ch), 22, fill=(255, 255, 255))
            d.text((cx + 24 - l, cy + 15 - tp), chip[0], font=f_chip, fill=chip[1])
        # ondertitel
        k = next((k for k in kaarten if k[0] <= t < k[1]), None)
        if k:
            woorden = k[2]
            tekst = " ".join(w["w"] for w in woorden)
            l, tp, r, bt = d.textbbox((0, 0), tekst, font=f_ond, stroke_width=9)
            regels = [woorden]
            if r - l > VEILIG[2] - VEILIG[0] - 10:
                regels = [woorden[:-1], woorden[-1:]]
            y = VEILIG[3] - (130 if len(regels) == 1 else 230)
            for rg in regels:
                s = " ".join(w["w"] for w in rg)
                l, tp, r, bt = d.textbbox((0, 0), s, font=f_ond, stroke_width=9)
                x = (VEILIG[0] + VEILIG[2] - (r - l)) // 2 - l      # midden van de veilige zone
                assert x >= VEILIG[0] and x + (r - l) <= VEILIG[2], s
                for w in rg:
                    actief = w["t"] <= t and all(not (w2["t"] <= t) or w2 is w for w2 in rg[rg.index(w) + 1:])
                    d.text((x, y - tp), w["w"], font=f_ond, fill=(255, 214, 10) if actief else (255, 255, 255),
                           stroke_width=9, stroke_fill=(0, 0, 0))
                    x += d.textlength(w["w"] + " ", font=f_ond)
                y += (bt - tp) + 12
        img.save(os.path.join(tmp, f"m{f:04d}.png"))
    # stem (24 kHz) naar 48 kHz, plus eigen geluid uit ../geluid/geluid.py (met code gemaakt: sinus en ruis, geen
    # muziek of geluid van een ander): heel zacht bed in A-majeur, een zoef op elke nieuwe zin, een tik op de snede
    # halverwege een zin
    sys.path.insert(0, os.path.join(HIER, "..", "geluid"))
    import geluid as gl
    SR2 = gl.SR
    n2 = int(tl["duur"] * SR2) + SR2
    audio = np.zeros(n2, np.float64)
    for z in tl["zinnen"]:
        x = lees_wav(z["wav"])
        x2 = np.interp(np.arange(int(len(x) * SR2 / SR)) * SR / SR2, np.arange(len(x)), x)
        gl.plak(audio, z["van"], x2)
    bed = gl.bed_joints(tl["duur"] + 1.0) * 0.45            # rond -28 dB onder de stempiek
    t_bed = np.arange(len(bed)) / SR2
    bed *= np.clip(t_bed / 0.6, 0, 1) * np.clip((tl["duur"] - t_bed) / 1.2, 0, 1)   # in- en uitfaden
    audio[:len(bed)] += bed[:n2]
    zin_starts = {round(z["van"] - 0.04, 2) for z in tl["zinnen"]}
    for s in tl["shots"][1:]:
        if any(abs(s["van"] - z) < 0.06 for z in zin_starts):
            gl.plak(audio, max(0.0, s["van"] - 0.12), gl.zoef(0.26) * 1.2)
        else:
            gl.plak(audio, s["van"], gl.tik() * 0.8)
    SR_UIT = SR2
    wav = os.path.join(tmp, "stem.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR_UIT)
        w.writeframes((np.clip(audio, -1, 1) * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i",
                    os.path.join(tmp, "m%04d.png"), "-i", wav, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac",
                    "-b:a", "160k", "-ar", "48000", "-t", f"{tl['duur']:.3f}", "-movflags", "+faststart", uit],
                   check=True)
    print("klaar", uit)


if __name__ == "__main__":
    if sys.argv[1] == "tijdlijn":
        tijdlijn(*sys.argv[2:5])
    else:
        film(*sys.argv[2:5])
