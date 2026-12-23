"""Zet de hoofdletters van het lettertype Nunito Black (OFL, zie OFL.txt) om naar glyphs.ts.

Alleen nodig als er tekens bij moeten:
  npm pack @fontsource/nunito, uitpakken, dan
  python3 make.py <map met de woff2-bestanden> glyphs.ts
"""
import json
import sys
import unicodedata
from pathlib import Path

from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

TOLERANCE = 2  # duizendsten van de letterhoogte ongeveer
SETS = ("latin", "latin-ext", "vietnamese", "cyrillic", "cyrillic-ext")
EXTRA = "0123456789&!?.,'-+#@*/=$€£%:"


def wanted(char):
    if char in EXTRA:
        return True
    # Alleen gewone hoofdletters: geen kleine kapitalen of losse accenten.
    return unicodedata.category(char) == "Lu"


def curve(points, steps):
    """Punten op een Béziercurve, zonder het beginpunt."""
    out = []
    for i in range(1, steps + 1):
        t = i / steps
        level = points
        while len(level) > 1:
            level = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(level, level[1:])]
        out.append(level[0])
    return out


def steps_for(points):
    bend = max(
        abs(a[0] - 2 * b[0] + c[0]) + abs(a[1] - 2 * b[1] + c[1]) for a, b, c in zip(points, points[1:], points[2:])
    )
    return max(1, min(12, round((bend / (4 * TOLERANCE)) ** 0.5 + 0.5)))


def outline(font, name):
    glyphs = font.getGlyphSet()
    pen = DecomposingRecordingPen(glyphs)
    glyphs[name].draw(pen)
    contours, current = [], []
    for kind, args in pen.value:
        if kind == "moveTo":
            current = [args[0]]
        elif kind == "lineTo":
            current.append(args[0])
        elif kind == "curveTo":
            points = [current[-1], *args]
            current += curve(points, steps_for(points))
        elif kind == "qCurveTo":
            *controls, end = args
            for i, control in enumerate(controls):
                last = i == len(controls) - 1
                to = end if last else ((control[0] + controls[i + 1][0]) / 2, (control[1] + controls[i + 1][1]) / 2)
                points = [current[-1], control, to]
                current += curve(points, steps_for(points))
        elif kind in ("closePath", "endPath"):
            flat = []
            for x, y in current:
                point = [round(x), round(y)]
                if not flat or flat[-1] != point:
                    flat.append(point)
            if flat[0] == flat[-1]:
                flat.pop()
            if len(flat) > 2:
                contours.append([value for point in flat for value in point])
    return contours


def main(source, target):
    found, cap = {}, None
    for subset in SETS:
        path = Path(source) / f"nunito-{subset}-900-normal.woff2"
        if not path.exists():
            continue
        font = TTFont(path)
        scale = font["head"].unitsPerEm
        cap = cap or font["OS/2"].sCapHeight
        assert scale == 1000, scale
        for code, name in sorted(font.getBestCmap().items()):
            char = chr(code)
            if char not in found and wanted(char):
                contours = outline(font, name)
                if contours:
                    found[char] = contours
    lines = [
        "// Gemaakt met make.py uit Nunito Black, lettertype onder de SIL Open Font License (OFL.txt).",
        "/** Hoogte van een gewone hoofdletter, in dezelfde maat als de punten hieronder. */",
        f"export const CAP_HEIGHT = {cap};",
        "/** Per teken de lijnen als x, y, x, y. Buitenlijnen en gaten draaien tegengesteld. */",
        "export const GLYPHS: Record<string, number[][]> = {",
        *(f"  {json.dumps(char, ensure_ascii=False)}: {json.dumps(c, separators=(',', ':'))}," for char, c in sorted(found.items())),
        "};",
        "",
    ]
    Path(target).write_text("\n".join(lines), encoding="utf-8")
    print(len(found), "tekens:", "".join(sorted(found)))


main(*sys.argv[1:3])
