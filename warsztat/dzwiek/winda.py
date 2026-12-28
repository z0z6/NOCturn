"""Dźwięk wjazdu na dach (4,5 s): szum windy, wiatr, trzy pioruny. Użycie: python3 winda.py wynik.wav"""
import numpy as np,sys,wave; from scipy.signal import butter,sosfilt
R=48000; T=4.5; N=int(R*T); t=np.arange(N)/R; g=np.random.default_rng(5); tau=2*np.pi
def fl(x,a,b=None): return sosfilt(butter(2,[a,b] if a and b else (b or a),'band' if a and b else 'low' if b else 'high',fs=R,output='sos'),x,axis=0)
M=np.stack([fl(g.normal(size=N),160,700)*(.5+.5*np.sin(tau*.23*t+q)**2) for q in(0,1.2)],1)*.16*(.5+t/T)[:,None]+np.stack([fl(g.normal(size=N),1500,9000) for _ in(0,1)],1)*.04
f=np.cumsum(62+34*t/T)/R; M+=(fl(np.sign(np.sin(tau*f))*.5+np.sin(tau*f*2.01)*.4,None,900)*.09)[:,None]
for a in np.arange(.25,3.9,.42): k=np.arange(int(.09*R))/R; i=int(a*R); M[i:i+len(k)]+=(fl(g.normal(size=len(k)),300,1800)*np.exp(-k/.018)*.10)[:,None]
for a,v,p in((1.0,.5,-.6),(2.5,.6,.5),(3.55,1.1,0)):
    n=N-int(a*R); k=np.arange(n)/R; x=fl(g.normal(size=n)*(g.random(n)>.6),1200,11000)*np.exp(-k/.07)*.9+(fl(g.normal(size=n),28,190)*5+fl(g.normal(size=n),190,900)*.8)*np.exp(-k*1.1)*np.minimum(1,k/.03)*.5; M[-n:]+=np.stack([x*np.sqrt((1-p)/2),x*np.sqrt((1+p)/2)],1)*v*1.2
M*=np.interp(t,[0,.25,T-.35,T],[0,1,1,0])[:,None]; M=np.tanh(M*1.3); M*=.8/np.abs(M).max(); w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((M*32767).astype('<i2').tobytes()); w.close()
