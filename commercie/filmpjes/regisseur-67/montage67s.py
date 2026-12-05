#!/usr/bin/env python3
"""Regisseur 67 stemversie (#864, za 5 dec 2026): de avatar-Short op de stem van Max (ElevenLabs, hoofdchat).
Beeld volgt de stem: elk stuk uit de echte opname krijgt de lengte van zijn zin. Is een zin langer dan het stuk, dan
blijft het beeld staan op een rustig moment (hold_voor / hold_na: geen muisbeweging, niets verandert in Blender), met een
langzame zoom. Ondertitels liggen op de echte woordtijden van de mp3 (faster-whisper, zie plan67s.json).
Geluid: alleen de stem, geen muziek, geen gemaakte geluiden; loudnorm naar -14 LUFS.
    python3 montage67s.py <opnamemap> <stem.mp3> <uit.mp4> <eindbeeld.jpg> [plan.json]
r6: optioneel eigen plan en "ringen" per stuk (gele ring om een gewricht op filmtijd)."""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
from montage67 import FPS, H, W, lees, meng, pijl, rect, tekst_laag  # noqa: E402


def main():
    opn, stem, uit, eindbeeld = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
    plan_pad = Path(sys.argv[5]) if len(sys.argv) > 5 else Path(__file__).parent / "plan67s.json"
    plan = json.loads(plan_pad.read_text())
    film = json.loads((opn / "film.json").read_text())
    start = float((opn / "start.txt").read_text().strip())
    d = {k: v - start for k, v in film["delen"].items()}
    muis = {}
    for regel in (opn / "muis.txt").read_text().split("\n"):
        p = regel.split()
        if len(p) == 3:
            muis[int(round((float(p[0]) - start) * FPS))] = (int(p[1]), int(p[2]))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                            "-pix_fmt", "yuv420p", str(uit.with_suffix(".beeld.mp4"))], stdin=subprocess.PIPE)
    pl = pijl(float(plan.get("pijl_schaal", 2.0)))
    subs = [(s["van"], s["tot"], tekst_laag(s["regels"], s.get("g", 76), s.get("y", 230), tuple(s.get("geel", [])),
                                            W / 2, s.get("band", True))) for s in plan["ondertitels"]]
    tijdlijn = []
    f_uit = 0                      # beeldnummer in de film
    laatst = None
    for stuk in plan["stukken"]:
        van = d[stuk["van"]] + stuk.get("van_plus", 0.0)
        tot = d[stuk["tot"]] + stuk.get("tot_plus", 0.0)
        n = max(1, int(round((tot - van) * FPS)))
        i0 = int(round(van * FPS))
        hv, hn = int(round(stuk.get("hold_voor", 0) * FPS)), int(round(stuk.get("hold_na", 0) * FPS))
        ruw = list(lees(opn / "scherm-ruw.ts", van, n))
        # volgorde van bronbeelden: eerste beeld hv keer extra, dan alles, dan laatste beeld hn keer extra
        reeks = [0] * hv + list(range(n)) + [n - 1] * hn
        zoom = stuk["zoom"]
        f0 = f_uit
        for j, k_src in enumerate(reeks):
            t = j / FPS
            k = 0
            while k + 1 < len(zoom) and zoom[k + 1][0] <= t:
                k += 1
            if k + 1 < len(zoom):
                a, z = zoom[k], zoom[k + 1]
                r = meng(rect(*a[1:]), rect(*z[1:]), (t - a[0]) / max(1e-6, z[0] - a[0]))
            else:
                r = rect(*zoom[k][1:])
            im = Image.frombytes("RGB", (W, H), ruw[k_src])
            m = muis.get(i0 + k_src, laatst)
            if m is not None:
                laatst = m
            s = W / r[2]
            beeld = im.resize((W, H), Image.BICUBIC, box=(r[0], r[1], r[0] + r[2], r[1] + r[3]))
            if m is not None and t < stuk.get("muis_tot", 1e9):
                mx, my = (m[0] - r[0]) * s, (m[1] - r[1]) * s
                if -20 < mx < W and -20 < my < H:
                    beeld.paste(pl, (int(mx) - 2, int(my) - 2), pl)
            for mk in stuk.get("markering", []):      # rand om de knop op het moment van de echte klik (brontijd)
                tb = k_src / FPS
                if mk["van"] <= tb < mk["tot"] and j >= hv:
                    x0, y0, x1, y1 = mk["box"]
                    ImageDraw.Draw(beeld).rounded_rectangle(((x0 - r[0]) * s, (y0 - r[1]) * s, (x1 - r[0]) * s,
                                                             (y1 - r[1]) * s), radius=int(5 * s), outline=(255, 214, 64), width=8)
            for rg in stuk.get("ringen", []):         # r6 (Daan #912 M3): gele ring om het gewricht dat Max noemt (filmtijd)
                if rg["van"] <= t < rg["tot"] and "box" in rg:
                    x0, y0, x1, y1 = rg["box"]
                    ImageDraw.Draw(beeld).rounded_rectangle(((x0 - r[0]) * s, (y0 - r[1]) * s, (x1 - r[0]) * s,
                                                             (y1 - r[1]) * s), radius=int(6 * s), outline=(255, 214, 64), width=7)
                elif rg["van"] <= t < rg["tot"]:
                    cx, cy, rr = rg["c"]
                    x, y, q = (cx - r[0]) * s, (cy - r[1]) * s, rr * s
                    ImageDraw.Draw(beeld).ellipse((x - q, y - q, x + q, y + q), outline=(255, 214, 64), width=9)
            tf = f_uit / FPS
            for t0, t1, laag in subs:
                if t0 <= tf < t1:
                    beeld.paste(laag, (0, 0), laag)
            enc.stdin.write(beeld.tobytes())
            f_uit += 1
        tijdlijn.append({"stuk": stuk["naam"], "van_opname": round(van, 3), "bron_sec": round(n / FPS, 3),
                         "film_van": round(f0 / FPS, 3), "sec": round((f_uit - f0) / FPS, 3)})
    n_e = int(round(plan["eind_tot"] * FPS)) - f_uit
    eind = Image.open(eindbeeld).convert("RGB").resize((W, H), Image.LANCZOS)
    tijdlijn.append({"stuk": "eindbeeld", "film_van": round(f_uit / FPS, 3), "sec": round(n_e / FPS, 3)})
    for _ in range(n_e):
        b = eind.copy()
        tf = f_uit / FPS
        for t0, t1, laag in subs:
            if t0 <= tf < t1:
                b.paste(laag, (0, 0), laag)
        enc.stdin.write(b.tobytes())
        f_uit += 1
    totaal = f_uit / FPS
    enc.stdin.close()
    enc.wait()
    tmp = uit.with_suffix(".beeld.mp4")
    af = f"adelay={int(plan.get('stem_vertraging', 0) * 1000)}:all=1,apad,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-i", str(stem), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", af, "-t", f"{totaal:.3f}",
                    "-movflags", "+faststart", str(uit)], check=True)
    tmp.unlink()
    print(json.dumps({"duur": round(totaal, 2), "tijdlijn": tijdlijn}, indent=1))


if __name__ == "__main__":
    main()
