"""Nowe frakcje: Organizacja (Cień, Łącznik), Siły Porządkowe (Łowca, Taran), TANT (Szpon, Plujka), Zarządcy (Cenzor, Zarządca)"""
from wrogowie_t import *; import wrogowie_t as WT
Y_=V((0,1,0))
def hw(R,c): return lambda x,y,z:V(c)+R@V((x,y,z))
def obrecz(b,c,r,gr,os=X,n=32,a0=0,a1=2*pi):
    """pierścień prostopadły do osi os"""
    u,w=frame(V(os)); P=[V(c)+(u*cos(a)+w*sin(a))*r for a in[a0+(a1-a0)*i/n for i in range(n+1)]]
    b.loft([(p,gr,gr,(P[min(i+1,n)]-P[max(i-1,0)])) for i,p in enumerate(P)],8)
def nazwij(g,n): [setattr(x,'name',n) for x in g.out()]
# ---------------------------------------------------------------- Organizacja
def cien(j,W,R):
    """Cień: płaszcz do kostek, postawiony kołnierz, szeroka fedora, wydłużona blada głowa, palce jak igły"""
    c=j['hd']+V((0,0,.028)); f=hw(R,c); glowa_org(W,c,R,1.2); fedora(W,c+R@V((-.02,0,.094)),R,1.13,pochyl=.16,ton=.028,wst=.6)
    q=Body(); n=26; N=j['nb']   # wysoki kołnierz zasłaniający szczękę z boków
    siatka(q,[[N+V((cos(a)*(.105+.055*v)-.02-.03*v*max(0,-cos(a)),sin(a)*(.12+.05*v),-.01+(.06+.15*max(0,-cos(a))+.05*abs(sin(a)))*v)) for a in[.95+(2*pi-1.9)*i/n for i in range(n+1)]] for v in(0,.3,.65,1)]); ms(q,'kolnierzo',toon('trencz',.028),W,.008,.9)
    for s,m,b_ in((1,'l',8),(-1,'r',12)):
        w=j[m+'w']; b=Body(); [b.limb(w+V(((k-1.5)*.021,s*.1,.004)),w+V(((k-1.5)*.034,s*(.265-.018*abs(k-1.3)),-.012)),[(0,.0085),(.5,.0062),(1,.0012)]) for k in range(4)]; b.limb(w+V((.04,s*.05,0)),w+V((.082,s*.15,-.014)),[(0,.0085),(1,.0012)]); b.make(f'igly@{b_}',toon('igla',.55),W)
        e=Body(); e.ball(w+V((0,s*.055,.03)),.02,.02,.008); e.make(f'znak@{b_}',MT['czerw'],W)
def lacznik(j,W,R):
    """Łącznik: łysy, bez kapelusza, słuchawka z anteną, w lewej ręce walizka z nadajnikiem osłony"""
    c=j['hd']+V((0,0,.012)); f=hw(R,c); glowa_org(W,c,R,1.14); b=Body(); s=1.14
    for q in(1,-1): b.ball(f(-.012,.079*q*s,-.004),.034,.016,.038,R)
    b.loft([(f(-.012,.082*s*cos(a),-.004+.128*s*sin(a)),.0085,.013,(0,-sin(a),cos(a))) for a in[pi*i/14 for i in range(15)]],8); b.limb(f(.0,.092,-.02),f(.088,.052,-.09),[(0,.0045),(1,.0045)]); b.ball(f(.09,.05,-.09),.011,.009,.009,R); b.limb(f(-.03,.09,.02),f(-.06,.1,.24),[(0,.005),(1,.003)]); b.make('sluch@4',toon('czarnap',.02),W,shade=True)
    e=Body(); e.ball(f(-.06,.1,.245),.012,.012,.012); [e.ball(f(-.012,q*.0985,-.004),.013,.005,.015,R) for q in(1,-1)]; e.make('dioda@4',MT['czerw'],W)
    w=j['lw']; g=Geo(); g.m=W; ci,me,ja=toon('czarnap',.02),toon('metalb',.3),toon('metalj',.55); y=w.y+.075
    g.rod(ci,w+V((-.07,.085,-.03)),w+V((.07,.085,-.03)),.013,10); [g.rod(me,w+V((x,.085,-.03)),w+V((x,.16,-.03)),.009,8) for x in(-.07,.07)]
    zz=w.z-.03; g.box(ci,-.25,y+.08,zz-.065,.5,.34,.13); [g.box(me,x,y+.075,zz-.072,.045,.35,.144) for x in(-.255,.21)]; [g.box(ja,-.2,y+q,zz-.069,.4,.008,.138) for q in(.115,.385)]
    for s_ in(1,-1): g.rod(ja,V((0,y+.25,zz+s_*.064)),V((0,y+.25,zz+s_*.076)),.105,24); g.rod(MT['czerw'],V((0,y+.25,zz+s_*.07)),V((0,y+.25,zz+s_*.082)),.078,24); g.rod(ci,V((0,y+.25,zz+s_*.076)),V((0,y+.25,zz+s_*.09)),.042,20)
    nazwij(g,'walizka@8')
