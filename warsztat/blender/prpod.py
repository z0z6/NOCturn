"""Arkusz podglądowy klatek: python3 prpod.py fP2 6 podglad.png"""
import cv2,numpy as np,glob,sys; from pak import lut
L=[lut(cv2.imread(f),.87) for f in sorted(glob.glob(sys.argv[1]+'/*.png'))]; n=int(sys.argv[2]); L+=[L[0]*0]*(-len(L)%n); m=np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]); k=min(1,2560/m.shape[1]); cv2.imwrite(sys.argv[3],cv2.resize(m,None,fx=k,fy=k,interpolation=3))
