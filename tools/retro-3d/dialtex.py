"""Циферблат настінного годинника → tex/dial-w.png, tex/dial-b.png. python dialtex.py [шрифт.otf]"""
import sys,math,os
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__))+'/tex/'; F=sys.argv[1] if len(sys.argv)>1 else '/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf'
N=3200; c=N/2; R=N/2
for n,bg,fg,mn in (('w',(236,234,228),(24,24,26),(70,70,72)),('b',(20,20,22),(240,239,234),(176,176,174))):
    im=Image.new('RGB',(N,N),bg); d=ImageDraw.Draw(im); f=ImageFont.truetype(F,int(R*.205))
    for i in range(60):
        a=math.radians(i*6); s,k=math.sin(a),-math.cos(a); big=i%5==0
        r0,r1,w=(.845,.945,.026) if big else (.905,.945,.0085)
        px,py=-k*w/2*R,s*w/2*R
        d.polygon([(c+s*r*R+q*px,c+k*r*R+q*py) for r,q in ((r0,1),(r1,1),(r1,-1),(r0,-1))],fill=fg if big else mn)
        if big and i!=15:
            t=str(i//5 or 12); r=.70; d.text((c+s*r*R,c+k*r*R),t,font=f,fill=fg,anchor='mm')
    im.resize((1600,1600),Image.LANCZOS).save(H+f'dial-{n}.png')
