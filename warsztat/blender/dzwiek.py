"""Dźwięk filmu z syntezy, zgrany z klatkami"""
import numpy as np, wave
from scipy.signal import butter,sosfilt
R=48000; T=13.0; N=int(R*T); t=np.arange(N)/R; rg=np.random.default_rng(4); L=np.zeros((N,2))
def fl(x,a,b,k='band',o=2): return sosfilt(butter(o,[a,b] if k=='band' else a,k,fs=R,output='sos'),x)
def put(x,at,v=1,pan=0):
    i=int(at*R); n=min(len(x),N-i); L[i:i+n,0]+=x[:n]*v*np.sqrt((1-pan)/2)*1.4; L[i:i+n,1]+=x[:n]*v*np.sqrt((1+pan)/2)*1.4
def env(n,a,d): q=np.arange(n)/R; return np.minimum(1,q/a)*np.exp(-q/d)
C,B=66/24,82/24; A0=C+B; END=A0+124/24
def film(ta): return A0+(ta if ta<3 else 3+(ta-3)/.16)   # czas akcji -> czas filmu
# deszcz, stłumiony w zwolnieniu
r=np.stack([fl(rg.normal(size=N),1500,9000) for _ in(0,1)],1)*.05; lo=np.stack([fl(rg.normal(size=N),200,900) for _ in(0,1)],1)*.06
g=np.interp(t,[0,.3,film(2.9),film(3.0)+.12,END-.45,END,END+.3,T],[0,1,1,.12,.2,1,.25,0])[:,None]; L+=r*g+lo*np.interp(t,[0,.3,END,END+.4,T],[0,1,1,.3,0])[:,None]
for k in range(70):   # krople
    n=int(.05*R); f=rg.uniform(900,2600); put(np.sin(2*np.pi*f*np.arange(n)/R*(1+.4*np.arange(n)/n))*env(n,.001,.012),rg.uniform(.1,A0+2.5),rg.uniform(.02,.07),rg.uniform(-.8,.8))
# dron
for f,v in((41.2,.2),(41.6,.17),(61.8,.09),(82.4,.05)): 
    x=fl(np.sign(np.sin(2*np.pi*f*t))*.6,170,0,'low'); L+=(x*v*np.interp(t,[0,1.5,C,C+1.2,A0,film(2.9),film(3),END-.3,END+.4,T],[0,.7,1,1.2,.8,1.3,.4,.9,1,0]))[:,None]
def bum(at,v=1,f=70,d=.45): n=int(1.6*R); q=np.arange(n)/R; put(np.sin(2*np.pi*(26*q+(f-26)*.09*(1-np.exp(-q/.09))))*env(n,.002,d)+fl(rg.normal(size=n),500,0,'low')*env(n,.001,.12)*1.4,at,v)
def swist(at,d,f0,f1,v,p0=0,p1=0):
    n=int(d*R); x=rg.normal(size=n); o=np.zeros(n); k=24
    for i in range(k):
        f=f0*(f1/f0)**(i/(k-1)); w=np.interp(np.arange(n)/n,[(i-1)/(k-1),i/(k-1),(i+1)/(k-1)],[0,1,0]); o+=fl(x,f*.7,f*1.35)*w
    o*=np.sin(np.pi*np.linspace(0,1,n))**1.5; i=int(at*R); n=min(n,N-i); p=np.linspace(p0,p1,n); L[i:i+n,0]+=o[:n]*v*np.sqrt((1-p)/2); L[i:i+n,1]+=o[:n]*v*np.sqrt((1+p)/2)
def stal(at,v,b=2100,d=.7):
    n=int(1.8*R); q=np.arange(n)/R; put(sum(np.sin(2*np.pi*b*m*q+m)*np.exp(-q/(d/(1+i*.5)))*a for i,(m,a) in enumerate(((1,1),(1.51,.6),(2.27,.5),(2.94,.32),(4.1,.2))))*np.minimum(1,q/.002),at,v)
def iskra(at,d,v):
    n=int(d*R); q=np.arange(n)/R; put(fl(rg.normal(size=n)*(rg.random(n)>.92)*4+np.sign(np.sin(2*np.pi*100*q))*.5,700,7000)*env(n,.002,d*.4),at,v)
for a,v in((.35,.28),(.55,.2),(1.2,.32),(1.4,.24)): bum(a,v,55,.12)     # serce
iskra(1.72,.45,.6); iskra(2.28,.4,.8); swist(2.2,.6,300,5200,.8)
bum(C,.8,80,.6); 
for k in range(6): n=int(.07*R); put(fl(rg.normal(size=n),180,700)*env(n,.002,.018),C+.35+k*.52,.6,.4)
swist(C+1.02,.3,900,6500,1.1); stal(C+1.16,.16); stal(C+1.21,.13,1580); iskra(C+1.15,.5,.5)
for q in range(6,14):
    ta=((q-.3)/2*.7333-2.215)/1.41
    if 0<ta<1.98: n=int(.12*R); put(fl(rg.normal(size=n),120,520)*env(n,.002,.03)*1.6+fl(rg.normal(size=n),2200,6000)*env(n,.002,.02)*.5,A0+ta,.9,-.15)
n=int(.2*R); put(fl(rg.normal(size=n),70,300)*env(n,.002,.05)*2,A0+2.875,1.0)
swist(A0+1.98,.4,350,1500,.7); swist(A0+2.6,.38,500,6800,2.0,-.4,.4); stal(film(2.99),.2,2450,.5); bum(film(3.0),1.5,95,.7); iskra(film(3.0),.7,.8)
for k in range(46): # odłamki w zwolnionym tempie
    n=int(.5*R); f=rg.uniform(2400,7600); q=np.arange(n)/R; put(np.sin(2*np.pi*f*q)*np.exp(-q/rg.uniform(.04,.16)),film(3.0)+rg.gamma(1.6,.35),rg.uniform(.015,.05),rg.uniform(-.9,.9))
swist(END-.75,.75,200,4200,1.0); bum(END,1.6,85,.9); stal(END,.1,1180,1.0)
# pogłos
ir=rg.normal(size=(int(1.4*R),2))*np.exp(-np.arange(int(1.4*R))/R/.33)[:,None]; w=np.stack([np.fft.irfft(np.fft.rfft(L[:,c],2*N)*np.fft.rfft(ir[:,c],2*N))[:N] for c in(0,1)],1); w*=.16*np.abs(L).max()/np.abs(w).max()*1.6; L+=w
L=np.tanh(L/np.abs(L).max()*2.1); L*=.89/np.abs(L).max(); L*=np.interp(t,[0,.05,T-.5,T],[0,1,1,0])[:,None]
w=wave.open('dzwiek.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((L*32767).astype('<i2').tobytes()); w.close(); print('ok',np.sqrt((L**2).mean()))
