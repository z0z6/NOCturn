"""Warstwy paralaksy do gry: rzut równoległy z lekkim nachyleniem, każda warstwa osobno z przezroczystością"""
import sys,os,json; from ujecia import *
PIT=rad(7); U=V((0,sin(PIT),cos(PIT))); F=V((0,cos(PIT),-sin(PIT)))
def orto(x,w,h,ppm,feet):
    """kadr od x, stopy feet px od dołu"""
    s=bpy.context.scene; c=cam((0,0,0),(0,1,0),50); c.data.type='ORTHO'; c.data.ortho_scale=max(w,h)/ppm; c.data.clip_end=400; m=V((x+w/ppm/2,0,0))+U*((h/2-feet)/ppm); c.location=m-F*40; c.rotation_euler=F.to_track_quat('-Z','Y').to_euler(); s.render.resolution_x=w; s.render.resolution_y=h
def start(smp=8,fog=(900,999),c=.6):
    FOG.update(a=fog[0],b=fog[1],c=c); reset(); materialy(); s=setup(100,100,smp); s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'; sky(.6,.3); return s
def zap(n): bez_swiatla(); bpy.context.scene.render.filepath=n; bpy.ops.render.render(write_still=True); print('KL',n,flush=True)
PLAT=[[7.0,8.95,1.36],[18.4,22.0,2.06],[29.2,37.2,2.55],[31.2,35.2,4.7],[44.0,45.1,1.1],[45.15,46.35,1.2],[45.2,46.3,2.3],[52,57.4,2.55]]
def glowna():
    s=start(); R=random.Random(21); g=Geo(); dk=toon('ciemny',.05); tr=toon('listwa',.7); bt=toon('beton',.42)
    g.box(wet(),-20,-14,-.3,104,16.9,.3); g.box(bt,-20,2.9,-.3,104,4.7,.42); g.box(tr,-20,2.8,-.02,104,.16,.15)
    for k in range(70): g.box(dk,-20+k*1.5,2.96,.121,.03,4.6,.004)
    P=[(-14,15.5,14,'mur3','x'),(3.2,8.2,13,'mur2','shop'),(13.6,8.6,5.6,'mur','shop'),(28.4,9.6,16,'mur3',''),(40.6,8.8,13.5,'mur2','esc'),(58.4,12,15,'mur','shop')]
    for x,w,h,mu,o in P:
        g.m=M.Translation((x,5.6,.12)); facade(g,R,w,h,MT[mu],.42,esc=o=='esc',shop=o in('x','shop')); g.m=M()
    zbiornik(g,17.8,8,5.6,7,9.4,1.1)
    siatka(g,22.4,28.3,6.8); siatka(g,11.5,13.5,6.8); siatka(g,38.1,40.5,6.8); siatka(g,49.5,58.3,6.8)
    tablica(g,23.0,6.2,3.3,4.7,3.1,'ZARZĄD CZUWA',.52,True); tablica(g,50.6,6.2,3.5,5.2,2.5,'OBIEKT ZERO',.7)
    for x,t,z in((3.0,'APTEKA',2.9),(40.4,'HOTEL',3.3)):
        h=len(t)*.66+.3; g.box(dk,x-.4,4.4,z,.8,.25,h); [g.box(tr,x+q,4.37,z-.03,.05,.3,h+.06) for q in(-.43,.38)]; [text(c,MT['okno'],(x,4.36,z+h-.48-i*.66),.7) for i,c in enumerate(t)]
    g.box(dk,14.6,4.9,3.75,5.2,.3,.85); text('SKLEP CAŁODOBOWY',MT['okno'],(17.2,4.87,4.17),.42)
    for x,f in((11.4,1),(26,1),(39.2,1),(49.8,1),(62,-1)): lampa(g,x,2.4,f,5.4)
    smietnik(g,7,.5); furgon(g,18,.4); rusztowanie(g,29.2,.3,8,2.55,4.7); skrzynia(g,44,.4,0,1.1); skrzynia(g,45.15,.35,0,1.2); skrzynia(g,45.2,.4,1.2,1.1); kontener(g,52,.4,5.4,2.55)
    for x in(1.2,1.7,2.2,24.2,24.7,42.2,42.7,60.4): slupek(g,x,2.7,.95)
    for x in(12.6,39.6): smietnik(g,x,4.6,.6)
    g.out(); sun((-.72,.4,-.62),5.6); return s
def srednia():
    s=start(6,(44,110),.62); R=random.Random(8); g=Geo(); x=-3; dk=toon('ciemny',.05); tr=toon('listwa',.7)
    while x<66:
        w=R.uniform(6,10); h=R.choice([5.5,8,9.5,12,14]); g.m=M.Translation((x,16+R.uniform(0,3),0)); facade(g,R,w,h,MT[R.choice(['mur','mur2','mur3'])],.3,ac=False,det=1,fl=2.9)
        if R.random()<.45: zbiornik(g,w*.5,3,h,h+1.2,h+3.2,1.0)
        elif R.random()<.6: g.m=M.Translation((x+w*.25,19,h)); wieza(g,R,0,0,w*.5,4,R.uniform(3,7),toon('panel',.24),.8)
        x+=w+R.choice([0,0,2.2,3.5])
    g.m=M(); g.box(toon('beton',.42),-10,14,-.5,90,3,.5); g.out(); sun((-.72,.4,-.62),5); return s
def daleka():
    s=start(6,(50,190),.78); R=random.Random(12); g=Geo(); dk=toon('ciemny',.05); m=toon('dal',.42); tr=toon('listwa',.7)
    for y,hh in((90,(20,44)),(50,(9,27))):
        x=-6
        while x<120: w=R.uniform(4.5,9.5); wieza(g,R,x,y,w,7,R.uniform(*hh),m,1.5 if y>60 else 1.15); x+=w+R.uniform(0,2.6)
        z=17 if y>60 else 10.5   # napowietrzne estakady między wieżami
        g.box(m,-10,y+3,z,140,1.6,.7); g.box(MT['okno'],-10,y+2.95,z+.3,140,.05,.12)
    g.out(); sun((-.72,.4,-.62),4); return s
def przod():
    s=start(6); g=Geo(); dk=toon('ciemny',.05); m=toon('czern',0); tr=toon('listwa',.7)
    for x in(2.0,):   # maszt nadawczy: smukłe ostrze z pierścieniami
        bryla(g,m,[(x-.2,-2),(x+.2,-2),(x+.07,12),(x-.07,12)],-6.1,-5.9); [bryla(g,m,[(x-.72,z),(x+.72,z),(x+.5,z+.16),(x-.5,z+.16)],-6.1,-5.9) for z in(1.2,5.9)]; [pierscien(g,m,(x,-6,z),r,.05,30,'y') for z,r in((6.9,.62),(6.9,.4))]; bryla(g,m,osm(x-.34,2.6,.68,1.1,.14),-6.2,-5.9)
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