def cenzor(j,W,R):
    """Cenzor: zamiast twarzy lustrzana kopuła z wieńcem anten; w prawej ręce laska z rezonatorem"""
    c=j['hd']; f=hw(R,c); z=Body(); z.limb(f(-.045,0,-.25),f(-.02,0,-.05),[(0,.06),(1,.062)]); z.make('szyja',toon('kombi',.03),W,.008,3)
    b=Body(); b.ball(f(-.004,0,.012),.128,.112,.152,R,26,18); b.make('kopula@4',toon('polysk',.05),W); m=Body(); m.loft([(f(-.004,0,-.135),.07,.078,(0,0,1)),(f(-.004,0,-.1),.1,.114,(0,0,1)),(f(-.004,0,-.05),.119,.135,(0,0,1)),(f(-.004,0,-.03),.112,.128,(0,0,1))],28); m.make('kryza@4',toon('metalj',.55),W)
    e=Body(); e.loft([(f(-.004+cos(a)*.131,sin(a)*.115,.03),.0055,.012,(-sin(a),cos(a),0)) for a in[-1.0+2*i/18 for i in range(19)]],8); e.make('wizjer@4',MT['czerw'],W)
    a_=Body()
    for y0,l0 in((.0,1.),(.05,.72),(-.05,.72)):
        for i in range(8): t=-.35+2.35*i/7; p=f(-.004-sin(t)*.1,y0,.03+cos(t)*.125); q=f(-.004-sin(t)*(.12+.2*l0),y0*2.4,.05+cos(t)*(.16+.2*l0)); a_.limb(p,q,[(0,.0075),(1,.0025)]); a_.ball(q,.0095,.0095,.0095)
    obrecz(a_,f(-.004,0,.04),.2,.0065,Y_,34,0,2*pi); a_.make('anteny@4',toon('metalj',.55),W)
    n=30; N=j['nb']; q=Body(); siatka(q,[[N+V((cos(t)*(.1+.05*v)-.015,sin(t)*(.115+.09*v),-.01+(.02+.085*max(0,-cos(t))+.05*abs(sin(t)))*v)) for t in[.9+(2*pi-1.8)*i/n for i in range(n+1)]] for v in(0,.35,.7,1)]); ms(q,'kolnierzo',toon('trencz',.2),W,.01,.9)
    dd=j['rd']; o=j['rw']+dd*.077+V((0,0,-.022)); q=(dd*.42+X*.9).normalized(); g=Geo(); g.m=W; ci,me=toon('czarnap',.02),toon('metalj',.55); g.rod(ci,o-q*.62,o+q*.62,.0145,12); [g.rod(me,o+q*(.05*k-.12),o+q*(.05*k-.112),.018,12) for k in range(6)]; g.rod(me,o-q*.66,o-q*.62,.022,10)
    t=o+q*.8; u=q.cross(Zz).normalized(); b=Body(); obrecz(b,t,.17,.0135,u.cross(q),36); [setattr(x,'name','bron') for x in[b.make('bron',me,W)]]; e=Body(); obrecz(e,t,.125,.0085,u.cross(q),32); e.ball(t,.042,.042,.042); e.make('bron',MT['czerw'],W); [g.rod(me,t+(q*cos(a)+u*sin(a))*.17,t+(q*cos(a)+u*sin(a))*.215,.006,6) for a in[2*pi*k/12 for k in range(12)]]; nazwij(g,'bron')
