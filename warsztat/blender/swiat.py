"""Narożnik i druga ulica (Aleja pod Torami) w tym samym świecie co pierwsza; stąd biorą się i tła do gry, i ujęcie przejścia"""
from tlo import *
XH,YO=76.0,2.6                      # linia biegu na drugiej ulicy: x=XH; u=0 leży na y=YO
TT=M.Translation((XH,YO,0))@M.Rotation(pi/2,4,'Z')
L2=dict(lampy=[9.4,22.8,35.2,47.4,60.2])
def dom(g,R,x,y,w,d,h,m):
    """blok z oknami od południa i wschodu"""
    dk=toon('ciemny',.05); tr=toon('listwa',.7); g.box(m,x,y,0,w,d,h); g.box(tr,x-.15,y-.15,h-.4,w+.3,d+.3,.4)
    for a in range(int(w/2)):
        for z in range(int((h-2)/3)):
            if R.random()<.75: g.box(MT['okno'] if R.random()<.45 else dk,x+.6+a*2,y-.06,1.2+z*3,1.0,.08,1.6)
    for a in range(int(d/2)):
        for z in range(int((h-2)/3)):
            if R.random()<.75: g.box(MT['okno'] if R.random()<.45 else dk,x+w-.02,y+.6+a*2,1.2+z*3,.08,1.0,1.6)
    if R.random()<.5: a,b=x+w*.4,y+d*.5; g.rod(dk,(a,b,h+1.3),(a,b,h+3.3),1.0,14); g.rod(tr,(a,b,h+3.3),(a,b,h+4.1),1.15,14,.05); [g.rod(dk,(a+q,b+z,h),(a+q,b+z,h+1.4),.07,5) for q in(-.7,.7) for z in(-.7,.7)]
def tory(g,u0,u1):
    """kolej na estakadzie: nitowane słupy, dźwigary z kratownicą, podkłady, szyny"""
    st=toon('stalt',.09); dk=toon('ciemny',.05); tr=toon('listwa',.7); v0,v1=2.75,5.15; zb=4.95
    for v in(v0,v1):
        g.box(st,u0,v-.07,zb,u1-u0,.14,.1); g.box(st,u0,v-.07,zb+.62,u1-u0,.14,.1)
        n=int((u1-u0)/.8)
        for k in range(n): a=u0+k*.8; g.rod(st,(a,v,zb+(.08 if k%2 else .64)),(a+.8,v,zb+(.64 if k%2 else .08)),.035,4); g.box(st,a-.03,v-.05,zb,.06,.1,.7)
    for k in range(int((u1-u0)/1.1)): g.box(dk,u0+k*1.1,v0-.25,zb+.72,.26,v1-v0+.5,.16)
    for v in(3.3,4.6): g.box(tr,u0,v-.04,zb+.88,u1-u0,.08,.12)
    g.box(dk,u0,v0-.28,zb+.9,u1-u0,.05,.06)
    for k in range(int((u1-u0)/1.65)): g.rod(dk,(u0+k*1.65,v0-.25,zb+.88),(u0+k*1.65,v0-.25,zb+1.75),.025,4)
    for z in(1.3,1.75): g.rod(dk,(u0,v0-.25,zb+z-.45+.4),(u1,v0-.25,zb+z-.45+.4),.02,4)
    for u in[-17.0]+[1.2+6.4*k for k in range(13)]:
        if not u0<=u<=u1: continue
        for v in(3.05,4.95):
            g.box(st,u-.17,v-.17,.12,.34,.34,zb-.12); g.box(dk,u-.26,v-.26,.12,.52,.52,.55); g.box(dk,u-.21,v-.21,zb-.5,.42,.42,.12)
            for z in range(9): g.box(tr,u-.185,v-.12,.9+z*.42,.02,.05,.05); g.box(tr,u-.12,v-.185,.9+z*.42,.05,.02,.05); g.box(tr,u+.07,v-.185,.9+z*.42,.05,.02,.05)
            for s in(1,-1): g.rod(st,(u+s*.1,v,zb-1.0),(u+s*1.0,v,zb+.02),.06,5)
        g.box(st,u-.12,2.7,zb-.2,.24,2.5,.22)
