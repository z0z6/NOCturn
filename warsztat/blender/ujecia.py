import sys,time,os; from postac import *
def przekatny(g,m): g.m=m
def ulica(seed=4,x0=-14,x1=46,slupy=True):
    R=random.Random(seed); g=Geo(); dk=toon('ciemny',.05); tr=toon('listwa',.7); bt=toon('beton',.42)
    g.box(wet(),x0-60,-16,-.3,x1-x0+190,19,.3); g.box(bt,x0-60,3,-.3,x1-x0+190,60,.46); 
    for k in range(60): g.box(dk,x0-6+k*1.5,3.0,.161,.03,2.6,.004)
    g.box(tr,x0-60,2.9,-.02,x1-x0+190,.16,.185)
    plan=[(-13,10,15.5,'mur3','mur2'),(-2.2,8.6,12.2,'mur','x'),(9.4,7.4,17,'mur3','esc'),(19.6,9.5,13.5,'mur2','shop'),(31,9,16,'mur3','esc'),(42,10,13,'mur','shop')]
    for i,(x,w,h,mu,o) in enumerate(plan):
        g.m=M.Translation((x,5.6,.16)); facade(g,R,w,h,MT[mu],.42,esc=o=='esc',shop=(o in('x','shop')))
    for y,n,hh,st in((24,14,(13,24),7.5),(44,18,(20,42),8.5),(78,22,(30,64),12)):
        for k in range(n):
            w=R.uniform(.62,.95)*st; h=R.uniform(*hh); x=x0-22+k*st*1.06
            if y<40 and abs(x-6)<7: h*=.55
            if y>40 and abs(x+w/2-6-24*(y+7)/257)<9: h=R.uniform(5,9)
            g.m=M.Translation((x,y,0)); 
            if y<30: facade(g,R,w,h,MT[R.choice(['mur','mur2','mur3'])],.3,ac=False,det=0,fl=2.9)
            else:
                g.box(toon('dal',.3),0,0,0,w,10,h); m=int(w/1.3); 
                for a in range(m):
                    for b in range(int(h/2.2)):
                        if R.random()<.45: g.box(MT['okno'],.35+a*1.3,-.06,1+b*2.2,.6,.05,1.1)
                if R.random()<.6: g.rod(dk,(w/2,3,h),(w/2,3,h+R.uniform(4,11)),.16,5,.04)
            if y<40 and R.random()<.5:   # zbiornik na dachu
                a=w*.3; g.rod(dk,(a,2,h+1.4),(a,2,h+3.6),1.2,14); g.rod(tr,(a,2,h+3.6),(a,2,h+4.5),1.35,14,.05); [g.rod(dk,(a+q,2+z,h),(a+q,2+z,h+1.5),.08,5) for q in(-.8,.8) for z in(-.8,.8)]
    g.m=M()
    for x,f in((-6.5,1),(5.6,1),(17.5,1),(29,1),(40,1)): lampa(g,x,2.6,f)
    smietnik(g,-1.2,4.2); smietnik(g,8.0,4.3,.8); smietnik(g,24,4.2)
    for k in range(5 if slupy else 0): x=-9+k*12.5; g.rod(dk,(x,-3.3,0),(x,-3.3,9),.13,10);
    for k in range(4):   # przewody nad ulicą
        z=6.4+k*.42; a=[(x0+q*2.5,-3.2+k*.5,z-.5*abs(sin(q*pi/5))) for q in range(28)]; [g.rod(dk,u,v,.018,4) for u,v in zip(a,a[1:])]
    for x in(3.4,3.9,4.4,14.2,14.7,26,26.5): g.rod(dk,(x,3.1,.16),(x,3.1,1.0),.06,8); g.rod(tr,(x,3.1,.8),(x,3.1,.88),.064,8)
    # szyldy
    for x,t,z in((8.7,'HOTEL',4.6),(-2.9,'APTEKA',4.2),(30.3,'BAR',4.2)):
        h=len(t)*.78+.4; g.box(dk,x-.45,4.2,z,.9,.25,h); [g.box(tr,x+q,4.17,z-.03,.05,.3,h+.06) for q in(-.48,.43)]; [g.rod(dk,(x,4.4,z+q),(x,5.8,z+q),.04) for q in(.4,h-.4)]
        for i,c in enumerate(t): text(c,MT['okno'],(x,4.16,z+h-.6-i*.78),.82)
    g.box(dk,.1,4.75,3.75,4.6,.3,.78); text('NOCNY',MT['okno'],(2.4,4.72,4.13),.66)
    g.out()
    for x in(-5.4,6.7,18.6,30.1,41.1): snop(x,2.6,5.7,3.4)
    deszcz(6,0,520,3,(44,9,8))
