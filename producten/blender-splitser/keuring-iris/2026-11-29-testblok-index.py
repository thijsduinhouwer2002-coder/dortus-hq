import json,subprocess,sys
def q(query,var={}):
    r=subprocess.run(["curl","-s","--max-time","30","https://api.printables.com/graphql/","-H","Content-Type: application/json","-d",json.dumps({"query":query,"variables":var})],capture_output=True,text=True).stdout
    return json.loads(r)
for pid in sys.argv[1:]:
    d=q('query($id:ID!){ print(id:$id){ id name datePublished downloadCount displayCount } }',{"id":pid})["data"]["print"]
    if not d: print(pid,"weg");continue
    naam=d["name"]
    s=q("query($q:String!){ searchPrints2(query:$q, limit:60, offset:0){ totalCount items{ id } } }",{"q":naam})["data"]["searchPrints2"]
    ids=[i["id"] for i in s["items"]]
    print(pid,d["datePublished"][:16],d["downloadCount"],"dl",d["displayCount"],"views |",naam[:50],"| zoek op eigen naam: plek",(ids.index(pid)+1 if pid in ids else None),"van",s["totalCount"])
