"""Warstwy paralaksy do gry: rzut równoległy z lekkim nachyleniem, każda warstwa osobno z przezroczystością"""
import sys,os,json; from ujecia import *
PIT=rad(7); U=V((0,sin(PIT),cos(PIT))); F=V((0,cos(PIT),-sin(PIT)))
def orto(x,w,h,ppm,feet):
    """kadr od x, stopy feet px od dołu"""
    s=bpy.context.scene; c=cam((0,0,0),(0,1,0),50); c.data.type='ORTHO'; c.data.ortho_scale=max(w,h)/ppm; c.data.clip_end=400; m=V((x+w/ppm/2,0,0))+U*((h/2-feet)/ppm); c.location=m-F*40; c.rotation_euler=F.to_track_quat('-Z','Y').to_euler(); s.render.resolution_x=w; s.render.resolution_y=h
def start(smp=8,fog=(900,999),c=.6):
    FOG.update(a=fog[0],b=fog[1],c=c); reset(); materialy(); s=setup(100,100,smp); s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'; sky(.6,.3); return s
def zap(n): bez_swiatla(); bpy.context.scene.render.filepath=n; bpy.ops.render.render(write_still=True); print('KL',n,flush=True)
def bryla(g,m,pts,y0,y1):
    n=len(pts); g.add(m,[(x,y0,z) for x,z in pts]+[(x,y1,z) for x,z in pts],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
def furgon(g,x,y):
    a=toon('blacha',.5); dk=toon('ciemny',.05); tr=toon('listwa',.7); gl=MT['szyba']
    bryla(g,a,[(x,.42),(x+4.6,.42),(x+4.65,1.0),(x+4.45,1.16),(x+3.72,1.98),(x+3.55,2.05),(x+.12,2.05),(x,1.9)],y,y+1.75)
    bryla(g,gl,[(x+3.0,1.15),(x+4.2,1.15),(x+3.62,1.86),(x+3.0,1.86)],y-.02,y+.01); g.box(dk,x+.0,y-.03,.36,4.68,1.8,.14); g.box(tr,x+.1,y-.02,1.02,4.4,.03,.05)
    for q in(1.0,2.85): g.box(dk,x+q,y-.015,.5,.025,.03,1.5)
    for q in(.95,3.65):
        g.rod(dk,(x+q,y-.05,.37),(x+q,y+.25,.37),.37,24); g.rod(tr,(x+q,y-.07,.37),(x+q,y-.04,.37),.2,16); g.rod(dk,(x+q,y-.08,.37),(x+q,y-.06,.37),.09,10)
    g.box(MT['okno'],x+4.5,y-.02,.78,.14,.2,.16); g.box(MT['czerw'],x-.02,y-.02,.8,.06,.14,.26); g.box(dk,x+3.15,y-.03,1.0,.2,.02,.04)
def skrzynia(g,x,y,z,s):
    a=toon('drewno',.45); tr=toon('listwa',.7); dk=toon('ciemny',.05); g.box(dk,x+.04,y+.04,z+.02,s-.08,s-.08,s-.04)
    for k in range(5): g.box(a,x+.05+k*(s-.1)/5,y+.02,z+.05,(s-.1)/5-.03,.04,s-.1)
    for q in(0,s-.12): g.box(tr,x,y-.02,z+q,s,.08,.12); g.box(tr,x+q,y-.02,z,.12,.08,s)
    g.box(tr,x,y,z+s-.05,s,s,.05)
def kontener(g,x,y,w,h,nap='K-7'):
    a=toon('kont',.34); tr=toon('listwa',.7); dk=toon('ciemny',.05); n=int(w/.22)
    g.box(a,x,y+.06,.1,w,2.2,h-.14)
    for k in range(n): g.box(a if k%2 else dk,x+.12+k*(w-.24)/n,y,.24,(w-.24)/n*.55,.08,h-.46)
    for q in(.08,h-.2): g.box(tr,x,y-.03,q,w,.14,.14)
    for q in(0,w-.14): g.box(tr,x+q,y-.03,.08,.14,.14,h-.12)
    text(nap,MT['okno'],(x+w/2,y-.05,h*.55),1.15)
def rusztowanie(g,x,y,w,z1,z2):
    dk=toon('ciemny',.05); tr=toon('listwa',.7); a=toon('drewno',.45); n=4; st=w/n
    for q in(y,y+1.3):
        for k in range(n+1): g.rod(tr if q==y else dk,(x+k*st,q,0),(x+k*st,q,z2+1.0 if 0<k<n else z1+1.0),.035,8)
        for z in(z1-.06,1.0,z2-.06): 
            a0,a1=(x,x+w) if z<z2-.1 else (x+st,x+w-st); g.rod(tr if q==y else dk,(a0,q,z),(a1,q,z),.028,6)
        for z,a0,a1 in((z1+.95,x,x+w),(z2+.95,x+st,x+w-st)): g.rod(dk,(a0,y+1.3,z),(a1,y+1.3,z),.028,6)
    for k in range(n): g.rod(dk,(x+k*st,y+1.3,0 if k%2 else z1),(x+(k+1)*st,y+1.3,z1 if k%2 else 0),.022,6)
    for z,a0,a1 in((z1,x-.15,x+w+.15),(z2,x+st-.15,x+w-st+.15)):
        for k in range(4): g.box(a,a0,y-.05+k*.35,z-.05,a1-a0,.32,.05)
        g.box(tr,a0,y-.08,z-.07,a1-a0,.03,.08)
def siatka(g,x0,x1,y,h=2.3):
    dk=toon('ciemny',.05); tr=toon('listwa',.7); n=int((x1-x0)/.22)
    for k in range(-int(h/.22),n):
        for s in(1,-1):
            a=x0+k*.22 if s>0 else x0+(k+h/.22)*.22; b=a+s*h; pa,pb=(a,0),(b,h); 
            t0,t1=0,1
            for v in(x0,x1):
                if b!=a:
                    t=(v-a)/(b-a)
                    if (a<x0 and v==x0 and s>0) or (a>x1 and v==x1 and s<0): t0=max(t0,t)
                    if (b>x1 and v==x1 and s>0) or (b<x0 and v==x0 and s<0): t1=min(t1,t)
            if t1>t0: g.rod(tr,(a+(b-a)*t0,y,h*t0),(a+(b-a)*t1,y,h*t1),.009,3)
    k=x0
    while k<=x1+.01: g.rod(dk,(k,y,0),(k,y,h+.25),.05,8); k+=(x1-x0)/max(1,round((x1-x0)/2.4))
    g.rod(dk,(x0,y,h),(x1,y,h),.03,6)
def tablica(g,x,y,z,w,h,t,sz,oko=False):
    dk=toon('ciemny',.05); tr=toon('listwa',.7); g.box(tr,x-.1,y-.06,z-.1,w+.2,.3,h+.2); g.box(dk,x,y-.1,z,w,.1,h)
    for q in(w*.22,w*.78): g.box(dk,x+q-.1,y+.05,0,.2,.2,z)
    if oko:
        c=(x+w/2,z+h*.62); a=1.25; P=[(c[0]+a*cos(k*pi/14),c[1]+.62*sin(k*pi/14)*1) for k in range(15)]+[(c[0]-a*cos(k*pi/14),c[1]-.62*sin(k*pi/14)) for k in range(1,14)]; bryla(g,MT['okno'],P,y-.14,y-.1); g.rod(dk,(c[0],y-.18,c[1]),(c[0],y-.13,c[1]),.46,24); g.rod(MT['okno'],(c[0]+.12,y-.2,c[1]+.14),(c[0]+.12,y-.17,c[1]+.14),.12,12); text(t,MT['okno'],(x+w/2,y-.12,z+h*.17),sz)
    else: text(t,MT['okno'],(x+w/2,y-.12,z+h/2),sz)
PLAT=[[7.0,8.95,1.36],[18.4,22.0,2.06],[29.2,37.2,2.55],[31.2,35.2,4.7],[44.0,45.1,1.1],[45.15,46.35,1.2],[45.2,46.3,2.3],[52,57.4,2.55]]
def glowna():
    s=start(); R=random.Random(21); g=Geo(); dk=toon('ciemny',.05); tr=toon('listwa',.7); bt=toon('beton',.42)
    g.box(wet(),-20,-14,-.3,104,16.9,.3); g.box(bt,-20,2.9,-.3,104,4.7,.42); g.box(tr,-20,2.8,-.02,104,.16,.15)
    for k in range(70): g.box(dk,-20+k*1.5,2.96,.121,.03,4.6,.004)
    P=[(-14,15.5,14,'mur3','x'),(3.2,8.2,13,'mur2','shop'),(13.6,8.6,5.6,'mur','shop'),(28.4,9.6,16,'mur3',''),(40.6,8.8,13.5,'mur2','esc'),(58.4,12,15,'mur','shop')]
    for x,w,h,mu,o in P:
        g.m=M.Translation((x,5.6,.12)); facade(g,R,w,h,MT[mu],.42,esc=o=='esc',shop=o in('x','shop')); g.m=M()
    a=17.8; g.rod(dk,(a,8,7),(a,8,9.4),1.1,14); g.rod(tr,(a,8,9.4),(a,8,10.2),1.25,14,.05); [g.rod(dk,(a+q,8+z,5.6),(a+q,8+z,7.1),.07,5) for q in(-.8,.8) for z in(-.8,.8)]
    siatka(g,22.4,28.3,6.8); siatka(g,11.5,13.5,6.8); siatka(g,38.1,40.5,6.8); siatka(g,49.5,58.3,6.8)
    tablica(g,23.0,6.2,3.3,4.7,3.1,'ZARZĄD CZUWA',.52,True); tablica(g,50.6,6.2,3.5,5.2,2.5,'OBIEKT ZERO',.7)
    for x,t,z in((3.0,'APTEKA',2.9),(40.4,'HOTEL',3.3)):
        h=len(t)*.66+.3; g.box(dk,x-.4,4.4,z,.8,.25,h); [g.box(tr,x+q,4.37,z-.03,.05,.3,h+.06) for q in(-.43,.38)]; [text(c,MT['okno'],(x,4.36,z+h-.48-i*.66),.7) for i,c in enumerate(t)]
    g.box(dk,14.6,4.9,3.75,5.2,.3,.85); text('SKLEP CAŁODOBOWY',MT['okno'],(17.2,4.87,4.17),.42)
    for x,f in((11.4,1),(26,1),(39.2,1),(49.8,1),(62,-1)): lampa(g,x,2.4,f,5.4)
    smietnik(g,7,.5); furgon(g,18,.4); rusztowanie(g,29.2,.3,8,2.55,4.7); skrzynia(g,44,.4,0,1.1); skrzynia(g,45.15,.35,0,1.2); skrzynia(g,45.2,.4,1.2,1.1); kontener(g,52,.4,5.4,2.55)
    for x in(1.2,1.7,2.2,24.2,24.7,42.2,42.7,60.4): g.rod(dk,(x,2.7,.12),(x,2.7,.95),.06,8); g.rod(tr,(x,2.7,.74),(x,2.7,.83),.064,8)
    for x in(12.6,39.6): smietnik(g,x,4.6,.6)
    g.out(); sun((-.72,.4,-.62),5.6); return s
def srednia():
    s=start(6,(44,110),.62); R=random.Random(8); g=Geo(); x=-3; dk=toon('ciemny',.05); tr=toon('listwa',.7)
    while x<66:
        w=R.uniform(6,10); h=R.choice([5.5,8,9.5,12,14]); g.m=M.Translation((x,16+R.uniform(0,3),0)); facade(g,R,w,h,MT[R.choice(['mur','mur2','mur3'])],.3,ac=False,det=1,fl=2.9)
        if R.random()<.6: a=w*.5; g.rod(dk,(a,3,h+1.3),(a,3,h+3.3),1.0,14); g.rod(tr,(a,3,h+3.3),(a,3,h+4.1),1.15,14,.05); [g.rod(dk,(a+q,3+z,h),(a+q,3+z,h+1.4),.07,5) for q in(-.7,.7) for z in(-.7,.7)]
        elif R.random()<.7: g.rod(dk,(w*.7,2,h),(w*.7,2,h+4),.06,5); g.rod(dk,(w*.7-.6,2,h+3),(w*.7+.6,2,h+3),.04,5)
        x+=w+R.choice([0,0,2.2,3.5])
    g.m=M(); g.box(toon('beton',.42),-10,14,-.5,90,3,.5); g.out(); sun((-.72,.4,-.62),5); return s
def daleka():
    s=start(6,(50,190),.78); R=random.Random(12); g=Geo(); dk=toon('ciemny',.05)
    for y,hh,st in((90,(16,34),9),(50,(9,24),8)):
        x=-6
        while x<120:
            w=R.uniform(5,9); h=R.uniform(*hh); g.box(toon('dal',.42),x,y,-2,w,9,h+2); m=int(w/1.3)
            if R.random()<.4: g.box(toon('dal',.42),x+w*.2,y+1,h,w*.6,6,R.uniform(2,5))
            for a in range(m):
                for b in range(int(h/1.9)):
                    if R.random()<.5: g.box(MT['okno'] if R.random()<.6 else dk,x+.4+a*1.3,y-.06,.8+b*1.9,.62,.05,1.0)
            if R.random()<.5: g.rod(dk,(x+w/2,y+3,h),(x+w/2,y+3,h+R.uniform(4,9)),.14,5,.04)
            x+=w+R.uniform(0,2)
    g.out(); sun((-.72,.4,-.62),4); return s
def przod():
    s=start(6); g=Geo(); dk=toon('ciemny',.05); m=toon('czern',0); tr=toon('listwa',.7)
    for x in(2.0,13.5): g.rod(m,(x,-6,-2),(x,-6,12),.16,12); g.box(m,x-.9,-6.1,6.1,1.8,.14,.14); [g.rod(m,(x+q,-6,6.2),(x+q,-6,6.45),.06,6) for q in(-.8,-.3,.3,.8)]
    for k in range(4):
        P=[(q*1.0,-6,6.55-.12*k+.0-.75*sin((q*1.0-2.0)/11.5*pi)**2*(1 if 2<=q<=13.5 else .6)) for q in range(-1,21)]; [g.rod(m,a,b,.018,4) for a,b in zip(P,P[1:])]
    siatka(g,6.2,9.6,-5.8,1.0); g.out(); sun((-.72,.4,-.62),3); return s
if __name__=='__main__':
    os.makedirs('w',exist_ok=True); q=sys.argv[1:]
    if 'g' in q:
        glowna(); 
        for i in range(5):
          if not os.path.exists(f'w/g{i}.png'): orto(i*12.8,1536,900,120,150); zap(f'w/g{i}.png')
        json.dump(PLAT,open('w/plat.json','w'))
    if 'm' in q:
        srednia(); 
        for i in range(3): orto(i*1280/62,1280,720,62,150); zap(f'w/m{i}.png')
    if 'd' in q:
        daleka(); 
        for i in range(2): orto(i*1400/30,1400,720,30,150); zap(f'w/d{i}.png')
    if 'p' in q: przod(); orto(0,1920,900,120,150); zap('w/p0.png')
    if 'n' in q:
        s=start(16); s.render.film_transparent=False; sky(.2,.09); orto(0,1600,900,60,150); ksiezyc((16.5,60,1.7),2.7,7)
        W=bpy.context.scene.world.node_tree; zap('w/n0.png')
