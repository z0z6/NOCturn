"""gradacja: na styku z grą dokładnie jak tła, w środku pełna biel i lekka poświata"""
import cv2,numpy as np,glob,sys,json,subprocess; from pak import lut
gl=lambda u:(lambda x:x*x*x*(x*(6*x-15)+10))(min(1,max(0,u)))
def kadr(p,f,N,w=1):
    a=cv2.imread(p); a=a if a.shape[1]==1600 else cv2.resize(a,(1600,800),interpolation=cv2.INTER_CUBIC); t=f/30; T=N/30; k=gl(t/1.4)*gl((T-.05-t)/1.6); o=lut(a,.87+.13*k)[...,:3].astype(np.float32)/255; h,W=o.shape[:2]; q=o[...,::-1]
    b=np.clip(o-.86,0,1)*1.2+np.clip(o.max(2,keepdims=True)-o.min(2,keepdims=True)-.25,0,1)*o; s=cv2.resize(b,(W//4,h//4),interpolation=cv2.INTER_AREA); s=cv2.GaussianBlur(s,(0,0),5)*.5+cv2.GaussianBlur(s,(0,0),16)*.5; o=o+cv2.resize(s,(W,h))*.8*k
    if w: y,x=np.mgrid[-1:1:h*1j,-1:1:W*1j]; o*=(1-.22*k*np.clip(x*x+y*y-.6,0,1))[...,None]
    return (np.clip(o,0,1)*255).astype(np.uint8)
if __name__=='__main__':
    F=sorted(glob.glob(sys.argv[1]+'/*.png')); N=len(F); W,H=1600,800; print(N)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bicubic','-movflags','+faststart','-g','30',sys.argv[2]],stdin=subprocess.PIPE)
    for f,x in enumerate(F): p.stdin.write(kadr(x,f,N)[...,::-1].tobytes())
    p.stdin.close(); print(p.wait())
