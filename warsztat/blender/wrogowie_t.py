"""Przeciwnicy w poziomie szczegółu bohatera: ludzie Organizacji (fedora, trencz), Porządkowi i Egzekutor (dopasowany pancerz)"""
from plaszcz_t import *
from math import sqrt
X=V((1,0,0)); Zz=V((0,0,1)); H0=.995
def ms(b,name,mat,W,solid=0,ost=.6,sub=0,off=1):
    """siatka z grubością i ostrymi krawędziami tam, gdzie kąt jest duży"""
    o=b.make(name,mat,W,shade=True,sub=sub)
    if solid: q=o.modifiers.new('g','SOLIDIFY'); q.thickness=solid; q.offset=off
    q=o.modifiers.new('e','EDGE_SPLIT'); q.split_angle=ost; return o
def siatka(b,P):
    """P[wiersz][kolumna] -> powierzchnia"""
    i=len(b.v); n=len(P[0]); [b.v.extend(r) for r in P]; b.f+=[(i+a*n+k,i+a*n+k+1,i+(a+1)*n+k+1,i+(a+1)*n+k) for a in range(len(P)-1) for k in range(n-1)]
def skorupa(b,A,B,prof,kier,arc,d0=0,d1=0,n=16,m=7,sr=V((0,0,0)),gr=0):
    """wygięta płyta wokół kości; prof [(t,promień)], arc: połowa kąta, d0/d1: zaokrąglenie górnej i dolnej krawędzi, gr: grzbiet pośrodku"""
    A,B=V(A),V(B); d=B-A; e=d.normalized(); u=V(kier)-e*V(kier).dot(e); u.normalize(); w=e.cross(u); ts=[p[0] for p in prof]; rs=[p[1] for p in prof]; P=[]
    for i in range(m+1):
        R=[]
        for k in range(n+1):
            s=2*k/n-1; a=s*arc; t0=ts[0]+d0*s*s; t1=ts[-1]-d1*s*s; t=t0+(t1-t0)*i/m; r=float(np.interp(t,ts,rs))+gr*max(0,1-abs(s)*3.2); R.append(A+sr+d*t+(u*cos(a)+w*sin(a))*r)
        P.append(R)
    siatka(b,P)
class Tors:
    """tułów opisany pierścieniami; pow_() daje punkt na jego powierzchni"""
    def __init__(s,T): s.T=T
    def r(s,z): zz=[t[0] for t in s.T]; return float(np.interp(z,zz,[t[1] for t in s.T])),float(np.interp(z,zz,[t[2] for t in s.T]))
    def pow_(s,a,z,off=0): ry,rx=s.r(z); return V((cos(a)*(rx+off),sin(a)*(ry+off),H0+z))
    def przod(s,y,z,off=0): ry,rx=s.r(z); return V((rx*sqrt(max(.02,1-(y/ry)**2))+off,y,H0+z))
    def skora(s,b,n=28): b.loft([(V((0,0,H0+z)),ry,rx,Zz) for z,ry,rx in s.T],n)
    def plat(s,b,z0,z1,a0,a1,off,n=18,m=6,kr=None):
        """płat powierzchni między kątami; kr(u,v) -> dodatkowe odsunięcie i przesunięcie w pionie"""
        P=[]
        for i in range(m+1):
            R=[]
            for k in range(n+1):
                u=k/n; v=i/m; dz,do=kr(u,v) if kr else (0,0); R.append(s.pow_(a0+(a1-a0)*u,z0+(z1-z0)*v+dz,off+do))
            P.append(R)
        siatka(b,P)
def piesc(b,j,n,g=1):
    """zaciśnięta dłoń: grzbiet, cztery palce i kciuk; oś chwytu biegnie w przód"""
    s=1 if n=='l' else -1; w=j[n+'w']; f=lambda x,y,z:w+V((x*g,y*s*g,z*g))
    b.limb(f(0,-.01,0),f(0,.03,0),[(0,.031*g),(1,.034*g)]); b.ball(f(.0,.062,.004),.043*g,.042*g,.028*g)
    for k in range(4):
        x=(k-1.5)*.0205; q=.0118*g*(1-.05*abs(k-1.2)); L=[f(x,.082,.012),f(x*1.02,.112-.003*abs(k-1.5),-.004),f(x*1.02,.104,-.036),f(x,.068,-.041)]
        for a,c in zip(L,L[1:]): b.limb(a,c,[(0,q),(1,q*.96)])
    L=[f(.034,.024,-.006),f(.052,.058,-.02),f(.034,.086,-.046),f(.008,.094,-.053)]
    for a,c in zip(L,L[1:]): b.limb(a,c,[(0,.0135*g),(1,.012*g)])
def rekawice(j,W,ton=.05,g=1):
    b=Body(); [piesc(b,j,n,g) for n in'lr']; b.make('rekawice',toon('skorar',ton),W,.0062,2)
def polbuty(j,W,ton=.035):
    """skórzany półbut: podeszwa, obcas, nosek z przeszyciem, sznurówki"""
    U=Body(); P=Body(); S=Body()
    for s,n in((1,'l'),(-1,'r')):
        a=j[n+'a']; y=a.y+.004*s; o=lambda x,dy,z:V((x,y+dy*s,z))
        U.loft([(o(-.078,0,.055),.014,.02,X),(o(-.068,0,.058),.029,.034,X),(o(-.045,0,.063),.036,.045,X),(o(-.01,0,.066),.038,.049,X),(o(.03,0,.06),.038,.042,X),(o(.075,.002,.05),.042,.032,X),(o(.125,.003,.04),.045,.0245,X),(o(.17,.001,.036),.04,.021,X),(o(.205,-.003,.033),.029,.0165,X),(o(.224,-.005,.031),.012,.01,X)],18)
        out=[(-.084,0),(-.078,.021),(-.06,.034),(-.02,.036),(.03,.034),(.08,.043),(.125,.048),(.17,.043),(.208,.03),(.229,.008),(.229,-.014),(.208,-.034),(.17,-.045),(.12,-.045),(.07,-.039),(.02,-.032),(-.03,-.034),(-.062,-.032),(-.078,-.019)]
        def pl(pts,z0,z1): i=len(P.v); m=len(pts); P.v+=[o(x,q,z0) for x,q in pts]+[o(x,q,z1) for x,q in pts]; P.f+=[tuple(i+t for t in range(m))[::-1],tuple(i+m+t for t in range(m))]+[(i+t,i+(t+1)%m,i+m+(t+1)%m,i+m+t) for t in range(m)]
        pl(out,.015,.025); pl([p for p in out if p[0]<-.015],0,.016); pl([(x*.99,q*.96) for x,q in out if x>.05],.004,.016)
        for t in range(4): x=.098-.02*t; z=.07+.0095*t; S.limb(o(x,-.021,z-.004),o(x-.003,.021,z-.004),[(0,.0028),(.5,.0036),(1,.0028)])
        S.loft([(o(.146,0,.0405),.0452,.0252,X),(o(.1505,0,.04),.0446,.0248,X)],18,False)
    U.make('but2',toon('skoran',ton),W,.007,3); P.make('podeszwa',toon('podeszwan',.2),W,shade=False); S.make('sznurowki',toon('sznurn',.16),W)
