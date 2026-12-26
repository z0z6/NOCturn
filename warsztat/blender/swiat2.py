"""Trzeci i czwarty poziom w tym samym świecie: dachy (za schodami w górę) i nabrzeże (za schodami w dół)"""
from swiat import *; import swiat as SW
H3=4.806; Y3=YO+74.8; X3=66.0; X4=X3-74.8; Y4=Y3+10.0
T3=M.Translation((X3,Y3,H3))@M.Rotation(pi,4,'Z'); T4=M.Translation((X4,Y4,0))@M.Rotation(pi/2,4,'Z')
NST,TR,RI=27,.37,H3/27     # stopnie: liczba, głębokość, wysokość
LAMPY3=[9.0,20.6,34.6,47.6,59.6]; LAMPY4=[8.6,22.4,37.6,48.6,60.4]
def napisy(przed,T):
    R3=T.to_3x3()
    for o in set(D.objects)-przed:
        if o.type=='FONT': o.location=T@V(o.location); o.rotation_euler=(R3@o.rotation_euler.to_matrix()).to_euler()
def schodnia(g,T,a0,a1,b0,kier,z0):
    """bieg schodów w poprzek ulicy: a - wzdłuż ulicy, b - w głąb; jasne krawędzie stopni, poręcze, latarnie"""
    g.m=T; be=toon('stopien',.15); tr=toon('listwa',.7); dk=toon('ciemny',.05); L=NST*TR
    for i in range(NST):
        b=b0+i*TR if kier>0 else b0-i*TR-TR; z=z0+(i+1)*RI if kier>0 else z0-i*RI-RI; h=z-(z0 if kier>0 else z0-H3)
        if h>.01: g.box(be,a0,b,z-h,a1-a0,TR,h)
        e=b-.02 if kier>0 else b+TR-.05; g.box(tr,a0+.05,e,z-.05,a1-a0-.1,.07,.056)
    p=lambda i:(b0+i*TR*kier,z0+(i*RI if kier>0 else -i*RI))
    for a in(a0+.12,a1-.12,(a0+a1)/2):
        if abs(a-(a0+a1)/2)<.1: continue
        for h in(.55,1.0): g.rod(dk,(a,p(0)[0],p(0)[1]+h+.1),(a,p(NST)[0],p(NST)[1]+h+.1),.035,6)
        for i in range(0,NST+1,3): b,z=p(i); g.rod(dk,(a,b,z),(a,b,z+1.1),.025,5)
    for a in(a0-.25,a1+.25):
        for i in(0,NST): b,z=p(i); b+=(-.35 if i==0 else .35)*kier; g.box(dk,a-.14,b-.14,z,.28,.28,.5); g.rod(dk,(a,b,z),(a,b,z+2.7),.05,8); g.rod(MT['okno'],(a,b,z+2.7),(a,b,z+3.05),.17,12,.13); g.rod(dk,(a,b,z+3.05),(a,b,z+3.15),.2,12,.06)
def podium(g):
    """wysoki cokół, na którym leżą dachy; schody A wcinają się od alei, schody B od nabrzeża"""
    g.m=T3; w=wet(); m=toon('mur2',.5,brick=.25); tr=toon('listwa',.7); dk=toon('ciemny',.05)
    for a0,a1,b0,b1 in((3.61,60.0,-13.6,16),(60.0,72.0,-3.6,16),(72.0,77.6,-3.6,16),(77.6,78.5,-13.6,16),(-4.4,3.61,-13.6,-2.8),(-4.4,3.61,2.8,4.55)):
        g.box(w,a0,b0,-.3,a1-a0,b1-b0,.3); g.box(m,a0+.02,b0+.02,-H3-.3,a1-a0-.04,b1-b0-.04,H3)
    g.box(tr,78.45,-13.6,-.42,.14,29.6,.44)
    g.box(tr,59.95,-13.6,-.42,.14,10.0,.44); g.box(tr,60,-3.72,-.42,11.9,.14,.44)
    for a0,a1 in((3.61,60.0),(77.6,78.5)): g.box(tr,a0,-13.72,-.42,a1-a0,.14,.44)
    for k in range(10): g.box(dk,6+k*5.5,-13.66,-3.9,1.7,.1,2.4); g.box(MT['okno2'],6.25+k*5.5,-13.7,-3.2,1.2,.06,1.3)
    g.box(tr,-4.5,-13.6,-.42,.14,10.8,.44); g.box(tr,-4.5,2.8,-.42,.14,1.75,.44)
