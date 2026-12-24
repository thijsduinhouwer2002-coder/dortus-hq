"""D82: maakt patch A (de vijf wijzigingen) of B (demo-aanbod eruit, bovenop A) in de eigen kopie."""
import sys,glob,re
def L(p): return open(p,encoding='utf-8',newline='').read()
def S(p,t): open(p,'w',encoding='utf-8',newline='').write(t)
def r(p,oud,nieuw,n=1):
    t=L(p); c=t.count(oud)
    if c!=n: sys.exit(f'{p}: {c} keer i.p.v. {n}: {oud[:90]}')
    S(p,t.replace(oud,nieuw))
GIDS=[g.replace('\\','/') for g in sorted(glob.glob('avatar/gids/*/index.html')+glob.glob('click-joints/gids/*/index.html')) if 'Send it to us. We run Click Joints Pro' in L(g) or 'id="demo"' in L(g)]
assert len(GIDS)==13,len(GIDS)
DEMO_BTN=re.compile(r'          <a class="btn btn-(?:primary|line)" href="/click-joints/#pro-demo" data-umami-event="gids-demo"[^\n]*</a>\n')
TELLING="On six other VRoid characters, all with clothes, Pro 1.2.30 placed 8, 6, 3, 3, 2 and 0 of the 9 joints."
def A():
    # 1. de kijktest
    r('index.html',"On six others, all with clothes, it placed 8, 6, 3, 3, 2 and 0. ","On six others it placed 8, 6, 3, 3, 2 and 0. Look between the legs: a short skirt or a dress above the knee works best. A long coat, or trousers whose legs touch, usually costs you the knees and hips. ")
    c='click-joints/index.html'
    r(c,"<p>All 9 on one sample avatar. On six others, all with clothes, it placed 8, 6, 3, 3, 2 and 0. Send us yours","<p>All 9 on one sample avatar in a skirt. Two others, in a dress and a short skirt, got 8 and 6. Four in trousers or a long coat got 3, 3, 2 and 0. Send us yours")
    r(c,"""      <h3 id="no-rig" ""","""      <p class="qs-after" id="legs"><strong>Made it in VRoid? Look between the legs.</strong> A short skirt or a dress above the knee, with a clear gap between the legs, works best: those got both knees and both hips. A long coat, or trousers whose legs touch, turns both legs into one piece, and then Pro usually skips the knees and hips. You can change the outfit in VRoid Studio before you export.</p>
      <h3 id="no-rig" """)
    r(c,"On six other VRoid characters, all with clothes: 8, 6, 3, 3, 2 and 0.","On six other VRoid characters: 8, 6, 3, 3, 2 and 0.")
    KIJK='<p><strong>Will it work on yours? Look between the legs.</strong> A short skirt or a dress above the knee works best. A long coat, or trousers whose legs touch, usually costs you the knees and hips. Results vary, so check every joint before printing.</p>'
    for p in('avatar/index.html','avatar/vroid-figure/index.html'):
        r(p,'<p>Results vary by rig. Check every joint before printing.</p>',KIJK)
        r(p,TELLING,"On six other VRoid characters Pro 1.2.30 placed fewer. In a dress and a short skirt: 8 and 6, with both knees and both hips. In trousers or a long coat: 3, 3, 2 and 0.")
    k='avatar/free-kit/index.html'
    r(k,"Results vary a lot by model: on six other VRoid characters, all with clothes, it placed 8, 6, 3, 3, 2 and 0. Check every joint","Look between the legs first: a short skirt or a dress above the knee works best, like the one in this kit. A long coat, or trousers whose legs touch, usually costs you the knees and hips. Six other VRoid characters got 8, 6, 3, 3, 2 and 0 joints. Check every joint")
    r(k,"and 0 to 8 on six others with clothes.","and 0 to 8 on six other VRoid characters.")
    r('avatar/gids/vroid-vrm-to-3d-print/index.html',"<li><strong>Long skirts and coats</strong> cover the hips, so there is no room for a hip joint.</li>","<li><strong>Look between the legs.</strong> A short skirt or a dress above the knee works best. A long coat, or trousers whose legs touch, turns both legs into one piece, and then Pro usually skips the knees and hips. You can change the outfit in VRoid Studio before you export.</li>")
    for p in GIDS+['click-joints/docs/index.html','click-joints/vroid/index.html']:
        t=L(p)
        if TELLING in t: r(p,TELLING,TELLING.replace(', all with clothes,',''))
    r('click-joints/gids/ai-3d-model-poseable/index.html',"Six other VRoid characters, all with clothes, got","Six other VRoid characters got")
    r('click-joints/docs/index.html',"six characters with clothes, each at 30 cm","six characters, each at 30 cm")
    r('click-joints/merch/index.html',"on six others, all with clothes.","on six others.")
    r('click-joints/press/index.html',"on six others, all with clothes, between zero and eight","on six others between zero and eight")
    r('click-joints/press/index.html',"on six others, all with clothes;","on six others;")
    # 2. gidsen: Pro eerst, daarna gratis, demo als laatste
    for p in GIDS:
        t=L(p); m=DEMO_BTN.findall(t); assert len(m)==1,(p,len(m))
        t=t.replace(m[0],'')
        i=t.index('id="demo"'); a=t.index('<div class="cta-row"',i); b=t.index('        </div>',a)
        rij=t[a:b]; k1='<a class="btn btn-line" href="https://duinhouwer8.gumroad.com/l/click-joints-pro?'
        assert rij.count(k1)==1,(p,rij[:900])
        rij=rij.replace(k1,k1.replace('btn-line','btn-primary'))+m[0].replace('btn-primary','btn-line')
        t=t[:a]+rij+t[b:]
        v='          <p>Send it to us. We run Click Joints Pro on it in Blender'
        assert t.count(v)==1,p
        t=t.replace(v,'          <p>Look at the legs first. With a clear gap between them there is room for knee and hip joints. Where the legs touch, as in a long coat or wide trousers, Pro usually skips both. And if Pro doesn&rsquo;t work for you, you have 14 days to get your money back on Gumroad.</p>\n'+v)
        S(p,t)
    # 3. geld terug naast de koopknop
    for p in('avatar/index.html','avatar/vroid-figure/index.html'):
        r(p,'<p>Personal · One payment · Pro 1.x updates included. ','<p>Personal · One payment · 14 days to get your money back on Gumroad · Pro 1.x updates included. ')
    y='yt/index.html'
    r(y,'<p class="small vat-note">Pro: price excl. tax;','<p class="small vat-note">Pay once. If Pro doesn&rsquo;t work for you, you have 14 days to get your money back on Gumroad. Price excl. tax;')
    r(y,"Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning.\n        </p>","Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning. <a href=\"/click-joints/#yours\" data-umami-event=\"naar-werkt-het\" data-umami-event-pagina=\"yt\" data-umami-event-plek=\"boven\" style=\"color: inherit\">Will it work on your character?</a>\n        </p>")
    # 4. wie uit de gratis add-on komt
    r(c,"""      <p>Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning.</p>
      <p>Coming from""","""      <p>The free version places one joint at a time. If your character has a rig, Pro tries up to nine in one click: neck, shoulders, elbows, hips and knees, with an end stop on the hinges. Look between the legs first: with a clear gap there is room for the knees and hips. In a long coat, or trousers whose legs touch, Pro usually skips them.</p>
      <p>Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning. <a href="#yours" data-umami-event="naar-werkt-het" data-umami-event-pagina="click-joints" data-umami-event-plek="blender-landing">See what we tested</a>.</p>
      <p>Coming from""")
    # 5. de stap die ontbrak
    r(k,"""data-umami-event-pagina="free-kit">Download the kit (ZIP, 18 MB) <span class="arrow" aria-hidden="true">&rarr;</span></a>
""","""data-umami-event-pagina="free-kit">Download the kit (ZIP, 18 MB) <span class="arrow" aria-hidden="true">&rarr;</span></a>
          <a class="btn btn-line" href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=dortus-kit-knop&amp;utm_medium=free-kit&amp;utm_campaign=pro" data-umami-event="koop-gumroad-pro" data-umami-event-pagina="free-kit" data-umami-event-plek="knop-boven">Make one of your own avatar, $19</a>
""")
    r(k,"We recommend Blender 4.5 or newer. <a ","We recommend Blender 4.5 or newer. You have 14 days to get your money back on Gumroad. <a ")
    a='avatar/index.html'
    r(a,'<a href="/click-joints/docs/#first-figure" data-umami-event="beginnersgids" data-umami-event-pagina="avatar" data-umami-event-plek="hero">Beginner guide</a>','<a href="/click-joints/#install" data-umami-event="naar-gratis" data-umami-event-pagina="avatar" data-umami-event-plek="hero">Try one joint with the free version</a> <a href="/click-joints/docs/#first-figure" data-umami-event="beginnersgids" data-umami-event-pagina="avatar" data-umami-event-plek="hero">Beginner guide</a>')
    r(a,'utm_source=dortus&amp;utm_medium=avatar&amp;','utm_source=dortus-avatar&amp;utm_medium=avatar&amp;',4)
