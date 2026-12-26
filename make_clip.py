import random, subprocess, math, sys
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1280,720,24
FONT="/usr/share/fonts/opentype/tlwg/Loma-Bold.otf"
# (text, seconds)
SCENES=[("สุขสันต์วันคริสต์มาส",3),("ขอให้มีความสุขมาก ๆ",3),("คลิปแรกที่สร้างด้วยโค้ด",3)]
random.seed(1)
flakes=[[random.random()*W,random.random()*H,random.uniform(1.5,4),random.uniform(40,120)] for _ in range(120)]
bg=Image.new("RGB",(W,H))
d=ImageDraw.Draw(bg)
for y in range(H):
    t=y/H; d.line([(0,y),(W,y)],fill=(int(10+20*t),int(20+40*t),int(60+60*t)))
font=ImageFont.truetype(FONT,72)
total=sum(s for _,s in SCENES)*FPS
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
  "-c:v","libx264","-pix_fmt","yuv420p","out.mp4"],stdin=subprocess.PIPE)
f=0
for text,sec in SCENES:
    n=sec*FPS
    for i in range(n):
        im=bg.copy(); dr=ImageDraw.Draw(im)
        for fl in flakes:
            fl[1]=(fl[1]+fl[3]/FPS)%H; fl[0]=(fl[0]+math.sin(fl[1]/50)*0.8)%W
            dr.ellipse([fl[0],fl[1],fl[0]+fl[2]*2,fl[1]+fl[2]*2],fill=(255,255,255))
        a=min(1,i/(FPS*0.7),(n-i)/(FPS*0.7))
        txt=Image.new("L",(W,H),0); ImageDraw.Draw(txt).text((W/2,H/2+(1-a)*30),text,font=font,fill=int(255*a),anchor="mm")
        im.paste((255,235,170),mask=txt)
        p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