def komin(g,x,y,w=1.0,h=1.9):
    dk=toon('ciemny',.05); g.box(MT['mur'],x,y,0,w,.8,h); g.box(toon('listwa',.7),x-.08,y-.08,h,w+.16,.96,.12); [g.rod(dk,(x+.25+q*.5,y+.4,h+.1),(x+.25+q*.5,y+.4,h+.5),.13,8) for q in range(max(1,int(w/.55)))]
def grzyb(g,x,y,h=.8): a=toon('metal',.32); g.rod(a,(x,y,0),(x,y,h),.11,8); g.rod(a,(x,y,h),(x,y,h+.12),.26,10,.08)
def swietlik(g,x,y,w=3.4):
    dk=toon('ciemny',.05); tr=toon('listwa',.7); g.box(tr,x-.1,y-.1,0,w+.2,1.8,.3); bryla(g,MT['okno'],[(x,.3),(x+w,.3),(x+w-.35,1.05),(x+.35,1.05)],y,y+1.5)
    for k in range(int(w/.55)+1): a=x+k*.55; g.box(dk,a,y-.03,.3,.05,.04,.75)
    g.box(dk,x,y-.03,.3,w,.04,.06); g.box(dk,x+.35,y-.03,1.0,w-.7,.04,.07)
def szklarnia(g,x,y,w=6):
    dk=toon('ciemny',.05); g.box(MT['okno'],x,y,.35,w,2.2,1.7); bryla(g,MT['okno2'],[(x,2.05),(x+w,2.05),(x+w-.3,2.9),(x+.3,2.9)],y+.2,y+2.0); g.box(toon('listwa',.7),x-.08,y-.08,0,w+.16,2.36,.36); R=random.Random(3)
    for k in range(int(w/.75)+1): g.box(dk,x+k*.75,y-.04,.35,.05,.05,1.72); g.box(dk,x+k*.75,y+.1,2.05,.05,.06,.85)
    for z in(.35,1.2,2.03): g.box(dk,x,y-.04,z,w,.05,.05)
    for k in range(int(w/.28)): a=x+.15+k*.28; h=R.uniform(.25,1.2); [g.add(dk,[(a,y-.012,.36),(a+.06,y-.012,.36),(a+R.uniform(-.3,.3),y-.012,.36+h)],[(0,1,2)]) for _ in range(3)]
def pranie(g,x0,x1,y,seed=1):
    dk=toon('ciemny',.05); R=random.Random(seed); [g.rod(dk,(x,y,0),(x,y,2.3),.04,6) for x in(x0,x1)]; g.rod(dk,(x0,y,2.2),(x1,y,2.2),.012,4); x=x0+.35
    while x<x1-.9:
        w=R.uniform(.55,1.25); h=R.uniform(.7,1.45); n=8; ph=R.random()*6; T=lambda i,z:(x+w*i/n,y-.02+.07*sin(i*1.5+ph)*(1-(z-2.2+h)/h*.6),z); P=[T(i,z) for z in(2.2,2.2-h*.5,2.2-h) for i in range(n+1)]; m=toon('plotno',.75) if R.random()<.75 else dk
        g.add(m,P,[(r*(n+1)+i,(r+1)*(n+1)+i,(r+1)*(n+1)+i+1,r*(n+1)+i+1) for r in range(2) for i in range(n)]); x+=w+R.uniform(.12,.4)
