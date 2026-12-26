from kit import *
def frame(d):
    d=d.normalized(); u=V((0,1,0)); u=(u-d*u.dot(d)); u=u.normalized() if u.length>1e-4 else V((1,0,0)); return u,d.cross(u)
def pr(d):
    q=V((-d.z,0,d.x)); return q if q.length>.1 else V((1,0,0))
class Body:
    def __init__(s): s.v=[]; s.f=[]
    def loft(s,rings,n=16,cap=True):
        """rings: (środek, promień boczny y, promień przód-tył, kierunek osi[, modulacja])"""
        b=len(s.v)
        for r in rings:
            c,ry,rx,d=r[:4]; u,w=frame(V(d)); mod=r[4] if len(r)>4 else None
            for k in range(n):
                a=2*pi*k/n; q=mod(a) if mod else 1; s.v.append(V(c)+(u*cos(a)*ry+w*sin(a)*rx)*q)
        for i in range(len(rings)-1):
            for k in range(n): s.f.append((b+i*n+k,b+i*n+(k+1)%n,b+(i+1)*n+(k+1)%n,b+(i+1)*n+k))
        if cap: s.f.append(tuple(b+k for k in range(n))[::-1]); s.f.append(tuple(b+(len(rings)-1)*n+k for k in range(n)))
    def limb(s,a,b,prof,sq=1):
        a,b=V(a),V(b); d=b-a; L=[]; r0=prof[0][1]; r1=prof[-1][1]
        for q in(.0,.35,.7): L.append((a-d.normalized()*r0*(1-q)*.95,r0*(.25+q),r0*(.25+q)*sq,d))
        for t,r in prof: L.append((a+d*t,r,r*sq,d))
        for q in(.7,.35,0): L.append((b+d.normalized()*r1*(1-q)*.95,r1*(.25+q),r1*(.25+q)*sq,d))
        s.loft(L)
    def ball(s,c,rx,ry,rz,rot=None,n=16,m=10):
        b=len(s.v); R=rot or M.Identity(3); c=V(c)
        for i in range(1,m):
            t=pi*i/m
            for k in range(n): a=2*pi*k/n; s.v.append(c+R@V((rx*sin(t)*cos(a),ry*sin(t)*sin(a),rz*cos(t))))
        for i in range(m-2):
            for k in range(n): s.f.append((b+i*n+k,b+(i+1)*n+k,b+(i+1)*n+(k+1)%n,b+i*n+(k+1)%n))
        s.f.append(tuple(b+k for k in range(n))); s.f.append(tuple(b+(m-2)*n+k for k in range(n))[::-1])
    def spike(s,a,b,r,flat=.6,n=6):
        a,b=V(a),V(b); d=b-a; s.loft([(a,r*flat,r,d),(a+d*.5,r*.6*flat,r*.62,d),(b,.001,.001,d)],n)
    def make(s,name,mat,W,vox=0,sm=0,shade=True,solid=0,sub=0):
        me=D.meshes.new(name); me.from_pydata([W@v for v in s.v],[],s.f); me.update(); o=obj(name,me,mat)
        if vox: q=o.modifiers.new('r','REMESH'); q.mode='VOXEL'; q.voxel_size=vox; q.use_smooth_shade=True
        if sm: q=o.modifiers.new('s','SMOOTH'); q.factor=.5; q.iterations=sm
        if solid: q=o.modifiers.new('g','SOLIDIFY'); q.thickness=solid; q.offset=0
        if sub: q=o.modifiers.new('u','SUBSURF'); q.levels=q.render_levels=sub
        if shade: me.shade_smooth()
        return o
def dr(a,ab=0): return V((sin(a)*cos(ab),sin(ab),-cos(a)*cos(ab)))
P0=dict(px=0,pz=None,ln=.05,tw=0,nk=0,la=.1,le=.3,ra=-.05,re=.35,ll=.1,lk=.1,rl=-.1,rk=.1,lab=.12,rab=.12,fl=0,fr=0,bl=0)
def mixp(a,b,u): return {k:(a[k] if a[k] is not None and b[k] is None else b[k] if a[k] is None else a[k]*(1-u)+b[k]*u) if not(a[k] is None and b[k] is None) else None for k in P0}
def szkielet(p):
    """poza T: ręce na boki, tak samo jak w pierwszej klatce nagrań ruchu"""
    h=.995; j=dict(pel=V((0,0,h)),cz=V((0,0,h+.25)),ch=V((0,0,h+.5)),up=V((0,0,1)),fw=V((1,0,0)),sd=V((0,1,0)),nb=V((0,0,h+.55)),hd=V((0,0,h+.79)),nu=V((0,0,1)))
    for s,n in((1,'l'),(-1,'r')):
        j[n+'h']=V((0,.1*s,h)); j[n+'k']=V((.005,.105*s,h-.45)); j[n+'a']=V((0,.11*s,h-.91)); j[n+'t']=V((.2,.125*s,h-.945)); j[n+'s']=V((0,.19*s,h+.5)); j[n+'e']=V((0,.48*s,h+.5)); j[n+'w']=V((0,.75*s,h+.5)); j[n+'d']=V((0,s,0))
    return {**P0,**p},j
