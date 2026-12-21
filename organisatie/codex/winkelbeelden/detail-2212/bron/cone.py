from botsing import *
s=np.array([-31.7475,.6491,233.4825])
to=load('torso',([-50,-25,210],[-5,30,258]));ua=load('left_upper_arm')
for g in(20,15,0):
    for ph in(range(0,360,45) if g else [0]):
        p=np.radians(ph);print(g,ph,test(ua,to,s,[0,np.cos(p),np.sin(p)],g,R=20,n=700),flush=True)
