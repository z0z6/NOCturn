import json; from ujecia import *; import ujecia as U
MO_=json.load(open('../ruch/modele.json')); MB_=open('../ruch/modele.bin','rb').read()
def model(k):
    m=MO_['m'][k]; idx=np.frombuffer(MB_,'<u2',m['ni'],m['i']).reshape(-1,3); idx=idx[(idx[:,0]!=idx[:,1])&(idx[:,1]!=idx[:,2])&(idx[:,0]!=idx[:,2])]; u_=np.unique(np.sort(idx,1),axis=0,return_index=True)[1]; idx=idx[np.sort(u_)]; vt=np.frombuffer(MB_,np.uint8,m['nv']*20,m['v']).reshape(-1,20); return idx,vt[idx[:,0],6]
def mats():
    r=[]
    for i,(e,a,b,c) in enumerate(MO_['mat']):
        if e and a==b==c and a<1: r.append(emit(f'e{i}',.033 if a<.3 else .42,1,0)); continue   # szkło okularów
        if e: r.append(emit(f'e{i}',{0:(0,.42,1),.85:(.55,.95,1)}.get(a,(1,.02,.07)) if a!=1 or b<.5 else (1,1,1),1.5,0))
        else: r.append(toon(f'm{i}',a,spec=.3 if b>1 else 0))
    return r
class Obsada:
    def __init__(s,kat,meta,col):
        s.d=kat; s.m=[]; M=mats(); 
        for k in meta['k']:
            idx,mt=model(k); nv=MO_['m'][k]['nv']; me=D.meshes.new(k); me.from_pydata(np.zeros((nv,3)).tolist(),[],idx.tolist()); [me.materials.append(x) for x in M]; me.polygons.foreach_set('material_index',mt.astype(np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(idx),bool)); o=obj('akt',me); col.objects.link(o); s.m.append((o,nv))
    def klatka(s,f):
        b=np.fromfile(f'{s.d}/{f:04d}.bin','<f4').reshape(-1,6); i=0
        for o,n in s.m:
            q=b[i:i+n]; i+=n; me=o.data; me.vertices.foreach_set('co',q[:,:3].ravel()); nn=q[:,3:]/np.maximum(1e-6,np.linalg.norm(q[:,3:],axis=1,keepdims=True)); me.normals_split_custom_set_from_vertices(nn.tolist()); me.update(); o.update_tag()
def smuga(T,t0,t1,yy=-.05):
    for h in(0,1):
        q=[(t,p[h]) for t,p in T if t0<=t<=t1]
        if len(q)<4: continue
        vs=[]
        for i,(t,(a,b,c,d)) in enumerate(q): u=i/(len(q)-1); vs+=[(a,yy,b),(a+(c-a)*.62*u,yy,b+(d-b)*.62*u)]
        me=D.meshes.new('smuga'); me.from_pydata(vs,[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(q)-1)]); obj('smuga',me,D.materials['cyan' if h else 'cyanj'])
def odlamki(u,XW):
    R=random.Random(9); g=Geo(); c=V((XW-.1,-.05,1.3)); mt=[toon('odlam',.9),toon('ciemny',.05),MT['cyan']]
    for k in range(90):
        d=V((R.gauss(.5,.8),R.gauss(-.1,.7),R.gauss(.35,.75))).normalized(); s=R.uniform(1.5,6.5); l=c+d*(.12+s*u*(1-.6*u))+V((0,0,-4.9*u*u)); r=R.uniform(.015,.06)*(1-.5*min(1,u)); l.z=max(.04,l.z); g.m=M.Translation(l)@M.Rotation(k+u*9*R.uniform(-1,1),4,d); g.add(mt[0 if k%5<2 else 1 if k%5<3 else 2],[(r*2,0,0),(-r,r,0),(-r,-r,0),(0,0,r*.7)],[(0,1,2),(0,1,3),(1,2,3),(2,0,3)])
    g.m=M()
    if u<.2:
        for k in range(16): a=k*2*pi/16+.2; l=R.uniform(.35,.95)*(u*7+.35); g.rod(MT['cyanj'],c+V((cos(a)*.08,-.1,sin(a)*.08)),c+V((cos(a)*l,-.1,sin(a)*l)),.028*(1-u*4.5),5,.002)
    g.out(); point(c+V((-.1,-.8,.1)),240*max(0,1-u*2.6)+10,(.1,.5,1))
def fA(fr,out,w,h,smp):
    ME=json.load(open('aA/meta.json')); XW=ME[71]['ex']; reset(); materialy(); s=setup(w,h,smp); sky(.78,.34); ulica(); ksiezyc((31,250,58),27); AK=swiatla(); ob=Obsada('aA',ME[0],AK); T=[q for m in ME for q in m['tips']]
    x0=lambda f:ME[f]['x']; cam((0,-9,1),(0,0,1))
    for f in fr:
        t=ME[f]['t']; pada(t); ob.klatka(f); before=set(D.objects); 
        if 2.64<t<3.35: smuga(T,max(2.64,t-.16 if t<3 else 2.84+(t-3)*1.4),min(t,3.2))
        if t>=2.98: odlamki(t-2.98,XW)
        TT=f/24; u=ease(min(1,max(0,(TT-3.02)/1.7))); xs=np.mean([x0(max(0,min(len(ME)-1,f+k))) for k in range(-4,5)]); x=xs; ax=x+1.7*(1-u)+.75*u; a=-.12+.95*u; r=8.2-3.1*u; c=V((ax,0,1.32-.1*u)); pz=1.05-.45*u; cam(c+V((-sin(a)*r,-cos(a)*r,pz-1.22)),c+V((0,0,.2-.2*u)),32+3*u)
        rend(s,out,f); czysc(set(D.objects)-before)
