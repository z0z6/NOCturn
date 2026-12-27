"""Modele z Blendera do gry na żywo: siatka w pozie T, wagi do kości, materiały"""
import sys,json,struct; from wrogowie_t import *; from frakcje_t import *
KO=['pel','brz','kla','szy','glo','lob','lra','lpr','ldl','rob','rra','rpr','rdl','lud','lgo','lst','lpa','rud','rgo','rst','rpa']
def segm(j):
    z=lambda a,b:(np.array(j[a]),np.array(j[b])); f=lambda v:np.array(v); h=j['pel'].z
    S=[(f((0,0,h-.06)),f((0,0,h+.08))),(f((0,0,h+.12)),f((0,0,h+.26))),(f((0,0,h+.32)),f((0,0,h+.5))),(f((0,0,h+.55)),f((0,0,h+.64))),(f((0,0,h+.72)),f((0,0,h+.95)))]
    for s,n in((1,'l'),(-1,'r')): S+= [(f((0,.06*s,h+.5)),f((0,.17*s,h+.5))),z(n+'s',n+'e'),z(n+'e',n+'w'),(f(j[n+'w']),f(j[n+'w'])+f((0,.12*s,0)))]
    for n in'lr': S+=[z(n+'h',n+'k'),z(n+'k',n+'a'),(f(j[n+'a']),f(j[n+'t'])*.7+f(j[n+'a'])*.3),(f(j[n+'t'])*.8+f(j[n+'a'])*.2,f(j[n+'t']))]
    return S
def odl(P,a,b): d=b-a; t=np.clip(((P-a)@d)/(d@d+1e-9),0,1)[:,None]; return np.linalg.norm(P-a-t*d,axis=1)
SZT={'gl':4,'oczy':4,'usta':4,'rondo':4,'denko':4,'wstazka':4,'gb':None,'wlosy':4,'oczyb':4,'helm':None,'grzebien':4,'ucho':4,'uchol':4,'powieka':4,'lamowka':4,'kokarda':4}
MAT=[]
GO=('gora','klapy','koszula','krawat','guziki','pagony')
def mat(m):
    t=m.node_tree
    EM={'cyan':(0,.84,1),'cyanj':(.85,.98,1),'czerw':(1,.07,.25),'okno':(1,1,1),'szklo':(.12,.12,.12),'blikszkla':(.72,.72,.72)}
    if m.name in EM: c=EM[m.name]; q=[1]+list(c)
    else:
        a=[n for n in t.nodes if n.type=='BSDF_TOON'][0].inputs['Color'].default_value[0]; q=[0,round(a,3),2.2 if m.name.split('.')[0] in('oko','polysk') else 0,3 if m.name.startswith('skoralc') else 2 if m.name.startswith('skoral') else 0]
    if q not in MAT: MAT.append(q)
    return MAT.index(q)
