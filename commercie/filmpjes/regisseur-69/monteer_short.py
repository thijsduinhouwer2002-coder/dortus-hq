#!/usr/bin/env python3
"""Regisseur 69 (#1021, ma 7 dec): kopie van regisseur-68/32, nu ook voor een staande bron (1080x1920, opname van
regisseur-67/neem_op.sh): bronmaat uit ffprobe, delen min start.txt als die er is.
Regisseur 32 Short (#909, za 5 dec 2026): staande Short (1080x1920, 30 bps) uit dezelfde echte opname als de lange
Click Cuts-video. Bron is liggend 1920x1080; elk stuk is een 9:16 uitsnede (alleen uitsnijden en schalen, niets
nagemaakt) van de echte schermopname, met de echte muispijl uit muis.txt. Beeld volgt de stem van Max
(cuts-short-elevenlabs.mp3): elk stuk heeft de lengte van zijn zin (plan_short.json, tijden van faster-whisper).
Stukken hangen aan de namen in film.json["delen"], dus het plan past op elke opname van cuts_lang.py.
Geluid: alleen de stem, geen muziek, geen gemaakte geluiden; loudnorm naar -14 LUFS.
    python3 monteer_short.py <opnamemap met opname-ruw.mp4 (of scherm-ruw.ts), film.json, muis.txt> <stem.mp3> <uit.mp4> [plan.json]
    python3 monteer_short.py --beeld <opnamemap> <uit.jpg> [plan.json]     eerste beeld alleen"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HIER = Path(__file__).parent
FONT = HIER.parent / "regisseur-31" / "fonts" / "Poppins-ExtraBold.ttf"    # OFL 1.1
W, H, FPS = 1080, 1920, 30
BW, BH = 1920, 1080


def bronmaat(pad):
    global BW, BH
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", str(pad)], capture_output=True, text=True).stdout.strip().split(",")
    BW, BH = int(r[0]), int(r[1])


def font(g):
    return ImageFont.truetype(str(FONT), g)


def tekst_laag(regels, g=84, y_mid=1500, geel=(), band=True):
    f = font(g)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lh = int(g * 1.2)
    y = y_mid - lh * len(regels) / 2
    if band:
        bw = max(d.textlength(r, font=f) for r in regels) + 2 * 44
        d.rounded_rectangle((W / 2 - bw / 2, y - 26, W / 2 + bw / 2, y + lh * len(regels) + 22), radius=28,
                            fill=(14, 14, 16, 235))
    for i, r in enumerate(regels):
        x = W / 2 - d.textlength(r, font=f) / 2
        kleur = (255, 214, 64) if i in geel else (255, 255, 255)
        d.text((x + 4, y + 5), r, font=f, fill=(0, 0, 0, 150))
        d.text((x, y), r, font=f, fill=kleur, stroke_width=6, stroke_fill=(12, 12, 12))
        y += lh
    return im


def pijl(s=1.0):
    pts = [(0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12), (12, 12)]
    k = 1.8 * s
    pts = [(2 + x * k, 2 + y * k) for x, y in pts]
    im = Image.new("RGBA", (int(26 * k) + 6, int(26 * k) + 6), (0, 0, 0, 0))
    ImageDraw.Draw(im).polygon(pts, fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=2)
    return im


def lees(pad, van, n):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{van:.4f}", "-i", str(pad), "-frames:v", str(n),
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    k = BW * BH * 3
    last = None
    for _ in range(n):
        b = p.stdout.read(k)
        if len(b) < k:
            b = last
        last = b
        yield b
    p.stdout.close()
    p.wait()


def rect(cx, cy, w):
    """Uitsnede 9:16 rond (cx, cy), w breed, binnen het liggende scherm."""
    w = min(w, BH * W / H, BW)
    h = w * H / W
    x = min(max(cx - w / 2, 0), BW - w)
    y = min(max(cy - h / 2, 0), BH - h)
    return (x, y, w, h)


def meng(a, b, t):
    t = max(0.0, min(1.0, t))
    t = t * t * (3 - 2 * t)
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(4))


def uitsnede(zoom, t):
    k = 0
    while k + 1 < len(zoom) and zoom[k + 1][0] <= t:
        k += 1
    if k + 1 < len(zoom):
        a, z = zoom[k], zoom[k + 1]
        return meng(rect(*a[1:]), rect(*z[1:]), (t - a[0]) / max(1e-6, z[0] - a[0]))
    return rect(*zoom[k][1:])


def bron(opn):
    for n in ("opname-ruw.mp4", "scherm-ruw.ts"):
        if (opn / n).exists():
            return opn / n
    raise SystemExit("geen opname-ruw.mp4 of scherm-ruw.ts in " + str(opn))


def muisspoor(opn):
    st = float((opn / "start.txt").read_text().strip()) if (opn / "start.txt").exists() else 0.0
    muis = {}
    for regel in (opn / "muis.txt").read_text().split("\n"):
        p = regel.split()
        if len(p) == 3:
            muis[int(round((float(p[0]) - st) * FPS))] = (int(p[1]), int(p[2]))
    return muis


def main():
    beeld_alleen = sys.argv[1] == "--beeld"
    a = sys.argv[2:] if beeld_alleen else sys.argv[1:]
    opn = Path(a[0])
    if beeld_alleen:
        uit, plan_pad = Path(a[1]), Path(a[2]) if len(a) > 2 else HIER / "plan_short.json"
    else:
        stem, uit = Path(a[1]), Path(a[2])
        plan_pad = Path(a[3]) if len(a) > 3 else HIER / "plan_short.json"
    plan = json.loads(plan_pad.read_text())
    film = json.loads((opn / "film.json").read_text())
    d = dict(film["delen"])
    if (opn / "start.txt").exists():
        st = float((opn / "start.txt").read_text().strip())
        d = {k: v - st for k, v in d.items()}
    muis = muisspoor(opn)
    src = bron(opn)
    bronmaat(src)
    pl = pijl(float(plan.get("pijl_schaal", 2.0)))
    subs = [(s["van"], s["tot"], tekst_laag(s["regels"], s.get("g", 84), s.get("y", 1500), tuple(s.get("geel", [])),
                                            s.get("band", True))) for s in plan["ondertitels"]]
    enc = None
    if not beeld_alleen:
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                                "-pix_fmt", "yuv420p", str(uit.with_suffix(".beeld.mp4"))], stdin=subprocess.PIPE)
    tijdlijn, f_uit, laatst = [], 0, None
    for stuk in plan["stukken"]:
        f_eind = int(round(stuk["film_tot"] * FPS))
        n_film = f_eind - f_uit
        if "beeld" in stuk:          # stilstaand eerste beeld (gekeurd en door de blinde test), pad vanaf de repo
            st = Image.open(Path(stuk["beeld"]) if Path(stuk["beeld"]).is_absolute() else HIER.parents[2] / stuk["beeld"]).convert("RGB").resize((W, H), Image.LANCZOS)
            if beeld_alleen:
                st.save(uit, quality=92)
                print("eerste beeld:", uit)
                return
            z0, z1 = stuk.get("kenburns", [1.0, 1.0])
            for j in range(n_film):   # langzame zoom op een stilstaand beeld (alleen schalen, niets nagemaakt)
                z = z0 + (z1 - z0) * j / max(1, n_film - 1)
                bw, bh = W / z, H / z
                beeld = st.resize((W, H), Image.BICUBIC, box=((W - bw) / 2, (H - bh) / 2, (W + bw) / 2, (H + bh) / 2))
                tf = (f_uit + j) / FPS
                for t0, t1, laag in subs:
                    if t0 <= tf < t1:
                        beeld.paste(laag, (0, 0), laag)
                enc.stdin.write(beeld.tobytes())
            tijdlijn.append({"stuk": stuk["naam"], "film_van": round(f_uit / FPS, 3), "sec": round(n_film / FPS, 3)})
            f_uit = f_eind
            continue
        van = d[stuk["van"]] + stuk.get("van_plus", 0.0)
        n_src = int(round(stuk.get("bron_sec", n_film / FPS) * FPS))
        n_src = max(1, min(n_src, n_film))
        hv = int(round(stuk.get("hold_voor", 0) * FPS))
        hv = min(hv, n_film - n_src)
        reeks = [0] * hv + list(range(n_src))
        reeks += [n_src - 1] * (n_film - len(reeks))        # rustig laatste beeld vasthouden tot de zin klaar is
        if beeld_alleen:
            reeks, n_src = reeks[:1], 1
        ruw = list(lees(src, van, n_src))
        i0 = int(round(van * FPS))
        f0 = f_uit
        for j, k_src in enumerate(reeks):
            t = j / FPS
            r = uitsnede(stuk["zoom"], t)
            im = Image.frombytes("RGB", (BW, BH), ruw[k_src])
            s = W / r[2]
            beeld = im.resize((W, H), Image.BICUBIC, box=(r[0], r[1], r[0] + r[2], r[1] + r[3]))
            m = muis.get(i0 + k_src, laatst)
            if m is not None:
                laatst = m
                mx, my = (m[0] - r[0]) * s, (m[1] - r[1]) * s
                if stuk.get("muis", True) and -20 < mx < W and -20 < my < H:
                    beeld.paste(pl, (int(mx) - 2, int(my) - 2), pl)
            tf = f_uit / FPS
            for t0, t1, laag in subs:
                if t0 <= tf < t1:
                    beeld.paste(laag, (0, 0), laag)
            if beeld_alleen:
                beeld.save(uit, quality=92)
                print("eerste beeld:", uit)
                return
            enc.stdin.write(beeld.tobytes())
            f_uit += 1
        tijdlijn.append({"stuk": stuk["naam"], "opname_van": round(van, 3), "bron_sec": round(n_src / FPS, 3),
                         "film_van": round(f0 / FPS, 3), "sec": round((f_uit - f0) / FPS, 3)})
    totaal = f_uit / FPS
    enc.stdin.close()
    enc.wait()
    tmp = uit.with_suffix(".beeld.mp4")
    af = "apad,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-i", str(stem), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", af, "-t", f"{totaal:.3f}",
                    "-movflags", "+faststart", str(uit)], check=True)
    tmp.unlink()
    print(json.dumps({"duur": round(totaal, 2), "tijdlijn": tijdlijn}, indent=1))


if __name__ == "__main__":
    main()