# ---------------------------------------------------------------- fedora
def fedora(W,c,R,s=1,pochyl=.1,ton=.085,wst=.012):
    """główka z podłużnym wgłębieniem i dwoma przyszczypnięciami z przodu, wąskie rondo opuszczone nad oczy i podgięte z tyłu, szeroka wstążka z kokardą"""
    R=R@M.Rotation(pochyl,3,'Y'); f=lambda x,y,z:V(c)+R@V((x*s,y*s,z*s)); n=64; sg=lambda a:(a+pi)%(2*pi)-pi; gl=lambda x:(lambda t:t*t*(3-2*t))(min(1,max(0,x)))
    def sciana(a,t):
        q=abs(sg(a)); r=1-.075*t-.05*t*t; r-=.17*gl((t-.12)/.75)*2.718**(-((q-.62)/.27)**2); return .1235*r*cos(a),.1035*(r-.03*t)*sin(a)
    h=lambda a:.116+.012*cos(a)-.004*cos(2*a); K=Body(); ring=[]
    for i in range(11): t=i/10; ring.append([f(*sciana(a,t),h(a)*t) for a in[2*pi*k/n for k in range(n)]])
    for i in range(1,13):
        u=i/12; L=[]
        for k in range(n):
            a=2*pi*k/n; x,y=sciana(a,1); q=1-u; x,y=x*q,y*q; z=h(a)*q+.116*u+.0075*sin(pi*min(1,u*2.6)); z-=.04*gl((u-.06)/.34)*2.718**(-(y/.03)**2)*(1-.25*gl(-x/.09)); L.append(f(x,y,z))
        ring.append(L)
    for L in ring: K.v+=L
    K.f=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(ring)-1) for k in range(n)]; K.make('denko',toon('filcf',ton),W)
    B=Body(); L=[]
    def rondo(a,u): p,b=max(0,cos(a)),max(0,-cos(a)); w=.058+.004*p; x,y=sciana(a,0); l=sqrt(x*x+y*y); e=1+w*u/l; return f(x*e,y*e,.003-.027*p**1.6*u**1.35+.026*b**1.5*u**1.5+.004*abs(sin(a))**3*u)
    for i in range(8): B.v+=[rondo(2*pi*k/n,i/7) for k in range(n)]
    B.f=[(i*n+k,(i+1)*n+k,(i+1)*n+(k+1)%n,i*n+(k+1)%n) for i in range(7) for k in range(n)]; B.make('rondo',toon('filcf',ton),W,solid=.0055*s)
    O=Body(); P=[rondo(2*pi*k/n,1.) for k in range(n)]
    for k in range(n): O.limb(P[k],P[(k+1)%n],[(0,.0036*s),(1,.0036*s)])
    O.f=[q for q in O.f if len(q)==4]; O.make('lamowka',toon('lamf',.02),W)
    T=Body(); T.v=[f(*[q*1.022 for q in sciana(2*pi*k/n,t)],h(2*pi*k/n)*t+.002) for t in(.0,.1,.2,.29) for k in range(n)]; T.f=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(3) for k in range(n)]
    T.make('wstazka',toon('wstf',wst),W,solid=.002)
    G=Body()   # kokarda na lewym boku
    for x0,x1,r0,r1 in((0,.03,.007,.017),(0,-.03,.007,.017)): G.limb(f(x0-.005,.111,.018),f(x1-.005,.108,.018),[(0,r0*s),(1,r1*s)],.35)
    G.ball(f(-.005,.112,.018),.008*s,.007*s,.011*s,R); G.make('kokarda',toon('wstf2',.03),W)
# ---------------------------------------------------------------- twarz
def glowa_org(W,c,R,s=1.06):
    b=Body(); f=lambda x,y,z:V(c)+R@V((x*s,y*s,z*s)); B=lambda x,y,z,a,q,h:b.ball(f(x,y,z),a*s,q*s,h*s,R)
    B(-.022,0,.035,.104,.088,.1); B(.02,0,.045,.085,.08,.085); B(.03,0,-.035,.062,.058,.085); B(.052,0,-.088,.038,.032,.04); B(-.03,0,-.03,.07,.068,.07); B(.07,0,.03,.024,.058,.014)
    for q in(1,-1): B(.04,.038*q,-.03,.04,.026,.034); B(.02,.036*q,-.05,.045,.026,.05)
    b.spike(f(.08,0,.018),f(.112,0,-.032),.013*s,.75); B(.094,0,-.034,.013,.013,.009); B(.08,0,-.068,.013,.024,.009); B(.076,0,-.083,.013,.021,.009)
    b.make('gb',toon('skoral',.8),W,.0055*s,22)
    z=Body(); z.limb(f(-.045,0,-.25),f(-.025,0,-.04),[(0,.058*s),(1,.05*s)]); z.make('szyja',toon('skoralc',.8),W,.008,4)
    e=Body()
    for q in(1,-1): e.ball(f(.068,.041*q,.004),.017*s,.029*s,.0175*s,R@M.Rotation(.72*q,3,'Z')@M.Rotation(.34*q,3,'X'),22,16)
    e.make('oczy',toon('oko',0,spec=.3),W); p=Body()
    for q in(1,-1): p.limb(f(.0905,.013*q,.0085),f(.074,.058*q,.0275),[(0,.0085*s),(.5,.0115*s),(1,.007*s)],1)   # ciężka powieka, opadająca ku nosowi
    p.make('powieka',toon('skoral',.8),W); u=Body()
    u.loft([(f(.083,-.025,-.0785),.0018*s,.0018*s,(0,1,0)),(f(.0925,-.01,-.0755),.0026*s,.0024*s,(0,1,0)),(f(.0935,0,-.0755),.0026*s,.0024*s,(0,1,0)),(f(.0925,.01,-.0755),.0026*s,.0024*s,(0,1,0)),(f(.083,.025,-.0785),.0018*s,.0018*s,(0,1,0))],6)
    for q in(1,-1):
        u.ball(f(.103,.0075*q,-.0405),.004*s,.0028*s,.0035*s,R)
        for z0 in(-.024,-.034,-.044): u.limb(f(-.004,.0705*q,z0+.004),f(.012,.0675*q,z0),[(0,.0016*s),(1,.0022*s)])   # skrzelowate nacięcia zamiast uszu
    u.make('usta',toon('czern',0),W)
