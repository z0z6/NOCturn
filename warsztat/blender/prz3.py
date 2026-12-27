"""Przejścia przez metro. P4: schodami w dół, kamera ucieka przed bohaterem. P5: schodami w górę na most, kamera okrąża go o 270 stopni"""
import sys; KT=sys.argv[1]; from prz import *; import prz as PZ; from swiat3 import *; from kit import DESZCZ
ME=json.load(open(f'a{KT}/meta.json')); NF=len(ME); TK=NF/FPS; PZ.ME=ME; sm=lambda a,b,t:gl((t-a)/(b-a)); ZOOM=3000.; T=TK
if KT=='P4': HOLD,SW,OUT=1.3,(5.05,7.0),1.75
else: HOLD,SW,OUT=1.3,(5.1,7.1),1.75
def podloga(p):
    """wysokość gruntu pod kamerą"""
    if KT=='P4':
        x=p.x-X4
        if x<3.6: return 0
        return -HM*(x-3.6)/BM if x<3.6+BM and abs(p.y-Y5)<2.8 else -HM
    d=Y5-3.6-p.y
    if abs(p.x-X6)<2.8 and d>0: return min(0,-HM*(1-d/BM))
    return -HM if d<=0 or HZ[0]<-5.5 else 0
HZ=[0]
def tor(f):
    t=f/FPS; m=ME[f]; H=V((m['x'],m['hy'],m.get('gz',ME[1]['gz']))); k=sm(0,1.7,t)*(1-sm(T-OUT,T-.05,t)); q=sm(0,2.0,t)*(1-sm(T-2.0,T,t))
    if KT=='P4':
        th=pi/2*(1-sm(*SW,t))-.2*sin(pi*sm(.2,3.4,t)); w=sm(1.0,2.6,t)*(1-sm(4.6,6.2,t)); D0=5.6+.8*w; h0=4.0+.5*w; ph1=rad(-4)-rad(12)*w; up=265/120*(1-q)+(1.5+.25*w)*q; roll=.055*sin(pi*sm(4.4,7.4,t)); lead=1.494*(1-q)+.35*q
    else:
        th=pi/2*sm(.05,1.9,t)+pi/2*sm(1.75,3.6,t)+pi/2*sm(*SW,t); w=sm(2.7,4.4,t)*(1-sm(5.6,7.0,t)); z_=sm(3.9,5.2,t)*(1-sm(6.0,7.2,t)); D0=5.2+1.3*w+1.2*z_; h0=3.9+.7*w; ph1=rad(-3)-rad(9)*sm(2.2,3.2,t)*(1-sm(3.6,4.8,t))+rad(15)*z_; up=265/120*(1-q)+1.5*q; roll=-.06*sin(pi*sm(1.2,3.6,t))+.05*sin(pi*sm(4.6,7.2,t)); lead=1.494*(1-q)+.3*q
    D_=math.exp(math.log(ZOOM)*(1-k)+math.log(D0)*k); h=830/120*(1-k)+h0*k; ph=rad(7)*(1-k)+ph1*k; r=V((cos(th),sin(th),0)); f0=V((-sin(th),cos(th),0)); Up=f0*sin(ph)+V((0,0,1))*cos(ph); C=H+f0*.12+r*lead+Up*up
    for _ in range(3):
        F_=f0*cos(ph)-V((0,0,1))*sin(ph); P=C-F_*D_; HZ[0]=H.z; g=podloga(P) if D_<40 else -99; ph=max(ph,math.asin(max(-1,min(1,(g+.5-C.z)/D_))))
    F_=f0*cos(ph)-V((0,0,1))*sin(ph); Up=f0*sin(ph)+V((0,0,1))*cos(ph); return C-F_*D_,F_,Up,D_,h,th,k,roll
