"""Toetst keur_vrm.py: goede herkleuringen slagen, kapotte vallen af om de juiste reden.
  python -I toets.py AvatarSample_D.vrm [VRM1.vrm --mat1 NUMMER]      (tijdelijke bestanden, laat niets achter)"""
import argparse, copy, io, json, os, struct, subprocess, sys, tempfile
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from toets_png import verf  # noqa: E402
KEUR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keur_vrm.py")


def lees(pad):
    d = open(pad, "rb").read(); n, = struct.unpack_from("<I", d, 12); return json.loads(d[20:20 + n]), d[28 + n:]


def pak(j, b, nieuw, pad):
    """Schrijft een GLB; nieuw = {bufferView: bytes}. Alle andere bufferViews letterlijk over."""
    j, uit = copy.deepcopy(j), bytearray()
    for i, v in enumerate(j["bufferViews"]):
        o = v.get("byteOffset", 0); x = nieuw.get(i, b[o:o + v["byteLength"]]); uit += b"\0" * (-len(uit) % 4); v["byteOffset"], v["byteLength"] = len(uit), len(x); uit += x
    j["buffers"][0]["byteLength"] = len(uit); uit += b"\0" * (-len(uit) % 4); t = json.dumps(j, ensure_ascii=False, separators=(",", ":")).encode(); t += b" " * (-len(t) % 4)
    open(pad, "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(t) + len(uit)) + struct.pack("<II", len(t), 0x4E4F534A) + t + struct.pack("<II", len(uit), 0x004E4942) + uit)


def beeld(j, b, i):
    v = j["bufferViews"][j["images"][i]["bufferView"]]; im = Image.open(io.BytesIO(b[v.get("byteOffset", 0):][:v["byteLength"]])); return np.asarray(im).copy(), im.format


def terug(a, soort): f = io.BytesIO(); Image.fromarray(a).save(f, soort, **({"compress_level": 1} if soort == "PNG" else {"quality": 95})); return f.getvalue()


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(); ap.add_argument("d"); ap.add_argument("een", nargs="?"); ap.add_argument("--mat1", type=int, default=0); o = ap.parse_args(); mis = 0
    with tempfile.TemporaryDirectory() as T:
        def proef(naam, reden, bron, m, j, b, nieuw=None, knip=0):
            nonlocal mis; pad, uit = os.path.join(T, "na.vrm"), os.path.join(T, "u.json"); pak(j, b, nieuw or {}, pad)
            if knip: d = open(pad, "rb").read(); open(pad, "wb").write(d[:-knip])
            if os.path.exists(uit): os.remove(uit)
            r = subprocess.run([sys.executable, "-I", KEUR, bron, pad, "--json", uit, "--materiaal", str(m)], capture_output=True, text=True, encoding="utf-8"); f = json.load(open(uit, encoding="utf-8"))["fout"] if os.path.exists(uit) else ["GEEN UITSLAG " + r.stderr[-200:]]
            ok = (r.returncode == 0 and not f) if reden is None else (r.returncode == 1 and any(reden in x for x in f)); mis += not ok
            print("OK  " if ok else "MIS ", "moet slagen  |" if reden is None else "moet afvallen|", naam, "|", f[0][:150] if f else "goed", f"(+{len(f) - 1} meer)" if len(f) > 1 else "")
            for l in r.stdout.splitlines():
                if reden is None and l.startswith(("  schaduw", "LET OP")): print("       " + l.strip())
        J, B = lees(o.d); bv = lambda i: J["images"][i]["bufferView"]; V = lambda j: j["extensions"]["VRM"]; haar, s = beeld(J, B, 24); R = verf(haar, (240, 130, 180)); roze = {bv(24): terug(R, s)}
        proef("haar roze", None, o.d, 15, J, B, roze); proef("broek blauw", None, o.d, 12, J, B, {bv(19): terug(verf(beeld(J, B, 19)[0], (70, 130, 220)), s)})
        x = R.copy(); x[..., :3] = (240, 130, 180); proef("effen vlak, plooien weg", "plooien blijven", o.d, 15, J, B, {bv(24): terug(x, s)})
        x = R.copy(); x[..., 3] = 200; proef("doorzichtigheid weg", "doorzichtigheid", o.d, 15, J, B, {bv(24): terug(x, s)}); proef("halve maat", "maat en soort", o.d, 15, J, B, {bv(24): terug(R[::2, ::2], s)})
        x = beeld(J, B, 11)[0]; x[500, 500, 1] ^= 1; proef("één pixel in het gezicht", "mocht veranderen", o.d, 15, J, B, {**roze, bv(11): terug(x, s)})
        def kapot(naam, reden, doe): j = copy.deepcopy(J); doe(j); proef(naam, reden, o.d, 15, j, B, roze)
        kapot("gezichtsuitdrukkingen weg", "gezichtsuitdrukkingen", lambda j: V(j)["blendShapeMaster"].update(blendShapeGroups=[])); kapot("veerbot stijver", "veerbotten", lambda j: V(j)["secondaryAnimation"]["boneGroups"][0].update(stiffiness=9))
        kapot("licentie gewijzigd", "licentie", lambda j: V(j)["meta"].update(author="iemand anders")); kapot("MToon-veld gewijzigd", "materiaalvelden", lambda j: V(j)["materialProperties"][15]["floatProperties"].update(_ShadeShift=.77))
        kapot("mensbot verwisseld", "menselijke botten", lambda j: V(j)["humanoid"]["humanBones"][0].update(node=V(J)["humanoid"]["humanBones"][0]["node"] + 1)); kapot("knoop verschoven", "knopen", lambda j: j["nodes"][10].update(translation=[0, 0, .01]))
        kapot("alle VRM-gegevens weg (gewone GLB-export)", "VRM-gegevens", lambda j: j.pop("extensions"))
        w = J["accessors"][J["meshes"][-1]["primitives"][0]["attributes"]["WEIGHTS_0"]]["bufferView"]; x = J["bufferViews"][w]; q = bytearray(B[x.get("byteOffset", 0):][:x["byteLength"]]); q[2] ^= 1
        proef("één bit in de gewichten", "gewichten", o.d, 15, J, B, {**roze, w: bytes(q)}); proef("bestand afgekapt", "container geldig", o.d, 15, J, B, roze, knip=1000); proef("niets herkleurd", "echt iets herkleurd", o.d, 15, J, B)
        if o.een:
            J, B = lees(o.een); m = o.mat1; i = J["textures"][J["materials"][m]["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]; a, s = beeld(J, B, i); E = lambda j: j["extensions"]
            a = a if a.shape[2] == 4 else np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]); goed = {bv(i): terug(verf(a, (90, 120, 220)), s) if beeld(J, B, i)[0].shape[2] == 4 else terug(verf(a, (90, 120, 220))[..., :3], s)}
            proef("VRM 1.0 herkleurd", None, o.een, m, J, B, goed)
            for q in range(len(J["materials"])):   # een textuur die meer materialen delen, helemaal overgeverfd voor één ervan
                deel = [k for k, x in enumerate(J["materials"]) if x.get("pbrMetallicRoughness", {}).get("baseColorTexture", {}).get("index", -1) == J["materials"][q].get("pbrMetallicRoughness", {}).get("baseColorTexture", {}).get("index", -2)]
                if len(deel) > 1:
                    z = J["textures"][J["materials"][q]["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]; a, s = beeld(J, B, z); a = 255 - a; proef(f"VRM 1.0 gedeelde textuur van materiaal {deel} helemaal geverfd", "andere materialen", o.een, q, J, B, {bv(z): terug(a, s)}); break
            def kapot1(naam, reden, doe): j = copy.deepcopy(J); doe(j); proef("VRM 1.0 " + naam, reden, o.een, m, j, B, goed)
            kapot1("uitdrukking weg", "gezichtsuitdrukkingen", lambda j: E(j)["VRMC_vrm"]["expressions"]["preset"].popitem()); kapot1("veerbotten weg", "veerbotten", lambda j: E(j).pop("VRMC_springBone"))
            kapot1("MToon-veld gewijzigd", "materiaalvelden", lambda j: j["materials"][m]["extensions"]["VRMC_materials_mtoon"].update(shadingToonyFactor=.123)); kapot1("licentie gewijzigd", "licentie", lambda j: E(j)["VRMC_vrm"]["meta"].update(authors=["x"]))
    print("KLAAR:", "alles zoals verwacht" if not mis else f"{mis} NIET zoals verwacht"); return 1 if mis else 0


if __name__ == "__main__":
    sys.exit(main())