def stragan(g,x,w=3.4):
    dk=toon('ciemny',.05); tr=toon('listwa',.7); a=toon('drewno',.45); n=int(w/.34)
    for q in(.08,w-.08):
        for v in(.4,1.8): g.rod(dk,(x+q,v,0),(x+q,v,2.2),.035,6)
    for k in range(n): m=tr if k%2 else dk; s=w/n; g.box(m,x+k*s,.25,2.18,s,1.7,.07); g.box(m,x+k*s,.22,1.92,s,.04,.3)
    g.box(a,x+.15,.55,0,w-.3,1.1,.85); g.box(tr,x+.05,.45,.85,w-.1,1.3,.08)
    R=random.Random(5)
    for k in range(int(w/.5)): b=x+.25+k*.5; g.box(a,b,.5,.93,.42,.6,.16); [g.rod(MT['okno'] if R.random()<.5 else dk,(b+.1+q*.11,.62+.0,1.08),(b+.1+q*.11,.62,1.22),.055,8) for q in range(3)]
    g.rod(dk,(x+w/2,1,2.18),(x+w/2,1,1.95),.01,4); g.box(MT['okno'],x+w/2-.12,.9,1.78,.24,.2,.18)
def schody(g,u):
    st=toon('stalt',.09); dk=toon('ciemny',.05); tr=toon('listwa',.7); n=20
    for k in range(n): z=.12+4.7*(k+1)/n; a=u+k*.27; g.box(tr if k%1==0 else dk,a,1.9+.95,z-.05,.29,1.15,.06)
    for v in(2.85,4.0):
        g.rod(st,(u,v,.1),(u+n*.27,v,4.8),.07,5); g.rod(dk,(u,v,1.1),(u+n*.27,v,5.8),.03,5); [g.rod(dk,(u+k*.54,v,.12+4.7*k/10),(u+k*.54,v,1.1+4.7*k/10),.02,4) for k in range(11)]
    g.box(dk,u-1.5,2.8,.12,1.3,1.3,2.5); g.box(MT['okno'],u-1.35,2.76,1.0,1.0,.05,1.1); g.box(tr,u-1.6,2.7,2.62,1.5,1.5,.1)
def ulica1(domy=True):
    """wschodni koniec pierwszej ulicy: to samo co w tlo.glowna(), ale z narożną kamienicą i przecznicą"""
    R=random.Random(21); g=Geo(); dk=toon('ciemny',.05); tr=toon('listwa',.7); bt=toon('beton',.42); CX=XH-2.9
    X0=-20 if domy else 64
    g.box(wet(),X0,-14,-.3,CX-X0,16.9,.3); g.box(wet(),CX,-14,-.3,18,100,.3)
    g.box(bt,X0,2.9,-.3,CX-X0,4.7,.42); g.box(tr,X0,2.8,-.02,CX-X0,.16,.15); g.box(bt,CX-4.7,7.6,-.3,4.7,78,.42); g.box(tr,CX-.06,2.8,-.02,.16,82,.15)
    if not domy: g.out(); return g
    for k in range(62): g.box(dk,-20+k*1.5,2.96,.121,.03,4.6,.004)
    P=[(-14,15.5,14,'mur3','x'),(3.2,8.2,13,'mur2','shop'),(13.6,8.6,5.6,'mur','shop'),(28.4,9.6,16,'mur3',''),(40.6,8.8,13.5,'mur2','esc'),(58.4,12,8.2,'mur','shop')]
    for x,w,h,mu,o in P: g.m=M.Translation((x,5.6,.12)); facade(g,R,w,h,MT[mu],.42,esc=o=='esc',shop=o in('x','shop')); g.m=M()
    a=17.8; g.rod(dk,(a,8,7),(a,8,9.4),1.1,14); g.rod(tr,(a,8,9.4),(a,8,10.2),1.25,14,.05); [g.rod(dk,(a+q,8+z,5.6),(a+q,8+z,7.1),.07,5) for q in(-.8,.8) for z in(-.8,.8)]
    siatka(g,38.1,40.5,6.8); siatka(g,49.5,58.3,6.8); siatka(g,22.4,28.3,6.8); tablica(g,50.6,6.2,3.5,5.2,2.5,'OBIEKT ZERO',.7); tablica(g,23.0,6.2,3.3,4.7,3.1,'ZARZĄD CZUWA',.52,True)
    for x,t,z in((40.4,'HOTEL',3.3),):
        h=len(t)*.66+.3; g.box(dk,x-.4,4.4,z,.8,.25,h); [g.box(tr,x+q,4.37,z-.03,.05,.3,h+.06) for q in(-.43,.38)]; [text(c,MT['okno'],(x,4.36,z+h-.48-i*.66),.7) for i,c in enumerate(t)]
    for x,f in((26,1),(39.2,1),(49.8,1),(62,-1)): lampa(g,x,2.4,f,5.4)
    rusztowanie(g,29.2,.3,8,2.55,4.7); skrzynia(g,44,.4,0,1.1); skrzynia(g,45.15,.35,0,1.2); skrzynia(g,45.2,.4,1.2,1.1); kontener(g,52,.4,5.4,2.55)
    for x in(42.2,42.7,60.4): g.rod(dk,(x,2.7,.12),(x,2.7,.95),.06,8); g.rod(tr,(x,2.7,.74),(x,2.7,.83),.064,8)
    smietnik(g,39.6,4.6,.6)
    pas=toon('pasy',.62)   # przejścia dla pieszych i linie
    for k in range(17): g.box(pas,69.0,-13+k*.92,.0,2.6,.5,.004)
    for k in range(15): g.box(pas,73.7+k*.95,4.4,.0,.5,2.6,.004)
    # hydrant na rogu
    g.rod(tr,(71.9,3.5,.12),(71.9,3.5,.75),.12,10); g.rod(dk,(71.9,3.5,.75),(71.9,3.5,.9),.14,10,.05); g.rod(dk,(71.7,3.5,.55),(72.1,3.5,.55),.06,8)
    g.out(); return g