RUN=lambda ph:dict(ln=.3,nk=-.18,ll=.18+.78*sin(ph),lk=.22+1.55*max(0,cos(ph+.35))**1.4,rl=.18-.78*sin(ph),rk=.22+1.55*max(0,-cos(ph+.35))**1.4,la=-.05-.95*sin(ph),le=1.35,ra=-.05+.95*sin(ph),re=1.35,tw=-.3*sin(ph),pz=.09*abs(cos(ph))**1.5,fl=-.2,fr=-.2,bl=0)
ST=dict(ln=.22,nk=-.1,la=1.0,le=.75,ra=-.5,re=.9,ll=.62,lk=.75,rl=-.42,rk=.45,tw=.35)
KEY=[(2.05,dict(ln=.5,nk=-.3,la=-.9,le=.7,ra=-1.1,re=.6,ll=.95,lk=1.5,rl=.1,rk=1.1,pz=0,bl=.3)),
 (2.22,dict(ln=.25,nk=-.1,la=1.6,le=.9,ra=1.2,re=.9,ll=1.5,lk=1.6,rl=-.6,rk=.25,pz=.35,bl=.8,fr=-.9)),
 (2.6,dict(ln=-.1,nk=.2,la=2.9,le=.7,ra=2.55,re=.8,ll=1.35,lk=1.75,rl=-.35,rk=1.5,pz=1.25,bl=1,fl=-.5,fr=-.9)),
 (2.86,dict(ln=.25,nk=.0,la=2.5,le=.35,ra=2.2,re=.5,ll=1.1,lk=1.1,rl=-.65,rk=1.0,pz=.75,bl=1,fl=-.2,fr=-.7)),
 (3.0,dict(ln=.62,nk=-.35,la=.75,le=.15,ra=1.15,re=.15,ll=1.2,lk=1.05,rl=-.95,rk=.35,pz=.05,bl=1,tw=.3)),
 (3.2,dict(ln=.7,nk=-.45,la=-.35,le=.1,ra=.35,re=.2,ll=1.32,lk=1.5,rl=-1.05,rk=.25,pz=0,bl=1,tw=.55)),
 (5.2,dict(ln=.55,nk=-.3,la=-.75,le=.15,ra=-.15,re=.45,ll=1.25,lk=1.4,rl=-1.0,rk=.3,pz=0,bl=1,tw=.45))]
KEY=[(t,{**P0,**p}) for t,p in KEY]
ease=lambda u:u*u*(3-2*u)
VX=5.1; X0=-7.6
def ruch(t):
    """czas filmu → czas akcji: po ciosie świat zwalnia"""
    return t if t<3.0 else 3.0+(t-3.0)*.16 if t<4.7 else 3.272+(t-4.7)*.8
def poza(t):
    ph=t/.62*2*pi+.9
    if t<1.93: return {**P0,**RUN(ph)}
    if t<2.05: return mixp({**P0,**RUN(1.93/.62*2*pi+.9)},KEY[0][1],(t-1.93)/.12)
    for (a,p),(b,q) in zip(KEY,KEY[1:]):
        if t<b: return mixp(p,q,ease((t-a)/(b-a)))
    return KEY[-1][1]
def px(t): return X0+VX*min(t,2.05)+(5.4*(min(t,3.0)-2.05) if t>2.05 else 0)+(1.1*(1-math.exp(-(t-3)*4)) if t>3 else 0)
XW=px(3.0)+1.3
def wrog(t):
    if t<3.0:
        u=ease(min(1,max(0,(t-1.7)/.8))); return mixp({**P0,**dict(ln=.03,la=.25,le=.5,ra=.35,re=.6)},{**P0,**dict(ln=-.12,la=1.7,le=1.1,ra=2.0,re=.9,ll=-.3,lk=.2,rl=.4,rk=.35,nk=-.1)},u),0
    u=min(1,(t-3)/.5); u=1-(1-u)**2; return mixp({**P0,**dict(ln=-.12,la=1.7,le=1.1,ra=2.0,re=.9,ll=-.3,lk=.2,rl=.4,rk=.35,nk=-.1)},{**P0,**dict(ln=-.75,nk=.5,la=1.5,le=.4,ra=2.4,re=.3,ll=.5,lk=.5,rl=1.0,rk=.6,pz=.3*sin(u*2.2),lab=.7,rab=.8)},u),1.2*u
