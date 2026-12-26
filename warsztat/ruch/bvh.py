import numpy as np,glob,re,os
def quat(ax,a): 
    h=a/2; q=np.zeros(a.shape+(4,)); q[...,0]=np.cos(h); q[...,1+ax]=np.sin(h); return q
def mul(a,b):
    w,x,y,z=np.moveaxis(a,-1,0); W,X,Y,Z=np.moveaxis(b,-1,0); return np.stack([w*W-x*X-y*Y-z*Z,w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W],-1)
def inv(q): return q*np.array([1,-1,-1,-1])
def rot(q,v): 
    v=np.broadcast_to(v,q.shape[:-1]+(3,)); u=q[...,1:]; t=2*np.cross(u,v); return v+q[...,:1]*t+np.cross(u,t)
def wczyt(p):
    L=open(p).read().split('\n'); N=[];st=[];i=0;ch=0
    while not L[i].startswith('MOTION'):
        s=L[i].split()
        if s and s[0] in('ROOT','JOINT'): N.append(dict(n=s[1],p=st[-1] if st else -1,off=None,c=None)); st.append(len(N)-1)
        elif s and s[0]=='End': st.append(-9)
        elif s and s[0]=='OFFSET' and st[-1]!=-9: N[st[-1]]['off']=np.array(list(map(float,s[1:4])))
        elif s and s[0]=='CHANNELS': N[st[-1]]['c']=(ch,s[2:]); ch+=int(s[1])
        elif s and s[0]=='}': st.pop() if st else 0
        i+=1
    n=int(L[i+1].split()[1]); D=np.array([list(map(float,l.split())) for l in L[i+3:i+3+n]]); G=[];P=[]
    for k in N:
        c0,cs=k['c']; q=None; t=np.broadcast_to(k['off'],(n,3)).copy()
        if k['p']<0: t=D[:,c0:c0+3].copy()
        for j,c in enumerate(cs):
            if 'rot' in c: r=quat('XYZ'.index(c[0]),np.radians(D[:,c0+j])); q=r if q is None else mul(q,r)
        if k['p']<0: G.append(q);P.append(t)
        else: G.append(mul(G[k['p']],q)); P.append(P[k['p']]+rot(G[k['p']],t))
    # osie: przód x, lewo y, góra z; klatka 0 to poza T
    S=5.6444e-2; G=[q[...,[0,3,1,2]] for q in G]; P=[p[...,[2,0,1]]*S for p in P]
    return {k['n']:(G[i],P[i]) for i,k in enumerate(N)}
import functools
@functools.lru_cache(None)
def clip(a): return wczyt(f'{os.path.dirname(os.path.abspath(__file__))}/nagrania/{a}.bvh')
