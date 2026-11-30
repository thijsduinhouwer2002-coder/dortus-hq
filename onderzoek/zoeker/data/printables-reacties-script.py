import json,subprocess,re,sys
def q(query,var={}):
    for _ in range(3):
        r=subprocess.run(["curl","-s","--max-time","40","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":query,"variables":var})],capture_output=True,text=True).stdout
        try: return json.loads(r)
        except Exception: pass
    return {}
items=json.load(open("items.json"))
art=re.compile(r"articulat|flexi|poseable|posable|movable|moveable|jointed|print.in.place|\bpip\b|action figure",re.I)
req=re.compile(r"articulat|poseable|posable|movable|moveable|jointed|\bjoints?\b|flexi|move (the|his|her|its) (arm|leg|head)|ball joint",re.I)
static=sorted([i for i in items if not art.search(i["name"]) and (i["commentCount"] or 0)>0],key=lambda i:-(i["downloadCount"] or 0))[:150]
out=open("comments-hits.tsv","w"); tot=0; ncom=0; models_hit=0
for i in static:
    d=q('query($id:ID!){ comments(targetObjectId:$id, targetType:print, limit:500){ id text created } }',{"id":i["id"]})
    cs=(d.get("data") or {}).get("comments") or []
    ncom+=len(cs); hits=[c for c in cs if req.search(c["text"] or "")]
    if hits: models_hit+=1
    for c in hits:
        out.write("\t".join([i["id"],str(i["downloadCount"]),i["name"][:50],(c.get("created") or "")[:10],re.sub(r"\s+"," ",c["text"])[:220]])+"\n")
    tot+=len(hits)
print("modellen",len(static),"comments",ncom,"treffers",tot,"modellen met treffer",models_hit,"downloads samen",sum(i["downloadCount"] or 0 for i in static))