def dynam(t):
    """postacie i efekty jednej klatki"""
    before=set(D.objects); x=px(t); p=poza(t); tips,W,j=bohater(p,x,0,0,.95 if t<2.2 else .55 if t<3.1 else .35)
    q,dx=wrog(t); organ(q,XW+dx,.05,pi,.15 if t<3 else .7,laska=True)
    organ(dict(ln=.02,la=.5,le=.9,ra=.1,re=.3),XW+3.6,1.5,pi+.25,.1); organ(dict(ln=.0,la=.15,le=.2),XW+6.4,2.2,pi-.1,.1)
    organ(dict(la=.1,le=.3),2.6,4.3,-pi/2+.5)
    if 2.62<t<3.5:   # smuga cięcia
        a=max(2.62,t-.2 if t<3 else 2.8+(t-3)*1.7); ts=np.linspace(a,min(t,3.13),22); 
        for h in(0,1):
            vs=[];
            for q_ in ts:
                P,J=szkielet(poza(q_)); w_=swiat(px(q_),0,0); n='lr'[h]; w,d=J[n+'w'],J[n+'d']; u=V((-d.z,0,d.x)); o=w+u*.035-d*.1; k=(q_-a)/(ts[-1]-a+1e-6); vs+= [w_@(o+d*.8),w_@(o+d*(.8-.5*k))]
            fd=max(0,1-(t-3.05)/.4) if t>3.05 else 1
            if fd>.05:
                me=D.meshes.new('smuga'); me.from_pydata(vs,[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(ts)-1)]); o=obj('smuga',me,D.materials['cyan' if h else 'cyanj'])
    if t>=2.98:
        R=random.Random(9); g=Geo(); c=V((XW-.1,-.05,1.35)); u=t-2.98; mt=[toon('odlam',.9),toon('ciemny',.05),MT['cyan']]
        for k in range(90):
            d=V((R.gauss(.5,.8),R.gauss(-.1,.7),R.gauss(.35,.75))).normalized(); s=R.uniform(1.5,6.5); l=c+d*(.12+s*u*(1-.6*u))+V((0,0,-4.9*u*u)); r=R.uniform(.015,.06)*(1-.5*u); l.z=max(.04,l.z); g.m=M.Translation(l)@M.Rotation(k+u*9*R.uniform(-1,1),4,d); m=mt[0 if k%5<2 else 1 if k%5<3 else 2]; g.add(m,[(r*2,0,0),(-r,r,0),(-r,-r,0),(0,0,r*.7)],[(0,1,2),(0,1,3),(1,2,3),(2,0,3)])
        g.m=M()
        if u<.2:
            for k in range(16): a=k*2*pi/16+.2; l=R.uniform(.35,.95)*(u*7+.35); g.rod(MT['cyanj'],c+V((cos(a)*.08,-.1,sin(a)*.08)),c+V((cos(a)*l,-.1,sin(a)*l)),.028*(1-u*4.5),5,.002)
        g.out(); point(c+V((-.1,-.8,.1)),260*max(0,1-u*2.6)+25,(.1,.5,1))
    if len(tips)==2: point(tips[0][1]+V((0,-.35,0)),14*p['bl'],(.1,.5,1))
    return set(D.objects)-before
def swiatla(rim=(.8,-.42,-.42),front=(-.85,.2,-.5),k=1,env=(-.72,.4,-.62),e=5.6):
    c=D.collections.new('aktorzy'); z=sun(env,e); a=sun(rim,26*k); b=sun(front,6*k); lacz(a,c); lacz(b,c); return c
def kamA(t,T):
    x=px(t)
    u=ease(min(1,max(0,(T-3.02)/1.7))); ax=x+1.5*(1-u)+.75*u; a=-.12+.95*u; r=8.2-3.1*u
    if t<2.0: ax=x+1.7
    c=V((ax,0,1.32-.1*u)); pz=1.05-.45*u; cam(c+V((sin(a)*r*-1,-cos(a)*r,pz-1.32+.1)),c+V((.0,0,.2-.2*u)),32+3*u)
