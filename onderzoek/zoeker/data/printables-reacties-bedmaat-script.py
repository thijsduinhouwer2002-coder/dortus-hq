import json,subprocess,re,sys,time
def q(query,var={}):
    for _ in range(4):
        r=subprocess.run(["curl","-s","--max-time","60","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":query,"variables":var})],capture_output=True,text=True).stdout
        try: return json.loads(r)
        except Exception: time.sleep(15)
    return {}
items={}
for t in ["helmet","lamp","vase","planter","dragon","sword","mask","bust","statue","life size","shelf","box","stand","cosplay","organizer","terrain"]:
  for off in [0,100]:
    d=q('{ searchPrints2(query:"%s", limit:100, offset:%d, paid:free){ items{ id name downloadCount commentCount datePublished } } }'%(t,off))
    for i in ((d.get("data") or {}).get("searchPrints2") or {}).get("items",[]): i["_t"]=t; items.setdefault(i["id"],i)
    time.sleep(1.5)
  print(t,len(items),file=sys.stderr,flush=True)
top=sorted([i for i in items.values() if (i["commentCount"] or 0)>0],key=lambda i:-(i["downloadCount"] or 0))[:200]
req=re.compile(r"\bsplit|smaller (bed|printer|build)|bed size|build (plate|volume|area)|print volume|too (big|large) for|doesn.?t fit|won.?t fit|does not fit|will not fit|a1 ?mini|\bmini\b.*(fit|bed)|ender ?3|180 ?mm|220 ?mm|into (parts|pieces|sections|halves)|cut (it|the model|in half)|in (two|2|half|halves) ",re.I)
out=open("reacties-split.tsv","w"); ncom=0; tot=0; mh=0
for i in top:
    d=q('query($id:ID!){ comments(targetObjectId:$id, targetType:print, limit:500){ id text created } }',{"id":i["id"]})
    cs=(d.get("data") or {}).get("comments") or []
    ncom+=len(cs); hits=[c for c in cs if req.search(c["text"] or "")]
    if hits: mh+=1
    for c in hits: out.write("\t".join([i["id"],str(i["downloadCount"]),i["_t"],i["name"][:50],(c.get("created") or "")[:10],re.sub(r"\s+"," ",c["text"])[:260]])+"\n")
    tot+=len(hits); time.sleep(0.8)
print("modellen",len(top),"reacties",ncom,"treffers",tot,"modellen met treffer",mh,"downloads",sum(i["downloadCount"] or 0 for i in top))