def glowa_obcy(W,c,R,s=1,det=False):
    b=Body(); f=lambda x,y,z:V(c)+R@V((x*s,y*s,z*s))
    b.ball(f(-.01,0,.05),.118*s,.1*s,.125*s,R); b.ball(f(.035,0,-.045),.07*s,.062*s,.1*s,R); b.ball(f(.055,0,-.115),.036*s,.03*s,.035*s,R); b.limb(f(-.03,0,-.24),f(-.015,0,-.06),[(0,.05*s),(1,.05*s)]); 
    o=b.make('gl',toon('skora',.82),W,.006*s if det else .012,6)
    e=Body()
    for q in(1,-1): e.ball(f(.082,.047*q,.012),.02*s,.04*s,.021*s,R@M.Rotation(.62*q,3,'Z')@M.Rotation(.48*q,3,'X'),20,14)
    e.make('oczy',toon('oko',.0,spec=.3),W)
    e=Body(); e.loft([(f(.098,-.02,-.085),.0025*s,.0025*s,(0,1,0)),(f(.101,0,-.087),.0035*s,.004*s,(0,1,0)),(f(.098,.02,-.085),.0025*s,.0025*s,(0,1,0))],6)
    for q in(1,-1): e.ball(f(.108,.008*q,-.045),.004*s,.0028*s,.008*s,R)
    e.make('usta',toon('czern',.0),W)
def kapelusz(W,c,R,s=1):
    up=R@V((0,0,1)); f=lambda x,y,z:V(c)+R@V((x*s,y*s,z*s)); b=Body(); n=48
    rings=[]
    for r,z in((.105,.1),(.16,.093),(.215,.098),(.222,.106),(.215,.108),(.16,.103),(.1,.112)):
        i=len(b.v); 
        for k in range(n): a=2*pi*k/n; q=r-.105; b.v.append(f(cos(a)*r*1.12,sin(a)*r,z-.28*q*cos(a)**2*(1 if cos(a)>0 else .4)+.5*q*sin(a)**2)); 
        rings.append(i)
    for i,j in zip(rings,rings[1:]):
        for k in range(n): b.f.append((i+k,i+(k+1)%n,j+(k+1)%n,j+k))
    b.make('rondo',toon('filc',.085),W)
    b=Body(); L=[]
    for r,z,q in((.118,.098,0),(.116,.15,0),(.11,.2,.05),(.098,.235,.16),(.075,.24,.3),(.03,.222,.2),(.002,.215,0)): L.append((f(-.004,0,z),r*s*.92,r*s*1.1,up,lambda a,q=q:1-q*(abs(sin(a))**6)*(1 if sin(a)!=0 else 0)))
    b.loft(L,32); b.make('denko',toon('filc',.085),W)
    b=Body(); b.loft([(f(-.004,0,.103),.1205*s*.93,.1205*s*1.11,up),(f(-.004,0,.134),.1195*s*.93,.1195*s*1.11,up)],32); b.make('wstazka',toon('wst',.5),W)