NS=12
BAZA=dict(str='org',dyr='org',tar='por',gon='org',cien='org',lac='org',cen='org',cyb='por',trn='por',szp='tan',plu='tan')   # te same kości i zasady wag co typ podstawowy
TYPY=('boh','org','por','szef','str','dyr','tar','gon','cien','lac','cyb','trn','szp','plu','cen','zar')
WZROST=dict(szef=1.42,por=1.04,tar=1.04,cyb=1.04,trn=1.16,szp=1.1)   # to samo co SKALA w postacie.js
PAS1=dict(cien=.42,zar=.42)   # długość górnego ogniwa płaszcza, jak l[0] w PLASZCZ
def zrob(co):
    reset(); materialy(); setup(10,10,1); j=szkielet({})[1]; typ=co; co=BAZA.get(co,co); k=WZROST.get(typ,1); j={a:b*k if a not in('up','fw','sd','nu','ld','rd') else b for a,b in j.items()}
    keep=set(D.objects); PLA=None
    if co=='boh': bohater_plaszcz()
    elif typ=='gon': goniec()
    elif typ in('szp','plu','zar'): dict(szp=szpon,plu=plujka,zar=zarzadca)[typ]()
    elif typ in('cyb','trn'): pancerny(k,typ=typ,bez=(10,11,14) if typ=='cyb' else ())
    elif co=='org': organizacja(typ)
    else:
        pancerny(k,co=='szef')
        if typ=='tar': tarcza()
    dg=bpy.context.evaluated_depsgraph_get(); S=segm(szkielet({})[1]); S=[(a*k,b*k) for a,b in S]; LT=[];VV=[];NN=[];MM=[];WI=[];WW=[];BL=[];n=0; cnt=0
    for o in sorted(set(D.objects)-keep,key=lambda o:o.name):
        if o.type!='MESH': continue
        nm=o.name.split('.')[0]; ko=int(nm.split('@')[1]) if '@' in nm else -1; dec=dict(cialo=.10,kurtka=1,gl=.16,szyja=.4,denko=.55,lamowka=.3,usta=.5,trzon=1,ucho=.5,uchol=.6,rekaw=.3,buty=.3,nogi=.12,gb=.55 if co=='boh' else .5,helm=.3,plaszcz=.6,gora=.16,kaptur=.3,rekawice=.3,but2=.34,pecherz=.6,szpony=.6,wieniec=.5,anteny=.5).get(nm.split('@')[0],1)
        if co!='boh' and nm=='sznurowki': dec=.4
        if typ in('szp','plu'): dec={'cialo':.24,'gb':.3}.get(nm,dec)
        if nm.split('@')[0] in('zeby','szwyz'): dec=.4
        elif typ in BAZA and typ not in('szp','plu') and dec<.6: dec*=.72   # nowi przeciwnicy: lżejsza siatka
        if dec<1: q=o.modifiers.new('d','DECIMATE'); q.ratio=dec; dg.update()
        ev=o.evaluated_get(dg); me=ev.to_mesh(); me.calc_loop_triangles(); P=np.array([v.co[:] for v in me.vertices]); LT.append((len(me.loop_triangles),nm)); 
        try: CN=np.array([c.vector[:] for c in me.corner_normals])
        except Exception: CN=np.array([l.normal[:] for l in me.loops])
        T=np.array([t.loops[:] for t in me.loop_triangles]); LV=np.array([l.vertex_index for l in me.loops]); idx=T.reshape(-1); vi=LV[idx]; p=P[vi]; nr=CN[idx]
        # wagi
        Dm=np.stack([odl(P,a,b) for a,b in S],1); r=np.array([.13,.12,.15,.06,.1,.09,.06,.05,.04]+[.09,.06,.05,.04]+[.09,.06,.05,.04]*2)*k; Dm=np.maximum(0,Dm-r*.55)
        ys=P[:,1]; low=P[:,2]<j['pel'].z-.02*k
        Dm[:,5:9]+=(ys<.02)[:,None]*9; Dm[:,9:13]+=(ys>-.02)[:,None]*9; Dm[:,13:17]+=(ys<-.015)[:,None]*(.02+3*(ys<-.03))[:,None] if False else ((ys<-.012)*3)[:,None]; Dm[:,17:21]+=((ys>.012)*3)[:,None]
        if ko>=0: W=np.zeros((len(P),21)); W[:,ko]=1
        elif nm in('plyty','bron','ostrza','krawedz','szwy','wizjer','trzon','mlot','kolnierz','ciemny','czerw','trzon2','mankiet','szwyo'):
            bm=bmesh.new(); bm.from_mesh(me); lab=-np.ones(len(P),int); bm.verts.ensure_lookup_table(); c=0
            for v in bm.verts:
                if lab[v.index]<0:
                    st=[v]; lab[v.index]=c
                    while st:
                        x=st.pop()
                        for e in x.link_edges:
                            y=e.other_vert(x)
                            if lab[y.index]<0: lab[y.index]=c; st.append(y)
                    c+=1
            W=np.zeros((len(P),21))
            for q in range(c):
                s=lab==q; W[s,Dm[s].mean(0).argmin()]=1
            if nm=='kolnierz': W[:]=0; W[np.arange(len(P)),np.where(P[:,2]>j['nb'].z-.03,2,np.where(P[:,2]>j['pel'].z+.2,2,0))]=1
            if nm in('bron','trzon','mlot') or (co in('szef','por') and nm in('ciemny','czerw','trzon2')): W[:]=0; W[:,12]=1
            if nm in('ostrza','krawedz'): W[:]=0; W[:,7]=ys>0; W[:,11]=ys<0
            if nm=='szwy': pass
            if nm=='wizjer': W[:]=0; W[:,4]=P[:,2]>j['nb'].z; W[:,2]=P[:,2]<=j['nb'].z
            bm.free()
        elif SZT.get(nm)==4: W=np.zeros((len(P),21)); W[:,4]=1
        elif nm in('kaptur','wnetrze','kolnierzo'): W=np.zeros((len(P),21)); u=np.clip((P[:,2]-j['nb'].z-.02)/.12,0,1)*.3; W[:,2]=1-u; W[:,3]=u
        elif nm in('but2','podeszwa','sznurowki'):
            W=np.zeros((len(P),21)); L=ys>0; pal=np.clip((P[:,0]/k-.105)/.06,0,1); pal=pal*pal*(3-2*pal); gol=np.clip((P[:,2]/k-.1)/.085,0,1) if nm!='podeszwa' else np.zeros(len(P)); gol=gol*gol*(3-2*gol)
            for lw,(go,st,pa) in((L,(14,15,16)),(~L,(18,19,20))): W[lw,go]=gol[lw]; W[lw,st]=(1-gol[lw])*(1-pal[lw]); W[lw,pa]=(1-gol[lw])*pal[lw]
        elif nm in('pas','klamra'): W=np.zeros((len(P),21)); W[:,0]=.7; W[:,1]=.3
        elif nm in('gb','helm'): W=np.zeros((len(P),21)); u=np.clip((P[:,2]-j['nb'].z-.02*k)/(.13*k),0,1); W[:,4]=u; W[:,3]=1-u
        else:
            d0=Dm.min(1,keepdims=True); W=np.exp(-(Dm-d0)/((.034 if nm in GO else .022)*k)); 
            if nm in GO: W[:,13:]=0; W[:,8]=W[:,12]=0
            if nm in('plaszcz','kurtka'):   # tułów bez nóg; dół płaszcza idzie do pasków
                W[:,13:]=0; W[Dm[:,:13].argmin(1)>=0]; 
        # paski płaszcza
        E=np.zeros((len(P),2*NS))
        if nm in('plaszcz','kurtka') and typ!='gon' and co in('boh','org','zar'):
            top=j['pel'].z+.03; L1=PAS1.get(typ,.3 if co=='org' else .28); arm=np.abs(ys)>.3; s=(P[:,2]<top)&~arm; a=(np.arctan2(P[:,1],P[:,0])/(2*np.pi)*NS)%NS; i0=np.floor(a).astype(int)%NS; fa=a-np.floor(a); fa=fa*fa*(3-2*fa)
            dz=top-P[:,2]; b=np.clip(dz/.1,0,1); c=np.clip((dz-L1+.09)/.18,0,1); c=c*c*(3-2*c)
            if co in('boh','org'): f0=i0==0; f9=i0==NS-1; fa=np.where(f0,1.,np.where(f9,0.,fa))   # przód płaszcza jest rozcięty
            for ii in np.where(s)[0]:
                for q,w in((i0[ii],1-fa[ii]),((i0[ii]+1)%NS,fa[ii])): E[ii,q*2]+=w*b[ii]*(1-c[ii]); E[ii,q*2+1]+=w*b[ii]*c[ii]
                W[ii]*=0; W[ii,0]=1-b[ii]
        W=np.concatenate([W/np.maximum(1e-9,W.sum(1,keepdims=True))*(1-E.sum(1,keepdims=True)),E],1)
        o4=np.argsort(-W,1)[:,:4]; w4=np.take_along_axis(W,o4,1); w4/=w4.sum(1,keepdims=True)
        mi=mat(o.material_slots[0].material); VV.append(p);NN.append(nr);MM.append(np.full(len(p),mi));WI.append(o4[vi]);WW.append(w4[vi]);BL.append(np.full(len(p),1 if nm in('ostrza','krawedz') else 0)); cnt+=len(p)//3; ev.to_mesh_clear()
    P=np.concatenate(VV);N=np.concatenate(NN);M_=np.concatenate(MM);I=np.concatenate(WI);Wg=np.concatenate(WW);B=np.concatenate(BL)
    key=np.concatenate([np.round(P*4000),np.round(N*60),M_[:,None],B[:,None]],1).astype(np.int32); _,fi,iv=np.unique(key,axis=0,return_index=True,return_inverse=True); iv=iv.reshape(-1)
    print('CZESCI',sorted(LT,reverse=True)[:9]); print('MODEL',typ,cnt,'trójkątów',len(fi),'wierzchołków',P.min(0).round(2),P.max(0).round(2),flush=True)
    q=np.zeros(len(fi),dtype=[('p','<i2',3),('m','u1'),('b','u1'),('n','i1',4),('i','u1',4),('w','u1',4)]); q['p']=np.round(P[fi]*10000).clip(-32767,32767); q['m']=M_[fi]; q['b']=B[fi]; q['n'][:,:3]=np.round(N[fi]*127); q['i']=I[fi]; w=np.round(Wg[fi]*255).astype(int); w[:,0]+=255-w.sum(1); q['w']=w
    idx=iv.astype('<u2') if len(fi)<65536 else None; assert idx is not None
    return q.tobytes(),idx.tobytes(),len(fi),len(idx)
