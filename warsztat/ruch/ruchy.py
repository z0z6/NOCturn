"""Nagrania ruchu (CMU) -> obroty kości naszego szkieletu, 60 klatek na sekundę"""
import json,numpy as np; from bvh import *
from scipy.interpolate import PchipInterpolator as PC
from scipy.ndimage import gaussian_filter1d as GF
KO=['pel','brz','kla','szy','glo','lob','lra','lpr','ldl','rob','rra','rpr','rdl','lud','lgo','lst','lpa','rud','rgo','rst','rpa']
SR=['Hips','Spine','Spine1','Neck1','Head','LeftShoulder','LeftArm','LeftForeArm','LeftHand','RightShoulder','RightArm','RightForeArm','RightHand','LeftUpLeg','LeftLeg','LeftFoot','LeftToeBase','RightUpLeg','RightLeg','RightFoot','RightToeBase']
PA=[-1,0,1,2,3,2,5,6,7,2,9,10,11,0,13,14,15,0,17,18,19]
h=.995
JT=np.array([[0,0,h],[0,0,h+.1],[0,0,h+.3],[0,0,h+.55],[0,0,h+.68],[0,.04,h+.5],[0,.19,h+.5],[0,.48,h+.5],[0,.75,h+.5],[0,-.04,h+.5],[0,-.19,h+.5],[0,-.48,h+.5],[0,-.75,h+.5],[0,.1,h],[.005,.105,h-.45],[0,.11,h-.91],[.14,.12,h-.935],[0,-.1,h],[.005,-.105,h-.45],[0,-.11,h-.91],[.14,-.12,h-.935]])
TIP=[(4,(0,0,.27),.02),(8,(0,.12,0),.04),(12,(0,-.12,0),.04),(7,(0,0,0),.05),(11,(0,0,0),.05),(0,(-.1,0,0),.03),(2,(-.13,0,.12),.02),(14,(.05,0,0),.05),(18,(.05,0,0),.05),(15,(-.06,0,-.035),.045),(19,(-.06,0,-.035),.045),(16,(.08,0,-.01),.045),(20,(.08,0,-.01),.045)]
def yq(a): return np.array([np.cos(a/2),0,0,np.sin(a/2)])
def norm(q): return q/np.linalg.norm(q,axis=-1,keepdims=True)
def ciag(q):
    q=q.copy()
    for i in range(1,len(q)): s=np.sign((q[i]*q[i-1]).sum(-1)); s[s==0]=1; q[i]*=s[...,None]
    return q
def probka(X,f):
    i=np.clip(np.floor(f).astype(int),0,len(X)-2); u=(f-i)[(...,)+(None,)*(X.ndim-1)]; a,b=X[i],X[i+1]
    if X.shape[-1]==4: s=np.sign((a*b).sum(-1,keepdims=True)); b=b*np.where(s==0,1,s); return norm(a*(1-u)+b*u)
    return a*(1-u)+b*u
def dane(a,lustro=False):
    c=clip(a); Q=np.stack([mul(c[s][0],inv(c[s][0][:1])) for s in SR],1); R=c['Hips'][1].copy(); P={s:c[s][1] for s in SR}
    dol=min(P['LeftToeBase'][0,2],P['RightToeBase'][0,2]); low=np.min([P[s][:,2] for s in SR]+[c['Head'][1][:,2]],0)
    Q=popraw(Q.copy())
    if lustro: ix=[0,1,2,3,4,9,10,11,12,5,6,7,8,17,18,19,20,13,14,15,16]; Q=Q[:,ix]*np.array([1,-1,1,-1]); R=R*np.array([1,-1,1])
    return Q,R,low
_kor={}
def korekta():
    """stopy płasko i głowa prosto: odchyłka odczytana ze spokojnego stania"""
    c=clip('77_02'); d={}
    for i,u in((15,1),(19,1),(16,1),(20,1),(3,.5),(4,.75)):
        q=mul(c[SR[i]][0],inv(c[SR[i]][0][:1]))[300:600]; yw=c['Hips'][0][300:600]; v=rot(q,np.array([1.,0,0])).mean(0); p=np.arctan2(v[2],np.hypot(v[0],v[1])); d[i]=quat(1,np.array(p*u)); print(SR[i],round(np.degrees(p),1))
    return d
def popraw(q):
    if not _kor: _kor.update(korekta())
    for i,k in _kor.items(): q[:,i]=mul(q[:,i],np.broadcast_to(k,q[:,i].shape))
    return q
def fk(Q,hz=0):
    J=np.zeros(Q.shape[:-1]+(3,)); J[:,0]=[0,0,hz]
    for i in range(1,21): J[:,i]=J[:,PA[i]]+rot(Q[:,PA[i]],JT[i]-JT[PA[i]])
    return J
def najn(Q): J=fk(Q); return np.min([ (J[:,b]+rot(Q[:,b],np.array(o)))[:,2]-r for b,o,r in TIP],0)
def petla(a,z0,z1,d0,d1,lu=False):
    Q,R,_=dane(a,lu); best=(9e9,)
    for s in range(z0,z1-d0,2):
        for e in range(s+d0,min(z1,s+d1),2):
            f=lambda i,j:(1-np.abs((Q[i]*Q[j]).sum(-1))).sum(); v=f(s,e)+f(s+6,e+6 if e+6<len(Q) else e)+3*abs(R[s,2]-R[e,2])
            if v<best[0]: best=(v,s,e)
    return best
OUT={}
def mini(a,b):
    """najkrótszy obrót a -> b dla tablic wektorów"""
    a=a/np.linalg.norm(a,axis=-1,keepdims=True); b=b/np.linalg.norm(b,axis=-1,keepdims=True); return norm(np.concatenate([1+(a*b).sum(-1,keepdims=True),np.cross(a,b)],-1))