def glowa_boh(W,c,R,s=1,czaszka=True):
    b=Body(); f=lambda x,y,z:V(c)+R@V((x*s,y*s,z*s))
    
    if czaszka: b.ball(f(-.012,0,.035),.1,.077,.1,R)
    else: b.ball(f(-.016,0,.018),.099,.081,.09,R,24,16); b.ball(f(-.045,0,-.005),.068,.066,.066,R); b.ball(f(.018,0,.012),.07,.068,.07,R)
    b.ball(f(.032,0,-.045),.062,.056,.075,R); b.ball(f(.062,0,-.092),.03,.032,.028,R); b.ball(f(.076,0,.028),.02,.05,.012,R)
    b.spike(f(.078,0,.02),f(.118,0,-.028),.016,.7); b.ball(f(.098,0,-.026),.016,.014,.012,R); b.ball(f(.082,0,-.066),.014,.025,.012,R)
    if czaszka:
        for q in(1,-1): b.ball(f(-.012,.078*q,-.005),.024,.012,.034,R); b.ball(f(.045,.052*q,-.01),.025,.016,.016,R)
        b.limb(f(-.045,0,-.25),f(-.02,0,-.05),[(0,.06),(1,.055)]); b.make('gb',toon('skora2',.8),W,.008,4)
    else:
        for q in(1,-1): b.ball(f(.024,.034*q,-.03),.045,.0285,.05,R)   # policzek bez ostrej krawędzi
        b.ball(f(-.02,0,-.03),.066,.062,.066,R); b.make('gb',toon('skoral',.8),W,.006,14); sz=Body(); sz.limb(f(-.045,0,-.25),f(-.025,0,-.04),[(0,.062),(1,.057)]); sz.make('szyja',toon('skoralc',.8),W,.008,4)
        u=Body(); w_=Body()
        for q in(1,-1):
            u.ball(f(-.02,.079*q,-.004),.0205,.009,.031,R); u.ball(f(-.012,.077*q,-.03),.011,.008,.012,R)
            for a0,b0 in(((-.026,.019),(-.034,.004)),((-.034,.004),(-.024,-.013)),((-.012,.006),(-.017,-.008))): w_.limb(f(a0[0],.0885*q,a0[1]),f(b0[0],.0885*q,b0[1]),[(0,.0026),(.5,.0034),(1,.0024)])
        u.make('ucho',toon('skoral',.8),W); w_.make('uchol',toon('czern',.0),W,shade=False)
    h=Body(); h.ball(f(-.03,0,.052),.098,.085,.095,R); r=random.Random(5)
    for k in range(46):
        a=r.uniform(-1.0,1.0); t=r.uniform(-.35,1.0); d=V((cos(t*1.9+.9)*cos(a),sin(a),sin(t*1.9+.9)*cos(a)*.9+.12)).normalized()
        if d.x>.62 and d.z<.62: continue
        p=f(-.025+d.x*.075,d.y*.066,.05+d.z*.072); l=r.uniform(.07,.125); q=d+V((-.55,0,.25)); h.spike(p,p+R@(q.normalized()*l),r.uniform(.026,.038),.8,5)
    h.make('wlosy',toon('wlos',.05),W,shade=False)
    e=Body()   # brwi ściągnięte ku nosowi, źrenice tuż pod nimi
    for q in(1,-1):
        e.ball(f(.089,.0335*q,.0045),.006,.0095,.0075,R); a,b_,c_=f(.0925,.0165*q,.0135),f(.0885,.037*q,.0225),f(.0745,.063*q,.0315)
        e.limb(a,b_,[(0,.0075),(1,.0092)]); e.limb(b_,c_,[(0,.0092),(1,.005)])
    e.make('oczyb',toon('czern',.0),W)
def rotR(j): return M((j['nu'].cross(V((0,1,0)))*-1 if False else V((j['nu'].z,0,-j['nu'].x)),V((0,1,0)),j['nu'])).transposed()
def swiat(x,y,yaw,z=0): return M.Translation((x,y,z))@M.Rotation(yaw,4,'Z')
def noga(b,j,n,g=1,buty=None):
    b.limb(j[n+'h'],j[n+'k'],[(0,.098*g),(.3,.09*g),(.75,.066*g),(1,.06*g)]); b.limb(j[n+'k'],j[n+'a'],[(0,.06*g),(.28,.064*g),(.7,.046*g),(1,.043*g)])
def but(b,j,n):
    a,t=j[n+'a'],j[n+'t']; d=(t-a).normalized(); u=pr(d); b.limb(a-d*.05-u*.035,t-u*.01,[(0,.052),(.4,.05),(1,.038)],.8); b.limb(a+(j[n+'k']-a)*.42,a,[(0,.062),(1,.053)])
def reka(b,j,n,g=1):
    b.limb(j[n+'s'],j[n+'e'],[(0,.07*g),(.4,.056*g),(1,.045*g)]); b.limb(j[n+'e'],j[n+'w'],[(0,.047*g),(.3,.05*g),(1,.034*g)])
def dlon(b,j,n,open_=False):
    w,d=j[n+'w'],j[n+'d']; b.limb(w,w+d*.075,[(0,.034),(1,.04)],.75)
    if open_:
        u=pr(d)
        for k in range(4): b.limb(w+d*.08,w+d*(.17-.012*abs(k-1.5))+V((0,(k-1.5)*.022,0)),[(0,.012),(1,.009)])
    else: b.ball(w+d*.08,.042,.036,.044)
