import subprocess
F='file:///home/user/dortus-hq/commercie/filmpjes/regisseur-31/fonts/Montserrat.ttf'
H=f'''<style>@font-face{{font-family:M;src:url({F});font-weight:100 900}}*{{margin:0;box-sizing:border-box}}body{{width:2400px;height:1200px;position:relative;font-family:M;color:#fff;overflow:hidden;background:#0a1220 url(file:///tmp/w/out/groot.png) 0 -12px no-repeat}}
.top{{position:absolute;inset:0 0 auto;height:330px;background:linear-gradient(#0a1220e6,#0a122000)}}.bot{{position:absolute;inset:auto 0 0;height:190px;background:linear-gradient(#0a122000,#0a1220 75%)}}
h1{{position:absolute;top:12px;width:100%;text-align:center;font-weight:900;font-size:118px;letter-spacing:-3px;text-shadow:0 6px 24px #000a}}h1 b{{color:#3ee58a;font-weight:900}}
.l{{position:absolute;top:1072px;width:760px;text-align:center;font-weight:800;font-size:58px;letter-spacing:-1px;text-shadow:0 4px 16px #000}}.g{{color:#3ee58a}}
svg{{position:absolute;top:610px;width:150px;height:110px;filter:drop-shadow(0 6px 14px #0009)}}
.z{{position:absolute;width:290px;height:290px;border-radius:50%;border:7px solid #3ee58a;box-shadow:0 10px 34px #000a}}.t{{position:absolute;width:290px;text-align:center;font-weight:800;font-size:44px;color:#3ee58a;text-shadow:0 3px 10px #000}}.ln{{position:absolute;height:6px;background:#3ee58a;transform-origin:0 50%}}
.k{{position:absolute;bottom:12px;font-size:25px;font-weight:600;color:#c3cedd;width:100%;text-align:center}}</style>
<div class=top></div><div class=bot></div><h1>Make your character <b>posable</b></h1>
<div class=l style="left:4px">Your 3D character</div><div class="l g" style="left:740px;width:920px">Cut into parts with joints</div><div class=l style="left:1640px">Print it, pose it</div>
{''.join(f'<svg style="left:{x}px" viewBox="0 0 150 110"><path d="M8 40H82V8L142 55L82 102V70H8Z" fill="#ffb02e"/></svg>' for x in (736,1512))}
<div class=ln style="left:996px;top:310px;width:180px"></div><div class=z style="left:712px;top:230px;background:url(file:///tmp/w/out/z_nek.png) -157px -245px/600px"></div><div class=t style="left:668px;top:530px">Ball joint</div>
<div class=ln style="left:1268px;top:832px;width:138px;transform:rotate(14deg)"></div><div class=z style="left:1395px;top:752px;background:url(file:///tmp/w/out/z_knie.png) -165px -240px/600px"></div><div class=t style="left:1690px;top:935px;width:150px">Hinge</div>
<div class=k>Click Joints Pro for Blender &nbsp;·&nbsp; 3D render, STL files have no color &nbsp;·&nbsp; Knight model by DJMaesen, CC BY 4.0, modified</div>'''
open('/tmp/w/out/t.html','w').write(H)
subprocess.run(['node','/tmp/w/scr/shot.js'],check=True)
from PIL import Image
i=Image.open('/tmp/w/out/hoofd.png').convert('RGB'); i.save('/tmp/w/out/hoofd.jpg',quality=93,subsampling=0); i.resize((390,195),1).save('/tmp/w/out/klein.png')
