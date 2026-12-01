import json,subprocess,urllib.parse,time,sys
out=open(sys.argv[1],"w"); out.write("term\tid\tdownloads\tprints\tlikes\tcreated\tuser\tname\n")
for t in sys.argv[2:]:
  for off in range(0,300,50):
    u="https://makerworld.com/api/v1/search-service/select/design2?"+urllib.parse.urlencode({"keyword":t,"limit":50,"offset":off})
    r=subprocess.run(["curl","-s","--max-time","30","-A","Mozilla/5.0",u],capture_output=True,text=True).stdout
    try: d=json.loads(r)
    except Exception: print("fout",t,r[:100],file=sys.stderr); break
    if off==0: print(t,"totaal",d.get("total"),file=sys.stderr,flush=True)
    if not d.get("hits"): break
    for h in d["hits"]:
      out.write("\t".join(map(str,[t,h.get("id"),h.get("downloadCount"),h.get("printCount"),h.get("likeCount"),str(h.get("createTime"))[:10],(h.get("designCreator") or {}).get("name"),(h.get("title") or "")[:80].replace("\t"," ")]))+"\n")
    time.sleep(0.4)
