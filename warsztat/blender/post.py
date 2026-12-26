import cv2,numpy as np
def post(a,seed=0,vig=1):
    """krzywa filmowa: czerń do czerni, biel do bieli, poświata tylko na najjaśniejszym"""
    f=a.astype(np.float32)/255; mx=f.max(2); mn=f.min(2); sat=np.clip((mx-mn)*3.2,0,1)[...,None]; l=f.mean(2)
    x=np.clip((l-.05)/.72,0,1); g=np.where(x<.5,.5*(2*x)**1.35,1-.5*(2*(1-x))**1.35)[...,None]
    c=np.clip((f-.03)*1.08,0,1); o=g*(1-sat)+c*sat; h,w=l.shape
    b=np.clip(o-.8,0,1)*.9+c*sat*.8; s=cv2.resize(b.astype(np.float32),(w//4,h//4),interpolation=cv2.INTER_AREA); s=cv2.GaussianBlur(s,(0,0),4)*.5+cv2.GaussianBlur(s,(0,0),14)*.55; o=o+cv2.resize(s,(w,h))*.7
    y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j]; o*=(1-.3*vig*np.clip((x*x+y*y)-.55,0,1))[...,None]
    r=np.random.default_rng(seed); n=cv2.resize(r.normal(0,.011,(h*2//3,w*2//3)).astype(np.float32),(w,h)); return (np.clip(o+n[...,None],0,1)*255).astype(np.uint8)
if __name__=='__main__':
    import sys
    for p in sys.argv[1:]: cv2.imwrite(p.replace('.png','_p.jpg'),post(cv2.imread(p)),[1,93])
