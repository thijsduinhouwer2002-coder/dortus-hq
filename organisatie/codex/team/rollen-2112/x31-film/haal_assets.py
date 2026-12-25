"""Haalt hout, meetlint en omgevingslicht van Poly Haven (CC0) op, elk bestand met de md5 die hun eigen API opgeeft. python3 haal_assets.py <map>"""
import hashlib, json, os, sys, urllib.request
M = sys.argv[1]; os.makedirs(M, exist_ok=True)


def lees(u):
    for i in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "blender-render-script"}), timeout=60).read()
        except OSError as e: fout = e
    sys.exit(f"FOUT: {u}: {fout}")


def zet(w, naam):
    p = os.path.join(M, naam); os.makedirs(os.path.dirname(p), exist_ok=True); d = lees(w["url"])
    if hashlib.md5(d).hexdigest() != w["md5"]: sys.exit(f"FOUT: md5 klopt niet van {naam}")
    open(p, "wb").write(d); print(naam, len(d))


api = lambda a: json.loads(lees(f"https://api.polyhaven.com/files/{a}"))
e = api("oak_veneer_01")
for k, n in (("Diffuse", "diff"), ("Rough", "rough"), ("nor_gl", "nor")): zet(e[k]["2k"]["jpg"], f"eiken_{n}.jpg")
zet(api("artist_workshop")["hdri"]["2k"]["hdr"], "werkplaats.hdr")
t = api("measuring_tape_01")["gltf"]["2k"]["gltf"]; zet(t, "meetlint/meetlint.gltf")
for n, w in t["include"].items(): zet(w, "meetlint/" + n)