# ---------------------------------------------------------------- Siły Porządkowe
def lowca(j,W,R,k):
    """Łowca: pół człowiek, pół maszyna: ludzka twarz z metalową czaszką i czerwonym okiem, prawa ręka to działko, lewa noga na siłownikach"""
    c=j['hd']; f=hw(R,c); sk=toon('skoral',.8); przed=set(D.objects); glowa_boh(W,c,R,czaszka=False)
    for x in set(D.objects)-przed:
        if x.name.split('.')[0]=='wlosy': D.objects.remove(x,do_unlink=True)
    ci,me,ja=toon('czarnap',.02),toon('metalb',.3),toon('metalj',.55)
    b=Body(); b.ball(f(-.024,0,.034),.104,.0875,.086,R,26,16); b.v=[v if (R.transposed()@(v-V(c))).z>.012+.03*(R.transposed()@(v-V(c))).x/.1 else V(c)+R@V(((R.transposed()@(v-V(c))).x,(R.transposed()@(v-V(c))).y,.012)) for v in b.v]; b.make('czaszkam@4',me,W)
    b=Body(); b.loft([(f(-.02,0,-.06),.079,.075,(1,0,-.2)),(f(.04,0,-.082),.064,.045,(1,0,-.2)),(f(.085,0,-.092),.036,.03,(1,0,-.2)),(f(.098,0,-.094),.018,.02,(1,0,-.2))],14); ms(b,'szczeka@4',ci,W); b=Body(); [b.limb(f(.05,y,-.105),f(.098-abs(y),y,-.07),[(0,.004),(1,.004)]) for y in(-.036,-.018,0,.018,.036)]
    for q in(1,-1): b.ball(f(.066,.043*q,.006),.03,.026,.026,R,14,10); b.limb(f(-.05,.07*q,-.02),f(-.12,.08*q,-.2),[(0,.014),(1,.017)])
    b.make('zlacza@4',ja,W); e=Body(); [e.ball(f(.09,.046*q,.006),.012,.0165,.0165,R) for q in(1,-1)]; e.limb(f(-.02,0,.123),f(.05,0,.105),[(0,.006),(1,.006)]); e.make('wizjer@4',MT['czerw'],W)
    # działko zamiast przedramienia
    E,w=j['re'],j['rw']; d=(w-E).normalized(); g=Geo(); g.m=W; o=E-d*.03; g.rod(ci,o,o+d*.12,.075,14,.09); g.rod(me,o+d*.12,o+d*.36,.092,14); g.rod(ci,o+d*.36,o+d*.4,.08,14); [g.rod(ja,o+d*(.15+.05*i),o+d*(.17+.05*i),.099,14) for i in range(4)]
    for a in range(4): v=(X*cos(a*pi/2+pi/4)+Zz*sin(a*pi/2+pi/4))*.043; g.rod(ci,o+d*.4+v,o+d*.66+v,.021,10); g.rod(ja,o+d*.6+v,o+d*.63+v,.027,10); g.rod(MT['czerw'],o+d*.655+v,o+d*.664+v,.015,10)
    g.rod(me,o+d*.46,o+d*.5,.075,14); g.box(MT['czerw'],o.x-.012,o.y-.34,o.z+.092,.024,.2,.012); g.rod(ci,o+d*.18+X*.09,o+d*.3+X*.09,.045,12); nazwij(g,'dzialko@11')
    b=Body(); P=[V((-.17,-.05,H0+.4)),V((-.2,-.17,H0+.5)),V((-.14,-.3,H0+.53)),V((-.075,-.42,H0+.51)),V((-.06,-.5,H0+.49))]; [b.limb(a,c_,[(0,.017),(1,.017)]) for a,c_ in zip(P[:3],P[1:3])]; b.make('przewod@10',ci,W)
    # noga na siłownikach
    g=Geo(); g.m=W; K,A,Hh=j['lk'],j['la'],j['lh']; g.rod(me,Hh+(K-Hh)*.35,K,.052,12,.04); g.rod(ja,K+V((0,-.07,0)),K+V((0,.07,0)),.058,16); nazwij(g,'udom@13'); g=Geo(); g.m=W; g.rod(ci,K,A,.036,10,.03); [g.rod(ja,K+V((x,0,-.04)),K+(A-K)*.62+V((x,0,0)),.018,8) for x in(-.052,.052)]; [g.rod(me,K+(A-K)*.55+V((x,0,0)),A+V((x*.6,0,.03)),.011,8) for x in(-.052,.052)]; g.rod(MT['czerw'],K+(A-K)*.3,K+(A-K)*.36,.041,12); nazwij(g,'golenm@14'); g=Geo(); g.m=W; g.box(me,A.x-.075,A.y-.052,.0,.2,.104,.075); g.box(ja,A.x-.085,A.y-.058,.0,.05,.116,.1); nazwij(g,'stopam@15'); g=Geo(); g.m=W; g.box(me,A.x+.128,A.y-.05,.0,.085,.1,.055); nazwij(g,'palcem@16')
