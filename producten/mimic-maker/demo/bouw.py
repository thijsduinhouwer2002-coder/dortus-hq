import base64,json,subprocess
L=[('chest','Chest'),('fridge_B','Fridge'),('food_burger','Burger'),('pumpkin_orange','Pumpkin'),('keg','Keg'),('armchair','Armchair'),('book_single','Book'),('gravestone','Gravestone')]
P={n:dict(label=l,glb=base64.b64encode(open(f'd/{n}_001.glb','rb').read()).decode()) for n,l in L}
subprocess.run('npx esbuild demo.js --bundle --minify --format=esm --outfile=demo.min.js --log-level=error',shell=True,check=True)
js=open('demo.min.js').read().replace('</script','<\\/script')
open('mimic-demo.html','w').write(open('demo.css.html').read()+'<script>window.PROPS='+json.dumps(P)+'</script><script type="module">'+js+'</script></body></html>')
