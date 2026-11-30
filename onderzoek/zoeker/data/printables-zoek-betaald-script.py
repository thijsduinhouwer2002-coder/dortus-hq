import json,subprocess,sys
def q(query,var):
    r=subprocess.run(["curl","-s","--max-time","30","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":query,"variables":var})],capture_output=True,text=True).stdout
    return json.loads(r)
seen={}
for t in sys.argv[1:]:
  for off in range(0,300,60):
    d=q("query($q:String!,$o:Int){ searchPrints2(query:$q, limit:60, offset:$o, paid:paid){ totalCount items{ id name downloadCount likesCount makesCount datePublished price user{ publicUsername } } } }",{"q":t,"o":off})
    try: s=d["data"]["searchPrints2"]
    except Exception: print(t,str(d)[:300],file=sys.stderr); break
    if off==0: print(t,"totaal betaald",s["totalCount"],file=sys.stderr)
    if not s["items"]: break
    for i in s["items"]:
      seen[i["id"]]=(i["makesCount"],i["likesCount"],i["downloadCount"],i["price"],(i["datePublished"] or "")[:10],i["user"]["publicUsername"],i["name"][:70],i["id"])
for v in sorted(seen.values(),key=lambda x:(-(x[0] or 0),-(x[1] or 0))): print("\t".join(map(str,v)))
