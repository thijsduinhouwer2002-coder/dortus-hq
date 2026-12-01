import json,subprocess,sys
def q(query,var):
    for _ in range(3):
        r=subprocess.run(["curl","-s","--max-time","40","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":query,"variables":var})],capture_output=True,text=True).stdout
        try: return json.loads(r)
        except Exception: pass
    return {}
seen={}
terms=["kit card","kitcard","sprue kit","model kit sprue","snap kit card","print in place kit card","gunpla style kit"]
for paid in ["free","paid"]:
  for t in terms:
    for off in range(0,1200,60):
      d=q("query($q:String!,$o:Int,$p:PaidEnum){ searchPrints2(query:$q, limit:60, offset:$o, paid:$p){ totalCount items{ id name downloadCount likesCount makesCount datePublished price user{ publicUsername } } } }",{"q":t,"o":off,"p":paid})
      try: s=d["data"]["searchPrints2"]
      except Exception: print(t,paid,str(d)[:200],file=sys.stderr); break
      if off==0: print(paid,t,"totaal",s["totalCount"],file=sys.stderr)
      if not s["items"]: break
      for i in s["items"]: i["_paid"]=paid; i["_t"]=t; seen[i["id"]]=i
json.dump(list(seen.values()),open("pr.json","w"))
print(len(seen))
