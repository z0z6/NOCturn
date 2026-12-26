"""Piąty i szósty poziom w tym samym świecie: stacja metra (pod nabrzeżem) i most nad rzeką"""
from swiat2 import *; import swiat2 as S2
NM,HM=37,6.586; BM=NM*TR                      # schody metra: stopnie, głębokość stacji, długość biegu
X5,Y5=X4+BM,Y4+74.8; X6,Y6=X5+74.8,Y5-BM
T5=M.Translation((X5,Y5,-HM)); T6=M.Translation((X6,Y6,0))@M.Rotation(-pi/2,4,'Z')
LAMPY5=[8.65,21.45,34.25,47.05,59.85]; LAMPY6=[9.4,21.6,33.8,46.6,60.2]; WY5,WY6=1.0,.85
def kafelki(n='kafelki',j=1.):
    """białe płytki z ciemną fugą; j: jasność"""
    if n in MT: return MT[n]
    m,t,o=S2_nt(n); N=t.nodes.new; L=t.links.new; g=N('ShaderNodeNewGeometry'); mp=N('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],mp.inputs[0]); ad=N('ShaderNodeMath'); L(mp.outputs[0],ad.inputs[0]); L(mp.outputs[1],ad.inputs[1]); cb=N('ShaderNodeCombineXYZ'); L(ad.outputs[0],cb.inputs[0]); L(mp.outputs[2],cb.inputs[1])
    b=N('ShaderNodeTexBrick'); L(cb.outputs[0],b.inputs['Vector']); b.inputs['Color1'].default_value=(.62*j,)*3+(1,); b.inputs['Color2'].default_value=(.5*j,)*3+(1,); b.inputs['Mortar'].default_value=(.16*j,)*3+(1,); b.inputs['Scale'].default_value=1.55; b.inputs['Mortar Size'].default_value=.011
    s=N('ShaderNodeBsdfToon'); s.inputs['Size'].default_value=.92; s.inputs['Smooth'].default_value=.06; L(b.outputs['Color'],s.inputs['Color']); fog3(t,s.outputs[0],o); MT[n]=m; return m
def posadzka():
    """wypolerowana posadzka w szachownicę, odbija światła"""
    if 'posadzka' in MT: return MT['posadzka']
    m,t,o=S2_nt('posadzka'); N=t.nodes.new; L=t.links.new; g=N('ShaderNodeNewGeometry'); c=N('ShaderNodeTexChecker'); c.inputs['Color1'].default_value=(.165,.165,.165,1); c.inputs['Color2'].default_value=(.13,.13,.13,1); c.inputs['Scale'].default_value=.8; ad=N('ShaderNodeVectorMath'); ad.operation='ADD'; ad.inputs[1].default_value=(.03,.03,.31); L(g.outputs['Position'],ad.inputs[0]); L(ad.outputs[0],c.inputs['Vector'])
    s=N('ShaderNodeBsdfToon'); s.inputs['Size'].default_value=.95; s.inputs['Smooth'].default_value=.05; L(c.outputs['Color'],s.inputs['Color']); gl_=N('ShaderNodeBsdfGlossy'); gl_.inputs['Roughness'].default_value=.06; x=N('ShaderNodeMixShader'); x.inputs[0].default_value=.34; L(s.outputs[0],x.inputs[1]); L(gl_.outputs[0],x.inputs[2]); fog3(t,x.outputs[0],o); MT['posadzka']=m; return m
from kit import _nt as S2_nt,_fog as fog3
def schody3(g,T,a0,a1,b0,kier,z0,gora,ls=1):
    """długi bieg schodów metra między ścianami z płytek; kier: w którą stronę biegnie, gora: czy wznosi się"""
    g.m=T; be=toon('stopien',.15); tr=toon('listwa',.7); dk=toon('ciemny',.05); k_=kafelki(); R_=HM/NM; s=1 if gora else -1; zd=z0 if gora else z0-HM
    for i in range(NM):
        b=b0+i*TR if kier>0 else b0-(i+1)*TR; z=z0+(i+1)*R_ if gora else z0-(i+1)*R_; h=z-zd
        if h>.01: g.box(be,a0,b,z-min(h,1.2),a1-a0,TR,min(h,1.2))
        przod=(kier>0)==gora; e=b-.02 if przod else b+TR-.05; g.box(tr,a0+.05,e,z-.05,a1-a0-.1,.07,.056)
    p=lambda i:(b0+i*TR*kier,z0+s*i*R_)
    for a in(a0+.12,a1-.12):
        for h in(.6,1.0): g.rod(dk,(a,p(0)[0],p(0)[1]+h),(a,p(NM)[0],p(NM)[1]+h),.035,6)
        for i in range(0,NM+1,4): b,z=p(i); g.rod(dk,(a,b,z),(a,b,z+1.05),.025,5)
    y0,y1=sorted((p(0)[0],p(NM)[0]))
    for a,w in((a0-.3,.3),(a1,.3)): g.box(k_,a,y0,zd-.3,w,y1-y0,HM+.3); g.box(tr,a-.04,y0,zd+HM,w+.08,y1-y0,.1)
    for i in range(4,NM,8):   # świetlówki na ścianach
        b,z=p(i)
        for a in(a0+.015,a1-.055): g.box(MT['okno'],a,b-.5,z+2.1,.04,1.0,.14)
def balustrada(g,T,a0,a1,b0,b1):
    """mur i poręcz wokół zejścia; od strony ulicy otwarte"""
    g.m=T; dk=toon('ciemny',.05); tr=toon('listwa',.7); y0,y1=sorted((b0,b1)); far=b1
    for a in(a0-.3,a1): g.box(MT['mur2'],a,y0,0,.3,y1-y0,.85); g.box(tr,a-.05,y0,.85,.4,y1-y0,.09); g.rod(dk,(a+.15,y0,1.12),(a+.15,y1,1.12),.03,6); [g.rod(dk,(a+.15,y0+q*(y1-y0)/9,.9),(a+.15,y0+q*(y1-y0)/9,1.12),.022,5) for q in range(10)]
def znak(g,T,a,b,t='METRO',h=3.3,sz=.62):
    g.m=T; dk=toon('ciemny',.05); tr=toon('listwa',.7); w=len(t)*sz*.72+.35; g.rod(dk,(a,b,0),(a,b,h+.9),.07,8); g.box(dk,a+.1,b-.09,h,w,.18,.86); [g.box(tr,a+.06,b-.12,h+q,w+.08,.24,.05) for q in(-.03,.84)]; text(t,MT['okno'],(a+.1+w/2,b-.1,h+.42),sz)
def zejscie():
    """wejście do metra na nabrzeżu"""
    przed=set(D.objects); g=Geo(); schody3(g,T4,72.0,77.6,-3.6,-1,0,False); balustrada(g,T4,72.0,77.6,-3.6,-17.3); znak(g,T4,68.9,-3.9); g.out(); napisy(przed,T4)
def plakat(g,x,y,z,w,h,t,sz,ciem=True):
    dk=toon('ciemny',.05); tr=toon('listwa',.7); g.box(tr,x-.07,y-.05,z-.07,w+.14,.1,h+.14); g.box(dk if ciem else MT['okno'],x,y-.08,z,w,.05,h); text(t,MT['okno'] if ciem else dk,(x+w/2,y-.1,z+h/2),sz,ex=.01)
def sciana_metra(ds=0,x0=-6,x1=70):
    """ściana za torami; w grze osobna warstwa, w ujęciach stoi na swoim miejscu"""
    przed=set(D.objects); T=T5@M.Translation((ds,0,0)); g=Geo(); g.m=T; dk=toon('ciemny',.05); tr=toon('listwa',.7); k_=kafelki('kafelki2',.42); V0=9.2; be=toon('beton',.42)
    g.box(k_,x0,V0,-1.2,x1-x0,.4,5.6); g.box(toon('pasm',.09),x0,V0-.03,.55,x1-x0,.06,.34); g.box(toon('pasm',.09),x0,V0-.03,3.55,x1-x0,.06,.16); g.box(tr,x0,V0-.14,4.32,x1-x0,.3,.16); g.box(dk,x0,V0-.05,-1.2,x1-x0,.08,.7)
    n=10; P=[(V0-3.6*(1-cos(pi/2*i/n)),4.4+1.7*sin(pi/2*i/n)) for i in range(n+1)]   # sklepienie z żebrami
    g.add(toon('sklep',.3),[(x,b,z) for x in(x0,x1) for b,z in P],[(i,i+1,n+2+i,n+1+i) for i in range(n)])
    x=x0+.4
    while x<x1:
        for (b,z),(c,w) in zip(P,P[1:]): g.add(tr,[(x+q,b-.09,z-.09) for q in(0,.34)]+[(x+q,c-.09,w-.09) for q in(.34,0)],[(0,1,2,3)])
        g.box(tr,x,V0-.12,-.4,.34,.14,4.75); g.box(dk,x-.04,V0-.15,3.98,.42,.18,.4); x+=6.4
    A=[('KAWA',.95,2.9),('STACJA CISZA',.5,4.4),('RADIO',.85,2.9),('ZARZĄD SŁUCHA',.46,4.4),('MOST',.95,2.9),('STACJA CISZA',.5,4.4),('TEATR',.85,2.9),('NIE ŚNIJ',.7,2.9),('STACJA CISZA',.5,4.4),('KAWA',.95,2.9),('OBIEKT ZERO',.5,4.4),('STACJA CISZA',.5,4.4)]; x=x0+2.6
    for i,(t,sz,w) in enumerate(A):
        if x+w>x1: break
        st='STACJA' in t; plakat(g,x+(5.4-w)/2,V0-.02,1.45 if st else 1.12,w,.95 if st else 2.1,t,sz,ciem=st or i%2==0); x+=6.4
    [o_cichy(o) for o in g.out() if o.name.split('.')[0]=='sklep']; napisy(przed,T)
def lampa_w(g,u,b=1.6):
    dk=toon('ciemny',.05); g.rod(dk,(u,b,5.72),(u,b,6.6),.022,5); g.rod(dk,(u,b,5.35),(u,b,5.72),.42,18,.08); g.rod(MT['okno'],(u,b,5.32),(u,b,5.36),.36,18)
def kiosk(g,x,w=3.6,h=2.4,t='PRASA'):
    dk=toon('ciemny',.05); tr=toon('listwa',.7); g.box(toon('blacha',.5),x+.08,.45,0,w-.16,1.7,h-.12); g.box(tr,x,.3,h-.14,w,2.0,.14); g.box(MT['okno'],x+.3,.41,.95,w*.55,.05,.85); [g.box(dk,x+.3+q*w*.55/4,.39,.95,.04,.04,.85) for q in range(5)]; g.box(tr,x+.22,.25,.86,w*.55+.16,.25,.07); g.box(dk,x+w*.7,.42,0,.85,.05,1.95); g.box(MT['okno2'],x+w*.7+.12,.4,1.1,.6,.04,.65); g.box(dk,x+.2,.32,h-.56,w-.4,.1,.36); text(t,MT['okno'],(x+w/2,.3,h-.38),.3)
    R=random.Random(2)
    for q in range(6): a=x+.32+q*.3; g.box(tr if q%2 else dk,a,.36,.3,.24,.05,.42)
def automat(g,x,h=2.0,j=0):
    dk=toon('ciemny',.05); tr=toon('listwa',.7); g.box(dk,x,.5,0,1.04,.8,h); g.box(MT['okno'],x+.09,.47,.62,.62,.05,h-.8); [g.box(dk,x+.09,.45,.62+q*.3,.62,.04,.05) for q in range(5)]; [g.rod(toon('metal',.32) if (q+r_)%2 else dk,(x+.18+q*.15,.44,.69+r_*.3),(x+.18+q*.15,.44,.86+r_*.3),.045,8) for q in range(4) for r_ in range(4)]; g.box(MT['okno2'],x+.79,.47,1.2,.17,.04,.3); g.box(tr,x+.14,.46,.22,.6,.05,.2); g.box(tr,x-.02,.46,h-.06,1.08,.86,.07)
def lawka(g,x,w=2.2):
    dk=toon('ciemny',.05); a=toon('drewno',.45); [g.box(a,x,2.0+q*.13,.45,w,.1,.05) for q in range(4)]; [g.box(a,x,2.55,.62+q*.16,w,.04,.1) for q in range(3)]; [(g.box(dk,x+q,2.0,0,.07,.55,.45),g.box(dk,x+q,2.52,.4,.07,.06,.65)) for q in(.15,w-.22)]
def walizki(g,x,w=2.4,h=1.2):
    """wózek bagażowy"""
    dk=toon('ciemny',.05); tr=toon('listwa',.7); R=random.Random(4); g.box(dk,x,.5,.22,w,1.2,.1); [g.rod(tr,(x+q,.48,.13),(x+q,.42,.13),.13,12) for q in(.35,w-.35)]; a=x+.05
    while a<x+w-.3:
        b=min(R.uniform(.5,.8),x+w-.05-a); m=R.choice([toon('drewno',.45),toon('metal',.32),dk]); g.box(m,a,.55,.32,b-.04,1.0,h-.32); [g.box(tr,a+q,.53,.34,.05,.04,h-.36) for q in(.1,b-.2)]; g.box(tr,a+b*.3,.5,h*.62,b*.3,.05,.05); a+=b
    g.rod(dk,(x+w,.9,.3),(x+w+.35,.9,1.2),.025,5)
def metro():
    przed=set(D.objects); g=Geo(); g.m=T5; dk=toon('ciemny',.05); tr=toon('listwa',.7); po=posadzka(); k_=kafelki(); be=toon('beton',.42); E=3.1
    for a,b,c,d in((3.6,-22,90,E),(-12,2.8,3.6,E)): g.box(po,a,b,-.3,c-a,d-b,.3)
    g.box(tr,-12,E-.42,.0,102,.42,.012); g.box(tr,-12,E-.04,-.2,102,.1,.2); [g.box(dk,-12+k*.42,E-.36,.013,.2,.28,.004) for k in range(242)]
    g.box(be,-12,E,-1.25,102,.25,1.2); g.box(dk,-12,E+.2,-1.3,102,6.2,.1); [g.box(tr,-12,v,-1.18,102,.09,.14) for v in(4.3,5.75)]; [g.box(toon('stopien',.15),-12+k*.8,3.95,-1.2,.25,2.2,.05) for k in range(127)]
    # kolumny z kapitelami i dźwigar pod sklepieniem
    for k in range(-1,13):
        u=5.0+6.4*k
        if -4<u<3.4: continue
        g.box(k_,u-.32,2.0,0,.64,.64,4.2); g.box(dk,u-.36,1.96,0,.72,.72,.42); g.box(toon('pasm',.09),u-.34,1.98,1.5,.68,.68,.12); g.box(tr,u-.5,1.82,4.2,1.0,1.0,.16); [g.rod(tr,(u,2.32,4.3),(u+s*1.5,2.32,5.32),.085,6) for s in(1,-1)]; g.box(MT['okno'],u-.1,1.95,2.5,.2,.03,.62)
    for v in(2.1,2.45): g.box(dk,3.6,v,5.3,88,.12,.42)
    g.box(tr,3.6,2.05,5.24,88,.56,.07); g.box(MT['okno'],3.6,1.99,5.42,88,.03,.05); [g.box(tr,3.6+k*1.6,2.02,5.3,.06,.06,.42) for k in range(55)]
    # ściana ze schodami po lewej i ściana końcowa
   
    g.box(k_,3.3,2.8,-.1,.3,.3,6.6); g.box(k_,-12,-3.1,-.1,15.3,.3,6.6); g.box(toon('pasm',.09),-12,-3.13,.55,15.3,.04,.34); g.box(toon('pasm',.09),-12,-3.13,3.55,15.3,.04,.16)
    # wyposażenie peronu; platformy przy linii biegu
    lawka(g,8.0); lawka(g,28.6,2.6); lawka(g,43.0); lawka(g,61.6,2.6); skrzynia(g,15.5,.45,0,1.1); kiosk(g,17.0); automat(g,25.2); automat(g,26.3); rusztowanie(g,33.2,.3,8,2.55,4.2); walizki(g,46.0); kiosk(g,49.8,3.0,2.25,'BILETY'); walizki(g,56.4,2.6)
    for u in(12.6,31.2,45.0,54.6,64.4): g.rod(toon('metal',.32),(u,2.0,0),(u,2.0,.8),.2,14); g.rod(tr,(u,2.0,.74),(u,2.0,.82),.23,14)
    for u,t in((21.4,'MOST'),(53.2,'WYJŚCIE')):   # tablice wiszące pod dźwigarem
        w=len(t)*.44+1.0; g.box(dk,u,1.5,4.05,w,.14,.62); g.box(tr,u-.04,1.48,4.02,w+.08,.2,.04); g.box(tr,u-.04,1.48,4.65,w+.08,.2,.04); [g.rod(dk,(u+q,1.57,4.65),(u+q,1.57,5.3),.02,5) for q in(.3,w-.3)]; text(t,MT['okno'],(u+w/2-.3,1.47,4.36),.46); a=u+w-.62; g.add(MT['okno'],[(a,1.46,4.26),(a+.28,1.46,4.26),(a+.28,1.46,4.16),(a+.5,1.46,4.36),(a+.28,1.46,4.56),(a+.28,1.46,4.46),(a,1.46,4.46)],[(0,1,2,3,4,5,6)])
    c=V((57.4,2.0,3.35)); g.rod(dk,c,c+V((0,.12,0)),.5,28); g.rod(MT['okno'],c-V((0,.02,0)),c,.43,28); g.rod(dk,c+V((0,-.03,-.02)),c+V((.16,-.03,.24)),.022,5); g.rod(dk,c+V((0,-.03,-.02)),c+V((-.26,-.03,.16)),.018,5); g.rod(dk,c+V((0,.06,.5)),c+V((0,.06,1.95)),.025,5)
    for u in LAMPY5: lampa_w(g,u+1.35)
    g.out(); napisy(przed,T5)
def o_cichy(o): o.visible_shadow=False
def wagon(g,x,przod=0):
    a=toon('blachaj',.62); dk=toon('ciemny',.05); tr=toon('listwa',.7); v=3.55; w=12.5; z=-.95
    g.box(a,x+.15,v,z+.35,w,2.6,3.0); g.box(dk,x+.15,v-.01,z+.35,w,.03,.5); g.box(toon('pasm',.09),x+.15,v-.02,z+1.05,w,.04,.14); g.box(tr,x+.1,v-.03,z+3.28,w+.1,2.66,.12); g.box(dk,x-.2,v+.5,z+.6,.6,1.6,2.5); [g.box(dk,x+q,v+.1,z,2.2,1.8,.4) for q in(1.2,9.4)]
    for q in(1.0,4.2,7.4,10.6): g.box(tr,x+q,v-.035,z+.62,1.24,.04,2.35); g.box(dk,x+q+.6,v-.05,z+.62,.05,.03,2.35); [g.box(MT['okno'],x+q+.1+t,v-.05,z+1.6,.44,.03,1.05) for t in(0,.6)]
    for q in(2.45,5.65,8.85): g.box(dk,x+q-.06,v-.03,z+1.54,1.52,.03,1.12); g.box(MT['okno'],x+q,v-.045,z+1.6,1.4,.03,1.0)
    if przod: bryla(g,a,[(x+w+.15,z+.35),(x+w+1.15,z+.45),(x+w+.95,z+2.0),(x+w+.3,z+3.35),(x+w+.15,z+3.35)],v,v+2.6); bryla(g,dk,[(x+w+.2,z+1.7),(x+w+.94,z+1.75),(x+w+.5,z+2.95),(x+w+.2,z+2.95)],v-.02,v+2.62); g.box(MT['okno'],x+w+.75,v-.03,z+.8,.38,.1,.2)
def auto(g,x,y=.45,ton=.32):
    a=toon(f'lak{ton}',ton); dk=toon('ciemny',.05); tr=toon('listwa',.7); gl_=MT['szyba']
    bryla(g,a,[(x,.4),(x+4.3,.4),(x+4.32,.78),(x+4.1,.92),(x+3.2,1.0),(x+2.62,1.42),(x+1.2,1.44),(x+.62,1.02),(x+.04,.96)],y,y+1.65)
    bryla(g,gl_,[(x+.86,1.03),(x+1.72,1.03),(x+1.72,1.36),(x+1.24,1.36)],y-.015,y+.02); bryla(g,gl_,[(x+1.8,1.03),(x+3.02,1.03),(x+2.58,1.36),(x+1.8,1.36)],y-.015,y+.02); g.box(dk,x,y-.02,.32,4.32,1.7,.14); g.box(tr,x+.1,y-.02,.72,4.1,.03,.035); g.box(dk,x+1.74,y-.012,.45,.02,.03,.6)
    for q in(.85,3.45): g.rod(dk,(x+q,y-.05,.33),(x+q,y+.25,.33),.33,22); g.rod(tr,(x+q,y-.07,.33),(x+q,y-.04,.33),.18,14)
    g.box(MT['okno'],x+4.22,y-.02,.66,.12,.2,.13); g.box(MT['czerw'],x-.02,y-.02,.7,.06,.16,.14)
def tramwaj(g,x,w=11,h=2.95):
    a=toon('blachaj',.62); dk=toon('ciemny',.05); tr=toon('listwa',.7); y=.5; g.box(a,x,y,.35,w,2.2,h-.5); g.box(tr,x-.08,y-.08,h-.17,w+.16,2.36,.17); g.box(dk,x,y-.02,.3,w,2.24,.42); g.box(toon('pasm',.09),x,y-.025,1.18,w,.04,.12)
    n=int(w/1.38); s=w/n
    for k in range(n):
        if k in(1,n-2): g.box(tr,x+k*s+.1,y-.04,.5,s-.2,.05,2.05); [g.box(MT['okno2'],x+k*s+.2+t*(s-.36)/2,y-.05,1.35,(s-.36)/2-.08,.04,1.05) for t in(0,1)]; g.box(dk,x+k*s+s/2-.02,y-.055,.5,.04,.04,2.05)
        else: g.box(dk,x+k*s+.08,y-.03,1.36,s-.16,.04,1.12); g.box(MT['okno'] if k%3 else MT['szyba'],x+k*s+.14,y-.045,1.42,s-.28,.04,1.0)
    [g.box(dk,x+q,y+.1,.02,1.9,1.9,.35) for q in(1.4,w-3.3)]; [g.rod(tr,(x+q+t,y-.03,.24),(x+q+t,y+.05,.24),.22,14) for q in(1.4,w-3.3) for t in(.4,1.5)]
    c=x+w*.6; [g.rod(dk,p,q,.03,5) for p,q in(((c,y+1.1,h),(c-.7,y+1.1,h+.8)),((c-.7,y+1.1,h+.8),(c+.1,y+1.1,h+1.6)),((c-.25,y+.4,h+1.6),(c-.25,y+1.8,h+1.6)))]
def most(schody=True):
    przed=set(D.objects); g=Geo(); g.m=T6; st=toon('stalt',.09); dk=toon('ciemny',.05); tr=toon('listwa',.7); be=toon('beton',.42); sj=toon('stalj',.3)
    for a,b,c,d in((3.6,-12.5,96,2.1),(-20,-9,3.6,-3.1),(-20,3.1,3.6,7.4)): g.box(wet(),a,b,-.3,c-a,d-b,.3)
    g.box(be,3.6,2.1,-.3,92.4,5.3,.42); g.box(tr,3.6,2.02,-.02,92.4,.12,.15); [g.box(dk,3.7+k*1.5,2.2,.121,.03,5.1,.004) for k in range(61)]; g.box(toon('pasy',.62),3.6,-3.9,0,92,.14,.004); [g.box(toon('pasy',.62),5+k*4.2,-6.4,0,2.2,.16,.004) for k in range(22)]; [g.box(tr,3.6,v,.002,92,.07,.012) for v in(.72,2.0)]
    g.box(st,-20,7.3,-1.6,116,.35,1.9); g.box(tr,-20,7.26,.2,116,.44,.08); g.box(st,-20,-12.8,-1.6,116,.35,1.9)
    # balustrada z kratownicą
    for v in((7.35,)):
        for z in(.35,1.25): g.box(st,-20,v,z,116,.09,.09)
        for k in range(73): a=-20+k*1.6; g.box(st,a,v-.02,.2,.1,.13,1.2); [g.rod(st,(a+p*1.6,v+.04,.4),(a+q*1.6,v+.04,1.27),.022,4) for p,q in((0,1),(1,0))]
    # pylony i liny nośne; bliższa strona tylko w ujęciu, żeby nie zasłaniała gry
    PY=(26.5,64.5); zc=lambda u:(lambda c,L:2.35+15.0*((u-c)/L)**2)(45.5,19.0) if PY[0]<=u<=PY[1] else 17.35-(abs(u-(PY[0] if u<PY[0] else PY[1]))*.62)
    for v in((6.35,)):
        for p in PY:
            for q in(-1.05,.55):
                g.box(sj,p+q,v-.3,-.3,.5,.62,19); g.box(st,p+q-.06,v-.36,-.3,.62,.74,.9); [g.box(tr,p+q+t,v-.325,.9+k*.45,.05,.03,.05) for t in(.05,.4) for k in range(40)]
            for k in range(8): z=.9+k*2.2; g.box(sj,p-.6,v-.2,z,1.2,.4,.22); [g.rod(st,(p-.6+a*1.2,v,z+.2),(p-.6+b*1.2,v,z+2.2),.05,5) for a,b in((0,1),(1,0))]
        U=[-12+k*.8 for k in range(131)]; [g.rod(dk,(a,v+.3,zc(a)),(b,v+.3,zc(b)),.105,8) for a,b in zip(U,U[1:])]
        for k in range(62):
            a=-4+k*1.6
            if zc(a)>1.6 and all(abs(a-p)>1.2 for p in PY): g.rod(dk,(a,v+.3,.3),(a,v+.3,zc(a)),.02,4); g.box(dk,a-.06,v+.22,zc(a)-.12,.12,.16,.2)
    # to, co zostało po ewakuacji: auta, tramwaj, barykada
    auto(g,22.8); skrzynia(g,28.2,.4,0,1.1); skrzynia(g,31.6,.45,0,1.1); tramwaj(g,33.0); furgon(g,48.2,.4); kontener(g,54.0,.4,5.4,2.55,'M-6')
    for u in(12.4,13.1,46.0,46.7,61.4): g.rod(toon('pasy',.62),(u,1.0,0),(u,1.0,.72),.17,14,.05); g.box(dk,u-.22,.78,0,.44,.44,.05); g.rod(dk,(u,1.0,.34),(u,1.0,.46),.125,14,.1)
    tablica(g,14.6,6.9,2.9,4.6,1.7,'MOST',1.15); tablica(g,66.4,6.9,2.9,6.4,1.7,'ZARZĄD',1.1); znak(g,T6,5.0,4.4)
    for u in LAMPY6: lampa(g,u,2.4,1,5.4)
    g.out(); napisy(przed,T6)
    if schody: schody_most()
def schody_most():
    g=Geo(); dk=toon('ciemny',.05); schody3(g,T5,72.0,77.6,-3.6,-1,0,True); g.m=T6; tr=toon('listwa',.7)
    for v in(-3.1,2.8): g.box(MT['mur2'],3.6-BM,v,0,BM,.3,.85); g.box(tr,3.6-BM,v-.05,.85,BM,.4,.09); g.rod(dk,(3.6-BM,v+.15,1.12),(3.6,v+.15,1.12),.03,6)
    g.out()
def most_dalej():
    """bliższa strona mostu, dalsze przęsła, woda i miasto na wprost: tylko do ujęcia"""
    g=Geo(); g.m=T6; st=toon('stalt',.09); dk=toon('ciemny',.05); sj=toon('stalj',.3); tr=toon('listwa',.7); PY=[26.5+38*k for k in range(7)]; L=290
    def zc(u): k=min(range(6),key=lambda i:abs(u-(PY[i]+19))); return 2.35+15*((u-PY[k]-19)/19)**2 if u>PY[0] else 17.35-(PY[0]-u)*.62
    for v,a0 in((-11.4,-8),(6.35,83.5)):
        for p in PY:
            if p<a0: continue
            for q in(-1.05,.55): g.box(sj,p+q,v-.3,-.3,.5,.62,19)
            for k in range(8): z=.9+k*2.2; g.box(sj,p-.6,v-.2,z,1.2,.4,.22); [g.rod(st,(p-.6+a*1.2,v,z+.2),(p-.6+b*1.2,v,z+2.2),.05,5) for a,b in((0,1),(1,0))]
        n=int((L-a0)/.8); U=[a0+k*.8 for k in range(n)]; [g.rod(dk,(a,v+.3,zc(a)),(b,v+.3,zc(b)),.105,6) for a,b in zip(U,U[1:]) if b<PY[-1]]
        for k in range(int((min(L,PY[-1])-a0)/1.6)):
            a=a0+k*1.6
            if zc(a)>1.6: g.rod(dk,(a,v+.3,.3),(a,v+.3,zc(a)),.02,4)
    for p in PY: g.box(sj,p-1.0,-11.6,14.2,2.0,18.4,1.2); g.box(sj,p-1.0,-11.6,17.6,2.0,18.4,1.0)
    for v,a0 in((-12.4,-20),(7.35,96)):
        [g.box(st,a0,v,z,L-a0,.09,.09) for z in(.35,1.25)]; [g.box(st,a0+k*1.6,v-.02,.2,.1,.13,1.2) for k in range(int((L-a0)/1.6))]; [g.rod(st,(a0+k*1.6+p*1.6,v+.04,.4),(a0+k*1.6+q*1.6,v+.04,1.27),.022,3) for k in range(int((min(L,140)-a0)/1.6)) for p,q in((0,1),(1,0))]
    g.box(wet(),96,-12.5,-.3,L-96,14.6,.3); g.box(toon('beton',.42),96,2.1,-.3,L-96,5.3,.42); [g.box(toon('pasy',.62),96+k*4.2,-6.4,0,2.2,.16,.004) for k in range(45)]; g.box(toon('pasy',.62),96,-3.9,0,L-96,.14,.004)
    for u in(73,86,99,112,125,138,151,164): lampa(g,u,2.4,1,5.4)
    for u in range(6,170,13): lampa(g,u,-10.2,1,5.4)
    w=woda(); g.box(w,-60,7.8,-3.5,360,22.2,.1); g.box(w,-60,-160,-3.5,360,147,.1); g.box(w,60,30,-3.5,300,130,.1)
    R=random.Random(5)
    for k in range(900): a=R.uniform(-20,260); b=R.choice([R.uniform(-90,-14),R.uniform(9,30)]); g.box(MT['okno'] if R.random()<.5 else toon('blik',.5),a,b,-3.39,R.uniform(.3,1.6),.07,.004)
    for y in(300,318,340):   # miasto na końcu mostu
        x=-130
        while x<150:
            b=R.uniform(6,12); h=R.uniform(9,26)+(y-300)*.45; g.box(toon(f'dal{y}',.17+.05*(y-300)/20),y,x,-4,10,b,h); g.box(toon('dalj',.42),y-.2,x-.1,h-4.3,.4,b+.2,.4)
            for a in range(int(b/1.6)):
                for z in range(int((h-3)/2.6)):
                    if R.random()<.5: g.box(MT['okno'] if R.random()<.55 else dk,y-.1,x+.5+a*1.6,z*2.6-2.2,.08,.8,1.3)
            x+=b+R.choice([0,0,1.5])
    return g.out()
def rzeka(x0=-8,x1=60,ziarno=31):
    """miasto za rzeką, pomniejszone i podniesione tak, żeby w rzucie gry widać było wodę i dachy; w ujęciu stoi w tym samym miejscu"""
    R=random.Random(ziarno); g=Geo(); g.m=T6; zw=-3.4; tr=toon('listwa',.7); dk=toon('ciemny',.05); w=woda(); tl=toon('dalj',.42); td=toon('dalc',.13)
    g.box(w,x0,30,zw-.1,x1-x0,14,.1); g.box(toon('beton',.42),x0,44,zw-.4,x1-x0,1,.62); g.box(tr,x0,43.95,zw+.2,x1-x0,.1,.05)
    for k in range(int((x1-x0)*9)): a=R.uniform(x0,x1); b=43.7-13.5*R.random()**1.6; g.box(MT['okno'] if R.random()<.5 else toon('blik',.5),a,b,zw+.004,R.uniform(.1,.7),.05,.004)
    for w0,hh,to,wys in((51.5,(1.6,3.3),.3,.16),(48.2,(1.0,2.2),.23,.07),(45.2,(.35,1.25),.17,0)):
        x=x0
        while x<x1:
            b=R.uniform(.6,1.7); h=R.uniform(*hh); h*=1.65 if R.random()<wys else 1; b*=.7 if h>3.4 else 1; m=toon(f'dal{to}',to); g.box(m,x,w0,zw+.2,b,1.4,h); g.box(tl,x-.015,w0-.03,zw+.2+h-.04,b+.03,.06,.045); q=R.random()
            if q<.35: g.box(m,x+b*.22,w0+.2,zw+.2+h,b*.56,1,R.uniform(.2,.8))
            elif q<.55: g.rod(dk,(x+b/2,w0+.5,zw+.2+h),(x+b/2,w0+.5,zw+.2+h+R.uniform(.4,1.2)),.014,4)
            elif q<.7: g.rod(dk,(x+b/2,w0+.5,zw+.27+h),(x+b/2,w0+.5,zw+.5+h),.13,10); g.rod(tr,(x+b/2,w0+.5,zw+.5+h),(x+b/2,w0+.5,zw+.6+h),.16,10,.02)
            for a in range(int(b/.17)):
                for z in range(int((h-.12)/.2)):
                    if R.random()<.48: g.box(MT['okno2'] if R.random()<.55 else td,x+.05+a*.17,w0-.015,zw+.3+z*.2,.085,.02,.12)
            x+=b+R.choice([0,0,.1,.35])
    # drugi most w oddali
    a0=x0+3
    for p in range(int((x1-a0)/13)): c=a0+6.5+p*13; [g.box(dk,c+q-.06,39,zw,.13,.2,3.1) for q in(-3.4,3.4)]; [g.rod(dk,(c-6.5+13*i/24,39,zw+.85+2.2*(1-abs(abs((i-12)/12*6.5)-3.4)/3.4)**2),(c-6.5+13*(i+1)/24,39,zw+.85+2.2*(1-abs(abs((i-11)/12*6.5)-3.4)/3.4)**2),.022,5) for i in range(24)]
    g.box(dk,x0,38.9,zw+.7,x1-x0,.4,.09)
    return g.out()
def peron():
    """kafle peronu: ściana za torami jest osobną warstwą, tu widać tylko jej odbicie w posadzce"""
    metro(); przed=set(D.objects); sciana_metra(0,-6,84)
    for o in set(D.objects)-przed: o.visible_camera=o.visible_shadow=False
if __name__=='__main__':
    q=sys.argv[1:]; os.makedirs('w2',exist_ok=True)
    for k,T,wy,n,f in(('k',T5,WY5,range(6),peron),('q',T5,WY5,range(6),lambda:sciana_metra(0,-6,84)),('w',T5,WY5,range(2),None),('r',T6,WY6,range(5),lambda:most()),('s',T6,WY6,range(4),lambda:rzeka())):
        if not any(a[0]==k for a in q): continue
        FOG.update(a=9e5,b=9.9e5,c=.6); reset(); materialy(); s=setup(100,100,8); sky(.6,.3); s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'
        S=sun((-.72,.4,-.62),5.6); W_=wypelnienie(); R3=T.to_3x3(); S.rotation_euler=(R3@V((-.72,.4,-.62))).to_track_quat('-Z','Y').to_euler(); W_.data.energy=wy; W_.rotation_euler=(R3@V((.1,.85,-.5))).to_track_quat('-Z','Y').to_euler()
        if f: f()
        for i in n:
            if k not in q and f'{k}{i}' not in q: continue
            if k=='w': [D.objects.remove(o) for o in list(D.objects) if o.type=='MESH']; g=Geo(); g.m=T5; wagon(g,i*12.8,i); g.out()
            orto_w(T,i*12.8,1536,900,120,150); zap(f'w2/{k}{i}.png')
