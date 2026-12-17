"""Controleer YouTube-teksten in git. Een profiel of gekoppelde video vereist apart openbaar bewijs."""
import re
import subprocess
import sys

def git(*args):
    return subprocess.check_output(["git", *args], text=True)

ref = sys.argv[1] if len(sys.argv)>1 else "HEAD"
folder = "commercie/filmpjes/week-1218"
files = [f for f in git("ls-tree","-r","--name-only",ref,folder).splitlines() if f.endswith("/yt.txt")]
if not files:
    raise SystemExit("Geen teksten gevonden. Controleer de revisie en map.")
links = hints = 0
for f in files:
    copy = git("show",ref+":"+f)
    urls = re.findall(r"https?://[^\s]+?utm_source=[^\s]+",copy,re.I)
    hint = bool(re.search(r"\b(profile|bio|related video|channel links?)\b",copy,re.I))
    links += bool(urls)
    hints += hint
    print(f.split("/")[-2],len(urls),"meetlinks", "route genoemd" if hint else "route handmatig controleren")
print("GEZIEN",len(files),"teksten,",links,"met meetlink,",hints,"met mogelijke route in de tekst")
