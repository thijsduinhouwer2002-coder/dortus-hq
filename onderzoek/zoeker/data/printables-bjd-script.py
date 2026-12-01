import json,subprocess,sys,re
def q(query,var):
    for _ in range(3):
        r=subprocess.run(["curl","-s","--max-time","40","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":query,"variables":var})],capture_output=True,text=True).stdout
        try: return json.loads(r)
        except Exception: pass
    return {}
seen={}
terms=["bjd","ball jointed doll","ball-jointed doll","ball joint doll","jointed doll","doll body","articulated doll","resin doll","doll"]
for paid in ["free","paid"]:
  for t in terms:
    for off in range(0,600,60):
      d=q("query($q:String!,$o:Int,$p:PaidEnum){ searchPrints2(query:$q, limit:60, offset:$o, paid:$p){ totalCount items{ id name downloadCount likesCount makesCount ratingCount datePublished firstPublish price premium user{ publicUsername } } } }",{"q":t,"o":off,"p":paid})
      try: s=d["data"]["searchPrints2"]
      except Exception: print(t,paid,str(d)[:300],file=sys.stderr); break
      if off==0: print(paid,t,"totaal",s["totalCount"],file=sys.stderr)
      if not s["items"]: break
      for i in s["items"]: i["_paid"]=paid; seen[i["id"]]=i
json.dump(list(seen.values()),open("bjd.json","w"))
print(len(seen))
