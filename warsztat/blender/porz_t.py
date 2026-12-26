from postac_t import *
import numpy as np
def porz(p,yaw,k=1,mlot=False):
    p,j=szkielet(p); W=swiat(0,0,yaw)@M.Scale(k,4); up,fw=j['up'],j['fw']; H,C,Z=j['pel'],j['ch'],j['cz']; b=Body(); G=1.22
    for n in'lr': noga(b,j,n,1.12); reka(b,j,n,G); but(b,j,n)
    b.loft([(H-up*.07,.13,.1,up),(H,.17,.125,up),(H+up*.12,.16,.12,up),(Z+up*.1,.21,.15,up),(C-up*.02,.235,.145,up),(C+up*.05,.16,.1,up),(C+up*.1,.08,.075,up)],20)
    for n in'lr': b.ball(j[n+'s'],.1,.1,.1); dlon(b,j,n)
    b.make('cialo',toon('mundur',.06),W,.014,3); q=Body()
    for n in'lr':
        for a,c,r,t0,t1 in((n+'h',n+'k',.112,.2,.85),(n+'k',n+'a',.088,-.04,.84),(n+'s',n+'e',.082,.35,.9),(n+'e',n+'w',.07,.05,.95)):
            A,B=j[a],j[c]; d=B-A; q.loft([(A+d*t0,r*.6,r*.6,d),(A+d*(t0+.08),r*1.0,r*1.05,d),(A+d*(t1-.1),r*.85,r*.9,d),(A+d*t1,r*.5,r*.5,d)],8)
        s=1 if n=='l' else -1; q.ball(j[n+'s']+up*.05+V((0,.03*s,0)),.13,.11,.09,None,8,6)
    q.loft([(H+up*.16,.185,.145,up),(Z+up*.04,.215,.17,up),(C-up*.05,.25,.175,up),(C+up*.04,.19,.13,up)],10); q.loft([(H-up*.02,.19,.145,up),(H+up*.07,.19,.145,up)],10)
    for s in(1,-1): q.ball(H+up*.02+V((0,.17*s,0))+fw*.05,.05,.04,.07,None,6,4)
    q.make('plyty',toon('plytap',.36),W,shade=False); R=rotR(j); c=j['hd']; f=lambda x,y,z:V(c)+R@V((x,y,z)); h=Body()
    h.ball(f(-.01,0,.03),.135,.115,.13,R,18,12); h.ball(f(.045,0,-.055),.085,.085,.075,R,12,8); h.limb(f(-.03,0,-.2),f(-.01,0,-.05),[(0,.07),(1,.075)]); h.make('helm',toon('helm',.11),W,.012,2)
    h=Body(); h.loft([(f(-.02,0,.115),.03,.13,(0,1,0)),(f(-.02,0,.155),.012,.1,(0,1,0))],10); h.ball(f(.1,0,-.075),.035,.045,.03,R,8,6); h.make('grzebien',toon('plytap',.36),W,shade=False)
    e=Body(); e.loft([(f(.098,-.085,.022),.006,.016,(0,1,0)),(f(.126,-.045,.02),.006,.02,(0,1,0)),(f(.134,0,.018),.006,.021,(0,1,0)),(f(.126,.045,.02),.006,.02,(0,1,0)),(f(.098,.085,.022),.006,.016,(0,1,0))],8); 
    if k>1: e.ball(C+up*(-.12)+fw*.17,.02,.05,.05)
    e.make('wizjer',MT['czerw'],W)
    w,d=j['rw'],j['rd']; o=w+d*.08; u=pr(d); g=Geo(); g.m=W; q=(d*.75+u*.66).normalized()
    if mlot:
        t=o+q*.95; g.rod(toon('trzon',.3),o-q*.35,t,.026,8); n=q.cross(V((0,1,0))); a=toon('mlot',.5)
        g.rod(a,t-n*.24,t+n*.24,.13,8); g.rod(toon('ciemny',.05),t-n*.27,t-n*.22,.145,8); g.rod(toon('ciemny',.05),t+n*.22,t+n*.27,.145,8); g.rod(MT['czerw'],t-n*.06,t+n*.06,.136,8)
    else: g.rod(toon('trzon2',.2),o-q*.12,o+q*.3,.022,8); g.rod(MT['czerw'],o+q*.3,o+q*.7,.017,8); 
    g.out()
