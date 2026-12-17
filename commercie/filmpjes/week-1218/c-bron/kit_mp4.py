"""Doorzichtige Workbench-beelden (render_kit.py) op de huisstijl-gradiënt, als mp4 (30 bps, 1080x1920).
python kit_mp4.py <beeldmap> <uit.mp4>"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

src, uit = Path(sys.argv[1]), Path(sys.argv[2])
grad = src.parent / "gradient.png"
if not grad.exists():
    t = np.linspace(0, 1, 1920)[:, None]
    g = np.array([0.16, 0.10, 0.30]) * 255 * (1 - t) + np.array([0.03, 0.05, 0.10]) * 255 * t  # paars boven, donkerblauw onder
    Image.fromarray(np.repeat(g[:, None, :], 1080, 1).astype("uint8")).save(grad)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", str(grad), "-framerate", "30",
                "-i", str(src / "b%04d.png"), "-filter_complex", "[0][1]overlay=shortest=1,format=yuv420p",
                "-c:v", "libx264", "-crf", "14", "-preset", "fast", str(uit)], check=True)
print(uit)
