import json,subprocess,sys,time
out=[];cur=None
for page in range(80):
    c=(',cursor:"%s"'%cur) if cur else ''
    Q='{ morePrints(limit:30, ordering:"-makes_count", paid:paid%s){ cursor items{ id name makesCount likesCount price datePublished user{ publicUsername } category{ path{name} } } } }'%c
    for t in range(6):
        r=subprocess.run(["curl","-s","--max-time","40","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":Q})],capture_output=True,text=True).stdout
        try: m=json.loads(r)["data"]["morePrints"]; break
        except Exception: print("retry",r[:100],file=sys.stderr,flush=True); time.sleep(30)
    else: break
    out+=m["items"]; cur=m["cursor"]
    json.dump(out,open(sys.argv[1],"w")); print(len(out),out[-1]["makesCount"],file=sys.stderr,flush=True)
    if not m["items"] or not cur or out[-1]["makesCount"]==0: break
    time.sleep(4)
