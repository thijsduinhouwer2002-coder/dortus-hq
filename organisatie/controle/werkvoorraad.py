"""Werkvoorraad per agent: wie heeft minder dan 2 open issues? De hoofdchat draait dit elke ronde
en maakt meteen issues bij voor wie onder de 2 zit (Thijs 7 dec: niemand zonder werk)."""
import json, urllib.request
AGENTS = ["bram", "productbouwer", "verspreider", "regisseur", "beeldmaker", "vindbaar"]
MIN = 2
url = "https://api.github.com/repos/thijsduinhouwer2002-coder/dortus-hq/issues?state=open&per_page=100"
import subprocess
data = json.loads(subprocess.run(["curl", "-s", "-H", "Cache-Control: no-cache", url], capture_output=True, text=True).stdout)
tekort = []
for a in AGENTS:
    n = [i["number"] for i in data if "pull_request" not in i and a in [l["name"] for l in i["labels"]]]
    print(f"{a:14} {len(n)} open {n}")
    if len(n) < MIN:
        tekort.append(a)
import os
for a in AGENTS:
    f=f"organisatie/voorraad/{a}.md"
    k=sum(1 for l in open(f) if l.startswith("- ")) if os.path.exists(f) else 0
    print(f"voorraad {a:14} {k} ideeen" + ("  <- AANVULLEN" if k<3 else ""))
print("TEKORT: " + (", ".join(tekort) if tekort else "niemand"))
