import json,subprocess,urllib.parse,time,sys
seen={}
for t in sys.argv[1:]:
  for off in range(0,2000,50):
    u="https://makerworld.com/api/v1/search-service/select/design2?"+urllib.parse.urlencode({"keyword":t,"limit":50,"offset":off})
    r=subprocess.run(["curl","-s","--max-time","30","-A","Mozilla/5.0",u],capture_output=True,text=True).stdout
    try: d=json.loads(r)
    except Exception: print("fout",t,off,r[:100],file=sys.stderr); break
    if off==0: print(t,"totaal",d.get("total"),file=sys.stderr)
    if not d.get("hits"): break
    for h in d["hits"]: seen[h["id"]]=h
    time.sleep(0.4)
json.dump(list(seen.values()),open("mw.json","w")); print(len(seen))
