import json,subprocess,urllib.parse,re
seen={}
for t in ["bjd","ball jointed doll","bjd doll","bjd body","bjd stl"]:
  for p in range(0,10):
    u="https://thangs.com/api/models/v3/search-by-text?"+urllib.parse.urlencode({"searchTerm":t,"page":p,"pageSize":50})
    r=subprocess.run(["curl","-s","--max-time","30","-A","Mozilla/5.0",u],capture_output=True,text=True).stdout
    try: d=json.loads(r)
    except: break
    if not d.get("results"): break
    for x in d["results"]: seen[x["modelId"]]=x
rx=re.compile(r"\bbjd|ball.?joint\w*\s*doll|jointed doll",re.I)
L=[x for x in seen.values() if rx.search(x["name"] or "")]
print(len(seen),"bjd in naam",len(L))
paid=[x for x in L if x.get("marketplaceInfo") or x["visibility"]!="public"]
print("betaald/leden",len(paid))
import statistics
for x in sorted(L,key=lambda x:-(x["downloadCount"] or 0))[:25]:
  mi=x.get("marketplaceInfo") or {}
  print(x["downloadCount"],x["likesCount"],x["visibility"],(mi.get("price") if isinstance(mi,dict) else mi),(x["publishedOn"] or "")[:10],x["ownerUsername"],"|",x["name"][:60])
json.dump(L,open("th-bjd.json","w"))