# ---------------------------------------------------------------- człowiek Organizacji
TO=Tors([(-.02,.145,.112),(.06,.148,.114),(.13,.15,.115),(.25,.17,.125),(.37,.2,.14),(.45,.214,.137),(.52,.186,.112),(.57,.115,.09)])
def organizacja(typ='org'):
    """org: czarny trencz i pałka; str: jasny trencz, pas z ładunkami i długi pistolet; dyr: biały płaszcz i długie czerwone ostrze"""
    ton,kap,wst,spo=dict(org=(.085,.085,.012,.03),str=(.13,.02,.6,.018),dyr=(.82,.82,.02,.02),cien=(.028,.028,.6,.02),lac=(.15,.15,.02,.05),cen=(.07,.07,.02,.03))[typ]; dl_=1.46 if typ=='cien' else 1   # dl_: długość płaszcza
    p,j=szkielet({}); j['hd']=j['hd']-V((0,0,.05)); W=swiat(0,0,0); up=Zz; H,N=j['pel'],j['nb']; T=toon('trencz',ton); P=TO.przod
    b=Body()
    for n in'lr':
        noga(b,j,n,1.02); A=j[n+'a']; K=j[n+'k']; b.limb(K+(A-K)*.35,A+V((.004,0,.0)),[(0,.066),(.6,.062),(1,.066)])
    b.loft([(H-up*.07,.12,.09,up),(H,.15,.108,up),(H+up*.12,.138,.098,up)],20); b.make('nogi',toon('spodnieo',spo),W,.011,4); polbuty(j,W)
    k=Body(); TO.skora(k)
    for s,n in((1,'l'),(-1,'r')):
        S,E,w=j[n+'s'],j[n+'e'],j[n+'w']; k.limb(S-V((0,.09*s,0)),S+V((0,.055*s,-.002)),[(0,.086),(1,.089)]); k.limb(S,E,[(0,.088),(.4,.077),(1,.069)]); d=w-E
        k.loft([(E-d*.12,.05,.05,d),(E,.069,.069,d),(E+d*.45,.065,.067,d),(E+d*.86,.067,.069,d),(E+d*.99,.07,.072,d)],20)
    k.make('gora',T,W,.0115,4)
    # koszula, krawat, klapy, kołnierz
    q=Body(); V0=lambda v:.058*(1-v)+.004; siatka(q,[[P((2*k/10-1)*V0(i/8),.585-.255*i/8,.006 if i else .0) for k in range(11)] for i in range(9)]); q.make('koszula',toon('koszula',.85 if typ!='dyr' else .03),W)
    q=Body(); siatka(q,[[P((2*k/6-1)*(.015+.013*min(1,v*1.6))*(1 if v<.93 else 1-(v-.93)*9),.55-.2*v,.0125+.004*(1-(2*k/6-1)**2)) for k in range(7)] for v in[i/12 for i in range(13)]]); q.ball(P(0,.555,.012),.012,.017,.014); q.make('krawat',toon('krawat',.02) if typ!='dyr' else MT['czerw'],W)
    q=Body()
    for s in(1,-1):
        P_=[]
        for i in range(13):
            v=i/12; wn=.062*(1-v)+.006; zw=.6-.29*v; ze=.056*(1-v)**.55+(.03 if v<.36 else .0)+.006
            P_.append([P(s*(wn+ze*t),zw-.012*t+(.02*t if v<.36 else 0),.012+.012*sin(pi*t)) for t in(0,.25,.5,.75,1)])
        siatka(q,P_[:5]); siatka(q,P_[4:])
    ms(q,'klapy',T,W,.007)
    q=Body(); n=40; L=[]
    for r in range(5):
        v=r/4
        for t in range(n+1):
            a=.62+(2*pi-1.24)*t/n; b_=max(0,-cos(a)); hh=.03+.052*b_; rr=.08+.004*v-.006*b_*v; L.append(N+V((cos(a)*rr-.012+.012*v*b_,sin(a)*(rr+.012),-.012+hh*v)))
    q.v=L; q.f=[(r*(n+1)+t,r*(n+1)+t+1,(r+1)*(n+1)+t+1,(r+1)*(n+1)+t) for r in range(4) for t in range(n)]
    L=[]; i=len(q.v)
    for r in range(5):
        v=r/4
        for t in range(n+1): a=.5+(2*pi-1.)*t/n; b_=max(0,-cos(a)); L.append(N+V((cos(a)*(.082+.04*v)-.012+.012*b_*(1-v),sin(a)*(.096+.052*v),.02+.052*b_-(.052+.012*b_)*v)))
    q.v+=L; q.f+=[(i+r*(n+1)+t,i+r*(n+1)+t+1,i+(r+1)*(n+1)+t+1,i+(r+1)*(n+1)+t) for r in range(4) for t in range(n)]; ms(q,'kolnierzo',T,W,.007,.9)
    # dół płaszcza
    wv=lambda a,ph:1+.055*sin(a*5+ph); f=Body(); f.loft([(H+up*.12,.16,.125,up),(H+up*.03,.18,.143,up),(H-up*.1,.208,.176,up,lambda a:wv(a,1)),(H-up*.26*dl_,.24,.214,up,lambda a:wv(a,2)),(H-up*.42*dl_,.272,.25,up,lambda a:1+.085*sin(a*5+2.2)),(H-up*.6*dl_,.305,.288,up,lambda a:1+.11*sin(a*5+2.5))],48,False)
    f.f=[q for i,q in enumerate(f.f) if i<48 or abs(((i%48)+.5)/48*360-270)>31]; f.make('kurtka',T,W,solid=.011)
    # pasek z klamrą, guziki, pagony, paski na mankietach
    q=Body(); q.loft([(H+up*.068,.181,.143,up),(H+up*.112,.172,.135,up)],40,False); q.make('pas',toon('pasekt',.045),W,solid=.009)
    q=Body(); c=V((.158,-.018,H0+.09)); [q.limb(c+V((0,a,b_)),c+V((0,a2,b2)),[(0,.0048),(1,.0048)]) for a,b_,a2,b2 in((-.026,-.028,.026,-.028),(.026,-.028,.026,.028),(.026,.028,-.026,.028),(-.026,.028,-.026,-.028),(0,-.028,0,.028))]; q.make('klamra',toon('metalj',.55),W)
    q=Body()
    for z in(.29,.21,.14):
        for y in(.052,-.052): q.ball(P(y,z,.004),.0065,.0125,.0125,None,12,6)
    q.make('guziki',toon('guzik',.4),W); q=Body()
    for s,n in((1,'l'),(-1,'r')): siatka(q,[[V((x*(1-.25*t),s*(.105+.105*t),H0+.5925-.013*t-abs(x)*.16)) for x in(-.024,-.008,.008,.024)] for t in(0,.33,.66,1)])
    ms(q,'pagony',T,W,.007); q=Body(); g=Body()
    for n in'lr': E,w=j[n+'e'],j[n+'w']; d=w-E; q.loft([(E+d*.83,.0705,.0725,d),(E+d*.91,.0715,.0735,d)],22,False); g.ball(E+d*.87+V((-.0,0,-.0745)),.011,.011,.006)
    q.make('mankiet',toon('pasekt',.045),W,solid=.005); g.make('szwyo',toon('guzik',.4),W)
    rekawice(j,W,.03,.98); R=rotR(j)
    if typ in DOD: DOD[typ](j,W,R); return
    glowa_org(W,j['hd'],R); fedora(W,j['hd']+R@V((-.014,0,.076)),R,.985,ton=kap,wst=wst)
    if typ=='str':   # długi pistolet w osi przedramienia, bandolier z ładunkami
        dd=j['rd']; o=j['rw']+dd*.08; g=Geo(); g.m=W; ci=toon('czarnap',.02); me=toon('metalb',.3); bi=toon('metalj',.55); K=lambda m,y0,y1,x0,x1,z0,z1: g.box(m,min(x0,x1),min(-y0,-y1)+o.y,z0+o.z,abs(x1-x0),abs(y1-y0),z1-z0)
        K(ci,-.045,.24,.035,.078,-.024,.03); K(me,-.02,.2,.078,.09,-.014,.02); g.rod(bi,o+V((.056,-.24,.006)),o+V((.056,-.62,.006)),.0135,12); g.rod(ci,o+V((.056,-.5,.006)),o+V((.056,-.64,.006)),.021,12); g.rod(MT['czerw'],o+V((.056,-.26,.034)),o+V((.056,-.46,.034)),.005,8); [g.rod(me,o+V((.056,-.27-.055*q,.006)),o+V((.056,-.285-.055*q,.006)),.0195,12) for q in range(4)]
        g.rod(ci,o+V((.056,-.05,.052)),o+V((.056,-.19,.052)),.0155,12); g.rod(MT['czerw'],o+V((.056,-.19,.052)),o+V((.056,-.194,.052)),.0125,12); [setattr(x,'name','bron') for x in g.out()]
        q=Body(); L=[]
        for i in range(33):
            a=-1.15+4.3*i/32; z=.44-.3*(.5-.5*cos((a+1.15)/4.3*2*pi)); L.append((TO.pow_(a-.35,z,.016),.004,.02,(-sin(a-.35),cos(a-.35),0)))
        q.loft(L,8); q.make('klapy',toon('pasekt',.045),W); q=Body()
        for i in(7,9,11,13,15): c=L[i][0]; n_=V((c.x,c.y,0)).normalized(); q.limb(c+n_*.012-Zz*.026,c+n_*.012+Zz*.026,[(0,.0085),(1,.0085)])
        q.make('guziki',MT['czerw'],W); return
    if typ=='dyr':   # długie, wąskie ostrze z czerwoną krawędzią
        dd=j['rd']; o=j['rw']+dd*.077+V((0,0,-.022)); q=(dd*.62+X*.78).normalized(); n_=q.cross(Zz).normalized(); g=Geo(); g.m=W; ci=toon('czarnap',.02); me=toon('metalj',.55); st=toon('stalb',.95)
        g.rod(ci,o-q*.13,o+q*.1,.0145,12); [g.rod(me,o+q*(.03*k-.12),o+q*(.03*k-.115),.0165,12) for k in range(8)]; g.rod(me,o-q*.15,o-q*.13,.02,12); g.rod(me,o+q*.1-n_*.055,o+q*.1+n_*.055,.011,8)
        P=[(.1,.017),(.9,.015),(1.12,.009),(1.22,0)]; vs=[]
        for l,a in P: vs+=[o+q*l+n_*a,o+q*l+Zz*.0045,o+q*l-n_*a,o+q*l-Zz*.0045]
        g.add(st,vs,[(i*4+a,i*4+(a+1)%4,i*4+4+(a+1)%4,i*4+4+a) for i in range(3) for a in range(4)]); g.rod(MT['czerw'],o+q*.12+n_*.017,o+q*1.1+n_*.011,.0055,6); [setattr(x,'name','bron') for x in g.out()]; return
    # pałka: rękojeść z oplotem, jelec, trzon, świecąca końcówka
    dd=j['rd']; o=j['rw']+dd*.077+V((0,0,-.022)); q=(dd*.5+X*.85).normalized(); g=Geo(); g.m=W; ci=toon('czarnap',.02); me=toon('metalb',.3)
    g.rod(ci,o-q*.1,o+q*.12,.0145,12); g.rod(me,o-q*.115,o-q*.1,.018,12); g.rod(me,o+q*.12,o+q*.132,.027,14); [g.rod(me,o+q*(.02*k-.09),o+q*(.02*k-.086),.0158,12) for k in range(10)]
    g.rod(toon('trzonb',.09),o+q*.132,o+q*.5,.0135,12); g.rod(me,o+q*.5,o+q*.515,.018,12); g.rod(MT['czerw'],o+q*.515,o+q*.76,.0155,12); g.rod(me,o+q*.76,o+q*.775,.0175,12); [setattr(x,'name','bron') for x in g.out()]
