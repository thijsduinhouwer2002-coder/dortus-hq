#!/usr/bin/env python3
"""Reeks B (week 18 dec 2026): stem eerst, beeld volgt, dan montage 1080x1920 met grote woorden en toetsen.

  python maak_b.py stem B1      -> <werk>/zinnen/*.wav, stem.wav, tijdlijn.json
  (Blender) neem_b.py -- B1 <werk>  -> <werk>/beelden/*.png
  python maak_b.py monteer B1   -> <werk>/B1.mp4

Ondertitels zoals codex-vroid-af/maak.py: één woord tegelijk, Arial Black, wit met zwarte rand, op de woordtijden van
faster-whisper uit de echte stem. Daarboven: de kop (grote gele tekst vanaf beeld 1, hook) en de toetsen per zin.
Stem: Kokoro (besluit 8 dec), tenzij ELEVENLABS_API_KEY gezet is.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
HQ = HIER.parents[3]
sys.path.insert(0, str(HQ / "commercie" / "filmpjes" / "stem"))
sys.path.insert(0, str(HIER))
os.environ.setdefault("KOKORO_MODEL", "C:/Users/thijs/tools/kokoro/kokoro-v1.0.onnx")
os.environ.setdefault("KOKORO_VOICES", "C:/Users/thijs/tools/kokoro/voices-v1.0.bin")
import stem  # noqa: E402
from zinnen import SHORTS  # noqa: E402

SR = 24000
VOOR, NA = 0.06, 0.16
WERKROOT = Path(os.environ.get("B_WERK", "C:/Users/thijs/dortus-lokaal/week-1218/b"))


def run(*a):
    subprocess.run([str(x) for x in a], check=True)


def doe_stem(naam):
    werk = WERKROOT / naam
    werk.mkdir(parents=True, exist_ok=True)
    zin = SHORTS[naam]["zinnen"]
    clips, info = stem.maak_zinnen(zin, werk / "zinnen")
    stukken, t = [], 0.0
    for c, z in zip(clips, zin):
        lengte = VOOR + c["duur"] + NA
        stukken.append({"zin": z["tekst"], "start": round(t, 3), "stem_start": round(t + VOOR, 3), "stem_duur": c["duur"],
                        "lengte": round(lengte, 3), "toets": z.get("toets", "")})
        t += lengte
    t += 0.5  # eindbeeld
    spoor = np.zeros(int(t * SR) + SR, np.float32)
    for c, s in zip(clips, stukken):
        x, _ = stem.lees_wav(c["wav"])
        i0 = int(s["stem_start"] * SR)
        spoor[i0:i0 + len(x)] += x
    stem.schrijf_wav(werk / "stem.wav", spoor[: int(t * SR)])
    (werk / "tijdlijn.json").write_text(json.dumps({"stem": info, "lengte": round(t, 3), "stukken": stukken}, indent=1))
    print(naam, "lengte", round(t, 2), "s")


def woordtijden(wav):
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    x, sr = stem.lees_wav(wav)
    x16 = np.interp(np.arange(int(len(x) * 16000 / sr)) * sr / 16000, np.arange(len(x)), x).astype(np.float32)
    segs, _ = m.transcribe(x16, word_timestamps=True, language="en")
    return [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]


def ass_tijd(t):
    t = max(0.0, t)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def doe_monteer(naam):
    werk = WERKROOT / naam
    tl = json.loads((werk / "tijdlijn.json").read_text())
    zin = SHORTS[naam]["zinnen"]
    gehoord = woordtijden(werk / "stem.wav")
    woorden = []
    for z, s in zip(zin, tl["stukken"]):
        a0, a1 = s["stem_start"] - 0.05, s["stem_start"] + s["stem_duur"] + 0.05
        hier = [w for w in gehoord if a0 <= (w[0] + w[1]) / 2 <= a1]
        tok = z["tekst"].split()
        if len(hier) == len(tok):
            woorden += [(w[0], w[1], t_) for w, t_ in zip(hier, tok)]
        else:
            b0 = hier[0][0] if hier else s["stem_start"]
            b1 = hier[-1][1] if hier else s["stem_start"] + s["stem_duur"]
            tot = sum(len(t_) + 2 for t_ in tok)
            c = b0
            for t_ in tok:
                d = (b1 - b0) * (len(t_) + 2) / tot
                woorden.append((c, c + d, t_))
                c += d
            print(f"let op: {len(hier)} gehoord tegen {len(tok)} woorden in '{z['tekst']}', verdeeld naar lengte")
    if woorden:
        woorden[0] = (0.0, woorden[0][1], woorden[0][2])  # eerste woord vanaf beeld 1
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "",
           "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
           "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
           "MarginR, MarginV, Encoding",
           "Style: W,Arial Black,140,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,11,0,5,40,40,0,1",
           "Style: K,Arial Black,96,&H0000E5FF,&H0000E5FF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,9,0,5,30,30,0,1",
           "Style: T,Arial Black,62,&H00000000,&H00000000,&H0000E5FF,&H0000E5FF,1,0,0,0,100,100,0,0,3,16,0,5,30,30,0,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    lengte = tl["lengte"]
    for k, (a, b, w) in enumerate(woorden):
        eind = woorden[k + 1][0] if k + 1 < len(woorden) and woorden[k + 1][0] - b < 0.35 else b + 0.15
        tekst = w.strip(" ,.?!").upper()
        ass.append(f"Dialogue: 0,{ass_tijd(a)},{ass_tijd(eind)},W,,0,0,0,,{{\\pos(540,1330)}}{tekst}")
    eerste_eind = tl["stukken"][1]["start"] if len(tl["stukken"]) > 1 else 2.0
    ass.append(f"Dialogue: 1,{ass_tijd(0)},{ass_tijd(max(2.2, eerste_eind))},K,,0,0,0,,{{\\pos(540,430)}}{SHORTS[naam]['kop']}")
    for k, s in enumerate(tl["stukken"]):
        if s["toets"]:
            e = tl["stukken"][k + 1]["start"] if k + 1 < len(tl["stukken"]) else lengte
            ass.append(f"Dialogue: 1,{ass_tijd(s['start'] + 0.1)},{ass_tijd(e)},T,,0,0,0,,{{\\pos(540,1620)}} {s['toets']} ")
    (werk / "woorden.ass").write_text("\n".join(ass) + "\n", encoding="utf-8")
    uit = werk / f"{naam}.mp4"
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", "beelden/b%04d.png", "-i", "stem.wav",
         "-filter_complex",
         "[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:0.6:5:5:0.0,subtitles=woorden.ass,format=yuv420p[v];"
         "[1:a]aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]",
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-profile:v", "high",
         "-r", "30", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(uit)],
        check=True, cwd=str(werk))
    (werk / "woorden.json").write_text(json.dumps(woorden, indent=1))
    print(json.dumps({"uit": str(uit), "lengte": lengte}))


if __name__ == "__main__":
    {"stem": doe_stem, "monteer": doe_monteer}[sys.argv[1]](sys.argv[2])
