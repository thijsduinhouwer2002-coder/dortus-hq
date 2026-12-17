#!/usr/bin/env python3
"""Shorts-sjabloon Click Joints Pro (17 dec 2026). Per Short wissel je alleen het figuur en de zinnen.

python maak_short.py <figuur.json> [proef]
figuur.json: {"naam", "stl": map met de Pro-delen, "werk": map buiten git, "uit": pad.mp4,
  "hook": grote tekst bovenin (probleem plus personage), "zinnen": {"hook", "stap", "los", "eind"} (gesproken en
  als ondertitel), "label": kaartje tijdens de stap (naam van de knop van Pro), "eind_groot": uitkomst onder de titel}
Vaste formule:
  hook  0 s tot einde zin 1 (min 2,0 s): delen schieten in elkaar, draaischijf zwaait; grote hooktekst boven.
  stap  zin 2 (min 3,2 s): witte knoppen op elk gewricht dat Pro zette; kaartje "Figure from rig" boven.
  los   zin 3 (min 3,0 s): delen schuiven uit elkaar langs hun gewricht.
  eind  zin 4 plus 1,6 s: uit elkaar, schijf draait door; uitkomst groot boven ("6 PARTS · 24 CM").
Ondertitel altijd onderin (y 1680), hooktekst en uitkomst altijd bovenin (y 120-400): nooit over het figuur.
Tekst in beeld is precies de gesproken zin, per zin (geen woordtijden die kunnen verschuiven).
Stem: Kokoro-82M (besluit 8 dec), stem am_michael, of ElevenLabs als ELEVENLABS_API_KEY gezet is."""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np

HIER = Path(__file__).resolve().parent
HQ = HIER.parents[2]
sys.path.insert(0, str(HQ / "commercie" / "filmpjes" / "stem"))
import stem  # noqa: E402

os.environ.setdefault("KOKORO_MODEL", "C:/Users/thijs/tools/kokoro/kokoro-v1.0.onnx")
os.environ.setdefault("KOKORO_VOICES", "C:/Users/thijs/tools/kokoro/voices-v1.0.bin")
os.environ.setdefault("KOKORO_STEM", "am_michael")
os.environ.setdefault("KOKORO_SNELHEID", "1.05")
BLENDER = "C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe"
SLOT = HQ / "commercie" / "filmpjes" / "week-1218" / "c-bron" / "slot.sh"
SR = 24000
MIN = {"hook": 2.0, "stap": 3.2, "los": 3.0, "eind": 0.0}
VOOR, NA = 0.08, 0.30


