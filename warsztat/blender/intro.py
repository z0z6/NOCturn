"""Intro „2052”: ośrodek badawczy, komputer kwantowy, skok NOCK-a, pomyłka i lądowanie w 2057.
Użycie: python3 intro.py UJECIE KATALOG od:do[:krok] [szerokość] ; najpierw `node scena.js I4 ANI/aI4` itd. (I4 I5 I7 I10 I12 I14 I15)
Rok 2052 jest jasny, czysty i ma cały księżyc. Rok 2057 to miasto z gry: noc, deszcz i rozbity księżyc."""
import json; from ujecia import *; from jutro import *; import ujecia2 as U2, prz
ANI=os.environ.get('ANI','/tmp/in'); T_=time.time
def zw(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def kula(g,m,c,r,sx=1,sy=1,sz=1,n=14,k=9):
    vs=[];fs=[]
    for i in range(k+1):
        a=pi*i/k
        for j in range(n): b=2*pi*j/n; vs.append((c[0]+r*sx*sin(a)*cos(b),c[1]+r*sy*sin(a)*sin(b),c[2]+r*sz*cos(a)))
    for i in range(k):
        for j in range(n): fs.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
    g.add(m,vs,fs)
def luk(g,m,c,r0,r1,y0,y1,a0,a1,n=8):
    """wycinek pierścienia stojącego w płaszczyźnie xz"""
    P=[(c[0]+cos(a0+(a1-a0)*i/n)*r1,c[2]+sin(a0+(a1-a0)*i/n)*r1) for i in range(n+1)]+[(c[0]+cos(a1-(a1-a0)*i/n)*r0,c[2]+sin(a1-(a1-a0)*i/n)*r0) for i in range(n+1)]
    for i in range(n): bryla(g,m,[P[i],P[i+1],P[2*n+1-(i+1)],P[2*n+1-i]][::-1],y0,y1)
def widok(p,to,lens,roll=0): return cam(p,to,lens,roll)
def mat_jasne(): toon('biel',.82); toon('bielc',.55); toon('szary',.3); toon('grafit',.12); toon('dal',.42); emit('swiatlo',1,1.15); emit('ekran',.9,.95,0); emit('ekran2',.5,.7,0); emit('alarm',(1,.03,.08),1.3,0)
def obsada(kat,mac=None,col=None):
    c=D.collections.new('ak'); bpy.context.scene.collection.children.link(c); ME=json.load(open(f'{ANI}/{kat}/meta.json')); prz.NODY.clear(); U2.mats=prz.mat_boh; ob=U2.Obsada(f'{ANI}/{kat}',ME[0],c)
    if mac: [setattr(o,'matrix_world',mac) for o,_ in ob.m]
    return ob,ME
def swiatlo_postaci(th):
    """trzy światła postaci zawsze względem kamery, tak jak w grze"""
    R_=M.Rotation(th,3,'Z')
    for inp,v in prz.NODY: inp.default_value=R_@v
def kat_kamery():
    m=bpy.context.scene.camera.matrix_world.to_3x3()@V((0,0,-1)); return math.atan2(m.y,m.x)-pi/2
def luk_pradu(g,m,a,b,seed,am=.35,n=9,r=.025):
    R=random.Random(seed); a,b=V(a),V(b); p=a
    for i in range(1,n+1):
        q=a.lerp(b,i/n)+(V((R.gauss(0,am),R.gauss(0,am),R.gauss(0,am))) if i<n else V((0,0,0))); g.rod(m,p,q,r*(1.2-.6*i/n),4); p=q
# ------------------------------------------------------------------ ludzie z zespołu
def osoba(g,x,y,z,kier=0,siedzi=0,seed=0,wzrost=1,kitel='biel'):
    """członek zespołu w kitlu; patrzy w stronę +y obróconą o kier"""
    R=random.Random(seed); m0=g.m; g.m=m0@M.Translation((x,y,z))@M.Rotation(kier,4,'Z')@M.Scale(wzrost,4); k=MT[kitel]; dk=MT['grafit']; cz=toon('wlosy',.03 if seed%3 else .35); sk=toon('skora',.62); s=-.5 if siedzi else 0
    g.rod(k,(0,0,.98+s),(0,.02,1.42+s),.19,12,.215); kula(g,k,(0,.02,1.42+s),.225,1.02,.62,.42); g.rod(sk,(0,.02,1.45+s),(0,.03,1.58+s),.06,8); kula(g,sk,(0,.045,1.68+s),.115,.86,1,1.14); kula(g,cz,(0,.015,1.715+s),.122,.92,1.0,1.02)
    if seed%4==1: kula(g,cz,(0,-.1,1.74+s),.06)
    if seed%4==2: g.rod(cz,(0,-.06,1.7+s),(0,-.09,1.48+s),.1,8,.07)
    if seed%5==3: g.rod(MT['ekran2'],(-.1,.13,1.69+s),(.1,.13,1.69+s),.018,5)
    for q in(-1,1):
        a=(q*.235,.02,1.4+s); 
        if siedzi or seed%3==0: b=(q*.29,.1,1.14+s); c=(q*.17,.42,1.12+s)
        else: b=(q*.29,-.02,1.12); c=(q*.27,.06,.88)
        g.rod(k,a,b,.066,8,.056); g.rod(k,b,c,.056,8,.045); kula(g,sk,c,.05)
    if siedzi: g.box(dk,-.24,-.27,.42,.48,.07,.78); g.box(dk,-.25,-.24,.42,.5,.5,.08); g.rod(dk,(0,0,.05),(0,0,.42),.05,8); g.box(dk,-.28,-.2,0,.56,.4,.05); [g.rod(k,(q*.1,.05,.52),(q*.11,.42,.52),.085,8) for q in(-1,1)]; g.rod(k,(0,0,.5),(0,0,.52),.2,12)
    else: g.rod(k,(0,0,.52),(0,0,1.0),.25,14,.19); [g.rod(dk,(q*.09,0,.04),(q*.09,0,.56),.065,8) for q in(-1,1)]; [g.box(dk,q*.09-.05,-.08,0,.1,.26,.08) for q in(-1,1)]
    g.m=m0
def pulpit(g,x,y,z,w=3.2,seed=0):
    """stanowisko: pochylone ekrany ze świecącą treścią"""
    R=random.Random(seed); dk=MT['grafit']; tr=MT['bielc']; bryla_y=lambda m,P,x0,x1: g.add(m,[(x0,a,b) for a,b in P]+[(x1,a,b) for a,b in P],[tuple(range(len(P)))[::-1],tuple(range(len(P),2*len(P)))]+[(i,(i+1)%len(P),len(P)+(i+1)%len(P),len(P)+i) for i in range(len(P))])
    bryla_y(tr,[(y,z),(y+.75,z),(y+.75,z+.72),(y,z+.66)],x,x+w); bryla_y(dk,[(y+.02,z+.67),(y+.72,z+.73),(y+.72,z+.76),(y+.02,z+.7)],x+.06,x+w-.06); n=max(2,int(w/1.05)); s=w/n
    for k in range(n):
        a=x+k*s+.09; b=s-.18; g.add(dk,[(a,y+.55,z+.8),(a+b,y+.55,z+.8),(a+b,y+.72,z+1.36),(a,y+.72,z+1.36)],[(0,1,2,3)]); P=lambda u,v:(a+b*u,y+.545+.17*v,z+.8+.56*v)
        g.add(MT['ekran2'],[P(.03,.04),P(.97,.04),P(.97,.05),P(.03,.05)],[(0,1,2,3)]); t=R.randint(0,3)
        if t==0:
            for q in range(9): h=R.uniform(.15,.75); g.add(MT['ekran'] if q%4 else MT['cyan'],[P(.08+q*.095,.12),P(.14+q*.095,.12),P(.14+q*.095,.12+h),P(.08+q*.095,.12+h)],[(0,1,2,3)])
        elif t==1:
            for q in range(7): l=R.uniform(.3,.84); g.add(MT['ekran'],[P(.08,.14+q*.115),P(.08+l,.14+q*.115),P(.08+l,.185+q*.115),P(.08,.185+q*.115)],[(0,1,2,3)])
        elif t==2:
            for r0,r1,m in((.36,.4,'ekran'),(.24,.27,'cyan'),(.06,.1,'ekran')):
                N=26; g.add(MT[m],[P(.5+cos(2*pi*i/N)*r*.56/b*.95,.52+sin(2*pi*i/N)*r) for r in(r0,r1) for i in range(N)],[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)])
        else:
            p=[(.06+.055*i,.5+.3*sin(i*1.1+seed)*cos(i*.37)) for i in range(17)]; g.add(MT['ekran'],[P(a_,b_+d) for d in(-.018,.018) for a_,b_ in p],[(i,i+1,17+i+1,17+i) for i in range(16)]); g.add(MT['ekran2'],[P(.06,.49),P(.94,.49),P(.94,.5),P(.06,.5)],[(0,1,2,3)])
    g.box(MT['swiatlo'],x+.1,y-.01,z+.08,w-.2,.02,.03)
