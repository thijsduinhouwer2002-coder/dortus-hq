import json
VB=json.load(open("op/stripuit/film.json"))["merken"]["begin"]
P="passend"
def c(n,**k): return dict(bron=n,snelheid=P,**k)
def b(nr,kop,regel=None,**k): return {**({"nr":nr} if nr else {}),"kop":kop,**({"regel":regel} if regel else {}),**k}
L=[820,64]
W=[0,0,1920]
S=[
 dict(id="open",hoofdstuk="From solid model to moving parts",tekst="This samurai is one solid model. Now it's ten parts, with nine joints that move. I'll show you how to go from a rigged character in Blender to files for your 3D printer.",
  shots=[dict(bron="open",snelheid=1)],label={"tekst":"3D render","start":.2,"eind":"@eind-0.1"},bordje=b(None,"1 model, 10 parts, 9 joints",start="ten parts",eind="I'll show")),
 dict(id="nodig",hoofdstuk="What you need",tekst="Here's what you need. A character with two arms, two legs, and a skeleton, also called a rig. No rig yet? Mixamo can add one. This samurai is our own model. Figures with free arms and legs, like this one, work best.",
  shots=[c("skelet")],bordje=[b("01","What you need","Two arms, two legs and a rig",eind="No rig-0.2"),b("01","No rig yet?","Add one with Mixamo",start="No rig",eind="This samurai+0.3"),b("01","Works best with","A rig, and free arms and legs",start="Figures with")]),
 dict(id="installeren",hoofdstuk="Install the add-on",tekst="The tool is our own add-on, Click Joints Pro. In Preferences, open Get Extensions. Click the small arrow at the top right, and choose Install from Disk. Then pick the zip.",
  shots=[c("open",vanaf=3.6,tot=6.9),c("installeren",tot=2.3,start="In Preferences-0.2"),
   c("installeren",vanaf=2.3,tot=3.3,start="Click the small-0.3",overgang=0,kaders=[["Click the small-0.3",*W],["Click the small+0.5",560,20,1300]]),
   c("installeren",vanaf=3.3,tot=4.4,start="and choose-0.1",overgang=0,kaders=[["and choose-0.1",560,20,1300],["Then pick-0.9",560,20,1300],["Then pick-0.2",*W]]),
   c("installeren",vanaf=4.4,start="Then pick-0.2",overgang=0)],label={"tekst":"3D render","start":.3,"eind":"In Preferences-0.4"},na=1.3,bordje=[b("02","Click Joints Pro","Our own add-on",eind="In Preferences-0.2"),b("02","Install","Small arrow, top right, Install from Disk",start="In Preferences")]),
 dict(id="maat",hoofdstuk="Check the size",tekst="Now check the size. Press N, and look at Dimensions. This one is twenty five centimeters tall. That gives room for all nine joints. Aim for twenty five to thirty. Then open the Click Joints tab.",
  shots=[c("maat",tot=4.6,kaders=[[0,*W],["Press N+0.6",*W],["look at",960,170,960],["Then open-0.8",960,170,960],["Then open-0.1",*W]]),c("maat",vanaf=4.6,start="Then open-0.1")],bordje=[b("03","Check the size","25 to 30 cm tall works best",eind="Aim for-0.2"),b("03","Want it bigger?","Select the rig and press S to scale",start="Aim for")]),
 dict(id="dicht",tekst="Save your file first. Then click Check mesh. This one is watertight, so it has no holes. If yours has holes, one click on Make watertight gives you a closed copy, and keeps your original.",
  shots=[c("dicht",tot=2.6,eind_="x"),dict(bron="dicht",vanaf=2.6,start="This one is",snelheid=1)],bordje=[b("03","Save first",eind="Then click-0.2"),b("03","Check mesh","Watertight means: no holes",start="Then click",eind="If yours-0.2"),b("03","Make watertight","Works on a copy",start="If yours")]),
 dict(id="strip",hoofdstuk="Print a fit test first",tekst="For a good fit on your own printer, start with a fit test. Click Fit test, ball. You get five small joints, each with a bit more room. Click Export, print all five, and find the one that turns without wobble.",
  shots=[c("strip",kaders=[[0,*W],["You get",*W],["You get+1.5",300,190,1300]]),c("stripuit",vanaf=VB,start="Click Export-0.5",overgang=0.2)],bordje=[b("04","Fit test","Five joints, 0.10 to 0.30 mm of room",start="You get",eind="Click Export-0.3"),b("04","Export and print them","Before you make the figure",start="Click Export")]),
 dict(id="speling",tekst="Its number is your clearance. Type that in here. There's a test for hinges too.",
  shots=[c("speling",tot=4.6,kaders=[[0,*W],["Type",720,250,1200]])],bordje=b("04","Clearance","The number from your own test")),
 dict(id="knop",hoofdstuk="Make the joints",tekst="Now the fun part. Select the model, and click Figure from rig. Give Blender a moment to work.",
  shots=[c("knop",tot=1.86,kaders=[[0,*W],["Select the-0.3",*W],["Select the+0.6",720,0,1200]]),dict(bron="knop",vanaf=1.914,tot=1.933,snelheid=1,start="Figure from+0.45",overgang=0,kaders=[["Figure from",720,0,1200],["Give Blender-0.1",720,0,1200],["Give Blender+0.8",*W]])],bordje=b("05","Figure from rig","One click for the whole figure")),
 dict(id="klaar",tekst="About a minute later, there it is. Nine joints, shown apart, so you can look inside. The neck, shoulders and hips get a ball. The elbows and knees get a hinge.",
  shots=[c("knop",vanaf=2.45,kaders=None),c("deel",start="The neck-0.1")],label={"tekst":"Waiting time cut","start":0.1,"eind":"Nine joints","plek":L},bordje=[b("05","9 joints, 10 parts",eind="The neck-0.2"),b("05","Ball and hinge","Ball: neck, shoulders, hips. Hinge: elbows, knees",start="The neck")]),
 dict(id="lijst",hoofdstuk="See every joint move",tekst="Now see every joint move, before you print. Scroll down to the list. It shows how far each one can go. These elbows bend up to a hundred and thirty nine degrees.",
  shots=[c("lijst",kaders=[[0,*W],["It shows",*W],["It shows+0.9",960,540,960]])],bordje=b("06","The joint list","How far each joint can move",start="Scroll down",eind="It shows+0.4")),
 dict(id="buig",tekst="Click a part, and drag the Bend slider. And there's your movement, right on the screen.",
  na=2.0,shots=[c("buig",tot=9.4,kaders=[[0,*W],["drag the",380,120,1540]])],bordje=b("06","Bend","Try the movement on screen")),
 dict(id="export",hoofdstuk="Export and slice",tekst="Happy with it? Hide the fit test, pick STL or 3MF, and click Export. You get one file for each part, in millimeters. So here, that's ten files.",
  shots=[c("export",kaders=[[0,*W],["click Export-0.5",*W],["click Export+0.4",720,300,1200],["You get+1",720,300,1200],["So here-0.4",*W]])],bordje=[b("07","Hide the fit test","Eye icon in the list, top right",eind="pick STL-0.1"),b("07","Export","One file for each part",start="pick STL",eind="So here")]),
 dict(id="slicer",tekst="Open them in your slicer. All ten parts fit on one normal print bed. With supports, that's about a hundred and ninety grams of plastic. Smart tip: print one joint first, and feel how it moves. Then print the rest.",
  shots=[c("slicer",tot=1.95),c("slicer",vanaf=2.0,start="With supports-0.1")],label={"tekst":"Waiting time cut","start":"With supports","eind":"Smart tip-0.2","plek":L},bordje=[b("08","Slice it","PrusaSlicer, Ender-3 V2 profile",eind="With supports-0.3"),b("08","10 parts, 190 grams","PrusaSlicer estimate, with supports",start="With supports",eind="Smart tip-0.2"),b("08","Print one joint first","Then the rest",start="Smart tip")]),
 dict(id="eind",hoofdstuk="Put it together",na=5,tekst="Then put the parts together, and strike a pose. This samurai is a 3D render. Now make your own, and show us your print. The add-on is called Click Joints Pro. Get it with the link below.",
  shots=[dict(bron="open",snelheid=.8,vanaf=6.6),dict(bron={"kaart":"Click Joints Pro","regels":["Add-on for Blender 4.2 and newer","dortus.com","Link in the description"]},start="The add-on is-0.2",overgang=.6)],label={"tekst":"3D render","start":.3,"eind":"The add-on is-0.4"}),
]
for s in S:
    for x in s["shots"]:
        x.pop("eind_",None)
        if x.get("kaders",1) is None: x.pop("kaders")
json.dump(dict(beeldmap="b",overgang=.35,zwart=False,stem=dict(naam="am_michael",snelheid=.96,zinspauze=.45,uitspraak={"VRoid":"V-Roid","PrusaSlicer":"Proosa Slicer","STL":"S T L","3MF":"three M F"}),muziek=dict(aan=False),scenes=S),open("film.json","w"),indent=1,ensure_ascii=False)
