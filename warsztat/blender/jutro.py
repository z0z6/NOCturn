"""Miasto jutra: panelowe elewacje, kapsuły, kolej magnetyczna, pojazdy na poduszce, hologramy, megawieże.
Wymiary platform są te same co w `plat` w gra.js, więc zmiana wyglądu nie rusza rozgrywki. Kolor (cyjan) tylko w energii."""
from kit import *
def bryla(g,m,pts,y0,y1):
    n=len(pts); g.add(m,[(x,y0,z) for x,z in pts]+[(x,y1,z) for x,z in pts],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
def osm(x,z,w,h,c=.12):
    """prostokąt o ściętych rogach; c: jedna liczba albo (lewy dół, prawy dół, prawa góra, lewa góra)"""
    a,b,d,e=c if hasattr(c,'__len__') else (c,)*4; P=[]
    for p in(((x+a,z),(x,z+a)) if a else ((x,z),),((x,z+h-e),(x+e,z+h)) if e else ((x,z+h),),((x+w-d,z+h),(x+w,z+h-d)) if d else ((x+w,z+h),),((x+w,z+b),(x+w-b,z)) if b else ((x+w,z),)): P+=p
    return P[::-1]
def pln(g,m,x,y,z,w,h,c=.12,gr=.05): bryla(g,m,osm(x,z,w,h,c),y-gr,y)
def _m(): return toon('ciemny',.05),toon('listwa',.7),toon('panel',.24),MT['okno'],MT['cyan']
def pierscien(g,m,c,r,gr=.03,n=28,os='z'):
    F=(lambda a:V((cos(a)*r,sin(a)*r,0))) if os=='z' else (lambda a:V((cos(a)*r,0,sin(a)*r)))
    for k in range(n): g.rod(m,V(c)+F(2*pi*k/n),V(c)+F(2*pi*(k+1)/n),gr,5)
# ---------------------------------------------------------------- elewacje
def facade(g,R,w,h,wall,lit=.35,esc=False,ac=True,fl=3.2,z0=0,shop=None,det=1,od=None):
    """ściana w układzie lokalnym: x wzdłuż, przód ku -y. Trzy rodzaje: pasy okien, kapsuły, żebra ze szczelinami światła"""
    dk,tr,pa,ok,cy=_m(); gl=MT['szyba']; ok2=MT['okno2']; styl=1 if esc else (int(w*10)+int(h*10))%3
    g.box(wall,0,0,z0,w,8,h-z0); bryla(g,tr,[(-.15,h-.4),(w+.15,h-.4),(w+.15,h-.1),(w-.6,h+.3),(.6,h+.3),(-.15,h-.1)],-.32,.3); g.box(dk,.3,-.34,h-.3,w-.6,.04,.1)
    zf=z0+(od or (3.9 if shop else 1.1)); x0,x1=.75,w-.75
    for q,s in((0,1),(w,-1)):   # skośne filary z pionową linią światła
        bryla(g,tr,sorted_ccw([(q,z0),(q+s*.62,z0),(q+s*.62,z0+.7),(q+s*.42,z0+1.0),(q+s*.42,h-.4),(q,h-.4)]),-.34,.02); g.box(dk,min(q+s*.14,q+s*.28),-.36,z0+1.2,.14,.04,h-z0-2.0)
        g.box(cy if s>0 and int(w*7)%2 else ok,min(q+s*.19,q+s*.23),-.375,z0+1.35,.04,.03,h-z0-2.3)
    if det:
        for k in range(1,int((x1-x0)/2.6)+1): a=x0+k*(x1-x0)/(int((x1-x0)/2.6)+1); g.box(pa,a-.05,-.05,zf-.5,.1,.06,h-zf-.2)
    z=zf
    while z+2<h-.8:
        if styl==0:   # ciągłe pasy ze skośnymi podziałami
            pln(g,tr,x0-.1,0,z-.22,x1-x0+.2,2.0,.3,.14); pln(g,dk,x0,-.12,z-.1,x1-x0,1.76,.26,.05); n=max(2,int((x1-x0)/1.25)); s=(x1-x0-.3)/n
            for k in range(n):
                a=x0+.1+k*s; on=R.random()<lit+.1; m=(ok if R.random()<.7 else ok2) if on else gl; bryla(g,m,[(a+.05,z),(a+s-.12,z),(a+s+.08,z+1.56),(a+.25,z+1.56)],-.2,-.16)
                if on and R.random()<.5: [g.box(dk,a+.25,-.215,z+.25+q*.2,s-.4,.02,.05) for q in range(R.randint(2,6))]
                elif on and R.random()<.5: b=a+s*.45; g.rod(dk,(b,-.21,z+1.0),(b,-.2,z+1.0),.13,10); bryla(g,dk,[(b-.26,z),(b+.26,z),(b+.2,z+.7),(b+.08,z+.86),(b-.08,z+.86),(b-.2,z+.7)],-.215,-.2)
            g.box(ok if int(z*3)%2 else dk,x0+.4,-.16,z-.3,x1-x0-.8,.05,.04)
        elif styl==1:   # wysunięte kapsuły mieszkalne
            n=max(2,int((x1-x0)/1.95)); s=(x1-x0)/n
            for k in range(n):
                a=x0+k*s+(s-1.62)/2; gr=.42 if (k+int(z))%2 else .26; on=R.random()<lit+.05; pln(g,tr,a,0,z-.22,1.62,2.05,.34,gr); pln(g,dk,a+.1,-gr+.01,z-.12,1.42,1.85,.28,.04); pln(g,(ok if R.random()<.75 else ok2) if on else gl,a+.18,-gr-.02,z-.04,1.26,1.69,.23,.03)
                g.box(dk,a+.18,-gr-.07,z+.52,1.26,.03,.06); g.box(dk,a+1.0,-gr-.07,z-.04,.05,.03,1.69)
                if on and R.random()<.4: [g.box(dk,a+.24,-gr-.065,z+.7+q*.14,.72,.02,.045) for q in range(6)]
                if ac and not on: g.box(ok,a+.5,-gr-.05,z-.17,.62,.03,.035)
        else:   # żebra i świecące szczeliny
            n=max(4,int((x1-x0)/.52)); s=(x1-x0)/n; g.box(dk,x0,-.06,z-.45,x1-x0,.07,2.75)
            for k in range(n+1): bryla(g,tr if k%4 else pa,[(x0+k*s-.05,z-.6),(x0+k*s+.05,z-.6),(x0+k*s+.05,z+2.45),(x0+k*s-.05,z+2.45)],-.36,0)
            for k in range(n):
                if R.random()<lit+.25: a=R.uniform(-.3,.6); l=R.uniform(.7,2.25-a); g.box(ok if R.random()<.75 else ok2,x0+k*s+.11,-.09,z+a,s-.22,.04,l)
            g.box(tr,x0-.1,-.4,z-.62,x1-x0+.2,.42,.09)
        z+=fl
    if esc:   # zewnętrzna winda w przezroczystym szybie i pęk przewodów
        a=w*.5-1.0; g.box(dk,a+.12,-.72,z0,1.76,.1,h-z0-.5); [bryla(g,tr,osm(a+q,z0,.16,h-z0-.3,0),-1.3,-.6) for q in(0,1.84)]; z=z0+.6
        while z<h-.6: g.box(tr,a,-1.34,z,2.0,.72,.07); z+=1.6
        for zk in(z0+4.35,z0+9.6):
            if zk+2<h: pln(g,tr,a+.2,-.75,zk,1.6,2.05,.3,.5); pln(g,ok,a+.32,-1.25,zk+.14,1.36,1.7,.24,.04); g.box(dk,a+.97,-1.31,zk+.14,.05,.03,1.7); g.box(cy,a+.35,-1.29,zk-.1,1.3,.04,.05)
        [g.rod(dk if q%2 else pa,(a+2.3+q*.17,-.14,z0),(a+2.3+q*.17,-.14,h-.5),.065,8) for q in range(4)]; [g.box(tr,a+2.18,-.24,z0+1+q*2.4,.76,.24,.1) for q in range(int((h-z0-1)/2.4))]
    if shop:   # parter: skośne witryny z hologramami, portal, cienki daszek świecący od spodu
        g.box(dk,.62,-.1,z0,w-1.24,.12,3.35); W=w*.62; n=max(2,int(W/1.7)); s=W/n
        for k in range(n):
            a=.85+k*s; bryla(g,ok,[(a,z0+.55),(a+s-.24,z0+.55),(a+s-.02,z0+2.75),(a+.22,z0+2.75)],-.16,-.11); b=a+s*.5
            if k%3==0: g.rod(dk,(b,-.19,z0+1.98),(b,-.17,z0+1.98),.15,12); bryla(g,dk,[(b-.36,z0+.55),(b+.36,z0+.55),(b+.3,z0+1.45),(b+.14,z0+1.8),(b-.14,z0+1.8),(b-.3,z0+1.45)],-.19,-.17)
            elif k%3==1: [g.box(dk,a+.14+.055*q,-.19,z0+.95+q*.5,s-.5,.03,.05) for q in range(4)]; [g.box(dk,a+.3+q*.28+.05*r_,-.19,z0+1.0+r_*.5,.13,.03,.18+.07*((q+r_)%3)) for r_ in range(3) for q in range(int((s-.7)/.28))]
            else: [bryla(g,dk,osm(b-.4+q*.1,z0+.85+q*.12,.8-q*.2,.12,.03),-.19,-.17) for q in range(3)]; g.rod(dk,(b,-.19,z0+1.75),(b,-.17,z0+1.75),.34,6); g.rod(ok,(b,-.2,z0+1.75),(b,-.18,z0+1.75),.24,6)
        a=w*.72; pln(g,tr,a-.12,-.1,z0,1.42,2.72,(0,0,.4,.4),.16); pln(g,dk,a,-.25,z0,1.18,2.56,(0,0,.34,.34),.03); [pln(g,ok2,a+.1+q*.51,-.27,z0+.12,.46,2.1,(0,0,.22*(q==1),.22*(q==0)),.02) for q in(0,1)]; g.box(cy,a+.2,-.3,z0+2.36,.78,.03,.05)
        bryla(g,tr,[(.45,z0+3.02),(w-.45,z0+3.02),(w-.2,z0+3.2),(.2,z0+3.2)],-1.15,-.05); g.box(ok,.7,-1.12,z0+2.985,w-1.4,.9,.035); g.box(dk,.5,-1.17,z0+3.09,w-1.0,.03,.05)
def sorted_ccw(P):
    """kolejność punktów taka, żeby przód bryły patrzył na kamerę"""
    a=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(P,P[1:]+P[:1])); return P if a>0 else P[::-1]