# ------------------------------------------------------------------ komora skoku
def brama(g,c=(0,3.2,3.55)):
    """nieruchoma część bramy: gruby pierścień z segmentów, obejmy, cokół"""
    bi=MT['biel'];bc=MT['bielc'];dk=MT['grafit'];sw=MT['swiatlo'];cy=MT['cyan'];y=c[1]
    for k in range(24):
        a=2*pi*k/24; d=2*pi/24; luk(g,bi if k%2 else bc,c,3.55,4.25,y-.35,y+.55,a+.012,a+d-.012,3); luk(g,dk,c,3.75,4.02,y-.39,y-.34,a+.05,a+d-.05,3)
        if k%3==0: luk(g,sw,c,3.84,3.93,y-.42,y-.38,a+.07,a+d-.07,3)
    luk(g,dk,c,4.25,4.4,y-.2,y+.4,0,2*pi,72); luk(g,cy,c,3.5,3.55,y-.36,y-.3,0,2*pi,72)
    for q in(-1,1):   # obejmy po bokach
        bryla(g,bi,sorted_ccw([(q*3.4,0),(q*6.2,0),(q*5.5,2.2),(q*5.0,4.4),(q*4.32,4.4),(q*4.36,2.6),(q*3.75,1.2)]),y-.75,y+.95); bryla(g,dk,sorted_ccw([(q*4.2,.4),(q*5.6,.4),(q*5.15,2.0),(q*4.72,2.0)]),y-.79,y-.74); [g.box(sw,q*4.9-.3,y-.82,.55+i*.24,.6,.03,.07) for i in range(5)]
        for i in range(5): g.rod(dk,(q*(4.6+i*.22),y+.2,4.2),(q*(5.4+i*.5),y+1.2+i*.2,11.5),.07,6)
    for i in range(4): g.box(bc if i%2 else bi,-4.2+i*.35,-3.4+i*.35,i*.16-.02,8.4-i*.7,6.4-i*.35,.18)
    for r,m in((1.5,'swiatlo'),(1.36,'grafit'),(1.05,'cyan'),(1.0,'bielc')): g.rod(MT[m],(0,0,.6),(0,0,.645+.006*(1.6-r)),r,48)
    for k in range(12): a=2*pi*k/12; g.box(dk,cos(a)*1.9-.06,sin(a)*1.9-.06,.6,.12,.12,.06)
    g.box(bi,-1.6,-26,.3,3.2,22.8,.18); [g.box(sw,q*1.52-.04,-26,.485,.08,22.6,.012) for q in(-1,1)]; [g.box(dk,-1.35,-25+k*1.4,.482,2.7,.05,.008) for k in range(16)]
    for k in range(9):   # barierki pomostu
        for q in(-1,1): g.rod(dk,(q*1.62,-25+k*2.6,.4),(q*1.62,-25+k*2.6,1.35),.03,6)
    for q in(-1,1): g.rod(bc,(q*1.62,-26,1.35),(q*1.62,-4,1.35),.035,6); g.rod(sw,(q*1.62,-26,1.1),(q*1.62,-4,1.1),.012,5)
def hala(g,okno=True):
    """wysoka jasna hala: żebra, szczeliny światła, koła na ścianie za bramą"""
    bi=MT['biel'];bc=MT['bielc'];dk=MT['grafit'];sw=MT['swiatlo'];sz=MT['szary']; g.box(toon('podl',.36,spec=.35),-16,-40,-3.2,32,58,.2); g.box(bc,-16,13,-3,32,.6,22)
    for r0,r1,m in((9.4,9.7,'swiatlo'),(8.1,8.3,'grafit'),(7.1,7.16,'swiatlo'),(10.6,11.3,'biel')): luk(g,MT[m],(0,0,3.55),r0,r1,12.6,13.1,0,2*pi,80)
    for k in range(36): a=2*pi*k/36; g.rod(dk if k%3 else sw,(cos(a)*8.4,12.9,3.55+sin(a)*8.4),(cos(a)*9.2,12.9,3.55+sin(a)*9.2),.05,5)
    for q in(-1,1):
        g.box(sz,q*15-(.4 if q<0 else 0),-40,-3,.4,54,22)
        for k in range(11):
            y=-38+k*5; P=[(q*15,-3),(q*12.4,-3),(q*13.2,3),(q*13.0,10),(q*10.2,15.5),(q*4.0,18.6),(q*4.0,19.6),(q*15,19.6)]; bryla(g,bi if k%2 else bc,sorted_ccw(P),y-.35,y+.35); [g.box(sw,q*14.2-.5,y+1.3+j*.9,1.0+0*j,1.0,.1,9.5) for j in range(3)]; g.box(dk,q*13.9-.5,y+.6,4.0,1,3.8,.5); g.box(sw,q*13.4-.05,y+.9,4.2,.1,3.2,.1)
        g.rod(dk,(q*11.5,-40,-1.4),(q*11.5,12,-1.4),.5,12); g.rod(bc,(q*10.4,-40,-2.0),(q*10.4,12,-2.0),.3,10)
    g.box(sz,-16,-40,19.4,32,54,.4); [g.box(sw,-3,-36+k*6,19.2,6,2.6,.1) for k in range(8)]
