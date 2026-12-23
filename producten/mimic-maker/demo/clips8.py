import sys; sys.argv=['x','niks','0','0','1','still']
exec(open('/home/user/m/t/film.py').read().split("if SC=='kist':")[0])
world((.10,.10,.2),.8); room(3,2,5); r=mimic('trunk_large_B',(0,0,0),-14,3.0,seed=3)
warm((-5,-4,5),600,.6); warm((5,-5,4),350,.6,(1,.8,.6)); warm((0,3,5),300,.4,(.5,.4,1))
camkey([(0,(-1.2,-9.6,2.6),(0,0,1.55),40)])
sc.render.resolution_x,sc.render.resolution_y=640,480
for c,t in (('Disguise',0),('Wake',.55),('Idle',.2),('Hop',.5),('Chomp',.40),('Hurt',.2),('Hide',.45),('Death',1)):
    a=clips.of_rig(r)[c]; clips.show(bpy.context,r,a); sc.frame_set(int(t*a.frame_end)); sc.render.filepath=f'still/c_{c}.jpg'; bpy.ops.render.render(write_still=True)
