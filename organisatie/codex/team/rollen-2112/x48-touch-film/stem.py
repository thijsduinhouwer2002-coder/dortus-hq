"""Voorleesstem per scene (Kokoro, Apache 2.0) met meting en woordtijden.
Los te draaien: /tmp/venv/bin/python stem.py film.json <uitmap>
Per scene <uitmap>/<id>.wav (24 kHz) en <id>.json: duur, woorden [[woord, begin, eind], ...], zinnen, metingen.
Alleen gewijzigde tekst wordt opnieuw ingesproken. Woordtijden komen uit het stemmodel zelf (tijd per klank)."""
import hashlib, json, os, re, sys
import numpy as np, soundfile as sf

KOKORO = os.environ.get("KOKORO", "/tmp/kokoro")
VERSIE = 5
MAX_STILTE = .8      # eis; langere stiltes worden ingekort tot KORT
KORT = .62
_stem = None


def zinnen(tekst):
    return [z for z in re.split(r"(?<=[.!?])\s+", tekst.strip()) if z]


def kaal(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def stiltes(a, sr, minimaal=.1):
    """Stille stukken (begin, eind) in seconden: 10 ms-vensters, 38 dB onder het hardste venster."""
    n = sr // 100
    e = np.sqrt((a[:len(a) // n * n].reshape(-1, n) ** 2).mean(1) + 1e-12)
    stil = np.concatenate([[False], e < e.max() * 10 ** (-38 / 20), [False]])
    r = np.flatnonzero(np.diff(stil.astype(int))).reshape(-1, 2) / 100
    return [(float(x), float(y)) for x, y in r if y - x >= minimaal]


def model():
    global _stem
    if _stem is None:
        from kokoro_onnx import Kokoro
        _stem = Kokoro(f"{KOKORO}/kokoro-v1.0.onnx", f"{KOKORO}/voices-v1.0.bin")
        if not _stem.has_timings: sys.exit("dit Kokoro-bestand geeft geen tijden per klank")
    return _stem


def spreek(tekst, stem, snelheid, pauze):
    """Geeft geluid, sr en klanken [(klank, begin, eind)], met te lange stiltes al ingekort."""
    a, sr, tm = model().create_timed(tekst, voice=stem, speed=snelheid, lang="en-us", sentence_pause=pauze, clause_pause=.12)
    a = np.asarray(a, np.float32).ravel(); kl = [(t.phoneme, float(t.start), float(t.end)) for t in tm]

    def knip(a, kl, b, e):                               # stuk b..e eruit, tijden schuiven mee
        m = lambda t: t if t <= b else max(b, t - (e - b))
        return np.concatenate([a[:round(b * sr)], a[round(e * sr):]]), [(k, m(x), m(y)) for k, x, y in kl]
    st = stiltes(a, sr); L = len(a) / sr
    if st and st[-1][1] > L - .03 and L - st[-1][0] > .08: a, kl = knip(a, kl, st[-1][0] + .08, L)
    for b, e in reversed(st):
        if b < .02: a, kl = knip(a, kl, 0., max(0., e - .03))
        elif e - b > .72 and e < L - .03: m, weg = (b + e) / 2, e - b - KORT; a, kl = knip(a, kl, m - weg / 2, m + weg / 2)
    f = int(.008 * sr); a = a.copy(); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    hard = np.abs(a) > .01
    a *= min(10 ** (-20 / 20) / np.sqrt((a[hard] ** 2).mean()), .89 / np.abs(a).max())
    return a, sr, kl


GEEN = set(" ˈˌː,.!?;:\"“”-—…")


def woordtijden(tekst, uitspraak, a, sr, klanken):
    """Tijd per woord uit het script: klanken van elk los woord leggen op de klanken die het model echt sprak."""
    ws, duur = tekst.split(), len(a) / sr; wil = []
    for i, w in enumerate(ws):
        for van, naar in uitspraak.items(): w = w.replace(van, naar)
        wil += [(k, i) for k in model().tokenizer.phonemize(w, "en-us") if k not in GEEN]
    zei = [k for k in klanken if k[0] not in GEEN]; n, m = len(wil), len(zei)
    D = np.zeros((n + 1, m + 1)); D[:, 0] = np.arange(n + 1); D[0] = np.arange(m + 1)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i, j] = min(D[i - 1, j - 1] + (0 if wil[i - 1][0] == zei[j - 1][0] else 1.2), D[i - 1, j] + 1, D[i, j - 1] + 1)
    T = [None] * len(ws); i, j, goed = n, m, 0
    while i and j:
        gelijk = wil[i - 1][0] == zei[j - 1][0]
        if abs(D[i, j] - D[i - 1, j - 1] - (0 if gelijk else 1.2)) < 1e-6:
            w = wil[i - 1][1]; b, e = zei[j - 1][1:]; T[w] = [b, e] if T[w] is None else [min(b, T[w][0]), max(e, T[w][1])]; goed += gelijk; i -= 1; j -= 1
        elif D[i, j] == D[i - 1, j] + 1: i -= 1
        else: j -= 1
    for i in range(len(ws)):                             # zelden: woord zonder eigen klank
        if T[i] is None:
            b = T[i - 1][1] if i else 0.; T[i] = [b, max(b + .02, next((q[0] for q in T[i + 1:] if q), duur))]
    st = stiltes(a, sr)
    for i in range(len(ws) - 1):                         # na een leesteken: precies op de stilte leggen
        if ws[i][-1] in ".?!,:;":
            k = [(b, e) for b, e in st if b > T[i][0] and e < T[i + 1][1] + .2 and b - .3 < (T[i][1] + T[i + 1][0]) / 2 < e + .3]
            if k: T[i][1], T[i + 1][0] = max(k, key=lambda s: s[1] - s[0])
    T[0][0] = 0.; T[-1][1] = duur
    for i in range(1, len(T)): T[i][0] = max(T[i][0], T[i - 1][0] + .02)
    for i in range(len(T)): T[i][1] = max(T[i][1], T[i][0] + .02)
    return [[w, round(float(b), 3), round(float(e), 3)] for w, (b, e) in zip(ws, T)], goed / max(n, 1)


def maak(film, uitmap):
    """Spreekt alle scenes met tekst in. Geeft {id: gegevens}."""
    os.makedirs(uitmap, exist_ok=True); uit = {}; s = film.get("stem", {})
    stem, snel = s.get("naam", "am_michael"), s.get("snelheid", 1.0)
    for sc in film["scenes"]:
        tekst = " ".join(sc.get("tekst", "").split())
        if not tekst: continue
        gesproken = tekst; uitspraak = s.get("uitspraak", {}); pauze = s.get("zinspauze", .35)
        for van, naar in uitspraak.items(): gesproken = gesproken.replace(van, naar)
        v = sc.get("snelheid_stem", snel)
        merk = hashlib.sha1(json.dumps([VERSIE, tekst, gesproken, stem, v, pauze]).encode()).hexdigest()[:12]
        jp, wp = f"{uitmap}/{sc['id']}.json", f"{uitmap}/{sc['id']}.wav"
        if os.path.exists(jp) and os.path.exists(wp):
            g = json.load(open(jp))
            if g["merk"] == merk: uit[sc["id"]] = g; continue
        a, sr, kl = spreek(gesproken, stem, v, pauze)
        w, raak = woordtijden(tekst, uitspraak, a, sr, kl)
        st = max([e - b for b, e in stiltes(a, sr)] or [0.]); piek = float(np.abs(a).max())
        zs, i = [], 0
        for z in zinnen(tekst):
            n = len(z.split()); zs.append([z, w[i][1], w[i + n - 1][2]]); i += n
        g = dict(merk=merk, duur=round(len(a) / sr, 3), woorden=w, zinnen=zs, langste_stilte=round(st, 2),
                 piek=round(piek, 3), klank_raak=round(raak, 2), klanken="".join(k[0] for k in kl))
        if st > MAX_STILTE or piek > .98: sys.exit(f"stem {sc['id']}: stilte {st:.2f} s, piek {piek:.2f}: niet goed")
        sf.write(wp, a, sr); json.dump(g, open(jp, "w"), indent=1); uit[sc["id"]] = g
        print(f"  stem {sc['id']}: {g['duur']:.2f} s, langste stilte {st:.2f} s, piek {piek:.2f}, klanken op hun plek {raak:.0%}", flush=True)
    return uit


if __name__ == "__main__":
    r = maak(json.load(open(sys.argv[1])), sys.argv[2])
    print(f"totaal {sum(g['duur'] for g in r.values()):.1f} s stem in {len(r)} scenes")
