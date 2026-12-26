"""Muziek, klikjes en eindmix, helemaal met code gemaakt (geen samples).
Los te draaien voor alleen de muziek: /tmp/venv/bin/python geluid.py muziek.wav 60 [zaad]"""
import os, re, subprocess, sys
import numpy as np, soundfile as sf

SR = 48000
DOEL, PIEK = -15., -1.          # LUFS en dBTP van het eindresultaat
# (bas, akkoordnoten) in midi; ruime liggingen, allemaal familie van elkaar zodat elke volgorde rustig klinkt
AKK = {"I": (38, (50, 57, 61, 64, 66)), "vi": (35, (50, 54, 57, 61, 66)), "IV": (31, (50, 55, 59, 62, 66)),
       "V": (33, (52, 57, 59, 62, 64)), "ii": (40, (50, 55, 59, 62, 66)), "iii": (42, (49, 57, 61, 64, 66))}
NAAR = {"I": ("vi", "IV", "iii", "IV"), "vi": ("IV", "ii", "iii"), "IV": ("I", "V", "ii", "I"),
        "V": ("I", "vi", "IV"), "ii": ("V", "IV"), "iii": ("vi", "IV")}
LADDER = (62, 64, 66, 69, 71, 74, 76, 78)       # D pentatonisch


def hz(m): return 440 * 2 ** ((m - 69) / 12)


