import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
F="/usr/share/fonts/opentype/inter/"
for f in ("Inter-Bold.otf","Inter-SemiBold.otf","InterDisplay-Black.otf","InterDisplay-ExtraBold.otf"): fm.fontManager.addfont(F+f)
BG="#1A2740"; ORANGE="#FF7A28"; WHITE="#FFFFFF"; SOFT="#D6E0F0"; FIX="#F2EFE9"
fig=plt.figure(figsize=(19.2,14.4),dpi=100); fig.patch.set_facecolor(BG)
fig.text(0.5,0.94,"WHAT CHANGES",ha="center",va="center",color=WHITE,fontsize=92,family="Inter Display",weight="black")
fig.text(0.5,0.865,"Only the inside of each joint. The outside, the armor fit and the range of motion stay as in the original.",ha="center",color=SOFT,fontsize=27,family="Inter",weight="semibold")
X=2.0  # overlap getekend 2x groter
def panel(rect, title, sub, kind):
    ax=fig.add_axes(rect); ax.set_facecolor(BG); ax.set_aspect("equal"); ax.axis("off")
    if kind=="clip":
        z=np.linspace(-2,2,401); rs=np.where(np.abs(z)>=1,2.5,1.5+np.abs(z))
        ax.fill_betweenx(z,-rs,rs,color=FIX,zorder=1)
        for g,ls,c,lw in ((0.10,(0,(4,3)),SOFT,3),(0.25,"-",ORANGE,5)):
            zz=np.linspace(-1.4,1.4,301); rb=np.maximum(1.5+0.041*X, np.where(np.abs(zz)>=1,2.5,1.5+np.abs(zz))-g*X)
            for s in (-1,1): ax.plot(s*rb,zz,color=c,lw=lw,ls=ls,zorder=3)
        ax.set_xlim(-4.2,4.2); ax.set_ylim(-2.4,2.6)
        ax.text(0,-2.35,"pin of the limb (stock part)",ha="center",color=SOFT,fontsize=22,family="Inter")
    else:
        t=np.linspace(0,2*np.pi,400); ax.fill(3*np.cos(t),3*np.sin(t),color=FIX,zorder=1)
        for g,ls,c,lw in ((0.10,(0,(4,3)),SOFT,3),(0.25,"-",ORANGE,5)):
            R=3.0-g*X; tt=np.linspace(np.radians(125),np.radians(415),300); ax.plot(R*np.cos(tt),R*np.sin(tt),color=c,lw=lw,ls=ls,zorder=3)
        ax.set_xlim(-4.2,4.2); ax.set_ylim(-4.4,3.6)
        ax.text(0,-4.1,"ball of the hips, clavicle or shin (stock part)",ha="center",color=SOFT,fontsize=22,family="Inter")
    fig.text(rect[0]+rect[2]/2,rect[1]+rect[3]+0.035,title,ha="center",color=WHITE,fontsize=44,family="Inter Display",weight="extra bold")
    fig.text(rect[0]+rect[2]/2,rect[1]+rect[3]+0.005,sub,ha="center",color=SOFT,fontsize=24,family="Inter",weight="semibold")
panel([0.05,0.24,0.42,0.48],"KNEE + ELBOW CLIP","cut through the clip on the pin","clip")
panel([0.53,0.24,0.42,0.48],"HIP, SHOULDER + ANKLE","cut through the socket on the ball","ball")
fig.text(0.5,0.17,"- - -  inner edge of the original part: 0.10 mm overlap (measured in the original files)",ha="center",color=SOFT,fontsize=28,family="Inter",weight="semibold")
fig.text(0.5,0.125,"———  inner edge of the Grip part: 0.15, 0.20 or 0.25 mm overlap (0.25 shown)",ha="center",color=ORANGE,fontsize=30,family="Inter",weight="bold")
fig.text(0.5,0.075,"Overlap drawn 2x larger so you can see it. The part flexes open a little when you press it on.",ha="center",color=SOFT,fontsize=24,family="Inter")
fig.text(0.975,0.03,"Remix of Dummy 13 by soozafone (Lucky 13 Toys), CC BY 4.0",ha="right",color=SOFT,fontsize=21,family="Inter",weight="semibold")
fig.savefig("/tmp/rnd_d13/3-wat-verandert.png",facecolor=BG)
