"""Vergelijk twee versies van click_bind (map of zip): is de code gelijk op commentaar en docstrings na?
Draaien (gewone Python, geen Blender):  python bron_gelijk.py <oud.zip|map> <nieuw.zip|map>
De docstring van een operator is de tooltip in Blender en telt dus als schermtekst: die moet ook gelijk zijn."""
import ast
import hashlib
import os
import sys
import zipfile


def lees(pad):
    if os.path.isdir(pad):
        return {n: open(os.path.join(pad, n), "rb").read() for n in os.listdir(pad) if os.path.isfile(os.path.join(pad, n))}
    with zipfile.ZipFile(pad) as z:
        return {n: z.read(n) for n in z.namelist()}


def boom(bron):
    """(ast zonder docstrings, {klasse: tooltip})"""
    t = ast.parse(bron)
    tips = {}
    for k in ast.walk(t):
        if isinstance(k, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            d = ast.get_docstring(k, clean=False)
            if d is not None:
                if isinstance(k, ast.ClassDef):
                    tips[k.name] = d
                k.body = k.body[1:] or [ast.Pass()]
    return ast.dump(t), tips


oud, nieuw = lees(sys.argv[1]), lees(sys.argv[2])
fout = sorted(oud) != sorted(nieuw)
print("bestanden gelijk:", not fout, len(oud), len(nieuw))
for n in sorted(set(oud) & set(nieuw)):
    if n.endswith(".py"):
        (a, ta), (b, tb) = boom(oud[n]), boom(nieuw[n])
        ok = a == b and ta == tb
        print("GELIJK " if ok else "ANDERS ", n, hashlib.sha256(b.encode()).hexdigest()[:16], "klasse-tooltips:", len(tb))
    else:
        ok = oud[n].replace(b"\r\n", b"\n") == nieuw[n].replace(b"\r\n", b"\n")
        print("GELIJK " if ok else "ANDERS ", n)
        if n == "blender_manifest.toml":
            a, b = oud[n].decode().splitlines(), nieuw[n].decode().splitlines()
            ander = [(x, y) for x, y in zip(a, b) if x != y]
            print("   manifestverschil:", ander)
            ok = len(a) == len(b) and all(x.startswith("version = ") and y.startswith("version = ") for x, y in ander)
    fout |= not ok
print("UITSLAG", "FOUT" if fout else "GOED")
sys.exit(1 if fout else 0)