def lampa(g,x,y,f=1,h=5.6):
    """maszt jak ostrze i płaska głowica; światło w tym samym miejscu co snopy w grze"""
    dk,tr,pa,ok,cy=_m(); P=[(x-.1,0),(x+.1,0),(x+.06,h*.7),(x-.04,h*.7)]; bryla(g,dk,P,y-.07,y+.07); Q=[(x+.01+f*.95*(1-cos(pi/2*i/8)),h*.7+(h*.3+.28)*sin(pi/2*i/8)) for i in range(9)]
    [g.rod(dk,(a,y,b),(c,y,d),.055-.003*i,7) for i,((a,b),(c,d)) in enumerate(zip(Q,Q[1:]))]; c=x+f*1.075; bryla(g,dk,[(c-.52,h+.29),(c+.52,h+.29),(c+.4,h+.37),(c-.4,h+.37)],y-.17,y+.17); g.box(ok,c-.42,y-.13,h+.235,.84,.26,.045)
    bryla(g,dk,osm(x-.2,0,.4,.5,(0,0,.1,.1)),y-.17,y+.17); g.box(cy,x-.02,y-.09,.75,.04,.03,1.1); g.box(ok,x-.13,y-.19,.24,.26,.03,.05)
def smietnik(g,x,y,s=1):
    """ogniwo odzysku energii; wierzch na 1,33 m"""
    dk,tr,pa,ok,cy=_m(); w=1.9*s; bryla(g,pa,osm(x,.08,w,1.18,.16),y,y+1.1); bryla(g,tr,osm(x-.06,1.21,w+.12,.12,(.05,.05,0,0)),y-.06,y+1.16); pln(g,dk,x+.14,y,.26,w-.28,.78,.12,.04); n=int(w/.3)
    for k in range(n): g.box(cy if k<n*.6 else tr,x+.24+k*(w-.48)/n,y-.06,.4,(w-.48)/n*.5,.03,.5)
    g.box(ok,x+.2,y-.075,1.25,w-.4,.02,.04); g.box(dk,x+.1,y+.05,0,w-.2,1.0,.1)
