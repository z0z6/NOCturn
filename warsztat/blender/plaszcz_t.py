"""Bohater w lekkim płaszczu z opuszczonym kapturem; pancerz jest pod spodem"""
from porz_t import *
def but_b(j,W):
    """but z cholewką, podeszwą, obcasem, noskiem i sznurowaniem; stopa ma 28 cm przy wzroście 1,85 m"""
    U=Body(); P=Body(); S=Body(); X=V((1,0,0)); Zz=V((0,0,1))
    for s,n in((1,'l'),(-1,'r')):
        a=j[n+'a']; y=a.y+.004*s; o=lambda x,dy,z:V((x,y+dy*s,z))
        U.loft([(o(-.078,0,.058),.016,.022,X),(o(-.07,0,.06),.03,.037,X),(o(-.045,0,.067),.0385,.05,X),(o(-.01,0,.074),.0415,.058,X),(o(.03,0,.066),.0415,.049,X),(o(.075,.002,.052),.0445,.0375,X),(o(.12,.004,.043),.0485,.03,X),(o(.16,.002,.039),.046,.0265,X),(o(.19,-.002,.036),.035,.022,X),(o(.207,-.004,.033),.016,.014,X)],18)
        U.loft([(o(-.006,0,.07),.043,.05,Zz),(o(-.006,0,.12),.046,.051,Zz),(o(-.008,0,.17),.05,.054,Zz),(o(-.01,0,.225),.0555,.06,Zz),(o(-.01,0,.255),.058,.063,Zz)],18)
        out=[(-.084,.0),(-.079,.022),(-.06,.036),(-.02,.038),(.03,.036),(.08,.046),(.125,.052),(.165,.048),(.197,.032),(.214,.008),(.214,-.012),(.197,-.034),(.16,-.045),(.12,-.047),(.07,-.041),(.02,-.034),(-.03,-.036),(-.062,-.034),(-.079,-.02)]
        def plyta(pts,z0,z1):
            i=len(P.v); m=len(pts); P.v+=[o(x,q,z0) for x,q in pts]+[o(x,q,z1) for x,q in pts]; P.f+=[tuple(i+t for t in range(m))[::-1],tuple(i+m+t for t in range(m))]+[(i+t,i+(t+1)%m,i+m+(t+1)%m,i+m+t) for t in range(m)]
        plyta(out,.016,.03); plyta([(x,q) for x,q in out if x<-.015]+[(-.012,-.034)][:0],.0,.017); plyta([(x*.985,q*.97) for x,q in out if x>.05],.003,.017)
        for t in range(5):
            x=.092-.019*t; z=.0815+.0125*t+(.004 if t>2 else 0); S.limb(o(x,-.024,z-.006),o(x-.004,.024,z-.006),[(0,.0032),(.5,.0042),(1,.0032)])
        S.loft([(o(-.01,0,.243),.0595,.0645,Zz),(o(-.01,0,.257),.0602,.0652,Zz)],18,False); S.loft([(o(-.007,0,.118),.0478,.0535,Zz),(o(-.007,0,.13),.0485,.054,Zz)],18,False)
    U.make('but2',toon('butb',.05),W,.0085,3); P.make('podeszwa',toon('podeszwa',.34),W,shade=False); S.make('sznurowki',toon('sznur',.3),W)
def glowa_lysa(W,c,R):
    """ta sama twarz, bez włosów; czaszka z wyraźnym czołem, ciemieniem i potylicą"""
    przed=set(D.objects); glowa_boh(W,c,R,czaszka=False)
    for x in set(D.objects)-przed:
        if x.name.split('.')[0]=='wlosy': D.objects.remove(x,do_unlink=True)
