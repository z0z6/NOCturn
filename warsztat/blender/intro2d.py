"""Montaż intro: klatki z intro.py, tunel skoku, grafika w okularach, gradacja i dźwięk → film.mp4
Użycie: python3 intro2d.py KATALOG_KLATEK dzwiek.wav wynik.mp4 [podglad.jpg klatka,klatka,...]"""
import cv2,numpy as np,sys,subprocess,os,math,glob; from post import post; from pak import lut
from PIL import Image,ImageDraw,ImageFont; from fontTools.ttLib import TTFont
KAT=sys.argv[1]; W,H=1600,800; FO=os.environ.get('CZCIONKI','/tmp/font'); sin,cos,pi=math.sin,math.cos,math.pi
zw=lambda u:(lambda x:x*x*(3-2*x))(min(1,max(0,u)))
# kolejność: (ujęcie, klatek, przenikanie z poprzednim)
PLAN=[('S1',156,0),('S2',120,8),('S3',90,6),('S4',108,8),('S5',60,0),('S6',120,0),('S7',172,0),('S9',144,0),('S8',108,0),('S10',216,0),('S12',276,0),('S13',180,0),('S14',168,0),('S15',120,0)]
CO2={'S1','S2','S3','S6'}   # liczone co drugą klatkę, brakujące powstają z przepływu optycznego
CY=(255,210,0); CJ=(255,251,217); RE=(64,18,255); BI=(255,255,255)
_f={}
def tekst(im,t,x,y,s,c=BI,f='BS',kot='l',al=1.0,odst=0):
    """napis czcionkami gry; litery ąęł… są w drugim pliku; kot: l, m, p"""
    if al<=0: return 0
    if f not in _f: _f[f]=[(TTFont(f'{FO}/{f}-{n}.ttf').getBestCmap(),f'{FO}/{f}-{n}.ttf') for n in('latin','latin-ext')]
    def g(z,s):
        k=(f,z,s)
        if k not in _f:
            p=next((q for m,q in _f[f] if ord(z) in m),_f[f][0][1]); F=_f.setdefault((p,s),ImageFont.truetype(p,s)); w=int(F.getlength(z))+1; I=Image.new('L',(w+8,int(s*1.5)),0); ImageDraw.Draw(I).text((4,0),z,font=F,fill=255); _f[k]=(np.array(I),F.getlength(z))
        return _f[k]
    s=int(s); L=[g(z,s) for z in t]; w=sum(a+odst for _,a in L); x-=w/2 if kot=='m' else w if kot=='p' else 0
    for m,a in L:
        X0,Y0=int(round(x))-4,int(y-s*.62); h,b=m.shape; x0,y0,x1,y1=max(0,X0),max(0,Y0),min(W,X0+b),min(H,Y0+h)
        if x1>x0 and y1>y0: v=m[y0-Y0:y1-Y0,x0-X0:x1-X0,None].astype(np.float32)/255*al; r=im[y0:y1,x0:x1]; r[:]=(r*(1-v)+np.array(c,np.float32)*v).astype(np.uint8)
        x+=a+odst
    return w
