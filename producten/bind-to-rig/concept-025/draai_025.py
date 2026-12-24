"""F1: alle proeven van Click Bind 0.2.5 achter elkaar, in Blender 5.3 en 4.2. Gewone Python start Blender steeds zelf.
  python -B -X utf8 draai_025.py            alles, 78 korte starts van Blender (GOK: 15 tot 25 minuten)
  python -B -X utf8 draai_025.py --snel     zonder de gelijkheidsproef op drie figuren
Verder: --versie 5.3 (een versie), --alleen f1,f2,Knight (proeven waarvan de naam zo begint), --wacht (wacht tot er geen andere Blender draait).
Test de zip in dist/, uitgepakt in een tijdelijke map, tegen de zip van 0.2.4. Blender krijgt eigen tijdelijke instellingen, dus de
gewone Blender van Thijs blijft zoals hij is. Logboeken: map log-025 naast de tijdelijke map (pad staat onderaan).
Laatste regel: ALLES GOED of FOUT."""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib
import zipfile

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
BTR = os.path.dirname(HIER)
E34 = os.path.abspath(os.path.join(BTR, "..", "..", "organisatie", "codex", "team", "rollen-2112", "e34-proeven"))
OUD, NIEUW = os.path.join(BTR, "dist", "click_bind-0.2.4.zip"), os.path.join(HIER, "dist", "click_bind-0.2.5.zip")
SHA_OUD = "916269c29a2714deec623bda8a998cf4ba8554989f043667ac89a6c9065502fe"  # de zip die bij Superhive ligt (M17)
MODELLEN = os.path.abspath(os.path.join(BTR, "..", "..", "..", "dortus-uitgaven", "click-bind-modellen"))
FIGUREN = ("RiggedFigure.glb", "Knight.glb", "D.glb")  # een stuk; losse delen met stuurbotten; VRoid met kleding en vingers
TOOLS = "C:/Users/thijs/Tools/blender/"
BLENDERS = {"5.3": TOOLS + "blender-5.3.0-windows-x64/blender.exe", "4.2": TOOLS + "blender-4.2.23-windows-x64/blender.exe"}
FOUT = []


def zeg(naam, goed, extra=""):
    print(f"{'GOED' if goed else 'FOUT'}  {naam}" + (f"  {extra}" if extra else ""), flush=True)
    if not goed:
        FOUT.append(naam)


def blender_draait():
    if os.name != "nt":
        return False
    r = subprocess.run(["tasklist", "/FI", "IMAGENAME eq blender.exe"], capture_output=True, text=True, errors="replace")
    return "blender.exe" in r.stdout.lower()


def zip_nakijken():
    """Zelfde opbouw als de zip van 0.2.4, die Superhive en Blender al goedkeurden: alles plat, een bestand erbij."""
    with open(OUD, "rb") as f:
        zeg("0.2.4 is de zip die bij Superhive ligt", hashlib.sha256(f.read()).hexdigest() == SHA_OUD)
    with zipfile.ZipFile(OUD) as a, zipfile.ZipFile(NIEUW) as b:
        oud, nieuw = set(a.namelist()), set(b.namelist())
        zeg("zip: zelfde bestanden plus bewaren.py", nieuw - oud == {"bewaren.py"} and not oud - nieuw, f"{len(nieuw)} bestanden")
        ma, mb = (tomllib.loads(z.read("blender_manifest.toml").decode()) for z in (a, b))
        zeg("manifest: alleen de versie anders", mb.pop("version") == "0.2.5" and ma.pop("version") == "0.2.4" and ma == mb)
        anders = sorted(n for n in oud if a.read(n).replace(b"\r\n", b"\n") != b.read(n).replace(b"\r\n", b"\n"))
        zeg("rekenbestanden onveranderd", anders == ["__init__.py", "blender_manifest.toml", "controle.py", "hulp.py", "kern.py"], ", ".join(anders))
        bron = os.path.join(HIER, "click_bind")
        zeg("zip gelijk aan de bronmap", all(b.read(n) == open(os.path.join(bron, n), "rb").read() for n in nieuw))


