#!/usr/bin/env python3
"""Maakt de Codex VRoid-Shorts af: stem, ondertitels per woord, 1080x1920 (opdracht hoofdchat 16 dec 2026).

Bron: de mp4's van Codex in organisatie/codex/shorts/ (echte Blender-viewport, 720x1280, muziek, geen stem).
Per beeldwissel één zin. Is een zin langer dan zijn stuk beeld, dan loopt dat stuk beeld en geluid iets trager
(setpts en atempo met dezelfde factor), zodat klikgeluiden op het beeld blijven. De muziek gaat zacht onder de stem.
Ondertitels: één woord tegelijk, wit met zwarte rand, op de woordtijden van faster-whisper uit de echte stem.

Gebruik:  python maak.py neck|explode [werkmap]
Stem: STEM_MP3=<mp3 van de hoofdchat> (ElevenLabs), anders Kokoro (alleen als tijdelijke proef).
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
HQ = HIER.parents[2]
sys.path.insert(0, str(HQ / "commercie" / "filmpjes" / "stem"))
import stem  # noqa: E402

SR = 24000
FILMS = {
    "neck": {
        "bron": HQ / "organisatie/codex/shorts/VRoid-Neck.mp4",
        "uit": "vroid-neck-1080.mp4",
        "grenzen": [0.0, 1.6, 3.53, 5.0, 7.0, 9.43, 11.4, 14.0],
        "balk": {6: "10 STL parts"},  # ingebrande merknaam-balk van Codex afdekken (keuring 16 dec, moet 1)
        "zinnen": [
            {"tekst": "What holds her head on?"},
            {"tekst": "Click the head. It's a separate part."},
            {"tekst": "G, Z, 36, Enter.", "uitspraak": "G, Z, thirty six, Enter.", "krimp": (0.12, 0.06), "tempo": 1.1},
            {"tekst": "There's a ball on the neck."},
            {"tekst": "And a socket under the head."},
            {"tekst": "Alt G puts it back."},
            {"tekst": "Ten parts, all STL files. Enjoy."},
        ],
    },
    "explode": {
        "bron": HQ / "organisatie/codex/shorts/VRoid-Explode.mp4",
        "uit": "vroid-explode-1080.mp4",
        "grenzen": [0.0, 1.9, 2.67, 4.37, 5.97, 8.27, 10.03, 12.83, 13.97, 15.0],
        "balk": {7: "Back together"},
        "zinnen": [
            {"tekst": "Ten parts. One drag."},
            {"tekst": "A to select all."},
            {"tekst": "F3, origin to geometry.", "uitspraak": "F three, origin to geometry."},
            {"tekst": "F9, bounds center.", "uitspraak": "F nine, bounds center."},
            {"tekst": "Options, affect only locations."},
            {"tekst": "Now S, and drag."},
            {"tekst": "Same size, just more space."},
            {"tekst": "Drag them back in."},
            {"tekst": "Untick Locations. Enjoy.", "krimp": (0.12, 0.06), "tempo": 1.1, "zoom": True},
        ],
    },
}
VOOR = 0.08   # stilte voor elke zin in zijn stuk (s)
NA = 0.12     # lucht na elke zin (s)
MUZIEK = 0.22
TRAAG = 1.35  # hooguit zoveel trager; daarna het laatste beeld vasthouden  # muziek onder de stem (lineair, ±-13 dB)


def run(*a):
    subprocess.run([str(x) for x in a], check=True)


def woordtijden(wav):
    from faster_whisper import WhisperModel
    m = WhisperModel(os.environ.get("WHISPER_MODEL", "small.en"), device="cpu", compute_type="int8")
    x, sr = stem.lees_wav(wav)
    x16 = np.interp(np.arange(int(len(x) * 16000 / sr)) * sr / 16000, np.arange(len(x)), x).astype(np.float32)
    segs, _ = m.transcribe(x16, word_timestamps=True, language="en")
    return [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]


def krimp_stilte(x, lang=0.22, kort=0.12):
    """Pauzes binnen een zin (bijv. tussen "G, Z, 36, Enter") inkorten tot kort s (keuring 16 dec, moet 2 en 3)."""
    k = int(0.02 * SR)
    e = np.convolve(np.abs(x), np.ones(k) / k, mode="same")
    stil = e < 0.02 * e.max()
    uit, i = [], 0
    while i < len(x):
        if stil[i]:
            j = i
            while j < len(x) and stil[j]:
                j += 1
            if (j - i) / SR > lang:
                h = int(kort * SR / 2)
                uit += [x[i:i + h], x[j - h:j]]
            else:
                uit.append(x[i:j])
            i = j
        else:
            j = i
            while j < len(x) and not stil[j]:
                j += 1
            uit.append(x[i:j])
            i = j
    return np.concatenate(uit)


def ass_tijd(t):
    t = max(0.0, t)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def main():
    naam = sys.argv[1]
    f = FILMS[naam]
    werk = Path(sys.argv[2] if len(sys.argv) > 2 else HIER / f"werk-{naam}")
    werk.mkdir(parents=True, exist_ok=True)
    clips, info = stem.maak_zinnen(f["zinnen"], werk / "zinnen")
    g = f["grenzen"]
    for c, z in zip(clips, f["zinnen"]):
        x, _ = stem.lees_wav(c["wav"])
        x = krimp_stilte(x, *z.get("krimp", (0.22, 0.12)))
        if z.get("tempo"):  # hooguit 1,1x sneller (hoofdchat 16 dec), alleen waar de stem anders het beeld stil zet
            stem.schrijf_wav(c["wav"], x)
            uitw = Path(c["wav"]).with_name(Path(c["wav"]).stem + "-t.wav")
            run("ffmpeg", "-v", "error", "-y", "-i", c["wav"], "-af", f"atempo={z['tempo']}", "-ar", str(SR), uitw)
            x, _ = stem.lees_wav(uitw)
        stem.schrijf_wav(c["wav"], x)
        c["duur"] = round(len(x) / SR, 3)
    assert len(g) - 1 == len(clips)

    # 1. per stuk: factor bepalen, beeld en geluid van de bron rekken
    stukken, tijdlijn, t = [], [], 0.0
    for i, c in enumerate(clips):
        slot = g[i + 1] - 0.05 - g[i]  # 0.05 s eraf: het vastgehouden beeld mag nog niet het volgende zijn
        nodig = VOOR + c["duur"] + NA
        factor = min(max(1.0, nodig / slot), TRAAG)
        extra = max(0.0, nodig - slot * factor)  # rest: laatste beeld vasthouden
        v = werk / f"stuk-{i:02d}.mp4"
        run("ffmpeg", "-v", "error", "-y", "-ss", f"{g[i]:.3f}", "-to", f"{g[i + 1] - 0.05:.3f}", "-i", f["bron"],
            "-filter_complex",
            f"[0:v]setpts=(PTS-STARTPTS)*{factor:.4f},fps=30,tpad=stop_mode=clone:stop_duration={extra:.3f}"
            + (",zoompan=z='min(zoom+0.0025,1.12)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=720x1280:fps=30"
               if f["zinnen"][i].get("zoom") else "") + "[v];"
            f"[0:a]asetpts=PTS-STARTPTS,atempo={1 / factor:.4f},aresample=48000,apad=pad_dur={extra:.3f}[a]", "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "12", "-preset", "fast",
            "-c:a", "pcm_s16le", v.with_suffix(".mkv"))
        stukken.append(v.with_suffix(".mkv"))
        tijdlijn.append({"zin": f["zinnen"][i]["tekst"], "bron_van": g[i], "bron_tot": g[i + 1], "factor": round(factor, 3), "vast": round(extra, 3),
                         "start": round(t, 3), "stem_start": round(t + VOOR, 3), "stem_duur": c["duur"]})
        t += slot * factor + extra
    lijst = werk / "stukken.txt"
    lijst.write_text("".join(f"file '{p.as_posix()}'\n" for p in stukken))
    los = werk / "los.mkv"
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lijst, "-c", "copy", los)

    # 2. stemspoor op de tijdlijn
    n = int(t * SR) + SR
    spoor = np.zeros(n, np.float32)
    for c, s in zip(clips, tijdlijn):
        x, _ = stem.lees_wav(c["wav"])
        i0 = int(s["stem_start"] * SR)
        spoor[i0:i0 + len(x)] += x[: n - i0]
    stemwav = werk / "stem.wav"
    stem.schrijf_wav(stemwav, spoor[: int(t * SR)])

    # 3. woorden uit de echte stem -> ASS, één woord tegelijk
    gehoord = woordtijden(stemwav)
    # tekst uit het script, tijden uit whisper (whisper hoort bijvoorbeeld "bounce" voor "bounds", "10" voor "Ten")
    woorden = []
    for z, s in zip(f["zinnen"], tijdlijn):
        a0, a1 = s["stem_start"] - 0.05, s["stem_start"] + s["stem_duur"] + 0.05
        hier = [w for w in gehoord if a0 <= (w[0] + w[1]) / 2 <= a1]
        tok = z["tekst"].split()
        if len(hier) == len(tok):
            woorden += [(w[0], w[1], t_) for w, t_ in zip(hier, tok)]
        else:  # verdeel naar lengte over de gesproken tijd
            b0 = hier[0][0] if hier else s["stem_start"]
            b1 = hier[-1][1] if hier else s["stem_start"] + s["stem_duur"]
            tot = sum(len(t_) + 2 for t_ in tok)
            c = b0
            for t_ in tok:
                d = (b1 - b0) * (len(t_) + 2) / tot
                woorden.append((c, c + d, t_))
                c += d
            print(f"let op: {len(hier)} gehoord tegen {len(tok)} woorden in '{z['tekst']}', verdeeld naar lengte")
    (werk / "woorden.json").write_text(json.dumps(woorden, indent=1))
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "",
           "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
           "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
           "MarginR, MarginV, Encoding",
           "Style: H,Arial,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,3,0,5,40,40,0,1",
           "Style: W,Arial Black,150,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,11,0,5,40,40,0,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for k, (a, b, w) in enumerate(woorden):
        eind = woorden[k + 1][0] if k + 1 < len(woorden) and woorden[k + 1][0] - b < 0.35 else b + 0.15
        tekst = w.strip(" ,.?!").upper()
        ass.append(f"Dialogue: 0,{ass_tijd(a)},{ass_tijd(eind)},W,,0,0,0,,{{\\pos(540,1290)}}{tekst}")
    vakken = []
    for i, tekst in f.get("balk", {}).items():
        a, b = tijdlijn[i]["start"], (tijdlijn[i + 1]["start"] if i + 1 < len(tijdlijn) else t)
        ass.append(f"Dialogue: 1,{ass_tijd(a)},{ass_tijd(min(t, b + 0.2))},H,,0,0,0,,{{\\pos(540,308)}}{tekst}")
        vakken.append(f"drawbox=x=250:y=240:w=580:h=135:color=0x3e3e3e:t=fill:enable='between(t,{a:.3f},{b + 0.2:.3f})'")
    (werk / "woorden.ass").write_text("\n".join(ass) + "\n", encoding="utf-8")

    # 4. opschalen, ondertitels, mix (muziek zacht onder de stem), H.264/AAC 1080x1920
    uit = HIER / f["uit"]
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(los), "-i", str(stemwav), "-filter_complex",
         "[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:0.6:5:5:0.0," + "".join(v + "," for v in vakken) +
         "subtitles=woorden.ass[v];"
         f"[0:a]volume={MUZIEK}[m];[1:a]aresample=48000,volume=1.0[s];"
         "[m][s]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]",
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-profile:v", "high",
         "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(uit)],
        check=True, cwd=str(werk))
    (werk / "tijdlijn.json").write_text(json.dumps({"stem": info, "lengte": round(t, 3), "stukken": tijdlijn,
                                                     "woorden": woorden}, indent=1))
    print(json.dumps({"uit": str(uit), "lengte": round(t, 2), "stem": info.get("soort")}, indent=1))
    for s in tijdlijn:
        print(f"{s['start']:6.2f}  x{s['factor']:.2f}  {s['stem_duur']:.2f}s  {s['zin']}")


if __name__ == "__main__":
    main()
