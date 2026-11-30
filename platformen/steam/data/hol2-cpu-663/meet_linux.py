import os, subprocess, time, statistics, sys
G=os.path.expanduser("~/gd/Godot_v4.3-stable_linux.x86_64"); TICK=os.sysconf("SC_CLK_TCK")
P={"proef":"/home/claude/dortus-hq/producten/steam-hol/godot","voor":"/home/claude/voor/producten/steam-hol/godot"}
R=int(sys.argv[1]) if len(sys.argv)>1 else 3; M=float(sys.argv[2]) if len(sys.argv)>2 else 25
H=sys.argv[3].split(",") if len(sys.argv)>3 else ["120","216"]
ST=[]
for h in H:
  ST += [("voor",h),("proef",h),("proef_b",h)]
def cpu(pid):
  v=open(f"/proc/{pid}/stat").read().rsplit(")",1)[1].split(); return (int(v[11])+int(v[12]))/TICK
uit={}
for r in range(R):
  for k,h in ST:
    p=subprocess.Popen([G,"--path",P[k.split("_")[0]],"--rendering-driver","opengl3","res://hol2/hol2.tscn","--","hoogte="+h,"fps=12","zaad=5"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    time.sleep(12); c1,t1=cpu(p.pid),time.time(); time.sleep(M); c2,t2=cpu(p.pid),time.time(); p.kill(); p.wait()
    uit.setdefault(f"{k}{h}",[]).append(round((c2-c1)*10/(t2-t1),3)); print(r,k,h,uit[f"{k}{h}"][-1],flush=True)
for k,v in uit.items(): print(k,v,round(statistics.mean(v),3))