def taran(j,W,R,k):
    """Taran: opancerzona bryła z pługiem na barkach i pięściami jak tłoki; głowa schowana między ramionami"""
    ci,me,ja,T1=toon('czarnap',.02),toon('metalb',.3),toon('metalj',.55),toon('plyta1',.13); c=j['hd']+V((.03,0,-.075)); f=hw(R,c); b=Body(); b.ball(f(-.01,0,.02),.12,.105,.1,R,20,14); b.make('helm@2',toon('helmb',.12),W); e=Body(); e.loft([(f(-.006+cos(a)*.124,sin(a)*.108,.012),.007,.011,(-sin(a),cos(a),0)) for a in[-.8+1.6*i/14 for i in range(15)]],8); e.make('wizjer@2',MT['czerw'],W)
    b=Body()   # pług: gruba, wygięta płyta przed klatką i barkami
    siatka(b,[[V((.2+.1*(1-(2*u-1)**2)+.05*v-.07*v*v,(2*u-1)*.37,H0+.2+.42*v-.06*(2*u-1)**2*v)) for u in[i/14 for i in range(15)]] for v in[i/6 for i in range(7)]]); ms(b,'plug@2',T1,W,.035,.5)
    b=Body(); [b.loft([(V((.325-.105*(2*u-1)**2-.0*v,(2*u-1)*.36,H0+.2+.42*v)),.012,.02,(0,1,0)) for u in[i/14 for i in range(15)]],8) for v in(.12,.86)]; b.make('krawedzp@2',ja,W); e=Body(); [e.limb(V((.31,s*.05,H0+.33)),V((.325,s*.16,H0+.46)),[(0,.0085),(1,.0085)]) for s in(1,-1)]; [e.limb(V((.31,s*.05,H0+.27)),V((.31,s*.18,H0+.39)),[(0,.0065),(1,.0065)]) for s in(1,-1)]; e.make('znak@2',MT['czerw'],W)
    g=Geo(); g.m=W   # zbiorniki i wydechy
    for s in(1,-1): g.rod(ci,V((-.2,s*.1,H0+.12)),V((-.23,s*.1,H0+.5)),.075,14); g.rod(ja,V((-.23,s*.1,H0+.5)),V((-.24,s*.11,H0+.64)),.036,10,.045); g.rod(MT['czerw'],V((-.24,s*.11,H0+.635)),V((-.24,s*.11,H0+.645)),.034,10); [g.rod(me,V((-.2-.006*q,s*.1,H0+.17+.09*q)),V((-.202-.006*q,s*.1,H0+.2+.09*q)),.081,14) for q in range(3)]
    nazwij(g,'plecy@2')
    for s,m,b_ in((1,'l',7),(-1,'r',11)):
        E,w=j[m+'e'],j[m+'w']; d=(w-E).normalized(); g=Geo(); g.m=W; g.rod(ci,E+d*.02,E+d*.2,.09,12,.1); g.rod(me,E+d*.2,w+d*.0,.108,8,.115); g.rod(ja,w,w+d*.03,.122,8); g.rod(T1,w+d*.03,w+d*.21,.125,8,.115); g.rod(ci,w+d*.21,w+d*.235,.1,8); [g.rod(ja,E+d*.06+(X*cos(a)+Zz*sin(a))*.085,w+(X*cos(a)+Zz*sin(a))*.1,.015,8) for a in[q*pi/2+pi/4 for q in range(4)]]; g.rod(MT['czerw'],w+d*.1,w+d*.115,.1265,8); nazwij(g,f'tlok@{b_}')
# ---------------------------------------------------------------- TANT
TM=Tors([(-.06,.12,.095),(.06,.135,.11),(.16,.14,.115),(.28,.19,.145),(.4,.235,.17),(.47,.235,.16),(.54,.19,.125),(.59,.11,.09)])
def pazur(b,a,c,r,zg=.03):
    a,c=V(a),V(c); d=c-a; n=V((0,0,-1)); P=[a+d*t+n*zg*sin(pi*t) for t in[i/6 for i in range(7)]]; b.loft([(p,r*(1-i/6.2),r*(1-i/6.2)*.8,(P[min(i+1,6)]-P[max(i-1,0)])) for i,p in enumerate(P)],8)
def skrawki(j,W,ton,dl=.3,seed=1):
    """resztki szpitalnej koszuli wokół bioder"""
    R_=random.Random(seed); q=Body(); H=j['pel']; n=44; dlu=[dl*R_.uniform(.45,1) for _ in range(12)]; siatka(q,[[V((cos(a)*(.14+.05*v),sin(a)*(.165+.055*v),H.z+.05-v*dlu[int(i/4)%11]-(.0 if i%4 else .03*v))) for i,a in enumerate([2*pi*i/n for i in range(n+1)])] for v in(0,.33,.66,1)]); ms(q,'skrawki@0',toon('koszulas',ton),W,.006,.9)
