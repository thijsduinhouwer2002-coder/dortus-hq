"""Keurt of een map winkelbeelden één familie is, en wijst de afwijkers aan.
  python -B -I keur_reeks.py MAP [--zonder 13,14] [--stijl] [--blad BLAD.jpg] [--json UIT.json]
--stijl: ook de vaste maten uit winkelset-stijlgids.md. Uitgang 0 = goed, 1 = mengelmoes of stijlgids gemist, 2 = te weinig beelden."""
import argparse, json, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageDraw
BREED = 480                                  # werkmaat; alles in delen van het beeld, dus elk formaat telt gelijk


_C = np.arange(256) / 255.; LIN = np.where(_C <= .04045, _C / 12.92, ((_C + .055) / 1.055) ** 2.4).astype(np.float32)


def lab(a):
    c = LIN[a]; x = c @ (np.array([[.4124, .3576, .1805], [.2126, .7152, .0722], [.0193, .1192, .9505]], np.float32).T / np.array([.95047, 1, 1.08883], np.float32))
    f = np.where(x > .008856, np.cbrt(x), 7.787 * x + 16 / 116); return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def beeldjes(pad, n=5):
    """Hooguit n beeldjes uit een bewegend beeld, eerste altijd mee (dat ziet de koper zonder afspelen)."""
    im = Image.open(pad); t = getattr(im, "n_frames", 1); uit = []
    for k in sorted({int(x) for x in np.linspace(0, t - 1, min(n, t))}):
        im.seek(k); q = im.convert("RGBA"); b = Image.new("RGBA", q.size, (255, 255, 255, 255)); b.alpha_composite(q); uit.append(b.convert("RGB"))
    return uit


def stukken(m):
    """Samenhangende stukken in masker m als [x0, y0, x1, y1, aantal]: stroken per rij, aan elkaar geknoopt."""
    d = np.diff(np.pad(m.astype(np.int8), ((0, 0), (1, 1))), axis=1); ry, x0 = np.nonzero(d == 1); x1 = np.nonzero(d == -1)[1]; n = len(ry)
    if not n: return np.zeros((0, 5), int)
    ouder = list(range(n)); begin = np.searchsorted(ry, np.arange(m.shape[0] + 1)).tolist(); X0, X1 = x0.tolist(), x1.tolist()
    def top(i):
        while ouder[i] != i: ouder[i] = ouder[ouder[i]]; i = ouder[i]
        return i
    for y in range(1, m.shape[0]):
        i, j = begin[y - 1], begin[y]; ei, ej = begin[y], begin[y + 1]
        while i < ei and j < ej:
            if X0[i] < X1[j] and X0[j] < X1[i]: ouder[top(i)] = top(j)
            if X1[i] < X1[j]: i += 1
            else: j += 1
    _, inv = np.unique([top(i) for i in range(n)], return_inverse=True); k = inv.max() + 1
    a = [np.full(k, 10 ** 6), np.full(k, 10 ** 6), np.zeros(k, int), np.zeros(k, int)]
    np.minimum.at(a[0], inv, x0); np.minimum.at(a[1], inv, ry); np.maximum.at(a[2], inv, x1); np.maximum.at(a[3], inv, ry + 1)
    return np.c_[a[0], a[1], a[2], a[3], np.bincount(inv, x1 - x0).astype(int)]


def tekstregels(im):
    """Regels tekst: rijen van minstens 4 even hoge, losse, letterachtige vlekjes. Geeft [x0, y0, x1, y1, contrast] in delen van het beeld."""
    b = 960; h = round(im.height * b / im.width); a = np.asarray(im.resize((b, h), Image.LANCZOS)); y_ = LIN[a] @ np.array([.2126, .7152, .0722], np.float32); L = np.where(y_ > .008856, 116 * np.cbrt(y_) - 16, 903.3 * y_); uit = []
    for m in (L > 72, L < 22):
        s = stukken(m); B, H = s[:, 2] - s[:, 0], s[:, 3] - s[:, 1]
        s = s[(H >= 7) & (H <= h * .16) & (B <= 1.6 * H) & (B >= .08 * H) & (s[:, 4] >= .18 * B * H)]; s = s[np.argsort(s[:, 0])]; open_ = []
        for q in s:
            hq = q[3] - q[1]
            for r in open_:
                p = r[-1]; hp = np.median([z[3] - z[1] for z in r])
                if .55 < hq / hp < 1.8 and abs(q[3] - p[3]) < .35 * hp and -.2 * hp < q[0] - p[2] < 1.0 * hp: r.append(q); break
            else: open_.append([q])
        for r in open_:
            if len(r) < 4: continue
            r = np.array(r); x0, y0, x1, y1 = r[:, 0].min(), r[:, 1].min(), r[:, 2].max(), r[:, 3].max(); vak = L[y0:y1, x0:x1]; mk = m[y0:y1, x0:x1]
            if not .12 < mk.mean() < .75: continue
            hoog = np.percentile(r[:, 3] - r[:, 1], 80); lum = lambda l: ((l + 16) / 116) ** 3 if l > 8 else l / 903.3
            p, q = sorted((lum(np.median(vak[mk])), lum(np.median(vak[~mk])))); uit.append([x0 / b, y0 / h, x1 / b, y1 / h, (q + .05) / (p + .05), hoog / h, hoog / b])
    return sorted(uit, key=lambda r: -r[5])


