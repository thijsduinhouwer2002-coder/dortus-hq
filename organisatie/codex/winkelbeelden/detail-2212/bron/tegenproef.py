from botsing import *
s=np.array([-31.7475,.6491,233.4825])
to=load('torso',([-50,-25,210],[-5,30,258]));ua=load('left_upper_arm')

for g,ph in((35,0),(35,180),(45,90)):
    p=np.radians(ph);print('controle',g,ph,test(ua,to,s,[0,np.cos(p),np.sin(p)],g,R=20,n=500),flush=True)
print('controle schuif 2 mm',test((ua[0]+[2,0,0],ua[1]),to,s,[0,1,0],0,R=20,n=500),flush=True)
th=load('left_thigh');sn=load('left_shin');k=np.array([-10.6,-.7605,97.179])
print('knie 150',test(sn,th,k,[1,0,0],-150,n=500))
print('knie -20',test(sn,th,k,[1,0,0],20,n=500))