def ujA(frames,fps,out,w=1280,h=544,smp=12):
    reset(); materialy(); s=setup(w,h,smp); sky(.78,.34); ulica(); ksiezyc((31,250,58),27); AK=swiatla(); bez_swiatla()
    for f in frames:
        T=f/fps; t=ruch(T); pada(t); n=dynam(t); [AK.objects.link(o) for o in n if o.type=='MESH' and o.name.split('.')[0] not in('smuga',)]; kamA(t,T); bez_swiatla(); s.render.filepath=f'{out}/{f:04d}.png'; a=time.time(); bpy.ops.render.render(write_still=True); print('KL',f,round(time.time()-a,1),flush=True)
        for o in list(n):
            d=o.data; D.objects.remove(o,do_unlink=True)
            if d and d.users==0: (D.meshes if isinstance(d,bpy.types.Mesh) else D.lights if isinstance(d,bpy.types.Light) else D.curves).remove(d)
def czysc(n):
    for o in list(n):
        d=o.data; D.objects.remove(o,do_unlink=True)
        if d and d.users==0: (D.meshes if isinstance(d,bpy.types.Mesh) else D.lights if isinstance(d,bpy.types.Light) else D.curves).remove(d)
def naprzeciw(seed=11):
    R=random.Random(seed); g=Geo()
    for x,w,h,mu,o in((-8,12,17,'mur2','x'),(4.4,9,12,'mur3','esc'),(14,11,19,'mur','x'),(25.5,9,14,'mur2','esc'),(35,12,18,'mur3','x'),(48,10,15,'mur','esc'),(59,13,20,'mur2','x')):
        g.m=M.Translation((x+w,-8.2,.0))@M.Rotation(pi,4,'Z'); facade(g,R,w,h,MT[mu],.4,esc=o=='esc',shop=o=='x')
    g.m=M()
    for x,w,h,mu,o in((53,9,17,'mur3','esc'),(63,12,14,'mur','shop')): g.m=M.Translation((x,5.6,0)); facade(g,R,w,h,MT[mu],.4,esc=o=='esc',shop=o=='shop')
    g.m=M()
    for k in range(16):
        x=150+R.uniform(0,70); y=-75+k*10+R.uniform(-3,3); h=R.uniform(18,44)*(.5 if abs(y+2)<18 else 1.1); g.box(toon('dal',.3),x,y,0,8,R.uniform(6,10),h); g.rod(toon('ciemny',.05),(x,y+3,h),(x,y+3,h+R.uniform(3,9)),.18,5,.04)
    dk=toon('ciemny',.05)
    for k in range(5): x=6+k*11; a=[(x,-8+q*1.4,8.6-1.1*sin(q*pi/10)+k*.1) for q in range(11)]; [g.rod(dk,u,v,.02,4) for u,v in zip(a,a[1:])]
    g.out()
def ujB(frames,fps,out,w=1280,h=544,smp=6):
    reset(); materialy(); FOG.update(a=16,b=120,c=.5); reset(); materialy(); s=setup(w,h,smp); sky(.5,.2); ulica(4,-14,60,False); naprzeciw(); ksiezyc((300,12,78),50,7,'x'); AK=swiatla(rim=(-.8,.42,-.4),front=(-.75,-.6,-.45),k=1,env=(-.78,.3,-.5),e=5.4)
    g=Geo(); R=random.Random(2); Q=(1.2,-2.6)   # stopiony krąg
    for k in range(64):
        a,b=[2*pi*q/64 for q in(k,k+1)]; r=1.5+.03*sin(k*3); g.add(MT['cyan'],[(Q[0]+cos(q)*l,Q[1]+sin(q)*l,.012) for q,l in((a,r),(a,r+.05),(b,r+.05),(b,r))],[(0,1,2,3)])
    for k in range(22):
        a=R.uniform(0,2*pi); p=V((Q[0]+cos(a)*1.55,Q[1]+sin(a)*1.55,.012)); 
        for q in range(5): a+=R.uniform(-.5,.5); n=p+V((cos(a),sin(a),0))*R.uniform(.12,.34); z=V((-sin(a),cos(a),0))*.014*(1-q/6); g.add(MT['cyan'],[p-z,p+z,n+z*.7,n-z*.7],[(0,1,2,3)]); p=n
    g.out()
    for f in frames:
        T=f/fps; pada(T); before=set(D.objects); u=ease(min(1,max(0,(T-1.15)/.22))); br=.02*sin(T*2.4)
        tips,_,_=bohater(mixp({**P0,**dict(ln=.12+br,nk=-.05,la=.12,le=.3,ra=-.02,re=.35,ll=.22,lk=.15,rl=-.2,rk=.12,lab=.2,rab=.2)},{**P0,**dict(ln=.2+br,nk=-.12,la=.38,le=.25,ra=-.42,re=.3,ll=.42,lk=.5,rl=-.38,rk=.3,lab=.75,rab=.75,bl=1)},u),Q[0],Q[1],.5,.25)
        for k,(x,y,yw) in enumerate(((7.2,-4.6,.3),(8.6,.6,-.25),(11.5,-2.9,.1),(14.5,1.9,-.2),(17.5,-5.4,.15),(6.4,3.9,-.6))):
            v=.55+.12*k; ph=T*3.4+k*1.7; q=dict(ln=.06,la=.35*sin(ph),le=.35,ra=-.35*sin(ph),re=.35,ll=-.42*sin(ph),lk=.15+.5*max(0,-cos(ph)),rl=.42*sin(ph),rk=.15+.5*max(0,cos(ph)))
            organ(q,x+T*v,y,yw if k%3 else yw+pi*.86,.12 if k%3 else .05,laska=k==1)
        if tips: point(tips[0][1]+V((.1,.3,.1)),60*u*(1+2.2*max(0,1-abs(T-1.4)*4)),(.1,.5,1)); point(tips[1][1]+V((.1,-.3,.1)),60*u,(.1,.5,1))
        point((Q[0],Q[1],.25),16+5*sin(T*9),(.1,.5,1))
        n=set(D.objects)-before; [AK.objects.link(o) for o in n if o.type=='MESH']
        e=T/3.4; cam((-3.9+1.15*e,-3.75+.25*e,.5+.12*e),(4.5,-1.55,1.95),25); bez_swiatla(); s.render.filepath=f'{out}/{f:04d}.png'; a=time.time(); bpy.ops.render.render(write_still=True); print('KL',f,round(time.time()-a,1),flush=True); czysc(n)