def meet(pad):
    """(LUFS, dBTP) volgens ffmpeg ebur128."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", pad, "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr.split("Summary:")[-1]
    return float(re.search(r"I:\s*(-?[\d.]+|-inf) LUFS", r)[1]), float(re.search(r"Peak:\s*(-?[\d.]+|-inf) dBFS", r)[1])


def muziek(duur, zaad=7):
    """Zachte vlakken en af en toe een losse toets. De volgorde wordt geloot, dus er is geen lus."""
    R = np.random.default_rng(zaad); n = int(duur * SR) + SR
    droog, nat = np.zeros((n, 2), np.float32), np.zeros((n, 2), np.float32)
    t0, a, vorige = -1.5, "I", None
    while t0 < duur:
        d = R.uniform(8.5, 11.5); L = d + 4.; m = int(L * SR); t = np.arange(m) / SR
        om = np.sin(np.pi / 2 * np.clip(t / 3.5, 0, 1)) ** 2 * np.sin(np.pi / 2 * np.clip((L - t) / 4., 0, 1)) ** 2
        blok = np.zeros((m, 2), np.float32); bas, noten = AKK[a]
        noten = noten if R.random() < .6 else noten[:-1]
        for k, nt in enumerate((bas, bas + 12) + noten):
            sterk = (.55, .30)[k] if k < 2 else .30
            pan = .5 if k < 2 else R.uniform(.25, .75)
            adem = 1 + .18 * np.sin(2 * np.pi * R.uniform(.05, .11) * t + R.uniform(0, 6))
            for cent in (-3.5, 3.):
                f = hz(nt) * 2 ** (cent / 1200)
                g = sum(np.sin(2 * np.pi * f * h * t + R.uniform(0, 6)) / h ** 2.4 for h in ((1, 2) if k >= 2 else (1, 2, 3, 4)))
                g = (g * adem * om * sterk * .5).astype(np.float32)
                blok[:, 0] += g * np.cos(pan * np.pi / 2); blok[:, 1] += g * np.sin(pan * np.pi / 2)
        i = int(t0 * SR); van = max(0, -i); tot = min(m, n - i)
        droog[i + van:i + tot] += blok[van:tot] * .6; nat[i + van:i + tot] += blok[van:tot] * .35
        # losse toetsen: hooguit 3 per akkoord, soms geen
        s = max(t0, 0) + R.uniform(1.2, 3.)
        for _ in range(int(R.choice([0, 1, 2, 2, 3]))):
            if s > t0 + d or s > duur - 3: break
            keus = [x for x in LADDER if x != vorige and (vorige is None or abs(x - vorige) <= 7)]
            nt = int(R.choice(keus)); vorige = nt; f = hz(nt); q = np.arange(int(5 * SR)) / SR; v = R.uniform(.5, 1.)
            g = (np.sin(2 * np.pi * f * q) * np.exp(-q / 1.5) + .22 * v * np.sin(4 * np.pi * f * q) * np.exp(-q / .5)
                 + .05 * np.sin(6 * np.pi * f * q) * np.exp(-q / .2)) * (1 - np.exp(-q / .012)) * np.clip((5 - q) / .5, 0, 1) * .34 * v
            i = int(s * SR); e = min(n, i + len(g)); p = R.uniform(.35, .65)
            g = (g[:e - i, None] * [np.cos(p * np.pi / 2), np.sin(p * np.pi / 2)]).astype(np.float32)
            droog[i:e] += g * .55; nat[i:e] += g * .8; s += R.uniform(1.4, 3.6)
        t0 += d; a = str(R.choice(NAAR[a]))
    # galm: uitdovende ruis, zonder hoog en laag
    m = int(3.2 * SR); q = np.arange(m) / SR; ir = R.normal(size=(m, 2)) * np.exp(-q / .75)[:, None] * (1 - np.exp(-q / .02))[:, None]
    F = np.fft.rfft(ir, axis=0); fr = np.fft.rfftfreq(m, 1 / SR)
    ir = np.fft.irfft(F * (1 / (1 + (fr / 2200) ** 4) * (fr / (fr + 180)))[:, None], m, axis=0); ir /= np.sqrt((ir ** 2).sum(0))
    N = 1 << int(np.ceil(np.log2(n + m)))
    for k in (0, 1): droog[:, k] += np.fft.irfft(np.fft.rfft(nat[:, k], N) * np.fft.rfft(ir[:, k], N), N)[:n].astype(np.float32) * .55
    droog = droog[:int(duur * SR)]; droog /= np.abs(droog).max() * 1.6
    i, u = int(min(.8, duur / 4) * SR), int(min(1.8, duur / 3) * SR)
    droog[:i] *= np.sin(np.linspace(0, np.pi / 2, i))[:, None]; droog[-u:] *= (np.cos(np.linspace(0, np.pi / 2, u)) ** 2)[:, None]
    return droog


def tikje(soort="klik"):
    q = np.arange(int(.09 * SR)) / SR; R = np.random.default_rng(3)
    f, uit = (1500, .009) if soort == "klik" else (520, .016)
    ruis = np.convolve(R.normal(size=len(q)), np.ones(6) / 6, "same") * np.exp(-q / .0025)
    x = np.sin(2 * np.pi * f * q) * np.exp(-q / uit) * .7 + ruis * .6
    if soort == "klik":                                 # loslaten van de knop, zachter
        k = int(.055 * SR); x[k:] += .35 * x[:len(x) - k]
    x *= 1 - np.exp(-q / .0004)
    return (x / np.abs(x).max()).astype(np.float32)


def lees48(pad):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", pad, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32)


def mix(uit, duur, stemmen, tikken, muz):
    """stemmen: [(tijd, wav)], tikken: [(tijd, soort)], muz: instellingen {aan, zaad, onder_stem, zonder_stem} in LUFS."""
    n = round(duur * SR); stem = np.zeros(n, np.float32); w = os.path.dirname(uit); praat = np.zeros(n // 480 + 1, bool)
    for T, p in stemmen:
        x = lees48(p); i = round(T * SR); x = x[:n - i]; stem[i:i + len(x)] += x; praat[i // 480:(i + len(x)) // 480] = True
    if stem.any():
        sf.write(f"{w}/_stem.wav", stem, SR); stem *= 10 ** ((-16 - meet(f"{w}/_stem.wav")[0]) / 20)
    tik = np.zeros(n, np.float32)
    for T, s in tikken:
        x = tikje(s) * (.11 if s == "klik" else .13); i = round(T * SR); x = x[:max(0, n - i)]; tik[i:i + len(x)] += x
    tot = np.repeat((stem + tik)[:, None], 2, 1)
    if muz.get("aan", True):
        m = muziek(duur, muz.get("zaad", 7)); sf.write(f"{w}/_muziek.wav", m, SR); lm = meet(f"{w}/_muziek.wav")[0]
        # wegzakken: op tijd dalen (0,35 s voor de stem), pas terugkomen als het langer dan 1,2 s stil is
        doel = praat.copy(); g = np.flatnonzero(np.diff(np.concatenate([[1], praat, [1]]).astype(int))).reshape(-1, 2)
        for b, e in g:
            if b > 0 and e < len(praat) and e - b < 120: doel[b:e] = True
        voor = np.convolve(doel, np.ones(36), "full")[35:35 + len(doel)] > 0
        hoog, laag = muz.get("zonder_stem", -24) - lm, muz.get("onder_stem", -32) - lm
        kr = np.where(voor, laag, hoog).astype(float); y = kr[0]
        for i, v in enumerate(kr): y += (v - y) * (.06 if v < y else .015); kr[i] = y
        tot += m * (10 ** (np.interp(np.arange(n) / 480, np.arange(len(kr)), kr) / 20))[:, None].astype(np.float32)
    ruw = f"{w}/_ruw.wav"; sf.write(ruw, tot, SR, subtype="FLOAT"); gain = DOEL - meet(ruw)[0]
    for _ in range(4):                                  # begrenzer op 4x bemonstering, dan bijregelen
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", ruw, "-af", f"volume={gain:.2f}dB,aresample=192000,"
                        f"alimiter=limit={10 ** ((PIEK - 1.) / 20):.4f}:attack=4:release=80:level=false:latency=true,aresample={SR}", "-c:a", "pcm_s24le", uit], check=True)
        L, P = meet(uit)
        if abs(L - DOEL) < .15: break
        gain += DOEL - L
    return L, P


if __name__ == "__main__":
    m = muziek(float(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 7); sf.write(sys.argv[1], m, SR); print(meet(sys.argv[1]))