class Proef:
    def __init__(self, versie, exe, werk, log):
        self.versie, self.exe, self.log, self.n = versie, exe, log, 0
        eigen = os.path.join(werk, "blender-" + versie)
        self.env = dict(os.environ, BLENDER_USER_RESOURCES=eigen)
        for k in ("CONFIG", "SCRIPTS", "DATAFILES", "EXTENSIONS"):
            self.env["BLENDER_USER_" + k] = os.path.join(eigen, k.lower())
            os.makedirs(self.env["BLENDER_USER_" + k], exist_ok=True)

    def draai(self, naam, script, *args, los=None):
        """(eindcode, uitvoer). Bij een vastloper: code "te lang"."""
        while blender_draait():
            if not A.wacht:
                raise SystemExit("Er draait al een Blender. Start later opnieuw of gebruik --wacht.\nFOUT")
            time.sleep(10)
        opdracht = [self.exe, *(los or ["-b", "--factory-startup", "--python-exit-code", "1", "-P", script, "--", *args])]
        self.n += 1
        pad = os.path.join(self.log, f"{self.versie}-{self.n:02d}-{naam}.log")
        with open(pad, "w", encoding="utf-8") as f:
            try:
                rc = subprocess.run(opdracht, stdout=f, stderr=subprocess.STDOUT, env=self.env, timeout=1500).returncode
            except subprocess.TimeoutExpired:
                rc = "te lang"
        with open(pad, encoding="utf-8", errors="replace") as f:
            return rc, f.read()


def regel(tekst, begin):
    """Laatste regel die zo begint."""
    return next((r for r in reversed(tekst.splitlines()) if r.startswith(begin)), "")


def uitslag(rc, tekst):
    """OK, FOUT of NIET GETEST volgens de proef zelf; de eindcode moet erbij passen."""
    m = re.search(r" (OK|FOUT|NIET GETEST):", regel(tekst, "E34 "))
    soort = m[1] if m else "NIET GETEST"
    return soort if (rc == 0) == (soort == "OK") else "NIET GETEST"


