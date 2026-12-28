"""Ścieżka dźwiękowa intro: muzyka i efekty z syntezy, głosy z katalogu glosy/. Użycie: python3 intro.py wynik.wav
Zapisuje też czasy napisów (NAPISY) do wklejenia w gra/rozdzialy.js."""
import numpy as np,sys,json,subprocess,os; from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
R=48000; T=85.0; N=int(R*T); rg=np.random.default_rng(7); D=os.path.dirname(os.path.abspath(__file__))
mu,fx,gl=[np.zeros((N,2)) for _ in range(3)]; t_=np.arange(N)/R; tau=2*np.pi
def fil(x,a,b=None,o=2):
    k='band' if a and b else 'low' if b else 'high'; return sosfilt(butter(o,[a,b] if k=='band' else (b or a),k,fs=R,output='sos'),x,axis=0)
def put(B,x,at,v=1,pan=0):
    i=int(at*R); 
    if x.ndim==1: x=np.stack([x*np.sqrt((1-pan)/2)*1.41,x*np.sqrt((1+pan)/2)*1.41],1)
    if i<0: x=x[-i:]; i=0
    n=min(len(x),N-i); 
    if n>0: B[i:i+n]+=x[:n]*v
q=lambda d:np.arange(int(d*R))/R
nt=lambda m:440*2**((m-69)/12)
ob=lambda d,a,r:np.minimum(1,np.minimum(q(d)/a,(d-q(d))/r)).clip(0,1)
szum=lambda d:rg.normal(size=int(d*R))
def pog(x,s,m):   # pogłos: szum gasnący wykładniczo
    k=q(s); ir=np.stack([rg.normal(size=len(k)),rg.normal(size=len(k))],1)*np.exp(-k*6.9/s)[:,None]*np.minimum(1,k/.012)[:,None]; ir=fil(ir,180,7000); ir/=np.sqrt((ir**2).sum(0)); return x*(1-m*.4)+np.stack([fftconvolve(x[:,i],ir[:,i])[:len(x)] for i in(0,1)],1)*m
def pad(at,d,nuty,v=.05,a=1.2,r=1.6,jas=1400):
    o=np.zeros((int(d*R),2)); k=q(d)
    for m in nuty:
        for j,de in enumerate((-.07,.0,.06)):
            f=nt(m+de); ph=rg.uniform(0,6); w=sum(np.sin(tau*f*h*k+ph*h)/h**1.25 for h in range(1,9)); o[:,j%2]+=w; o[:,1-j%2]+=w*.45
    put(mu,fil(o,60,jas)*ob(d,a,r)[:,None],at,v)
def dzwon(at,m,v=.1,d=1.6,pan=0,mod=3.5):
    k=q(d); f=nt(m); put(mu,np.sin(tau*f*k+np.sin(tau*f*mod*k)*1.6*np.exp(-k*7))*np.exp(-k*3.4/d*1.6)*np.minimum(1,k/.004),at,v,pan)
def bas(at,m,d=.3,v=.2):
    k=q(d); f=nt(m); x=np.sign(np.sin(tau*f*k))*.5+np.sin(tau*f*k); put(mu,fil(x,None,520)*np.exp(-k*3/d)*np.minimum(1,k/.004),at,v)
def bum(at,v=1,f=72,d=.6,B=None):
    k=q(2.4); put(fx if B is None else B,np.sin(tau*(27*k+(f-27)*.1*(1-np.exp(-k/.1))))*np.exp(-k/d)*np.minimum(1,k/.002)+fil(szum(2.4),None,420)*np.exp(-k/.12)*1.3,at,v)
def werbel(at,v=.3): k=q(.35); put(mu,fil(szum(.35),900,7500)*np.exp(-k/.06)+np.sin(tau*190*k)*np.exp(-k/.05)*.7,at,v)
def syk(at,d,f0,f1,v,p0=0,p1=0,ks=1.5):
    n=int(d*R); x=szum(d); o=np.zeros(n); K=22; u=np.arange(n)/n
    for i in range(K): f=f0*(f1/f0)**(i/(K-1)); o+=fil(x,f*.72,f*1.35)*np.interp(u,[(i-1)/(K-1),i/(K-1),(i+1)/(K-1)],[0,1,0])
    o*=np.sin(np.pi*u)**ks; p=np.linspace(p0,p1,n); put(fx,np.stack([o*np.sqrt((1-p)/2),o*np.sqrt((1+p)/2)],1)*1.41,at,v)
