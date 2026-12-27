"""Przejście: bohater skręca za róg, kamera okrąża go o 90 stopni i zjeżdża z rzutu równoległego do perspektywy i z powrotem"""
import json; from swiat import *; import ujecia2 as U2
ME=json.load(open('aP/meta.json')) if os.path.exists('aP/meta.json') else [0]; NF=len(ME); FPS=30; TK=NF/FPS
gl=lambda u:(lambda x:x*x*x*(x*(6*x-15)+10))(min(1,max(0,u)))
def tor_kamery(f):
    t=f/FPS; m=ME[f]; hx,hy=m['x'],m['hy']; th=pi/2*gl((t-.02)/3.35)
    k=gl(t/1.5)*gl((TK-.05-t)/1.75); D_=math.exp(math.log(3000)*(1-k)+math.log(6.3)*k); h=830/120*(1-k)+3.95*k; ph=rad(7)*(1-k)+rad(-9)*k; q=gl(t/2.0)*gl((TK-t)/2.0)
    r=V((cos(th),sin(th),0)); f0=V((-sin(th),cos(th),0)); F_=f0*cos(ph)-V((0,0,1))*sin(ph); Up=f0*sin(ph)+V((0,0,1))*cos(ph)
    C=V((hx,hy,0))+f0*.12+r*(1.494*(1-q)+.35*q)+Up*(265/120*(1-q)+1.42*q); ph=max(ph,math.asin(max(-1,(.42-C.z)/D_))); F_=f0*cos(ph)-V((0,0,1))*sin(ph); Up=f0*sin(ph)+V((0,0,1))*cos(ph); return C-F_*D_,F_,Up,D_,h,th,k,-.07*sin(pi*q)*q
def ustaw(f):
    s=bpy.context.scene; P,F_,Up,D_,h,th,k,roll=tor_kamery(f); o=s.camera
    if not o: o=D.objects.new('cam',D.cameras.new('cam')); s.collection.objects.link(o); s.camera=o
    R_=F_.cross(Up); o.matrix_world=M.Translation(P)@(M((R_,Up,-F_)).transposed()@M.Rotation(roll,3,'Z')).to_4x4(); c=o.data; c.type='PERSP'; c.sensor_fit='VERTICAL'; c.sensor_height=24; c.sensor_width=48; c.lens=24*D_/h; c.clip_start=max(1.7,D_*.02 if D_>200 else 0); c.clip_end=D_+900; return th,k