PZ.tor_kamery=tor
def ptaki3(tau):
    R=random.Random(9); g=Geo(); m=toon('mewa',.9) if KT=='P5' else toon('czern',0); p1,v1,t1=(V((X4+15,Y5,-HM+.1)),V((5.5,-.5,2.6)),2.3) if KT=='P4' else (V((X6-6,Y6-14,2.6)),V((1.4,-2.6,1.2)),2.8)
    for k in range(26):
        u=tau-t1-R.uniform(0,.55); p0=p1+V((R.uniform(-3.5,1.5),R.uniform(-2.2,2.2),0)) if KT=='P4' else p1+V((R.uniform(-4,16),R.uniform(-26,2),R.uniform(0,5))); v=v1*R.uniform(.6,1.2)+V((R.uniform(-1.5,1.5),R.uniform(-2.2,2.2),R.uniform(-.4,1.4))); L=(.32 if KT=='P4' else .5)+.1*R.random()
        if KT=='P4':
            if u<0 or u>1.9: continue
            p0.z=-HM+.1+max(0,(X4+17.3-p0.x))*HM/BM
        elif u<-1.3: continue
        p=p0+v*(u*(.55+.5*min(1,u)) if KT=='P4' else u+1.3); d=v.normalized()
        if (p-bpy.context.scene.camera.matrix_world.translation).length<3.6: continue
        s=d.cross(V((0,0,1))).normalized(); w=sin(u*(24 if KT=='P4' else 8)+k*1.9); z=V((0,0,1)); c=p+z*.12
        g.add(m,[c+d*.2,c-d*.24,c+s*L*.55+z*w*L*.35+d*.05,c+s*L+z*w*L*.95-d*.12,c-s*L*.55+z*w*L*.35+d*.05,c-s*L+z*w*L*.95-d*.12,c-d*.36+s*.07,c-d*.36-s*.07],[(0,1,2),(2,1,3),(0,4,1),(4,5,1),(1,6,7)])
    return g.out()
def smieci(tau):
    """gazety i strzępy papieru niesione przeciągiem po peronie"""
    R=random.Random(3); g=Geo(); a,b=toon('papier',.75),toon('ciemny',.05)
    for k in range(46):
        u0=R.uniform(-30,30); v=R.uniform(-4,2.6); sp=R.uniform(3.5,7.5); u=u0+sp*(tau if KT=='P4' else tau+2); z=.12+R.uniform(0,1.9)+.5*sin(tau*R.uniform(1,2.4)+k); s=R.uniform(.05,.17); c=V((X5+u+(-4 if KT=='P4' else 40),Y5+v,-HM+max(.06,z)))
        if c.x<X5+3.8 or c.x>X5+83 or (c-bpy.context.scene.camera.matrix_world.translation).length<4.2: continue
        E=M.Rotation(tau*R.uniform(3,9)+k,3,V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()); g.add(a if k%4 else b,[c+E@V(q) for q in((-s,-s*.7,0),(s,-s*.7,s*.2),(s,s*.7,0),(-s,s*.7,s*.25))],[(0,1,2,3)])
    return g.out()
def kroki3():
    r=[]
    for n in('stL','stP'):
        d=1
        for a in ME[1:]:
            z=a[n][2]-(a['gz']+a['nach']*((a[n][0]-a['x'])*cos(a['psi'])+(a[n][1]-a['hy'])*sin(a['psi'])) if not a['sch'] else a['gz'])
            if z<.085 and d: r.append((a['t'],V((a[n][0],a[n][1],a['gz']+.02)),a['psi'],a['sch'],a['gz']>-1)); d=0
            if z>.16: d=1
    return sorted(r,key=lambda q:q[0])
def grupa(f):
    a=set(D.objects); f(); return list(set(D.objects)-a)
