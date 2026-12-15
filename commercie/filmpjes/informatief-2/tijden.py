#!/usr/bin/env python3
"""Tijdlijn voor informatief-2 tot -5 (kopie van informatief-1b, woord dat whisper anders schrijft krijgt een geschatte tijd): zinnen en woorden met tijden.
python tijden.py script.json tijdlijn.json [stem.mp3]
Met mp3: woordtijden met faster-whisper uit de echte stem (ElevenLabs van de hoofdchat).
Zonder mp3: geschat (3,2 woorden per seconde), alleen om het beeld alvast op te nemen."""
import json, re, sys
script = json.load(open(sys.argv[1], encoding="utf8"))
toon = [z["tekst"].split() for z in script["zinnen"]]
woorden = []
if len(sys.argv) > 3:
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    import wave, numpy as np
    with wave.open(sys.argv[3], "rb") as wv:   # 16 kHz mono wav (ffmpeg); numpy omdat av niet past bij faster-whisper hier
        a = np.frombuffer(wv.readframes(wv.getnframes()), "<i2").astype(np.float32) / 32768.0
    segs, _ = m.transcribe(a, word_timestamps=True, language="en")
    gw = [(w.start, w.end, w.word) for s in segs for w in s.words]
    print(len(gw), "gesproken woorden;", " ".join(w[2].strip() for w in gw))
    # elk getoond woord zoeken in de aaneengeplakte tekst van whisper (letters en cijfers), met de tijd per teken
    norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
    tekens, tijd = "", []
    for st, en, w in gw:
        n = norm(w); tekens += n; tijd += [st] * len(n)
    k = 0
    for i, tw in enumerate(toon):
        for w in tw:
            j, n = -1, norm(w)
            for kand in {"mm": ["millimeters", "mm"], "ctrl": ["control"], "discs": ["disks", "discs"]}.get(norm(w), [norm(w)]):
                j = tekens.find(kand, k)
                if j >= 0:
                    n = kand; break
            if j < 0 or (woorden and tijd[j] - woorden[-1]["t"] > 3.0):
                print("woord niet gevonden, geschat:", w)
                vt = woorden[-1]["t"] + 0.3 if woorden else 0.0
                woorden.append({"w": w, "t": round(vt, 3), "zin": i}); continue
            woorden.append({"w": w, "t": round(max(tijd[j], woorden[-1]["t"] if woorden else 0), 3), "zin": i}); k = j + len(n)
    duur = gw[-1][1] + 0.6
else:
    t = 0.1
    for i, tw in enumerate(toon):
        for w in tw:
            woorden.append({"w": w, "t": round(t, 3), "zin": i})
            t += 0.31 + (0.12 if w.endswith((".", ",")) else 0)
    duur = t + 0.5
zinnen = []
for i in range(len(toon)):
    ws = [w for w in woorden if w["zin"] == i]
    zinnen.append({"van": ws[0]["t"], "tekst": script["zinnen"][i]["tekst"], "toetsen": script["zinnen"][i]["toetsen"]})
for i, z in enumerate(zinnen):
    z["tot"] = zinnen[i + 1]["van"] if i + 1 < len(zinnen) else round(duur, 3)
json.dump({"duur": round(duur, 3), "zinnen": zinnen, "woorden": woorden}, open(sys.argv[2], "w", encoding="utf8"), indent=1)
print("duur", round(duur, 2))