NODY=[]
def mat_boh():
    """to samo cieniowanie co w grze: trzy światła o twardych krawędziach, obracane razem z kamerą"""
    r=[]
    for i,(e,a,b,c) in enumerate(U2.MO_['mat']):
        if e and a==b==c and a<1: r.append(emit(f'e{i}',.033 if a<.3 else .42,1,0)); continue   # szkło okularów
        if e: r.append(emit(f'e{i}',{0:(0,.42,1),.85:(.55,.95,1)}.get(a,(1,.02,.07)) if a!=1 or b<.5 else (1,1,1),1.5,0)); continue
        m,t,o=kit_nt(f'b{i}'); N=t.nodes.new; L=t.links.new; g=N('ShaderNodeNewGeometry')
        def krok(w,lo,hi,off=0):
            d=N('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; L(g.outputs['Normal'],d.inputs[0]); NODY.append((d.inputs[1],V(w))); d.inputs[1].default_value=w; q=N('ShaderNodeMapRange'); q.inputs[1].default_value=lo+off; q.inputs[2].default_value=hi+off; L(d.outputs['Value'],q.inputs[0]); return q.outputs[0]
        def mt(op,x,y):
            q=N('ShaderNodeMath'); q.operation=op
            for j,v in enumerate((x,y)):
                if hasattr(v,'node'): L(v,q.inputs[j])
                else: q.inputs[j].default_value=v
            return q.outputs[0]
        if c>1.5: S=(.2,-.83,.52); of=.5 if c>2.5 else 0; w=mt('MAXIMUM',.09,mt('MAXIMUM',mt('MULTIPLY',krok(S,.47,.51,of),.503),mt('MULTIPLY',krok(S,.19,.23,of),.236)))
        else:
            n=lambda v:tuple(V(v).normalized()); w=mt('ADD',mt('ADD',mt('MULTIPLY',krok(n((.72,-.4,.62)),.075,.105),1.46),mt('MULTIPLY',krok(n((-.8,.42,.42)),.075,.105),4.4)),mt('MULTIPLY',krok(n((.85,-.2,.5)),.075,.105),1.27)); w=mt('MULTIPLY',w,a*(.62 if a<.2 else 1))
        em=N('ShaderNodeEmission'); L(w,em.inputs[1]); L(em.outputs[0],o.inputs[0]); r.append(m)
    return r
from kit import _nt as kit_nt
def niebo():
    t=bpy.context.scene.world.node_tree; t.nodes.clear(); N=t.nodes.new; L=t.links.new; o=N('ShaderNodeOutputWorld'); b=N('ShaderNodeBackground'); g=N('ShaderNodeTexCoord'); s=N('ShaderNodeSeparateXYZ'); L(g.outputs['Generated'],s.inputs[0]); lp=N('ShaderNodeLightPath'); K=[]
    for A in(((0,.155),(.13,.115),(.3,.075)),((0,.6),(.12,.48),(.27,.3))):
        r=N('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements; e[0].color=(A[0][1],)*3+(1,); e[1].position=A[1][0]; e[1].color=(A[1][1],)*3+(1,); x=e.new(A[2][0]); x.color=(A[2][1],)*3+(1,); L(s.outputs[2],r.inputs[0]); K.append(r.outputs[0])
    m=N('ShaderNodeMix'); m.data_type='RGBA'; L(lp.outputs['Is Camera Ray'],m.inputs[0]); L(K[1],m.inputs[6]); L(K[0],m.inputs[7]); mx=N('ShaderNodeMath'); mx.operation='MAXIMUM'; L(lp.outputs['Is Camera Ray'],mx.inputs[0]); L(lp.outputs['Is Glossy Ray'],mx.inputs[1]); L(mx.outputs[0],b.inputs[1]); L(m.outputs[2],b.inputs[0]); L(b.outputs[0],o.inputs[0])
def pociag():
    g=Geo(); a=toon('wagon',.06); dk=toon('ciemny',.05); tr=toon('listwa',.7); y=0
    for w in range(2):
        g.box(a,XH-4.95,y,5.98,2.0,10.2,2.5); g.box(dk,XH-4.85,y+.2,8.48,1.8,9.8,.18); g.box(tr,XH-4.97,y,6.75,2.04,10.2,.07); g.box(dk,XH-4.8,y+.6,5.7,1.7,2.2,.3); g.box(dk,XH-4.8,y+7.4,5.7,1.7,2.2,.3)
        for xx in(XH-2.95,XH-4.99): g.box(dk,xx,y+.3,6.98,.04,9.6,1.1); [g.box(MT['okno'],xx-.01,y+.5+k*1.55,7.08,.06,1.3,.9) for k in range(6)]; g.box(MT['cyan'],xx-.01,y+.4,6.2,.06,9.4,.09)
        y+=10.5
    g.box(MT['okno'],XH-4.7,y-.32,7.0,.7,.05,1.0); g.box(MT['okno'],XH-3.8,y-.32,7.0,.7,.05,1.0); [g.rod(MT['okno'],(XH-3.95+s,y-.33,6.4),(XH-3.95+s,y-.25,6.4),.16,12) for s in(-.6,.6)]
    return g.out()
def ptaki(tau):
    R=random.Random(4); g=Geo(); m=toon('czern',0)
    for k in range(22):
        t0=1.05+R.uniform(0,.5); u=tau-t0; p0=V((70.6+R.uniform(-2.5,.4),5.2+R.uniform(-.3,3),8.2)) if k%2 else V((72.8+R.uniform(-1,1.8),3+R.uniform(-3,6),6.1)); v=V((R.uniform(1.5,5),R.uniform(-6.5,-2.5),R.uniform(1.6,4.2)))
        if u<0 or u>2.6: continue
        p=p0+v*u*(.6+.5*min(1,u)); d=v.normalized(); s=d.cross(V((0,0,1))).normalized(); w=sin(u*26+k*1.9); z=V((0,0,1)); L=.36+.1*R.random(); c=p
        g.add(m,[c+d*.2,c-d*.24,c+s*L*.55+z*w*L*.35+d*.05,c+s*L+z*w*L*.95-d*.12,c-s*L*.55+z*w*L*.35+d*.05,c-s*L+z*w*L*.95-d*.12,c-d*.36+s*.07,c-d*.36-s*.07],[(0,1,2),(2,1,3),(0,4,1),(4,5,1),(1,6,7)])
    return g.out()
def kroki():
    """chwile dotknięcia ziemi na zakręcie"""
    r=[]
    for n in('stL','stP'):
        d=1
        for a in ME:
            z=a[n][2]
            if z<.075 and d and .0<a['t']<4.4: r.append((a['t'],V((a[n][0],a[n][1],.02)),a.get('psi') or 0)); d=0
            if z>.16: d=1
    return r
def bryzgi(tau,K):
    g=Geo(); m=MT['okno']
    for i,(t0,p,ps) in enumerate(K):
        u=tau-t0; 
        if u<0 or u>.55: continue
        R=random.Random(i); du=ps>.03 and ps<1.55; n=44 if du else 16
        for k in range(n):
            a=R.uniform(0,2*pi); vr=R.uniform(.5,2.3)*(1.25 if du else .8); vz=R.uniform(1.0,3.5)*(1.1 if du else .7); q=p+V((cos(a)*vr*u+cos(ps)*1.0*u,sin(a)*vr*u+sin(ps)*1.0*u,vz*u-4.9*u*u))
            if q.z<.01: continue
            s=R.uniform(.012,.045)*(1-u); d=V((cos(a)*vr,sin(a)*vr,vz-9.8*u)).normalized(); w=d.cross(V((.3,.5,.8))).normalized(); g.add(m,[q+d*s*2.6,q+w*s*.7,q-w*s*.7,q-d*s*1.5],[(0,1,2),(1,3,2)])
        if du:
            r=.12+1.5*u; N_=28; g.add(MT['okno'],[(p.x+cos(2*pi*k/N_)*l,p.y+sin(2*pi*k/N_)*l,.006) for l in(r,r+.035*(1-u/.55)) for k in range(N_)],[(k,(k+1)%N_,N_+(k+1)%N_,N_+k) for k in range(N_)])
    return g.out()
SRO=int(os.environ.get('SRODEK','100'))   # środek ujęcia można liczyć w mniejszym rozmiarze (procenty); końce, które stykają się z grą, są zawsze w pełnym
def rozmiar(f,n):
    d=min(max(0,(f-8)/26),max(0,(n-10-f)/28),1); return round(100+(SRO-100)*d)
def scena(smp=6,w=1600,h=800):
    s=zbuduj(smp); s.render.film_transparent=False; s.render.image_settings.color_mode='RGB'; s.render.resolution_x=w; s.render.resolution_y=h; niebo()
    U2.mats=mat_boh; ob=U2.Obsada('aP',ME[0],D.collections.new('bohater_k'))
    s.collection.children.link(D.collections['bohater_k'])
    for x,_ in ob.m: s.collection.objects.unlink(x) if x.name in s.collection.objects else None
    Q=M.Rotation(rad(95),4,'Z'); przed=set(D.objects); ksiezyc((0,0,0),34,6); c=V((-150,-20,38))
    for o in set(D.objects)-przed:
        if o.name.startswith('cut'): o.parent=[x for x in D.objects if x.name.startswith('ks')][-1]; o.matrix_parent_inverse=M()
        else:
            o.matrix_world=M.Translation(c)@Q@o.matrix_basis; tylko_kamera(o)
            if o.name.startswith('ks'): o.data.shade_smooth()
    for m in D.materials:
        if m.name!='ksiezyc': continue
        for n in m.node_tree.nodes:
            if n.type=='VECT_MATH': n.inputs[1].default_value=(Q.to_3x3()@V((.62,-.72,.42))).normalized()
            if n.type=='MAP_RANGE': 
                if abs(n.inputs[1].default_value-.25)<1e-4: n.inputs[1].default_value=.2; n.inputs[2].default_value=.23; n.inputs[3].default_value=.6; n.inputs[4].default_value=1
                else: n.inputs[3].default_value=.13; n.inputs[4].default_value=.62
            if n.type=='TEX_VORONOI': n.inputs['Scale'].default_value=.075
    for x in(26,39.2,49.8): snop(x+1.1,2.4,5.6,2.6)
    for u in L2['lampy']: p=TT@V((u+1.1,2.2,0)); snop(p.x,p.y,5.6,2.6)
    deszcz(75,1,420,5,(16,16,8),.05); S=sun((-.72,.4,-.62),5.6); W_=wypelnienie(); PO=pociag(); K=kroki(); print('kroki',[(round(a,2),round(c,2)) for a,_,c in K]); stale=dict(ob=ob,S=S,W=W_,PO=PO,K=K); return s,stale
def klatka(s,Z,f,out):
    th,k=ustaw(f); tau=ME[f]['t']; Z['ob'].klatka(f); R_=M.Rotation(th,3,'Z'); pada(f/FPS*(.55 if k>.5 else 1)+3)
    for inp,v in NODY: inp.default_value=R_@v
    Z['S'].rotation_euler=(R_@V((-.72,.4,-.62))).to_track_quat('-Z','Y').to_euler(); Z['W'].data.energy=WYP*gl((f/FPS-.3)/1.2); Z['W'].rotation_euler=(R_@V((.1,.85,-.5))).to_track_quat('-Z','Y').to_euler()
    for o in Z['PO']: o.location=(0,-6+30*(tau-.95),0 if tau>.8 else -60)
    przed=set(D.objects); ptaki(tau); bryzgi(tau,Z['K']); bez_swiatla(); s.render.resolution_percentage=rozmiar(f,NF); s.render.filepath=f'{out}/{f:04d}.png'; a=time.time(); bpy.ops.render.render(write_still=True); print('KL',f,round(time.time()-a,1),flush=True); U2.czysc(set(D.objects)-przed)
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True); q=sys.argv[2]; fr=list(range(*map(int,q.split(':')))) if ':' in q else [int(x) for x in q.split(',')]; w=int(sys.argv[3]) if len(sys.argv)>3 else 1600; fr=[f for f in fr if not os.path.exists(f'{out}/{f:04d}.png')]
    if fr:
        s,Z=scena(6,w,w//2)
        for f in fr: klatka(s,Z,f,out)
