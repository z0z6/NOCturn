"""Przejścia po schodach. P2: w górę, kamera biegnie za bohaterem. P3: w dół, kamera wysoko nad nim"""
import sys; KT=sys.argv[1]; from prz import *; import prz as PZ; from swiat2 import *; import swiat2 as S2
ME=json.load(open(f'a{KT}/meta.json')); NF=len(ME); TK=NF/FPS; PZ.ME=ME; sm=lambda a,b,t:gl((t-a)/(b-a))
ZOOM=3000.
def podloga(x,y):
    """wysokość gruntu pod kamerą"""
    if KT=='P2':
        if abs(y-Y3)<2.8 and 62.4<x<72.4: return H3*(72.4-x)/9.99
        return H3 if x<70.4 and y>72.8 else 0
    if abs(x-X4)<2.8 and Y3+3.6<y<Y3+13.6: return H3*(1-(y-Y3-3.6)/9.99)
    return H3 if y<Y3+3.6 or (y<Y3+13.6 and x>6) else 0
def tor(f):
    t=f/FPS; m=ME[f]; H=V((m['x'],m['hy'],m.get('gz',ME[1]['gz']))); T=TK
    if KT=='P2':
        th=pi/2+pi/2*sm(3.75,6.75,t); k=sm(0,1.7,t)*(1-sm(T-1.6,T-.05,t)); D_=math.exp(math.log(ZOOM)*(1-k)+math.log(5.3)*k); h=830/120*(1-k)+4.1*k; ph=rad(7)*(1-k)+rad(-12)*k*(1-.5*sm(3.8,5.2,t)); q=sm(0,2.0,t)*(1-sm(T-2.1,T,t)); lead=1.494*(1-q)+.25*q; up=265/120*(1-q)+1.55*q; roll=.05*sin(pi*sm(3.7,6.4,t))
    else:
        th=pi-pi/2*sm(.05,2.6,t)-.33*sm(1.0,3.0,t)*(1-sm(3.6,T-.9,t)); k=sm(0,1.6,t)*(1-sm(T-1.8,T-.05,t)); w=sm(.5,2.3,t)*(1-sm(3.5,T-.7,t)); D_=math.exp(math.log(ZOOM)*(1-k)+math.log(7.2+3.6*w)*k); h=830/120*(1-k)+(4.1+2.0*w)*k; ph=rad(7)*(1-k)+rad(-3)*k; ph=ph+(rad(29)-ph)*w; q=sm(0,1.9,t)*(1-sm(T-2.1,T,t)); lead=1.494*(1-q)+.6*q; up=265/120*(1-q)+1.35*q; roll=-.06*sin(pi*sm(.3,3.2,t))
    r=V((cos(th),sin(th),0)); f0=V((-sin(th),cos(th),0)); Up=f0*sin(ph)+V((0,0,1))*cos(ph); C=H+f0*.12+r*lead+Up*up
    for _ in range(3):
        F_=f0*cos(ph)-V((0,0,1))*sin(ph); P=C-F_*D_; g=podloga(P.x,P.y) if D_<60 else H.z
        ph=max(ph,math.asin(max(-1,min(1,(g+.45-C.z)/D_))))
    F_=f0*cos(ph)-V((0,0,1))*sin(ph); Up=f0*sin(ph)+V((0,0,1))*cos(ph); return C-F_*D_,F_,Up,D_,h,th,k,roll
