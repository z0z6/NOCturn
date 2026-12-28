"""Dach wieżowca (kafle v0-v4), sylwetki trzech wież (wo, ws, wz) i film z wjazdu na dach.
Użycie: python3 dach.py v | w | winda ORG|SP|ZAR KATALOG od:do"""
import sys; from tlo import *; from jutro import *; import intro as I
def dach():
    s=start(); R=random.Random(31); g=Geo(); dk,tr,pa,ok,cy=[toon('ciemny',.05),toon('listwa',.7),toon('panel',.24),MT['okno'],MT['cyan']]; bt=toon('beton',.42); st=toon('dachp',.2,spec=.25)
    g.box(wet(),-20,-14,-.3,104,16.4,.3); g.box(st,-20,2.4,-.3,104,3.2,.36)
    for k in range(56): g.box(dk,-20+k*1.9,2.42,.061,.035,3.2,.004)
    # krawędź dachu: ścięty gzyms z listwą światła i poręczą
    bryla(g,tr,[(-20,.06),(84,.06),(84,.95),(-20,.95)],5.6,6.0); g.box(dk,-20,5.55,.2,104,.06,.5); g.box(ok,-20,5.52,.62,104,.04,.05); g.box(tr,-20,5.45,.95,104,.7,.09)
    for k in range(44): a=-20+k*2.4; g.box(dk,a,5.7,1.04,.07,.07,.9)
    g.box(dk,-20,5.7,1.9,104,.07,.06); g.box(cy,-20,5.68,1.5,104,.02,.02)
    def klimat(x,w,h,n):   # blok chłodni z wentylatorami; wierzch na h
        bryla(g,pa,osm(x,.1,w,h-.24,.18),.5,2.6); bryla(g,tr,osm(x-.05,h-.16,w+.1,.16,(.05,.05,0,0)),.42,2.7); s_=w/n
        for i in range(n):
            c=(x+s_*(i+.5),.44,h*.5); r=min(s_*.38,h*.36); g.rod(dk,(c[0],.5,c[2]),(c[0],.44,c[2]),r*1.12,24); pierscien(g,tr,c,r,.035,28,'y')
            for q in range(5): a=q*2*pi/5+i; g.add(MT['okno2'],[(c[0]+cos(a)*r*.18,.41,c[2]+sin(a)*r*.18),(c[0]+cos(a-.35)*r*.9,.41,c[2]+sin(a-.35)*r*.9),(c[0]+cos(a+.2)*r*.9,.41,c[2]+sin(a+.2)*r*.9)],[(0,1,2)])
            g.rod(cy,(c[0],.4,c[2]),(c[0],.38,c[2]),r*.16,12)
        g.box(ok,x+.2,.47,.24,w-.4,.03,.05)
    klimat(12,5.5,2.2,3); skrzynia(g,20.6,.4,0,1.15); skrzynia(g,31.2,.4,0,1.2); kontener(g,22.4,.4,5.6,2.55,'D-9'); klimat(33,6,2.55,3); skrzynia(g,42.6,.4,0,1.3); skrzynia(g,43.9,.4,0,1.3)
    # drugi poziom nad chłodnią: pomost serwisowy
    for q in(34.3,37.5): bryla(g,dk,[(q,2.55),(q+.2,2.55),(q+.2,4.05),(q,4.05)],1.2,1.5)
    bryla(g,tr,[(34,4.05),(38,4.05),(38,4.25),(34,4.25)],.3,1.9); g.box(ok,34.2,.28,4.1,3.6,.03,.05)
    # za plecami: nadbudówki, kopuły łączności, rury
    for x,w,h in((-6,9,5.2),(27.4,6.2,4.4),(58.6,9,6)):
        g.m=M.Translation((x,4.0,.06)); bryla(g,toon('mur3',.17),osm(0,0,w,h,.5),0,1.5); pln(g,dk,.4,-.02,.5,w-.8,h-1.2,.4,.05)
        for k in range(int((w-1.2)/.62)):
            l=R.uniform(.7,h-2); g.box(ok if R.random()<.7 else pa,.7+k*.62,-.12,.9+R.uniform(0,h-2.2-l),.3,.04,l)
        g.box(tr,-.1,-.2,h,w+.2,1.8,.14); g.box(cy,.4,-.22,h-.35,w*.3,.03,.06); g.m=M()
    pln(g,tr,44.6,4.1,1.6,5.2,3.6,.4,.16); pln(g,dk,44.75,3.93,1.75,4.9,3.3,.34,.05); [bryla(g,dk,[(q,0),(q+.24,0),(q+.24,1.7),(q,1.7)],4.05,4.3) for q in(45.4,48.6)]   # tablica na znak frakcji
    for k in range(4): z=.35+k*.28; g.rod(pa if k%2 else dk,(-20,4.9,z),(84,4.9,z),.1,8)
    zbiornik(g,9.3,4.6,0,.9,3.5,1.15); zbiornik(g,41,4.7,0,.8,2.9,.95)
    # iglica: cokół, cewki, maszt
    x=54; y=3.5
    for r,h,m in((2.5,.3,tr),(2.2,.42,dk),(1.9,.6,tr)): g.rod(m,(x,y,0),(x,y,h),r,40)
    pierscien(g,cy,(x,y,.62),1.75,.045,48); g.rod(pa,(x,y,.6),(x,y,2.6),1.05,24,.7)
    for k in range(6): z=2.7+k*.62; r=.92-k*.09; g.rod(tr,(x,y,z),(x,y,z+.16),r,30); g.rod(cy,(x,y,z+.2),(x,y,z+.26),r*.86,30); g.rod(dk,(x,y,z+.16),(x,y,z+.62),r*.55,20)
    g.rod(tr,(x,y,6.4),(x,y,13),.3,14,.05)
    for q in(-1,1):   # odciągi
        g.rod(dk,(x+q*3.4,y+.8,.1),(x,y,6.2),.05,6); bryla(g,pa,osm(x+q*3.4-.35,0,.7,.6,.12),y+.5,y+1.2); g.rod(dk,(x+q*2.1,y-.4,.1),(x,y,4.4),.035,6)
    for r,m in((1.5,'cyan'),(1.25,'okno')):   # świetlny krąg na podłodze, w którym staje NOCK
        for k in range(48): a,b=2*pi*k/48,2*pi*(k+1)/48; g.add(MT[m],[(x+cos(q)*l,-.1+sin(q)*l,.012) for q,l in((a,r),(a,r+.05),(b,r+.05),(b,r))],[(0,1,2,3)])
    g.rod(cy,(x,.9,.03),(x,3.0,.1),.035,6); g.out(); sun((-.72,.4,-.62),5.6); return s