def pion(q,lean,wzrok):
    """tułów lekko do przodu, broda nisko, wzrok na przeciwniku"""
    q=q.copy()
    if lean:
        for c,u in [(1,.55)]+[(c,1.) for c in range(2,13)]: q[:,c]=mul(quat(1,np.full(len(q),lean*u)),q[:,c])
    if wzrok:
        
        for c,u,zz in((3,.95,-.62),(4,1.,-.55)):   # szyja wysunięta, czoło nisko: patrzy spod byka
            cel=np.array([1.,0,zz*(1 if wzrok>.72 else .6)]); cel/=np.linalg.norm(cel)
            f=rot(q[:,c],np.array([1.,0,0])); m=mini(f,np.broadcast_to(cel,f.shape)); w=wzrok*u; k=np.concatenate([1-w+m[:,:1]*w,m[:,1:]*w],1); q[:,c]=mul(norm(k),q[:,c])
        # głowa bez przechyłu na bok
        up=rot(q[:,4],np.array([0,0,1.])); g=up.copy(); g[:,1]*=1-.7*wzrok; q[:,4]=mul(mini(up,g),q[:,4])
    return q
def przysiad(q,d):
    """biodra niżej, stopy zostają: kolana uginają się w tę samą stronę co w nagraniu"""
    q=q.copy(); J=fk(q); d=np.full(len(q),d) if np.isscalar(d) else krz(d,len(q)) if isinstance(d,list) else d
    for h,k,a in((13,14,15),(17,18,19)):
        H=J[:,h]-np.stack([0*d,0*d,d],1); K,A=J[:,k],J[:,a]; l1=np.linalg.norm(JT[k]-JT[h]); l2=np.linalg.norm(JT[a]-JT[k]); D=A-H; L=np.linalg.norm(D,axis=1); L=np.clip(L,.35,l1+l2-.004); n=D/np.linalg.norm(D,axis=1,keepdims=True)
        p=(K-J[:,h]); p=p-(p*n).sum(1,keepdims=True)*n; fw=rot(q[:,a],np.array([1.,0,0])); fw=fw-(fw*n).sum(1,keepdims=True)*n; p=p+fw*.12; p/=np.linalg.norm(p,axis=1,keepdims=True)
        x=(l1**2-l2**2+L**2)/(2*L); y=np.sqrt(np.maximum(1e-6,l1**2-x**2)); K2=H+n*x[:,None]+p*y[:,None]; A2=H+n*L[:,None]
        q[:,h]=mul(mini(K-J[:,h],K2-H),q[:,h]); q[:,k]=mul(mini(A-K,A2-K2),q[:,k])
    return q
def podkul(q,w,prz=(.16,.02),wys=(-.33,-.4),lok=False):
    """nogi podciągnięte pod tułów: kolana wysoko z przodu, pięty pod biodrami; prz/wys: położenie kostek lewej i prawej względem bioder"""
    q=q.copy(); N=len(q); w=np.clip(krz(w,N),0,1); J=fk(q); fw0=rot(q[:,0],np.array([1.,0,0])); fw0[:,2]*=1 if lok else 0; fw0/=np.linalg.norm(fw0,axis=1,keepdims=True); gora=rot(q[:,0],np.array([0,0,1.])) if lok else np.broadcast_to(np.array([0,0,1.]),(N,3))
    for (h,k,a,t),px,pz in(((13,14,15,16),prz[0],wys[0]),((17,18,19,20),prz[1],wys[1])):
        H,K,A=J[:,h],J[:,k],J[:,a]; l1=np.linalg.norm(JT[k]-JT[h]); l2=np.linalg.norm(JT[a]-JT[k]); T=H+fw0*px+gora*pz; A1=A*(1-w)[:,None]+T*w[:,None]; D=A1-H; L=np.linalg.norm(D,axis=1); L=np.clip(L,.3,l1+l2-.004); n=D/np.linalg.norm(D,axis=1,keepdims=True)
        p0=K-H; p0=p0-(p0*n).sum(1,keepdims=True)*n; p=p0+fw0*(.1+.9*w[:,None])+gora*.35*w[:,None]; p=p-(p*n).sum(1,keepdims=True)*n; p/=np.linalg.norm(p,axis=1,keepdims=True)
        x=(l1**2-l2**2+L**2)/(2*L); y=np.sqrt(np.maximum(1e-6,l1**2-x**2)); K2=H+n*x[:,None]+p*y[:,None]; A2=H+n*L[:,None]; r1=mini(K-H,K2-H); r2=mini(A-K,A2-K2); q[:,h]=mul(r1,q[:,h]); q[:,k]=mul(r2,q[:,k])
        r=np.concatenate([1-w[:,None]*.75+r2[:,:1]*w[:,None]*.75,r2[:,1:]*w[:,None]*.75],1); r=norm(r)
        for c in(a,t): q[:,c]=mul(r,q[:,c])   # stopa idzie za podudziem, palce lekko w dół
    return q
def krz(k,N):
    if np.isscalar(k): return np.full(N,float(k))
    t,v=zip(*k); T=np.arange(N)/60; return PC(np.array(t,float),np.array(v,float))(np.clip(T,t[0],t[-1]))