def trzask(at,v=1,d=2.8,pan=0):   # piorun: suchy trzask i przeciągły grzmot
    k=q(.5); put(fx,fil(szum(.5)*(rg.random(int(.5*R))>.6),1200,11000)*np.exp(-k/.07),at,v*.9,pan); k=q(d); m=np.interp(k,np.linspace(0,d,26),np.r_[1,rg.uniform(.25,1,24),0]); put(fx,(fil(szum(d),28,190)*5+fil(szum(d),190,900)*.8)*np.exp(-k*2.6/d)*m*np.minimum(1,k/.01),at+.03,v*.55,pan*.4)
def iskry(at,d,v=.3): k=q(d); put(fx,fil(szum(d)*(rg.random(len(k))>.95)*5+np.sign(np.sin(tau*100*k))*.35*(rg.random(len(k))>.3),900,8000)*ob(d,.02,.1)*np.interp(k,np.linspace(0,d,30),rg.uniform(.1,1,30)),at,v)
def pik(at,f=1800,v=.06,d=.07,pan=0): k=q(d); put(fx,np.sin(tau*f*k)*ob(d,.004,.02),at,v,pan)
# ---- 2052: spokój i zachwyt
pad(0,7,(38,50,57,62,65,69),.05,2.2,1.2,1500); pad(6.2,5.6,(34,46,58,62,65,69),.05); pad(11.2,4.6,(41,53,57,60,64,69),.048); pad(15.1,4.8,(36,48,55,60,64,67),.05,.8); pad(19.4,3.4,(38,50,57,62,64,69),.05,.6)
put(fx,fil(szum(7),200,900)*ob(7,2,1.5),0,.035)   # wiatr w górach
for i,m in enumerate((74,81,77,86,84,81,77,74,76,81,88,86)): dzwon(.9+i*.46,m,.045,2.2,(-1)**i*.5)
for i in range(58):
    a=(62,69,74,77,81,77,74,69) if i<30 else (60,67,72,76,79,76,72,67); dzwon(6.6+i*.155,a[i%8]+(12 if 32<=i<56 and i%3==0 else 0),.026+.012*(i%4==0),.7,((i%5)-2)/3,2.01)
for a in(7.1,8.3,8.42,9.6,10.4,12.3,13.1,13.2): pik(a,rg.choice((1400,1900,2400)),.022,.05,rg.uniform(-.7,.7))
for i in range(9): bum(15.4+i*.5,.10 if i%2 else .16,58,.16,mu)   # krok i serce
for i,a in enumerate((15.5,16.15,16.8,17.45,18.1,18.75,19.4)): k=q(.12); put(fx,fil(szum(.12),300,2600)*np.exp(-k/.02),a,.12,(-1)**i*.2)
syk(19.9,1.2,500,3600,.10)
# ---- Nibiru: szeroko, organowo
pad(21.9,5.8,(26,38,50,57,62,66,69,74),.062,.5,1.0,2600); pad(24.4,3.2,(31,43,55,59,62,67,71),.05,.7,.9,2600); bum(22.25,.5,50,1.0); syk(22.0,2.4,120,500,.35,-.6,.6)
for i,m in enumerate((81,86,90,93)): dzwon(23+i*.7,m,.04,3,(-1)**i*.6)
# ---- odliczanie
S7=27.25; k=q(6.7); u=k/6.7; f=np.cumsum(38*2**(u**1.6*2.6))/R; put(fx,fil(np.sign(np.sin(tau*f))+np.sin(tau*f*2.01)*.5,40,2400)*u**1.7,S7,.13); put(fx,fil(szum(6.7),700,6000)*u**3,S7,.16)
i=0; a=S7+.2
while a<33.85: bas(a,26 if i%4 else 38,.22,.16+.1*(a-S7)/6.7); i+=1; a+=.25 if a<31.3 else .125
pad(27.3,6.7,(38,45,50,57),.05,1,.15,1900); pad(30.2,3.8,(39,51,58,63),.045,1.5,.1,2400)
for a in(30.3,31.3,32.3): bum(a,.55,64,.3); pik(a,880,.12,.16)
for a in np.arange(31.6,33.9,.21): iskry(a,.2,.05+.09*(a-31.6)/2.3)
bum(33.9,1.25,110,1.2); syk(33.55,1.0,5000,160,.9); trzask(33.88,.5)
# ---- tunel i pomyłka
S9=34.42; k=q(6.0)
for h in range(7): u=(k/6*1.5+h/7)%1; put(fx,np.sin(tau*np.cumsum(55*2**(u*5))/R)*np.sin(np.pi*u)**2,S9,.045,(h-3)/4)
put(fx,fil(szum(6),250,3800)*ob(6,.3,.2)*(1+.6*np.sin(tau*(2+k*.8)*k)),S9,.10); pad(S9,3.0,(50,57,62,69,74),.05,.4,.3,3000)
pad(37.1,3.3,(49,56,62,68,75),.055,.08,.2,2600)   # fałszywy akord: tu liczby się rozjechały
for i,a in enumerate((36.9,37.05,37.3,37.75,37.85,38.6,38.7,39.4,39.5,39.6)): k=q(.09); put(fx,np.sign(np.sin(tau*(240+130*(i%4))*k))*ob(.09,.002,.01),a,.13,(-1)**i*.6)
bum(37.1,.7,45,.8); syk(39.5,.95,300,4800,.35)
# ---- pusty podest, alarm
for i in range(5):
    a=40.55+i*1.0526; k=q(.62); put(fx,fil(np.sign(np.sin(tau*(415-60*k)*k)),200,1500)*ob(.62,.05,.25),a,.075)
