import json,subprocess,re,sys
def q(query,var={}):
    for _ in range(3):
        r=subprocess.run(["curl","-s","--max-time","40","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":query,"variables":var})],capture_output=True,text=True).stdout
        try: return json.loads(r)
        except Exception: pass
    return {}
seen={}
for t in ["statue","figure","bust","dragon figure","miniature figure","character figure","fan art figure","anime figure","robot figure","knight"]:
  for off in range(0,300,60):
    d=q("query($q:String!,$o:Int){ searchPrints2(query:$q, limit:60, offset:$o){ totalCount items{ id name downloadCount likesCount makesCount commentCount datePublished user{ publicUsername } } } }",{"q":t,"o":off})
    try: s=d["data"]["searchPrints2"]
    except Exception: print(t,str(d)[:200],file=sys.stderr); break
    if off==0: print(t,"totaal",s["totalCount"],file=sys.stderr)
    if not s["items"]: break
    for i in s["items"]: seen[i["id"]]=i
art=re.compile(r"articulat|flexi|poseable|posable|movable|moveable|jointed|print.in.place|\bpip\b|action figure",re.I)
items=list(seen.values())
json.dump(items,open("items.json","w"))
static=[i for i in items if not art.search(i["name"])]
artic=[i for i in items if art.search(i["name"])]
print("totaal uniek",len(items),"statisch",len(static),"beweegbaar in naam",len(artic),file=sys.stderr)
