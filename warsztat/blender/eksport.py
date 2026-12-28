"""Gotowe tła z w/ i w2/ -> ../../gra/*.webp. Użycie: python3 eksport.py [nazwy, np. i0 i1]; bez nazw wszystko, co jest"""
import sys,os,glob,cv2,numpy as np; from pak import lut
G='../../gra/'; T={}
for p in sorted(glob.glob('w/*.png'))+sorted(glob.glob('w2/*.png')): T[os.path.basename(p)[:-4]]=p   # w2 ma pierwszeństwo
for b,p in T.items():
    if sys.argv[1:] and b not in sys.argv[1:]: continue
    a=cv2.imread(p,-1); r=None
    if b[0]=='p': a[...,:3]=0                                 # plan przedni: sama sylwetka
    r=lut(a,.87 if b[0] in 'cghijkqrsvwx' else .9 if b[0]=='m' else 1)
    if b[0] in 'dmn' and b!='dr':                                         # dalekie plany jaśnieją i tracą kontrast
        f=(r if b[0]=='m' else a)[...,:3].astype(np.float32).mean(2,keepdims=True)/255
        o={'d':.30+.34*np.clip((f-.55)/.45,0,1),'m':.12+.66*f,'n':f}[b[0]]; r[...,:3]=np.clip(o*255,0,255).astype(np.uint8)
    if b=='n0': r=r[...,:3]
    cv2.imwrite(G+b+'.webp',r,[cv2.IMWRITE_WEBP_QUALITY,88 if b[0] in 'dmnp' and b!='dr' else 87]); print(b)
