# Z2 1 dec: per Club-maker de prijzen van de lagen en het level; schrijft een TSV.
import json,subprocess,sys,time,re
u=json.load(open(sys.argv[1]))
FLEX=re.compile(r"(?i)flexi|articulat|poseable|posable|action figure|jointed|print[- ]in[- ]place|pip\b|dummy ?13|carbon ?13")
rows=[]
for x in u.values():
    if not (x["clubMembersCount"] or 0): continue
    Q='{ user(id:"%s"){ level membership { tiers{ name price } } } }'%x["id"]
    for t in range(5):
        r=subprocess.run(["curl","-s","--max-time","40","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":Q})],capture_output=True,text=True).stdout
        try: d=json.loads(r)["data"]["user"]; break
        except Exception: time.sleep(20)
    tiers=(d.get("membership") or {}).get("tiers") or []
    pr=sorted(float(t["price"]) for t in tiers)
    lic=any(re.search(r"(?i)licen|seller|merchant|commercial|sell",t["name"]) for t in tiers)
    flexmods=sum(1 for m in x["models"] if FLEX.search(m["name"]))
    prem=[m["firstPublish"][:10] for m in x["models"] if m["premium"]]
    rows.append([x["clubMembersCount"],x["premiumPrintsCount"] or 0,x["followersCount"],d.get("level"),pr[0] if pr else "",pr[-1] if pr else "",len(pr),int(lic),flexmods,len(x["models"]),min(prem) if prem else "",x["dateCreated"][:10],x["publicUsername"],x["id"],x["models"][0]["name"][:60]])
    time.sleep(1.5)
rows.sort(key=lambda r:-r[0])
with open(sys.argv[2],"w") as f:
    f.write("leden\tclubmodellen\tvolgers\tlevel\tlaagste_prijs\thoogste_prijs\taantal_lagen\tlicentielaag\tbeweegbare_modellen_in_steekproef\tmodellen_in_steekproef\teerste_clubmodel_gezien\taccount_sinds\tmaker\tid\tvoorbeeld\n")
    for r in rows: f.write("\t".join(map(str,r))+"\n")
print(len(rows))