def scena3(smp,w,h):
    FOG.update(a=9e5,b=9.9e5,c=.6); reset(); materialy(); s=setup(w,h,smp); sky(.6,.3); s.render.film_transparent=False; s.render.image_settings.color_mode='RGB'; niebo(); NODY.clear(); G={}
    if KT=='P4':
        G['gora']=grupa(lambda:(nabrzeze(),zejscie(),daleko(-62,-46,90,230,5,(12,22)))); G['metro']=grupa(lambda:(metro(),sciana_metra(0,-6,84))); G['strop']=grupa(lambda:metro_strop())
        for o in G['gora']:
            if o.data and o.data.materials and o.data.materials[0].name in('mokro','beton','woda','sklep'): o.visible_shadow=False
    else:
        G['metro']=grupa(lambda:(metro(),sciana_metra(6.97,-6,84))); G['strop']=grupa(lambda:metro_strop()); G['schody']=grupa(schody_most); G['gora']=grupa(lambda:(most(False),rzeka())); G['blisko']=grupa(lambda:(most_dalej(),rzeka(-60,-8,7),rzeka(60,170,8)))
        for k in('gora','blisko'):
            for o in G[k]:
                if o.data and o.data.materials and o.data.materials[0].name in('mokro','beton','woda','pasy'): o.visible_shadow=False
    kol=D.collections.new('bohater_k'); s.collection.children.link(kol); U2.mats=mat_boh; ob=U2.Obsada(f'a{KT}',ME[1],kol)
    for x,_ in ob.m:
        if x.name in s.collection.objects: s.collection.objects.unlink(x)
    a_=90 if KT=='P4' else 180; Q=M.Rotation(rad(a_),4,'Z'); przed=set(D.objects); R_=27 if KT=='P4' else 34; ksiezyc((0,0,0),R_,6); c=V((-160,Y5+16,52)) if KT=='P4' else V((X6-26,Y6-205,62))
    for o in set(D.objects)-przed:
        if o.name.startswith('cut'): o.parent=[x for x in D.objects if x.name.startswith('ks')][-1]; o.matrix_parent_inverse=M()
        else:
            o.matrix_world=M.Translation(c)@Q@o.matrix_basis; o.visible_shadow=o.visible_diffuse=False; o.visible_glossy=KT=='P5'
            if o.name.startswith('ks'): o.data.shade_smooth()
    m=MT.get('ksiezyc') or D.materials['ksiezyc']
    for n in m.node_tree.nodes:
        if n.type=='VECT_MATH': n.inputs[1].default_value=(Q.to_3x3()@V((.5,-.8,.42))).normalized()
        if n.type=='MAP_RANGE':
            if abs(n.inputs[1].default_value-.25)<1e-4: n.inputs[1].default_value=.2; n.inputs[2].default_value=.23; n.inputs[3].default_value=.6; n.inputs[4].default_value=1
            else: n.inputs[3].default_value=.13; n.inputs[4].default_value=.62
        if n.type=='TEX_VORONOI': n.inputs['Scale'].default_value=.075*34/R_
    def snopy(T,L,du,v,z=5.6):
        for u in L: p=T@V((u+du,v,0)); o=snop(0,0,z,2.6); o.location=(p.x,p.y,p.z+z/2)
    G['snop_m']=grupa(lambda:snopy(T5,LAMPY5,1.35,1.6,5.3))
    if KT=='P4': G['snop_g']=grupa(lambda:snopy(T4,LAMPY4,1.1,2.4)); deszcz(-6,Y5-4,560,5,(26,34,14),.05)
    else: G['snop_g']=grupa(lambda:snopy(T6,LAMPY6,1.1,2.4)); deszcz(X6,Y6-24,620,5,(26,40,14),.42)
    S=sun((-.72,.4,-.62),5.6); W_=wypelnienie(); K=kroki3(); print('KROKI',json.dumps([next(i for i,a in enumerate(ME) if a['t']>=t)/30 for t,*_ in K])); return s,dict(ob=ob,S=S,W=W_,K=[(a,b,c_) for a,b,c_,sc,gr in K if not sc and gr],kol=kol,G=G,jest={k:True for k in G})