_baz={}
def stoj(q,baza,ugnij,nap,roz=1):
    """stopy przyklejone do ziemi w szerokim wykroku, biodra skręcają się i przenoszą ciężar, kolana dobiera kinematyka odwrotna"""
    if baza=='front' and baza not in _baz:   # szeroki rozkrok przodem: stopy na boki, palce na zewnątrz
        p=np.zeros((21,4)); p[:,0]=1
        for b,u in((15,.62),(16,.62),(19,-.62),(20,-.62)): p[b]=yq(u)
        _baz[baza]=(p,np.array([.06,.43,-.83]),np.array([.06,-.43,-.83]))
    if baza not in _baz:
        a,f=baza; p=dane(a)[0][f:f+1]; J=fk(p)[0]; v=J[15]-J[19]; yw=-np.arctan2(v[1],v[0])*.75; p=mul(np.broadcast_to(yq(yw),p.shape),p).copy()
        for b in(15,16): fw=rot(p[:,b],np.array([1.,0,0])); g=fw.copy(); g[:,2]=0; p[:,b]=mul(mini(fw,g),p[:,b])
        for b in(15,16): p[:,b]=yq(-.12)
        J=fk(p)[0]; J[15,0]=J[19,0]+(J[15,0]-J[19,0])*.7; J[15,1]=J[19,1]+.2; m=(J[15]+J[19])/2; _baz[baza]=(p[0],J[15]-[m[0],m[1],0],J[19]-[m[0],m[1],0]); print('baza',baza,'rozkrok',np.round(J[15]-J[19],2),'biodra',round(float(-najn(p)[0]),2))
    p,AL,AR=_baz[baza]; q=q.copy(); N=len(q); d=krz(ugnij,N); nx=krz(nap or 0,N); dol=min(AL[2]-.08,AR[2]-.09)
    J=fk(q)
    for h,k,a,t,A0 in((13,14,15,16,AL),(17,18,19,20,AR)):
        q[:,a]=p[a]; q[:,t]=p[t]; H=J[:,h]; A=np.broadcast_to(A0*[roz,1,1],(N,3)).copy(); A[:,0]-=nx+.08; A[:,2]+=d; l1=np.linalg.norm(JT[k]-JT[h]); l2=np.linalg.norm(JT[a]-JT[k]); D=A-H; L=np.linalg.norm(D,axis=1); L=np.clip(L,.3,l1+l2-.006); n=D/np.linalg.norm(D,axis=1,keepdims=True)
        fw=np.broadcast_to(rot(p[a][None],np.array([1.,0,0])),(N,3))*[1,1,0]+[.25,0,0]; pv=fw-(fw*n).sum(1,keepdims=True)*n; pv/=np.linalg.norm(pv,axis=1,keepdims=True); x=(l1**2-l2**2+L**2)/(2*L); y=np.sqrt(np.maximum(1e-6,l1**2-x**2)); K2=H+n*x[:,None]+pv*y[:,None]; A2=H+n*L[:,None]
        for b,o0,cel in((h,JT[k]-JT[h],K2-H),(k,JT[a]-JT[k],A2-K2)):
            fx=norm(np.concatenate([np.zeros((N,1)),np.cross(cel/np.linalg.norm(cel,axis=1,keepdims=True)*-1,np.cross(pv,cel))],1))[:,1:]   # przód kości w płaszczyźnie kolana
            z=-cel/np.linalg.norm(cel,axis=1,keepdims=True); xx=pv-(pv*z).sum(1,keepdims=True)*z; xx/=np.linalg.norm(xx,axis=1,keepdims=True); yy=np.cross(z,xx); q[:,b]=ciag(zmac(xx,yy,z)[:,None])[:,0]
    return q
def zmac(x,y,z):
    """kolumny osi -> kwaternion"""
    w=np.sqrt(np.maximum(1e-9,1+x[:,0]+y[:,1]+z[:,2]))/2; a=np.sqrt(np.maximum(0,1+x[:,0]-y[:,1]-z[:,2]))/2*np.sign(y[:,2]-z[:,1]+1e-12); b=np.sqrt(np.maximum(0,1-x[:,0]+y[:,1]-z[:,2]))/2*np.sign(z[:,0]-x[:,2]+1e-12); c=np.sqrt(np.maximum(0,1-x[:,0]-y[:,1]+z[:,2]))/2*np.sign(x[:,1]-y[:,0]+1e-12); return norm(np.stack([w,a,b,c],1))
def zlep(n,L,mie=.05,**k):
    """kilka krótkich ciosów w jedną serię"""
    S=[]
    for i,(a,w,c) in enumerate(L): dodaj('_t',a,w,cel=c,**k); S.append(OUT.pop('_t'))
    m=int(mie*60); q=S[0]['q']; z=S[0]['z']
    for o in S[1:]:
        w=np.linspace(0,1,m+2)[1:-1]; w=(w*w*(3-2*w)); A=q[-m:]; B=o['q'][:m]; sg=np.sign((A*B).sum(-1,keepdims=True)); sg[sg==0]=1; q=np.concatenate([q[:-m],norm(A*(1-w)[:,None,None]+B*sg*w[:,None,None]),o['q'][m:]]); z=np.concatenate([z[:-m],z[-m:]*(1-w)+o['z'][:m]*w,o['z'][m:]])
    OUT[n]=dict(q=norm(GF(ciag(q),.8,axis=0)),z=GF(z,2),x=np.zeros(len(q)),n=len(q),v=0.,p=0); print(n,len(q)/60)
def nogi(q,dol):
    """biodra i nogi z innego nagrania, ustawione wykrokiem w przód; dol: (nagranie, klatka, jak mocno)"""
    a,f,m=dol; p=dane(a)[0][f:f+1]; J=fk(p)[0]; v=J[19]-J[15]; v=v if v[0]*0+1 else v; yw=-np.arctan2(v[1],v[0]); p=mul(np.broadcast_to(yq(yw),p.shape),p); q=q.copy()
    for c in(0,13,14,15,16,17,18,19,20): sg=np.sign((q[:,c]*p[:,c]).sum(-1,keepdims=True)); sg[sg==0]=1; q[:,c]=norm(q[:,c]*(1-m)+p[:,c]*sg*m)
    return q