def fB(fr,out,w,h,smp):
    ME=json.load(open('aB/meta.json')); FOG.update(a=16,b=120,c=.5); reset(); materialy(); s=setup(w,h,smp); sky(.5,.2); ulica(4,-14,60,False); naprzeciw(); ksiezyc((300,12,78),50,7,'x'); AK=swiatla(rim=(-.8,.42,-.4),front=(-.75,-.6,-.45),k=1,env=(-.78,.3,-.5),e=5.4)
    g=Geo(); R=random.Random(2); Q=(1.2,-2.6)
    for k in range(64):
        a,b=[2*pi*q/64 for q in(k,k+1)]; r=1.5+.03*sin(k*3); g.add(MT['cyan'],[(Q[0]+cos(q)*l,Q[1]+sin(q)*l,.012) for q,l in((a,r),(a,r+.05),(b,r+.05),(b,r))],[(0,1,2,3)])
    for k in range(22):
        a=R.uniform(0,2*pi); p=V((Q[0]+cos(a)*1.55,Q[1]+sin(a)*1.55,.012)); 
        for q in range(5): a+=R.uniform(-.5,.5); n=p+V((cos(a),sin(a),0))*R.uniform(.12,.34); z=V((-sin(a),cos(a),0))*.014*(1-q/6); g.add(MT['cyan'],[p-z,p+z,n+z*.7,n-z*.7],[(0,1,2,3)]); p=n
    g.out(); ob=Obsada('aB',ME[0],AK); cam((0,-9,1),(0,0,1))
    for f in fr:
        T=f/24; pada(T); ob.klatka(f); before=set(D.objects); u=ease(min(1,max(0,(T-1.12)/.2)))
        if u>0: point((Q[0]+.35,Q[1],1.6),75*u*(1+2.2*max(0,1-abs(T-1.35)*4)),(.1,.5,1))
        point((Q[0],Q[1],.25),16+5*sin(T*9),(.1,.5,1)); e=T/3.4; cam((-3.9+1.15*e,-3.75+.25*e,.5+.12*e),(4.5,-1.55,1.95),25); rend(s,out,f); czysc(set(D.objects)-before)
def fC(fr,out,w,h,smp):
    ME=json.load(open('aC/meta.json')); FOG.update(a=9,b=60,c=.8); reset(); materialy(); s=setup(w,h,smp); sky(.22,.22); s.camera=None; g=Geo(); R=random.Random(6)
    g.m=M.Translation((-9,4.2,-3.5)); facade(g,R,20,30,MT['mur3'],.45,esc=True); g.m=M.Translation((-6.5,-14,-3.5))@M.Rotation(pi/2,4,'Z'); facade(g,R,30,26,MT['mur'],.4,ac=True); g.m=M(); g.out()
    ksiezyc((-150,70,175),34,5); c=D.collections.new('aktorzy'); A=sun((.55,.75,-.38),13); lacz(A,c); B=sun((-.9,.3,-.25),9); lacz(B,c); sun((.4,.65,-.6),4.2)
    deszcz(0,-.6,260,5,(6,4,4),.05); ob=Obsada('aC',ME[0],c); Z=M.Rotation(-pi/2+.42+.24,4,'Z')
    for o,_ in ob.m: o.matrix_world=Z
    cam((0,-3,1),(0,0,1))
    for f in fr:
        T=f/24; pada(T); ob.klatka(f); before=set(D.objects); u=ease(min(1,T/2.2)); fl=max(0,1-abs(T-2.0)*2.8)+max(0,1-abs(T-2.45)*5)*.8; point((.25,-1.5,.95),4+75*fl,(.08,.5,1))
        hd=Z@V(ME[f]['hd']); h0=Z@V(ME[0]['hd']); q=h0+(hd-h0)*.95; cam(q+V((.42-.12*u,-1.16+.12*u,-.24)),q+V((-.08+.04*u,0,.085)),50,.06); rend(s,out,f); czysc(set(D.objects)-before)
def rend(s,out,f): bez_swiatla(); s.render.filepath=f'{out}/{f:04d}.png'; a=time.time(); bpy.ops.render.render(write_still=True); print('KL',f,round(time.time()-a,1),flush=True)
if __name__=='__main__':
    o=sys.argv[2]; os.makedirs(o,exist_ok=True); q=sys.argv[3]; fr=list(range(*map(int,q.split(':')))) if ':' in q else [int(x) for x in q.split(',')]; fr=[f for f in fr if not os.path.exists(f'{o}/{f:04d}.png')]; {'A':fA,'B':fB,'C':fC}[sys.argv[1]](fr,o,1280,544,int(sys.argv[4]) if len(sys.argv)>4 else 6)
