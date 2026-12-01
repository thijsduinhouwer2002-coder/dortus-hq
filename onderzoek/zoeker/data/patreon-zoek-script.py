import json,subprocess,urllib.parse,sys,time
seen={}
for t in ["bjd stl","bjd 3d print","ball jointed doll","bjd","3d printed bjd","bjd files","printable doll","resin doll stl","articulated doll stl"]:
  for page in range(1,4):
    u="https://www.patreon.com/api/search?"+urllib.parse.urlencode({"q":t,"page[size]":50,"page[number]":page,"json-api-version":"1.0"})
    r=subprocess.run(["curl","-s","--max-time","30","-A","Mozilla/5.0",u],capture_output=True,text=True).stdout
    try: d=json.loads(r)
    except Exception: print("err",t,r[:100],file=sys.stderr); break
    if page==1: print(t,d.get("meta",{}),file=sys.stderr)
    if not d.get("data"): break
    for x in d["data"]: seen[x["id"]]=x["attributes"]
    time.sleep(0.5)
json.dump(seen,open("pat.json","w"))
print(len(seen))
k=list(seen.values())[0]; print(list(k.keys()))