def litery(g,t,x,y,z,sz):
    """litery na stelażu, świecące"""
    dk=toon('ciemny',.05); w=len(t)*sz*.72; [g.rod(dk,(x-w/2-.2,y+.12,q),(x+w/2+.2,y+.12,q),.04,5) for q in(z-sz*.42,z+sz*.42)]; n=int(w/1.1)
    for k in range(n+1): a=x-w/2+k*w/n; g.rod(dk,(a,y+.14,0),(a,y+.14,z+sz*.5),.045,5); g.rod(dk,(a,y+.14,z),(a,y+1.4,0),.03,4)
    text(t,MT['okno'],(x,y,z),sz)
def dachy():
    przed=set(D.objects); g=Geo(); dk=toon('ciemny',.05); tr=toon('listwa',.7); me=toon('metal',.32); podium(g); g.m=T3
    g.box(MT['mur3'],3.7,7.2,0,74.7,.35,.85); g.box(tr,3.68,7.12,.85,74.8,.5,.1)   # attyka
    for k in range(58): g.box(dk,3.7+k*1.5,2.4,.001,.03,4.8,.003)
    # platformy przy linii biegu
    g.box(me,14.4,.4,.12,2.6,1.3,1.05); [g.rod(dk,(15.05+q*1.3,1.0,1.17),(15.05+q*1.3,1.0,1.24),.48,18) for q in(0,1)]; [g.box(dk,14.55+k*.3,.37,.3,.17,.05,.7) for k in range(8)]; g.box(dk,14.4,.45,0,2.6,1.2,.12)
    g.box(MT['mur2'],22.4,.4,0,3.4,2.0,2.3); g.box(tr,22.25,.25,2.3,3.7,2.3,.14); g.box(dk,23.0,.36,0,1.0,.06,1.95); g.box(MT['okno'],23.2,.33,1.25,.6,.05,.4); g.box(MT['okno2'],24.6,.36,1.0,.8,.05,.8); g.rod(dk,(23.5,.3,2.12),(23.5,.0,2.05),.03,4); g.box(MT['okno'],23.35,-.05,1.98,.3,.16,.08)
    skrzynia(g,26.1,.45,0,1.1); rusztowanie(g,37.2,.3,8,2.55,4.7)
    g.box(toon('drewno',.45),50.4,.5,.5,3.6,1.5,1.55); g.box(tr,50.25,.4,2.05,3.9,1.75,.12); [g.box(dk,50.5+k*.45,.46,.65,.3,.06,.5) for k in range(8)]; [g.box(dk,50.5+k*.45,.46,1.35,.3,.06,.5) for k in range(8)]; [g.rod(dk,(q,b,0),(q,b,.5),.05,6) for q in(50.6,53.8) for b in(.7,1.8)]
    g.box(me,56.4,.4,.12,2.6,1.3,1.05); [g.box(dk,56.55+k*.3,.37,.3,.17,.05,.7) for k in range(8)]; g.box(dk,56.4,.45,0,2.6,1.2,.12)
    # zabudowa dachu
    swietlik(g,5.2,4.6,3.6); komin(g,10.2,5.2,1.6,2.2); szklarnia(g,12.8,4.4,5.4); pranie(g,19.4,25.6,4.4,2); swietlik(g,27.4,4.6,4.4); komin(g,33.0,5.4,1.1,1.8); pranie(g,45.8,50.6,4.2,7); komin(g,47.2,5.6,2.0,2.5); swietlik(g,51.0,4.8,3.6); szklarnia(g,59.4,4.5,4.8); komin(g,65.4,5.0,1.2,2.0)
    for x,y in((9.3,4.2),(18.8,5.4),(26.4,5.7),(32.2,4.4),(36.2,5.6),(44.8,5.4),(55.2,4.4),(58.4,5.5),(67.4,4.2),(69.6,5.4)): grzyb(g,x,y)
    for a,b in((35.0,9.6),(56.4,10.4),(7.4,10.2)):
        g.rod(dk,(a,b,1.6),(a,b,4.6),1.45,16); g.rod(tr,(a,b,4.6),(a,b,5.7),1.65,16,.05); [g.rod(dk,(a+q,b+z,-1),(a+q*.85,b+z*.85,1.7),.08,5) for q in(-1.2,1.2) for z in(-1.2,1.2)]; [g.rod(tr,(a,b,1.9+k*.65),(a,b,1.98+k*.65),1.47,16) for k in range(4)]
    tablica(g,25.4,8.2,1.7,6.0,3.3,'ZARZĄD SŁUCHA',.6); litery(g,'RADIO',42.4,6.6,3.1,2.0); litery(g,'KAWA',66.2,6.7,2.7,1.7)
    x=50.0; [g.rod(dk,(x+q,9+b,0),(x,9,13),.05,4) for q,b in((-.9,-.5),(.9,-.5),(0,.9))]; [g.rod(dk,(x-.9*(1-k/9),9-.5*(1-k/9),k*1.44),(x+.9*(1-(k+1)/9),9-.5*(1-(k+1)/9),(k+1)*1.44),.03,3) for k in range(9)]; g.box(MT['czerw'],x-.1,8.9,13,.2,.2,.25)
    for u in LAMPY3: lampa(g,u,2.4,1,5.4)
    g.out(); napisy(przed,T3); g=Geo(); schodnia(g,TT,72.0,77.6,3.6,1,0); schodnia(g,T3,72.0,77.6,-3.6,-1,0); g.out()