def ulica2(tor=72):
    przed=set(D.objects); R=random.Random(33); g=Geo(); dk=toon('ciemny',.05); tr=toon('listwa',.7)
    for u,w,h,mu,o in((3,8,8.2,'mur','shop'),(13.6,8.6,13,'mur2','esc'),(22.4,10.8,9.4,'mur3','kino'),(37,9.2,14,'mur','shop'),(46.4,9.6,12,'mur2',''),(56.2,14,15,'mur3','shop')):
        g.m=TT@M.Translation((u,5.6,.12)); facade(g,R,w,h,MT[mu],.42,esc=o=='esc',shop=o=='shop')
        if o=='kino':
            g.box(dk,.6,-.12,0,w-1.2,.14,3.2); [g.box(MT['okno2'] if k%2 else MT['okno'],1.0+k*1.5,-.16,.5,1.05,.05,1.9) for k in range(6)]; [g.box(dk,1.5+k*1.5,-.2,.5,.05,.05,1.9) for k in range(6)]
            g.box(dk,.4,-1.5,3.25,w-.8,1.5,1.05); g.box(tr,.32,-1.56,3.18,w-.64,1.6,.09); g.box(tr,.32,-1.56,4.28,w-.64,1.6,.09); [g.box(MT['okno'],.5+k*.36,-1.58,3.19,.12,.04,.07) for k in range(28)]
    g.m=TT; text('KINO POŁUDNIE',MT['okno'],(30.0,4.07,3.78),.66); siatka(g,11.1,13.5,6.8); siatka(g,33.4,36.9,6.8); smietnik(g,11.4,5.2,.8)
    a=35.2; g.rod(dk,(a,9.5,6.4),(a,9.5,9.6),1.5,16); g.rod(tr,(a,9.5,9.6),(a,9.5,10.8),1.7,16,.05); [g.rod(dk,(a+q,9.5+z,0),(a+q*.8,9.5+z*.8,6.5),.09,5) for q in(-1.3,1.3) for z in(-1.3,1.3)]; [g.rod(dk,(a-1.2,8.3,z),(a+1.2,8.3,z+2),.05,4) for z in(1,3.4)]
    tory(g,-20,tor); stragan(g,15.2); skrzynia(g,18.9,.4,0,1.1); furgon(g,26.6,.4); rusztowanie(g,36.6,.3,8,2.55,4.7); skrzynia(g,49.4,.4,0,1.1); kontener(g,51,.4,5.4,2.55,'M-12'); schody(g,46.3)
    g.box(dk,47.4,2.5,2.9,3.6,.16,.7); text('STACJA WSCHÓD',MT['okno'],(49.2,2.48,3.25),.42)
    for x,t,z in((13.2,'BAR',3.3),(57.4,'TEATR',2.55)):
        h=len(t)*.66+.3; g.box(dk,x-.4,4.4,z-1.2,.8,.25,h); [g.box(tr,x+q,4.37,z-1.23,.05,.3,h+.06) for q in(-.43,.38)]; [text(c,MT['okno'],(x,4.36,z-1.2+h-.48-i*.66),.7) for i,c in enumerate(t)]
    for u in L2['lampy']: lampa(g,u,2.2,1,5.4)
    for x in(6.3,6.8,24.4,24.9,33.2,45.6,58.4): g.rod(dk,(x,2.72,.12),(x,2.72,.95),.06,8); g.rod(tr,(x,2.72,.74),(x,2.72,.83),.064,8)
    for k in range(48): g.box(dk,3+k*1.5,2.96,.121,.03,4.6,.004)
    g.m=M(); g.out(); R3=TT.to_3x3()
    for o in set(D.objects)-przed:
        if o.name.split('.')[0]=='t' and o.type=='FONT': o.location=TT@V(o.location); o.rotation_euler=(R3@o.rotation_euler.to_matrix()).to_euler()
