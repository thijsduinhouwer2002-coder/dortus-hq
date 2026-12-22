"""Keurt een herkleurde PNG (of een map met PNG's en een FBX) tegen het origineel. Leest alleen de bestanden, niets van de bouwer.
  python -I keur_png.py VOOR.png NA.png --kleur "#F082B4" [--masker MASKER.png] [--json UIT.json]
  python -I keur_png.py VOORMAP NAMAP --gekozen trui.png --kleur "#F082B4" [--masker MASKER.png]
Masker: wit = gekozen gebied, zelfde maat als de PNG. Zonder masker is het hele zichtbare beeld gekozen.
Uitgang 0 = goed, 1 = afgekeurd, 2 = niet te lezen."""
import argparse, json, math, os, struct, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from keur_vrm import FOUT, GOED, WAARSCHUWING, eis, keur_schaduw, vaag  # noqa: E402
SOORT = {0: "grijs", 2: "RGB", 3: "palet", 4: "grijs met alfa", 6: "RGBA"}
# Grenzen: GOK, geijkt op toets_png.py (zie LEESMIJ).
KLEUR_MAX, TINT_MAX, LICHT_MAX, RAND_MAX = 15.0, 12.0, 15.0, 0.05


def blokken(pad):
    """Kopgegevens rechtstreeks uit het bestand, want PIL zet 16 bit stil om naar 8."""
    d = open(pad, "rb").read()
    if d[:8] != b"\x89PNG\r\n\x1a\n": raise ValueError("geen PNG")
    pos, uit = 8, {}
    while pos + 12 <= len(d):
        n, = struct.unpack_from(">I", d, pos); t = d[pos + 4:pos + 8].decode("latin1")
        if t != "IDAT": uit[t] = d[pos + 8:pos + 8 + n]
        pos += 12 + n
    if "IEND" not in uit: raise ValueError("afgekapt, geen einde")
    w, h, diep, soort = struct.unpack(">IIBB", uit["IHDR"][:10]); return dict(maat=(w, h), diep=diep, soort=soort, blok=uit)


def lab(rgb):
    c = np.asarray(rgb, np.float64) / 255; c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    x = c @ np.array([[.4124, .3576, .1805], [.2126, .7152, .0722], [.0193, .1192, .9505]]).T / np.array([.95047, 1, 1.08883])
    f = np.where(x > .008856, np.cbrt(x), 7.787 * x + 16 / 116); return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def groei(m, r):
    """Masker r pixels groter (vierkant), met opgetelde sommen: MaxFilter van PIL was hier tien keer trager."""
    c = np.pad(np.cumsum(np.cumsum(np.pad(m, r).astype(np.int32), 0), 1), ((1, 0), (1, 0))); k = 2 * r + 1
    return c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k] > 0
def krimp(m, r): return ~groei(~m, r)


def keur_kop(a, b, naam):
    p, q = blokken(a), blokken(b)
    eis(p["maat"] == q["maat"], f"{naam}: afmeting gelijk", f"{p['maat']} werd {q['maat']}")
    eis(p["diep"] == q["diep"] or (p["soort"] == 3 and q["diep"] == 8), f"{naam}: kleurdiepte gelijk", f"{p['diep']} bit werd {q['diep']} bit")
    alfa = lambda x: x["soort"] in (4, 6) or "tRNS" in x["blok"]
    eis(alfa(q) or not alfa(p), f"{naam}: heeft nog een alfakanaal", f"{SOORT[p['soort']]} werd {SOORT[q['soort']]}")
    if p["soort"] != q["soort"]: WAARSCHUWING.append(f"{naam}: {SOORT[p['soort']]} werd {SOORT[q['soort']]}; pixels zijn apart vergeleken")
    if p["diep"] == 16: WAARSCHUWING.append(f"{naam}: 16 bit, pixels alleen op de bovenste 8 bit vergeleken")
    eis(p["blok"].get("iCCP") == q["blok"].get("iCCP"), f"{naam}: kleurprofiel gelijk", "iCCP anders, kleuren verschuiven in andere programma's")
    for t in ("gAMA", "sRGB", "cHRM"):
        if p["blok"].get(t) != q["blok"].get(t): WAARSCHUWING.append(f"{naam}: {t} anders")
    return p["maat"] == q["maat"]


