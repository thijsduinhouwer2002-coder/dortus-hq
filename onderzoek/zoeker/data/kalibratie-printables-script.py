import json,subprocess,sys,time
seen={}
for paid in ["free","paid"]:
  for t in ["tolerance test","clearance test","print in place tolerance","tolerance gauge","fit test","calibration"]:
    for off in [0,30,60,90]:
      Q='{ searchPrints2(query:"%s", limit:30, offset:%d, paid:%s){ totalCount items{ id name downloadCount likesCount makesCount datePublished price user{ publicUsername } } } }'%(t,off,paid)
      for k in range(5):
        r=subprocess.run(["curl","-s","--max-time","40","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":Q})],capture_output=True,text=True).stdout
        try: s=json.loads(r)["data"]["searchPrints2"]; break
        except Exception: time.sleep(25)
      else: continue
      if off==0: print(paid,t,s["totalCount"],file=sys.stderr,flush=True)
      for i in s["items"]: i["_paid"]=paid; i["_t"]=t; seen[i["id"]]=i
      time.sleep(3)
      if len(s["items"])<30: break
json.dump(list(seen.values()),open("tol.json","w")); print(len(seen))
