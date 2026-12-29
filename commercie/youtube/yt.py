#!/usr/bin/env python3
"""Video's op YouTube zetten vanuit een chat, zonder dat de chat een sleutel ziet. Uitleg: LEESMIJ.md

  yt.py proef
  yt.py upload video.mp4 gegevens.json
  yt.py lijst
  yt.py status <video-id>
  yt.py miniatuur <video-id> beeld.jpg
  yt.py cijfers
  yt.py beschrijvingen
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import uuid

TAK = "youtube-antwoorden"
BASIS = os.environ.get("YT_BASIS", "origin/main")
REPO = subprocess.run(["git", "-C", os.path.dirname(os.path.abspath(__file__)), "rev-parse", "--show-toplevel"],
                      check=True, capture_output=True, text=True).stdout.strip()


def git(*a, invoer=None, env=None, mag_fout=False):
    r = subprocess.run(["git", "-C", REPO, *a], input=invoer, capture_output=True, env={**os.environ, **(env or {})})
    if r.returncode and not mag_fout:
        sys.exit("git " + a[0] + " lukte niet: " + r.stderr.decode()[-400:])
    return r.stdout.decode().strip() if not r.returncode else None


def vraag(opdracht, bestanden=None, wacht=600):
    """Zet de opdracht in een losse commit op een eigen tak. Die start de workflow en ruimt de tak op, main blijft schoon."""
    nr = time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:6]
    git("fetch", "-q", "origin", "main")
    with tempfile.TemporaryDirectory() as geheim:
        sleutel, cert = os.path.join(geheim, "k.pem"), os.path.join(geheim, "c.pem")
        subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "2", "-subj", "/CN=yt",
                        "-keyout", sleutel, "-out", cert], check=True, capture_output=True)
        with open(cert) as f:
            opdracht = {**opdracht, "certificaat": f.read()}
        verstuur(nr, opdracht, bestanden)
        a = wacht_op(nr, wacht)
        r = subprocess.run(["openssl", "cms", "-decrypt", "-inform", "PEM", "-inkey", sleutel, "-recip", cert],
                           input=a["versleuteld"].encode(), check=True, capture_output=True)
        return json.loads(r.stdout)


def verstuur(nr, opdracht, bestanden):
    with tempfile.TemporaryDirectory() as d:
        env = {"GIT_INDEX_FILE": os.path.join(d, "index")}
        git("read-tree", BASIS, env=env)
        alles = {"opdracht.json": json.dumps(opdracht, indent=1, ensure_ascii=False).encode(), **(bestanden or {})}
        for naam, inhoud in alles.items():
            blob = git("hash-object", "-w", "--stdin", invoer=inhoud)
            git("update-index", "--add", "--cacheinfo", f"100644,{blob},youtube-opdracht/{naam}", env=env)
        boom = git("write-tree", env=env)
    commit = git("commit-tree", boom, "-p", BASIS, "-m", f"YouTube-opdracht {opdracht['soort']} {nr}")
    git("push", "-q", "origin", f"{commit}:refs/heads/claude/youtube-opdracht-{nr}")


def wacht_op(nr, wacht):
    eind = time.time() + wacht
    while time.time() < eind:
        time.sleep(float(os.environ.get("YT_PAUZE", "10")))
        if git("fetch", "-q", "origin", TAK, mag_fout=True) is None:
            continue
        tekst = git("show", f"FETCH_HEAD:{nr}.json", mag_fout=True)
        if tekst:
            a = json.loads(tekst)
            if not a.get("goed"):
                sys.exit("MISLUKT: " + a.get("fout", "onbekend"))
            return a
    sys.exit(f"geen antwoord op opdracht {nr}; kijk bij Actions, workflow youtube.yml")


def stuur(adres, pad):
    """Video sturen. Valt de verbinding weg, dan vragen waar Google gebleven is en daar verder gaan."""
    totaal, vanaf = os.path.getsize(pad), 0
    for poging in range(8):
        try:
            with open(pad, "rb") as f:
                f.seek(vanaf)
                kop = {"Content-Type": "video/mp4", "Content-Length": str(totaal - vanaf)}
                if vanaf:
                    kop["Content-Range"] = f"bytes {vanaf}-{totaal - 1}/{totaal}"
                r = urllib.request.Request(adres, data=f, headers=kop, method="PUT")
                with urllib.request.urlopen(r, timeout=900) as a:
                    return json.loads(a.read())
        except urllib.error.HTTPError as e:
            if e.code not in (308, 500, 502, 503, 504):
                sys.exit(f"MISLUKT: Google weigerde de video ({e.code})")
        except OSError:
            pass
        time.sleep(min(2 ** poging, 60) * float(os.environ.get("YT_PAUZE", "1")))
        try:
            r = urllib.request.Request(adres, data=b"", method="PUT",
                                       headers={"Content-Range": f"bytes */{totaal}", "Content-Length": "0"})
            with urllib.request.urlopen(r, timeout=60) as a:
                return json.loads(a.read())
        except urllib.error.HTTPError as e:
            if e.code == 308:
                bereik = e.headers.get("Range")
                vanaf = int(bereik.rsplit("-", 1)[1]) + 1 if bereik else 0
        except OSError:
            pass
    sys.exit("MISLUKT: uploaden lukte na 8 pogingen niet. Kijk in YouTube Studio voor je het opnieuw doet.")


def upload(pad, gegevens):
    with open(gegevens) as f:
        o = json.load(f)
    adres = vraag({**o, "soort": "upload", "grootte": os.path.getsize(pad)})["uploadadres"]
    v = stuur(adres, pad)
    return {"video": v["id"], "stand": v["status"]["privacyStatus"], "gepland": v["status"].get("publishAt"),
            "adres": "https://youtu.be/" + v["id"]}


def main(a):
    if a[:1] == ["proef"]:
        u = vraag({"soort": "proef"})
    elif a[:1] == ["upload"] and len(a) == 3:
        u = upload(a[1], a[2])
    elif a[:1] == ["status"] and len(a) == 2 and re.fullmatch(r"[\w-]{11}", a[1]):
        u = vraag({"soort": "status", "video": a[1]})
    elif a[:1] == ["miniatuur"] and len(a) == 3 and re.fullmatch(r"[\w-]{11}", a[1]):
        with open(a[2], "rb") as f:
            u = vraag({"soort": "miniatuur", "video": a[1]}, {"miniatuur.jpg": f.read()})
    elif a[:1] == ["lijst"]:
        u = vraag({"soort": "lijst"})
    elif a[:1] == ["cijfers"]:
        u = vraag({"soort": "cijfers"})
    elif a[:1] == ["beschrijvingen"]:
        u = vraag({"soort": "beschrijvingen"})
    else:
        sys.exit(__doc__)
    print(json.dumps(u, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