def styl(q,prze,ramie,pochyl):
    """przerysowanie: mocniejszy skręt tułowia, pochylenie, wyprostowane pchnięcie"""
    N=len(q); T=np.arange(N)/60; q=q.copy(); okno=lambda t0,t1,k: (lambda w:w*w*(3-2*w))(np.clip((T-t0)/k,0,1)*np.clip((t1-T)/(k*2),0,1))
    if prze!=1:
        for b,gr in((1,[1]),(2,[2,5,6,7,8,9,10,11,12]),(3,[3,4])):
            rel=mul(q[:,b],inv(q[:,0])); rel=rel*np.where(rel[:,:1]<0,-1,1); a=np.arccos(np.clip(rel[:,0],-1,1)); ax=rel[:,1:]/np.maximum(1e-5,np.sin(a))[:,None]; e=np.minimum(a*(prze-1),.3)*(.5 if b==3 else 1); ex=np.concatenate([np.cos(e)[:,None],ax*np.sin(e)[:,None]],1)
            for c in gr: q[:,c]=mul(ex,q[:,c])
    for t0,t1,kat in pochyl or []:
        w=okno(t0,t1,.09)
        for c,u in [(0,.35),(1,.7)]+[(c,1.) for c in range(2,13)]: q[:,c]=mul(quat(1,kat*u*w),q[:,c])
    for st,t0,t1,d in ramie or []:
        w=okno(t0,t1,.05)[:,None]; d=np.array(d,float); d/=np.linalg.norm(d); f0=np.array([0,1. if st=='l' else -1.,0]); tq=np.r_[1+f0@d,np.cross(f0,d)]; tq/=np.linalg.norm(tq)
        for c in((6,7,8) if st=='l' else (10,11,12)): sg=np.sign((q[:,c]*tq).sum(-1,keepdims=True)); sg[sg==0]=1; q[:,c]=norm(q[:,c]*(1-w)+tq*sg*w)
    return q