def woda():
    if 'woda' in MT: return MT['woda']
    from kit import _nt,_fog
    m,t,o=_nt('woda'); N=t.nodes.new; L=t.links.new; g=N('ShaderNodeNewGeometry'); mp=N('ShaderNodeVectorMath'); mp.operation='MULTIPLY'; mp.inputs[1].default_value=(1.2,.35,1); L(g.outputs['Position'],mp.inputs[0]); w=N('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=1.6; w.inputs['Detail'].default_value=2; L(mp.outputs[0],w.inputs['Vector']); b=N('ShaderNodeBump'); b.inputs['Strength'].default_value=.1; L(w.outputs[0],b.inputs['Height'])
    s=N('ShaderNodeBsdfToon'); s.inputs['Color'].default_value=(.05,.05,.05,1); s.inputs['Size'].default_value=.95; gl_=N('ShaderNodeBsdfGlossy'); gl_.inputs['Roughness'].default_value=.03; L(b.outputs[0],gl_.inputs['Normal']); x=N('ShaderNodeMixShader'); x.inputs[0].default_value=.82; L(s.outputs[0],x.inputs[1]); L(gl_.outputs[0],x.inputs[2]); _fog(t,x.outputs[0],o); MT['woda']=m; return m
def barka(g,x,y,w,kab):
    dk=toon('ciemny',.05); tr=toon('listwa',.7); me=toon('blacha',.5); z=-.9; bryla(g,dk,[(x,z+1.2),(x+w,z+1.35),(x+w-.9,z-.2),(x+.6,z-.2)],y,y+3.0); g.box(tr,x+.1,y-.05,z+1.08,w-.2,.1,.12); g.box(toon('beton',.42),x+.3,y+.2,z+1.15,w-.7,2.6,.08)
    a=x+(w*.62 if kab else .7); g.box(me,a,y+.5,z+1.2,3.0,2.0,1.6); g.box(dk,a-.12,y+.4,z+2.8,3.24,2.2,.12); [g.box(MT['okno'],a+.25+k*.92,y+.47,z+1.95,.66,.04,.5) for k in range(3)]; g.rod(dk,(a+2.3,y+1.4,z+2.9),(a+2.3,y+1.4,z+4.0),.16,10); g.rod(dk,(x+w*.3,y+1.5,z+1.2),(x+w*.3,y+1.5,z+5.4),.05,6); [g.rod(dk,(x+w*.3,y+1.5,z+5.3),(q,y+1.5,z+1.3),.012,3) for q in(x+.3,a+.2)]
    for k in range(4): b=x+(1.0 if kab else 4.4)+k*.95; g.box(toon('drewno',.45) if k%2 else me,b,y+.8,z+1.2,.8,1.2,.75+.25*(k%3))
def nabrzeze(metro=True):
    przed=set(D.objects); R=random.Random(51); g=Geo(); dk=toon('ciemny',.05); tr=toon('listwa',.7); be=toon('beton',.42); me=toon('metal',.32); g.m=T4
    if metro: [g.box(wet(),a,b,-.3,c-a,d-b,.3) for a,b,c,d in((3.6,-40,71.7,3.2),(77.9,-40,95.6,3.2),(71.7,-3.6,77.9,3.2),(71.7,-40,77.9,-17.3))]; [g.box(toon('sklep',.3),a,b,-.36,c-a,d-b,.055) for a,b,c,d in((60,-40,71.7,3.2),(77.9,-40,95.6,3.2),(71.7,-3.6,77.9,3.2),(71.7,-40,77.9,-17.3))]   # otwór na schody do metra
    else: g.box(wet(),3.6,-40,-.3,92,43.2,.3)
    g.box(wet(),-40,-60,-.3,43.6,43,.3); g.box(be,3.6,3.2,-2.4,92,.5,2.42); g.box(tr,3.6,3.12,-.06,92,.6,.1); g.box(woda(),-90,3.7,-1.2,210,14,.3); g.box(be,-90,17.6,-2,210,2.6,2.5); g.box(tr,-90,17.5,.42,210,.2,.12); g.box(be,-90,19,-1,210,60,1.5); Rb=random.Random(8)
    for k in range(520): a=Rb.uniform(-60,100); b=3.9+13.4*Rb.random()**1.3; l=Rb.uniform(.25,1.5); g.box(MT['okno'] if Rb.random()<.45 else toon('blik',.5),a,b,-.899,l,.035,.004)
    for k in range(60): g.box(dk,3.7+k*1.6,1.6,.001,.035,1.5,.003)
    x=-62
    for w,h,mu,o in((11,15,'mur',''),(10,12,'mur3','shop'),(9,17,'mur2','x')): g.m=T4@M.Translation((x,21.0,.5)); facade(g,R,w,h,MT[mu],.5,shop=bool(o),ac=False); x+=w+.6
    for w,h,mu,o in((11,13,'mur2','shop'),(9,16,'mur3',''),(12,11,'mur','x'),(8.5,17,'mur2','esc'),(13,12,'mur3','shop'),(10,18,'mur','x'),(9,13,'mur2','shop'),(12.5,15,'mur3','esc'),(10,11,'mur','shop'),(11,17,'mur2','x'),(12,13,'mur3','shop'),(9,16,'mur','esc')):
        g.m=T4@M.Translation((x,21.0,.5)); facade(g,R,w,h,MT[mu],.5,esc=o=='esc',shop=o in('x','shop'),ac=False); x+=w+R.choice([0,0,2.4])
    g.m=T4
    for k in range(17): a=6+k*5.4; g.rod(dk,(a,2.75,0),(a,2.75,.5),.13,10,.1); g.rod(dk,(a,2.75,.5),(a,2.75,.6),.18,10)
    barka(g,12.0,5.2,12,1); barka(g,41.5,6.0,11,0); barka(g,57.0,10.5,10,1); barka(g,23.5,11,7.5,0); barka(g,-9,8,11,1); barka(g,-34,6,12,1)
    # most kratowy nad kanałem
    st=toon('stalt',.09); g.box(st,30.2,2.0,4.95,4.2,19,.28)
    for a in(30.2,34.3):
        g.box(st,a,2.0,5.2,.12,19,.16); g.box(st,a,2.0,6.9,.12,19,.16); [g.rod(st,(a+.06,2+k*1.9,5.3 if k%2 else 6.9),(a+.06,2+(k+1)*1.9,6.9 if k%2 else 5.3),.06,4) for k in range(10)]
    for b in(3.9,16.4): g.box(be,30.0,b,-2.0,4.6,1.0,6.9); g.box(tr,29.9,b-.05,4.6,4.8,1.1,.16); g.box(dk,31.4,b-.03,-.8,1.8,.05,3.6)
    [g.box(MT['okno'],30.15,4+k*3.4,7.2,.1,.25,.25) for k in range(5)]
    # dźwig portowy
    a,b=70.5,8.0; [g.rod(dk,(a+q,b+z,-1),(a+q*.6,b+z*.6,9),.14,5) for q in(-1.6,1.6) for z in(-1.4,1.4)]; [g.rod(dk,(a-1.6+.13*k,b-1.4,k*1.6),(a+1.6-.13*k,b-1.4,(k+1)*1.6),.07,4) for k in range(5)]; g.box(me,a-1.2,b-1.2,9,2.6,2.4,1.7); g.box(MT['okno'],a-1.24,b-.8,9.6,.05,1.4,.7); g.rod(dk,(a,b,10.6),(a-13,b,14.5),.18,5,.08); g.rod(dk,(a,b,13.5),(a-13,b,14.6),.03,3); g.rod(dk,(a,b,10.6),(a,b,13.6),.1,4); g.rod(dk,(a-12.6,b,14.4),(a-12.6,b,6.2),.02,3)
    text('NABRZEŻE 9',MT['okno'],(20.6,20.72,4.35),1.0); text('PORT',MT['okno'],(47.6,20.72,4.3),1.1)
    # platformy
    kontener(g,15.4,.4,5.4,2.55,'P-3'); skrzynia(g,21.2,.45,0,1.1); stragan(g,25.2,3.4); skrzynia(g,37.0,.4,0,1.1); kontener(g,38.4,.4,5.4,2.55,'P-9'); furgon(g,46.2,.4); rusztowanie(g,53.0,.3,8,2.55,4.7)
    # szpule lin i beczki
    for a in(11.4,24.2,36.0,52.2): g.rod(toon('drewno',.45),(a,2.0,.55),(a,2.5,.55),.55,16); g.rod(dk,(a,1.96,.55),(a,2.54,.55),.32,14); 
    for a in(9.7,10.3,34.6,51.2,51.8,62.6): g.rod(me,(a,2.3,0),(a,2.3,.85),.27,12); g.rod(tr,(a,2.3,.55),(a,2.3,.6),.28,12)
    for u in LAMPY4: lampa(g,u,2.4,1,5.4)
    # plac po stronie wschodniej: niskie magazyny, nic nie zasłania kamery
    for a,b,w,d,h in((6,-84,14,9,5),(26,-88,18,10,6),(50,-86,12,9,5.4),(70,-86,16,9,6)): g.box(MT['mur2'],a,b,0,w,d,h); g.box(tr,a-.1,b-.1,h,w+.2,d+.2,.15); [g.box(MT['okno'] if k%3 else dk,a+.8+k*1.9,b+d-.02,1.2,1.1,.06,1.2) for k in range(int(w/1.9))]
    for k in range(9): g.box(toon('pasy',.62),6+k*7,-9,.0,3.6,.16,.004)
    g.out(); napisy(przed,T4)
def daleko(x0,x1,y0,y1,seed,hh=(9,22),krok=9):
    R=random.Random(seed); g=Geo(); W=['mur','mur2','mur3']; x=x0
    while x<x1:
        y=y0
        while y<y1: dom(g,R,x+R.uniform(-1,1),y+R.uniform(-1,1),R.uniform(6,8),R.uniform(6,8),R.uniform(*hh),MT[R.choice(W)] if R.random()<.5 else toon('dal',.42)); y+=krok+1
        x+=krok
    g.out()
def panorama(ds=0):
    """niskie kamienice za dachami; ta sama grupa jest warstwą paralaksy w grze i tłem obu ujęć"""
    R=random.Random(77); g=Geo(); g.m=T3@M.Translation((ds,0,-H3)); dk=toon('ciemny',.05); tr=toon('listwa',.7); W=['mur','mur3','mur3']; dc=toon('dach',.1)
    for w0 in(40,30,20.5):
        x=-6
        while x<54:
            w=R.uniform(5.5,9); d=6.5; top=3.9-.1218*w0+R.uniform(-1.7,.7)+H3; m=MT[R.choice(W)]; g.box(m,x,w0,0,w,d,top); g.box(tr,x-.1,w0-.12,top-.3,w+.2,.2,.34); g.box(tr,x-.1,w0-.1,top-.3,.16,d+.2,.34); g.box(tr,x+w-.06,w0-.1,top-.3,.16,d+.2,.34); g.box(dc,x,w0,top-.04,w,d,.06)
            for z in(top-2.4,top-5.0):
                for a in range(int(w/1.8)): on=R.random()<.5; g.box(tr,x+.55+a*1.8,w0-.06,z-.1,1.1,.07,1.75); g.box(MT['okno'] if on else dk,x+.65+a*1.8,w0-.09,z,.9,.06,1.55)
                for b in range(3): on=R.random()<.45; g.box(MT['okno'] if on else dk,x-.05,w0+.8+b*2,z,.06,.9,1.55); g.box(MT['okno'] if not on else dk,x+w-.01,w0+.8+b*2,z,.06,.9,1.55)
            q=R.random(); a,b=x+w*.5,w0+3
            if q<.3: g.rod(dk,(a,b,top+.7),(a,b,top+2.3),.85,14); g.rod(tr,(a,b,top+2.3),(a,b,top+2.9),.98,14,.05); [g.rod(dk,(a+i*.6,b+j*.6,top),(a+i*.6,b+j*.6,top+.8),.05,4) for i in(-1,1) for j in(-1,1)]
            elif q<.65: g.box(MT['mur'],a-1.4,b-1,top,.9,.8,1.3); g.box(tr,a-1.47,b-1.07,top+1.3,1.04,.94,.1)
            else: g.rod(dk,(a,b,top),(a,b,top+2.6),.04,5); [g.rod(dk,(a-.5,b,top+2.5-k*.25),(a+.5,b,top+2.5-k*.25),.02,4) for k in range(3)]
            x+=w+R.choice([0,0,1.6])
    g.out()
def orto_w(T,u,w,h,ppm,feet):
    orto(u,w,h,ppm,feet); c=bpy.context.scene.camera; c.matrix_world=T@M.LocRotScale(c.location,c.rotation_euler,None)
WY={2:1.5,3:.9,4:.8}
if __name__=='__main__':
    q=sys.argv[1:]; os.makedirs('w2',exist_ok=True); FOG.update(a=9e5,b=9.9e5,c=.6); reset(); materialy(); s=setup(100,100,8); sky(.6,.3); s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'
    if q==['c']: panorama()
    else:
        ulica1(False); ulica2(84.4); dachy(); nabrzeze(); import swiat3; swiat3.zejscie()
    S=sun((-.72,.4,-.62),5.6); W_=wypelnienie()
    for k,T,l,n in(('h',TT,2,[5]),('i',T3,3,range(6)),('j',T4,4,range(6)),('c',T3,3,range(4))):
        if not any(a[0]==k for a in q): continue
        R3=T.to_3x3(); S.rotation_euler=(R3@V((-.72,.4,-.62))).to_track_quat('-Z','Y').to_euler(); W_.data.energy=WY[l]; W_.rotation_euler=(R3@V((.1,.85,-.5))).to_track_quat('-Z','Y').to_euler()
        for i in n:
            if k in q or f'{k}{i}' in q: orto_w(T,i*12.8,1536,900,120,150); zap(f'w2/{k}{i}.png')
