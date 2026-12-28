"""Gradacja i złożenie wjazdu na dach: python3 winda2d.py KATALOG dzwiek.wav ../../gra/winda-org.mp4"""
import cv2,glob,sys,subprocess,numpy as np; from post import post
F=sorted(glob.glob(sys.argv[1]+'/*.png')); n=len(F); print(n); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x640','-r','24','-i','-','-i',sys.argv[2],'-c:v','libx264','-crf','25','-preset','medium','-tune','animation','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','hqdn3d=3:2:5:4,scale=out_color_matrix=bt709:out_range=tv','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',sys.argv[3]],stdin=subprocess.PIPE)
for i,f in enumerate(F): p.stdin.write(cv2.cvtColor((post(cv2.imread(f),i)*min(1,i/8,(n-1-i)/6)).astype(np.uint8),4).tobytes())
p.stdin.close(); print(p.wait())
