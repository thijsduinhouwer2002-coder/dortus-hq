import re,subprocess,urllib.parse,json,sys,time
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36"
termen=sys.argv[1:]
alle={}
for t in termen:
    for p in range(1,6):
        u="https://superhivemarket.com/search?search%5Bq%5D="+urllib.parse.quote_plus(t)+f"&page={p}"
        h=subprocess.run(["curl","-sL","-A",UA,u],capture_output=True,text=True).stdout
        ids=[]
        for m in re.findall(r'href="/products/([^"?#]+)\?search_id=',h):
            if m not in ids: ids.append(m)
        if not ids: break
        for i in ids: alle.setdefault(i,[]).append(t)
        time.sleep(1)
    print(t,len(alle),file=sys.stderr)
json.dump(alle,open("slugs.json","w"),indent=0)