def wir_bramy(t,moc,obr,c=(0,3.2,3.55)):
    """ruchome pierścienie i energia w świetle bramy"""
    g=Geo(); bi=MT['bielc'];dk=MT['grafit'];cy=MT['cyan'];cj=MT['cyanj']; y=c[1]
    for k in range(9):
        a=2*pi*k/9+obr; luk(g,dk,c,2.98,3.4,y-.18,y+.3,a,a+.52,4); luk(g,cy if moc>.02 else bi,c,3.1,3.26,y-.23,y-.17,a+.08,a+.08+.36*max(.15,min(1,moc*1.4)),4)
    for k in range(5): a=2*pi*k/5-obr*1.7; luk(g,bi,c,2.62,2.86,y-.05,y+.15,a,a+.8,5); luk(g,cj if moc>.25 else dk,c,2.7,2.76,y-.09,y-.04,a+.1,a+.7,5)
    if moc>.08:
        R=random.Random(int(t*12)); n=int(3+22*moc)
        for i in range(n):
            a=R.uniform(0,2*pi); b=a+R.uniform(.5,2.4); r=2.65; luk_pradu(g,cj if i%3 else cy,(c[0]+cos(a)*r,y,c[2]+sin(a)*r),(c[0]+cos(b)*r*R.uniform(.2,1),y+R.uniform(-.5,.4),c[2]+sin(b)*r*R.uniform(.2,1)),i+int(t*12)*31,.16+.12*moc,8,.018+.022*moc)
        for i in range(int(7*moc)): a=R.uniform(-.2,pi+.2); luk_pradu(g,cj,(c[0]+cos(a)*2.7,y,c[2]+sin(a)*2.7),(R.uniform(-1.2,1.2),R.uniform(-1,1),.66),i*7+int(t*12),.28,10,.02)
    return g.out()
def dysk(moc,c=(0,3.2,3.55)):
    if moc<.3: return []
    g=Geo(); u=(moc-.3)/.7; m=emit(f'pole{int(u*20)}',(.35+.65*u,.8+.2*u,1),.5+1.4*u,0); g.rod(m,(c[0],c[1]+.6,c[2]),(c[0],c[1]+.62,c[2]),2.6*min(1,.2+u*1.1),56); r=g.out(); [tylko_kamera(o) for o in r]; return r
def zyrandol(g,c=(0,0,0),s=1,det=1):
    """komputer kwantowy: wiszące piętra chłodziarki, pęki przewodów, na dole procesor"""
    m0=g.m; g.m=m0@M.Translation(c)@M.Scale(s,4); bi=MT['biel'];bc=MT['bielc'];dk=MT['grafit'];cy=MT['cyan'];sw=MT['swiatlo']; Z=[0,-1.15,-2.2,-3.1,-3.85,-4.5]; Rr=[1.6,1.42,1.2,.98,.78,.6]
    for i,(z,r) in enumerate(zip(Z,Rr)):
        g.rod(bi,(0,0,z-.05),(0,0,z+.05),r,48); g.rod(dk,(0,0,z-.075),(0,0,z-.05),r*.97,48); g.rod(bc,(0,0,z+.05),(0,0,z+.09),r*.86,40); pierscien(g,cy if i>2 else sw,(0,0,z-.055),r*1.005,.012,48)
        n=int(18*r)+6
        for k in range(n): a=2*pi*k/n; g.rod(dk if k%2 else bi,(cos(a)*r*.92,sin(a)*r*.92,z+.05),(cos(a)*r*.92,sin(a)*r*.92,z+.12),.03,6)
        if i<5:
            z2=Z[i+1]; r2=Rr[i+1]
            for k in range(6): a=2*pi*k/6+.3*i; g.rod(bi,(cos(a)*r2*.86,sin(a)*r2*.86,z2),(cos(a)*r2*.86,sin(a)*r2*.86,z),.035,8)
            for k in range(26 if det else 10):   # pętle przewodów
                a=2*pi*k/(26 if det else 10)+.1; q=r2*.62; L=[(cos(a)*q,sin(a)*q,z-.06)]; h=z-z2
                for j in range(1,10): u=j/10; b=.17*sin(u*pi)*(1 if k%2 else .5); L.append((cos(a+.16*sin(u*2*pi))*(q+b),sin(a+.16*sin(u*2*pi))*(q+b),z-.06-(h-.14)*u))
                L.append((cos(a)*q,sin(a)*q,z2+.08)); [g.rod(bi if k%3 else dk,p,w,.014,5) for p,w in zip(L,L[1:])]
            for k in range(8): a=2*pi*k/8+.2; g.rod(dk,(cos(a)*r2*.3,sin(a)*r2*.3,z2),(cos(a)*r2*.3,sin(a)*r2*.3,z),.05,8); g.rod(sw if k%2 else cy,(cos(a)*r2*.3,sin(a)*r2*.3,z2+.3),(cos(a)*r2*.3,sin(a)*r2*.3,z2+.36),.056,8)
    g.rod(bi,(0,0,-5.75),(0,0,-4.55),.34,32); [g.rod(dk,(0,0,-4.75-k*.2),(0,0,-4.71-k*.2),.35,32) for k in range(5)]; g.rod(cy,(0,0,-5.5),(0,0,-5.42),.352,32); g.rod(dk,(0,0,-5.95),(0,0,-5.75),.2,24,.33); g.rod(cy,(0,0,-5.97),(0,0,-5.95),.12,20)
    for k in range(5): a=2*pi*k/5; g.rod(dk,(cos(a)*.7,sin(a)*.7,0),(cos(a)*.7,sin(a)*.7,4),.12,12)
    g.m=m0
def rok2052(smp,w,h,fog=(30,150,.95)):
    FOG.update(a=fog[0],b=fog[1],c=fog[2]); reset(); materialy(); mat_jasne(); s=setup(w,h,smp); sky(.95,.62); return s
