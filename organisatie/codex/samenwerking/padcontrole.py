"""Controleer de exacte voorgestelde Git-boom tegen vooraf gekozen bestanden."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def verschillen(raw, verwacht):
    regels = raw.rstrip(b"\0").split(b"\0") if raw else []
    fouten = []
    if not regels or len(regels) % 2:
        return ["Geen wijzigingen of onleesbaar verschil."]
    gezien = set()
    for i in range(0, len(regels), 2):
        status, pad = regels[i], regels[i+1].decode("utf-8", "surrogateescape")
        gezien.add(pad)
        if status not in (b"A", b"M"):
            fouten.append(f"Verwijdering of typewijziging: {pad!r}")
        if pad not in verwacht:
            fouten.append(f"Niet vooraf opgegeven: {pad!r}")
    for pad in sorted(verwacht - gezien):
        fouten.append(f"Verwachte wijziging ontbreekt: {pad!r}")
    return fouten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--basis", default="origin/main")
    parser.add_argument("--boom", help="Git-tree of commit. Standaard de index.")
    parser.add_argument("bestanden", nargs="+", help="Exacte paden vanaf de repomap")
    args = parser.parse_args()
    basis = git("rev-parse","--verify","--end-of-options",args.basis+"^{commit}").decode().strip()
    boom = (git("rev-parse","--verify","--end-of-options",args.boom+"^{tree}") if args.boom
            else git("write-tree","--missing-ok")).decode().strip()
    raw = git("diff","--no-renames","--name-status","-z",basis,boom,"--")
    fouten = verschillen(raw, set(args.bestanden))
    if fouten:
        raise SystemExit("STOP voor deze selectie.\n"+"\n".join(fouten))
    subprocess.run(["git","diff","--check",basis,boom,"--"],cwd=ROOT,check=True)
    subprocess.run([sys.executable,"organisatie/controle/check.py",basis,boom],cwd=ROOT,check=True)
    print("GEZIEN padcontrole akkoord",basis,boom)


if __name__ == "__main__":
    main()