def ujC(frames,fps,out,w=1280,h=544,smp=6):
    FOG.update(a=9,b=60,c=.8); reset(); materialy(); s=setup(w,h,smp); sky(.22,.22); s.camera=None; g=Geo(); R=random.Random(6)
    for m,wd,hh,mu,es in((M.Translation((2.6,-9,-3))@M.Rotation(pi/2,4,'Z')@M.Translation((0,-.5,0))@M.Diagonal((1,-1,1,1)),20,17,'mur3',0),):
        pass
    g.m=M.Translation((-9,4.2,-3.5)); facade(g,R,20,30,MT['mur3'],.45,esc=True); g.m=M.Translation((-6.5,-14,-3.5))@M.Rotation(pi/2,4,'Z'); facade(g,R,30,26,MT['mur'],.4,ac=True); g.m=M(); g.out()
    ksiezyc((-150,70,175),34,5); c=D.collections.new('aktorzy'); A=sun((.55,.75,-.38),13); lacz(A,c); B=sun((-.9,.3,-.25),9); lacz(B,c); sun((.4,.65,-.6),4.2)
    deszcz(0,-.6,260,5,(6,4,4),.05)
    for f in frames:
        T=f/fps; pada(T); before=set(D.objects); u=ease(min(1,T/2.2)); fl=max(0,1-abs(T-2.0)*2.8)+max(0,1-abs(T-2.45)*5)*.8
        W,j=organ(dict(ln=.30+.12*u,nk=.12+.05*u,la=.9*u+.1,le=.5+.5*u,ra=.1,re=.2,lab=.1),0,0,-pi/2+.42,.05,det=True,open_=True)
        organ(dict(ln=.12,nk=.1,la=.1,le=.2),-1.0,1.3,-pi/2+.75,.05,det=True); 
        L=point((.25,-1.5,.75),4+75*fl,(.08,.5,1))
        n=set(D.objects)-before; [c.objects.link(o) for o in n if o.type=='MESH']
        hd=W@j['hd']; cam(hd+V((.42-.12*u,-1.12+.12*u,-.3)),hd+V((-.1+.04*u,0,-.045)),50,.06); bez_swiatla(); s.render.filepath=f'{out}/{f:04d}.png'; a=time.time(); bpy.ops.render.render(write_still=True); print('KL',f,round(time.time()-a,1),flush=True); czysc(n)
if __name__=='__main__':
    o=sys.argv[2]; os.makedirs(o,exist_ok=True); q=sys.argv[3]; fr=list(range(*map(int,q.split(':')))) if ':' in q else [int(x) for x in q.split(',')]
    fr=[f for f in fr if not os.path.exists(f'{o}/{f:04d}.png')]; k=dict(zip(('smp','w','h'),map(int,sys.argv[4:7]))); {'A':ujA,'B':ujB,'C':ujC}[sys.argv[1]](fr,24,o,**k)
