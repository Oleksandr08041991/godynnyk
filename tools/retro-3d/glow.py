"""Запалені цифри ламп → assets/retro/nixie-lit.png. Кожна цифра — рендер першої лампи з нею мінус рендер тієї ж лампи темної,
плюс ореол; прозорість підібрано так, щоб накладена на темну лампу картинка дала саме рендер.
  CROP=22,28,252,500 python scene.py nixie land up 2 56 -F-n              # темна
  DIGIT=8 CROP=22,28,252,500 python scene.py nixie land up 2 56 -F-n8     # так само для 0–9"""
import os,sys,cv2,numpy as np,imagequant
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/'; O=H+'out/'; K=1.6; W,HH=250,480 # кадр і відступи (50,44) — NX в index.html
sys.path.insert(0,H); from post import tone
f=lambda n:tone(cv2.imread(O+n+'.png',-1)[...,2::-1].astype(float)/65535,'nixie')
pad=lambda a,v=0:cv2.copyMakeBorder(a,8,8,20,20,cv2.BORDER_CONSTANT,value=v)
b=f('nixie-land-up-F-n')[:944,:460]; out=[]
y,x=np.mgrid[0:960,0:500]/2.; X=x-50; Y=y-44
s=lambda v:np.clip(v,0,1)*np.clip(v,0,1)*(3-2*np.clip(v,0,1))
own=s((X+3)/4)*s((153-X)/4)*s((Y+4)/6)*s((398-Y)/8) # сама лампа, без відбиттів у сусідній
edge=s(x/22)*s((W-x)/22)*s(y/26)*s((HH-y)/26)
B=cv2.copyMakeBorder(b,8,8,20,20,cv2.BORDER_REPLICATE)
for d in '0123456789':
    n='nixie-land-up-F-n'+d
    if not os.path.exists(O+n+'.png'): out.append(np.zeros((960,500,4))); print('нема',d); continue
    a=f(n)[:944,:460]; g=pad(np.clip((a-b)/(1-np.minimum(b,.97)),0,1)); g=np.where(g>.012,g,0)*own[...,None]
    m=g.max(axis=2); bl=lambda r,w:cv2.GaussianBlur(m,(0,0),r)[...,None]*w
    halo=(bl(5,.75)*np.array([1,.45,.10])+bl(17,.8)*np.array([1,.36,.05])+bl(44,1.05)*np.array([1,.29,.03]))*edge[...,None]
    core=cv2.GaussianBlur(s((m-.55)/.4),(0,0),2.2)[...,None]*np.array([1,.86,.55])*.55 # розжарена серединка світліша
    scr=1-(1-g)*(1-np.clip(halo,0,1))*(1-core*(m>.3)[...,None])
    I=B+scr*(1-B); al=((I-B)/(1-B)).max(axis=2); al=np.clip(al,0,1); C=np.where(al[...,None]>1e-3,(I-B*(1-al[...,None]))/np.maximum(al,1e-3)[...,None],0)
    out.append(np.dstack([np.clip(C,0,1),al]))
A=np.concatenate(out,axis=1); pm=A.copy(); pm[...,:3]*=A[...,3:]; pm=cv2.resize(pm,(int(10*W*K),int(HH*K)),interpolation=cv2.INTER_AREA); al=pm[...,3:]; rgb=np.where(al>1e-3,pm[...,:3]/np.maximum(al,1e-3),0)
im=Image.fromarray((np.dstack([np.clip(rgb,0,1),al])*255+.5).astype('uint8'),'RGBA'); im=imagequant.quantize_pil_image(im,dithering_level=1.,max_colors=256); F=H+'../../assets/retro/nixie-lit.png'; im.save(F,optimize=True); print(im.size,os.path.getsize(F)//1024,'KB')