PZ.tor_kamery=tor
def ptaki2(tau):
    R=random.Random(7); g=Geo(); dk=toon('czern',0); wh=toon('mewa',.9); g0=(V((62.5,Y3-1.5,H3)),V((-7,2.0,2.2)),2.35,dk) if KT=='P2' else (V((X4-7,Y3+10,2.0)),V((-2.4,3.4,1.5)),1.3,wh)
    for k in range(26):
        t0=g0[2]+R.uniform(0,.6); u=tau-t0; p0=g0[0]+V((R.uniform(-5,1),R.uniform(-3,6),R.uniform(0,.3))) if KT=='P2' else g0[0]+V((R.uniform(-9,1),R.uniform(-8,12),R.uniform(0,2.5)))
        v=g0[1]*R.uniform(.6,1.25)+V((R.uniform(-1.5,1.5),R.uniform(-3,2.5),R.uniform(-.4,1.6)))
        if u<0 and KT=='P2': u=0
        if u<-1.2: continue
        p=p0+v*max(0,u)*(.55+.55*min(1,max(0,u))) if KT=='P2' else p0+v*(u+1.2); d=v.normalized(); s=d.cross(V((0,0,1))).normalized(); w=sin(u*(24 if KT=='P2' else 9)+k*1.9)*(1 if u>0 or KT=='P3' else .1); z=V((0,0,1)); L=(.34 if KT=='P2' else .55)+.1*R.random(); c=p+z*.12
        g.add(g0[3],[c+d*.2,c-d*.24,c+s*L*.55+z*w*L*.35+d*.05,c+s*L+z*w*L*.95-d*.12,c-s*L*.55+z*w*L*.35+d*.05,c-s*L+z*w*L*.95-d*.12,c-d*.36+s*.07,c-d*.36-s*.07],[(0,1,2),(2,1,3),(0,4,1),(4,5,1),(1,6,7)])
    return g.out()
def kroki2():
    r=[]
    for n in('stL','stP'):
        d=1
        for a in ME[1:]:
            z=a[n][2]-(a['gz']+a['nach']*((a[n][0]-a['x'])*cos(a['psi'])+(a[n][1]-a['hy'])*sin(a['psi'])) if not a['sch'] else a['gz'])
            if z<.085 and d: r.append((a['t'],V((a[n][0],a[n][1],a['gz']+.02+a['nach']*((a[n][0]-a['x'])*cos(a['psi'])+(a[n][1]-a['hy'])*sin(a['psi'])))),a['psi'],a['sch'])); d=0
            if z>.16: d=1
    return sorted(r,key=lambda q:q[0])
def scena2(smp,w,h):
    FOG.update(a=9e5,b=9.9e5,c=.6); reset(); materialy(); s=setup(w,h,smp); sky(.6,.3); s.render.film_transparent=False; s.render.image_settings.color_mode='RGB'; niebo(); NODY.clear()
    if KT=='P2': ulica1(False); ulica2(84.4); dachy(); panorama(); daleko(-80,-40,86,130,5,(6,10))
    else: dachy(); nabrzeze(); panorama(27.0); daleko(-62,-46,30,170,5,(12,22))
    kol=D.collections.new('bohater_k'); s.collection.children.link(kol); U2.MO_=json.load(open('../ruch/modele.json')); U2.mats=mat_boh; ob=U2.Obsada(f'a{KT}',ME[1],kol)
    for x,_ in ob.m:
        if x.name in s.collection.objects: s.collection.objects.unlink(x)
    Q=M.Rotation(rad(90),4,'Z'); przed=set(D.objects); R_=26 if KT=='P2' else 30; ksiezyc((0,0,0),R_,6); c=V((62-150,Y3+7,H3+41)) if KT=='P2' else V((-175,Y3+34,112))
    for o in set(D.objects)-przed:
        if o.name.startswith('cut'): o.parent=[x for x in D.objects if x.name.startswith('ks')][-1]; o.matrix_parent_inverse=M()
        else:
            o.matrix_world=M.Translation(c)@Q@o.matrix_basis; o.visible_shadow=o.visible_diffuse=False; o.visible_glossy=KT=='P3'
            if o.name.startswith('ks'): o.data.shade_smooth()
    m=MT.get('ksiezyc') or D.materials['ksiezyc']
    for n in m.node_tree.nodes:
        if n.type=='VECT_MATH': n.inputs[1].default_value=(Q.to_3x3()@V((.5,-.8,.42))).normalized()
        if n.type=='MAP_RANGE':
            if abs(n.inputs[1].default_value-.25)<1e-4: n.inputs[1].default_value=.2; n.inputs[2].default_value=.23; n.inputs[3].default_value=.6; n.inputs[4].default_value=1
            else: n.inputs[3].default_value=.13; n.inputs[4].default_value=.62
        if n.type=='TEX_VORONOI': n.inputs['Scale'].default_value=.075*34/R_
    for T,L,zz in((TT,L2['lampy'],0),(T3,LAMPY3,0),(T4,LAMPY4,0)):
        if (KT=='P2' and T is T4) or (KT=='P3' and T is TT): continue
        for u in L: p=T@V((u+1.1,2.2 if T is TT else 2.4,0)); o=snop(0,0,5.6,2.6); o.location=(p.x,p.y,p.z+2.8)
    dz=(66,Y3-2,520,5,(26,22,14)) if KT=='P2' else (X4,Y3+8,520,5,(26,34,14)); deszcz(*dz,.05); S=sun((-.72,.4,-.62),5.6); W_=wypelnienie(); K=kroki2(); print('KROKI',json.dumps([next(i for i,a in enumerate(ME) if a['t']>=t)/30 for t,*_ in K])); return s,dict(ob=ob,S=S,W=W_,K=[(a,b,c_) for a,b,c_,sc in K if not sc],kol=kol)