def szpon():
    """Szpon: zgarbiony, jedna ręka wyrośnięta i zakończona szponami, kolce na grzbiecie, troje oczu, metka z laboratorium"""
    p,j=szkielet({}); j['hd']=j['hd']-V((-.03,0,.07)); k=1.1; W=swiat(0,0,0)@M.Scale(k,4); H,N=j['pel'],j['nb']; sk=toon('skorat',.1); ci=toon('czarnap',.02); ko=toon('kosc',.5); b=Body(); r=random.Random(4)
    for n in'lr':
        h_,K,A=j[n+'h'],j[n+'k'],j[n+'a']; b.limb(h_,K,[(0,.1),(.35,.098),(.8,.062),(1,.058)]); b.limb(K,A,[(0,.058),(.25,.068),(.7,.042),(1,.04)]); t=j[n+'t']; b.limb(A-V((.05,0,.03)),t,[(0,.045),(.5,.044),(1,.03)],.8)
        s=1 if n=='l' else -1; [pazur(b,t+V((-.03,s*(q-1)*.03,-.005)),t+V((.07,s*(q-1)*.045,-.035)),.017,.0) for q in range(3)]
    TM.skora(b)
    for s,n,g in((1,'l',.86),(-1,'r',1.5)):   # prawa ręka znacznie większa
        S,E,w=j[n+'s'],j[n+'e'],j[n+'w']; b.limb(S-V((0,.1*s,.01)),S+V((0,.03*s,.01)),[(0,.09*min(g,1.25)),(1,.1*min(g,1.3))]); b.limb(S,E,[(0,.078*g),(.4,.075*g),(1,.05*g)]); b.limb(E,w,[(0,.052*g),(.3,.062*g),(1,.042*g)]); b.ball(w+V((0,s*.05,0)),.045*g,.06*g,.028*g)
    for _ in range(26): a=r.uniform(0,2*pi); q=TM.pow_(a,r.uniform(.05,.5),.0); u=r.uniform(.014,.034); b.ball(q,u,u,u,None,8,6)   # guzy
    for _ in range(9): u=r.uniform(.018,.036); b.ball(j['rs']+(j['re']-j['rs'])*r.uniform(0,1)+V((r.uniform(-.07,.07),0,.07)),u,u,u,None,8,6)
    b.make('cialo',sk,W,.0115,2); R=rotR(j); f=hw(R,j['hd']); z=Body(); z.limb(f(-.05,0,-.22),f(-.02,0,-.03),[(0,.085),(1,.068)]); z.make('szyja',sk,W,.012,3)
    b=Body(); b.ball(f(-.02,.012,.03),.108,.09,.088,R); b.ball(f(-.03,-.04,.06),.06,.055,.06,R); b.ball(f(.05,0,-.03),.066,.058,.052,R); b.ball(f(.085,0,-.055),.036,.04,.03,R); b.ball(f(.06,.03,.03),.034,.034,.02,R); b.ball(f(.06,-.034,.024),.03,.03,.018,R); b.make('gb',sk,W,.0075,4)
    b=Body(); b.ball(f(.04,0,-.115),.062,.048,.026,R); b.ball(f(.085,0,-.112),.03,.034,.02,R); b.make('szczeka@4',sk,W); b=Body(); b.ball(f(.05,0,-.084),.06,.043,.026,R); b.make('paszcza@4',ci,W)
    b=Body()
    for i in range(9): a=-1.05+2.1*i/8; p0=f(.045+cos(a)*.068,sin(a)*.043,-.072); b.limb(p0,p0+R@V((.006,0,-.03 if i%2 else -.02)),[(0,.0065),(1,.0008)]); p1=f(.04+cos(a)*.066,sin(a)*.04,-.104); b.limb(p1,p1+R@V((.004,0,.026 if i%2==0 else .016)),[(0,.006),(1,.0008)])
    b.make('zeby@4',ko,W); e=Body(); e.ball(f(.083,.036,.01),.012,.0165,.012,R); e.ball(f(.083,-.03,.004),.01,.012,.01,R); e.ball(f(.06,-.058,.04),.009,.009,.009,R); e.make('wizjer@4',MT['czerw'],W)
    b=Body()   # kolce wzdłuż kręgosłupa
    for i,(zz,l) in enumerate(((.18,.09),(.27,.13),(.36,.17),(.45,.19),(.53,.14))): p0=TM.pow_(pi+(.18 if i%2 else -.12),zz,-.02); b.limb(p0,p0+V((-l,(.03 if i%2 else -.03),l*.75)),[(0,.026),(.4,.016),(1,.0012)])
    b.make('kolce@2',ko,W); w=j['rw']; b=Body()
    for q in range(4): x=(q-1.5)*.042; pazur(b,w+V((x,-.1,.0)),w+V((x*1.5,-.4+.03*abs(q-1.5),-.0)),.021,.055)
    pazur(b,w+V((.06,-.03,0)),w+V((.14,-.2,0)),.02,.04); b.make('szpony@12',ko,W); w=j['lw']; b=Body(); [pazur(b,w+V(((q-1)*.028,.08,0)),w+V(((q-1)*.036,.21,0)),.011,.02) for q in range(3)]; b.make('szpony@8',ko,W)
    b=Body(); S,E,w=j['rs'],j['re'],j['rw']; [b.loft([(S+(w-S)*t+V((.075*cos(q+5*t),0,.082*sin(q+5*t)))*(1.05-.25*t),.0075,.0075,(w-S)) for t in[.12+.8*i/12 for i in range(13)]],6) for q in(0,1.9,3.8)]; b.make('zyly',toon('zyly',.035),W); b=Body(); [b.loft([(TM.pow_(s_*(.12+1.1*i/8),.42-.055*q_-.05*(i/8),.004),.009,.009,(-sin(s_*i),cos(s_*i),0)) for i in range(9)],6) for q_ in range(4) for s_ in(1,-1)]; b.make('zebra@2',toon('zebra',.19),W)
    skrawki(j,W,.3,.34,3); b=Body(); E,w=j['le'],j['lw']; d=w-E; b.loft([(E+d*.55,.056,.058,d),(E+d*.8,.05,.052,d)],18); b.make('opaska@7',toon('koszulas',.3),W); g=Geo(); g.m=W; [g.box(ci,E.x-.02+.007*q,E.y+.17,E.z+.052,.003+.002*(q%2),.045,.004) for q in range(6)]; nazwij(g,'kod@7')
    b=Body(); obrecz(b,N+V((-.005,0,.0)),.1,.016,Zz,26); b.make('obroza@2',ci,W); b=Body(); P=[N+V((-.1,.04,.0)),N+V((-.2,.1,-.02)),N+V((-.24,.14,-.12)),N+V((-.22,.16,-.24))]; [b.limb(a,c,[(0,.011),(1,.011)]) for a,c in zip(P,P[1:])]; b.make('przewod@2',ci,W); e=Body(); e.ball(N+V((.098,0,.0)),.012,.018,.012); e.make('dioda@2',MT['czerw'],W)
