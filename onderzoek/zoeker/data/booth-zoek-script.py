import re,subprocess,json,sys,time,urllib.parse
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36"
def get(u): return subprocess.run(["curl","-sL","-A",UA,u],capture_output=True,text=True).stdout
qs=sys.argv[2:]; out=open(sys.argv[1],"w"); seen=set()
for q in qs:
    for p in (1,):
        h=get("https://booth.pm/ja/search/"+urllib.parse.quote(q)+f"?sort=wish_lists&page={p}")
        tot=re.search(r'([0-9,]+) 件',h)
        if p==1: print(q,tot.group(1) if tot else "?",file=sys.stderr)
        ids=[]
        for i in re.findall(r'data-product-id="(\d+)"',h):
            if i not in ids: ids.append(i)
        for i in ids:
            if i in seen: continue
            seen.add(i)
            try: j=json.loads(get(f"https://booth.pm/ja/items/{i}.json"))
            except Exception: continue
            out.write(json.dumps(dict(id=i,q=q,naam=j.get("name"),likes=j.get("wish_lists_count"),prijs=j.get("price"),pub=j.get("published_at"),cat=(j.get("category") or {}).get("name"),winkel=(j.get("shop") or {}).get("name")),ensure_ascii=False)+"\n"); out.flush()
            time.sleep(0.5)