def jasne_slonca(a=(.35,.75,-.75),b=(-.7,.3,-.4),ea=3.6,eb=1.5): return sun(a,ea),sun(b,eb)
# ------------------------------------------------------------------ ujęcia: każda funkcja stawia scenę i zwraca krok(f)
def S1(smp,w,h):
    """ośrodek w górach o świcie, cały księżyc"""
    s=rok2052(smp,w,h,(110,1100,.5)); sky(.3,.09); g=Geo(); R=random.Random(5); bi=MT['biel'];bc=MT['bielc'];dk=MT['grafit'];sw=MT['swiatlo'];cy=MT['cyan']; sn=toon('snieg',.9); sk=toon('skala',.3)
    n=60; Q=lambda x,y: 5*sin(x*.021+1)*cos(y*.027)+3*sin(x*.05+y*.04)+(max(0,math.hypot(x,y-90)-95)*.09)-2
    vs=[(-260+i*520/n,-60+j*420/n,Q(-260+i*520/n,-60+j*420/n) if math.hypot(-260+i*520/n,-60+j*420/n-90)>70 else -.2) for j in range(n+1) for i in range(n+1)]; g.add(sn,vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)])
    for y,hh,ws,m in((250,60,34,sk),(330,95,48,toon('gory2',.45)),(470,150,70,toon('gory3',.6))):
        x=-420
        while x<420:
            b=R.uniform(.7,1.4)*ws; t=hh*R.uniform(.5,1.05); p=(x+b*R.uniform(.35,.65),y,t); K=7; ring=[(x+b*.5+cos(2*pi*k/K)*b*R.uniform(.8,1.1),y+sin(2*pi*k/K)*b*.9,-6) for k in range(K)]; mid=[tuple(V(q).lerp(V(p),R.uniform(.5,.62))+V((R.uniform(-3,3),0,R.uniform(-4,4)))) for q in ring]
            g.add(m,ring+mid,[(k,(k+1)%K,K+(k+1)%K,K+k) for k in range(K)]); g.add(sn,mid+[p],[(k,(k+1)%K,K) for k in range(K)]); x+=b*R.uniform(.55,.9)
    # kopuła komory, pierścień akceleratora, wieże i anteny
    C=(0,95,0); 
    for i in range(20):
        a0,a1=[pi*2*q/20 for q in(i+.06,i+.94)]
        for j in range(5):
            b0,b1=[pi/2*q/5.4 for q in(j+.05,j+.95)]; P=lambda a,b,r=24:(C[0]+cos(a)*cos(b)*r,C[1]+sin(a)*cos(b)*r,4+sin(b)*r); g.add(bi if (i+j)%3 else bc,[P(a0,b0),P(a1,b0),P(a1,b1),P(a0,b1)],[(0,1,2,3)])
            if (i*7+j*3)%5==0: g.add(sw,[P(a0+.06,b0+.05,24.1),P(a1-.06,b0+.05,24.1),P(a1-.06,b0+.09,24.1),P(a0+.06,b0+.09,24.1)],[(0,1,2,3)])
    kula(g,dk,(0,95,4),23.6,n=40,k=20); g.rod(dk,(0,95,-.5),(0,95,4),25.5,48,24.6); pierscien(g,sw,(0,95,3.2),25.1,.22,60); g.rod(bi,(0,95,27.6),(0,95,30),5.2,32,4.4); g.rod(cy,(0,95,30),(0,95,30.3),3.6,32)
    for k in range(3): pierscien(g,bi if k%2 else dk,(0,95,33+k*2.6),6.6-k*1.6,.3,40)
    g.rod(bi,(0,95,30),(0,95,48),.5,10,.08); g.rod(cy,(0,95,44),(0,95,48),.18,8,.05)
    for r,m,gr in((62,bi,1.5),(62,cy,.0)):
        N=72
        for k in range(N):
            a,b=2*pi*k/N,2*pi*(k+1)/N
            if gr: g.rod(m,(cos(a)*r,95+sin(a)*r,1.8),(cos(b)*r,95+sin(b)*r,1.8),gr,10)
            else: g.rod(m,(cos(a)*r,95+sin(a)*r,3.34),(cos(b)*r,95+sin(b)*r,3.34),.14,5)
            if gr and k%4==0: g.rod(dk,(cos(a)*r,95+sin(a)*r,1.8),(cos(a+.03)*r,95+sin(a+.03)*r,1.8),2.0,12)
    for k in range(6):
        a=pi/6+pi*k/3; p=V((cos(a)*62,95+sin(a)*62,0)); g.rod(bi,p,p+V((0,0,15)),2.2,12,1.5); g.rod(dk,p+V((0,0,15)),p+V((0,0,17)),2.4,12); g.rod(sw,p+V((0,0,13)),p+V((0,0,13.5)),1.75,12); q=V((cos(a)*25,95+sin(a)*25,2)); g.rod(bc,q,p+V((0,0,2)),1.0,8)
    for x,y,r,az in((-44,38,7,.5),(-60,60,5,.9),(47,44,8,-.5),(66,70,5.5,-1),(30,24,4.2,-.2)):   # anteny
        g.rod(dk,(x,y,0),(x,y,r*1.1),r*.16,10); m0=g.m; g.m=M.Translation((x,y,r*1.35))@M.Rotation(az,4,'Z')@M.Rotation(-.75,4,'X'); NN=28
        vs=[(cos(2*pi*i/NN)*r*u,sin(2*pi*i/NN)*r*u,r*.42*u*u) for u in(.02,.35,.7,1) for i in range(NN)]; g.add(bi,vs,[(j*NN+i,j*NN+(i+1)%NN,(j+1)*NN+(i+1)%NN,(j+1)*NN+i) for j in range(3) for i in range(NN)]); [g.rod(dk,(cos(a)*r*.8,sin(a)*r*.8,r*.27),(0,0,r*.85),.07,5) for a in(0,2.1,4.2)]; g.rod(dk,(0,0,r*.8),(0,0,r*.92),.35,10); g.m=m0
    for k in range(26): x=-14+R.uniform(-2,2)+(k%2)*28; y=-20+k*4.2; g.rod(dk,(x*.55,y,0),(x*.55,y,2.2),.12,6); g.rod(sw,(x*.55,y,2.2),(x*.55,y,2.6),.2,8)
    g.box(toon('droga',.35),-5,-60,.0,10,135,.06); [g.box(sw,-.12,-55+k*7,.07,.24,3.2,.02) for k in range(18)]; g.out()
    g=Geo(); mt=fakelit('ksiezyc52',(-.55,-.8,.35),1,.72); kula(g,mt,(150,640,215),64,n=64,k=40); [tylko_kamera(o) for o in g.out()]; jasne_slonca((.8,.25,-.42),(-.6,.5,-.35),2.7,.22)
    def krok(f): u=f/156; widok((-26+10*u,-52+30*zw(u*.9),17-3*u),(6,95,26),30); return []
    return krok
def okno_sterowni(g,y=-26):
    dk=MT['grafit']; bi=MT['biel']; [bryla(g,dk,sorted_ccw([(x-.12,4.6),(x+.12,4.6),(x*1.06+.12,13),(x*1.06-.12,13)]),y-.2,y+.1) for x in(-9,-4.6,4.6,9)]; g.box(bi,-16,y-.5,3.4,32,1.0,1.5); g.box(dk,-16,y-.55,4.86,32,1.1,.12); g.box(MT['swiatlo'],-16,y-.56,4.4,32,.03,.05); g.box(bi,-16,y-.4,11.2,32,.9,4); g.box(MT['grafit'],-16,-46,3.9,32,20.2,.1)
def zaloga(g,alarm=0):
    """trzy rzędy stanowisk i zespół widziany od tyłu"""
    n=0
    for r,(y,z) in enumerate(((-28.6,4.0),(-31.6,4.45),(-34.9,4.95))):
        if r: g.box(MT['bielc'],-14,y-1.9,3.9,28,3.1,z-3.9); g.box(MT['swiatlo'],-14,y+1.19,z-.1,28,.03,.05)
        for k,x in enumerate((-10.2,-5.6,2.4,7) if r!=1 else (-8.4,-3.9,.6,5.1)):
            pulpit(g,x,y,z,3.4,n+r*7); 
            for q in(.9,2.5):
                n+=1
                if (n*5+r)%7 in(1,): continue
                stoi=(n%4==0) or alarm and n%3!=1; osoba(g,x+q,y-.62 if not stoi else y-.75,z,.12*sin(n*2.3),not stoi,n,1+.03*sin(n*1.7))
    osoba(g,-.55,-37.3,4.95,-.1,0,7,1.05); osoba(g,1.15,-37.0,4.95,.14,0,2,.97)