def beeld(pad): return np.asarray(Image.open(pad).convert("RGBA")).copy()


def keur_pixels(a, b, naam, doel, masker):
    A, B = beeld(a), beeld(b); zicht = A[..., 3] > 8; d = (A != B).any(2)
    fa = A[..., 3] != B[..., 3]; eis(not fa.any(), f"{naam}: alfa pixel voor pixel gelijk", f"{int(fa.sum())} pixels anders")
    if masker:
        im = Image.open(masker).convert("L")
        if not eis(im.size == (A.shape[1], A.shape[0]), f"{naam}: masker even groot als de PNG", str(im.size)): return
        M = np.asarray(im) > 127
    else: M = zicht
    buiten = d & ~M; dicht = buiten & ~zicht
    eis(not buiten.any(), f"{naam}: buiten het gebied elke pixel gelijk", f"{int(buiten.sum())} pixels anders, waarvan {int(dicht.sum())} doorzichtig; grootste stap {int(np.abs(A.astype(int) - B)[buiten].max()) if buiten.any() else 0}")
    G = M & zicht
    if not eis((d & G).any(), f"{naam}: er is echt iets herkleurd", "geen enkele pixel anders in het gebied"): return
    r, k = np.where(M.any(1))[0], np.where(M.any(0))[0]; z = np.s_[max(0, r[0] - 40):r[-1] + 41, max(0, k[0] - 40):k[-1] + 41]
    A, B, M, G, zicht = A[z], B[z], M[z], G[z], zicht[z]
    La, Lb = lab(A[..., :3]), lab(B[..., :3]); Ld = lab(np.array(doel)); gem = B[..., :3][G].astype(float).mean(0)
    # 1. Komt de gekozen kleur eruit? Gemiddelde van het gebied tegen de gekozen kleur.
    lg = Lb[G].mean(0); dl = lg[0] - Ld[0]; dab = math.hypot(*(lg[1:] - Ld[1:])); de = math.hypot(dl, dab); cd, cg = math.hypot(*Ld[1:]), math.hypot(*lg[1:])
    hoek = abs((math.degrees(math.atan2(lg[2], lg[1]) - math.atan2(Ld[2], Ld[1])) + 180) % 360 - 180) if min(cd, cg) > 8 else 0.0
    print(f"  kleur {naam}: gekozen {tuple(doel)}, gemiddeld geworden {tuple(int(round(x)) for x in gem)}; verschil {de:.1f} (kleur {dab:.1f}, lichter {dl:+.1f}, tint {hoek:.0f} graden)")
    eis(dab <= KLEUR_MAX and hoek <= TINT_MAX, f"{naam}: gekozen kleur komt eruit", f"kleurverschil {dab:.1f} (hooguit {KLEUR_MAX}), tint {hoek:.0f} graden (hooguit {TINT_MAX})")
    eis(abs(dl) <= LICHT_MAX, f"{naam}: even licht als de gekozen kleur", f"{dl:+.1f} (hooguit {LICHT_MAX})")
    # 2. Kleurrand: een pixel vlak bij de grens telt als rand als hij, gezien vanaf de ondergrond ernaast, nog de kant
    #    van de oude kleur op wijst in plaats van de nieuwe. Een zachte, goed meegekleurde overgang wijst naar de nieuwe.
    kern, grond = krimp(M, 5) & zicht, ~groei(M, 5) & zicht; w3 = np.array([.5, 1, 1])  # licht telt half: plooien zijn geen rand
    if kern.sum() >= 200:
        oud, nieuw = vaag3(La, kern) * w3, vaag3(Lb, kern) * w3; bij = groei(kern, 11)
        lengte = lambda x: np.linalg.norm(x, axis=2)
        if grond.sum() >= 200:
            g = vaag3(La, grond) * w3; o, n, u = oud - g, nieuw - g, Lb * w3 - g; lo, ln, lu = lengte(o), lengte(n), lengte(u)
            zone = groei(M, 3) & ~krimp(M, 3) & zicht & bij & groei(grond, 11) & (lo > 15) & (lengte(oud - nieuw) > 15)
            po, pn = (u * o).sum(2) / np.maximum(lo, 1e-6), (u * n).sum(2) / np.maximum(ln, 1e-6)
            rand = zone & (lu > 8) & (po > .3 * lo) & (po > pn)
        else:
            echt = lengte(oud - nieuw); zone = G & ~krimp(M, 3) & bij & (echt > 15); rand = zone & (lengte((Lb - La) * w3) < .3 * echt) & (lengte(Lb * w3 - nieuw) > 12)
        grens = groei(M, 3) & ~krimp(M, 3) & zicht
        if zone.sum() >= max(50, .1 * grens.sum()):
            deel = rand.sum() / zone.sum(); print(f"  rand {naam}: {deel:.1%} van {int(zone.sum())} grenspixels heeft nog de oude kleur")
            eis(deel <= RAND_MAX, f"{naam}: geen kleurrand op de grens", f"{deel:.0%} van de grenspixels heeft nog de oude kleur ({int(rand.sum())} pixels, hooguit {RAND_MAX:.0%})")
        else: WAARSCHUWING.append(f"{naam}: kleurrand niet te meten (geen ondergrond met een andere kleur naast het gebied)")
    diep = G & krimp(M, 6); G = diep if diep.sum() >= 400 else G   # overgangspixels zeggen niets over plooien
    keur_schaduw(A, B, G, naam)