def lin(im,P,c,g=2,al=1): cv2.polylines(im,[(np.array(P)*8).astype(np.int32)],False,tuple(int(v*al) for v in c),g,cv2.LINE_AA,3)
def kolo(im,x,y,r,c,g=2,a0=0,a1=360,al=1): cv2.ellipse(im,(int(x*8),int(y*8)),(int(r*8),int(r*8)),0,a0,a1,tuple(int(v*al) for v in c),g,cv2.LINE_AA,3)
def naloz(a,w,moc=1.0,cien=.0):
    """warstwa świetlna na czarnym tle: dodaje się do obrazu razem z poświatą"""
    if cien: m=cv2.GaussianBlur((w.max(2)>8).astype(np.float32),(0,0),22)[...,None]; a=(a*(1-np.clip(m*1.6,0,1)*cien)).astype(np.uint8)
    s=cv2.resize(w,(W//4,H//4),interpolation=cv2.INTER_AREA); s=cv2.resize(cv2.GaussianBlur(s,(0,0),5),(W,H)); return cv2.add(cv2.add(a,cv2.convertScaleAbs(w,alpha=moc)),cv2.convertScaleAbs(s,alpha=.55*moc))
rz=lambda *k:(lambda v:v-math.floor(v))(sin(sum(q*w for q,w in zip(k,(127.1,311.7,74.7,19.3))))*43758.5453)
# ---------------------------------------------------------------- tunel
yy,xx=np.mgrid[0:H//2,0:W//2].astype(np.float32); 
def tunel(f):
    t=f/24; bl=zw((t-2.55)/.25); cx=W/4+30*sin(t*1.7)+bl*18*sin(t*23); cy=H/4+16*cos(t*2.1)+bl*10*cos(t*31); dx,dy=xx-cx,yy-cy; r=np.sqrt(dx*dx+dy*dy)+1e-3; a=np.arctan2(dy,dx)+.5*np.log(r)*.6+t*.35
    z=90/r+t*5.2; o=np.zeros((H//2,W//2,3),np.float32); ia=a*(64/(2*pi)); 
    for k,(gest,v) in enumerate(((64,1.0),(150,1.7),(28,.6))):
        q=np.floor(a*gest/(2*pi)); los=np.modf(np.abs(np.sin(q*12.9898+k*78.2))*43758.5453)[0]; u=np.modf(np.abs(z*v*.5+los*7))[0]; w=np.modf(np.abs(a*gest/(2*pi)))[0]; pas=np.clip(1-np.abs(w-.5)*2.6,0,1); smu=np.clip((u-.45)/.55,0,1)**2*pas*(los>.35)
        c=np.where((los*10%1)[...,None]<.45,np.array((255,190,10),np.float32),np.array((255,248,235),np.float32)); c=np.where(((los*31%1)<bl*.55)[...,None],np.array((50,10,255),np.float32),c); o+=smu[...,None]*c*(.75,.5,.9)[k]
    pier=np.clip(1-np.abs(np.modf(z*.8)[0]-.5)*16,0,1)*np.clip(r/120,0,1); o+=pier[...,None]*np.array((200,160,60),np.float32)*.5
    sr=np.clip(1-r/(34+26*sin(t*3)**2+120*zw((t-5.3)/.7)),0,1)**1.4; o+=sr[...,None]*255*1.5; o*=np.clip(.35+r/150,0,1.25)[...,None]+sr[...,None]; o=np.clip(o,0,255).astype(np.uint8)
    if bl>0: d=int(2+3*bl*abs(sin(t*19))); o=np.dstack([np.roll(o[...,0],d,1),o[...,1],np.roll(o[...,2],-d,1)])
    im=cv2.resize(o,(W,H),interpolation=cv2.INTER_CUBIC); w=np.zeros_like(im)
    # rok na liczniku: 2052 → drży → 2057
    rok='2052' if t<2.6 else ''.join(z_ if rz(i,int(t*16))>.5*bl*(t<3.9) else str(int(rz(i,int(t*16),3)*10)) for i,z_ in enumerate('2057')); c=CJ if t<2.6 else RE; sk=1+.05*sin(t*40)*bl*(t<4.2)
    al=zw((t-.35)/.4)*(1-zw((t-5.2)/.5)); 
    if al>0:
        im=(im*(1-.45*al*np.exp(-(((np.mgrid[0:H,0:W][1]-W/2)/420.)**2+((np.mgrid[0:H,0:W][0]-H/2)/170.)**2)))[...,None]).astype(np.uint8)
        for q in((-9*bl*rz(1,int(t*24)),0),(0,0)): tekst(w,rok,W/2+q[0],H/2-14,int(250*sk),c,'BS','m',al,6)
        tekst(w,'CEL: STACJA NIBIRU' if t<2.6 else 'BŁĄD OBLICZEŃ: 0,000000001',W/2,H/2+150,46,BI if t<2.6 else RE,'BC','m',al*(1 if t<2.6 or int(t*7)%3 else .25),1)
        for i in range(26): lin(w,[(W/2-420+i*33.6,H/2+196),(W/2-420+i*33.6,H/2+(206 if i%5 else 218))],c,2,al)
    im=naloz(im,w,1)
    if bl:   # zerwane pasy obrazu
        for i in range(int(7*bl*(t<4.6 or rz(int(t*9))>.6))): y=int(rz(i,int(t*14))*H); h=int(8+50*rz(i,int(t*14),2)); im[y:y+h]=np.roll(im[y:y+h],int((rz(i,int(t*14),5)-.5)*220),1)
    u=1-zw(t/.45)
    if u>0: im=cv2.addWeighted(im,1-u,np.full_like(im,255),u,0)
    v=zw((t-5.72)/.2); return (im*(1-v)).astype(np.uint8)
# ---------------------------------------------------------------- okulary: kopia pamięci
def okulary(a,f):
    t=f/24; w=np.zeros_like(a); X0,Y0=92,120; al=zw((t-.7)/.4)*(1-zw((t-11.2)/.25))
    if al<=0: return a
    mig=.25 if .7<t<1.25 and int(t*18)%2 else 1; al*=mig; B=620; h=470*zw((t-.7)/.5)
    P=[(X0,Y0+34),(X0+34,Y0),(X0+B,Y0),(X0+B,Y0+h-34),(X0+B-34,Y0+h),(X0,Y0+h),(X0,Y0+34)]; lin(w,P,CY,3,al*.9)
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(P,np.int32)],255); a=np.where(m[...,None]>0,(a*(1-.66*min(1,al))).astype(np.uint8),a)
    if h<440: return naloz(a,w,1)
    pr=zw((t-1.2)/2.9); tekst(w,'KOPIA PAMIĘCI',X0+30,Y0+52,50,BI,'BS','l',al,1); tekst(w,('ODSZYFROWUJĘ '+str(int(pr*100))+'%') if pr<1 else 'ODCZYTANA',X0+B-28,Y0+54,28,CY,'BC','p',al)
    cv2.rectangle(w,(X0+30,Y0+84),(X0+B-30,Y0+94),tuple(int(v*.3*al) for v in CY),-1); cv2.rectangle(w,(X0+30,Y0+84),(int(X0+30+(B-60)*pr),Y0+94),tuple(int(v*al) for v in CY),-1)
    if t<4.3:   # szum znaków układa się w treść
        for r in range(9):
            for k in range(18):
                if rz(r,k,int(t*10))>.12: tekst(w,'0123456789ABCDEF'[int(rz(r,k,int(t*9),2)*16)],X0+36+k*31,Y0+138+r*36,28,CJ if rz(r,k)>pr else CY,'BC','l',al*(.35+.5*rz(r,k,7))*(1-zw((t-3.9)/.4)))
    b=zw((t-4.25)/.35)*al
    if b>0:
        W0=[('SKOCZEK','NOCK'),('START','ZIEMIA 2052'),('CEL','STACJA NIBIRU')]
        for i,(k,v) in enumerate(W0):
            c=zw((t-4.3-i*.55)/.3)*al
            if c>0: x=X0+30+i*(150 if i<2 else 183); x=X0+30+(0,136,344)[i]; tekst(w,k,x,Y0+132,24,CY,'BC','l',c); tekst(w,v,x,Y0+164,38,BI,'BS','l',c)
        # tor skoku: miał prowadzić do stacji, a odbił w bok
        A=(X0+90,Y0+372); C=(X0+B-96,Y0+262); E=(X0+B-150,Y0+418); u=zw((t-6.0)/1.4); v=zw((t-8.3)/1.0)
        kolo(w,*A,30,BI,3,0,360,zw((t-5.6)/.3)*al); kolo(w,A[0],A[1],30,BI,2,200,340,al*zw((t-5.6)/.3)); lin(w,[(A[0]-26,A[1]-8),(A[0]+26,A[1]-8)],BI,2,al*zw((t-5.6)/.3))
        Q=lambda s,K:((1-s)**2*A[0]+2*s*(1-s)*K[0][0]+s*s*K[1][0],(1-s)**2*A[1]+2*s*(1-s)*K[0][1]+s*s*K[1][1]); K1=((X0+300,Y0+180),C)
        for i in range(30):
            if i/30<u: lin(w,[Q(i/30,K1),Q((i+.55)/30,K1)],CY,3,al*(1-.6*v))
        if u>.9: kolo(w,*C,20,CY,3,0,360,al*(1-.6*v)); kolo(w,*C,32,CY,2,int(t*90)%360,int(t*90)%360+250,al*(1-.6*v))
        if v>0:
            p0=Q(.46,K1); n=24
            for i in range(n):
                if i/n<v: F=lambda s:(p0[0]+(E[0]-p0[0])*s,p0[1]+(E[1]-p0[1])*s**1.5+9*sin(s*22)*(1-s)); lin(w,[F(i/n),F((i+1)/n)],RE,4,al)
            if v>.95: kolo(w,*E,17,RE,3,0,360,al); lin(w,[(E[0]-9,E[1]-9),(E[0]+9,E[1]+9)],RE,3,al); lin(w,[(E[0]+9,E[1]-9),(E[0]-9,E[1]+9)],RE,3,al); tekst(w,'2057',E[0]+30,E[1]-10,46,RE,'BS','l',al*(1 if t>10 or int(t*8)%2 else .3)); tekst(w,'NIEZNANA RZECZYWISTOŚĆ',E[0]-26,E[1]+14,26,RE,'BC','p',al)
    for i in range(int(h/7)): w[Y0+int((i*7+t*30)%h)]=(w[Y0+int((i*7+t*30)%h)]*.72).astype(np.uint8)
    return naloz(a,w,1)
# ---------------------------------------------------------------- trzy wieżowce: znaczniki na iglicach
def rzut(p,cam,cel,ob):
    F=np.array(cel,float)-cam; F/=np.linalg.norm(F); R=np.cross(F,(0,0,1)); R/=np.linalg.norm(R); U=np.cross(R,F); d=np.array(p,float)-cam; k=ob/36*W; return W/2+k*(d@R)/(d@F),H/2-k*(d@U)/(d@F)
def znaczniki(a,f):
    t=f/24; u=f/180; c=np.array((-3+6*u,-52+16*zw(u),50+9*u)); q=(2+2*u,150,88+6*zw(u)); w=np.zeros_like(a)
    for i,(n,x,y,h) in enumerate((('ORGANIZACJA',-46,150,144),('SIŁY PORZĄDKOWE',4,160,154),('ZARZĄDCY',52,150,144))):
        al=zw((t-3.7-i*.42)/.25)
        if al<=0: continue
        X,Y=rzut((x,y,h-4),c,q,24); r=46+60*(1-al); L=14
        for sx in(-1,1):
            for sy in(-1,1): lin(w,[(X+sx*r,Y+sy*(r-L)),(X+sx*r,Y+sy*r),(X+sx*(r-L),Y+sy*r)],CY,3,al)
        tekst(w,n,X,Y-r-26,34,BI,'BS','m',al)
    return naloz(a,w,1,.5)
# ---------------------------------------------------------------- dalekie plany gry za ostatnim ujęciem
gl5=lambda u:(lambda x:x*x*x*(x*(6*x-15)+10))(min(1,max(0,u)))
def dal(f):
    """KAT/dal.png: niebo i dalekie plany z gry w pierwszym kadrze (1600×800); przybliżane tak samo jak kamera w S15"""
    if 'dal' not in _f: _f['dal']=cv2.imread(KAT+'/dal.png')
    k=gl5((f/24-.6)/3.7); h=math.exp(math.log(2.7)*(1-k)+math.log(830/120)*k); z=(265/120)*k+.95*(1-k); x=4+2.9*k+.35*(1-k); q=h/(830/120); s=H/(830/120)
    return cv2.warpAffine(_f['dal'],np.float32([[q,0,W/2+(x-6.9)*s-W/2*q],[0,q,H/2-(z-265/120)*s-H/2*q]]),(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
# ---------------------------------------------------------------- klatki
def wez(k,f):
    p=lambda i:f'{KAT}/f{k}/{i:04d}.png'
    if k=='S12': f-=f%2
    if k in CO2 and f%2:
        a,b=cv2.imread(p(f-1)),cv2.imread(p(f+1))
        if b is None: b=a
        ga,gb=cv2.cvtColor(a,6),cv2.cvtColor(b,6); d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); f1=d.calc(ga,gb,None); f2=d.calc(gb,ga,None); h,w=ga.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32); return cv2.addWeighted(cv2.remap(a,X-f1[...,0]*.5,Y-f1[...,1]*.5,1,borderMode=1),.5,cv2.remap(b,X-f2[...,0]*.5,Y-f2[...,1]*.5,1,borderMode=1),.5,0)
    return cv2.imread(p(f),-1 if k=='S15' else 1)
def klatka(k,f,n,i):
    if k=='S9': return tunel(f)
    a=wez(k,f)
    if a is None: return np.zeros((H,W,3),np.uint8)
    b=post(a[...,:3],i)
    if k=='S15':
        u=zw((f/24-1.0)/3.2); b=cv2.addWeighted(b,1-u,lut(a[...,:3],.87)[...,:3],u,0); m=cv2.resize(a[...,3],(W,H),interpolation=cv2.INTER_CUBIC)[...,None].astype(np.float32)/255; return (cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC)*m+dal(f)*(1-m)).astype(np.uint8)
    b=cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC)
    if k=='S12': b=okulary(b,f)
    if k=='S13': b[:170]=(b[:170]*np.linspace(.22,1,170)[:,None,None]**.8).astype(np.uint8); b=znaczniki(b,f)
    if k=='S7' and f>=158: u=zw((f-158)/11); b=cv2.addWeighted(b,1-u,np.full_like(b,255),u,0)
    if k=='S10' and f<5: b=cv2.addWeighted(b,f/5,np.full_like(b,255),1-f/5,0)
    if k=='S10' and f in(35,36): b=255-b if f==35 else cv2.addWeighted(b,.5,np.full_like(b,255),.5,0)
    if k=='S1' and f<14: b=(b*(f/14)).astype(np.uint8)
    return b
LISTA=[]
for j,(k,n,p) in enumerate(PLAN):
    for f in range(n): LISTA.append((k,f,n,PLAN[j-1] if f<p else None,p))
def zloz(i):
    k,f,n,po,p=LISTA[i]; a=klatka(k,f,n,i)
    if po: a=cv2.addWeighted(klatka(po[0],po[1]-1,po[1],i),1-(f+1)/(p+1),a,(f+1)/(p+1),0)
    return a
if __name__=='__main__':
    if len(sys.argv)>5:
        L=[zloz(int(x)) for x in sys.argv[5].split(',')]; L+=[L[0]*0]*(len(L)%2); cv2.imwrite(sys.argv[4],cv2.resize(np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)]),None,fx=.6,fy=.6,interpolation=3),[1,88]); sys.exit()
    print(len(LISTA)); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i',sys.argv[2],'-c:v','libx264','-crf','27','-preset','medium','-tune','animation','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','hqdn3d=3:2:5:4,scale=out_color_matrix=bt709:out_range=tv','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',sys.argv[3]+'.tmp.mp4'],stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as E:
        for i in range(0,len(LISTA),8):
            for a in E.map(zloz,range(i,min(len(LISTA),i+8))): p.stdin.write(cv2.cvtColor(a,4).tobytes())
    p.stdin.close(); r=p.wait(); print('ffmpeg',r); r==0 and os.replace(sys.argv[3]+'.tmp.mp4',sys.argv[3])
