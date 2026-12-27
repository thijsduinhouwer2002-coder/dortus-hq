"""Plakt losse gesproken cijfers aan elkaar tot iemand die op een adem telt. Gebruik: maak_telproef.py <opnames> <uit>"""
import array, os, sys, wave

bron, uit = sys.argv[1:3]
for wie, aantal in (("jackson", 9), ("nicolas", 14), ("george", 6)):
    geluid = array.array("h", [0] * 16000)
    begin = len(geluid)
    for i in range(aantal):
        with wave.open(os.path.join(bron, f"{i % 9 + 1}_{wie}_{i % 20}.wav")) as w:
            d = array.array("h", w.readframes(w.getnframes()))
        top = max(map(abs, d))
        geluid.extend(int(x * 9000 / top) for x in d)
        einde = len(geluid)
        geluid.extend([0] * 640)
    geluid.extend([0] * 24000)
    with wave.open(os.path.join(uit, f"{wie}-{(einde - begin) / 8000:.1f}s.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000); w.writeframes(geluid.tobytes())