def panorama():
    """dalekie miasto widziane z dachu: same szczyty, dalej jaśniejsze"""
    s=start(8,(40,190),.4); g=Geo(); R=random.Random(77)
    for y,st_,lo,hi,sk in((14,3.0,1.6,3.6,.34),(60,3.4,3.0,5.2,.34),(120,4.4,4.0,6.4,.34)):
        for k in range(int(64/(st_*.66))):
            ww=R.uniform(.7,1.05)*st_; h=R.uniform(lo,hi)-y*sin(rad(7))*1.0; x=-8+k*st_*.66; g.m=M.Translation((x,y,-8-y*.122)); wieza(g,R,0,0,ww*.62,2,(8+y*.122+h)/1.1,toon('mur3' if y<30 else 'dal',.3),.42)
    g.m=M(); g.out(); sun((-.72,.4,-.62),5.6); return s
def wieza_sama(k):
    s=start(8); g=Geo(); H=128 if k=='SP' else 118; sy=toon('wiez',.13); I.wiezowiec(g,k,0,0,H,13.5,ord(k[0])); g.out(); sun((-.6,.55,-.4),1.9); sun((.5,.7,-.3),1.2); w,h=300,1000; orto(-22,w,h,1000/(H+34),0); zap({'ORG':'w/wo.png','SP':'w/ws.png','ZAR':'w/wz.png'}[k])
