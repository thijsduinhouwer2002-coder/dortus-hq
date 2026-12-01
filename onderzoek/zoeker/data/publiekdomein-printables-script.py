import json,subprocess,sys,time
def q(query,var):
    for t in range(4):
        r=subprocess.run(["curl","-s","--max-time","30","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":query,"variables":var})],capture_output=True,text=True).stdout
        try: return json.loads(r)
        except Exception: time.sleep(10)
    return {}
out=[]
for t in sys.argv[2:]:
  for paid in ["free","paid"]:
    seen={}
    for off in range(0,240,60):
      d=q("query($q:String!,$o:Int){ searchPrints2(query:$q, limit:60, offset:$o, paid:%s){ totalCount items{ id name downloadCount likesCount makesCount datePublished price user{ publicUsername } } } }"%paid,{"q":t,"o":off})
      try: s=d["data"]["searchPrints2"]
      except Exception: print(t,str(d)[:200],file=sys.stderr); break
      if off==0: print(t,paid,"totaal",s["totalCount"],file=sys.stderr,flush=True)
      if not s["items"]: break
      for i in s["items"]: seen[i["id"]]=i
      if len(s["items"])<60: break
    for i in seen.values():
      out.append([t,paid,i["id"],i["downloadCount"],i["makesCount"],i["likesCount"],i["price"],(i["datePublished"] or "")[:10],i["user"]["publicUsername"],i["name"][:80]])
with open(sys.argv[1],"w") as f:
  f.write("term\tpaid\tid\tdownloads\tmakes\tlikes\tprice\tdate\tuser\tname\n")
  for r in out: f.write("\t".join(map(str,r))+"\n")
