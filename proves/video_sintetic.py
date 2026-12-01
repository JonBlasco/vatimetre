# Vídeo de prova: disc de 45 cm = 180 px (400 px/m). Rep: baixada 1,0 s, pujada 0,6 s, D = 0,35 m = 140 px.
import sys, math, subprocess, numpy as np
from PIL import Image, ImageDraw
W,H,FPS,DUR=1280,720,30,9.0
out=sys.argv[1]
rng=np.random.default_rng(1)
bg=(np.linspace(60,170,W)[None,:]+np.zeros((H,1))).astype(np.float32)
bg+=rng.normal(0,12,(H,W)).astype(np.float32)
bgimg=Image.fromarray(np.clip(bg,0,255).astype(np.uint8)).convert('RGB')
d=ImageDraw.Draw(bgimg)
for i in range(12): x=rng.integers(0,W); d.rectangle([x,0,x+15,H],fill=(90,110,130))
CX,YTOP,AMP,R=640,230,140,90
def ypos(t):  # centre del disc (px, avall positiu)
    if t<0.8: return YTOP
    s=(t-0.8)%1.6
    if s<1.0: return YTOP+AMP*(1-math.cos(math.pi*s/1.0))/2       # baixada
    return YTOP+AMP*(1+math.cos(math.pi*(s-1.0)/0.6))/2            # pujada
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18',out],stdin=subprocess.PIPE)
for f in range(int(DUR*FPS)):
    t=f/FPS; y=ypos(t); im=bgimg.copy(); d=ImageDraw.Draw(im)
    d.rectangle([0,y-6,W,y+6],fill=(150,150,150))                        # barra
    d.ellipse([CX-R,y-R,CX+R,y+R],fill=(25,25,30))                        # disc
    d.ellipse([CX-70,y-70,CX+70,y+70],outline=(200,40,40),width=8)        # anella
    d.ellipse([CX-22,y-22,CX+22,y+22],fill=(170,170,175))                 # boixa
    d.text((CX-40,y+35),"20 KG",fill=(230,230,230))
    a=np.asarray(im).astype(np.int16)+rng.integers(-4,5,(H,W,1),dtype=np.int16)
    p.stdin.write(np.clip(a,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print('ok',out)