def S2(smp,w,h,alarm=0):
    """sterownia: zespół patrzy przez okno na komorę skoku"""
    s=rok2052(smp,w,h,(40,130,.92)); g=Geo(); hala(g); brama(g); okno_sterowni(g); zaloga(g,alarm); zyrandol(g,(-7.6,-6,15.5),1.35,0); zyrandol(g,(7.6,-6,15.5),1.35,0)
    for x,t in((-6.8,'NIBIRU'),(6.8,'2052')):   # ekrany nad oknem
        pln(g,MT['grafit'],x-3.2,-26.6,9.0,6.4,2.5,.3,.1); g.box(MT['ekran2'],x-2.9,-26.73,9.25,5.8,.02,.03)
    if not alarm: osoba(g,-2.9,1.4,.48,.4,0,5); osoba(g,3.0,1.0,.48,-.5,0,8)
    g.out()
    if alarm: a,b=sun((.35,.75,-.75),1.0),sun((-.7,.3,-.4),.35); sky(.3,.16)
    else: a,b=jasne_slonca()
    for x,t in((-6.8,'SKOK 27' if not alarm else 'BRAK SYGNAŁU'),(6.8,'CEL: NIBIRU' if not alarm else 'CEL: ???')): text(t,MT['ekran'] if not alarm else MT['alarm'],(x,-26.75,10.3),.95 if len(t)<12 else .72)
    AL=[point((x,-24,10),0,(1,.03,.08)) for x in(-9,9)]+[point((0,-1,6),0,(1,.03,.08))] if alarm else []
    def krok(f):
        t=f/24
        if alarm:
            u=f/108; widok((.1,-43.2+1.2*u,7.15),(0,0,5.4),31); k=max(0,sin(t*2*pi*.95))**.6
            for o in AL: o.data.energy=9000*k
            pr=wir_bramy(t,.0,.6+.5*(1-math.exp(-t)))
            return pr
        u=f/120; widok((1.6-1.5*zw(u),-45+4.6*zw(u),8.2-.7*u),(0,0,5.7),29); return wir_bramy(t,.0,t*.5)
    return krok
def S8(smp,w,h): return S2(smp,w,h,1)
def S3(smp,w,h):
    """komputer kwantowy z bliska"""
    s=rok2052(smp,w,h,(9,46,.9)); g=Geo(); zyrandol(g,(0,0,6),1,1); m0=g.m
    for x,y,z in((-5.6,7,6.8),(5.8,9,7.4),(-1.5,15,8)): zyrandol(g,(x,y,z),1,0)
    hala(g); g.out(); jasne_slonca((.6,.62,-.5),(-.8,.35,-.2),3.4,1.6); L=point((0,-.4,1.2),30,(.1,.5,1))
    def krok(f):
        u=f/90; a=-.5+.55*u; z=4.9-3.6*zw(u); r=4.6-1.1*u; widok((sin(a)*r,-cos(a)*r,z-.55),(0,0,z-.05+.12*u),33); t=f/24
        g=Geo(); R=random.Random(1)   # impulsy biegnące w dół
        for i in range(14): q=((t*.9+R.random())%1); zz=6-5.6*q; b=R.uniform(0,2*pi); rr=1.45*(1-q*.62)*.66; g.rod(MT['cyanj'],(cos(b)*rr,sin(b)*rr,zz),(cos(b)*rr,sin(b)*rr,zz-.22),.03,6)
        return g.out()
    return krok
def komora(smp,w,h,fog=(26,90,.95)):
    s=rok2052(smp,w,h,fog); g=Geo(); hala(g); brama(g); zyrandol(g,(-7.6,3,15.5),1.2,0); zyrandol(g,(7.6,3,15.5),1.2,0); return s,g
def S4(smp,w,h):
    """NOCK idzie pomostem ku bramie"""
    s,g=komora(smp,w,h); [osoba(g,x,y,.3,k,0,i) for i,(x,y,k) in enumerate(((-2.5,-9.5,-1.2),(2.4,-7.2,1.3),(-2.7,-4.4,-1.3),(3.1,-3.6,1.0)))]; [g.box(MT['bielc'],q*2.7-.9,-12,-.6,1.8,10,.9) for q in(-1,1)]; g.out(); jasne_slonca()
    ob,ME=obsada('aI4',M.Translation((0,-8.6,.49))@M.Rotation(pi/2,4,'Z'))
    def krok(f):
        u=f/108; y=-8.6+ME[f]['x']; widok((.95-.5*u,y-4.1+.5*u,1.0),(-.12,y+4,2.15+.1*u),30); ob.klatka(f); swiatlo_postaci(kat_kamery()); return wir_bramy(f/24,.03,f/24*.7)
    return krok
def S5(smp,w,h):
    """twarz: podnosi wzrok, okulary łapią światło bramy"""
    s,g=komora(smp,w,h,(5,40,.95)); g.out(); jasne_slonca(); ob,ME=obsada('aI5',M.Translation((0,-4,.64))@M.Rotation(-pi/2+.5,4,'Z'))
    def krok(f):
        u=f/60; hd=M.Translation((0,-4,.64))@M.Rotation(-pi/2+.5,4,'Z')@V(ME[f]['hd']); widok(hd+V((.12-.12*u,-1.62+.22*u,-.04)),hd+V((.13-.03*u,0,.05)),50); ob.klatka(f); swiatlo_postaci(kat_kamery()-.15); return wir_bramy(f/24,.03,f/24)
    return krok
def S7(smp,w,h):
    """odliczanie: brama się rozpędza, NOCK stoi na podeście"""
    s,g=komora(smp,w,h); g.out(); A,B=jasne_slonca(); ob,ME=obsada('aI7',M.Translation((0,0,.645))@M.Rotation(pi/2,4,'Z')); L=point((0,2.4,3.6),0,(.25,.65,1)); K2=point((0,-2.5,3),0,(.25,.65,1))
    def krok(f):
        t=f/24; u=f/170; moc=zw((t-1.4)/4.9)**1.3; widok((.0+.25*sin(t*.4),-11.2+5.6*zw(u)**1.1,1.25-.25*u),(0,3,3.35-.35*u),27+3*u,.012*moc*sin(t*31)); ob.klatka(f); swiatlo_postaci(kat_kamery()); L.data.energy=900*moc**2; A.data.energy=3.6*(1-.72*moc); B.data.energy=1.5*(1-.7*moc)
        return wir_bramy(t,moc,.35*t*t*.55+.4*t)+dysk(moc)
    return krok
