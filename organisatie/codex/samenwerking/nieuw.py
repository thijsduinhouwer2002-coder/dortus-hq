"""Toon uitsluitend nieuwe meldingen sinds het laatst verwerkte dashboard."""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BORD = "organisatie/codex/aan-claude.md"
LOG = "organisatie/codex/van-claude.md"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True)


def main():
    tip = git("rev-parse", "origin/main").strip()
    bord = git("show", f"{tip}:{BORD}")
    match = re.search(r"sinds \[dit controlepunt\]\([^)]*/blob/([0-9a-f]{40})/", bord)
    if not match:
        raise SystemExit("Controlepunt ontbreekt. Lees het log handmatig.")
    basis = match[1]
    git("merge-base", "--is-ancestor", basis, tip)
    print("GEZIEN", basis[:8], "tot", tip[:8])
    oud = git("show", f"{basis}:{LOG}")
    nieuw = git("show", f"{tip}:{LOG}")
    if not nieuw.startswith(oud):
        raise SystemExit("Log herschreven. Controleer het volledige verschil met git diff.")
    print(nieuw[len(oud):].strip() or "Geen nieuwe meldingen in dit interval.")
    print("Gewijzigde paden buiten het dashboard en log")
    paden = git("diff", "--name-only", basis, tip, "--", "organisatie/codex",
                "commercie", "meters", "organisatie/blindtest", "organisatie/bord.md")
    print("\n".join(p for p in paden.splitlines() if p not in (BORD, LOG)) or "Geen")


if __name__ == "__main__":
    main()
