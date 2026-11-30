# Z2 30 nov: deel 1 leest productpaginas (slugs.json), deel 2 onderaan haalt de slugs uit /categories/3d-printable/browse
import re,subprocess,json,time,html
from concurrent.futures import ThreadPoolExecutor
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36"
slugs=json.load(open("slugs.json"))
def get(s):
    h=subprocess.run(["curl","-sL","-A",UA,"https://superhivemarket.com/products/"+s],capture_output=True,text=True).stdout
    def lab(l):
        m=re.search(r'product-info-label[^>]*>\s*'+l+r'\s*</td>\s*<td class="product-info-data[^"]*">(.*?)</td>',h,re.S)
        return re.sub(r'<[^>]+>','',m.group(1)).strip() if m else None
    t=re.search(r'og:title" content="([^"]*)',h); d=re.search(r'og:description" content="([^"]*)',h)
    pr=re.search(r'"price":(\d+)',h); r=re.search(r'(\d+) ratings?',h)
    cat=re.search(r'href="/categories/([a-z\-]+)"',h)
    cr=re.search(r'href="/creators/([^"?]+)"',h)
    time.sleep(0.5)
    return dict(slug=s,titel=html.unescape(t.group(1)) if t else None,besch=html.unescape(d.group(1))[:300] if d else None,
      prijs=int(pr.group(1))/100 if pr else None,sales=lab("Sales"),pub=lab("Published"),ratings=int(r.group(1)) if r else 0,
      cat=cat.group(1) if cat else None,maker=cr.group(1) if cr else None,termen=slugs[s])
with ThreadPoolExecutor(4) as ex, open("producten.jsonl","w") as out:
    for rec in ex.map(get,list(slugs)):
        out.write(json.dumps(rec)+"\n")
import re,subprocess,json
from concurrent.futures import ThreadPoolExecutor
UA="Mozilla/5.0 (X11; Linux x86_64) Chrome/124"
def page(p):
    h=subprocess.run(["curl","-sL","-A",UA,f"https://superhivemarket.com/categories/3d-printable/browse?page={p}"],capture_output=True,text=True).stdout
    out=[]
    for m in re.findall(r'href="/products/([^"?#]+)',h):
        if m not in out: out.append(m)
    return out
with ThreadPoolExecutor(4) as ex: res=list(ex.map(page,range(1,68)))
s=[]
for r in res:
    for x in r:
        if x not in s: s.append(x)
print(len(s))
json.dump({x:["cat3dp"] for x in s},open("slugs.json","w"))
