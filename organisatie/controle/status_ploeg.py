"""Status ploeg: per agent wie werkt, wie wacht en wie stilligt. Schrijft de tekst van issue STATUS_ISSUE
(geen commit, dus geen ruis). Draait elk half uur in .github/workflows/status-ploeg.yml (idee: het
'agent-kantoortje' van TikTok, 7 dec; Thijs zag niet dat agents stillagen)."""
import json, os, re, subprocess, sys, datetime as dt
from zoneinfo import ZoneInfo
REPO = "thijsduinhouwer2002-coder/dortus-hq"
STATUS_ISSUE = 1028
AGENTS = [("Bram", "bram"), ("Productbouwer", "productbouwer"), ("Verspreider", "verspreider"),
          ("Regisseur", "regisseur"), ("Beeldmaker", "beeldmaker"), ("Vindbaar", "vindbaar"),
          ("Daan en Lotte (keuren)", "daan")]
NL = ZoneInfo("Europe/Amsterdam")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")

def api(path, method="GET", data=None):
    cmd = ["curl", "-s", "-X", method, "-H", "Accept: application/vnd.github+json"]
    if TOKEN:
        cmd += ["-H", f"Authorization: Bearer {TOKEN}"]
    if data is not None:
        cmd += ["-H", "Content-Type: application/json", "-d", json.dumps(data)]
    out = subprocess.run(cmd + [f"https://api.github.com/repos/{REPO}/{path}"], capture_output=True, text=True).stdout
    return json.loads(out or "null")

def t(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))

nu = dt.datetime.now(dt.timezone.utc)
open_issues = [i for i in api("issues?state=open&per_page=100") if "pull_request" not in i]
closed = [i for i in api("issues?state=closed&per_page=60&sort=updated") if "pull_request" not in i]
regels = []
stil = []
for naam, label in AGENTS:
    mijn = sorted([i for i in open_issues if label in [l["name"] for l in i["labels"]]], key=lambda i: i["number"])
    klaar = [i for i in closed if label in [l["name"] for l in i["labels"]] and i.get("closed_at") and (nu - t(i["closed_at"])).total_seconds() < 86400]
    bezig = None
    for i in mijn:
        cs = api(f"issues/{i['number']}/comments?per_page=100") or []
        laatste_bezig = [c for c in cs if c["body"].lstrip().startswith("BEZIG")]
        if laatste_bezig:
            lb = laatste_bezig[-1]
            na = [c for c in cs if t(c["created_at"]) > t(lb["created_at"]) and "KLAAR" in c["body"]]
            if not na and (nu - t(lb["created_at"])).total_seconds() < 90 * 60:
                bezig = (i, t(lb["created_at"]))
                break
    if bezig:
        i, sinds = bezig
        toestand = f"🟢 werkt aan #{i['number']} sinds {sinds.astimezone(NL):%H:%M}"
    elif mijn:
        toestand = f"🟡 heeft werk (#{mijn[0]['number']}), wacht op volgende run"
    else:
        toestand = "🔴 geen open taak (pakt zelf uit voorraad bij volgende run)"
        stil.append(naam)
    vr = f"organisatie/voorraad/{label}.md"
    voorraad = sum(1 for l in open(vr) if l.startswith("- ")) if os.path.exists(vr) else None
    regels.append(f"| {naam} | {toestand} | {len(mijn)} | {len(klaar)} | {'' if voorraad is None else voorraad} |")

tekst = (f"**Bijgewerkt {nu.astimezone(NL):%a %d %b %H:%M}** (elk half uur, vanzelf)\n\n"
         "| Agent | Nu | Open taken | Klaar (24 u) | Ideeën op voorraad |\n|---|---|---|---|---|\n" + "\n".join(regels) +
         ("\n\n**Stil:** " + ", ".join(stil) if stil else "\n\nNiemand stil.") +
         "\n\nGroen = werkt nu (BEZIG zonder KLAAR, < 90 min). Geel = heeft taken, volgende run pakt ze. Rood = geen taak.")
if "--droog" in sys.argv:
    print(tekst)
else:
    r = api(f"issues/{STATUS_ISSUE}", "PATCH", {"body": tekst})
    print("bijgewerkt" if r and r.get("number") == STATUS_ISSUE else f"FOUT {r}")
