"""Knipt de opnames in shots: /tmp/film/beelden/ui/<naam>/000000.jpg ..."""
import json,os,shutil,glob
W='/tmp/opname/deel2/'; U='/tmp/film/beelden/ui/'
def zet(naam,fr):
    d=U+naam; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    for i,f in enumerate(fr): shutil.copyfile(f,f'{d}/{i:06d}.jpg')
    print(naam,len(fr),round(len(fr)/30,2))
B=lambda m: sorted(glob.glob(W+m+'/beelden/*.jpg'))
h=B('hoofd'); m=json.load(open(W+'hoofd/film.json'))['merken']; z,r=round(m['zoeken']*30),round(m['raakt']*30)
zet('knop',h[:z])
balk=h[z:r]; N=165          # echte beelden van het rekenen, elk even lang aangehouden (5,5 s)
zet('zoeken',[balk[i*len(balk)//N] for i in range(N)]+h[r:])
for n,x in (('installeren','inst'),('import','imp'),('controleren','controleren'),('variatie','var'),('aanpassen','aanpassen')):
    f=B(x)
    zet(n,f[5:-18] if n=='installeren' else f[9:-14] if n=='import' else f)
