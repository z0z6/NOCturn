"""Gradacja: szary render na graficzną czerń i biel, kolor tylko w energii"""
import cv2,numpy as np
def lut(a,gain=1.,lo=.05,sp=.72):
    a=a.astype(np.float32)/255; al=a[...,3:] if a.shape[2]==4 else np.ones(a.shape[:2]+(1,),np.float32); f=a[...,:3]
    mx=f.max(2);mn=f.min(2); sat=np.clip((mx-mn)*3.2,0,1)[...,None]; l=f.mean(2); x=np.clip((l-lo)/sp,0,1); g=np.where(x<.5,.5*(2*x)**1.35,1-.5*(2*(1-x))**1.35)[...,None]
    return (np.concatenate([g*gain*(1-sat)+np.clip(f*1.05,0,1)*sat,al],2)*255).round().astype(np.uint8)
