import re,json,subprocess,time,html
t=open('top.html').read()
slugs=[]
for s in re.findall(r'href="/creator/([^"]+)"',t):
    if s not in slugs: slugs.append(s)
rows=[]
for s in slugs:
    out=subprocess.run(["curl","-s","-A","Mozilla/5.0","https://www.patreon.com/api/campaigns?filter%5Bvanity%5D="+s],capture_output=True,text=True).stdout
    try: d=json.loads(out)
    except: print("err",s); continue
    if not d.get('data'): print("leeg",s); continue
    a=d['data'][0]['attributes']
    tiers=[]
    for x in d.get('included',[]):
        if x['type']=='reward' and (x['attributes'].get('amount_cents') or 0)>0:
            ra=x['attributes']
            desc=html.unescape(re.sub('<[^>]+>',' ',ra.get('description') or '')).lower()
            title=(ra.get('title') or '')
            com=bool(re.search(r'commercial|merchant|seller|sell (the )?prints|print farm|licen[sc]e',title.lower()+' '+desc))
            tiers.append((title.strip(),ra['amount_cents']/100,com))
    blob=(a.get('creation_name') or '')+' '+(a.get('summary') or '')
    art=bool(re.search(r'articulat|flexi|print.in.place|poseable|action figure|dragon',blob.lower()))
    rows.append(dict(slug=s,name=a.get('name'),what=a.get('creation_name'),paid=a.get('paid_member_count'),all=a.get('patron_count'),since=(a.get('published_at') or '')[:10],art=art,tiers=tiers))
    time.sleep(0.8)
json.dump(rows,open('patreon-top50.json','w'),indent=1,ensure_ascii=False)
for r in rows:
    nc=sum(1 for t in r['tiers'] if t[2]); 
    print(f"{r['paid']}\t{r['name'][:28]}\t{r['since']}\tart={int(r['art'])}\tcomtiers={nc}/{len(r['tiers'])}\t{[ (t[0][:22],t[1]) for t in r['tiers']][:5]}")
