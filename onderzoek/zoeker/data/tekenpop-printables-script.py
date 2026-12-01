import json,subprocess,sys,time
def q(query,var):
    for _ in range(3):
        r=subprocess.run(["curl","-s","--max-time","40","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":query,"variables":var})],capture_output=True,text=True).stdout
        try: return json.loads(r)
        except Exception: time.sleep(3)
    return {}
seen={}
terms=sys.argv[1:]
for paid in ["free","paid"]:
  for t in terms:
    for off in range(0,600,60):
      d=q("query($q:String!,$o:Int,$p:PaidEnum){ searchPrints2(query:$q, limit:60, offset:$o, paid:$p){ totalCount items{ id name downloadCount likesCount makesCount datePublished firstPublish price premium user{ publicUsername followersCount } category{ path{ name } } } } }",{"q":t,"o":off,"p":paid})
      try: s=d["data"]["searchPrints2"]
      except Exception: print(t,paid,str(d)[:200],file=sys.stderr); break
      if off==0: print(paid,t,"totaal",s["totalCount"],file=sys.stderr)
      if not s["items"]: break
      for i in s["items"]: i["_paid"]=paid; seen.setdefault(i["id"],i).setdefault("_t",set()).add(t) if False else None; seen[i["id"]]=i; i.setdefault("_ts",[]).append(t)
      time.sleep(0.8)
json.dump(list(seen.values()),open("pr.json","w"),default=list)
print(len(seen))
