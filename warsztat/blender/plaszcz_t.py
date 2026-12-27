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
        if x.name.split('.')[0] in('wlosy','oczyb'): D.objects.remove(x,do_unlink=True)   # oczy zasłaniają okulary
def okulary(W,c,R):
    """cienka oprawka z jednym pasem szkła wokół oczu, zauszniki do uszu; w lewym zauszniku i w górnej krawędzi pracuje linia danych"""
    f=lambda x,y,z:V(c)+R@V((x,y,z)); L=lambda a,z,o=0:f(.012+cos(a)*(.094+o),sin(a)*(.0765+o),z-.004*(1-cos(a))); n=26; A=1.13
    ram=Body(); szk=Body(); lin=Body(); pas=lambda b,z,ry,rx,a0=-A,a1=A,o=0: b.loft([(L(a0+(a1-a0)*i/n,z(a0+(a1-a0)*i/n),o),ry,rx,(-sin(a0+(a1-a0)*i/n),cos(a0+(a1-a0)*i/n),0)) for i in range(n+1)],8)
    gora=lambda a:.0205; dol=lambda a:-.0165+.0135*max(0,1-abs(a)/.2)**1.5+.014*(abs(a)/A)**4   # wcięcie na nos
    P=[]
    for v in(0,.5,1): P.append([L(-A+2*A*i/n,dol(-A+2*A*i/n)*(1-v)+gora(0)*v,.0015*sin(pi*v)) for i in range(n+1)])
    i0=len(szk.v); [szk.v.extend(q) for q in P]; szk.f+=[(i0+a*(n+1)+k,i0+a*(n+1)+k+1,i0+(a+1)*(n+1)+k+1,i0+(a+1)*(n+1)+k) for a in range(2) for k in range(n)]
    pas(ram,gora,.0042,.0032); pas(ram,dol,.0022,.0022)
    for q in(1,-1):
        a=f(.012+cos(A)*.094,q*sin(A)*.0765,.0185); b_=f(.012,q*.0845,.018); d=f(-.03,q*.0885,.014); e=f(-.048,q*.0875,-.004)
        for u,v,r0,r1 in((a,b_,.0048,.0045),(b_,d,.0045,.0038),(d,e,.0038,.0026)): ram.limb(u,v,[(0,r0),(1,r1)])
        lin.limb(a+(b_-a)*.15+R@V((0,q*.0042,0)),b_+R@V((-.006,q*.0042,0)),[(0,.0019),(1,.0019)])
    pas(lin,lambda a:.0205,.0016,.0016,.38,1.02,.0032)
    bl=Body(); [bl.limb(a0,b0,[(0,.0021),(1,.0014)]) for a0,b0 in((L(.52,.0125,.0022),L(.34,-.0055,.0024)),(L(-.52,.0125,.0022),L(-.34,-.0055,.0024)))]; bl.make('blik@4',emit('blikszkla',.42,1,0),W)   # odblask
    ram.make('oprawka@4',toon('oprawka',.03),W); szk.make('szklo@4',emit('szklo',.033,1,0),W); lin.make('dane@4',MT['cyan'],W)