def meet(im):
    h = round(im.height * BREED / im.width); a = np.asarray(im.resize((BREED, h), Image.LANCZOS)); X = lab(a); L = X[..., 0]; C = np.hypot(X[..., 1], X[..., 2])
    # Achtergrond: rand van 9% rondom, in blokjes; alleen de rustige blokjes, want een figuur of paneel in de rand is onrustig.
    r = max(6, round(.09 * min(h, BREED))); rand = np.ones((h, BREED), bool); rand[r:-r, r:-r] = False; rust = []
    for y in range(0, h - 7, 8):
        for x in range(0, BREED - 7, 8):
            if rand[y:y + 8, x:x + 8].mean() > .5: v = X[y:y + 8, x:x + 8].reshape(-1, 3); rust.append(np.r_[np.median(v, 0), v[:, 0].std()])
    rust = np.array(rust); k = rust[:, 3] <= np.percentile(rust[:, 3], 70); bg = np.median(rust[k, :3], 0); palet = rust[k, :3]
    T = tekstregels(im); tm = np.zeros((h, BREED), bool)
    for t in T: tm[max(0, int(t[1] * h) - 3):int(t[3] * h) + 4, max(0, int(t[0] * BREED) - 3):int(t[2] * BREED) + 4] = True
    # Figuur: wat duidelijk van de achtergrond verschilt in licht of kleur, zonder tekst; grootste stuk na dichtsmeren.
    v = ((np.abs(L - bg[0]) > 22) | (np.hypot(X[..., 1] - bg[1], X[..., 2] - bg[2]) > 24)) & ~tm; blok = 6; hh, ww = h // blok * blok, BREED // blok * blok
    g = v[:hh, :ww].reshape(hh // blok, blok, ww // blok, blok).mean((1, 3)) > .3; s = stukken(g); f = max(s, key=lambda q: q[4]) if len(s) else [0, 0, 0, 0, 0]
    rgb = a.astype(float); y = rgb @ [.2126, .7152, .0722]; fig = v; goud = (X[..., 0] > 55) & (X[..., 2] > 45) & (np.abs(X[..., 1] - 22) < 20)
    return dict(bg=bg, palet=palet, bg_licht=float((lambda q: np.median(q))(y[rand])), warm=float(bg[2]), rood=float(bg[1]), verz=float(np.hypot(bg[1], bg[2])), fig_licht=float(y[fig].mean()) if fig.any() else 0.,
                fig_deel=float(fig.mean()), fig_hoog=(f[3] - f[1]) * blok / h, fig_vak=(f[2] - f[0]) * (f[3] - f[1]) * blok * blok / h / BREED, fig_x=(f[0] + f[2]) / 2 * blok / BREED, tekst=T[:12], goud=float((goud & ~tm).mean()), verhouding=im.width / im.height)


# Grenzen, geijkt op de pagina van Cleave en onze eigen van 22 dec 2026 (zie LEESMIJ). Voor andere winkels: GOK.
TINT_MAX, LICHT_MAX, TEKST_PLEK, TEKST_MAAT = 8.0, 30.0, .12, 1.35
DEEL_TINT, DEEL_LICHT, DEEL_TEKST = .80, .80, .60


def kop(m):
    """De grootste leesbare regel: contrast minstens 3 en hoger dan 2% van het beeld (kleiner is schermtekst)."""
    t = [r for r in m["tekst"] if r[4] >= 3 and r[5] >= .02]; return t[0] if t else None


def groep(punten, dichtbij):
    """Grootste groep rond één van de beelden zelf (geen gemiddelde: dat ligt bij een mengelmoes nergens)."""
    beste = max(range(len(punten)), key=lambda i: (sum(dichtbij(punten[i], q) for q in punten), -i)); return beste, [dichtbij(punten[beste], q) for q in punten]


def keur_groep(R, streng=False):
    """R = {naam: meting}. Geeft (cijfers, {naam: [redenen]}). Tekst telt alleen mee voor de uitslag bij streng (onze eigen reeks)."""
    namen = list(R); wijk = {n: [] for n in namen}; c = {}
    bg = [R[n]["bg"] for n in namen]; i, ok = groep(bg, lambda a, b: np.hypot(*(a - b)[1:]) <= TINT_MAX); c["tint"], c["midden"] = np.mean(ok), namen[i]
    for n, o, b in zip(namen, ok, bg):
        if not o: d = b - bg[i]; wijk[n].append("achtergrond is " + " en ".join([w for w, z in (("warmer", d[2] > 5), ("koeler", d[2] < -5), ("roder", d[1] > 5), ("groener", d[1] < -5)) if z]) + f" ({np.hypot(d[1], d[2]):.0f} van de familie af)")
    m = float(np.median([b[0] for b in bg])); ok = [abs(b[0] - m) <= LICHT_MAX for b in bg]; c["licht"] = np.mean(ok)
    for n, o, b in zip(namen, ok, bg):
        if not o: wijk[n].append(f"achtergrond is {'lichter' if b[0] > m else 'donkerder'} ({b[0]:.0f} tegen {m:.0f})")
    K = [(n, kop(R[n])) for n in namen]; K = [(n, k) for n, k in K if k]; c["met_tekst"] = len(K); c["tekst"] = None
    if len(K) >= 3:
        j, ok = groep([k for _, k in K], lambda a, b: abs(a[0] - b[0]) <= TEKST_PLEK and abs(a[3] - b[3]) <= TEKST_PLEK and max(a[5], b[5]) / min(a[5], b[5]) <= TEKST_MAAT); c["tekst"], v = np.mean(ok), K[j][1]
        for (n, k), o in zip(K, ok):
            if not o: wijk[n].append(f"tekst staat of is anders: links {k[0]:.0%}, onder {k[3]:.0%}, letter {k[5]:.1%} hoog (familie {v[0]:.0%}, {v[3]:.0%}, {v[5]:.1%})")
    c["familie"] = bool(c["tint"] >= DEEL_TINT and c["licht"] >= DEEL_LICHT and (not streng or c["tekst"] is None or c["tekst"] >= DEEL_TEKST)); return c, wijk


def leesbaar(m):
    """Klachten over klein zien. Letterhoogte is de hoofdletter in pixels bij die breedte."""
    uit, k = [], kop(m)
    if k:
        if k[6] * 390 < 9: uit.append(f"kop op 390 breed maar {k[6] * 390:.0f} px hoog (minstens 9)")
        if k[6] * 120 < 4: uit.append(f"kop op 120 breed niet te lezen ({k[6] * 120:.1f} px)")
        if k[4] < 4.5: uit.append(f"kop heeft weinig contrast ({k[4]:.1f}, minstens 4,5)")
    klein = [r for r in m["tekst"] if r[4] >= 3 and r[6] * 390 < 5]
    if klein: uit.append(f"{len(klein)} regel(s) tekst op 390 breed onleesbaar klein")
    if m["fig_vak"] < .12: uit.append(f"figuur vult maar {m['fig_vak']:.0%} van het beeld")
    if abs(m["fig_licht"] - m["bg_licht"]) < 40: uit.append(f"figuur valt weg: licht {m['fig_licht']:.0f} op achtergrond {m['bg_licht']:.0f}")
    return uit


def stijlgids(R):
    """Vaste maten uit winkelset-stijlgids.md (V4, 22 dec): achtergrond 15 tot 40 en onderling hooguit 8, figuur 120 tot 190, goud te zien."""
    uit = {n: [] for n in R}; m = float(np.median([x["bg_licht"] for x in R.values()]))
    for n, x in R.items():
        if not 15 <= x["bg_licht"] <= 40: uit[n].append(f"achtergrond {x['bg_licht']:.0f}, moet 15 tot 40")
        if abs(x["bg_licht"] - m) > 8: uit[n].append(f"achtergrond {abs(x['bg_licht'] - m):.0f} van de reeks af (hooguit 8)")
        if not 120 <= x["fig_licht"] <= 190: uit[n].append(f"figuur {x['fig_licht']:.0f}, moet 120 tot 190")
        if x["goud"] < .001: uit[n].append("geen gouden gewricht te zien")
        k = kop(x)
        if k and not (.02 <= k[0] <= .08 and k[3] <= .97 and .03 <= k[5] <= .085): uit[n].append(f"kop links {k[0]:.0%}, letter {k[5]:.1%}; gids: links 5%, letter 3 tot 8,5%")
    return uit


def _een(pad):
    try: B = beeldjes(pad, 2)
    except Exception: return None
    q = B[0].copy(); q.thumbnail((780, 780)); return [meet(b) for b in B], np.asarray(B[0].resize((32, 32), Image.BOX), float), q


def lees_map(pad, zonder=()):
    """Meet elk beeld; een zelfde plaatje op een andere maat telt één keer. Bewegend: mediaan van begin en midden."""
    R, duim, dubbel, fout = {}, {}, [], []
    F = [f for f in sorted(os.listdir(pad)) if os.path.splitext(f)[0] not in zonder and os.path.isfile(os.path.join(pad, f)) and not f.lower().endswith((".md", ".json", ".txt", ".html"))]
    with ProcessPoolExecutor(min(6, os.cpu_count() or 2)) as x: uit = list(x.map(_een, [os.path.join(pad, f) for f in F]))
    for f, u in zip(F, uit):
        n = os.path.splitext(f)[0]
        if u is None: fout.append(f); continue
        M, d, klein = u; z = next((k for k, q in duim.items() if np.abs(q - d).mean() < 4), None)
        if z: dubbel.append(f"{n} = {z}"); continue
        duim[n] = d; r = dict(M[0]); r["bg"] = np.median([m["bg"] for m in M], 0); r["beeld"] = klein; R[n] = r
        for k in ("fig_vak", "fig_hoog", "goud"): r[k] = max(m[k] for m in M)
    return R, dubbel, fout


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("map"); ap.add_argument("--zonder", default=""); ap.add_argument("--stijl", action="store_true"); ap.add_argument("--blad"); ap.add_argument("--json"); o = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    R, dubbel, fout = lees_map(o.map, set(o.zonder.split(",")))
    if dubbel: print("Dubbel, telt één keer:", "; ".join(dubbel))
    if fout: print("Niet te lezen:", ", ".join(fout))
    if len(R) < 3: print("Te weinig beelden om een reeks te keuren"); return 2
    c, wijk = keur_groep(R, o.stijl); st = stijlgids(R) if o.stijl else {}; p = lambda x: "niet te meten" if x is None else f"{x:.0%}"
    print(f"\n{'beeld':14}{'licht':>6}{'rood':>6}{'warm':>6}{'figuur':>8}{'hoogte':>8}{'goud':>7}  kop (links, onder, letter)")
    for n, m in R.items():
        k = kop(m); print(f"{n[:13]:14}{m['bg_licht']:6.0f}{m['rood']:6.0f}{m['warm']:6.0f}{m['fig_vak']:8.0%}{m['fig_hoog']:8.0%}{m['goud']:7.1%}  " + (f"{k[0]:.0%}, {k[3]:.0%}, {k[5]:.1%}" if k else "geen"))
    print(f"\nZelfde kleurtint achter het figuur: {p(c['tint'])} (minstens {DEEL_TINT:.0%})\nVergelijkbaar licht:                {p(c['licht'])} (minstens {DEEL_LICHT:.0%})\nTekst op dezelfde plek en maat:     {p(c['tekst'])} van {c['met_tekst']} beelden met tekst ({'minstens' if o.stijl else 'telt pas mee met --stijl, dan minstens'} {DEEL_TEKST:.0%})\n")
    for n in R:
        for w in wijk[n]: print(f"AFWIJKER {n}: {w}")
    for n, m in R.items():
        for w in leesbaar(m): print(f"KLEIN    {n}: {w}")
    for n, l in st.items():
        for w in l: print(f"STIJL    {n}: {w}")
    print(f"\nUITSLAG: {'EEN FAMILIE' if c['familie'] else 'MENGELMOES'}, {sum(bool(v) for v in wijk.values())} van {len(R)} beelden wijken af" + (f", {sum(bool(v) for v in st.values())} missen de stijlgids" if o.stijl else "") + ". Daarna de tien vragen met het oog.") ; geslaagd = c["familie"] and not any(st.values())
    if o.blad:
        b, h, per = 390, 260, 4; blad = Image.new("RGB", (per * (b + 12), -(-len(R) // per) * (h + 12)), (235, 235, 235)); dr = ImageDraw.Draw(blad)
        for i, (n, m) in enumerate(R.items()):
            q = m["beeld"].copy(); q.thumbnail((b, h)); x, y = i % per * (b + 12) + 6, i // per * (h + 12) + 6; blad.paste(q, (x, y)); kl = q.copy(); kl.thumbnail((120, 120))
            if wijk[n] or st.get(n): dr.rectangle((x - 4, y - 4, x + q.width + 3, y + q.height + 3), outline=(220, 0, 0), width=4)
            dr.text((x + 4, y + 4), n, fill=(255, 0, 0))
        blad.save(o.blad, quality=90)
    if o.json: json.dump({"familie": c["familie"], "cijfers": {k: (float(v) if isinstance(v, (float, np.floating)) else v) for k, v in c.items()}, "afwijkers": wijk, "klein": {n: leesbaar(m) for n, m in R.items()}, "stijl": st}, open(o.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return 0 if geslaagd else 1


if __name__ == "__main__":
    sys.exit(main())
