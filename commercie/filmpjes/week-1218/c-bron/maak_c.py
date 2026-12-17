#!/usr/bin/env python3
"""Shorts reeks C (week 18 dec 2026): montage met Kokoro-stem, hook in beeld vanaf beeld 1, woorden op de stem.

python maak_c.py <plan.json> <werkmap> <uit.mp4>
plan: {"hook": "TEKST", "zinnen": [{"tekst", "uitspraak"?, "groot"?, "beeld": {"bron", "van", "tot", "crop"? [x,y,w,h],
       "snel"?: factor}}]}
Per zin één stuk beeld, zo lang als de zin (plus lucht). Is het bronstuk korter, dan trager (hooguit 1,6x) en daarna
het laatste beeld vasthouden; is het langer, dan wordt het afgeknipt. Geen muziek: alleen de stem (formule regel 2).
Woordtijden: faster-whisper tiny.en op elke losse zin; past het aantal woorden niet, dan naar lengte verdeeld."""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np

HQ = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(HQ / "commercie" / "filmpjes" / "stem"))
import stem  # noqa: E402

SR = 24000
VOOR, NA, TRAAG = 0.06, 0.16, 1.6
os.environ.setdefault("KOKORO_MODEL", "C:/Users/thijs/tools/kokoro/kokoro-v1.0.onnx")
os.environ.setdefault("KOKORO_VOICES", "C:/Users/thijs/tools/kokoro/voices-v1.0.bin")
os.environ.setdefault("KOKORO_STEM", "am_michael")
os.environ.setdefault("KOKORO_SNELHEID", "1.0")


def run(*a):
    subprocess.run([str(x) for x in a], check=True)