def furgon(g,x,y):
    """transporter na poduszce magnetycznej; dach na 2,05 m"""
    dk,tr,pa,ok,cy=_m(); a=toon('blacha',.5); gl=MT['szyba']
    bryla(g,a,[(x+.2,.44),(x+4.35,.44),(x+4.72,.74),(x+4.66,1.02),(x+4.4,1.16),(x+3.72,1.96),(x+3.55,2.05),(x+.12,2.05),(x-.04,1.86),(x-.04,.7)],y,y+1.75)
    bryla(g,gl,[(x+2.75,1.2),(x+4.22,1.2),(x+3.62,1.88),(x+2.95,1.88)],y-.02,y+.01); bryla(g,dk,[(x+.1,.4),(x+4.45,.4),(x+4.6,.56),(x-.0,.56)],y-.04,y+1.79); g.box(tr,x,y-.03,1.02,4.5,.04,.05)
    for q in(.35,3.0):   # gondole napędu
        bryla(g,dk,osm(x+q,.2,1.35,.46,.16),y-.16,y+.3); bryla(g,tr,osm(x+q+.08,.5,1.19,.1,.04),y-.18,y-.1); g.box(cy,x+q+.2,y-.175,.27,.95,.03,.07)
    [bryla(g,dk,[(x+q,.62),(x+q+.035,.62),(x+q+.135,1.98),(x+q+.1,1.98)],y-.015,y+.02) for q in(.95,2.5)]; pln(g,dk,x+1.25,y,1.22,1.05,.52,.12,.02); [g.box(ok,x+1.36+k*.2,y-.035,1.33,.1,.02,.3) for k in range(4)]
    g.box(ok,x+4.42,y-.03,.8,.24,.2,.07); g.box(MT['czerw'],x-.05,y-.03,.86,.05,.16,.4); g.box(cy,x+.7,y+.75,.02,3.1,.45,.02)
def skrzynia(g,x,y,z,s):
    """zasobnik: ciemne wnętrze w ściętej ramie, kod i kontrolka"""
    dk,tr,pa,ok,cy=_m(); bryla(g,pa,osm(x,z,s,s,s*.1),y+.02,y+s); pln(g,tr,x,y+.03,z,s,s,s*.1,.05); pln(g,dk,x+s*.1,y-.01,z+s*.1,s*.8,s*.8,s*.14,.02); pln(g,pa,x+s*.17,y-.025,z+s*.17,s*.66,s*.42,s*.1,.02); [g.box(tr,x+s*(.22+.1*k),y-.06,z+s*.24,s*(.05 if k%2 else .03),.02,s*.28) for k in range(6)]
    g.box(ok,x+s*.2,y-.05,z+s*.7,s*.42,.03,s*.05); g.box(cy,x+s*.7,y-.05,z+s*.685,s*.1,.03,s*.08); g.box(tr,x,y,z+s-.04,s,s,.04)
def kontener(g,x,y,w,h,nap='K-7'):
    """szczelny moduł transportowy; wierzch dokładnie na h"""
    dk,tr,pa,ok,cy=_m(); a=toon('kont',.34); bryla(g,a,osm(x,.1,w,h-.14,.22),y+.06,y+2.26); n=4; s=(w-.5)/n; g.box(tr,x+.12,y+.0,h-.12,w-.24,2.2,.12); g.box(dk,x+.3,y+.1,0,w-.6,2,.12)
    for k in range(n): b=x+.25+k*s; bryla(g,dk,[(b+.05,.36),(b+s-.13,.36),(b+s-.03,.5),(b+s-.03,h-.55),(b+s-.13,h-.42),(b+.15,h-.42),(b+.05,h-.55)],y,y+.08); [g.box(a,b+.18,y-.02,.55+q*.21,s-.36,.05,.1) for q in range(3)]
    for q in(0,w-.3): pln(g,tr,x+q,y+.04,.08,.3,h-.12,.1,.1)
    g.box(ok,x+.36,y-.03,h-.31,w-.72,.05,.05); g.box(cy,x+.36,y-.03,.22,w*.36,.05,.05); text(nap,ok,(x+w/2,y-.05,h*.58),.95)
def rusztowanie(g,x,y,w,z1,z2):
    """dwupoziomowa kładka serwisowa na dwóch wspornikach, z poręczą ze światła"""
    dk,tr,pa,ok,cy=_m(); st=w/4
    for z,a0,a1 in((z1,x-.15,x+w+.15),(z2,x+st-.15,x+w-st+.15)):
        bryla(g,tr,[(a0+.12,z-.2),(a1-.12,z-.2),(a1,z-.08),(a1,z),(a0,z),(a0,z-.08)],y-.08,y+1.4); g.box(dk,a0+.25,y-.1,z-.135,a1-a0-.5,.03,.045); g.box(ok,a0+.3,y+.1,z-.215,a1-a0-.6,1.0,.02); [g.box(dk,a0+k*.8,y-.09,z-.2,.03,.02,.2) for k in range(1,int((a1-a0)/.8)+1)]
        for q in(a0+.06,a1-.1): bryla(g,dk,[(q,z),(q+.05,z),(q+.05,z+.98),(q,z+.98)],y+1.28,y+1.36)
        [g.box(ok,a0+.1,y+1.3,z+q,a1-a0-.2,.025,.025) for q in(.5,.95)]
    for q in(x+st*.55,x+w-st*.55):   # nogi rozchylone u góry
        s=1 if q>x+w/2 else -1; bryla(g,dk,sorted_ccw([(q-.24,0),(q+.24,0),(q+.13,.5),(q+.13,z1-.7),(q+.5,z1-.2),(q-.5,z1-.2),(q-.13,z1-.7),(q-.13,.5)]),y+.62,y+.95); g.box(ok,q-.02,y+.6,.6,.04,.03,z1-1.5); bryla(g,pa,osm(q-.34,0,.68,.26,(0,0,.1,.1)),y+.5,y+1.05)
        c=q-s*st*.75; bryla(g,dk,sorted_ccw([(c-.09,z1),(c+.09,z1),(c+.09,z2-.5),(c+.3,z2-.2),(c-.3,z2-.2),(c-.09,z2-.5)]),y+.7,y+.9); g.box(cy,c-.015,y+.68,z1+.3,.03,.03,z2-z1-1.1)