# ---------------------------------------------------------------- Porządkowy i Egzekutor
DOD={}   # głowy, broń i dodatki nowych frakcji (frakcje_t.py)
TP=Tors([(-.02,.148,.115),(.06,.152,.118),(.13,.156,.12),(.25,.178,.13),(.37,.208,.145),(.45,.22,.142),(.52,.188,.115),(.57,.11,.088)])
def pancerny(k=1,szef=False,typ='',bez=()):
    p,j=szkielet({}); j['hd']=j['hd']-V((0,0,.05)); W=swiat(0,0,0)@M.Scale(k,4); up=Zz; H,N=j['pel'],j['nb']; T1=toon('plyta1',.13 if not szef else .07); T2=toon('plyta2',.045); T3=toon('krawp',.42); G=1.24 if szef else 1.16 if typ=='trn' else 1.0
    OF=.02 if szef else 0; KO_=dict(la=6,lp=7,ra=10,rp=11,lu=13,lg=14,ru=17,rg=18); PL={}   # płyty zbierane według kości i odcienia
    def pl(ko,t=1): return PL.setdefault((ko,t),Body())
    # kombinezon pod pancerzem
    b=Body()
    for n in'lr': noga(b,j,n,1.04 if not szef else 1.17); A,K=j[n+'a'],j[n+'k']; b.limb(K+(A-K)*.5,A+up*.05,[(0,.06),(1,.052)])
    b.loft([(H-up*.07,.125,.095,up),(H,.155,.113,up),(H+up*.12,.145,.105,up)],20); b.make('nogi',toon('kombi',.03),W,.0115*k,4); but_b(j,W)
    q=Body(); (TP if not szef else Tors([(z,a*1.12,b_*1.12) for z,a,b_ in TP.T])).skora(q)
    for s,n in((1,'l'),(-1,'r')):
        S,E,w=j[n+'s'],j[n+'e'],j[n+'w']; q.limb(S-V((0,.09*s,0)),S+V((0,.05*s,0)),[(0,.084),(1,.086)]); q.limb(S,E,[(0,.084*G),(.4,.072*G),(1,.058*G)]); q.limb(E,w,[(0,.058*G),(.3,.06*G),(1,.043*G)])
    q.make('gora',toon('kombi',.03),W,.012*k,4)
    # tułów: dwie płyty piersiowe z grzbietem, segmenty brzucha, plecy z zasilaniem
    for s in(1,-1):
        TP.plat(pl(2),.335,.535,s*.03,s*1.32,.02*G+OF,kr=lambda u,v:(-.075*u*u*(1 if v>.5 else -.75)-.03*u*(v>.85),.016*sin(pi*min(1,u*1.25))*sin(pi*(.15+.75*v))))
        TP.plat(pl(2,2),.45,.565,s*1.0,s*2.1,.012*G+OF,n=12,kr=lambda u,v:(-.02*abs(2*u-1),.006))
    for i,(z0,z1) in enumerate(((.262,.33),(.195,.257),(.13,.19))): TP.plat(pl(1),z0,z1,-.95+.06*i,.95-.06*i,.014*G+OF,kr=lambda u,v:(.02*(2*u-1)**2,.008*(1-(2*u-1)**2)))
    for i,(z0,z1) in enumerate(((.24,.325),(.14,.23))):
        for s in(1,-1): TP.plat(pl(1,2),z0,z1,s*1.12,s*1.95,.01*G+OF,n=10,kr=lambda u,v:(.015*(2*u-1)**2,.004))
    TP.plat(pl(2),.31,.55,pi-1.05,pi+1.05,.018*G+OF,kr=lambda u,v:(-.05*(2*u-1)**2*(1 if v>.5 else -1),.014*(1-abs(2*u-1))))
    TP.plat(pl(1),.14,.3,pi-.75,pi+.75,.014*G+OF,kr=lambda u,v:(-.03*(2*u-1)**2*(1 if v>.5 else -1),.006))
    a=pl(2,2); a.loft([(V((-.17,0,H0+.33)),.052,.016,up),(V((-.182,0,H0+.36)),.066,.026,up),(V((-.186,0,H0+.49)),.066,.026,up),(V((-.176,0,H0+.52)),.05,.014,up)],8)
    a=pl(2,3); [a.limb(V((-.213,-.036,H0+z)),V((-.213,.036,H0+z)),[(0,.0045),(1,.0045)]) for z in(.38,.405,.43,.455)]
    a=pl(2,3); [a.loft([(TP.pow_(s*(.03+1.2*u),.445-.02*u,.0355+OF+.016*sin(pi*min(1,u*1.25))),.0028,.0028,(0,1,0)) for u in[i/8 for i in range(9)]],6) for s in(1,-1)]
    # kołnierz ochronny
    a=pl(2); n_=30; h_=.075 if not szef else .115
    siatka(a,[[N+V((cos(t)*(.1+.02*v)-.012-.02*v*max(0,-cos(t)),sin(t)*(.112+.022*v),-.005+(h_*(.35+.65*max(0,-cos(t))))*v)) for t in[.75+(2*pi-1.5)*i/n_ for i in range(n_+1)]] for v in(0,.35,.7,1)])
    # pas z ładownicami i osłony bioder
    a=Body(); a.loft([(H+up*.03,.19+OF,.152+OF,up),(H+up*.085,.178+OF,.14+OF,up)],36,False); a.make('pas',T2,W,solid=.011)
    a=Body(); c=V((.155+OF,0,H0+.058)); a.loft([(c-X*.006,.034,.026,X),(c+X*.016,.03,.022,X)],8); ms(a,'klamra',T3,W); a=pl(0,1)
    for u in(.62,1.0,1.38,2.1,2.5):
        for s in(1,-1): c=TP.pow_(s*u,.052,.052+OF); d=V((cos(s*u),sin(s*u),0)); a.loft([(c-up*.045-d*.004,.022,.016,up),(c-up*.036,.029,.021,up),(c+up*.018,.029,.021,up),(c+up*.03-d*.004,.024,.017,up)],8)
    for s,n in((1,'l'),(-1,'r')):
        h,K,A,t,S,E,w=[j[n+x] for x in'hkatsew']; L,D=n+'u',n+'g'; bk=KO_[L]; bg=KO_[D]; ba=KO_[n+'a']; bp=KO_[n+'p']; Y=V((0,s,0))
        skorupa(pl(bk),h,K,[(.02,.118*G),(.2,.12*G),(.36,.112*G)],Y+X*.25,1.0,.02,.1)            # osłona biodra
        skorupa(pl(bk),h,K,[(.3,.108*G),(.55,.1*G),(.84,.079*G)],X+Y*.45,1.25,.06,.07,gr=.008)       # udo
        skorupa(pl(bk,2),h,K,[(.36,.103*G),(.8,.08*G)],-X+Y*.3,1.0,.05,.05)
        skorupa(pl(bg),K,A,[(-.12,.07*G),(-.03,.094*G),(.05,.094*G),(.12,.074*G)],X,1.05,.035,.035,gr=.012)   # kolano
        skorupa(pl(bg),K,A,[(.13,.082*G),(.35,.083*G),(.8,.062*G)],X+Y*.15,1.45,.05,.04,gr=.012)     # goleń
        skorupa(pl(bg,2),K,A,[(.12,.072*G),(.35,.08*G),(.72,.06*G)],-X,1.1,.05,.05)
        a=pl(bg,3); a.limb(K+(A-K)*.2+X*.099,K+(A-K)*.72+X*.081,[(0,.0045),(1,.0045)])
        # ramię, przedramię, naramienniki z trzech łusek
        skorupa(pl(ba),S,E,[(.42,.082*G),(.9,.068*G)],up,1.25,.05,.05,gr=.006); d=(w-E)
        skorupa(pl(bp),E,w,[(.08,.071*G),(.35,.074*G),(.9,.056*G)],up,1.9,.05,.05,gr=.008); skorupa(pl(bp,2),E,w,[(.15,.066*G),(.85,.052*G)],-up,.9,.05,.05)
        skorupa(pl(bp),E,w,[(-.13,.06*G),(-.03,.079*G),(.06,.074*G)],up-X*.3,.95,.03,.03,gr=.01); a=pl(bp,3); a.limb(E+d*.3+up*.086*G,E+d*.8+up*.07*G,[(0,.004),(1,.004)])
        for i in range(3 if not szef else 4):
            o=.03*i; rr=(.116-.006*i)*(1.12 if szef else 1); skorupa(pl(ba,1 if i%2==0 or szef else 2),S+Y*(-.075+o*1.25),S+Y*(.03+o*1.6),[(0,rr*.93),(.35,rr),(1,rr*.93)],up,1.42-.1*i,.12,.18,n=20,sr=V((0,0,-.012-.006*i)))
        c=Body(); dlonie=c
    rekawice(j,W,.035,1.06)
    for (ko,t),b_ in PL.items():
        if ko in bez: continue
        ms(b_,f'plyta{t}@{ko}',{1:T1,2:T2,3:T3}[t],W,.009*k if t<3 else 0,.5)
    if typ in DOD: DOD[typ](j,W,rotR(j),k); return
    # hełm: gładka skorupa, osłona szczęki, wizjer, tarcze przy uszach, grzebień
    R=rotR(j); c=j['hd']; f=lambda x,y,z:V(c)+R@V((x,y,z)); h=Body(); B=lambda x,y,z,a,q,e:h.ball(f(x,y,z),a,q,e,R,20,14)
    B(-.014,0,.034,.127,.108,.118); B(.02,0,-.01,.1,.092,.1); B(-.03,0,-.035,.095,.09,.08); h.make('helm@4',toon('helmb',.12 if not szef else .06),W,.0075*k,8)
    z=Body(); z.limb(f(-.045,0,-.25),f(-.02,0,-.05),[(0,.062),(1,.064)]); z.make('szyja',toon('kombi',.03),W,.01*k,3)
    m=Body(); m.loft([(f(.03,0,-.055),.084,.052,(1,0,-.12)),(f(.075,0,-.062),.07,.052,(1,0,-.12)),(f(.112,0,-.07),.044,.04,(1,0,-.12)),(f(.126,0,-.074),.026,.027,(1,0,-.12))],14); ms(m,'szczeka@4',T1,W)
    m=Body(); [m.limb(f(.114,y,-.088),f(.122,y,-.058),[(0,.0035),(1,.0035)]) for y in(-.024,-.012,0,.012,.024)]; 
    for s in(1,-1): m.ball(f(-.012,.1*s,-.012),.03,.012,.034,R,16,8)
    m.make('kratka@4',T2,W)
    m=Body(); [m.limb(f(-.012,.111*s,-.012),f(-.03,.112*s,.09),[(0,.004),(1,.0025)]) for s in((1,) if not szef else ())]; [m.ball(f(-.012,.11*s,-.012),.012,.006,.014,R,12,6) for s in(1,-1)]; m.make('ucho@4',T3,W)
    m=Body(); n_=22; vis=lambda a,z,o:f(cos(a)*(.124+o)-.004,sin(a)*(.104+o),z-.02*(1-cos(a)))   # wizjer owinięty wokół twarzy
    pas_=((-.012,.024),) if not szef else ((-.02,-.008),(.0,.012),(.02,.032))
    for z0,z1 in pas_: siatka(m,[[vis(a,z0+(z1-z0)*v,.0045+.004*sin(pi*v)) for a in[-1.12+2.24*i/n_ for i in range(n_+1)]] for v in(0,.33,.66,1)])
    m.make('wizjer@4',MT['czerw'],W); m=Body()
    for z0 in((-.022,.034) if not szef else (-.03,.042)): m.loft([(vis(a,z0,.004),.007,.0065,(-sin(a),cos(a),0)) for a in[-1.25+2.5*i/n_ for i in range(n_+1)]],8)
    m.make('ramka@4',T2,W)
    m=Body()   # niski grzebień; u Egzekutora dwa ścięte do tyłu
    for y0 in((0,) if not szef else (.05,-.05)):
        P=[]; hg=.016 if not szef else .03
        for i in range(15):
            a=.55+2.0*i/14; q=sin(pi*i/14)**.6; e=hg*q; w_=.012; r0=lambda o,y:f(cos(a)*(.127+o)-.014-(o*.5 if szef else 0),y0+y,.034+sin(a)*(.118+o)*(.97 if y0 else 1)-(.012 if y0 else 0)); P.append([r0(-.012,w_),r0(e*.7,w_*.7),r0(e,0),r0(e*.7,-w_*.7),r0(-.012,-w_)])
        siatka(m,P)
    ms(m,'grzebienp@4',T3 if not szef else T1,W,0,.5)
    if szef:   # rdzeń na piersi i rury zasilania
        m=Body(); c=TP.przod(0,.43,.072); [m.loft([(c+V((cos(t)*0,cos(t)*r,sin(t)*r)),.0055,.0055,(0,-sin(t),cos(t))) for t in[2*pi*i/24 for i in range(25)]],8) for r in(.046,)]; m.ball(c-X*.006,.014,.028,.028,None,18,8); m.make('wizjer@2',MT['czerw'],W)
        m=Body(); [m.loft([(V((-.2+.0*u,s*(.05+.03*u),H0+.47+.12*sin(pi*u)*1-.02*u)),.014,.014,(0,s,.2)) for u in[i/8 for i in range(9)]],10) for s in(1,-1)]; m.make('rury@2',T2,W)
    # broń
    dd=j['rd']; o=j['rw']+dd*.077+V((0,0,-.022)); q=(dd*.55+X*.8).normalized(); g=Geo(); g.m=W; ci=toon('czarnap',.02); me=toon('metalb',.3)
    if szef:
        t=o+q*.92; n_=q.cross(V((0,0,1))).normalized(); z_=q.cross(n_); g.rod(ci,o-q*.3,o+q*.2,.021,14); [g.rod(me,o+q*(.05*i-.27),o+q*(.05*i-.262),.0235,14) for i in range(10)]; g.rod(me,o-q*.335,o-q*.3,.03,14); g.rod(toon('trzonb',.09),o+q*.2,t-q*.13,.019,14); g.rod(me,o+q*.2,o+q*.225,.03,14); g.rod(me,t-q*.16,t-q*.12,.04,14)
        a=toon('mlotb',.16); g.rod(a,t-n_*.13,t+n_*.13,.098,8); g.rod(ci,t-n_*.15,t-n_*.13,.085,8); g.rod(ci,t+n_*.13,t+n_*.15,.085,8); [g.rod(a,t+n_*(s*.15),t+n_*(s*.25),.122,8) for s in(1,-1)]; [g.rod(me,t+n_*(s*.25),t+n_*(s*.268),.108,8) for s in(1,-1)]; [g.rod(MT['czerw'],t+n_*(s*.143-.004),t+n_*(s*.143+.004),.1,16) for s in(1,-1)]; g.rod(MT['czerw'],t-n_*.03,t+n_*.03,.1035,8); g.rod(me,t+q*.08,t+q*.13,.03,8)
    else:
        g.rod(ci,o-q*.11,o+q*.11,.0165,12); [g.rod(me,o+q*(.022*i-.1),o+q*(.022*i-.095),.018,12) for i in range(9)]; g.rod(me,o+q*.11,o+q*.13,.032,8); g.rod(toon('trzonb',.09),o+q*.13,o+q*.3,.0195,8)
        for i in range(4): g.rod(MT['czerw'],o+q*(.3+.1*i),o+q*(.385+.1*i),.0185,10); g.rod(me,o+q*(.385+.1*i),o+q*(.4+.1*i),.0235,10)
        [g.rod(me,o+q*.7+V((0,0,s*.012)),o+q*.735+V((0,0,s*.012)),.004,6) for s in(1,-1)]
    [setattr(x,'name','bron') for x in g.out()]