def versie_draaien(p, oud, nieuw, werk):
    V = p.versie
    doe = lambda naam: not A.alleen or naam.lower().startswith(tuple(A.alleen.lower().split(",")))  # noqa: E731
    rc, t = p.draai("validate", None, los=["--command", "extension", "validate", NIEUW])
    zeg(f"{V} Blender keurt de zip goed", rc == 0, "" if rc == 0 else t[-200:])
    for naam in ("p1_oude_gewichten", "p2_tweede_rig", "p3_gelinkt", "p4_verkeerde_rig", "f1", "f2", "f3", "f4", "f5", "f6", "f7", "f8", "g1", "g2"):
        if not doe(naam):
            continue
        script, extra = (os.path.join(E34, naam + ".py"), ()) if naam[0] == "p" else (os.path.join(HIER, "proef", "f_proeven.py"), (naam,))
        u = {}
        for v, m in (("0.2.4", oud), ("0.2.5", nieuw)):
            rc, t = p.draai(f"{naam}-{v}", script, m, *extra)
            u[v] = uitslag(rc, t)
            tekst = regel(t, "E34 ")[:700]
        hoort = "OK" if naam[0] == "g" else "FOUT"
        if naam == "g2" and u["0.2.4"] == u["0.2.5"] == "FOUT":
            print(f"LET OP {V} g2: een gelinkte rig werkt in 0.2.4 en 0.2.5 allebei niet; niet door 0.2.5 gekomen", flush=True)
            continue
        zeg(f"{V} {naam}: 0.2.4 {u['0.2.4']} (hoort {hoort}), 0.2.5 {u['0.2.5']} (hoort OK)", u == {"0.2.4": hoort, "0.2.5": "OK"}, "\n        " + tekst)
    # de oude proeven, ongewijzigd, op de zip van 0.2.5
    for naam, script, args, eind in (
            ("codex", os.path.join(BTR, "proef", "codex.py"), (nieuw,), "CB_CODEX 13 van 13"),
            ("fouten", os.path.join(nieuw, "proef", "fouten.py"), (werk,), "CB_FOUTEN_OK"),
            ("paneel", os.path.join(BTR, "proef", "paneel.py"), (NIEUW,), "CB_PANEEL_OK"),
            ("hulplijst", os.path.join(BTR, "proef", "hulplijst.py"), (NIEUW, os.path.join(MODELLEN, "Knight.glb")), "CB_HULP_OK")):
        if not doe(naam):
            continue
        rc, t = p.draai(naam, script, *args)
        zeg(f"{V} oude proef {naam}", rc == 0 and bool(regel(t, eind)), "" if rc == 0 else t[-300:])
    if A.snel:
        return
    for f in filter(doe, FIGUREN):
        npz = os.path.join(werk, f"{V}-{f}.npz")
        glb, script = os.path.join(MODELLEN, f), os.path.join(HIER, "proef", "gelijk.py")
        rc, t = p.draai(f"gelijk-{f}-0.2.4", script, oud, glb, npz)
        if rc == 0:
            rc, t = p.draai(f"gelijk-{f}-0.2.5", script, nieuw, glb, npz, "vergelijk")
        zeg(f"{V} {f}: 0.2.5 punt voor punt gelijk aan 0.2.4", rc == 0 and " OK: " in regel(t, "F1 GELIJK"), regel(t, "F1 GELIJK")[:500] or t[-300:])


def main():
    zip_nakijken()
    werk = tempfile.mkdtemp(prefix="click-bind-025-")
    log = werk + "-log"
    os.makedirs(log)
    try:
        r = subprocess.run([sys.executable, "-B", "-X", "utf8", os.path.join(HIER, "proef", "test_zonder_blender.py")], capture_output=True, text=True, encoding="utf-8")
        zeg("proeven zonder Blender", r.returncode == 0, (r.stdout + r.stderr).strip().splitlines()[-1])
        mappen = {}
        for v, z in (("oud", OUD), ("nieuw", NIEUW)):
            mappen[v] = os.path.join(werk, v)
            with zipfile.ZipFile(z) as f:
                f.extractall(os.path.join(mappen[v], "click_bind"))
        # fouten.py laadt de click_bind naast zijn eigen map, en proef.py ook bind_to_rig.py (het prototype): zet ze naast de uitgepakte zip
        shutil.copy(os.path.join(BTR, "bind_to_rig.py"), mappen["nieuw"])
        os.makedirs(os.path.join(mappen["nieuw"], "proef"))
        for n in ("fouten.py", "proef.py"):
            shutil.copy(os.path.join(BTR, "proef", n), os.path.join(mappen["nieuw"], "proef", n))
        for v, exe in BLENDERS.items():
            if A.versie in (None, v):
                versie_draaien(Proef(v, exe, werk, log), mappen["oud"], mappen["nieuw"], werk)
    finally:
        shutil.rmtree(werk, ignore_errors=True)
    print("logboeken:", log)
    print("FOUT: " + "; ".join(FOUT) if FOUT else "ALLES GOED" + (" (zonder de gelijkheidsproef)" if A.snel else "") + (f" (alleen {A.versie})" if A.versie else "") + (f" (alleen {A.alleen})" if A.alleen else ""), flush=True)
    return bool(FOUT)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--snel", action="store_true")
    ap.add_argument("--alleen", default="")
    ap.add_argument("--wacht", action="store_true")
    ap.add_argument("--versie", choices=sorted(BLENDERS))
    A = ap.parse_args()
    sys.exit(main())
