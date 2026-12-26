"""Dron zwiadowczy: gotowy obrazek do gry (240 pikseli na metr), wirniki rysuje gra"""
from tlo import *; from wrogowie_t import Body
s=start(24); g=Geo(); dk=toon('ciemny',.05); a=toon('dr1',.4); b_=toon('dr2',.13); tr=toon('listwa',.7)
def bry(P,m,sub=2): b=Body(); P(b); o=b.make('d',m,M(),shade=True,sub=sub); q=o.modifiers.new('e','EDGE_SPLIT'); q.split_angle=.7; return o
bry(lambda b:b.loft([(V((-.3,0,.02)),.05,.03,(1,0,0)),(V((-.24,0,.03)),.11,.07,(1,0,0)),(V((-.05,0,.04)),.16,.095,(1,0,0)),(V((.14,0,.02)),.14,.085,(1,0,0)),(V((.27,0,-.01)),.08,.05,(1,0,0))],10),a,0)
bry(lambda b:b.loft([(V((-.2,0,-.03)),.07,.03,(1,0,0)),(V((0,0,-.06)),.1,.05,(1,0,0)),(V((.2,0,-.05)),.07,.03,(1,0,0))],10),b_,0)
for x in(-.36,.36):
    for y in(-.3,.3):
        g.rod(b_,(x*.4,y*.35,.05),(x,y,.1),.018,8); g.rod(dk,(x,y,.05),(x,y,.17),.035,12); n=24
        for k in range(n): p=[(x+cos(2*pi*q/n)*.2,y+sin(2*pi*q/n)*.2,.13) for q in(k,k+1)]; g.rod(tr,p[0],p[1],.011,5)
g.rod(dk,(.2,-.02,-.07),(.27,-.03,-.085),.07,18); g.rod(MT['czerw'],(.262,-.05,-.083),(.292,-.06,-.089),.046,18); g.rod(MT['okno'],(.29,-.075,-.07),(.297,-.077,-.071),.013,10)
[g.box(MT['czerw'],-.22+k*.07,-.158,.035,.035,.012,.012) for k in range(4)]; g.rod(dk,(-.02,0,-.1),(-.02,0,-.2),.03,10); g.rod(tr,(-.04,-.02,-.19),(.16,-.03,-.2),.013,8); [g.rod(dk,(x,y,-.06),(x*1.25,y*1.3,-.2),.01,5) for x in(-.16,.12) for y in(-.12,.12)]
g.out(); sun((-.72,.4,-.62),5.6); sun((.8,-.42,-.42),2.4)
c=cam((0,-6,1.5),(0,0,.02),50); c.data.type='ORTHO'; c.data.ortho_scale=1.3; r=bpy.context.scene.render; r.resolution_x=312; r.resolution_y=192
for o in list(D.objects):
    if o.type=='MESH': o.matrix_world=M.Rotation(rad(-22),4,'Z')@o.matrix_world
bez_swiatla(); r.filepath='w2/dr.png'; bpy.ops.render.render(write_still=True)