def szyld_rogu():
    """wielki neon nad witrynami: wyżej niż kadr gry, więc widać go dopiero, gdy kamera schodzi nisko"""
    g=Geo(); dk=toon('ciemny',.05); tr=toon('listwa',.7); g.box(dk,59.6,5.28,6.02,9.2,.2,1.42); g.box(tr,59.5,5.24,5.96,9.4,.26,.07); g.box(tr,59.5,5.24,7.43,9.4,.26,.07); [g.rod(dk,(x,5.3,7.4),(x,5.9,8.1),.04) for x in(60,64.2,68.4)]; g.out(); text('NOKTURN',MT['okno'],(64.2,5.25,6.72),1.42)
def miasto():
    R=random.Random(9); g=Geo(); W=['mur','mur2','mur3']
    for i in range(9):
        for k in range(8):
            x=-6+i*8.4+R.uniform(-1,1); y=16+k*10+R.uniform(-1,1)
            if x>58: continue
            r=k+(8-i)*.55; h=R.uniform(8,13)+r*2.1; 
            if 14<x<52 and k<3: h=R.uniform(5,8)
            dom(g,R,x,y,R.uniform(6,8),R.uniform(6,8),h,MT[R.choice(W)] if k<3 else toon('dal',.42))
    g.out()
def zbuduj(smp=8,czesc=('1','2','r','m')):
    FOG.update(a=9e5,b=9.9e5,c=.6); reset(); materialy(); s=setup(100,100,smp); sky(.6,.3)
    if '1' in czesc: ulica1()
    if '2' in czesc: ulica2()
    if 'r' in czesc: szyld_rogu()
    if 'm' in czesc: miasto()
    return s
WYP=1.5
def wypelnienie():
    """miękkie doświetlenie drugiej ulicy: cienie są szare, nie czarne"""
    o=sun((-.5,-.05,-.55),0); o.data.use_shadow=False; return o
def orto2(u,w,h,ppm,feet):
    orto(u,w,h,ppm,feet); c=bpy.context.scene.camera; c.matrix_world=TT@M.LocRotScale(c.location,c.rotation_euler,None)
if __name__=='__main__':
    q=sys.argv[1:]; os.makedirs('w2',exist_ok=True); s=zbuduj(8,('1','2','r')); s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'; o=sun((-.72,.4,-.62),5.6); wyp=wypelnienie()
    wyp.rotation_euler=(TT.to_3x3()@V((.1,.85,-.5))).to_track_quat('-Z','Y').to_euler()
    if 'g' in q:
        for i in(4,5): orto(i*12.8,1536,900,120,150); zap(f'w2/g{i}.png')
    if 'h' in q:
        wyp.data.energy=WYP; o.rotation_euler=(TT.to_3x3()@V((-.72,.4,-.62))).to_track_quat('-Z','Y').to_euler()
        for i in range(5):
            if len(q)>1 and any(a.isdigit() for a in q) and str(i) not in q: continue
            orto2(i*12.8,1536,900,120,150); zap(f'w2/h{i}.png')