def metro_strop():
    """sklepienie nad peronem zamyka stację, gdy kamera jest w środku; nad schodami na most jest otwarte"""
    g=Geo(); g.m=T5; sk=emit('stropj',.075,1,0); tr=emit('zebro',.3,1,0); n=12; P=[(-9+cos(pi-pi/2*i/n)*4,3.6+2.7*sin(pi/2*i/n)) for i in range(n+1)]+[(5.6,6.3)]; Pk=[(-3.1,6.3),(5.6,6.3)]
    ZAK=((3.6,71.7,P),(71.7,77.9,Pk),(77.9,84,P)) if KT=='P5' else ((3.6,84,P),)
    for x0,x1,Q in ZAK:
        m=len(Q); g.add(sk,[(x,b,z) for x in(x0,x1) for b,z in Q],[(i,i+1,m+1+i,m+i) for i in range(m-1)])
        if Q is P: g.box(kafelki('kafelki2',.42),x0,-13.1,-.1,x1-x0,.3,3.9)
    if KT=='P4': g.box(kafelki(),3.3,-13,-.1,.3,7.4,6.6)
    g.box(kafelki(),84,-13,-.1,.4,16.1,6.6)
    for k in range(13):
        u=5.0+6.4*k-.17; Q=Pk if KT=='P5' and 71.5<u<78 else P
        for (b,z),(c,w) in zip(Q,Q[1:]): g.add(tr,[(u+q,b+.05,z-.1) for q in(0,.34)]+[(u+q,c+.05,w-.1) for q in(.34,0)],[(0,1,2,3)])
    [o_cichy(o) for o in g.out()]
def pokaz(Z,k,tak):
    if Z['jest'][k]==tak: return
    Z['jest'][k]=tak
    for o in Z['G'][k]: o.location.z+=600 if tak else -600
def klatka3(s,Z,f,out):
    th,k=ustaw(f); tau=ME[f]['t']; t=f/FPS; Z['ob'].klatka(f); R_=M.Rotation(th,3,'Z'); pada(t*.8+3)
    # to, czego gra nie pokazuje, znika i pojawia się wtedy, gdy kamera patrzy w inną stronę
    if KT=='P4': pokaz(Z,'gora',t<SW[1]-.35); pokaz(Z,'snop_g',t<SW[1]-.35); pokaz(Z,'strop',t<SW[1]-.1)
    else: pokaz(Z,'strop',HOLD<t<6.6); pokaz(Z,'schody',t>HOLD); pokaz(Z,'gora',t>2.72); pokaz(Z,'snop_g',t>2.72); pokaz(Z,'blisko',2.72<t<SW[1]-.25); pokaz(Z,'snop_m',t<6.0)
    if KT=='P5' and t<2.72:
        for a in DESZCZ: a[0].location.z-=600; a[1].location.z-=600
    for inp,v in NODY: inp.default_value=R_@v
    u=sm(.8,T-1.2,t); a,b=(WY[4],WY5) if KT=='P4' else (WY5,WY6); Z['S'].rotation_euler=(R_@V((-.72,.4,-.62))).to_track_quat('-Z','Y').to_euler(); Z['W'].data.energy=a+(b-a)*u; Z['W'].rotation_euler=(R_@V((.1,.85,-.5))).to_track_quat('-Z','Y').to_euler()
    przed=set(D.objects); ptaki3(tau); bryzgi(tau,Z['K']); smieci(tau); bez_swiatla(); s.render.resolution_percentage=rozmiar(f,NF); s.render.filepath=f'{out}/{f:04d}.png'; q=time.time(); bpy.ops.render.render(write_still=True); print('KL',f,round(time.time()-q,1),flush=True); U2.czysc(set(D.objects)-przed)
if __name__=='__main__':
    out=sys.argv[2]; os.makedirs(out,exist_ok=True); q=sys.argv[3]; w=int(sys.argv[4]) if len(sys.argv)>4 else 1600; fr=list(range(*map(int,q.split(':')))) if ':' in q else [int(x) for x in q.split(',')]; fr=[f for f in fr if f<NF and not os.path.exists(f'{out}/{f:04d}.png')]
    if fr:
        s,Z=scena3(6,w,w//2)
        for f in fr: klatka3(s,Z,f,out)