def B():
    c='click-joints/index.html'
    r(c,' Send us yours and we&rsquo;ll show you what you get, free.</p>','</p>')
    r(c,'Not sure yet? <a href="#pro-demo" data-umami-event="naar-pro-demo" data-umami-event-pagina="click-joints" data-umami-event-plek="hero">Email us your character</a> and see its joints first, free. Or <a','Not sure yet? <a href="#yours" data-umami-event="naar-werkt-het" data-umami-event-pagina="click-joints" data-umami-event-plek="hero">Check if it will work on your character</a>. Or <a')
    t=L(c); i=t.index('      <div class="box" id="pro-demo">'); j=t.index('\n      </div>\n',i)+len('\n      </div>\n')
    t=t[:i]+'''      <div class="box" id="pro-demo">
        <div>
          <h3>Not sure? Try your own character first.</h3>
          <p>Get the free version, scale your character to about 30 cm, click Check mesh, then Make watertight if it asks for it, and place one joint. You see the cut and how far it bends before you pay. It can&rsquo;t tell you how many joints Pro will place, but you have 14 days to get your money back on Gumroad.</p>
        </div>
        <a class="btn" href="#install" data-umami-event="naar-gratis" data-umami-event-pagina="click-joints" data-umami-event-plek="zelf-proberen">Get the free version</a>
      </div>
'''+t[j:]; S(c,t)
    r(c,' Still unsure? <a href="#pro-demo" data-umami-event="twijfel-demo" data-umami-event-pagina="click-joints">Send us your character</a>.</p>',' Pro doesn&rsquo;t work for you? You have 14 days to get your money back on Gumroad.</p>')
    d='click-joints/docs/index.html'
    r(d,'<a class="btn btn-line" href="/click-joints/#pro-demo" data-umami-event="gids-demo" data-umami-event-pagina="click-joints-docs">Not sure? Get a free Pro demo</a>','<a class="btn btn-line" href="/click-joints/#yours" data-umami-event="naar-werkt-het" data-umami-event-pagina="click-joints-docs" data-umami-event-plek="hero">Will Pro work on my character?</a>')
    r(d,'Want to see yours first? Send it for a <a href="/click-joints/#pro-demo" data-umami-event="results-demo" data-umami-event-pagina="click-joints-docs">free Pro demo</a>. We only show','Not sure about yours? Place one joint in it with the free version first. We only show')
    r(d,' Not sure yet? Email your rigged model to thijs@dortus.com with the subject "Pro demo". You get pictures of your own character with the joints Pro placed. Free, and your model stays yours.</dd>',' Not sure yet? Place one joint in your own character with the free version first.</dd>')
    for p in GIDS:
        t=L(p); t,n=DEMO_BTN.subn('',t); assert n==1,p
        t,n=re.subn(r'          <p>Send it to us\. We run Click Joints Pro on it in Blender[^\n]*?Free, before you buy\.( Or try the free Click Joints first: [^\n]*?)?</p>\n','          <p>Want to try before you pay? The free Click Joints places ball and pin joints in your own character, one at a time.</p>\n',t); assert n==1,(p,n)
        S(p,t)
    r('click-joints/gids/ai-3d-model-poseable/index.html','every step is a menu, a button or one key, and you can send us your model to see the result first.','every step is a menu, a button or one key.')
    r('click-joints/vroid/index.html',"""Not sure it works on yours? Send it to us for a <a href="/click-joints/#pro-demo" data-umami-event="gids-demo" data-umami-event-pagina="vroid-gids">free Pro demo</a>: we run Pro on it and send you pictures, with an honest note on which joints worked.</p>""","""Not sure it works on yours? <a href="/click-joints/#yours" data-umami-event="naar-werkt-het" data-umami-event-pagina="vroid-gids">See what we tested</a>.</p>""")
    f='click-joints/free/index.html'
    r(f,' The free Pro demo shows you yours first.</p>','</p>')
    r(f,'<a class="btn btn-line" href="/click-joints/#pro-demo" data-umami-event="gids-demo" data-umami-event-pagina="gratis-hulp">Not sure? Send us your character first</a>','<a class="btn btn-line" href="/click-joints/#yours" data-umami-event="naar-werkt-het" data-umami-event-pagina="gratis-hulp">Will Pro work on my character?</a>')
    m='click-joints/merch/index.html'; t=L(m)
    t,n=re.subn(r' *<a class="btn btn-primary" href="mailto:thijs@dortus\.com\?subject=Pro%20demo[^\n]*\n','',t); assert n==2
    k='<a class="btn btn-line" href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ'; assert t.count(k)==2,t.count(k)
    S(m,t.replace(k,k.replace('btn-line','btn-primary')))
    r(m,'<h2 id="start-title">Start free: send us your character</h2>','<h2 id="start-title">Start with your own character</h2>')
    r(m,'<p>Not sure your character works? Email us your rigged model. We run Pro on it and send you pictures of what it placed and what it skipped, with an honest note. Free, and your model stays yours. If you like what you see, get Studio and make the files yourself.</p>','<p>Look at the legs first. With a clear gap between them there is room for knee and hip joints. Where the legs touch, as in a long coat or wide trousers, Pro usually skips both. If it doesn&rsquo;t work for you, you have 14 days to get your money back on Gumroad.</p>')
    r(m,' The free Pro demo shows you on your own model before you pay.</p>','</p>')
    r('click-joints/press/index.html',' Want to show Pro on your own character? Email your rigged model and you get pictures of the joints Pro placed and what it skipped.</p>','</p>')
    for l in('click-joints/de','click-joints/es','click-joints/fr','click-joints/id','click-joints/pt','ko/click-joints'):
        p=l+'/index.html'; t=L(p); i=t.index('      <div class="box" id="pro-demo">'); j=t.index('\n      </div>\n',i)+len('\n      </div>\n'); t=t[:i]+t[j:]
        t,n=re.subn(r'<span style="display:block;margin-top:0\.6rem">[^\n]*?href="#pro-demo"[^\n]*?</span>','',t); assert n==1,p; S(p,t)
{'A':A,'B':B}[sys.argv[1]]()
