import bpy,bmesh,math,random
from math import sin,cos,pi,radians as rad
from mathutils import Vector as V,Matrix as M
import numpy as np
D=bpy.data
def bez_swiatla():
    for m in D.materials:
        try: m.cycles.emission_sampling='NONE'
        except Exception as e: print('err',e)
def tylko_kamera(o):
    o.visible_shadow=o.visible_glossy=o.visible_diffuse=False
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); MT.clear()
MT={}
FOG=dict(a=14,b=95,c=.62)
def _nt(name):
    m=D.materials.new(name); 
    try: m.use_nodes=True
    except Exception: pass
    t=m.node_tree; t.nodes.clear(); return m,t,t.nodes.new('ShaderNodeOutputMaterial')
def _fog(t,sh,out,amt=1):
    N=t.nodes.new; L=t.links.new
    c=N('ShaderNodeCameraData'); r=N('ShaderNodeMapRange'); r.inputs['From Min'].default_value=FOG['a']; r.inputs['From Max'].default_value=FOG['b']; r.inputs['To Max'].default_value=amt
    L(c.outputs['View Distance'],r.inputs['Value'])
    lp=N('ShaderNodeLightPath'); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; L(r.outputs[0],mu.inputs[0]); L(lp.outputs['Is Camera Ray'],mu.inputs[1])
    e=N('ShaderNodeEmission'); f=FOG['c']; e.inputs[0].default_value=(f,f,f,1)
    x=N('ShaderNodeMixShader'); L(mu.outputs[0],x.inputs[0]); L(sh,x.inputs[1]); L(e.outputs[0],x.inputs[2]); L(x.outputs[0],out.inputs[0])
