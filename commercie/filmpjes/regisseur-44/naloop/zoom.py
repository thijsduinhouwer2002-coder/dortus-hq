# Rustige inzoom op de echte opname: begint op beeld START met vaart (ease-out), houdt vast tot de knip op beeld EIND.
# Middelpunt = midden van de witte tekst, zodat de tekst op zijn plek blijft.
import cv2,sys,subprocess,numpy as np
src,dst,START,EIND=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); Z=float(sys.argv[5]) if len(sys.argv)>5 else 1.06
import os; RAMP=int(os.environ.get("RAMP","45"))
cap=cv2.VideoCapture(src); W=int(cap.get(3)); H=int(cap.get(4))
frames=[]
i=0; anchor=None
enc=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i',src,
  '-map','0:v','-map','1:a?','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','copy','-r','30','-movflags','+faststart',dst],stdin=subprocess.PIPE)
while True:
  ok,f=cap.read()
  if not ok: break
  if i==START:
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
    m=(g>235).astype(np.uint8); m[:, :int(W*.03)]=0; m[:, int(W*.97):]=0
    rows=np.where(m.sum(axis=1)>W*0.04)[0]
    ys=rows if len(rows) else np.array([H//2])
    cy=float(sys.argv[6]) if len(sys.argv)>6 else float(np.median(ys)); anchor=(float(os.environ.get('ANKER_X',W/2.0)),cy); print('tekstrijen',ys.min(),ys.max(),'anker y',cy)
  if START<=i<EIND:
    t=min(1.0,(i-START)/RAMP); e=1-(1-t)**3; s=1+(Z-1)*e
    ax,ay=anchor
    M=np.float32([[s,0,ax*(1-s)],[0,s,ay*(1-s)]])
    f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
  enc.stdin.write(f.tobytes()); i+=1
enc.stdin.close(); enc.wait(); print('beelden',i)