def t_ass(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


LINK = "https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source={bron}&utm_medium=short&utm_campaign=sjabloon1217"
UITLEG = ("Shown in Blender with Click Joints Pro, an add-on that turns a rigged character into a poseable figure "
          "with ball joints and hinges, exported as STL parts.")


def teksten(cfg):
    """yt.txt en tiktok.txt naast de mp4, vaste opbouw zoals C7/yt.txt; eigen utm_source per kanaal."""
    z = cfg["zinnen"]
    kern = f"{z['hook']} {z['stap']} {z['los']} {z['eind']}"
    voet = ["Digital files only; we did not print this ourselves.", "Voice: AI text to speech", cfg["bron"]]
    yt = [cfg["titel"], "", kern, "", UITLEG, "Get it: " + LINK.format(bron=f"yt-short-{cfg['utm']}"), "", *voet, "",
          cfg["tags"]]
    tt = [z["hook"], "", kern, "", "Add-on: " + LINK.format(bron=f"tiktok-short-{cfg['utm']}"), *voet, "",
          cfg["tags"] + " #bjd"]
    d = Path(cfg["uit"]).parent; d.mkdir(parents=True, exist_ok=True)
    for naam, r in (("yt.txt", yt), ("tiktok.txt", tt)):
        t = "\n".join(r) + "\n"
        assert "<" not in t and ">" not in t, f"< of > in {naam}"
        (d / naam).write_text(t, encoding="utf-8")


def main():
    cfg = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    proef = len(sys.argv) > 2 and sys.argv[2] == "proef"
    if sys.argv[-1] == "teksten":
        return teksten(cfg)
    werk = Path(cfg["werk"]); werk.mkdir(parents=True, exist_ok=True)
    delen = ["hook", "stap", "los", "eind"]
    zinnen = [{"tekst": cfg["zinnen"][k]} for k in delen]
    clips, info = stem.maak_zinnen(zinnen, werk / "zinnen")
    tijd, t = {}, 0.0
    for k, c in zip(delen, clips):
        lang = max(MIN[k], VOOR + c["duur"] + NA)
        if k == "eind":
            lang = VOOR + c["duur"] + 1.6
        tijd[k] = [round(t, 3), round(t + lang, 3)]
        t += lang
    totaal = t
    (werk / "tijden.json").write_text(json.dumps(tijd, indent=1))
    print("tijden", tijd, "totaal", round(totaal, 2))
    if not 13.0 <= totaal <= 20.0:
        print(f"LET OP: duur {totaal:.2f} s buiten 13-20 s")
    beeld = werk / ("proef" if proef else "beeld")
    if not (beeld / "info.json").exists() or os.environ.get("OPNIEUW") == "1":
        os.environ["KLEUREN"] = json.dumps(cfg.get("kleuren", {}))
        os.environ["METAAL"] = str(cfg.get("metaal", 0))
        subprocess.run(["bash", str(SLOT), "2400", BLENDER, "-b", "--factory-startup", "--python",
                        str(HIER / "render_short.py"), "--", cfg["stl"], str(beeld), str(werk / "tijden.json")]
                       + (["proef"] if proef else []), check=True)
    if proef:
        return
    # stemspoor
    spoor = np.zeros(int(totaal * SR) + SR, np.float32)
    for k, c in zip(delen, clips):
        x, _ = stem.lees_wav(c["wav"])
        i0 = int((tijd[k][0] + VOOR) * SR)
        spoor[i0:i0 + len(x)] += x
    stemwav = werk / "stem.wav"
    stem.schrijf_wav(stemwav, spoor[: int(totaal * SR)])
    # tekst: vaste plekken
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 0", "",
           "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
           "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
           "MarginR, MarginV, Encoding",
           # hook en uitkomst: zwart op een papieren kaart (zoals het kaartje van Cleave), bovenin
           "Style: K,Arial Black,84,&H00222222,&H00222222,&H00F2F6FA,&H00F2F6FA,1,0,0,0,100,100,0,0,3,22,0,8,70,70,120,1",
           "Style: L,Arial Black,60,&H00222222,&H00222222,&H00F2F6FA,&H00F2F6FA,1,0,0,0,100,100,0,0,3,16,0,8,70,70,150,1",
           # ondertitel: wit met zwarte rand, onderin, hooguit twee regels
           "Style: S,Arial Black,62,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,7,2,2,80,80,150,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    ass.append(f"Dialogue: 1,{t_ass(0)},{t_ass(tijd['hook'][1])},K,,0,0,0,,{cfg['hook']}")
    ass.append(f"Dialogue: 1,{t_ass(tijd['stap'][0])},{t_ass(tijd['los'][0])},L,,0,0,0,,{cfg['label']}")
    ass.append(f"Dialogue: 1,{t_ass(tijd['eind'][0])},{t_ass(totaal)},K,,0,0,0,,{cfg['eind_groot']}")
    for k, c in zip(delen, clips):
        a = tijd[k][0] if k != "hook" else 0.0
        b = min(tijd[k][1], tijd[k][0] + VOOR + c["duur"] + 0.6) if k != "eind" else totaal
        ass.append(f"Dialogue: 0,{t_ass(a)},{t_ass(b)},S,,0,0,0,,{cfg['zinnen'][k]}")
    (werk / "tekst.ass").write_text("\n".join(ass) + "\n", encoding="utf-8")
    uit = Path(cfg["uit"]); uit.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-start_number", "1", "-i", str(beeld / "b%04d.png"),
                    "-i", str(stemwav), "-filter_complex",
                    "[0:v]subtitles=tekst.ass,format=yuv420p[v];[1:a]aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-profile:v", "high",
                    "-r", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", str(uit.resolve())],
                   check=True, cwd=str(werk))
    bi = json.loads((beeld / "info.json").read_text())
    (werk / "tijdlijn.json").write_text(json.dumps({"stem": info, "tijden": tijd, "totaal": round(totaal, 3),
                                                     "zinnen": cfg["zinnen"], "render": bi}, indent=1))
    teksten(cfg)
    print(json.dumps({"uit": str(uit), "duur": round(totaal, 2), "render": bi}))


if __name__ == "__main__":
    main()
