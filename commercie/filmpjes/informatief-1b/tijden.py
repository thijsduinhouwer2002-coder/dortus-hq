#!/usr/bin/env python3
"""Tijdlijn voor informatief-1b: zinnen en woorden met tijden.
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
            n = {"mm": "millimeters"}.get(norm(w), norm(w))
            j = tekens.find(n, k)
            if j < 0:
                raise SystemExit("woord niet gevonden: " + w)
            woorden.append({"w": w, "t": round(tijd[j], 3), "zin": i}); k = j + len(n)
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
