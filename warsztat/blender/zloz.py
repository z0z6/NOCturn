import cv2,glob,subprocess,numpy as np
from post import post
from PIL import Image,ImageDraw,ImageFont
F=[]
for k in'CBA': F+=sorted(glob.glob(f'f{k}/*.png'))
print(len(F)); W,H=1280,544
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i','dzwiek.wav','-c:v','libx264','-crf','25','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','film_tmp.mp4'],stdin=subprocess.PIPE)
for i,f in enumerate(F):
    a=post(cv2.imread(f),i)
    if i in(0,1,2): a=(a*(i+1)/4).astype(np.uint8)
    if f.startswith('fA') and i-148 in(72,): a=255-a   # jedna klatka negatywu przy uderzeniu
    p.stdin.write(a.tobytes())
ft=sorted(glob.glob('/usr/share/fonts/**/*ondensed-Bold.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/*Sans*Bold.ttf',recursive=True))[0]
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im); f1=ImageFont.truetype(ft,112); d.text((W/2,H/2),'NOKTURN 2057',font=f1,fill='black',anchor='mm'); t=np.array(im)[...,::-1]
for i in range(40):
    a=t if i<2 else 255-t
    if i>30: a=(a*max(0,1-(i-30)/9)).astype(np.uint8)
    p.stdin.write(a.astype(np.uint8).tobytes())
p.stdin.close(); print(p.wait())