def stary():
    """gotowe modele z dysku: przy budowie wybranych typów reszta zostaje bez zmian"""
    b=open('../ruch/modele.bin','rb').read(); h=json.load(open('../ruch/modele.json')); MAT.extend(h['mat']); return {k:(b[m['v']:m['v']+m['nv']*20],b[m['i']:m['i']+m['ni']*2],m['nv'],m['ni']) for k,m in h['m'].items()}
if __name__=='__main__':   # python3 modele.py            wszystkie typy od zera
    H={};b=b''             # python3 modele.py szp,plu    tylko podane, reszta zostaje
    G=stary() if len(sys.argv)>1 else {}
    for c in (sys.argv[1].split(',') if len(sys.argv)>1 else TYPY): G[c]=zrob(c)
    for c in [t for t in TYPY if t in G]:
        v,i,nv,ni=G[c]; H[c]=dict(v=len(b),nv=nv); b+=v; b+=b'\0'*(-len(b)%4); H[c]['i']=len(b); H[c]['ni']=ni; b+=i; b+=b'\0'*(-len(b)%4)
    open('../ruch/modele.bin','wb').write(b); json.dump(dict(mat=MAT,m=H,kosci=KO,paski=NS),open('../ruch/modele.json','w')); print(len(b),MAT)