def bohater(p,x,y=0,yaw=0,wiatr=0):
    p,j=szkielet(p); W=swiat(x,y,yaw); b=Body(); up,fw=j['up'],j['fw']
    for n in'lr': noga(b,j,n)
    for n in'lr': reka(b,j,n,1.08)
    sd=j['sd']; H,C,Z=j['pel'],j['ch'],j['cz']
    b.loft([(H-up*.07,.12,.09,up),(H,.155,.112,up),(H+up*.12,.142,.1,up),(Z+up*.02,.15,.105,up),(Z+up*.14,.185,.122,up),(C-up*.02,.2,.115,up),(C+up*.05,.13,.08,up),(C+up*.1,.07,.065,up)],20)
    for s,n in((1,'l'),(-1,'r')): b.ball(j[n+'s'],.082,.08,.08)
    b.make('cialo',toon('kombinezon',.055),W,.012,3)
    # pancerz: płyty na udach, goleniach, barkach i przedramionach
    q=Body()
    for n in'lr':
        for a,c,r,t0,t1 in((n+'h',n+'k',.1,.3,.82),(n+'k',n+'a',.075,.02,.78),(n+'e',n+'w',.06,.05,.9)):
            A,B=j[a],j[c]; d=(B-A); u=pr(d).normalized()*(.018 if a[1]!='e' else 0); q.loft([(A+d*t0+u,r*.55,r*.6,d),(A+d*(t0+.1)+u,r*.96,r*1.02,d),(A+d*(t1-.12)+u,r*.82,r*.86,d),(A+d*t1+u,r*.45,r*.5,d)],8)
        s=1 if n=='l' else -1; q.ball(j[n+'s']+up*.03+V((0,.02*s,0)),.098,.086,.075,None,8,6)
    q.loft([(Z+up*.06-fw*.03,.15,.11,up),(Z+up*.13-fw*.02,.2,.135,up),(C-up*.03-fw*.015,.21,.13,up),(C+up*.035-fw*.02,.15,.1,up)],10)
    q.make('plyty',toon('plyta',.42),W,shade=False)
    # kurtka: rozcięte poły i wysoki kołnierz
    k=Body(); wv=lambda a,ph:1+.07*sin(a*5+ph)
    lag=-fw*(.05+.16*wiatr)
    k.loft([(H+up*.12,.158,.12,up),(H+up*.02,.182,.142,up),(H-up*.12,.208,.172,up,lambda a:wv(a,1)),(H-up*.26,.234,.208,up,lambda a:wv(a,2)),(H-up*.4,.26,.24,up,lambda a:1+.1*sin(a*5+2.2)),(H-up*.52,.278,.262,up,lambda a:1+.14*sin(a*5+2.5))],40,False)
    k.f=[f for f in k.f if not(sum(k.v[i].z for i in f)/4<H.z-.04 and sum(k.v[i].x for i in f)/4>.5*abs(sum(k.v[i].y for i in f)/4)+.02)]
    N=j['nb']; nu=j['nu']; k.loft([(N+up*.0,.115,.1,up),(N+up*.06-fw*.012,.108,.1,up),(N+up*.135-fw*.03,.118,.115,up)],24,False)
    k.make('kurtka',toon('kurtka',.05),W,solid=.012)
    t=Body(); 
    for n in'lr': but(t,j,n); dlon(t,j,n)
    t.make('buty',toon('but',.05),W,.012,2)
    # szwy energii
    c=Body()
    for n in'lr':
        A,B=j[n+'e'],j[n+'w']; d=B-A; u=pr(d).normalized(); 
        for s in(1,-1): c.limb(A+d*.2+u*.052*s,A+d*.8+u*.045*s,[(0,.006),(1,.006)])
        A,B=j[n+'k'],j[n+'a']; d=B-A; c.limb(A+d*.12+V((0,-.066 if n=='r' else .066,0)),A+d*.6+V((0,-.056 if n=='r' else .056,0)),[(0,.006),(1,.006)])
    for z in(.0,.07,.14,.21): c.ball(Z+up*(z-.0)-fw*(.112 if z<.05 else .143),.012,.03,.018)
    c.make('szwy',D.materials['cyan'],W)
    glowa_boh(W,j['hd'],rotR(j)); tips=[]
    if p['bl']>.02:
        g=Body(); e=Body()
        for n in'lr':
            w,d=j[n+'w'],j[n+'d']; u=pr(d).normalized(); l=.78*p['bl']; o=w+u*.035-d*.1
            i=len(g.v); g.v+= [o+u*.028,o-u*.02,o+d*(l*.82)-u*.016,o+d*l+u*.02,o+d*(l*.86)+u*.03]; g.v+=[v+d.cross(u)*.009 for v in g.v[i:i+5]]; g.v[i:i+5]=[v-d.cross(u)*.009 for v in g.v[i:i+5]]
            g.f+=[tuple(i+q for q in range(5)),tuple(i+5+q for q in range(5))[::-1]]+[(i+q,i+5+q,i+5+(q+1)%5,i+(q+1)%5) for q in range(5)]
            e.limb(o-u*.022,o+d*(l*.83)-u*.018,[(0,.0045),(1,.0045)]); tips.append((W@(o+d*l),W@(o+d*.15)))
        g.make('ostrza',toon('stal',.95,size=.99),W,shade=False); e.make('krawedz',D.materials['cyanj'],W)
    return tips,W,j
