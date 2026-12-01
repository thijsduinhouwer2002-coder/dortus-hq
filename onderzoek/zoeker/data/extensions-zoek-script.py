import json,re,subprocess,sys,time
d=json.load(open(sys.argv[1]));L=d.get('data',d)
pat=re.compile(r'retopo|remesh|decimat|topolog|quad|mesh clean|cleanup mesh|low.?poly|photogramm|scan|polycount|poly count|reduce|optimi[sz]',re.I)
seen=set();out=open(sys.argv[2],'w')
for e in L:
  t=e.get('name','')+' '+e.get('tagline','')
  if e.get('type')!='add-on' or not pat.search(t) or e['id'] in seen: continue
  seen.add(e['id'])
  h=subprocess.run(["curl","-sL","https://extensions.blender.org/add-ons/%s/"%e["id"].lower().replace("_","-")],capture_output=True,text=True).stdout
  txt=re.sub(r'<[^>]+>','\n',h); txt=re.sub(r'\n\s*\n+','\n',txt)
  def nxt(k):
    m=re.search(r'\n\s*'+k+r'\s*\n\s*([^\n]+)',txt); return m.group(1).strip() if m else None
  r=re.search(r'Rating\s*\n\s*\((\d+)\)',txt)
  out.write(json.dumps(dict(id=e['id'],naam=e['name'],tag=e['tagline'],downloads=nxt('Downloads'),pub=nxt('Published'),upd=nxt('Updated'),reviews=int(r.group(1)) if r else 0))+"\n");out.flush()
  time.sleep(0.3)