def toon(name,a,size=.92,spec=0,brick=None,fold=0):
    """twardy cień: płaska plama światła zamiast miękkiego przejścia"""
    if name in MT: return MT[name]
    m,t,o=_nt(name); N=t.nodes.new; L=t.links.new
    s=N('ShaderNodeBsdfToon'); s.component='DIFFUSE'; s.inputs['Color'].default_value=(a,a,a,1); s.inputs['Size'].default_value=size; s.inputs['Smooth'].default_value=.06
    r=s.outputs[0]
    if brick:
        g=N('ShaderNodeNewGeometry'); mp=N('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],mp.inputs[0]); ad=N('ShaderNodeMath'); L(mp.outputs[0],ad.inputs[0]); L(mp.outputs[1],ad.inputs[1])
        cb=N('ShaderNodeCombineXYZ'); L(ad.outputs[0],cb.inputs[0]); L(mp.outputs[2],cb.inputs[1])
        b=N('ShaderNodeTexBrick'); L(cb.outputs[0],b.inputs['Vector']); b.inputs['Color1'].default_value=(a,a,a,1); b.inputs['Color2'].default_value=(a*.72,a*.72,a*.72,1); b.inputs['Mortar'].default_value=(brick,)*3+(1,); b.inputs['Scale'].default_value=2.2; b.inputs['Mortar Size'].default_value=.018
        L(b.outputs['Color'],s.inputs['Color'])
    if spec:
        gl=N('ShaderNodeBsdfAnisotropic') if False else N('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.18; x=N('ShaderNodeMixShader'); x.inputs[0].default_value=spec; L(r,x.inputs[1]); L(gl.outputs[0],x.inputs[2]); r=x.outputs[0]
    _fog(t,r,o); MT[name]=m; return m
def emit(name,c,s=1,fog=1):
    if name in MT: return MT[name]
    m,t,o=_nt(name); e=t.nodes.new('ShaderNodeEmission'); c=(c,c,c) if not hasattr(c,'__len__') else c; e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=s
    if fog:_fog(t,e.outputs[0],o)
    else:t.links.new(e.outputs[0],o.inputs[0])
    MT[name]=m; return m
def wet(name='mokro'):
    if name in MT: return MT[name]
    m,t,o=_nt(name); N=t.nodes.new; L=t.links.new
    g=N('ShaderNodeNewGeometry'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.33; n.inputs['Detail'].default_value=3; L(g.outputs['Position'],n.inputs['Vector'])
    r=N('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.47; r.inputs['From Max'].default_value=.5; r.inputs['To Min'].default_value=.12; r.inputs['To Max'].default_value=.72; L(n.outputs[0],r.inputs[0])
    w=N('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=9; L(g.outputs['Position'],w.inputs['Vector']); b=N('ShaderNodeBump'); b.inputs['Strength'].default_value=.06; L(w.outputs[0],b.inputs['Height'])
    s=N('ShaderNodeBsdfToon'); s.inputs['Color'].default_value=(.16,.16,.16,1); s.inputs['Size'].default_value=.95; s.inputs['Smooth'].default_value=.05
    gl=N('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.05; L(b.outputs[0],gl.inputs['Normal'])
    x=N('ShaderNodeMixShader'); L(r.outputs[0],x.inputs[0]); L(s.outputs[0],x.inputs[1]); L(gl.outputs[0],x.inputs[2]); _fog(t,x.outputs[0],o); MT[name]=m; return m
def shaft(name,c,s):
    """snop światła: jaśnieje ku źródłu"""
    if name in MT: return MT[name]
    m,t,o=_nt(name); N=t.nodes.new; L=t.links.new; tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'],sp.inputs[0]); p=N('ShaderNodeMath'); p.operation='MULTIPLY'; L(sp.outputs[2],p.inputs[0]); p.inputs[1].default_value=s
    e=N('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); L(p.outputs[0],e.inputs[1]); tr=N('ShaderNodeBsdfTransparent'); a=N('ShaderNodeAddShader'); L(e.outputs[0],a.inputs[0]); L(tr.outputs[0],a.inputs[1]); L(a.outputs[0],o.inputs[0]); MT[name]=m; return m
def fakelit(name,d,hi,lo):
    if name in MT: return MT[name]
    m,t,o=_nt(name); N=t.nodes.new; L=t.links.new; g=N('ShaderNodeNewGeometry'); dt=N('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; L(g.outputs['Normal'],dt.inputs[0]); dt.inputs[1].default_value=V(d).normalized(); r=N('ShaderNodeMapRange'); r.inputs[1].default_value=.02; r.inputs[2].default_value=.08; r.inputs[3].default_value=lo; r.inputs[4].default_value=hi; L(dt.outputs['Value'],r.inputs[0])
    n=N('ShaderNodeTexVoronoi'); n.inputs['Scale'].default_value=.13; tc=N('ShaderNodeTexCoord'); L(tc.outputs['Object'],n.inputs['Vector']); q=N('ShaderNodeMapRange'); q.inputs[1].default_value=.25; q.inputs[2].default_value=.27; q.inputs[3].default_value=.84; q.inputs[4].default_value=1; L(n.outputs['Distance'],q.inputs[0]); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; L(q.outputs[0],mu.inputs[0]); L(r.outputs[0],mu.inputs[1])
    e=N('ShaderNodeEmission'); L(mu.outputs[0],e.inputs[1]); L(e.outputs[0],o.inputs[0]); MT[name]=m; return m
def obj(name,me,mat=None,col=None):
    ob=D.objects.new(name,me); (col or bpy.context.scene.collection).objects.link(ob)
    if mat: me.materials.append(mat)
    return ob
class Geo:
    """zbiera bryły według materiału i robi z nich po jednej siatce"""
    def __init__(s): s.d={}; s.m=M()
    def add(s,mat,vs,fs):
        a,b=s.d.setdefault(mat.name,([],[])); n=len(a); a.extend((s.m@V(v))[:] for v in vs); b.extend(tuple(n+i for i in f) for f in fs)
    def box(s,mat,x,y,z,sx,sy,sz):
        x1,y1,z1=x+sx,y+sy,z+sz; s.add(mat,[(x,y,z),(x1,y,z),(x1,y1,z),(x,y1,z),(x,y,z1),(x1,y,z1),(x1,y1,z1),(x,y1,z1)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    def rod(s,mat,a,b,r=.03,n=6,r2=None):
        a,b=V(a),V(b); d=(b-a).normalized(); u=d.cross(V((0,0,1)) if abs(d.z)<.9 else V((1,0,0))).normalized(); w=d.cross(u); r2=r if r2 is None else r2
        vs=[p+(u*cos(k*2*pi/n)+w*sin(k*2*pi/n))*q for p,q in((a,r),(b,r2)) for k in range(n)]
        s.add(mat,vs,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))])
    def out(s,col=None):
        r=[]
        for k,(v,f) in s.d.items():
            me=D.meshes.new(k); me.from_pydata(v,[],f); me.update(); r.append(obj(k,me,D.materials[k],col))
        return r
def text(t,mat,loc,size,rot=(pi/2,0,0),col=None,ex=.03):
    c=D.curves.new('t','FONT'); c.body=t; c.size=size; c.extrude=ex; c.align_x='CENTER'; c.align_y='CENTER'; c.space_line=.86
    import glob
    F=[p for p in glob.glob('/usr/share/fonts/**/*Bold*.ttf',recursive=True) if 'Sans' in p and 'Mono' not in p and 'Oblique' not in p and 'Italic' not in p]
    if F: c.font=D.fonts.load(sorted(F,key=lambda p:('Condensed' not in p,'Liberation' not in p))[0],check_existing=True)
    o=D.objects.new('t',c); (col or bpy.context.scene.collection).objects.link(o); c.materials.append(mat); o.location=loc; o.rotation_euler=rot; return o
def lacz(o,col):
    o.light_linking.receiver_collection=col
def sun(d,e,ang=0):
    l=D.lights.new('s','SUN'); l.energy=e; l.angle=ang; o=D.objects.new('s',l); bpy.context.scene.collection.objects.link(o); o.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler(); return o
def spot(p,to,e,ang,c=(1,1,1),r=0,bl=.02):
    l=D.lights.new('p','SPOT'); l.energy=e; l.spot_size=rad(ang); l.spot_blend=bl; l.shadow_soft_size=r; l.color=c; o=D.objects.new('p',l); bpy.context.scene.collection.objects.link(o); o.location=p; o.rotation_euler=(V(to)-V(p)).to_track_quat('-Z','Y').to_euler(); return o
def point(p,e,c=(1,1,1),r=0):
    l=D.lights.new('q','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=r; o=D.objects.new('q',l); bpy.context.scene.collection.objects.link(o); o.location=p; return o
def cam(p,to,lens=35,roll=0):
    s=bpy.context.scene
    if not s.camera:
        o=D.objects.new('cam',D.cameras.new('cam')); s.collection.objects.link(o); s.camera=o; o.data.clip_end=900
    o=s.camera; o.data.lens=lens; o.location=p; o.rotation_euler=((V(to)-V(p)).to_track_quat('-Z','Y').to_matrix()@M.Rotation(roll,3,'Z')).to_euler(); return o
def setup(w,h,smp):
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'; c=s.cycles; c.samples=smp; c.use_adaptive_sampling=False; c.use_denoising=smp<40; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.denoising_quality='FAST'; c.max_bounces=1; c.diffuse_bounces=0; c.glossy_bounces=1; c.transmission_bounces=0; c.transparent_max_bounces=12; c.pixel_filter_type='BLACKMAN_HARRIS'; c.filter_width=1.3; c.caustics_reflective=False
    r.resolution_x=w; r.resolution_y=h; r.use_persistent_data=True; s.view_settings.view_transform='Standard'; r.image_settings.file_format='PNG'; r.image_settings.compression=5
    W=D.worlds.new('w'); s.world=W; 
    try: W.use_nodes=True
    except Exception: pass
    return s
def sky(lo,hi):
    t=bpy.context.scene.world.node_tree; t.nodes.clear(); N=t.nodes.new; L=t.links.new; o=N('ShaderNodeOutputWorld'); b=N('ShaderNodeBackground'); g=N('ShaderNodeTexCoord'); s=N('ShaderNodeSeparateXYZ'); L(g.outputs['Generated'],s.inputs[0]); r=N('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements; e[0].color=(lo,lo,lo,1); e[1].position=.12; q=lo*.6+hi*.4; e[1].color=(q,q,q,1); x=e.new(.27); x.color=(hi,hi,hi,1); L(s.outputs[2],r.inputs[0])
    lp=N('ShaderNodeLightPath'); mx=N('ShaderNodeMath'); mx.operation='MAXIMUM'; L(lp.outputs['Is Camera Ray'],mx.inputs[0]); L(lp.outputs['Is Glossy Ray'],mx.inputs[1]); L(mx.outputs[0],b.inputs[1]); L(r.outputs[0],b.inputs[0]); L(b.outputs[0],o.inputs[0])
# ---------- miasto
def facade(g,R,w,h,wall,lit=.35,esc=False,ac=True,fl=3.2,z0=0,shop=None,det=1):
    """ściana w układzie lokalnym: x wzdłuż, przód ku -y"""
    dk=toon('ciemny',.05); tr=toon('listwa',.7); gl=MT['szyba']; wn=[MT['okno'],MT['okno2']]
    g.box(wall,0,0,z0,w,8,h-z0)
    n=max(2,int(w/1.9)); st=w/n; zf=z0+(3.9 if shop else 1.1); 
    g.box(tr,-.15,-.3,h-.35,w+.3,.5,.35); g.box(tr,-.08,-.16,h-.8,w+.16,.3,.12)
    if det: 
        for q in(0,w-.35): g.box(tr,q,-.1,z0,.35,.2,h-z0-.8)
    f=0; z=zf
    while z+2<h-.8:
        if det: g.box(tr,0,-.09,z-.62,w,.12,.1)
        for k in range(n):
            x=st*(k+.5)-.5; ww,wh=1.0,1.65
            on=R.random()<lit
            g.box(tr,x-.1,-.12,z-.1,ww+.2,.13,wh+.2); g.box(R.choice(wn) if on else gl,x,-.135,z,ww,.02,wh)
            g.box(dk,x+ww/2-.025,-.165,z,.05,.04,wh); g.box(dk,x,-.165,z+wh*.62,ww,.04,.05); g.box(tr,x-.18,-.26,z-.18,ww+.36,.26,.09)
            if on and R.random()<.55:
                for q in range(R.randint(3,9)): g.box(dk,x,-.16,z+wh-.1-q*.13,ww,.03,.06)
            if ac and not on and R.random()<.22: g.box(tr,x+.1,-.62,z-.12,.8,.5,.52); g.box(dk,x+.2,-.64,z-.04,.6,.03,.36)
        f+=1; z+=fl
    if esc:
        x0=w*.5-1.9; z=zf-.2; k=0
        while z+2<h-1:
            for q in range(9): g.box(dk,x0,-1.25+q*.13,z,3.8,.05,.05)
            for y in(-1.25,): 
                g.box(dk,x0,y,z+.95,3.8,.04,.04); g.box(dk,x0,y,z+.5,3.8,.03,.03)
                for q in range(14): g.box(dk,x0+q*3.76/13,y,z,.03,.03,.97)
            a,b=(x0+.3,x0+3.4) if k%2 else (x0+3.4,x0+.3)
            for y in(-1.0,-.5):
                g.rod(dk,(a,y,z),(b,y,z+fl),.035,4)
            for q in range(12): 
                u=q/12; g.box(dk,a+(b-a)*u-.12,-1.0,z+fl*u,.24,.5,.035)
            z+=fl;k+=1
    if shop:
        g.box(dk,.3,-.1,z0,w-.6,.12,3.3); g.box(MT['okno'],.6,-.14,z0+.6,w*.62,.03,2.0); g.box(dk,w*.72,-.14,z0,1.05,.04,2.3); g.box(MT['okno2'],w*.72+.15,-.17,z0+1.1,.75,.03,1.0)
        for k in range(int(w*.62/.9)+1): g.box(dk,.6+k*.9,-.19,z0+.6,.06,.05,2.0)
        m=int(w*.66/.4)
        for k in range(m):
            x=.45+k*.4; g.add(tr if k%2 else dk,[(x,-.12,z0+3.0),(x+.4,-.12,z0+3.0),(x+.4,-1.15,z0+2.55),(x,-1.15,z0+2.55),(x,-1.15,z0+2.33),(x+.4,-1.15,z0+2.33)],[(0,1,2,3),(3,2,5,4)])
def lampa(g,x,y,f=1,h=5.6):
    dk=toon('ciemny',.05); g.rod(dk,(x,y,0),(x,y,h),.07,8,.05); g.rod(dk,(x,y,h),(x+1.3*f,y,h+.35),.045); g.box(dk,x+1.0*f-.3,y-.14,h+.25,.75,.28,.12); g.box(MT['okno'],x+1.0*f-.22,y-.1,h+.22,.6,.2,.04); g.box(dk,x-.14,y-.14,0,.28,.28,.5)
def snop(x,y,h,r,col=None,mat=None):
    me=D.meshes.new('sn'); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=False,segments=32,radius1=r,radius2=.12,depth=h); bm.to_mesh(me); bm.free(); o=obj('sn',me,mat or shaft('snop',(1,1,1),.16),col); o.location=(x,y,h/2); tylko_kamera(o); return o
def smietnik(g,x,y,s=1):
    a=toon('metal',.32); dk=toon('ciemny',.05); g.box(a,x,y,.18,1.9*s,1.1,1.05); g.box(dk,x-.06,y-.06,1.23,1.9*s+.12,1.22,.1)
    for k in range(5): g.box(dk,x+.18+k*.36*s,y-.05,.25,.07,.06,.9)
    for q in(.15,1.65*s): g.rod(dk,(x+q,y+.2,.1),(x+q+.1,y+.2,.1),.1,10)
def ksiezyc(c,r,seed=3,os='y'):
    F=(lambda x,y,z:V((x,y,z))) if os=='y' else (lambda x,y,z:V((y,-x,z)))
    mt=fakelit('ksiezyc',F(-.25,-1,.35),1,.45); me=D.meshes.new('k'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=r); bm.to_mesh(me); bm.free(); o=obj('ks',me,mt); o.location=c
    R=random.Random(seed)
    for k in range(5):
        me2=D.meshes.new('c'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r*R.uniform(.38,.58))
        for v in bm.verts: v.co*=R.uniform(.72,1.2)
        bm.to_mesh(me2); bm.free(); q=obj('cut',me2); a=.35+k*.3; q.location=V(c)+F(cos(a)*r*(1.0-.12*(k%2)),-r*.35*(k%3-1),sin(a)*r); q.hide_render=True; q.hide_viewport=True
        b=o.modifiers.new('b','BOOLEAN'); b.operation='DIFFERENCE'; b.object=q; b.solver='EXACT'
    for k in range(34):
        me3=D.meshes.new('d'); bm=bmesh.new(); s=r*R.uniform(.02,.13)*(1-k/60); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=s)
        for v in bm.verts: v.co*=R.uniform(.6,1.3)
        bm.to_mesh(me3); bm.free(); q=obj('d',me3,mt); a=.95+R.gauss(0,.42); l=r*R.uniform(.75,1.75); q.location=V(c)+F(cos(a)*l,R.uniform(-.2,.2)*r,sin(a)*l); q.rotation_euler=(k,k*2,k*3)
def deszcz(cx,cy,n,seed,box=(16,12,8),tilt=.12):
    R=random.Random(seed); g=Geo(); mt=emit('deszcz',.85,1,0)
    for k in range(n):
        x,y,z=cx+R.uniform(-.5,.5)*box[0],cy+R.uniform(-.5,.5)*box[1],R.uniform(0,box[2]); l=R.uniform(.25,.6); g.rod(mt,(x,y,z),(x+tilt*l,y,z+l),.004,3)
    r=g.out(); [tylko_kamera(o) for o in r]; H=box[2]; DESZCZ.clear()
    for o in r:
        k=o.copy(); bpy.context.scene.collection.objects.link(k); DESZCZ.append((o,k,H,tilt))
    return r
DESZCZ=[]
def pada(t,v=11):
    for o,k,H,tl in DESZCZ:
        z=(t*v)%H; o.location=(-tl*z,0,-z); k.location=(-tl*(z-H),0,H-z)
def materialy():
    emit('okno',1.0,1.0); emit('okno2',.75,.8); toon('szyba',.04,spec=.35); toon('ciemny',.05); toon('listwa',.7); toon('metal',.32); toon('mur',.3,brick=.1); toon('mur2',.5,brick=.25); toon('mur3',.16,brick=.42); toon('beton',.42); wet()
    emit('cyan',(.0,.42,1),1.6,0); emit('cyanj',(.55,.95,1),1.4,0); emit('czerw',(1,.02,.07),1.4,0)
