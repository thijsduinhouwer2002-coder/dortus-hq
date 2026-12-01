# Z2 1 dec: haalt alle slugs uit /categories/training/browse; daarna deel 1 van superhive-categorie-script.py voor de productpaginas
import re,subprocess,json
from concurrent.futures import ThreadPoolExecutor
UA="Mozilla/5.0 (X11; Linux x86_64) Chrome/124"
def page(p):
    h=subprocess.run(["curl","-sL","-A",UA,f"https://superhivemarket.com/categories/training/browse?page={p}"],capture_output=True,text=True).stdout
    out=[]
    for m in re.findall(r'href="/products/([^"?#]+)',h):
        if m not in out: out.append(m)
    return out
with ThreadPoolExecutor(6) as ex: res=list(ex.map(page,range(1,60)))
s=[]
for r in res:
    for x in r:
        if x not in s: s.append(x)
print(len(s), [len(r) for r in res][:60])
json.dump({x:["training"] for x in s},open("slugs.json","w"))