def siatka(g,x0,x1,y,h=2.3):
    """bariera świetlna: słupki i poziome wiązki nad niskim murkiem"""
    dk,tr,pa,ok,cy=_m(); n=max(1,round((x1-x0)/2.4)); bryla(g,pa,[(x0,0),(x1,0),(x1,.34),(x0,.34)],y-.08,y+.12); g.box(tr,x0,y-.1,.34,x1-x0,.24,.05)
    for k in range(n+1): a=x0+k*(x1-x0)/n; bryla(g,dk,[(a-.09,0),(a+.09,0),(a+.05,h+.2),(a-.05,h+.3)],y-.09,y+.07); g.box(ok,a-.012,y-.11,.6,.024,.02,h-.7)
    [g.box(ok if k%3 else tr,x0,y-.01,.62+k*(h-.7)/6,x1-x0,.016,.016) for k in range(7)]
def tablica(g,x,y,z,w,h,t,sz,oko=False):
    """hologram: ciemna szyba w ściętej ramie, linie skanowania, projektory u dołu"""
    dk,tr,pa,ok,cy=_m(); pln(g,tr,x-.12,y+.1,z-.12,w+.24,h+.24,.42,.12); pln(g,dk,x,y,z,w,h,.36,.06); li=toon('skan',.13); [g.box(li,x+.38,y-.065,z+.16+k*.17,w-.76,.01,.03) for k in range(int((h-.3)/.17))]
    for q in(w*.24,w*.76): bryla(g,dk,[(x+q-.16,0),(x+q+.16,0),(x+q+.08,z*.4),(x+q+.08,z),(x+q-.08,z),(x+q-.08,z*.4)],y+.05,y+.22); g.box(ok,x+q-.015,y+.03,.5,.03,.03,max(.2,z-1.0)); bryla(g,pa,[(x+q-.3,z-.32),(x+q+.3,z-.32),(x+q+.2,z-.18),(x+q-.2,z-.18)],y-.4,y+.1); g.box(cy,x+q-.18,y-.38,z-.18,.36,.12,.03)
    for a,b,c,d in((x+.14,z+h-.44,.3,1),(x+w-.44,z+.1,.3,1)): g.box(ok,a,y-.08,b,c,.02,.035); g.box(ok,a+(0 if a<x+w/2 else c-.035),y-.08,b,.035,.02,.3)
    if oko:
        c=(x+w/2,z+h*.62); a=1.25; P=[(c[0]+a*cos(k*pi/14),c[1]+.62*sin(k*pi/14)) for k in range(15)]+[(c[0]-a*cos(k*pi/14),c[1]-.62*sin(k*pi/14)) for k in range(1,14)]; bryla(g,ok,P,y-.11,y-.08); g.rod(dk,(c[0],y-.15,c[1]),(c[0],y-.11,c[1]),.5,8); pierscien(g,ok,(c[0],y-.16,c[1]),.36,.022,24,'y'); g.rod(MT['czerw'],(c[0],y-.17,c[1]),(c[0],y-.15,c[1]),.13,16); [g.box(ok,c[0]+s*(a+.12)+(-.5 if s<0 else 0),y-.09,c[1]-.012,.5,.02,.024) for s in(1,-1)]; text(t,ok,(x+w/2,y-.09,z+h*.17),sz)
    else: text(t,ok,(x+w/2,y-.09,z+h/2),sz); g.box(ok,x+w*.3,y-.08,z+h/2-sz*.75,w*.4,.02,.035)
def zbiornik(g,a,b,zn,z0,z1,r):
    """zbiornik energii na dachu: ciemna kapsuła, świecące pierścienie, kopuła z anteną"""
    dk,tr,pa,ok,cy=_m(); [g.rod(dk,(a+q*r*.75,b+z*r*.75,zn),(a+q*r*.62,b+z*r*.62,z0+.1),.075,5) for q in(-1,1) for z in(-1,1)]; h=z1-z0; g.rod(dk,(a,b,z0),(a,b,z0+h*.1),r*.72,20,r); g.rod(dk,(a,b,z0+h*.1),(a,b,z0+h*.86),r,20); g.rod(tr,(a,b,z0+h*.86),(a,b,z1),r*1.06,20,r*.9); g.rod(tr,(a,b,z1),(a,b,z1+r*.42),r*.9,20,r*.3); g.rod(dk,(a,b,z1+r*.4),(a,b,z1+r*.4+1.5),.035,5)
    g.rod(cy,(a,b,z0+h*.44),(a,b,z0+h*.5),r*1.012,20); [g.rod(tr,(a,b,z0+h*q),(a,b,z0+h*q+.07),r*1.025,20) for q in(.2,.38,.56,.74)]; [g.box(tr,a-.05+q*r*.5,b-r*.99,z0+h*.1,.1,.14,h*.76) for q in(-1,1)]
