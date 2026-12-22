"""Japanse stem voor Schaal JA. Kokoro v1.0 (Apache 2.0, al op de HP in C:/Users/thijs/tools/kokoro), stem jf_alpha. Kosten: nul.
Klanken via misaki[ja] (pip install misaki fugashi unidic-lite jaconv mojimoji pyopenjtalk-plus, in een losse venv).

    python stem.py <uit.wav> [stem]
"""
import os
import sys

os.environ["OMP_NUM_THREADS"] = "2"
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro
from misaki import ja

K = "C:/Users/thijs/tools/kokoro/"
SR, DUUR = 24000, 17.0667
# (begin in s, hooguit tot, zin zoals uitgesproken)
ZINNEN = [
    (0.15, 3.5, "半分に縮めてプリントすると、関節のすき間は？"),
    (3.75, 6.95, "肩関節のすき間は、れい点にミリ。"),
    (7.15, 10.1, "半分にすると、れい点いちミリになります。"),
    (10.35, 12.95, "大きさを決めてから、関節を入れます。"),
    (13.15, 16.8, "ブレンダーのアドオン、クリックジョイントプロ。"),
]
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    uit, stem = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "jf_alpha")
    g, k = ja.JAG2P(), Kokoro(K + "kokoro-v1.0.onnx", K + "voices-v1.0.bin")
    spoor = np.zeros(int(DUUR * SR), np.float32)
    for a, b, z in ZINNEN:
        ph = g(z)
        ph = ph[0] if isinstance(ph, tuple) else ph
        for snel in (1.0, 1.08, 1.16, 1.24):
            x, sr = k.create(ph, voice=stem, speed=snel, is_phonemes=True)
            on = np.flatnonzero(np.abs(x) > 0.01)
            x = x[max(0, on[0] - 480):on[-1] + 1200]
            if len(x) / SR <= b - a:
                break
        i = int(a * SR)
        x = x[:len(spoor) - i]
        spoor[i:i + len(x)] += x
        print(f"{a:5.2f} tot {a + len(x) / SR:5.2f} (max {b}) x{snel} {z} | {ph}")
    sf.write(uit, spoor * (0.7 / np.abs(spoor).max()), SR)