def winda(k,out,fr,w=1280):
    """kamera jedzie w górę po ścianie wieżowca, aż pod iglicę i chmury"""
    FOG.update(a=60,b=470,c=.25); reset(); materialy(); I.mat_jasne(); s=setup(w,w//2,4); sky(.24,.05); g=Geo(); R=random.Random(5); H=128 if k=='SP' else 118; I.wiezowiec(g,k,0,150,H,13.5,ord(k[0]))
    for y,n,hh in((205,22,(26,60)),(250,26,(30,74)),(310,30,(40,80))):
        for i in range(n): ww=R.uniform(8,14); x=(i-n/2)*13+R.uniform(-2,2); (wieza(g,R,x,y,ww,10,R.uniform(*hh),toon('dal',.22),1.5) if abs(x)>14 or y>240 else 0)
    # szyb windy z kabiną w lewym filarze
    dk,tr=toon('ciemny',.05),toon('listwa',.7); g.box(dk,-1.3,142.0,0,2.6,.5,H-4); [g.box(tr,q,141.7,0,.22,.8,H-3) for q in(-1.5,1.28)]
    for i in range(int(H/6)): g.box(tr,-1.4,141.8,i*6,2.8,.4,.25)
    g.out(); ch=Geo()
    for i in range(300):
        x=R.uniform(-240,240); y=R.uniform(120,400); I.kula(ch,(toon('chmury',.2),toon('chmury2',.13),toon('chmury3',.3))[i%3],(x,y,186+abs(x)*.05+R.uniform(-7,22)),R.uniform(13,30),1.5,1,.55,18,9)
    ch.out(); kab=Geo(); bryla(kab,tr,osm(-1.25,0,2.5,3.4,.3),140.6,142); bryla(kab,MT['okno'],osm(-1.0,.35,2.0,2.7,.24),140.5,140.62); I.kula(kab,dk,(.05,140.45,2.0),.2); bryla(kab,dk,[(-.32,.4),(.42,.4),(.3,1.75),(-.2,1.75)],140.4,140.48); kab.box(MT['cyan'],-1.0,140.5,-.12,2.0,.6,.1); K=kab.out(); deszcz(0,112,900,4,(46,40,26),.25); D1=[o for o,_,_,_ in DESZCZ]+[q for _,q,_,_ in DESZCZ]; S=sun((-.6,.55,-.4),1.9); B=sun((0,.6,-.8),0); cam((0,-9,1),(0,0,1)); os.makedirs(out,exist_ok=True)
    for f in fr:
        p=f'{out}/{f:04d}.png'
        if os.path.exists(p): continue
        t=f/24; u=f/107; e=I.zw(u)*.75+u*.25; z=H*.42+(H*.52)*e; [setattr(o,'location',(0,0,z)) for o in K]; cam((-17+5*e,107-9*e,z-6-7*e),(1.5-1*e,150,z+7+17*e*e),27,.05*(1-e)); pada(t,30)
        for o in D1: o.location.z+=z-12
        przed=set(D.objects); G=Geo(); e2=0
        for i,(t0,dx) in enumerate(((1.0,-60),(2.5,38),(3.55,0))):
            d=t-t0
            if 0<=d<.4 and(d<.12 or d>.2): I.piorun(G,(dx*1.2+14,158,H+92),(dx,150 if dx==0 else 230,H+27 if dx==0 else 62),i*9+3+int(d>.2),.5 if dx else .6); e2=1-d*2
        G.out(); B.data.energy=8*e2; bez_swiatla(); s.render.filepath=p; a=I.T_(); bpy.ops.render.render(write_still=True); print('KL',k,f,round(I.T_()-a,1),flush=True); I.U2.czysc(set(D.objects)-przed)
if __name__=='__main__':
    os.makedirs('w',exist_ok=True); q=sys.argv[1]
    if q=='v':
        dach(); n=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(5)
        for i in n: orto(i*12.8,1536,900,120,150); zap(f'w/v{i}.png')
    if q=='x':
        panorama()
        for i in range(3): orto(i*12.8,1536,900,120,150); zap(f'w/x{i}.png')
    if q=='w': [wieza_sama(k) for k in('ORG','SP','ZAR')]
    if q=='winda': a=list(map(int,sys.argv[4].split(':'))); winda(sys.argv[2],sys.argv[3],range(*a) if len(a)>1 else a)
