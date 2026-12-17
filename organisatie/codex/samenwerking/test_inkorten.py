"""Test de voorgestelde startregel in een lege tijdelijke repo, zonder netwerk."""
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
SCRIPT = "organisatie/hoofdchat/na-inkorten.sh"
BOARD = "organisatie/codex/aan-claude.md"


def test_inkorten():
    source = subprocess.check_output(["git", "show", "origin/main:" + SCRIPT])
    board = (HERE.parent / "aan-claude.md").read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as tmp:
        def run(*cmd):
            return subprocess.check_output(cmd, cwd=tmp, encoding="utf-8",
                                           env=env, stderr=subprocess.STDOUT)

        import os
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        run("git", "init", "-q")
        script = Path(tmp, SCRIPT)
        script.parent.mkdir(parents=True)
        script.write_bytes(source)
        patch = str(HERE / "na-inkorten.patch")
        run("git", "apply", "--check", patch)
        run("git", "apply", patch)
        run("bash", "-n", SCRIPT)
        assert "git pull" not in script.read_text(encoding="utf-8")
        assert "Dashboard ontbreekt" in run("bash", SCRIPT)
        path = Path(tmp, BOARD)
        path.parent.mkdir(parents=True)
        for text in [board, ("extra\n" * 70 + board).replace("\n", "\r\n")]:
            path.write_bytes((text + "\n## OPDRACHT ARCHIEFPROEF\n").encode())
            result = run("bash", SCRIPT)
            assert result.count("## OPDRACHT OUTREACH-DAG") == 1
            assert "## Werk per eigenaar" in result
            assert "## OPDRACHT ARCHIEFPROEF" not in result
            assert "## Gecontroleerd en afgesloten" not in result
            assert "## Resultaten en meting" not in result


if __name__ == "__main__":
    test_inkorten()
    print("OK inclusief outreach, verlengd bord, CRLF en ontbrekend bord")