# ---------------------------------------------------------------- aleja
def tory(g,u0,u1):
    """kolej magnetyczna: gładki dźwigar ze światłem od spodu, wsporniki w kształcie Y, cewki"""
    dk,tr,pa,ok,cy=_m(); st=toon('stalt',.09); dz=toon('torb',.3); v0,v1=2.75,5.15; zb=4.95; Q=[(2.5,zb+.4),(2.95,zb+.02),(4.95,zb+.02),(5.4,zb+.4),(5.4,zb+.8),(2.5,zb+.8)]; n=len(Q)
    g.add(dz,[(u,v,z) for u in(u0,u1) for v,z in Q],[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]); g.box(ok,u0,2.47,zb+.56,u1-u0,.04,.05); g.box(dk,u0,2.46,zb+.68,u1-u0,.05,.06)
    for k in range(int((u1-u0)/3.2)): a=u0+k*3.2; g.box(dk,a-.03,2.45,zb+.38,.06,.06,.44); bryla(g,tr,osm(a+.5,zb+.8,.9,.16,(0,0,.07,.07)),2.62,2.9); bryla(g,tr,osm(a+2.1,zb+.8,.9,.16,(0,0,.07,.07)),2.62,2.9); g.box(cy,a+1.52,2.6,zb+.84,.46,.05,.05)
    for v in(3.3,4.6): g.box(tr,u0,v-.09,zb+.8,u1-u0,.18,.18)
    for u in[-17.0]+[1.2+6.4*k for k in range(13)]:
        if not u0<=u<=u1: continue
        for v in(3.05,4.95):
            bryla(g,st,[(u-.3,.12),(u+.3,.12),(u+.17,.95),(u+.15,zb-1.35),(u+.85,zb+.08),(u-.85,zb+.08),(u-.15,zb-1.35),(u-.17,.95)],v-.17,v+.17); bryla(g,dk,osm(u-.4,.1,.8,.4,(0,0,.14,.14)),v-.28,v+.28)
        g.box(ok,u-.02,2.86,1.05,.04,.03,2.35); g.box(tr,u-.21,2.85,.92,.42,.04,.06); [bryla(g,ok,[(u+s*.2,zb-1.1),(u+s*.24,zb-1.1),(u+s*.72,zb-.12),(u+s*.68,zb-.12)][::s],2.86,2.89) for s in(1,-1)]
def stragan(g,x,w=3.4):
    """automatyczny bar uliczny; dach na 2,25 m"""
    dk,tr,pa,ok,cy=_m(); bryla(g,tr,[(x+.2,2.05),(x+w-.2,2.05),(x+w+.05,2.15),(x+w+.05,2.25),(x-.05,2.25),(x-.05,2.15)],.2,2.0); g.box(ok,x+.3,.3,2.02,w-.6,1.5,.03); bryla(g,pa,osm(x+.1,0,w-.2,.95,.2),.5,1.8); g.box(tr,x+.02,.4,.93,w-.04,1.4,.07); g.box(dk,x+.3,1.75,1.0,w-.6,.08,1.05); g.box(cy,x+.35,.47,.12,w-.7,.03,.05)
    for q in(.14,w-.22): bryla(g,dk,[(x+q,.95),(x+q+.08,.95),(x+q+.08,2.1),(x+q,2.1)],.55,.7)
    pln(g,dk,x+.3,.5,.26,w-.6,.52,.12,.03); [pln(g,ok if k%2 else ok2_(),x+.4+k*(w-.8)/5,.46,.34,(w-.8)/5-.1,.36,.08,.02) for k in range(5)]
    for k in range(int((w-.5)/.42)): a=x+.42+k*.42; g.rod(dk if k%3 else tr,(a,.8,1.0),(a,.8,1.2+.09*(k%3)),.09,12,.07); g.rod(ok,(a,.8,1.2+.09*(k%3)),(a,.8,1.22+.09*(k%3)),.075,12)
    for k in range(4): pln(g,ok2_(),x+.45+k*(w-.9)/4,1.74,1.36,(w-.9)/4-.12,.5,.08,.02); g.box(dk,x+.55+k*(w-.9)/4,1.7,1.56,(w-.9)/4-.36,.02,.05)
def ok2_(): return MT['okno2']
# ---------------------------------------------------------------- dachy
def komin(g,x,y,w=1.0,h=1.9):
    """szyb wentylacyjny z turbiną"""
    dk,tr,pa,ok,cy=_m(); bryla(g,pa,osm(x,0,w,h,(0,0,.18,.18)),y,y+.8); bryla(g,tr,osm(x-.07,h-.14,w+.14,.18,.07),y-.07,y+.87); r=min(.42,w*.38); c=(x+w/2,h*.6); g.rod(dk,(c[0],y-.03,c[1]),(c[0],y+.02,c[1]),r,20); pierscien(g,tr,(c[0],y-.04,c[1]),r,.03,22,'y'); [g.rod(tr,(c[0],y-.05,c[1]),(c[0]+cos(k*pi/3+.3)*r*.9,y-.05,c[1]+sin(k*pi/3+.3)*r*.9),.022,4) for k in range(6)]; [g.box(dk,x+.12,y-.02,.14+k*.12,w-.24,.03,.06) for k in range(int((h*.6-r-.2)/.12))]; g.box(ok,x+.15,y-.03,h-.24,w-.3,.03,.035)
def szklarnia(g,x,y,w=6):
    """uprawa hydroponiczna pod łukowym dachem"""
    dk,tr,pa,ok,cy=_m(); n=12; L=lambda k:(x+w/2-w/2*cos(pi*k/n),.95+1.95*sin(pi*k/n)**.8); P=[L(k) for k in range(n+1)]; bryla(g,ok,[(x,.35),(x+w,.35)]+P[::-1],y,y+2.2); g.box(tr,x-.1,y-.1,0,w+.2,2.4,.36); g.box(cy,x+.2,y-.13,.12,w*.3,.03,.05)
    for q in(-.05,): [g.rod(dk,(a[0],y+q,a[1]),(b[0],y+q,b[1]),.05,5) for a,b in zip(P,P[1:])]; [g.rod(dk,(P[k][0],y+q,.35),(P[k][0],y+q,P[k][1]),.028,4) for k in range(2,n,2)]
    R=random.Random(3); [g.box(dk,x+.35,y-.04,z,w-.7,.05,.06) for z in(.95,1.6)]
    for z in(.36,1.01,1.66):
        for k in range(int((w-(.7 if z<1.6 else 1.6))/.26)):
            a=x+(.4 if z<1.6 else .85)+k*.26; h=R.uniform(.18,.5); [g.add(dk,[(a,y-.012,z),(a+.05,y-.012,z),(a+R.uniform(-.2,.2),y-.012,z+h)],[(0,1,2)]) for _ in range(3)]