def S6(smp,w,h):
    """planeta Nibiru i obracająca się stacja"""
    FOG.update(a=9e5,b=9.9e5,c=.5); reset(); materialy(); mat_jasne(); s=setup(w,h,smp); sky(.012,.012); g=Geo(); R=random.Random(8); bi=MT['biel'];bc=MT['bielc'];dk=MT['grafit'];sw=MT['swiatlo'];cy=MT['cyan']
    m,t,o=__import__('kit')._nt('nibiru'); N=t.nodes.new;L=t.links.new; ge=N('ShaderNodeNewGeometry'); d=N('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; d.inputs[1].default_value=V((-.72,-.42,.42)).normalized(); L(ge.outputs['Normal'],d.inputs[0]); r=N('ShaderNodeMapRange'); r.inputs[1].default_value=-.02;r.inputs[2].default_value=.62;r.inputs[3].default_value=.012;r.inputs[4].default_value=.66; L(d.outputs['Value'],r.inputs[0])
    tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.35,.35,4.6); mp.inputs['Rotation'].default_value=(.18,.1,0); L(tc.outputs['Normal'],mp.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.7;n.inputs['Detail'].default_value=7;n.inputs['Distortion'].default_value=1.1; L(mp.outputs[0],n.inputs['Vector']); q=N('ShaderNodeValToRGB'); q.color_ramp.interpolation='CONSTANT'; e=q.color_ramp.elements; e[0].color=(.2,)*3+(1,); e[1].position=.4; e[1].color=(.42,)*3+(1,)
    for p,c in((.46,1),(.5,.5),(.54,.16),(.6,.75)): x=e.new(p); x.color=(c,)*3+(1,)
    L(n.outputs[0],q.inputs[0]); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; L(q.outputs[0],mu.inputs[0]); L(r.outputs[0],mu.inputs[1]); em=N('ShaderNodeEmission'); L(mu.outputs[0],em.inputs[1]); L(em.outputs[0],o.inputs[0]); MT['nibiru']=m
    me=D.meshes.new('n'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=160,v_segments=90,radius=120); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); P=obj('n',me,m); P.location=(78,300,-66)
    # pierścienie planety z cieniem
    for r0,r1,a in((158,170,.5),(173,196,.85),(199,203,.3),(207,226,.62)):
        NN=200; gg=Geo(); gg.m=M.Translation((78,300,-66))@M.Rotation(.36,4,'Y')@M.Rotation(-.17,4,'X'); mt=emit(f'pr{r0}',a,1,0); mc=emit('prc',.02,1,0); sd=V((-.72,-.42,.42)).normalized()
        for k in range(NN):
            a0,a1=2*pi*k/NN,2*pi*(k+1)/NN; c=gg.m.to_3x3()@V((cos(a0)*(r0+r1)/2,sin(a0)*(r0+r1)/2,0)); along=c.dot(sd); cien=along<0 and (c-sd*along).length<120; gg.add(mc if cien else mt,[(cos(q_)*r_,sin(q_)*r_,0) for q_,r_ in((a0,r0),(a1,r0),(a1,r1),(a0,r1))],[(0,1,2,3)])
        gg.out()
    for k in range(700): v=V((R.gauss(0,1),abs(R.gauss(0,1))+.25,R.gauss(0,1))).normalized()*860; z=R.choice((.5,.5,.8,1.4)); g.add(emit(f'gw{k%3}',(1,.7,.4)[k%3],1,0),[v+V((z,0,0)),v+V((0,0,z)),v+V((-z,0,0)),v+V((0,0,-z))],[(0,1,2,3)])
    kk=Geo(); kula(kk,fakelit('ksn',(-.72,-.42,.42),.9,.03),(-150,420,96),15,n=36,k=20); kk.out(); g.out()
    # stacja: dwa koła, oś, panele, dok
    st=Geo()
    for z,r in((-2.1,9),(2.1,9)):
        N_=48
        for k in range(N_):
            a,b=2*pi*k/N_,2*pi*(k+1)/N_; p,q_=V((cos(a)*r,sin(a)*r,z)),V((cos(b)*r,sin(b)*r,z)); st.rod(bi if k%4 else bc,p,q_,.85,10); 
            if k%2: st.rod(sw,V((cos(a)*(r+.86),sin(a)*(r+.86),z)),V((cos(a+.09)*(r+.86),sin(a+.09)*(r+.86),z)),.12,5)
            if k%12==0: st.rod(dk,p,V((cos(a+.05)*r,sin(a+.05)*r,z)),1.12,12)
        for k in range(4): a=pi*k/2+.2; st.rod(bi,(0,0,z),(cos(a)*r,sin(a)*r,z),.42,10); st.rod(dk,(cos(a)*4,sin(a)*4,z),(cos(a)*4.6,sin(a)*4.6,z),.6,10)
    st.rod(bi,(0,0,-7),(0,0,7),1.5,24); [st.rod(dk,(0,0,z),(0,0,z+.35),1.62,24) for z in(-6,-3.8,-.2,3.4,5.6)]; st.rod(bc,(0,0,7),(0,0,8.4),1.5,24,.7); st.rod(cy,(0,0,8.4),(0,0,8.6),.66,20); st.rod(dk,(0,0,-7),(0,0,-12),.35,10); st.rod(cy,(0,0,-6.9),(0,0,-6.6),1.56,24)
    S=st.out(); pn=Geo()
    for q_ in(-1,1):
        pn.rod(bc,(0,0,-10.5),(q_*17,0,-10.5),.16,8)
        for k in range(4): pn.box(toon('panele',.1,spec=.3),q_*(4.2+k*3.4)-1.5,-.06,-13.6,3.0,.12,6.2); [pn.box(MT['bielc'],q_*(4.2+k*3.4)-1.5,-.09,-13.6+j*1.24,3.0,.03,.05) for j in range(6)]
    Pn=pn.out(); C=M.Translation((-9,52,3))@M.Rotation(.5,4,'Z')@M.Rotation(1.12,4,'X')@M.Rotation(.22,4,'Y'); sun((.72,.42,-.42),3.6)
    for o in Pn: o.matrix_world=C
    def krok(f):
        t=f/24; u=f/120
        for o in S: o.matrix_world=C@M.Rotation(t*.26,4,'Z')
        widok((-2.5+4*u,3*u,1.2),(2.5+3.5*u,60,1.6-1.2*u),32); P.rotation_euler=(0,0,t*.012); return []
    return krok
# ------------------------------------------------------------------ rok 2057
WYS=[('ORG',-46,0),('SP',4,.6),('ZAR',52,.2)]
def znak(g,m,k,c,r,y):
    """znaki frakcji: fedora, tarcza, oko z promieniami"""
    x,z=c; L=lambda P:bryla(g,m,sorted_ccw([(x+a*r,z+b*r) for a,b in P]),y-.1,y)
    if k=='ORG': L([(-1.1,-.28),(1.1,-.28),(1.0,-.1),(-1.0,-.1)]); L([(-.62,-.02),(.62,-.02),(.52,.62),(.2,.52),(-.2,.52),(-.52,.62)])
    elif k=='SP': [L(P) for P in([(-.8,.8),(-.08,.8),(-.08,-.86),(-.62,-.3),(-.8,.1)],[(.8,.8),(.08,.8),(.08,-.86),(.62,-.3),(.8,.1)])]
    else:
        n=16; [L([(cos(a)*.62,sin(a)*.62),(cos(a+.1)*.95,sin(a+.1)*.95),(cos(a+.2)*.62,sin(a+.2)*.62)]) for a in[2*pi*i/n for i in range(n)]]; g.rod(m,(x,y-.1,z),(x,y,z),r*.34,20); luk(g,m,(x,0,z),r*.46,r*.56,y-.1,y,0,2*pi,30)