def tarcza():
    """wygięta tarcza szturmowa na lewym przedramieniu; po gardzie zasłania cały tułów"""
    k=1.04; j=szkielet({})[1]; W=swiat(0,0,0)@M.Scale(k,4); z0=j['le'].z+.115; Y0,Y1=.05,1.13; n=16; m=14; HX=.3; f=lambda x,y,o=0:V((x,Y0+(Y1-Y0)*y,z0+o-.42*x*x-.05*(2*y-1)**2))
    def brzeg(y): q=max(0,abs(2*y-1)-.8)/.2; return HX*(1-.22*q*q)
    b=Body(); siatka(b,[[f((2*i/n-1)*brzeg(r/m),r/m) for i in range(n+1)] for r in range(m+1)]); ms(b,'plyta1@7',toon('tarczap',.14),W,.014)
    b=Body(); R=[(-1,r/m) for r in range(m+1)]+[(2*i/n-1,1) for i in range(1,n+1)]+[(1,1-r/m) for r in range(1,m+1)]+[(1-2*i/n,0) for i in range(1,n)]; P=[f(a*brzeg(y),y,.004) for a,y in R]
    for a,c in zip(P,P[1:]+P[:1]): b.limb(a,c,[(0,.0155),(1,.0155)])
    for y in(.36,.64): [b.limb(f((2*i/8-1)*HX*.94,y,.012),f((2*(i+1)/8-1)*HX*.94,y,.012),[(0,.009),(1,.009)]) for i in range(8)]
    b.make('plyta2@7',toon('plyty2',.05),W,shade=True)
    b=Body(); siatka(b,[[f((2*i/12-1)*.19,.735+.085*v,.017) for i in range(13)] for v in(0,1)]); b.make('wizjer@7',toon('polysk',.03),W,shade=False)
    b=Body(); [b.limb(f((2*i/10-1)*.2,.71,.02),f((2*(i+1)/10-1)*.2,.71,.02),[(0,.0065),(1,.0065)]) for i in range(10)]; b.make('czerw@7',MT['czerw'],W)
    b=Body(); [b.limb(f(q*.17,.18+.1*t,.016),f(q*.17,.24+.1*t,.016),[(0,.012),(1,.012)]) for q in(-1,1) for t in range(1)]; b.limb(V((0,.5,z0-.03)),V((0,.72,z0-.03)),[(0,.012),(1,.012)]); b.make('kratka@7',toon('plyty2',.05),W)