def egzo(j,W):
    """lekki egzoszkielet na płaszczu: szyny wzdłuż kości, przeguby w łokciach i kolanach, segmenty na kręgosłupie; na przedramionach prowadnice, z których wysuwają się ostrza"""
    O={}; jas,cie,lin=toon('egzoj',.42),toon('egzoc',.06),MT['cyan']; Zz=V((0,0,1)); X=V((1,0,0))
    def b(k,t):
        if (k,t) not in O: O[k,t]=Body()
        return O[k,t]
    def kloc(B,c,u,v,w,a,h,l,sc=.72):
        """podłużny klocek o ściętych krawędziach: u - bok, v - góra, w - długość"""
        i=len(B.v); 
        for t,q in((-1,.82),(-.93,1),(.93,1),(1,.82)):
            for x,y in((-1,0),(-1,.55),(-sc,1),(sc,1),(1,.55),(1,0)): B.v.append(V(c)+w*(l*t)+u*(a*x*q)+v*(h*y*(q if y else 1)))
        n=6; B.f+=[tuple(i+q for q in range(n))[::-1],tuple(i+3*n+q for q in range(n))]+[(i+r*n+q,i+r*n+(q+1)%n,i+(r+1)*n+(q+1)%n,i+(r+1)*n+q) for r in range(3) for q in range(n)]
    def tarcza(B,c,n_,r,g,k=20): B.loft([(V(c)-n_*g,r*.8,r*.8,n_),(V(c)-n_*g*.6,r,r,n_),(V(c)+n_*g*.6,r,r,n_),(V(c)+n_*g,r*.78,r*.78,n_)],k)
    for s,n in((1,'l'),(-1,'r')):
        S,E,w=j[n+'s'],j[n+'e'],j[n+'w']; Y=V((0,s,0)); ra,pr_=(6,7) if n=='l' else (10,11); q=lambda y,z,x=0:V((x,s*y,E.z+z))
        # ramię: szyna od barku do przegubu w łokciu
        kloc(b(ra,'c'),q(.255,.083),X,Zz,Y,.034,.017,.045); kloc(b(ra,'j'),q(.255,.097),X,Zz,Y,.019,.008,.032)
        for x in(-.016,.016): b(ra,'j').limb(q(.29,.094,x),q(.455,.083,x*.8),[(0,.0052),(1,.0052)])
        b(ra,'c').limb(q(.355,.088,-.021),q(.355,.088,.021),[(0,.0075),(1,.0075)])
        tarcza(b(ra,'c'),q(.48,.083),Zz,.036,.011); tarcza(b(pr_,'j'),q(.48,.097),Zz,.026,.007); tarcza(b(pr_,'e'),q(.48,.1035),Zz,.0085,.003)
        # przedramię: dwie szyny i prowadnica ostrza kończąca się nad grzbietem dłoni
        for x in(-.026,.026): b(pr_,'j').limb(q(.5,.086,x*.6),q(.6,.074,x),[(0,.0055),(1,.0055)])
        b(pr_,'c').loft([(E+Y*.115,.068,.07,Y),(E+Y*.125,.0725,.0745,Y),(E+Y*.15,.0715,.0735,Y),(E+Y*.16,.066,.068,Y)],24)
        b(pr_,'c').loft([(E+Y*.222,.058,.06,Y),(E+Y*.23,.0625,.0645,Y),(E+Y*.262,.061,.063,Y),(E+Y*.27,.056,.058,Y)],24)
        kloc(b(pr_,'c'),q(.655,.056),X,Zz,Y,.036,.026,.098); kloc(b(pr_,'j'),q(.645,.077),X,Zz,Y,.0225,.011,.072); kloc(b(pr_,'j'),q(.752,.056),X,Zz,Y,.03,.028,.011)
        for x in(-.0305,.0305): b(pr_,'e').limb(q(.59,.073,x),q(.725,.071,x),[(0,.0028),(1,.0028)])
        # noga: przegub kolana i szyny po zewnętrznej stronie
        K,A=j[n+'k'],j[n+'a']; ud,go=(13,14) if n=='l' else (17,18); o=lambda t,d,x=0:K+(A-K)*t+V((x,s*d,0)); H=j[n+'h']; oh=lambda t,d,x=0:H+(K-H)*t+V((x,s*d,0))
        for x in(-.016,.016): b(ud,'j').limb(oh(.4,.098,x),oh(.93,.074,x*.8),[(0,.0055),(1,.0055)])
        tarcza(b(ud,'c'),o(0,.07),Y,.04,.012); tarcza(b(go,'j'),o(0,.084),Y,.028,.006); tarcza(b(go,'e'),o(0,.0905),Y,.009,.0025)
        for x in(-.016,.016): b(go,'j').limb(o(.08,.078,x*.8),o(.6,.066,x),[(0,.0055),(1,.0055)])
        c=o(.36,0); b(go,'c').loft([(c+Zz*.022,.066,.07,Zz),(c+Zz*.014,.0705,.0745,Zz),(c-Zz*.014,.0685,.0725,Zz),(c-Zz*.022,.063,.067,Zz)],24)
    # kręgosłup pod kapturem: segmenty coraz węższe ku górze
    h=j['pel'].z
    for i in range(6):
        z=.135+.047*i; k=1 if i<3 else 2; rx=float(np.interp(z,[.13,.25,.37,.45],[.121,.125,.138,.135])); c=V((-rx-.004,0,h+z)); kloc(b(k,'c'),c,V((0,1,0)),-X,Zz,.036-.002*i,.018,.0185); kloc(b(k,'j'),c-X*.014,V((0,1,0)),-X,Zz,.018,.008,.0135)
        if i%2==0: b(k,'e').ball(c-X*.0225,.003,.007,.004)
    for (k,t),B in O.items(): B.make(f'egzo{t}@{k}',{'j':jas,'c':cie,'e':lin}[t],W,shade=t=='e')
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
        k.loft([(E-d*.12,.05,.05,d),(E,.068,.068,d),(E+d*.45,.064,.066,d),(E+d*.8,.0545,.0565,d),(E+d*.97,.05,.052,d)],20)
    k.make('gora',T,W,.013,5)
    # wąski ściągacz przy nadgarstku; linie energii są teraz w prowadnicach ostrzy
    m=Body()
    for n in'lr': E,w=j[n+'e'],j[n+'w']; d=w-E; m.loft([(E+d*.93,.053,.055,d),(E+d*1.03,.0495,.0515,d)],20,False)
    m.make('mankiet',toon('mankiet',.05),W,solid=.007); egzo(j,W)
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
    glowa_lysa(W,j['hd'],rotR(j)); okulary(W,j['hd'],rotR(j))
    # ostrza: leżą w osi przedramienia, nad grzbietem dłoni; w grze chowają się w prowadnicy. Klinga stoi pionowo, krawędź tnąca od strony dłoni (jak w sierpie)
    g=Body(); e=Body(); Zz=V((0,0,1)); X=V((1,0,0))
    for n in'lr':
        w,d=j[n+'w'],j[n+'d']; o=w+Zz*.0705-d*.1; pr_=[(0,.0185),(.1,.0195)]+[(.1+.05*q,.0195+.0065*sin(pi*q/12)) for q in range(1,11)]+[(.65,.0215),(.69,.0175),(.73,.0115),(.76,.0055),(.78,.0)]; i=len(g.v)
        for l,a in pr_: g.v+=[o+d*l-Zz*a,o+d*l+X*.0062*(a/.02),o+d*l+Zz*a*(.9 if l<.7 else .4),o+d*l-X*.0062*(a/.02)]
        g.f+=[(i+3,i+2,i+1,i)]+[(i+q*4+a,i+q*4+(a+1)%4,i+(q+1)*4+(a+1)%4,i+(q+1)*4+a) for q in range(len(pr_)-1) for a in range(4)]
        for a,c in zip(pr_,pr_[1:]): e.limb(o+d*a[0]-Zz*a[1],o+d*c[0]-Zz*c[1],[(0,.0032),(1,.0032 if c[1] else .0012)])
    g.make('ostrza',toon('stal',.95,size=.99),W,shade=False); e.make('krawedz',D.materials['cyanj'],W)
