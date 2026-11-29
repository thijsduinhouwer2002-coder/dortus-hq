import json,subprocess,sys
def q(query,var):
    r=subprocess.run(["curl","-s","--max-time","30","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":query,"variables":var})],capture_output=True,text=True).stdout
    return json.loads(r)
for t in ["test print split model","pin connector test","pin tolerance test","tolerance test","clearance test pin","pin fit test","dowel test","split model pins","peg tolerance test","connector pin test"]:
    for order in [None]:
        d=q("query($q:String!){ searchPrints2(query:$q, limit:60, offset:0){ totalCount items{ id name downloadCount } } }",{"q":t})
        try:
            s=d["data"]["searchPrints2"]
        except Exception: print(t,d); continue
        ids=[i["id"] for i in s["items"]]
        plek=ids.index("1934261")+1 if "1934261" in ids else None
        print(f'{t!r}: totaal {s["totalCount"]}, plek ons {plek}; top3:',[ (i["name"][:45],i["downloadCount"]) for i in s["items"][:3]])