TB=Tors([(-.1,.15,.12),(-.02,.21,.2),(.08,.25,.26),(.18,.255,.265),(.28,.235,.225),(.38,.215,.165),(.46,.2,.14),(.54,.16,.11),(.59,.1,.08)])
def plujka():
    """Plujka: rozdęte ciało pełne świecących pęcherzy, szeroka paszcza, chude ręce, resztki maski i rur"""
    p,j=szkielet({}); j['hd']=j['hd']-V((-.05,0,.1)); W=swiat(0,0,0); N=j['nb']; sk=toon('skorap',.066); ci=toon('czarnap',.02); b=Body(); r=random.Random(9)
    for n in'lr': h_,K,A=j[n+'h'],j[n+'k'],j[n+'a']; b.limb(h_,K,[(0,.12),(.4,.105),(1,.066)]); b.limb(K,A,[(0,.066),(.3,.074),(1,.052)]); b.limb(A-V((.04,0,.03)),j[n+'t'],[(0,.052),(.5,.055),(1,.042)],.75)
    TB.skora(b)
    for s,n in((1,'l'),(-1,'r')): S,E,w=j[n+'s'],j[n+'e'],j[n+'w']; b.limb(S-V((0,.1*s,0)),S,[(0,.085),(1,.075)]); b.limb(S,E,[(0,.066),(.5,.05),(1,.04)]); b.limb(E,w,[(0,.041),(.4,.045),(1,.031)]); b.ball(w+V((0,s*.045,0)),.036,.045,.022)
    for _ in range(20): q=TB.pow_(r.uniform(0,2*pi),r.uniform(.0,.5),0); u=r.uniform(.018,.04); b.ball(q,u,u,u,None,8,6)
    b.make('cialo',sk,W,.0125,3); f=hw(rotR(j),j['hd']); R=rotR(j); b=Body(); b.limb(f(-.09,0,-.13),f(-.02,0,-.02),[(0,.11),(1,.09)]); b.ball(f(0,0,.0),.115,.115,.085,R); b.ball(f(.05,0,-.05),.09,.105,.05,R); b.make('gb',sk,W,.0085,4)
    b=Body(); b.ball(f(.07,0,-.055),.078,.09,.036,R); b.make('paszcza@4',ci,W); b=Body(); b.ball(f(.045,0,-.105),.092,.1,.034,R); b.make('szczeka@4',sk,W); e=Body(); e.ball(f(.075,0,-.06),.05,.06,.018,R); [e.ball(f(.075,s*(.05+.028*q),.035-.008*q),.011,.012,.011,R) for s in(1,-1) for q in(0,1)]; e.make('wizjer@4',MT['czerw'],W)
    b=Body(); [b.limb(f(.075+cos(a)*.066,sin(a)*.085,-.035),f(.085+cos(a)*.07,sin(a)*.085,-.062),[(0,.0065),(1,.001)]) for a in[-1.2+2.4*i/8 for i in range(9)]]; b.make('zeby@4',toon('kosc',.85),W)
    for ko,L in((1,((.35,.12,.075),(-.5,.02,.06),(1.0,.2,.062),(-1.15,.16,.07),(2.5,.14,.07),(-2.3,.1,.062))),(2,((.7,.36,.05),(-.55,.38,.056),(2.7,.42,.085),(-2.6,.38,.075),(3.14,.3,.08)))):
        e=Body(); o=Body()
        for a,zz,u in L: c=TB.pow_(a,zz,.012); e.ball(c,u,u,u*1.1,None,16,12); obrecz(o,c-V((cos(a),sin(a),0))*u*.1,u*1.0,u*.2,V((cos(a),sin(a),0)),20)
        e.make(f'pecherz@{ko}',MT['czerw'],W); o.make(f'brzeg@{ko}',sk,W)
    b=Body(); P=[f(.0,.115,-.07),f(-.06,.17,-.14),V((-.16,.2,H0+.42)),V((-.24,.1,H0+.3))]; [b.limb(a,c,[(0,.016),(1,.016)]) for a,c in zip(P[1:],P[2:])]; b.make('przewod@2',ci,W); g=Geo(); g.m=W; g.rod(toon('metalb',.3),V((-.25,.08,H0+.12)),V((-.27,.08,H0+.34)),.055,14); g.rod(MT['czerw'],V((-.258,.08,H0+.2)),V((-.264,.08,H0+.26)),.057,14); nazwij(g,'butla@2'); skrawki(j,W,.24,.3,8)
    for s,m,b_ in((1,'l',8),(-1,'r',12)): w=j[m+'w']; b=Body(); [pazur(b,w+V(((q-1.5)*.02,s*.075,0)),w+V(((q-1.5)*.03,s*.17,0)),.0095,.02) for q in range(4)]; b.make(f'szpony@{b_}',ci,W)