def pranie(g,x0,x1,y,seed=1):
    """rząd obrotowych paneli zbierających energię (dawniej sznury z praniem)"""
    dk,tr,pa,ok,cy=_m(); n=max(2,int((x1-x0)/1.35)); s=(x1-x0)/n; g.rod(dk,(x0,y,1.25),(x1,y,1.25),.035,6)
    for k in range(n+1): a=x0+k*s; bryla(g,dk,[(a-.07,0),(a+.07,0),(a+.035,1.3),(a-.035,1.3)],y-.04,y+.04)
    for k in range(n):
        a=x0+k*s+.08; b=a+s-.16; f=lambda u,v,o=0:(a+(b-a)*u,y-.42+.84*v-o*.8,.62+1.3*v+o*.55); g.add(tr,[f(-.03,-.03),f(1.03,-.03),f(1.03,1.03),f(-.03,1.03)],[(0,1,2,3)]); g.add(dk,[f(0,0,.03),f(1,0,.03),f(1,1,.03),f(0,1,.03)],[(0,1,2,3)])
        for q in(.33,.66): g.add(tr,[f(q-.012,0,.05),f(q+.012,0,.05),f(q+.012,1,.05),f(q-.012,1,.05)],[(0,1,2,3)])
        for q in(.25,.5,.75): g.add(tr,[f(0,q-.01,.05),f(1,q-.01,.05),f(1,q+.01,.05),f(0,q+.01,.05)],[(0,1,2,3)])
        if k%2==0: g.add(ok,[f(0,.76,.06),f(.33,.76,.06),f(.33,1,.06),f(0,1,.06)],[(0,1,2,3)])
def klimat(g,x,y,w=2.6,h=1.2):
    """agregat chłodzący; wierzch na h"""
    dk,tr,pa,ok,cy=_m(); bryla(g,pa,osm(x,.1,w,h-.1,.14),y,y+1.3); g.box(tr,x,y-.03,h-.08,w,1.36,.08); [bryla(g,dk,[(x+.2+k*.27,.3),(x+.34+k*.27,.3),(x+.44+k*.27,h-.3),(x+.3+k*.27,h-.3)],y-.03,y+.01) for k in range(int((w-.6)/.27))]; g.box(cy,x+.2,y-.04,.18,w-.4,.03,.045); g.box(dk,x+.1,y+.05,0,w-.2,1.2,.12)
def hangar(g,x,y,w,z0,z1):
    """gniazda dronów (dawniej gołębnik)"""
    dk,tr,pa,ok,cy=_m(); bryla(g,pa,osm(x,z0,w,z1-z0,.16),y,y+1.5); g.box(tr,x-.15,y-.1,z1,w+.3,1.75,.12); n=4; s=w/n
    for k in range(n): a=x+s*(k+.5); z=(z0+z1)/2; g.rod(tr,(a,y-.06,z),(a,y+.02,z),s*.43,8); g.rod(dk,(a,y-.08,z),(a,y-.04,z),s*.37,8); (g.rod(dk,(a-.24,y-.11,z),(a+.24,y-.11,z),.05,6),g.rod(MT['czerw'],(a,y-.14,z-.04),(a,y-.1,z-.04),.05,10),pierscien(g,tr,(a-.24,y-.12,z+.04),.12,.012,12,'y'),pierscien(g,tr,(a+.24,y-.12,z+.04),.12,.012,12,'y')) if k%2==0 else g.box(ok,a-.2,y-.1,z-.02,.4,.02,.035)
    g.box(cy,x+.2,y-.03,z0+.09,w-.4,.03,.04)
# ---------------------------------------------------------------- most i metro
def auto(g,x,y=.45,ton=.32):
    """osobowy ślizgacz; dach na 1,43 m"""
    dk,tr,pa,ok,cy=_m(); a=toon(f'lak{ton}',ton); gl_=MT['szyba']; bryla(g,a,[(x+.25,.42),(x+4.1,.42),(x+4.42,.66),(x+4.1,.86),(x+3.3,1.0),(x+2.55,1.4),(x+1.2,1.44),(x+.5,1.08),(x-.02,.98),(x-.02,.62)],y,y+1.65)
    bryla(g,gl_,[(x+.95,1.04),(x+3.05,1.04),(x+2.5,1.33),(x+1.28,1.36)],y-.02,y+.02); bryla(g,dk,[(x+.1,.36),(x+4.15,.36),(x+4.3,.5),(x-.02,.5)],y-.03,y+1.68); g.box(tr,x+.1,y-.025,.76,4.0,.03,.035); g.box(dk,x+1.86,y-.022,.5,.02,.03,.88)
    for q in(.35,3.0): bryla(g,dk,osm(x+q,.17,1.0,.36,.13),y-.1,y+.25); g.box(cy,x+q+.15,y-.12,.23,.7,.03,.06)
    g.box(ok,x+4.02,y-.03,.7,.28,.2,.05); g.box(MT['czerw'],x-.04,y-.03,.74,.05,.16,.2); g.box(cy,x+.7,y+.7,.02,2.9,.4,.02)