def wiezowiec(g,k,x,y,H,B,seed=0):
    """najwyższy budynek frakcji: zwężający się trzon, żebra, pasy okien, iglica łapiąca pioruny"""
    R=random.Random(seed); wm=toon('wiez',.13); wj=toon('wiez2',.42); ok=MT['okno'];ok2=MT['okno2'];cy=MT['cyan'];dk=MT['ciemny']; pp=[(1,0),(.92,.42),(.74,.72),(.5,.9),(.3,1)] if k=='ORG' else [(1.1,0),(1.1,.5),(.8,.52),(.8,.86),(.55,.88),(.55,1)] if k=='SP' else [(.8,0),(.62,.3),(.74,.62),(1.0,.86),(.62,1)]
    for (a,u),(b,v) in zip(pp,pp[1:]):
        if v-u<.03: g.box(wj,x-B*a,y-B*.5,H*u,2*B*a,B,H*(v-u)); continue
        bryla(g,wm,sorted_ccw([(x-B*a,H*u),(x+B*a,H*u),(x+B*b,H*v),(x-B*b,H*v)]),y-B*.5,y+B*.5); n=int(H*(v-u)/3.1)
        for q in(-1,1): bryla(g,wj,sorted_ccw([(x+q*B*a,H*u),(x+q*B*(a-.13),H*u),(x+q*B*(b-.13),H*v),(x+q*B*b,H*v)]),y-B*.5-.5,y-B*.5+.1)
        bryla(g,wj,sorted_ccw([(x-B*a*.09,H*u),(x+B*a*.09,H*u),(x+B*b*.09,H*v),(x-B*b*.09,H*v)]),y-B*.5-.7,y-B*.5+.1)
        for i in range(n):
            f_=(i+.5)/n; z=H*(u+(v-u)*f_); bw=B*(a+(b-a)*f_)*.84
            for q in range(10):
                if R.random()<.42 and q not in(4,5): x0=x-bw+q*2*bw/10; g.box(ok if R.random()<.7 else ok2,x0+.12,y-B*.5-.06,z,2*bw/10-.24,.08,1.15)
    g.box(wj,x-B*.42,y-B*.62,H,B*.84,B*.9,2.2); g.box(cy,x-B*.4,y-B*.64,H+.6,B*.8,.05,.8); g.rod(dk,(x,y,H+2),(x,y,H+26),1.1,8,.16); [pierscien(g,wj,(x,y,H+7+i*4),2.2-i*.42,.22,20) for i in range(4)]
    z=H*.66 if k!='SP' else H*.7; r=B*.42; g.box(dk,x-r*1.35,y-B*.5-1.0,z-r*1.25,r*2.7,.6,r*2.5); znak(g,ok,k,(x,z),r,y-B*.5-1.0)
def piorun(g,a,b,seed,r=.5,boki=5):
    R=random.Random(seed); a,b=V(a),V(b); n=15; P=[a]+[a.lerp(b,i/n)+V((R.gauss(0,4.2),R.gauss(0,1),R.gauss(0,1.5))) for i in range(1,n)]+[b]; m=emit('grom',(.86,.97,1),2.2,0); c2=emit('grom2',(.1,.55,1),1.3,0)
    for i,(p,q) in enumerate(zip(P,P[1:])): g.rod(m,p,q,r,5); g.rod(c2,p+V((0,2.5,0)),q+V((0,2.5,0)),r*2.0,5)
    for k in range(boki):
        p=P[R.randint(2,n-3)]; d=V((R.choice((-1,1))*R.uniform(.5,1),0,-R.uniform(.5,1.1)))
        for j in range(R.randint(3,6)): q=p+d*R.uniform(3,6)+V((R.gauss(0,1.8),0,R.gauss(0,1))); g.rod(m,p,q,r*(.55-.08*j),4); p=q
def S13(smp,w,h):
    """trzy najwyższe wieżowce miasta; pioruny trafiają w nie co chwilę"""
    FOG.update(a=70,b=520,c=.25); reset(); materialy(); s=setup(w,h,smp); sky(.24,.05); g=Geo(); R=random.Random(12)
    for k,x,_ in WYS: wiezowiec(g,k,x,150+(10 if k=='SP' else 0),118 if k!='SP' else 128,13.5,ord(k[0]))
    for y,n,hh in((38,18,(8,20)),(66,20,(16,34)),(100,22,(26,50)),(190,26,(30,74)),(240,30,(40,86))):
        for i in range(n):
            ww=R.uniform(7,13); x=(i-n/2)*10.4+R.uniform(-2,2); H_=R.uniform(*hh); g.m=M.Translation((x,y,0)); 
            if y<60: facade(g,R,ww,H_,MT[R.choice(['mur','mur2','mur3'])],.34,ac=False,det=0,fl=2.9)
            else: g.m=M(); wieza(g,R,x,y,ww,10,H_,toon('dal' if y>120 else 'mur3',.22),1.5)
            g.m=M()
    for i in range(16): q=R.uniform(-60,60); z=R.uniform(16,52); y=R.uniform(45,120); g.m=M.Translation((q,y,z))@M.Scale(R.choice((-1,1)),4,V((1,0,0))); (auto(g,-2.2,-.8,.09) if i%2 else furgon(g,-2.3,-.9)); g.m=M()
    g.out(); chm=toon('chmury',.2); ch=Geo()
    for i in range(420):
        x=R.uniform(-300,300); y=R.uniform(170,430); b=R.uniform(13,30); kula(ch,(chm,toon('chmury2',.13),toon('chmury3',.3))[i%3],(x,y,186+abs(x)*.05+R.uniform(-7,22)),b,1.5,1,.55,20,10)
    ch.out(); ksiezyc((-95,420,128),26); S=sun((-.6,.55,-.4),1.9); B=[sun((0,.6,-.8),0) for _ in(0,)]; deszcz(-1,8,700,3,(34,20,22),.2)
    G=[(.35,0),(1.5,2),(2.55,1),(4.1,0),(5.0,2),(5.9,1),(6.5,0)]
    def krok(f):
        t=f/24; u=f/180; widok((-3+6*u,-52+16*zw(u),50+9*u),(2+2*u,150,88+6*zw(u)),24); pada(t,26); g=Geo(); e=0
        for i,(t0,k) in enumerate(G):
            d=t-t0
            if 0<=d<.42 and (d<.12 or d>.2): n,x,_=WYS[k]; y=150+(10 if n=='SP' else 0); H_=(118 if n!='SP' else 128)+26; piorun(g,(x+R.uniform(-1,1)*0+18*sin(i*3),y+8,H_+58),(x,y,H_),i*5+int(d>.2),.55 if d<.12 else .34); e=max(e,1-d*2)
        B[0].data.energy=7*e; S.data.energy=1.9+2.5*e; return g.out()
    return krok
def _miasto57(smp,w,h):
    FOG.update(a=16,b=120,c=.5); reset(); materialy(); s=setup(w,h,smp); sky(.5,.2); ulica(4,-14,60,False); naprzeciw(); ksiezyc((300,12,78),50,7,'x'); return s