# ---------------------------------------------------------------- Zarządcy
def zarzadca():
    """Zarządca: długa biała szata bez rozcięcia, wachlarz kołnierza, gładka maska z pionową szczeliną, za głową wieniec psychotroniczny"""
    p,j=szkielet({}); j['hd']=j['hd']-V((0,0,.02)); W=swiat(0,0,0); up=Zz; H,N=j['pel'],j['nb']; T=toon('szata',.2); cz=toon('szatac',.05); ja=toon('metalj',.55); P=TO.przod
    b=Body(); [noga(b,j,n,.8) for n in'lr']; b.loft([(H-up*.07,.12,.09,up),(H,.14,.1,up),(H+up*.12,.13,.095,up)],20); b.make('nogi',toon('kombi',.03),W,.012,3); q=Body()
    for n in'lr': A,t=j[n+'a'],j[n+'t']; q.limb(A-V((.05,0,.02)),t+V((.04,0,0)),[(0,.045),(.5,.038),(1,.016)],.8)
    q.make('but2',cz,W,.008,2)
    k=Body(); TO.skora(k)
    for s,n in((1,'l'),(-1,'r')):   # rękawy rozszerzane ku dłoniom
        S,E,w=j[n+'s'],j[n+'e'],j[n+'w']; k.limb(S-V((0,.09*s,0)),S+V((0,.05*s,0)),[(0,.088),(1,.092)]); k.limb(S,E,[(0,.09),(.4,.08),(1,.074)]); d=w-E; k.loft([(E-d*.12,.05,.05,d),(E,.073,.073,d),(E+d*.5,.082,.084,d),(E+d*.92,.108,.112,d),(E+d*1.0,.11,.114,d)],22)
    k.make('gora',T,W,.0115,4); wv=lambda a,ph:1+.05*sin(a*7+ph); f=Body(); f.loft([(H+up*.13,.162,.128,up),(H+up*.03,.182,.146,up),(H-up*.12,.206,.178,up,lambda a:wv(a,1)),(H-up*.34,.232,.212,up,lambda a:wv(a,2)),(H-up*.6,.262,.246,up,lambda a:1+.07*sin(a*7+2.2)),(H-up*.93,.302,.288,up,lambda a:1+.09*sin(a*7+2.5))],56,False); f.make('kurtka',T,W,solid=.011)
    q=Body(); siatka(q,[[P((2*i/8-1)*(.045+.03*v),.57-.47*v,.012) for i in range(9)] for v in[i/12 for i in range(13)]]); q.make('koszula',cz,W); q=Body(); q.loft([(H+up*.08,.172,.136,up),(H+up*.15,.164,.128,up)],40,False); q.make('pas',cz,W,solid=.012)
    e=Body(); [e.limb(P(s*(.052+.03*v0),.56-.47*v0,.018),P(s*(.052+.03*v1),.56-.47*v1,.018),[(0,.0038),(1,.0038)]) for s in(1,-1) for v0,v1 in[(i/8,(i+1)/8) for i in range(8)]]; e.make('szwyz@2',MT['czerw'],W); o=Body(); o.ball(P(0,.33,.02),.012,.036,.05,None,18,12); o.make('rdzen@2',MT['czerw'],W); o=Body(); obrecz(o,P(0,.33,.022),.056,.008,X,26); o.make('rama@2',ja,W)
    n=34; q=Body()   # wachlarz kołnierza
    siatka(q,[[N+V((-.012+cos(t)*(.1+.07*v)-.05*v*max(0,-cos(t)),sin(t)*(.115+.15*v),-.02+(.05+.28*max(0,-cos(t)+.25)**1.2)*v)) for t in[1.0+(2*pi-2.0)*i/n for i in range(n+1)]] for v in(0,.25,.5,.75,1)]); ms(q,'kolnierzo',T,W,.009,.9)
    R=rotR(j); c=j['hd']; f=hw(R,c); z=Body(); z.limb(f(-.045,0,-.26),f(-.02,0,-.05),[(0,.055),(1,.055)]); z.make('szyja',cz,W,.008,3)
    b=Body(); b.ball(f(-.015,0,.035),.112,.092,.135,R,28,20); b.ball(f(.012,0,-.06),.074,.066,.1,R,24,16); b.make('gb',toon('maska',.92),W,.0055,14); b=Body(); b.ball(f(-.045,0,.045),.1,.098,.136,R,24,16); b.make('czepiec@4',cz,W)
    e=Body(); e.loft([(f(.0935+.005*sin(pi*i/10)-(.012 if i>8 else 0),0,.125-.021*i),.0045+.003*sin(pi*i/10),.004,(0,0,-1)) for i in range(11)],8); [e.limb(f(.088,s*.014,.028),f(.067,s*.056,.04),[(0,.004),(1,.0025)]) for s in(1,-1)]; e.make('wizjer@4',MT['czerw'],W)
    o=Body(); C=f(-.05,0,.05); O=V((.3,1,0)).normalized(); u_=V((1,-.3,0)).normalized(); obrecz(o,C,.262,.0115,O,48); obrecz(o,C,.305,.0055,O,48)
    for i in range(20):
        a=2*pi*i/20; d=u_*cos(a)+Zz*sin(a); o.limb(C+d*.262,C+d*(.4 if i%2==0 else .335),[(0,.0085),(1,.0016)])
    [o.limb(f(-.09,s*.05,.05),C+(-u_*.8+Zz*s*.6)*.262,[(0,.008),(1,.006)]) for s in(1,-1)]; o.make('wieniec@4',ja,W); e=Body(); [e.ball(C+(u_*cos(a)+Zz*sin(a))*.284,.016,.016,.016) for a in[2*pi*i/10+pi/10 for i in range(10)]]; e.make('emitery@4',MT['czerw'],W)
    rekawice(j,W,.03,.95)
    for s,m,b_ in((1,'l',8),(-1,'r',12)): w=j[m+'w']; e=Body(); e.ball(w+V((0,s*.1,-.03)),.03,.03,.012); e.make(f'emiter@{b_}',MT['czerw'],W); o=Body(); obrecz(o,w+V((0,s*.01,0)),.062,.009,V((0,1,0)),24); o.make(f'bransoleta@{b_}',ja,W)
WT.DOD.update(cien=cien,lac=lacznik,cen=cenzor,cyb=lowca,trn=taran)