def vaag3(L, m, r=12): return np.stack([vaag(L[..., k], m, r) for k in range(3)], -1)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("voor"); ap.add_argument("na"); ap.add_argument("--gekozen"); ap.add_argument("--kleur", required=True)
    ap.add_argument("--masker"); ap.add_argument("--json"); o = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    h = o.kleur.lstrip("#"); doel = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    if os.path.isdir(o.voor):
        if not o.gekozen: print("geef --gekozen NAAM.png"); return 2
        lijst = lambda m: sorted(os.path.relpath(os.path.join(r, f), m).replace("\\", "/") for r, _, fs in os.walk(m) for f in fs); va, na = lijst(o.voor), lijst(o.na)
        if o.gekozen not in va: print("gekozen bestand staat niet in de map vooraf"); return 2
        eis(va == na, "zelfde bestanden met dezelfde namen", f"weg {sorted(set(va) - set(na))[:4]}, nieuw {sorted(set(na) - set(va))[:4]}")
        for f in set(va) & set(na) - {o.gekozen}:
            eis(open(os.path.join(o.voor, f), "rb").read() == open(os.path.join(o.na, f), "rb").read(), f"{f} onaangeroerd", "bytes anders")
        a, b = os.path.join(o.voor, o.gekozen), os.path.join(o.na, o.gekozen); klaar = o.gekozen in na
    else:
        a, b, klaar = o.voor, o.na, True; eis(os.path.basename(a) == os.path.basename(b), "zelfde bestandsnaam", f"{os.path.basename(a)} werd {os.path.basename(b)}")
    try: blokken(a)
    except Exception as e: print("ORIGINEEL NIET LEESBAAR:", e); return 2
    if klaar:
        naam = os.path.basename(a)
        try:
            if keur_kop(a, b, naam): keur_pixels(a, b, naam, doel, o.masker)
        except Exception as e: FOUT.append(f"{naam}: niet te keuren: {e!r}")
    for w in dict.fromkeys(WAARSCHUWING): print("LET OP ", w)
    for f in FOUT: print("FOUT   ", f)
    print(f"UITSLAG: {'AFGEKEURD' if FOUT else 'GOED'} ({len(GOED)} goed, {len(FOUT)} fout, {len(set(WAARSCHUWING))} let op)")
    if o.json: json.dump({"goed": not FOUT, "fout": FOUT, "let_op": WAARSCHUWING, "goede_punten": GOED}, open(o.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return 1 if FOUT else 0


if __name__ == "__main__":
    sys.exit(main())