LAD=1.43   # chwila uderzenia o ziemię w scenie I10
def S10(smp,w,h):
    """niebo pęka nad ulicą, NOCK spada w deszcz"""
    s=_miasto57(smp,w,h); swiatla(rim=(-.8,.42,-.4),front=(-.75,-.6,-.45),k=.0,env=(-.78,.3,-.5),e=5.0); ob,ME=obsada('aI10'); Q=V((1.2,-2.6,0)); L=point(Q+V((0,0,5.6)),0,(.2,.6,1)); L2=point(Q+V((0,-.3,.4)),0,(.15,.55,1))
    def krok(f):
        t=f/24; u=f/216; ob.klatka(f); pada(t); ot=zw((t-.1)/.35)*(1-zw((t-1.5)/.7)); g=Geo(); C=Q+V((0,0,6.3)); R=random.Random(int(t*12))
        if ot>.02:   # rozdarcie: obręcz w poziomie i wyładowania
            r=1.7*ot; [pierscien(g,MT['cyanj' if i%2 else 'cyan'],C+V((0,0,i*.1)),r*(1-.16*i)+.05*sin(t*30+i),.05-.008*i,36) for i in range(4)]; g.rod(emit('dziura',(.8,.97,1),1.6,0),C+V((0,0,.02)),C+V((0,0,.05)),r*.82,40)
            for i in range(int(16*ot)): a=R.uniform(0,2*pi); luk_pradu(g,MT['cyanj' if i%3 else 'cyan'],C+V((cos(a)*r,sin(a)*r,0)),C+V((cos(a)*r*R.uniform(1.5,3.2),sin(a)*r*R.uniform(1.5,3),R.uniform(-3.4,1.8))),i+int(t*12)*17,.24,8,.025)
        d=t-LAD
        if d>=0:   # fala po ziemi, odłamki światła, potem dogasający krąg
            if d<1.2: [pierscien(g,MT['cyanj' if i else 'cyan'],Q+V((0,0,.02)),(.5+7.5*(1-math.exp(-d*3)))*(1-.12*i),.05*(1-d/1.25)+.004,60) for i in(0,1,2)]
            RR=random.Random(4); a0=1-zw((d-3.4)/2.6)
            for i in range(30):
                a=RR.uniform(0,2*pi); p=Q+V((cos(a)*.7,sin(a)*.7,.012)); 
                for j in range(6): a+=RR.uniform(-.55,.55); n=p+V((cos(a),sin(a),0))*RR.uniform(.15,.42)*min(1,d*6); z=V((-sin(a),cos(a),0))*.018*(1-j/7)*(.15+.85*a0); g.add(MT['cyan'],[p-z,p+z,n+z*.7,n-z*.7],[(0,1,2,3)]); p=n
            if d<1.3:
                for i in range(70):
                    a=RR.uniform(0,2*pi); v=RR.uniform(1.5,6.5); vz=RR.uniform(1,6); p=Q+V((cos(a)*v*d,sin(a)*v*d,vz*d-4.9*d*d+.1)); q=RR.uniform(.02,.07)*(1-d/1.35)
                    if p.z>.01: g.add(MT['okno' if i%3 else 'cyanj'],[p+V((q*2,0,0)),p+V((-q,q,0)),p+V((-q,-q,0)),p+V((0,0,q*1.6))],[(0,1,2),(0,1,3),(1,2,3),(2,0,3)])
        L.data.energy=700*ot; L2.data.energy=(900*math.exp(-d*5)+40*(1-zw((d-2.5)/3))) if d>=0 else 0; ws=.09*math.exp(-max(0,d)*4.5)*(d>=0); e=zw((t-2.2)/6.6)
        widok((-4.9+1.5*e+ws*sin(t*70),-5.3+.7*e,.55+.35*e+ws*cos(t*83)),(3.2-1.5*e,-2.0-.35*e,5.3-4.2*zw((t-.75)/.95)+.1*e),25+5*e); swiatlo_postaci(kat_kamery()); return g.out()
    return krok
def S12(smp,w,h):
    """twarz w deszczu; okulary odczytują kopię pamięci (napisy i hologramy dokłada intro2d.py)"""
    s=_miasto57(smp,w,h); swiatla(rim=(-.8,.42,-.4),front=(-.75,-.6,-.45),k=.0,env=(-.78,.3,-.5),e=5.0); A=M.Translation((1.2,-2.6,0))@M.Rotation(pi+.62,4,'Z'); ob,ME=obsada('aI12',A); h0=A@V(ME[0]['hd']); g=Geo(); g.out(); deszcz(4.6,-1.6,420,8,(8,7,5),.06)
    def krok(f):
        t=f/24; u=f/276; hd=A@V(ME[f]['hd']); ob.klatka(f); pada(t); q=h0.lerp(hd,.9); widok(q+V((-1.95+.35*zw(u),-.62+.1*u,-.03)),q+V((0,.3-.02*u,.0)),62); swiatlo_postaci(kat_kamery()-.1); return []
    return krok
def S14(smp,w,h):
    """frakcje wychodzą na ulicę"""
    s=_miasto57(smp,w,h); swiatla(rim=(.8,-.42,-.4),front=(-.75,-.6,-.45),k=0,env=(-.78,.3,-.5),e=5.0); ob,ME=obsada('aI14',M.Translation((9.5,-2.6,0))); deszcz(5,-2.6,500,8,(14,9,6),.08); g=Geo()
    for x,y,z in((8,-4.5,4.6),(13,-.5,5.8),(18,-4,7)): g.m=M.Translation((x,y,z)); 
    g.m=M()
    def krok(f):
        t=f/24; u=f/168; ob.klatka(f); pada(t); k=zw((f-78)/80); hd=V((9.5,-2.6,0))+V(ME[f]['hd'])   # na końcu kamera podnosi się do twarzy pod fedorą
        widok((-1.7+.9*u-.75*k,-3.3+.2*u-.12*k,.42+.1*u+.85*k),V((8,-2.45,1.5)).lerp(hd+V((0,.0,.04)),k),30+8*k); swiatlo_postaci(kat_kamery()); return []
    return krok
def S15(smp,w,h):
    """ta sama kamera co w grze: najpierw blisko, na końcu dokładnie pierwszy kadr gry"""
    import tlo   # ta sama scena, z której są kafle g0-g3; dalekie plany dokłada intro2d.py z gry, dlatego tło jest przezroczyste
    s=tlo.glowna(); s.cycles.samples=smp; s.render.resolution_x=w; s.render.resolution_y=h; ob,ME=obsada('aI15')
    deszcz(6,-.6,380,5,(16,8,8),.05); P=rad(7); U=V((0,sin(P),cos(P))); F=V((0,cos(P),-sin(P)))
    def krok(f):
        t=f/24; ob.klatka(f); pada(t*.8+3); k=prz.gl((t-.6)/3.7); H_=math.exp(math.log(2.7)*(1-k)+math.log(830/120)*k)
        z=(265/120)*k+.95*(1-k); x=4+KX*k+.35*(1-k); c=cam((0,0,0),(0,1,0),50); c.data.type='ORTHO'; c.data.sensor_fit='VERTICAL'; c.data.ortho_scale=H_; c.data.clip_end=400; c.location=V((x,0,0))+U*z-F*40; c.rotation_euler=F.to_track_quat('-Z','Y').to_euler(); swiatlo_postaci(0); return []
    return krok
KX=float(os.environ.get('KX','2.9'))   # środek kadru gry na starcie: patrz kamera startu w gra.js
DL=dict(S1=156,S2=120,S3=90,S4=108,S5=60,S6=120,S7=172,S8=108,S10=216,S12=276,S13=180,S14=168,S15=120)
if __name__=='__main__':
    k,o,q=sys.argv[1:4]; w=int(sys.argv[4]) if len(sys.argv)>4 else 1280; os.makedirs(o,exist_ok=True); smp=int(os.environ.get('SMP','4')); a=(list(map(int,q.split(':')))+[1])[:3] if ':' in q else None; fr=list(range(*a)) if a else [int(x) for x in q.split(',')]; fr=[f for f in fr if not os.path.exists(f'{o}/{f:04d}.png')]
    if fr:
        T0=T_(); krok=globals()[k](smp,w,w//2); cam((0,-9,1),(0,0,1)); print('scena',round(T_()-T0,1),flush=True); s=bpy.context.scene
        for f in fr:
            przed=set(D.objects); krok(f); bez_swiatla(); s.render.filepath=f'{o}/{f:04d}.png'; a=T_(); bpy.ops.render.render(write_still=True); print('KL',k,f,round(T_()-a,1),flush=True); U2.czysc(set(D.objects)-przed)