pad(40.4,4.7,(26,33,38,39),.07,.3,.6,600); bum(40.45,.6,48,1.0)
# ---- 2057: deszcz, rozdarcie, upadek
des=np.stack([fil(szum(T-44.8),1400,9000) for _ in(0,1)],1)*.035+np.stack([fil(szum(T-44.8),180,800) for _ in(0,1)],1)*.05; k=q(T-44.8)[:len(des)]; put(fx,des*np.interp(k,[0,.25,9,10,20.6,21,28,40.2],[0,1,1,.55,.55,.9,.7,.8])[:,None],44.8)
trzask(45.0,.9); iskry(45.0,1.4,.3); syk(45.45,.9,3800,240,.6); bum(46.33,1.5,96,1.1); syk(46.33,1.6,2600,120,.55); iskry(46.6,1.6,.13)
for i,(a,m) in enumerate(((48.4,50),(49.9,53),(51.4,57),(52.6,56))): dzwon(a,m,.13,3.6,0,1.0); dzwon(a,m-12,.12,3.6,0,1.0)
pad(48.2,6,(38,45,50),.04,1.4,1.2,700)
# ---- kopia pamięci
for a in(54.9,55.0,55.1,56.6,57.5,57.6,58.0,59.4,60.6,60.7,62.1,63.2,63.3,64.4): pik(a,rg.choice((1250,1660,2090,2500)),.05,.05,rg.uniform(-.8,.1))
syk(57.7,.7,900,5200,.12,-.5,.2); i=0; a=57.9
while a<65.3: bas(a,(38,38,41,36)[(i//8)%4],.2,.10); i+=1; a+=.25
pad(57.8,7.8,(50,57,60,65),.033,1.2,1,1500)
# ---- trzy wieżowce
S13=65.42
for i,(a,p) in enumerate(((.35,-.6),(1.5,.6),(2.55,0),(4.1,-.6),(5.0,.6),(5.9,0),(6.5,-.6))): trzask(S13+a,.62 if i%3 else .8,2.6,p)
i=0; a=S13
while a<79.75:
    pr=(38,38,34,36)[(int((a-S13)/3.6))%4]; bas(a,pr+(12 if i%8==6 else 0),.2,.15 if a<72.9 else .2); i+=1; a+=.225
pad(S13,3.8,(38,50,57,62,65),.05,.3,.3,1900); pad(69,4.1,(34,46,53,58,62,69),.055,.3,.3,2300)
# ---- pościg
S14=72.92; pad(S14,3.7,(36,48,55,60,63,67),.05,.1,.2,2200); pad(S14+3.6,3.5,(38,50,57,61,64,69),.055,.1,.12,2800)
for i in range(31):
    a=S14+i*.225
    if a>79.7: break
    if i%4 in(0,) or i%8==3: bum(a,.5,68,.22,mu)
    if i%4==2: werbel(a,.2)
    k=q(.06); put(mu,fil(szum(.06),5000,14000)*np.exp(-k/.014),a,.05,.3)
for a in np.arange(73.2,79.6,.6): k=q(.2); put(fx,fil(szum(.2),120,1500)*np.exp(-k/.04),a,.22,rg.uniform(-.5,.5))
bum(79.92,1.0,60,1.0); syk(79.6,.6,5000,200,.4)
# ---- wejście w grę: deszcz, kapanie i cisza po burzy
for a in np.arange(80.4,84.9,.31): k=q(.05); f=rg.uniform(900,2400); put(fx,np.sin(tau*f*k*(1+k*6))*np.exp(-k/.012),a+rg.uniform(0,.2),.05,rg.uniform(-.7,.7))
pad(82.6,2.4,(38,45,50),.035,.8,.3,700); dzwon(83.05,62,.05,1.8); dzwon(83.05,57,.05,1.8)
# ---- głosy
def wczytaj(n): b=subprocess.run(['ffmpeg','-loglevel','error','-i',f'{D}/glosy/{n}.flac','-f','f32le','-ac','1','-ar',str(R),'-'],capture_output=True).stdout; x=np.frombuffer(b,np.float32).astype(float); a=np.sqrt((x[np.abs(x)>.02]**2).mean()); return x/a*.115
PL=[('l1',1.1,'L'),('l2',6.9,'L'),('l3',15.7,'L'),('l4',22.6,'L'),('l5',27.6,'L'),('c3',30.3,'K'),('c2',31.3,'K'),('c1',32.3,'K'),('c0',33.25,'K'),('l6',35.7,'L'),('l7',41.0,'L'),('l8',49.0,'L'),('l9',53.9,'L'),('b1',58.05,'B'),('b2',65.8,'B'),('b3',73.15,'B'),('n1',80.95,'N')]
TX={'l1':'Rok 2052. Ośrodek badawczy, gdzieś na Ziemi.','l2':'Dzięki splątaniu kwantowemu człowiek może zniknąć tutaj i w tej samej chwili pojawić się na drugim końcu kosmosu.','l3':'Dziś kolej na najlepszego z nich. Nazywa się NOCK.','l4':'Cel: stacja orbitalna, krążąca wokół planety Nibiru.','l5':'Wszystko jest dopięte na ostatni guzik.','c3':'Trzy…','c2':'Dwa…','c1':'Jeden…','c0':'Skok!','l6':'I wtedy komputery kwantowe się pomyliły. O włos.','l7':'Wysłaliśmy naszego człowieka nie tam, gdzie trzeba.','l8':'Rok 2057. Inna rzeczywistość.','l9':'Ale NOCK to zawodowiec. Wie, co robić, gdy coś pójdzie nie tak.','b1':'Kopia pamięci odszyfrowana. Nazywasz się NOCK. Jesteś skoczkiem. Skok na stację Nibiru się nie udał.','b2':'Żeby wrócić, potrzebujesz ogromnej energii. Złap piorun na dachu jednego z trzech najwyższych wieżowców.','b3':'Miasto już wie, że tu jesteś. Nie daj się złapać. Nikt stąd nie może trafić do naszego świata.','n1':'NOCK: Ups! Nie tędy droga.'}
cz=np.zeros(N); NAP=[]
for n,a,w in PL:
    x=wczytaj(n); d=len(x)/R
    if w=='L': y=np.stack([x,x],1); y=fil(y,70)+fil(y,None,220)*.35
    elif w=='K': y=fil(x,350,4200)*1.25; e=np.zeros(len(y)+int(.6*R)); e[:len(y)]=y; [e.__setitem__(slice(int(s*R),int(s*R)+len(y)),e[int(s*R):int(s*R)+len(y)]+y*g_) for s,g_ in((.11,.28),(.23,.16),(.37,.09))]; y=np.stack([e,e],1)
    elif w=='B': y=fil(x,260,6200); k_=np.arange(len(y))/R; y=y*.9+np.roll(y,int(.011*R))*.45+y*np.sin(tau*62*k_)*.12; y=np.stack([y,np.roll(y,int(.007*R))],1)
    else: y=np.stack([x,x],1)
    put(gl,y,a,1.0); i=int(a*R); cz[max(0,i-int(.12*R)):i+int((d+.1)*R)]=1; NAP.append([round(a-.1,2),round(a+max(d+.35,.85),2),TX[n]])
for a,b in zip(NAP,NAP[1:]): a[1]=min(a[1],round(b[0]-.02,2))
kk=int(.12*R); cz=np.convolve(cz[::100],np.ones(kk//100)/(kk//100),'same').repeat(100)[:N]
gl_=pog(gl,.9,.09); M=pog(mu,3.2,.5)*1.15*(1-.64*cz)[:,None]+pog(fx,1.8,.22)*(1-.6*cz)[:,None]+gl_*1.65
M=fil(M,28); M*=np.interp(t_,[0,.4,T-.45,T],[0,1,1,.35])[:,None]; M=np.tanh(M*1.25)/1.25; M/=max(1,np.abs(M).max()/.93)
x=(M*32767).astype('<i2'); import wave; w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes(x.tobytes()); w.close(); json.dump(NAP,open(sys.argv[1]+'.json','w'),ensure_ascii=False)
rms=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9)
for n,a,w in PL: i=slice(int(a*R),int((a+1.2)*R)); print(n,'głos',round(rms(gl_[i]*1.5),1),'dB, razem',round(rms(M[i]),1))
