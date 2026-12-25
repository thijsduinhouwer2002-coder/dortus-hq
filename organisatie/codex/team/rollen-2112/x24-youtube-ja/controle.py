"""Controle van de Japanse srt's, titels, beschrijvingen en zoekwoorden. python controle.py"""
import re, sys, glob, os, unicodedata as u
H = os.path.dirname(os.path.abspath(__file__)); fout = 0
def zeg(*a):
    global fout; fout += 1; print("  FOUT", *a)
def breed(s): return sum(1 if u.east_asian_width(c) in "FWA" else .5 for c in s)
def sec(t):
    m = re.fullmatch(r"(\d\d):([0-5]\d):([0-5]\d),(\d{3})", t); return m and int(m[1])*3600+int(m[2])*60+int(m[3])+int(m[4])/1000
def lees(p):
    r = []
    for i, b in enumerate(open(p, encoding="utf8").read().strip().split("\n\n"), 1):
        l = b.split("\n"); a, e = l[1].split(" --> ")
        if l[0] != str(i): zeg(p, "nummer", l[0])
        r.append((a, e, l[2:]))
    return r
for d in sorted(glob.glob(H + "/[1-9]-*/")):
    en, ja = lees(d + "en-bron.srt"), lees(d + "ja.srt"); naam = os.path.basename(d[:-1]); vorig = 0; snel = []; mx = 0
    if len(en) != len(ja): zeg("aantal blokken", len(en), len(ja))
    for i, ((a, e, _), (ja_a, ja_e, r)) in enumerate(zip(en, ja), 1):
        s, t = sec(ja_a), sec(ja_e)
        if (a, e) != (ja_a, ja_e): zeg(i, "andere tijd dan Engels")
        if s is None or t is None or t <= s or s < vorig: zeg(i, "ongeldige of overlappende tijd", ja_a, ja_e)
        vorig = t
        if not 1 <= len(r) <= 2: zeg(i, "regels", len(r))
        for x in r:
            mx = max(mx, breed(x))
            if breed(x) > 20: zeg(i, breed(x), x)
        c = sum(map(breed, r)) / (t - s)
        if c > 10: snel.append(f"{i}:{c:.0f}")
    ti = open(d + "ja-titel.txt", encoding="utf8").read().strip(); b = open(d + "ja-beschrijving.txt", encoding="utf8").read(); tg = open(d + "ja-tags.txt", encoding="utf8").read().strip().split(", ")
    if len(ti) > 100: zeg("titel", len(ti))
    if len(b.encode()) > 5000: zeg("beschrijving bytes", len(b.encode()))
    if re.search("[<>]", ti + b): zeg("teken < of >")
    if not 10 <= len(tg) <= 15 or len(",".join(tg)) > 500: zeg("tags", len(tg))
    print(f"{naam}: {len(ja)} blokken, breedste regel {mx}, titel {len(ti)} tekens, beschrijving {len(b.encode())} bytes, {len(tg)} zoekwoorden ({len(','.join(tg))} tekens), sneller dan 10 tekens/s: {snel or 'geen'}")
print("FOUTEN:", fout); sys.exit(fout > 0)