def tramwaj(g,x,w=11,h=2.95):
    """tramwaj magnetyczny: zaokrąglone czoła, jeden pas szyb; dach na h"""
    dk,tr,pa,ok,cy=_m(); a=toon('blachaj',.62); y=.5; bryla(g,a,osm(x,.35,w,h-.5,(.2,.2,.55,.55)),y,y+2.2); bryla(g,tr,osm(x+.1,h-.17,w-.2,.17,(0,0,.1,.1)),y-.08,y+2.28); g.box(tr,x-.05,y,h-.06,w+.1,2.2,.06); bryla(g,dk,osm(x+.05,.26,w-.1,.42,.12),y-.03,y+2.23); g.box(ok,x+.3,y-.05,.98,w-.6,.03,.05)
    pln(g,dk,x+.22,y,1.3,w-.44,1.2,.3,.04); n=int(w/1.38); s=(w-.7)/n
    for k in range(n):
        b=x+.35+k*s
        if k in(1,n-2): pln(g,tr,b+.05,y,.52,s-.1,2.1,(0,0,.2,.2),.07); [pln(g,ok2_(),b+.13+t*(s-.26)/2,y-.07,.72,(s-.26)/2-.05,1.72,(0,0,.14*t,.14*(1-t)),.02) for t in(0,1)]
        else: bryla(g,ok if k%3 else MT['szyba'],[(b+.05,1.4),(b+s-.13,1.4),(b+s-.01,2.4),(b+.17,2.4)],y-.06,y-.04)
    for q in(1.2,w-3.2): bryla(g,dk,osm(x+q,.04,2.0,.3,.1),y-.06,y+2); g.box(cy,x+q+.2,y-.09,.12,1.6,.03,.07)
    g.box(cy,x+1,y+.9,.02,w-2,.5,.02); g.rod(dk,(x+w*.6,y+1.1,h),(x+w*.6,y+1.1,h+.9),.03,5); pierscien(g,tr,(x+w*.6,y+1.1,h+.62),.2,.02,14)
def wagon(g,x,przod=0):
    """skład kolei magnetycznej w metrze"""
    dk,tr,pa,ok,cy=_m(); a=toon('blachaj',.62); v=3.55; w=12.5; z=-.95; bryla(g,a,osm(x+.15,z+.35,w,3.0,(.12,.12,.3,.3)),v,v+2.6); bryla(g,dk,osm(x+.15,z+.22,w,.5,.12),v-.02,v+2.6); g.box(ok,x+.4,v-.035,z+1.02,w-.5,.03,.05); g.box(tr,x+.3,v-.03,z+3.26,w-.3,2.66,.12); g.box(dk,x-.25,v+.5,z+.6,.7,1.6,2.3); pln(g,dk,x+.4,v,z+1.42,w-.5,1.3,.3,.04)
    for q in(1.0,4.2,7.4,10.6): pln(g,tr,x+q,v,z+.62,1.3,2.36,(0,0,.24,.24),.06); [pln(g,ok,x+q+.1+t,v-.06,z+.86,.5,1.96,(0,0,.18*(t>0),.18*(t==0)),.02) for t in(0,.58)]
    for q in(2.5,5.7,8.9): bryla(g,ok,[(x+q,z+1.55),(x+q+1.34,z+1.55),(x+q+1.46,z+2.6),(x+q+.12,z+2.6)],v-.06,v-.04)
    [g.box(cy,x+q,v-.05,z+.3,2.4,.03,.07) for q in(1.0,9.2)]
    if przod: bryla(g,a,[(x+w+.15,z+.35),(x+w+2.2,z+.5),(x+w+2.35,z+.8),(x+w+1.5,z+2.0),(x+w+.5,z+3.1),(x+w+.15,z+3.35)],v,v+2.6); bryla(g,dk,[(x+w+.3,z+1.6),(x+w+1.72,z+1.6),(x+w+1.4,z+2.02),(x+w+.55,z+2.9),(x+w+.3,z+2.9)],v-.02,v+2.62); g.box(ok,x+w+1.5,v-.03,z+.85,.75,.1,.1)
def kiosk(g,x,w=3.6,h=2.4,t='PRASA'):
    dk,tr,pa,ok,cy=_m(); bryla(g,toon('blacha',.5),osm(x+.08,0,w-.16,h-.1,(0,0,.3,.3)),.45,2.15); g.box(tr,x,.3,h-.12,w,2.0,.12); g.box(ok,x+.15,.28,h-.16,w-.3,.05,.035); bryla(g,ok,[(x+.35,.95),(x+w*.62,.95),(x+w*.62+.12,1.72),(x+.47,1.72)],.41,.46); g.box(tr,x+.2,.22,.84,w*.62,.28,.07); pln(g,dk,x+w*.7,.45,0,.88,1.85,(0,0,.2,.2),.04); pln(g,ok2_(),x+w*.7+.13,.41,.95,.62,.7,.1,.02); g.box(cy,x+w*.7+.2,.39,1.74,.48,.02,.04); pln(g,dk,x+.25,.45,h-.58,w-.5,.36,.1,.12); text(t,ok,(x+w/2,.31,h-.4),.29)
    [pln(g,tr if q%2 else dk,x+.32+q*.32,.44,.24,.26,.46,.05,.05) for q in range(6)]
def automat(g,x,h=2.0,j=0):
    dk,tr,pa,ok,cy=_m(); bryla(g,dk,osm(x,0,1.04,h-.02,(0,0,.14,.14)),.5,1.3); pln(g,ok,x+.09,.5,.6,.64,h-.8,.1,.03); [g.box(dk,x+.09,.45,.62+q*.3,.64,.04,.04) for q in range(1,4)]; [g.rod(toon('metal',.32) if (q+r_)%2 else dk,(x+.19+q*.15,.44,.67+r_*.3),(x+.19+q*.15,.44,.84+r_*.3),.045,8) for q in range(4) for r_ in range(4)]; pln(g,ok2_(),x+.79,.5,1.2,.18,.36,.04,.03); g.box(cy,x+.8,.47,1.05,.16,.03,.04); g.box(tr,x+.14,.46,.22,.6,.05,.2); g.box(tr,x-.02,.46,h-.05,1.08,.86,.05)