def duur_van(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def ass_tijd(t):
    t = max(0.0, t)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def woorden_van(wavs):
    try:
        from faster_whisper import WhisperModel
        m = WhisperModel("tiny.en", device="cpu", compute_type="int8")
    except Exception as e:  # noqa: BLE001
        print("whisper niet beschikbaar:", e)
        return [None] * len(wavs)
    uit = []
    for w in wavs:
        x, sr = stem.lees_wav(w)
        x16 = np.interp(np.arange(int(len(x) * 16000 / sr)) * sr / 16000, np.arange(len(x)), x).astype(np.float32)
        segs, _ = m.transcribe(x16, word_timestamps=True, language="en")
        uit.append([(a.start, a.end) for s in segs for a in s.words])
    return uit


def main():
    plan = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    werk = Path(sys.argv[2]); werk.mkdir(parents=True, exist_ok=True)
    uit = Path(sys.argv[3])
    zinnen = plan["zinnen"]
    clips, info = stem.maak_zinnen(zinnen, werk / "zinnen")
    gehoord = woorden_van([c["wav"] for c in clips])

    stukken, tijdlijn, t = [], [], 0.0
    for i, (z, c) in enumerate(zip(zinnen, clips)):
        b = z["beeld"]
        nodig = VOOR + c["duur"] + NA
        lang = (b["tot"] - b["van"]) / b.get("snel", 1.0)
        factor = min(max(1.0, nodig / lang), TRAAG)
        vast = max(0.0, nodig - lang * factor)
        snel = b.get("snel", 1.0)
        vf = []
        if b.get("crop"):
            x, y, w, h = b["crop"]
            vf.append(f"crop={w}:{h}:{x}:{y}")
        if b.get("pad"):  # breed stuk: op breedte schalen, boven en onder viewport-grijs
            vf += ["scale=1080:-2:flags=lanczos", "pad=1080:1920:0:(oh-ih)/2:color=0x3d3d3d"]
        vf += ["scale=1080:1920:flags=lanczos", "setsar=1", f"setpts=(PTS-STARTPTS)*{factor / snel:.4f}", "fps=30",
               f"tpad=stop_mode=clone:stop_duration={vast + 0.1:.3f}", f"trim=duration={nodig:.3f}"]
        if b.get("zoom"):  # langzaam inzoomen (naar het midden of naar zoom_xy), zodat een stil stuk toch beweegt
            zx, zy = b.get("zoom_xy", (540, 960))
            nf = int(nodig * 30) + 1
            vf += [f"scale=2160:3840", f"zoompan=z='1+{b['zoom']}*on/{nf}':d=1:x='{2 * zx}-iw/zoom/2':y='{2 * zy}-ih/zoom/2':s=1080x1920:fps=30"]
        v = werk / f"stuk-{i:02d}.mp4"
        run("ffmpeg", "-v", "error", "-y", "-ss", f"{b['van']:.3f}", "-to", f"{b['tot']:.3f}", "-i", HQ / b["bron"]
            if not os.path.isabs(b["bron"]) else b["bron"], "-an", "-vf", ",".join(vf), "-c:v", "libx264", "-crf", "14",
            "-preset", "fast", "-pix_fmt", "yuv420p", v)
        stukken.append(v)
        tijdlijn.append({"zin": z["tekst"], "bron": b["bron"], "van": b["van"], "tot": b["tot"], "factor": round(factor, 3),
                         "vast": round(vast, 3), "start": round(t, 3), "stem_start": round(t + VOOR, 3),
                         "stem_duur": c["duur"]})
        t += nodig
    lijst = werk / "stukken.txt"
    lijst.write_text("".join(f"file '{p.as_posix()}'\n" for p in stukken))
    los = werk / "los.mp4"
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lijst, "-c", "copy", los)

    spoor = np.zeros(int(t * SR) + SR, np.float32)
    for c, s in zip(clips, tijdlijn):
        x, _ = stem.lees_wav(c["wav"])
        i0 = int(s["stem_start"] * SR)
        spoor[i0:i0 + len(x)] += x
    stemwav = werk / "stem.wav"
    stem.schrijf_wav(stemwav, spoor[: int(t * SR)])

    woorden = []
    for z, s, h in zip(zinnen, tijdlijn, gehoord):
        tok = z["tekst"].split()
        if h and len(h) == len(tok):
            woorden += [(s["stem_start"] + a, s["stem_start"] + e, w) for (a, e), w in zip(h, tok)]
        else:
            b0, b1 = s["stem_start"], s["stem_start"] + s["stem_duur"]
            if h:
                b0, b1 = s["stem_start"] + h[0][0], s["stem_start"] + h[-1][1]
            tot = sum(len(w) + 2 for w in tok); cur = b0
            for w in tok:
                d = (b1 - b0) * (len(w) + 2) / tot
                woorden.append((cur, cur + d, w)); cur += d
            print(f"let op: woorden naar lengte verdeeld in '{z['tekst']}'")
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 0", "",
           "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
           "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
           "MarginR, MarginV, Encoding",
           "Style: W,Arial Black,140,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,11,0,5,30,30,0,1",
           "Style: K,Arial Black,124,&H0000D7FF,&H0000D7FF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,10,0,8,50,50,0,1",
           "Style: G,Arial Black,170,&H0000D7FF,&H0000D7FF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,12,0,5,30,30,0,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    eind_hook = tijdlijn[1]["start"] if len(tijdlijn) > 1 else t
    ass.append(f"Dialogue: 2,{ass_tijd(0)},{ass_tijd(eind_hook)},K,,0,0,0,,{{\\pos(540,230)}}{plan['hook']}")
    def woord_y(t_):
        for z, s in zip(zinnen, tijdlijn):
            if s["start"] <= t_ < s["start"] + VOOR + s["stem_duur"] + NA:
                return z.get("woord_y", 1420)
        return 1420
    for k, (a, b, w) in enumerate(woorden):
        eind = woorden[k + 1][0] if k + 1 < len(woorden) and woorden[k + 1][0] - b < 0.35 else b + 0.15
        for z_, s_ in zip(zinnen, tijdlijn):  # een woord loopt nooit door in het beeld van de volgende zin
            if s_["start"] <= a < s_["start"] + VOOR + s_["stem_duur"] + NA:
                eind = min(eind, s_["start"] + VOOR + s_["stem_duur"] + NA - 0.02)
        if k == 0:
            a = 0.0  # vanaf beeld 1 tekst in beeld
        if eind - a < 0.02:  # libass: een woord van 0 s laat daarna alle andere regels weg (ook de kop)
            continue
        ass.append(f"Dialogue: 0,{ass_tijd(a)},{ass_tijd(eind)},W,,0,0,0,,{{\\pos(540,{woord_y(a)})}}{w.strip(' ,.?!').upper()}")
    for z, s in zip(zinnen, tijdlijn):
        if z.get("groot"):
            a, b = s["start"], s["start"] + s["stem_duur"] + VOOR + NA
            ass.append(f"Dialogue: 1,{ass_tijd(a)},{ass_tijd(b)},G,,0,0,0,,{{\\pos(540,{z.get('groot_y', 560)})}}{z['groot']}")
    (werk / "woorden.ass").write_text("\n".join(ass) + "\n", encoding="utf-8")
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(los), "-i", str(stemwav), "-filter_complex",
         "[0:v]unsharp=5:5:0.5:5:5:0.0,subtitles=woorden.ass[v];[1:a]aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]",
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-profile:v", "high",
         "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest",
         str(uit.resolve())], check=True, cwd=str(werk))
    (werk / "tijdlijn.json").write_text(json.dumps({"stem": info, "lengte": round(t, 3), "stukken": tijdlijn,
                                                     "woorden": woorden}, indent=1))
    print(json.dumps({"uit": str(uit), "lengte": round(t, 2), "stem": info.get("stemnaam")}))
    for s in tijdlijn:
        print(f"{s['start']:6.2f} x{s['factor']:.2f} vast {s['vast']:.2f}  {s['zin']}")


if __name__ == "__main__":
    main()
