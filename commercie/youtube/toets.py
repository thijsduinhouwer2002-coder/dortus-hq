#!/usr/bin/env python3
"""Toets zonder Google: een nagemaakte Google-server, een losse kloon en de echte stappen uit de workflow.
Gebruik: python3 commercie/youtube/toets.py"""
import http.server
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
from urllib.parse import parse_qs, urlparse

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HIER))
G = {"kanaal": "UCTspMNCOwnBkGT2LZ7tB2dg", "videos": [], "stuk": 0, "bytes": b"", "meta": None, "mini": 0}


class Google(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def uit(self, code, d=None, **kop):
        b = json.dumps(d or {}).encode()
        self.send_response(code)
        for k, v in kop.items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def lees(self):
        return self.rfile.read(int(self.headers.get("Content-Length", 0)))

    def do_GET(self):
        u = urlparse(self.path)
        if self.headers.get("Authorization") != "Bearer kort":
            return self.uit(401)
        if u.path.endswith("/channels"):
            return self.uit(200, {"items": [{"id": G["kanaal"], "snippet": {"customUrl": "@dortusapps"}, "statistics": {
                "videoCount": "3"}, "contentDetails": {"relatedPlaylists": {"uploads": "UU"}}}]})
        if u.path.endswith("/playlistItems"):
            return self.uit(200, {"items": [{"snippet": {"title": t}, "contentDetails": {"videoId": t}}
                                            for t in G["videos"]]})
        if u.path.endswith("/videos"):
            return self.uit(200, {"items": [{"id": i, "snippet": {"title": i}, "status": {
                "privacyStatus": "private", "publishAt": "2099"}} for i in parse_qs(u.query)["id"][0].split(",")]})
        if u.path.endswith("/reports"):
            return self.uit(200, {"columnHeaders": [{"name": "video"}, {"name": "views"}], "rows": [["abc", 5]]})
        self.uit(404)

    def do_POST(self):
        u, b = urlparse(self.path), self.lees()
        if u.path == "/token":
            if parse_qs(b.decode())["refresh_token"] != ["GEHEIM-lang"]:
                return self.uit(400, {"error": "invalid_grant"})
            return self.uit(200, {"access_token": "kort", "scope": " ".join(
                "https://www.googleapis.com/auth/" + s for s in ("youtube.upload", "youtube.readonly"))})
        if u.path.endswith("/thumbnails/set"):
            G["mini"] = len(b)
            return self.uit(200)
        G["meta"], G["bytes"] = json.loads(b), b""
        self.uit(200, Location=f"http://127.0.0.1:{self.server.server_port}/GEHEIM-adres?" + "x" * 600)

    def do_PUT(self):
        b, bereik = self.lees(), self.headers.get("Content-Range", "")
        if bereik.startswith("bytes */"):
            return self.uit(308, **({"Range": f"bytes=0-{len(G['bytes']) - 1}"} if G["bytes"] else {}))
        if G["stuk"]:
            G["stuk"] -= 1
            G["bytes"] += b[:1000]
            return self.uit(503)
        G["bytes"] += b
        G["videos"].append(G["meta"]["snippet"]["title"])
        self.uit(201, {"id": "abcdefghijk", "status": G["meta"]["status"]})


def main():
    d = tempfile.mkdtemp()
    ver, werk = d + "/ver.git", d + "/werk"

    def sh(*a, **k):
        return subprocess.run(a, check=True, capture_output=True, text=True, **k).stdout

    sh("git", "init", "-q", "--bare", "-b", "main", ver)
    sh("git", "init", "-q", "-b", "main", werk)
    os.makedirs(werk + "/commercie/youtube")
    for n in ("yt.py", "google_kant.py"):
        with open(f"{HIER}/{n}") as f, open(f"{werk}/commercie/youtube/{n}", "w") as g:
            g.write(f.read())
    sh("git", "-C", werk, "add", ".")
    sh("git", "-C", werk, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "begin")
    sh("git", "-C", werk, "remote", "add", "origin", ver)
    sh("git", "-C", werk, "push", "-q", "origin", "main")
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Google)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    api = f"http://127.0.0.1:{srv.server_port}"
    with open(REPO + "/.github/workflows/youtube.yml") as f:
        yml = f.read()
    stap1 = re.search(r"run: (python3 .*)", yml).group(1)
    stap2 = re.sub(r"^ {10}", "", yml[yml.rindex("run: |") + 7:], flags=re.M)
    geheim = {"token": "GEHEIM-lang"}
    stop = threading.Event()

    def loper():
        """Doet wat GitHub Actions doet: elke nieuwe opdrachttak uitpakken en de twee stappen draaien."""
        n = 0
        while not stop.is_set():
            for tag in sh("git", "-C", ver, "for-each-ref", "--format=%(refname:short)",
                          "refs/heads/claude/").split():
                n += 1
                ws, tmp = f"{d}/ws{n}", f"{d}/tmp{n}"
                os.mkdir(tmp)
                sh("git", "clone", "-q", "--depth=1", "-b", tag, "file://" + ver, ws)
                env = {**os.environ, "RUNNER_TEMP": tmp, "GITHUB_REF_NAME": tag, "YT_API": api,
                       "YT_TOKEN": api + "/token", "YT_CIJFERS": api + "/reports", "YT_CLIENT_ID": "id",
                       "YT_CLIENT_SECRET": "GEHEIM-client", "YT_REFRESH_TOKEN": geheim["token"]}
                for s in (stap1, stap2):
                    subprocess.run(["bash", "-e", "-c", s], cwd=ws, env=env, check=True, capture_output=True)
            time.sleep(0.2)

    threading.Thread(target=loper, daemon=True).start()
    env = {**os.environ, "YT_PAUZE": "0.3", "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}

    def yt(*a):
        r = subprocess.run([sys.executable, werk + "/commercie/youtube/yt.py", *a], env=env, capture_output=True,
                           text=True, timeout=90)
        return r.returncode, r.stdout + r.stderr

    film, meta, beeld = d + "/v.mp4", d + "/m.json", d + "/b.jpg"
    inhoud = os.urandom(300_000)
    with open(film, "wb") as f:
        f.write(inhoud)
    with open(beeld, "wb") as f:
        f.write(b"x" * 5000)

    def schrijf(**k):
        with open(meta, "w") as f:
            json.dump({"titel": "Test", "beschrijving": "a", "computerstem_of_bewerkt": True, "stand": "prive", **k}, f)

    def zeker(naam, ok, extra=""):
        print(("goed  " if ok else "FOUT  ") + naam, "" if ok else extra)
        if not ok:
            sys.exit(1)

    c, t = yt("proef")
    zeker("proef vindt kanaal en meldt ontbrekende toestemming", c == 0 and "yt-analytics.readonly" in t, t)
    schrijf()
    G["stuk"] = 2
    c, t = yt("upload", film, meta)
    zeker("prive uploaden, ook na twee onderbrekingen, elke byte gelijk", c == 0 and G["bytes"] == inhoud, t)
    s = G["meta"]["status"]
    zeker("stand prive en vinkje computerstem mee", s["privacyStatus"] == "private" and s["containsSyntheticMedia"]
          and "publishAt" not in s, str(s))
    c, t = yt("upload", film, meta)
    zeker("zelfde titel wordt geweigerd", c and "al een video met deze titel" in t, t)
    schrijf(titel="Later", stand="gepland", tijd="2099-01-01T12:00:00+01:00")
    c, t = yt("upload", film, meta)
    zeker("plannen rekent om naar UTC en blijft tot dan prive", c == 0 and G["meta"]["status"]["publishAt"]
          == "2099-01-01T11:00:00Z" and G["meta"]["status"]["privacyStatus"] == "private", t)
    schrijf(titel="Oud", stand="gepland", tijd="2020-01-01T12:00:00Z")
    c, t = yt("upload", film, meta)
    zeker("tijd in het verleden wordt geweigerd", c and "toekomst" in t, t)
    schrijf(titel="Leeg", stand=None)
    c, t = yt("upload", film, meta)
    zeker("zonder stand gaat er niets online", c and "stand moet" in t, t)
    c, t = yt("miniatuur", "abcdefghijk", beeld)
    zeker("miniatuur", c == 0 and G["mini"] == 5000, t)
    c, t = yt("lijst")
    zeker("lijst", c == 0 and '"titel": "Later"' in t and '"gepland": "2099"' in t, t)
    c, t = yt("cijfers")
    zeker("cijfers", c == 0 and '"views": 5' in t, t)
    G["kanaal"] = "UCander"
    c, t = yt("proef")
    zeker("verkeerd kanaal wordt geweigerd", c and "verkeerd kanaal" in t, t)
    geheim["token"] = "ingetrokken"
    c, t = yt("proef")
    zeker("ingetrokken toestemming geeft duidelijke fout", c and "invalid_grant" in t, t)
    stop.set()
    alles = sh("git", "-C", ver, "log", "-p", "--all")
    zeker("geen geheim in de openbare repo", "GEHEIM" not in alles.replace((open(HIER + "/toets.py").read()), ""))
    zeker("antwoorden zijn versleuteld", "averageView" not in sh("git", "-C", ver, "log", "-p", "youtube-antwoorden")
          and '"titel"' not in sh("git", "-C", ver, "log", "-p", "youtube-antwoorden"))
    zeker("opdrachttakken opgeruimd", "claude/" not in sh("git", "-C", ver, "branch"))


if __name__ == "__main__":
    main()