def dodaj(n,a,warp=None,pet=None,cel=None,lu=False,pow_=0,yaw=None,ruch=1,gl=1.2,prze=1,ramie=None,pochyl=None,dol=None,ugnij=0,wzrok=0,lean=0,baza=None,nap=None,wolno=1,roz=1):
    """warp: [(czas, klatka)], pet: (od,do) pętla, cel: (ręka,klatka) kierunek ciosu, pow_: ruch w powietrzu"""
    Q,R,low=dane(a,lu)
    if gl: Q=norm(GF(ciag(Q),gl,axis=0)); R=GF(R,gl,axis=0)
    if pet: s,e=pet; T=(e-s)/120*wolno; N=int(round(T*60)); f=np.linspace(s,e,N+1)[:-1]
    else: t=np.array([w[0] for w in warp]); k=np.array([w[1] for w in warp],float); N=int(round(t[-1]*60))+1; f=PC(t,k)(np.arange(N)/60)
    q=probka(Q,f); r=probka(R,f)
    if pet:   # zszycie pętli
        m=min(N//3,int(24*max(1,wolno))); q2=probka(Q,f[:m]+(e-s)) if e+m*2<len(Q) else None
        if q2 is not None:
            w=(.5+.5*np.cos(np.pi*np.arange(m)/m))[:,None,None]; sg=np.sign((q[:m]*q2).sum(-1,keepdims=True)); q[:m]=norm(q[:m]*(1-w)+q2*sg*w)
        else:
            w=(np.arange(N)/N)[:,None,None]**2; b=q[:1]; sg=np.sign((q*b).sum(-1,keepdims=True)); q=norm(q*(1-w*.999)+b*sg*w*.999)
    if yaw is None:
        if cel: J=fk(Q[cel[1]:cel[1]+1])[0]; v=J[dict(l=8,r=12,sl=15,sp=19)[cel[0]]]-J[2]
        elif pet and ruch==2: v=R[pet[1]]-R[pet[0]]
        else: v=rot(q[:,0],np.array([1.,0,0])).mean(0)
        yw=-np.arctan2(v[1],v[0])
    else: yw=yaw
    Y=yq(yw); q=mul(np.broadcast_to(Y,q.shape),q); r=rot(np.broadcast_to(Y,(len(r),4)),r); q=styl(q,prze,ramie,pochyl); q=nogi(q,dol) if dol else q; q=pion(q,lean,wzrok); q=stoj(q,baza,ugnij,nap,roz) if baza else przysiad(q,ugnij) if ugnij else q; mn=najn(q)
    if pow_: hz=np.full(len(q),.98)
    else:
        l=GF(probka(low[:,None],f)[:,0],1.5); l0=np.percentile(l,8); hz=GF(-mn+np.clip(l-l0-.015,0,9)*1.15,1.2)
    x=(r[:,0]-r[0,0])*1.15; v=(r[-1,0]-r[0,0])/(len(r)/60)*1.15
    OUT[n]=dict(q=q,z=hz,x=x if not pet else np.zeros(len(q)),n=len(q),v=round(float(v),2),p=1 if pet else 0)
def pet(n,a,z0,z1,d0,d1,**k): b=petla(a,z0,z1,d0,d1); print(n,b); dodaj(n,a,pet=b[1:],**k)
def kiwnij(n,src,T,kat,kosci=((0,.25),(1,.7)),p=0,dz=None):
    """nowy ruch z gotowej pętli: tułów wychyla się według krzywej kat [(czas, kąt)], nogi zostają"""
    o=OUT[src]; N=int(round(T*60))+1; q=probka(np.concatenate([o['q'],o['q'],o['q'],o['q'][:2]]),np.arange(N)*1.); k=krz(kat,N)
    for c,u in list(kosci)+[(c,1.) for c in range(2,13)]: q[:,c]=mul(quat(1,k*u),q[:,c])
    J0=fk(o['q'][:1])[0]; z=probka(np.concatenate([o['z'],o['z'],o['z'],o['z'][:2]])[:,None],np.arange(N)*1.)[:,0]
    OUT[n]=dict(q=norm(GF(ciag(q),1.,axis=0)),z=z+(krz(dz,N) if dz else 0),x=np.zeros(N),n=N,v=0.,p=p)
def frakcje():
    """nowe ruchy: postawy strzeleckie bohatera, mutanci TANT, Zarządcy w powietrzu, szarża Tarana"""
    BZ=('14_03',2467)
    # strzał z jednej ręki: długi, niski wykrok, ciężar na przedniej nodze, krótki odrzut; ręce ustawia gra
    dodaj('strzal','14_01',[(0,632),(.16,653),(.4,658),(.62,664)],cel=('r',655),ugnij=[(0,.15),(.12,.24),(.2,.2),(.27,.24),(.62,.17)],nap=[(0,.02),(.14,.1),(.2,-.03),(.34,.04),(.62,.05)],baza=BZ,roz=1.22,wzrok=.85,lean=.14)
    # strzał w obie strony: przodem, stopy szeroko, biodra nisko
    dodaj('strzal2','77_02',[(0,330),(.8,370)],gl=6,ugnij=[(0,.03),(.14,.2),(.22,.15),(.32,.21),(.8,.15)],baza='front',wzrok=.35,lean=.03)
    dodaj('strzalp','16_05',[(0,176),(.6,186)],pow_=1,wzrok=.7,lean=.1); OUT['strzalp']['q']=podkul(OUT['strzalp']['q'],[(0,.75),(.6,.6)],(.2,-.12),(-.42,-.5))
    dodaj('strzalp2','77_02',[(0,330),(.7,365)],gl=6,pow_=1,ugnij=.28,baza='front',wzrok=.35,lean=.04); OUT['strzalp2']['z'][:]=.98
    # TANT: zgarbieni, ręce zwisają, ciągle się kołyszą
    D=1.5; dodaj('g_tan','77_02',pet=(330,510),wolno=1.0,gl=20,ugnij=[(i*D/12,.2+.03*np.cos(i/12*4*np.pi)) for i in range(13)],nap=[(i*D/12,.05*np.sin(i/12*2*np.pi)) for i in range(13)],wzrok=.9,lean=.5,baza=BZ,roz=1.05)
    OUT['g_tan'].update(z=GF(-najn(OUT['g_tan']['q']),6,mode='wrap')); N=OUT['g_tan']['n']; f=np.sin(np.arange(N)/N*2*np.pi)
    for c in range(1,13): OUT['g_tan']['q'][:,c]=mul(quat(0,.07*f*(1 if c<3 else 1.4)),OUT['g_tan']['q'][:,c])
    pet('i_tan','104_28',150,420,110,190,ruch=2,ugnij=.17); o=OUT['i_tan']; G=OUT['g_tan']; N=o['n']; g=probka(G['q'],np.arange(N)/N*(G['n']-1)*.98); w=(np.arange(N)/N)[:,None,None]**3; sg=np.sign((g*g[:1]).sum(-1,keepdims=True)); sg[sg==0]=1; g=norm(g*(1-w)+g[:1]*sg*w); t=.13*np.sin(np.arange(N)/N*2*np.pi)
    for c in range(1,13): o['q'][:,c]=mul(quat(2,t),g[:,c])
    o['z']=GF(-najn(o['q']),1.5,mode='wrap')
    pet('bieg_t','127_06',10,172,76,100,ruch=2,wzrok=.85,lean=.46,ugnij=.06); pet('szarza','127_06',10,172,76,100,ruch=2,wzrok=.5,lean=.6,ugnij=.05)
    U=lambda h,k: [(0,.2),(h*.6,.3),(h,.14),(h+.12,.22),(k,.2)]; V=lambda h,k: [(0,0),(h*.6,-.14),(h,.18),(h+.12,.2),(k,.02)]
    dodaj('t1','14_01',[(0,2882),(.26,2899),(.42,2912),(.5,2919),(.62,2927),(.95,2942)],cel=('l',2916),prze=1.75,ugnij=U(.46,.95),nap=V(.46,.95),wzrok=.85,lean=.36,baza=BZ)
    dodaj('t2','14_02',[(0,1756),(.3,1776),(.42,1787),(.5,1798),(.56,1804),(.72,1812),(1.05,1826)],cel=('r',1802),prze=1.7,ugnij=U(.52,1.05),nap=V(.52,1.05),wzrok=.85,lean=.34,baza=BZ,pochyl=[(.4,1.2,.22)])
    H1=('14_01',[(0,2360),(.12,2374),(.2,2382),(.27,2389)],('l',2381)); H2=('14_03',[(0,2464),(.12,2478),(.2,2486),(.27,2493)],('r',2486)); H3=('14_03',[(0,2464),(.12,2478),(.2,2486),(.32,2494),(.62,2512)],('r',2486))
    zlep('t3',[H1,H2,H1,H3],prze=1.55,ugnij=.2,nap=[(0,-.05),(.14,.09),(.27,.05)],wzrok=.85,lean=.38,baza=BZ)
    dodaj('susm','49_04',[(0,146),(.12,165),(.4,190),(.8,206)],pow_=1,lean=.28,wzrok=.8)
    kiwnij('pluj','g_tan',.95,[(0,0),(.34,-.62),(.46,-.6),(.56,.3),(.95,0)]); kiwnij('tr_tan','g_tan',.4,[(0,0),(.08,-.5),(.4,0)]); kiwnij('od_tan','g_tan',.42,[(0,0),(.12,.15),(.42,0)])
    kiwnij('czarn','g_org',1.3,[(0,0),(.3,-.22),(.62,-.18),(.76,.16),(1.3,0)])
    # Zarządcy: unoszą się nad ziemią, stopy wyciągnięte w dół
    def wisi(n,src,w=1):
        o=OUT[src]; q=o['q'].copy()
        for (h,k,a,t),s in(((13,14,15,16),1),((17,18,19,20),-1)):
            for c,u in((h,.06+.05*s),(k,.34+.09*s),(a,.95),(t,1.1)): q[:,c]=mul(quat(1,np.full(o['n'],u*w)),q[:,c])
        OUT[n]=dict(q=ciag(q),z=o['z']+.02,x=o['x']*0,n=o['n'],v=0.,p=o['p'])
    wisi('g_zar','poza'); kiwnij('czar','g_zar',1.3,[(0,0),(.3,-.24),(.62,-.2),(.76,.2),(1.3,0)]); kiwnij('tr_zar','g_zar',.4,[(0,0),(.08,-.45),(.4,0)]); kiwnij('od_zar','g_zar',.42,[(0,0),(.14,-.2),(.42,0)])
def buduj():
    # przeciwnicy: spoczynek, trzy różne gardy, krok w gardzie, odskok, ciosy ze stopami na ziemi
    pet('chod','104_28',150,420,110,190,ruch=2); dodaj('stoi','77_02',pet=(204,590),wolno=1.6,gl=24,wzrok=.35); dodaj('stoi2','77_02',pet=(330,594),wolno=1.5,gl=26,wzrok=.5,ugnij=.035,lean=.05)
    pet('garda','13_17',760,1010,70,200,gl=2)
    pet('garda2','14_01',400,640,60,180,gl=2)
    BZ=('14_03',2467); gard=lambda n,a,p,lu,u,l,wol,w=.8: (dodaj(n,a,pet=p,lu=lu,wolno=wol,gl=26,ugnij=[(i*(p[1]-p[0])/120*wol/16,u+.013*np.cos(i/16*4*np.pi)) for i in range(17)],nap=[(i*(p[1]-p[0])/120*wol/16,.025*np.sin(i/16*2*np.pi)) for i in range(17)],wzrok=w,lean=l,baza=BZ),OUT[n].update(z=GF(-najn(OUT[n]['q']),10,mode='wrap')))
    gard('g_org','02_07',(1888,1958),True,.1,.1,4.); gard('g_por','02_07',(1342,1412),True,.15,.15,4.2); gard('g_szef','02_08',(1202,1272),False,.17,.14,5.)
    for n,u in(('stoi',.62),('stoi2',.36)): OUT[n]['q'][:,12]=mul(quat(1,np.full(OUT[n]['n'],u)),OUT[n]['q'][:,12])   # broń opuszczona ku ziemi
    for k,u in(('org',.07),('por',.1),('szef',.08)):   # krok w gardzie: nogi idą, tułów i broń zostają wycelowane
        pet('i_'+k,'104_28',150,420,110,190,ruch=2,ugnij=u); o=OUT['i_'+k]; G=OUT['g_'+k]; N=o['n']; g=probka(G['q'],np.arange(N)/N*(G['n']-1)*.98); w=(.5-.5*np.cos(np.arange(N)/N*2*np.pi))
        g0=G['q'][:1]; sg=np.sign((g*g0).sum(-1,keepdims=True)); g=norm(g0*.75+g*sg*.25*w[:,None,None]+g0*.25*(1-w)[:,None,None]); t=.05*np.sin(np.arange(N)/N*2*np.pi)
        for c in range(1,13): o['q'][:,c]=mul(quat(2,t*(1 if c<3 else .6)),g[:,c])
        o['z']=GF(-najn(o['q']),1.5,mode='wrap')
    UG=lambda h,k,a=.1: [(0,a),(h*.55,a+.1),(h,a-.01),(h+.1,a+.05),(k,a)]; NA=lambda h,k: [(0,0),(h*.55,-.1),(h,.12),(h+.1,.14),(k,.02)]
    def cios(n,a,w,h,fr,lu=True,u=.1,**q): k=w[-1][0]; dodaj(n,a,w,cel=('r',fr),lu=lu,**{**dict(prze=1.25,ugnij=UG(h,k,u),nap=NA(h,k),wzrok=.8,lean=.12,baza=BZ),**q})
    cios('o1','02_07',[(0,1425),(.25,1441),(.5,1459),(.58,1470),(.84,1490)],.5,1462); cios('o2','02_07',[(0,1570),(.25,1584),(.5,1602),(.58,1613),(.84,1632)],.5,1602)
    cios('o3','02_07',[(0,1955),(.24,1971),(.46,1989),(.54,2000),(.82,2020)],.46,1991,lean=.2)
    cios('o4','02_07',[(0,1425),(.25,1441),(.48,1459),(.56,1472),(.74,1582),(.9,1602),(.98,1613),(1.26,1632)],.48,1462,ugnij=[(0,.1),(.27,.2),(.48,.09),(.7,.18),(.9,.08),(1.26,.1)],nap=[(0,0),(.27,-.1),(.48,.1),(.7,-.04),(.9,.16),(1.26,.03)])
    cios('p1','02_07',[(0,850),(.32,866),(.54,884),(.62,894),(.96,915)],.54,884,u=.13,lean=.17); cios('p2','02_08',[(0,790),(.3,809),(.54,827),(.62,838),(.94,858)],.54,829,lu=False,u=.13,lean=.15)
    cios('p3','02_07',[(0,1835),(.28,1849),(.52,1867),(.6,1880),(.8,1969),(.98,1989),(1.06,2001),(1.38,2022)],.52,1870,lean=.16,ugnij=[(0,.13),(.3,.24),(.52,.11),(.76,.22),(.98,.1),(1.38,.13)],nap=[(0,0),(.3,-.1),(.52,.1),(.76,-.03),(.98,.16),(1.38,.03)])
    dodaj('mlot','02_07',[(0,1160),(.42,1238),(.6,1250),(.7,1215),(.78,1168),(.95,1160),(1.2,1152)],cel=('l',1246),prze=1.15,ugnij=[(0,.15),(.5,.04),(.62,.05),(.78,.3),(.95,.28),(1.2,.16)],nap=[(0,0),(.55,-.12),(.78,.16),(.95,.14),(1.2,.02)],wzrok=.75,lean=.14,baza=BZ)
    cios('mlot2','02_07',[(0,1828),(.46,1849),(.76,1867),(.86,1880),(1.3,1905)],.76,1870,u=.15,lean=.14,prze=1.4)
    for k,(a,f,lu,u,l) in dict(org=('02_07',1920,True,.1,.1),por=('02_07',1376,True,.15,.15)).items():
        dodaj('od_'+k,a,[(0,f),(.42,f+6)],lu=lu,ugnij=[(0,u),(.07,.24),(.17,.0),(.27,.06),(.34,.23),(.42,u)],nap=[(0,0),(.1,-.08),(.3,.06),(.42,0)],wzrok=.85,lean=l+.05,baza=BZ)
    for k,(a,f,lu,u,l) in dict(org=('02_07',1920,True,.1,.1),por=('02_07',1376,True,.15,.15),szef=('02_08',1236,False,.17,.14)).items():
        dodaj('tr_'+k,a,[(0,f),(.4,f+8)],lu=lu,ugnij=[(0,u),(.1,u+.1),(.4,u)],nap=[(0,0),(.08,-.13),(.25,-.08),(.4,0)],wzrok=.5,lean=l,baza=BZ,pochyl=[(-.03,.34,-.34)])
    dodaj('bl_por','02_07',[(0,1739),(.3,1744)],lu=True,ugnij=.2,wzrok=.85,lean=.2,baza=BZ)
    dodaj('lot','90_18',[(0,82),(.3,104),(1.0,122)],pow_=1); dodaj('pada','90_18',[(0,78),(.75,176)]); dodaj('wstaje','90_34',[(0,446),(.35,494),(.75,545)])
    # bohater: poruszanie
    pet('bieg','127_06',10,172,76,100,ruch=2,wzrok=.75); pet('kroczy','132_42',200,640,100,190,ruch=2,prze=1.15,ugnij=.045,wzrok=.8,lean=.13)
    # postawa bokserska: ugięte nogi, broda nisko, praca barkami i tułowiem
    # garda: spokojne kołysanie, jeden oddech na cztery sekundy
    D=4.3; S=[(i*D/16,.115+.014*np.cos(i/16*4*np.pi)) for i in range(17)]; NP_=[(i*D/16,.03*np.sin(i/16*2*np.pi)) for i in range(17)]
    dodaj('poza2','13_17',pet=(814,986),wolno=3,gl=40,ugnij=S,nap=NP_,wzrok=.85,lean=.14,baza=('14_03',2467))
    o=OUT['poza2']; o['z']=GF(-najn(o['q']),12,mode='wrap')   # bez szarpnięcia na zszyciu pętli
    # bezruch: wyprostowany, ręce luźno w dół, widać tylko oddech
    dodaj('poza','77_02',pet=(330,594),wolno=1.7,gl=26,wzrok=.45); o=OUT['poza']; T=np.arange(o['n'])/o['n']; od=.016*np.sin(T*4*np.pi)
    for c,u in((2,1.),(5,1.),(9,1.),(3,.2),(4,-.3)): o['q'][:,c]=mul(quat(1,-od*u),o['q'][:,c])
    o['z']=GF(o['z'],20,mode='wrap')
    dodaj('hamuje','127_05',[(0,52),(.13,80),(.3,108),(.45,128),(1.0,218)],wzrok=.7); dodaj('zwrot','127_05',[(0,60),(.1,88),(.2,108)],wzrok=.7)
    dodaj('wgore','16_05',[(0,122),(.12,140),(.34,160)],pow_=1,wzrok=.6); dodaj('skok2','49_04',[(0,146),(.1,163),(.34,190),(.7,208)],pow_=1,wzrok=.6); dodaj('spada','16_05',[(0,158),(.22,176),(.6,188)],pow_=1,wzrok=.6); dodaj('lad','16_05',[(0,190),(.1,202),(.36,238)],ugnij=.06,wzrok=.7,lean=.12)
    # skok: nogi podciągają się pod tułów po wybiciu i prostują dopiero przed ziemią
    for n,w,pr,wy in(('wgore',[(0,0),(.05,.05),(.2,.9),(.34,1)],(.17,.03),(-.34,-.4)),('skok2',[(0,0),(.05,.05),(.2,.9),(.45,1),(.7,.95)],(.2,-.05),(-.33,-.38)),('spada',[(0,1),(.12,.95),(.3,.45),(.45,.12),(.6,.05)],(.17,.03),(-.34,-.4))): OUT[n]['q']=podkul(OUT[n]['q'],w,pr,wy)
    dodaj('salto','90_08',[(0,186),(.13,204),(.56,252)],pow_=1,yaw=0); OUT['salto']['q']=podkul(OUT['salto']['q'],[(0,.35),(.1,.9),(.42,.95),(.56,.8)],(.17,.08),(-.3,-.34),lok=True); dodaj('unik','128_10',[(0,34),(.1,66),(.21,101),(.33,151),(.43,201),(.64,268)]); dodaj('szus','49_04',[(0,160),(.08,177),(.34,196)],pow_=1,pochyl=[(0,.5,.45)])
    dodaj('blok','13_17',pet=(850,890),gl=3,ugnij=.15,baza=('14_03',2467),wzrok=.8,lean=.14); dodaj('promien','14_01',[(0,632),(.16,653),(.36,660),(.55,690)],cel=('r',655),ugnij=.13,baza=('14_03',2467),wzrok=.8,lean=.1); dodaj('uklon','111_02',[(0,96),(.5,150),(.95,215),(1.5,262),(2.3,345)])
    # bohater: ciosy z zamachów, rzutów i obrotów
    NB=[(0,-.04),(.1,-.07),(.2,.08),(.3,.11),(.54,.04)]; UB=[(0,.13),(.1,.19),(.2,.12),(.3,.13),(.54,.13)]; B=dict(ugnij=UB,nap=NB,wzrok=.85,lean=.12,baza=('14_03',2467))
    dodaj('c1','14_01',[(0,2350),(.09,2362),(.17,2374),(.24,2383),(.32,2390),(.54,2408)],cel=('l',2382),prze=1.35,**B)
    dodaj('c2','14_03',[(0,2454),(.1,2466),(.19,2478),(.25,2486),(.33,2494),(.55,2512)],cel=('r',2487),prze=1.3,**B)
    dodaj('c3','14_01',[(0,2888),(.09,2899),(.17,2910),(.23,2917),(.32,2925),(.54,2942)],cel=('l',2916),prze=1.4,**B)
    dodaj('c4','14_02',[(0,1764),(.19,1778),(.27,1787),(.33,1796),(.4,1804),(.56,1811),(.95,1826)],cel=('r',1802),prze=1.5,ugnij=[(0,.14),(.2,.26),(.34,.13),(.5,.17),(.95,.13)],nap=[(0,-.03),(.2,-.12),(.34,.13),(.5,.17),(.95,.05)],wzrok=.8,lean=.16,baza=('14_03',2467),pochyl=[(.24,1.1,.2)])
    HL=('14_01',[(0,2362),(.08,2374),(.14,2382),(.19,2388)],('l',2381)); HR=('14_03',[(0,2466),(.08,2478),(.14,2486),(.19,2492)],('r',2486)); HK=('14_03',[(0,2466),(.08,2478),(.14,2486),(.24,2494),(.42,2510)],('r',2486))
    zlep('seria',[HL,HR,HL,HK],prze=1.35,ugnij=[(0,.17),(.09,.13),(.2,.15)],nap=[(0,-.05),(.1,.07),(.2,.05)],wzrok=.85,lean=.14,baza=('14_03',2467))
    dodaj('wyrzut','13_17',[(0,1278),(.1,1292),(.17,1302),(.24,1312),(.31,1322),(.4,1330),(.62,1345)],cel=('r',1322),prze=1.2,ugnij=[(0,.14),(.14,.3),(.25,.12),(.34,.02),(.62,.05)],nap=[(0,-.03),(.14,-.06),(.25,.08),(.62,.05)],wzrok=.8,baza=('14_03',2467))
    # finiszery kombinacji: piruet z rozłożonymi ostrzami, kop okrężny, kop z obrotem w wyskoku, riposta
    dodaj('wir','88_10',[(0,236),(.09,246),(.5,298),(.62,301),(.74,302)],yaw=1.4,ugnij=[(0,.1),(.15,.05),(.5,.08),(.74,.13)],wzrok=0)
    dodaj('kop','135_07',[(0,62),(.12,84),(.27,109),(.32,117),(.41,126),(.54,145),(.82,176)],yaw=0,wzrok=.5)
    dodaj('sruba','90_05',[(0,216),(.1,234),(.26,262),(.41,290),(.49,306),(.57,318),(.84,335)],yaw=-.35)
    dodaj('riposta','14_03',[(0,2458),(.07,2470),(.13,2480),(.18,2487),(.28,2494),(.62,2512)],cel=('r',2487),prze=1.5,ugnij=[(0,.16),(.07,.24),(.18,.12),(.3,.2),(.62,.13)],nap=[(0,-.05),(.07,-.12),(.18,.18),(.3,.2),(.62,.05)],wzrok=.85,lean=.2,baza=('14_03',2467))
    dodaj('wznos','64_01',[(0,349),(.12,368),(.3,384),(.7,402)],pow_=1,cel=('l',364))
    dodaj('doskok','14_03',[(0,2446),(.1,2460),(.19,2467),(.27,2482),(.33,2490),(.42,2496),(.72,2512)],cel=('r',2487),prze=1.45,ugnij=[(0,.14),(.1,.22),(.2,.2),(.3,.12),(.7,.14)],nap=[(0,0),(.2,-.1),(.3,.12),(.7,.05)],wzrok=.85,lean=.16,baza=('14_03',2467),pochyl=[(.04,.7,.22)])
    dodaj('pow','14_02',[(0,1772),(.08,1782),(.15,1792),(.21,1800),(.3,1808),(.46,1820)],pow_=1,cel=('r',1801),prze=1.45,wzrok=.8,lean=.15,dol=('49_04',204,.85)); dodaj('mlyn','88_06',[(0,48),(.44,112)],pow_=1,yaw=0)
    dodaj('pow3','79_01',[(0,304),(.13,324),(.2,337),(.27,350),(.5,364)],pow_=1,cel=('r',345),prze=1.2,dol=('49_04',204,.9),pochyl=[(.12,.6,.3)]); dodaj('zrzut','79_01',[(0,308),(.13,326),(.4,330)],pow_=1,cel=('r',345),prze=1.2,dol=('49_04',212,.9))
    for n in('pow','pow3','wznos'): OUT[n]['q']=podkul(OUT[n]['q'],[(0,.75),(.12,.85),(OUT[n]['n']/60,.8)],(.17,.0),(-.38,-.42))
    dodaj('laduj','79_01',[(0,334),(.06,346),(.13,354),(.55,372)],cel=('r',345),pochyl=[(-.2,.6,.3)],prze=1.2,dol=('135_05',598,.95))
if __name__=='__main__':
    buduj(); frakcje(); b=b'';M={}
    for n,o in OUT.items():
        q=ciag(o['q']); M[n]=dict(o=len(b),n=o['n'],v=o['v'],p=o['p']); b+=np.round(q*32767).astype('<i2').tobytes()+np.round(np.stack([o['z'],o['x']],1)*8000).astype('<i2').tobytes(); print(n,o['n'],o['v'],'z',o['z'].min().round(2),o['z'].max().round(2),'x',o['x'][-1].round(2))
    open('ruch.bin','wb').write(b); json.dump(dict(r=M,jt=JT.round(4).tolist(),pa=PA),open('ruch.json','w')); print(len(b))