STARE=os.environ.get('STARE')   # katalog gotowych klatek: liczy się tylko prostokąt wokół bohatera, reszta zostaje
def wycinek(s,Z):
    from bpy_extras.object_utils import world_to_camera_view as wk
    bpy.context.view_layer.update(); o=Z['ob'].m[0][0]; P=[wk(s,s.camera,v.co) for v in list(o.data.vertices)[::23]]; x0,x1,y0,y1=min(p.x for p in P),max(p.x for p in P),min(p.y for p in P),max(p.y for p in P); a,b=x1-x0,y1-y0
    r=s.render; r.use_border=r.use_crop_to_border=True; r.border_min_x=max(0,x0-a*.35-.02); r.border_max_x=min(1,x1+a*.35+.02); r.border_min_y=max(0,y0-b*1.15); r.border_max_y=min(1,y1+b*.12+.01)
def wklej(s,f,out):
    import cv2
    r=s.render; n=f'{out}/{f:04d}.png'; k=cv2.imread(n); t=cv2.imread(f'{STARE}/{f:04d}.png'); h,w=t.shape[:2]; X=round(r.border_min_x*w); Y=h-round(r.border_min_y*h)-k.shape[0]; X=min(X,w-k.shape[1]); Y=max(0,Y); t[Y:Y+k.shape[0],X:X+k.shape[1]]=k; cv2.imwrite(n,t)
def klatka2(s,Z,f,out):
    th,k=ustaw(f); tau=ME[f]['t']; t=f/FPS; Z['ob'].klatka(f); R_=M.Rotation(th,3,'Z'); pada(t*.75+3)
    for inp,v in NODY: inp.default_value=R_@v
    u=sm(.8,TK-1.2,t); a,b=((WY[2],WY[3]) if KT=='P2' else (WY[3],WY[4])); Z['S'].rotation_euler=(R_@V((-.72,.4,-.62))).to_track_quat('-Z','Y').to_euler(); Z['W'].data.energy=a+(b-a)*u; Z['W'].rotation_euler=(R_@V((.1,.85,-.5))).to_track_quat('-Z','Y').to_euler()
    przed=set(D.objects); ptaki2(tau); bryzgi(tau,Z['K']); bez_swiatla(); s.render.resolution_percentage=rozmiar(f,NF); s.render.filepath=f'{out}/{f:04d}.png'; q=time.time(); STARE and wycinek(s,Z); bpy.ops.render.render(write_still=True); STARE and wklej(s,f,out); print('KL',f,round(time.time()-q,1),flush=True); U2.czysc(set(D.objects)-przed)
if __name__=='__main__':
    out=sys.argv[2]; os.makedirs(out,exist_ok=True); q=sys.argv[3]; w=int(sys.argv[4]) if len(sys.argv)>4 else 1600; fr=list(range(*map(int,q.split(':')))) if ':' in q else [int(x) for x in q.split(',')]; fr=[f for f in fr if f<NF and not os.path.exists(f'{out}/{f:04d}.png')]
    if fr:
        s,Z=scena2(6,w,w//2)
        for f in fr: klatka2(s,Z,f,out)