def bohater_plaszcz(jasny=.165):
    p,j=szkielet({}); j['hd']=j['hd']-V((0,0,.05)); W=swiat(0,0,0); up,fw=j['up'],j['fw']; H,C,Z,N=j['pel'],j['ch'],j['cz'],j['nb']; T=toon('plaszczj',jasny)
    # nogi i buty w jednej siatce, bez szczelin w kolanach
    b=Body()
    for n in'lr': noga(b,j,n,.98)
    b.loft([(H-up*.07,.12,.09,up),(H,.15,.108,up),(H+up*.12,.138,.098,up)],20); b.make('nogi',toon('spodnieb',.045),W,.012,4); but_b(j,W)
    # góra płaszcza razem z rękawami: jedna skóra
    k=Body(); k.loft([(H-up*.0,.14,.105,up),(H+up*.06,.15,.113,up),(H+up*.13,.158,.121,up),(Z,.168,.125,up),(Z+up*.12,.2,.138,up),(C-up*.05,.216,.135,up),(C+up*.02,.19,.112,up),(C+up*.07,.115,.09,up)],24)
    for s,n in((1,'l'),(-1,'r')):
        S,E,w=j[n+'s'],j[n+'e'],j[n+'w']; k.limb(S-V((0,.09*s,0))+up*.0,S+V((0,.05*s,0)),[(0,.085),(1,.086)]); k.limb(S,E,[(0,.086),(.4,.076),(1,.068)]); d=w-E
        k.loft([(E-d*.12,.05,.05,d),(E,.068,.068,d),(E+d*.45,.066,.068,d),(E+d*.86,.07,.072,d),(E+d*.99,.074,.076,d)],20)
    k.make('gora',T,W,.013,5)
    # mankiety z cienką linią energii
    m=Body(); c=Body()
    for n in'lr':
        E,w=j[n+'e'],j[n+'w']; d=w-E; m.loft([(E+d*.93,.0685,.0705,d),(E+d*1.02,.071,.073,d)],20,False); c.loft([(E+d*.9,.0715,.0735,d),(E+d*.925,.0715,.0735,d)],20,False)
    m.make('mankiet',toon('mankiet',.05),W,solid=.008); c.make('szwy',MT['cyan'],W)
    # dół płaszcza: rozcięty z przodu, lekko marszczony
    wv=lambda a,ph:1+.06*sin(a*5+ph); f=Body(); f.loft([(H+up*.13,.17,.133,up),(H+up*.03,.188,.15,up),(H-up*.1,.212,.18,up,lambda a:wv(a,1)),(H-up*.24,.24,.214,up,lambda a:wv(a,2)),(H-up*.38,.268,.247,up,lambda a:1+.09*sin(a*5+2.2)),(H-up*.52,.292,.274,up,lambda a:1+.12*sin(a*5+2.5))],48,False)
    f.f=[q for i,q in enumerate(f.f) if i<48 or abs(((i%48)+.5)/48*360-270)>37]; f.make('kurtka',T,W,solid=.011)
    # pasek i listwa z przodu
    q=Body(); q.loft([(H+up*.07,.192,.153,up),(H+up*.12,.183,.145,up)],36,False); q.make('pas',toon('pasek',.05),W,solid=.01)
    # opuszczony kaptur: dwa miękkie wałki materiału wokół karku i worek zwisający na plecy
    h=Body(); n=30
    def walek(sx,sy,ox,oz,tyl,przod,r0,r1):
        P=[]
        for t in range(n):
            u=2*pi*t/n; b=max(0,-cos(u)); f_=max(0,cos(u)); P.append((N+V((ox+cos(u)*sx-b*b*.035,sin(u)*sy,oz+tyl*b-przod*f_)),r0+r1*b))
        i=len(h.v); m=10
        for t in range(n):
            c,rr=P[t]; d=(P[(t+1)%n][0]-P[t-1][0]).normalized(); q=V((c.x-N.x-ox,c.y,0)); q=(q-d*q.dot(d)).normalized(); z=d.cross(q)
            for a in range(m): h.v.append(c+(q*cos(2*pi*a/m)+z*sin(2*pi*a/m))*rr)
        for t in range(n):
            for a in range(m): h.f.append((i+t*m+a,i+((t+1)%n)*m+a,i+((t+1)%n)*m+(a+1)%m,i+t*m+(a+1)%m))
    walek(.098,.104,-.012,.035,.052,.05,.02,.014); walek(.122,.142,-.03,-.012,.02,.045,.03,.018)
    h.loft([(N+V(c),a,b,V(d)) for c,a,b,d in(((-.13,0,.055),.075,.035,(-.3,0,-1)),((-.17,0,.0),.115,.05,(-.2,0,-1)),((-.185,0,-.07),.118,.052,(0,0,-1)),((-.18,0,-.135),.088,.045,(.15,0,-1)),((-.165,0,-.19),.05,.032,(.25,0,-1)),((-.15,0,-.235),.014,.012,(.3,0,-1)))],16)
    h.make('kaptur',T,W,.011,3)
    w2=Body(); w2.v=[N+V((-.02,0,.02))]+[N+V((-.014+cos(2*pi*t/n)*.098-max(0,-cos(2*pi*t/n))**2*.03,sin(2*pi*t/n)*.1,.038+.05*max(0,-cos(2*pi*t/n))-.05*max(0,cos(2*pi*t/n)))) for t in range(n)]; w2.f=[(0,1+t,1+(t+1)%n) for t in range(n)]; w2.make('wnetrze',toon('podszewka',.02),W)
    t=Body(); [dlon(t,j,n) for n in'lr']; t.make('rekawice',toon('but',.05),W,.012,2)
    glowa_lysa(W,j['hd'],rotR(j))
    # ostrza i ich krawędzie: jak dotąd
    g=Body(); e=Body()
    for n in'lr':
        w,d=j[n+'w'],j[n+'d']; u=pr(d).normalized(); l=.78; o=w+u*.035-d*.1; i=len(g.v); P=[o+u*.028,o-u*.02,o+d*(l*.82)-u*.016,o+d*l+u*.02,o+d*(l*.86)+u*.03]; z=d.cross(u)*.009; g.v+=[a-z for a in P]+[a+z for a in P]
        g.f+=[tuple(i+q for q in range(5)),tuple(i+5+q for q in range(5))[::-1]]+[(i+q,i+5+q,i+5+(q+1)%5,i+(q+1)%5) for q in range(5)]; e.limb(o-u*.022,o+d*(l*.83)-u*.018,[(0,.0045),(1,.0045)])
    g.make('ostrza',toon('stal',.95,size=.99),W,shade=False); e.make('krawedz',D.materials['cyanj'],W)