TG=Tors([(-.02,.13,.1),(.06,.132,.1),(.13,.132,.1),(.25,.15,.11),(.37,.178,.125),(.45,.19,.122),(.52,.168,.1),(.57,.1,.08)])
def goniec():
    """szczupły, w obcisłym kombinezonie i kapturze; biała maska z czerwoną szczeliną, dwa krótkie noże"""
    p,j=szkielet({}); j['hd']=j['hd']-V((0,0,.055)); W=swiat(0,0,0); up=Zz; H,N=j['pel'],j['nb']; ko=toon('kombig',.02); ja=toon('pasyg',.3); ci=toon('czarnap',.02); T=toon('kurtkag',.045)
    b=Body()
    for n in'lr': noga(b,j,n,.9)
    b.loft([(H-up*.07,.11,.085,up),(H,.136,.1,up),(H+up*.12,.128,.094,up)],20); b.make('nogi',ko,W,.011,4); but_b(j,W)
    k=Body(); TG.skora(k)
    for s,n in((1,'l'),(-1,'r')): S,E,w=j[n+'s'],j[n+'e'],j[n+'w']; k.limb(S-V((0,.09*s,0)),S+V((0,.045*s,0)),[(0,.074),(1,.074)]); k.limb(S,E,[(0,.074),(.4,.06),(1,.048)]); k.limb(E,w,[(0,.048),(.3,.052),(1,.036)])
    k.make('gora',T,W,.011,4)
    # paski: uprząż na krzyż, pas, owijki na przedramionach i łydkach
    q=Body()
    for s in(1,-1): q.loft([(TG.pow_(s*a,.5-.1*abs(a)*1.05,.007),.004,.0165,(-sin(s*a)*s,cos(s*a)*s,-.35)) for a in[-.25+2.6*i/20 for i in range(21)]],8)
    q.make('klapy',ja,W); q=Body(); q.loft([(H+up*.075,.15,.117,up),(H+up*.115,.146,.114,up)],36,False); q.make('pas',ci,W,solid=.012)
    for n,k1,k2 in(('l',7,14),('r',11,18)):
        E,w,K,A=j[n+'e'],j[n+'w'],j[n+'k'],j[n+'a']; d=w-E; a=Body(); [a.loft([(E+d*t,.0535-.012*t,.0535-.012*t,d),(E+d*(t+.055),.0535-.012*t,.0535-.012*t,d)],16) for t in(.25,.4,.55,.7,.85)]; a.make(f'plyta1@{k1}',ja,W,solid=.003)
        d=A-K; a=Body(); [a.loft([(K+d*t,.068-.016*t,.068-.016*t,d),(K+d*(t+.04),.067-.016*t,.067-.016*t,d)],16) for t in(.14,.24,.34,.44)]; a.make(f'plyta2@{k2}',ja,W,solid=.003)
    rekawice(j,W,.03,.95); R=rotR(j); c=j['hd']; f=lambda x,y,z:V(c)+R@V((x,y,z))
    z=Body(); z.limb(f(-.045,0,-.25),f(-.02,0,-.05),[(0,.055),(1,.055)]); z.make('szyja',ko,W,.01,3)
    # kaptur ze szpicem ku tyłowi i maska
    h=Body(); n_=30; m_=16; L=[]
    for i in range(m_+1):
        t=.16+(pi-.42)*i/m_
        for u in range(n_): a=2*pi*u/n_; bk=max(0,-cos(a)); L.append(f(-.012+cos(a)*sin(t)*(.128+.03*bk*sin(t)),sin(a)*sin(t)*.112,.02+cos(t)*.137+.012*bk*sin(t)-(.03*(i/m_)**3)))
    h.v=L; h.f=[(i*n_+u,(i+1)*n_+u,(i+1)*n_+(u+1)%n_,i*n_+(u+1)%n_) for i in range(m_) for u in range(n_) if not(cos(2*pi*(u+.5)/n_)>.62-.1*sin(pi*i/m_) and 3<i<14)]; h.f.append(tuple(range(n_))); h.make('kapturg@4',T,W,solid=.012)
    k=Body(); k.loft([(N+V((-.012,0,-.03)),.15,.12,up),(N+V((-.02,0,.02)),.125,.112,up),(N+V((-.022,0,.075)),.104,.1,up)],26,False); k.make('kolnierzo',T,W,solid=.012)
    g=Body(); g.ball(f(-.002,0,.0),.092,.077,.105,R,24,16); g.ball(f(.04,0,-.05),.055,.05,.06,R,20,12); g.make('gb@4',toon('maska',.86),W,.007,6)
    e=Body(); vis=lambda a,z,o:f(-.002+cos(a)*(.092+o),sin(a)*(.077+o),z)
    e.loft([(vis(a,.022-.03*abs(a)**1.5*0+.012*abs(a),.002),.0032,.0085*(1-.55*abs(a)),(-sin(a),cos(a),0)) for a in[-.86+1.72*i/16 for i in range(17)]],8); e.make('wizjer@4',MT['czerw'],W); e=Body(); [e.limb(f(.088,y,-.03-.02*abs(y)*20),f(.082,y*1.1,-.075),[(0,.0028),(1,.0022)]) for y in(-.028,-.01,.01,.028)]; e.make('kratka@4',ci,W)
    # noże: krótkie, odwrócone
    for n,kb in(('l',8),('r',12)):
        d=j[n+'d']; o=j[n+'w']+d*.077+V((0,0,-.02)); q=(X*.96+d*.28).normalized(); y=q.cross(up).normalized(); g=Geo(); g.m=W; g.rod(ci,o-q*.075,o+q*.06,.0125,10); g.rod(ja,o+q*.06,o+q*.07,.02,10); P=[(.07,.013),(.27,.0165),(.36,.001)]; vs=[]
        for l,a in P: vs+=[o+q*l+up*a,o+q*l+y*.004,o+q*l-up*a,o+q*l-y*.004]
        g.add(toon('stalb',.95),vs,[(i*4+a,i*4+(a+1)%4,i*4+4+(a+1)%4,i*4+4+a) for i in range(2) for a in range(4)]); g.rod(MT['czerw'],o+q*.075-up*.0135,o+q*.29-up*.0155,.0055,6); [setattr(x,'name',f'noz@{kb}') for x in g.out()]
