# Z2 1 dec: alle makers achter betaalde Printables-modellen, met aantal Club-leden (clubMembersCount) en Club-modellen (premiumPrintsCount).
import json,subprocess,sys,time
def q(Q):
    for t in range(6):
        r=subprocess.run(["curl","-s","--max-time","40","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":Q})],capture_output=True,text=True).stdout
        try: return json.loads(r)["data"]
        except Exception: print("retry",r[:100],file=sys.stderr,flush=True); time.sleep(30)
users={}
for order,pages in [("-likes_count",70),("-makes_count",40),("-first_publish",70)]:
    cur=None
    for p in range(pages):
        c=(',cursor:"%s"'%cur) if cur else ''
        d=q('{ morePrints(limit:30, ordering:"%s", paid:paid%s){ cursor items{ id name premium price likesCount makesCount firstPublish user{ id publicUsername clubMembersCount premiumPrintsCount followersCount dateCreated } category{ path{name} } } } }'%(order,c))
        if not d: break
        m=d["morePrints"]
        for it in m["items"]:
            u=it["user"]; e=users.setdefault(u["id"],dict(u,models=[]))
            e["models"].append({k:it[k] for k in ("id","name","premium","price","likesCount","makesCount","firstPublish")}|{"cat":"/".join(x["name"] for x in (it["category"] or {}).get("path",[]))})
        cur=m["cursor"]; print(order,p,len(users),file=sys.stderr,flush=True)
        if not m["items"] or not cur: break
        time.sleep(3)
    json.dump(users,open(sys.argv[1],"w"))