def organ(p,x,y=0,yaw=0,wiatr=0,laska=False,det=False,open_=False):
    p,j=szkielet(p); W=swiat(x,y,yaw); up,fw,sd=j['up'],j['fw'],j['sd']; H,C,Z=j['pel'],j['ch'],j['cz']; b=Body()
    for n in'lr': noga(b,j,n,.95); but(b,j,n)
    b.make('nogi',toon('spodnie',.05),W,.014,2)
    k=Body(); fo=lambda q,ph,m=9:(lambda a:1+q*sin(a*m+ph)+q*.5*sin(a*4+ph*2)); lag=-fw*.35*wiatr
    zz=V((0,0,1)); g0=H+(V((0,0,1))-up)*0
    k.loft([(C+up*.085,.075,.07,up),(C+up*.05,.16,.095,up),(C-up*.02,.222,.132,up),(Z+up*.1,.21,.14,up,fo(.012,0)),(H+up*.12,.172,.126,up,fo(.02,1)),(H+up*.0,.205,.155,up,fo(.03,1)),(H-zz*.25+lag*.4,.26,.21,zz,fo(.05,1.3)),(H-zz*.5+lag*1.0+zz*.04*wiatr,.31,.27,zz,fo(.075,1.6)),(H-zz*.72+lag*1.8+zz*.12*wiatr,.35,.32,zz,fo(.095,1.9))],72,False)
    for n in'lr':
        A,E,w=j[n+'s'],j[n+'e'],j[n+'w']; k.loft([(A+up*.05,.03,.03,E-A),(A+up*.02,.075,.08,E-A),(A+(E-A)*.25,.082,.082,E-A),(E-(E-A)*.12,.066,.066,E-A)],20,False); k.loft([(E-(w-E)*.2,.05,.05,w-E),(E,.068,.068,w-E),(E+(w-E)*.5,.062,.062,w-E),(E+(w-E)*1.0,.066,.066,w-E)],20,False)
    k.make('plaszcz',toon('plaszcz',.085),W,solid=.014)
    q=Body(); q.loft([(H+up*.105,.182,.137,up),(H+up*.155,.18,.135,up)],36,False)
    N=j['nb']; op=lambda a:1+.18*max(0,cos(a-pi/2))   # kołnierz
    q.loft([(N-up*.02,.1,.092,up),(N+up*.05-fw*.01,.112,.108,up,op),(N+up*.125-fw*.03,.142,.14,up,op)],36,False)
    for s in(1,-1):
        A=C+up*.02+fw*.1+V((0,.05*s,0)); q.v+=[A+up*.06+V((0,.03*s,0)),A+V((0,.12*s,0))+fw*.012,A-up*.12+V((0,.075*s,0))+fw*.045,A-up*.27-V((0,.045*s,0))+fw*.05]; i=len(q.v)-4; q.f.append((i,i+1,i+2,i+3))
        for z in(.05,-.1): q.ball(H+up*z+fw*(.137 if z>0 else .165)+V((0,.06*s,0)),.012,.018,.018,None,10,6)
    q.make('kolnierz',toon('kolnierz',.24),W,solid=.012,shade=True)
    r=Body(); 
    for n in'lr': dlon(r,j,n,open_)
    r.make('rekaw',toon('rekaw',.04),W,.008 if open_ else .012,2)
    R=rotR(j); j['hd']=j['hd']+j['nu']*.045+fw*.02; glowa_obcy(W,j['hd'],R,1.2,det); kapelusz(W,V(j['hd'])+R@V((-.012,0,-.012)),R@M.Rotation(-.06 if det else .08,3,'Y'),1.13)
    if laska:
        w,d=j['rw'],j['rd']; g=Geo(); g.m=W; o=w+d*.08; q=V((d.z*-.2+.35,0,-1)).normalized() if laska is True else V(laska).normalized(); g.rod(toon('ciemny',.05),o-q*.12,o+q*.8,.014,8); g.rod(D.materials['czerw'],o+q*.62,o+q*.84,.018,8); g.out()
    return W,j