def lawka(g,x,w=2.2):
    dk,tr,pa,ok,cy=_m(); bryla(g,tr,[(x+.12,.4),(x+w-.12,.4),(x+w,.47),(x+w,.53),(x,.53),(x,.47)],2.0,2.5); g.box(ok,x+.25,2.02,.385,w-.5,.4,.015); [bryla(g,dk,[(x+q,0),(x+q+.3,0),(x+q+.2,.4),(x+q+.1,.4)],2.1,2.4) for q in(.2,w-.5)]; bryla(g,dk,osm(x+.1,.62,w-.2,.4,.12),2.52,2.58)
def walizki(g,x,w=2.4,h=1.2):
    """platforma bagażowa z zasobnikami; wierzch na h"""
    dk,tr,pa,ok,cy=_m(); bryla(g,dk,osm(x-.02,.1,w+.04,.2,.07),.45,1.75); g.box(cy,x+.2,.43,.16,w-.4,.03,.05); g.box(cy,x+.3,.6,.03,w-.6,1,.02); n=3; s=w/n
    for k in range(n): a=x+k*s+.03; bryla(g,pa if k%2 else toon('metal',.32),osm(a,.32,s-.06,h-.32,.1),.52,1.65); g.box(tr,a+.05,.5,h-.05,s-.16,1.15,.05); pln(g,dk,a+.1,.52,.44,s-.26,h-.72,.08,.03); g.box(ok,a+.18,.48,h-.52,s-.42,.02,.035)
def kolumna(g,u,k_):
    """podpora stacji: smukły trzon rozchylający się pod sklepienie, ze szczeliną światła"""
    dk,tr,pa,ok,cy=_m(); bryla(g,k_,[(u-.36,0),(u+.36,0),(u+.27,.9),(u+.25,3.2),(u-.25,3.2),(u-.27,.9)],2.0,2.64); K=[(u+s*(.25+1.45*(1-cos(pi/2*i/8))),3.2+2.12*sin(pi/2*i/8)) for s in(1,) for i in range(9)]; bryla(g,tr,K+[(2*u-a,b) for a,b in K[::-1]],1.98,2.66)
    g.box(dk,u-.4,1.95,0,.8,.74,.3); g.box(dk,u-.07,1.975,.95,.14,.04,2.5); g.box(ok,u-.03,1.96,1.05,.06,.04,2.3); g.box(cy,u-.3,1.94,.13,.6,.03,.05); g.box(tr,u-.31,1.96,3.12,.62,.72,.09)
def slupek(g,x,y,h=.95):
    """niski słupek ze świecącą głowicą"""
    dk,tr,pa,ok,cy=_m(); g.rod(dk,(x,y,.0),(x,y,h-.16),.07,8,.055); g.rod(ok,(x,y,h-.16),(x,y,h-.08),.05,8); g.rod(tr,(x,y,h-.08),(x,y,h),.075,8,.05)
def porecz(g,u0,u1,v,z0=.2,h=1.13):
    """balustrada mostu: skośne wsporniki, pas światła"""
    dk,tr,pa,ok,cy=_m(); st=toon('stalt',.09); g.box(st,u0,v-.02,z0,u1-u0,.13,.14); g.box(st,u0,v-.02,z0+h,u1-u0,.13,.1); g.box(ok,u0,v-.04,z0+h-.045,u1-u0,.03,.035)
    for k in range(int((u1-u0)/1.6)): a=u0+k*1.6; bryla(g,st,[(a,z0),(a+.16,z0),(a+.52,z0+h),(a+.36,z0+h)],v,v+.08); g.box(st,a+.75,v+.02,z0+.3,.5,.03,h-.55)
# ---------------------------------------------------------------- panorama
def wieza(g,R,x,y,w,d,h,m,s=1.,rodz=None,okna=.5):
    """megawieża: s skaluje detale (małe miasto za rzeką ma s<1)"""
    dk,tr,pa,ok,cy=_m(); r=R.randint(0,4) if rodz is None else rodz; c=x+w/2; li=lambda a,z,b,t=.07:g.box(ok if R.random()<.75 else MT['okno2'],a,y-.05*s,z,b,.05*s,t*s)
    if r==0: bryla(g,m,[(x,0),(x+w,0),(x+w*.86,h),(x+w*.3,h+w*.35),(x+w*.14,h*.97)],y,y+d); szer=lambda z:(x+w*.14*z/h,w*(1-.28*z/h))
    elif r==1: bryla(g,m,[(x,0),(x+w,0),(x+w,h*.55),(x+w*.8,h*.62),(x+w*.8,h),(x+w*.5,h*1.12),(x+w*.2,h),(x+w*.2,h*.62),(x,h*.55)],y,y+d); szer=lambda z:(x,w) if z<h*.55 else (x+w*.2,w*.6)
    elif r==2: [bryla(g,m,[(a,0),(a+w*.4,0),(a+w*.4,k),(a+w*.2,k+w*.2),(a,k)],y,y+d) for a,k in((x,h),(x+w*.6,h*.88))]; [g.box(tr,x+w*.38,y+d*.2,h*q,w*.24,d*.5,.35*s) for q in(.45,.7)]; szer=lambda z:(x,w*.4)
    elif r==3: bryla(g,m,[(x,0),(x+w,0),(x+w*.68,h*.8),(x+w*.6,h),(x+w*.4,h),(x+w*.32,h*.8)],y,y+d); szer=lambda z:(x+w*.4*z/h,w*(1-.8*z/h)); [pierscien(g,tr,(c,y+d/2,h*q),w*(.62-.35*q),.07*s,24) for q in(.72,.84)]
    else: bryla(g,m,osm(x,-1,w,h+1,(0,0,w*.38,w*.08)),y,y+d); szer=lambda z:(x,w)
    g.rod(dk,(c,y+d/2,h*.95),(c,y+d/2,h*1.15+1.5*s),.07*s,5,.03*s); g.box(cy if R.random()<.35 else ok,c-.03*s,y-.06*s,h*.12,.06*s,.05*s,h*.5)
    z=1.2*s
    while z<h*.92:
        a,b=szer(z); a+=.35*s; b-=.7*s
        if b>.4*s and R.random()<okna:
            q=R.uniform(0,.45)*b; li(a+q,z,R.uniform(.3,.55)*b,R.choice([.1,.1,.3]))
        z+=.72*s
