import json,subprocess,sys,time
seen={}
terms=["a1 mini version","a1 mini split","split version","split for smaller printer","small bed version","180mm bed","fits a1 mini","ender 3 split","split remix","sliced into parts","split into parts","mini printer version"]
for paid in ["free","paid"]:
  for t in terms:
    for off in [0,30,60,90,120,150]:
      Q='{ searchPrints2(query:"%s", limit:30, offset:%d, paid:%s){ totalCount items{ id name downloadCount likesCount makesCount datePublished price license{ name } category{ path{ name } } remixParents{ id } user{ publicUsername } } } }'%(t,off,paid)
      for k in range(5):
        r=subprocess.run(["curl","-s","--max-time","40","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":Q})],capture_output=True,text=True).stdout
        try: s=json.loads(r)["data"]["searchPrints2"]; break
        except Exception: time.sleep(20)
      else: continue
      if off==0: print(paid,t,s["totalCount"],file=sys.stderr,flush=True)
      for i in s["items"]: i["_paid"]=paid; i.setdefault("_t",t); seen.setdefault(i["id"],i)
      time.sleep(2)
      if len(s["items"])<30: break
json.dump(list(seen.values()),open("split.json","w")); print(len(seen))
import json,subprocess,sys,time
seen=json.load(open("split.json")); seen={i["id"]:i for i in seen}
for t in ["split","a1 mini","a1mini","smaller bed","in parts","segmented"]:
  off=0
  while True:
    Q='{ searchPrints2(query:"%s", limit:100, offset:%d, paid:free){ totalCount items{ id name downloadCount likesCount makesCount datePublished price license{ name } category{ path{ name } } remixParents{ id } user{ publicUsername } } } }'%(t,off)
    for k in range(5):
      r=subprocess.run(["curl","-s","--max-time","60","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":Q})],capture_output=True,text=True).stdout
      try: s=json.loads(r)["data"]["searchPrints2"]; break
      except Exception: time.sleep(20)
    else: break
    for i in s["items"]: i["_paid"]="free"; i.setdefault("_t",t); seen.setdefault(i["id"],i)
    off+=100; time.sleep(1.5)
    if len(s["items"])<100: break
  print(t,off,len(seen),file=sys.stderr,flush=True)
json.dump(list(seen.values()),open("split2.json","w")); print(len(seen))
import json,re,statistics as st,collections
d=json.load(open("split2.json"))
A=re.compile(r"a1\s?-?mini",re.I)
Av=re.compile(r"version|split|fit|edition|remix|size|scaled|for|compatible|cut|parts",re.I)
B=re.compile(r"split\s*(version|remix|for|into|in\s*\d|\d|parts?|model|edition|\(|-|$)|in\s*\d+\s*(parts|pieces)|\b\d+\s*(part|piece)s?\s*split|smaller (bed|printer)|small bed|segmented (for|version|print)|\bsplit\b.*\b(bed|printer)",re.I)
X=re.compile(r"splitter|split ?ring|split.?flap|keyboard|split pin|splitting|log split|split shot|lane split|banana split|split.?pea|split jaw|ac split|split system|spliter",re.I)
fr=[i for i in d if i["_paid"]=="free"]
a=[i for i in fr if A.search(i["name"]) and Av.search(i["name"]) and not X.search(i["name"])]
b=[i for i in fr if B.search(i["name"]) and not X.search(i["name"]) and i not in a]
def stat(name,L):
  dl=[i["downloadCount"] or 0 for i in L]; y=[i["downloadCount"] or 0 for i in L if i["datePublished"][:4]=="2026"]
  rem=sum(1 for i in L if i["remixParents"])
  print(f"{name}: n={len(L)} dl samen={sum(dl)} mediaan={st.median(dl) if dl else 0} 100+={sum(x>=100 for x in dl)} 1000+={sum(x>=1000 for x in dl)} | 2026 n={len(y)} mediaan={st.median(y) if y else 0} | remix={rem}")
  cat=collections.Counter(i["category"]["path"][0]["name"] if i.get("category") and i["category"]["path"] else "?" for i in L)
  print("  cat",cat.most_common(8))
  lic=collections.Counter((i["license"] or {}).get("name","?") for i in L); print("  lic",lic.most_common(5))
  for i in sorted(L,key=lambda i:-(i["downloadCount"] or 0))[:15]:
    print("  ",i["id"],i["downloadCount"],i["makesCount"],i["datePublished"][:10],i["user"]["publicUsername"],"|",i["name"][:80],"| remix" if i["remixParents"] else "")
stat("A1 mini-versies",a); stat("gesplitst",b)
y2026=[i["downloadCount"] or 0 for i in fr if i["datePublished"][:4]=="2026"]
print("alle 5059 (zoekset) 2026 mediaan",st.median(y2026),len(y2026))
with open("set.tsv","w") as f:
  for g,L in (("a1mini",a),("gesplitst",b)):
    for i in L: f.write("\t".join([g,i["id"],str(i["downloadCount"]),str(i["makesCount"]),i["datePublished"][:10],i["user"]["publicUsername"],"remix" if i["remixParents"] else "",(i["license"] or {}).get("name",""),i["name"]])+"\n")
