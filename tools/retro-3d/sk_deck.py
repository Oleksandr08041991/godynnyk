studio(s,.34,.5,(.94,.97,1),.25)
area(-W*.5,H*.95,520,360,2.6e6,(.9,.95,1),target=(-W*.1,0,0)); area(W*.8,H*.2,420,240,5e5,(.8,.88,1)); area(0,H*1.05,150,W*.9,7e5,(.9,.95,1),sy=50,target=(0,H*.1,0))
abs_=mat('abs','#17181a',0,.5,spec=.5,noise=('bump',.75,.75,.75,2),bump_d=.55,scale=.55); gl=mat('gl','#08090a',0,.12,coat=.7); trim=mat('trim','#6b7078',1,.28); wall=mat('wall','#050506',0,.3)
key=mat('key','#1b1c1f',0,.46,spec=.5,noise=('bump',1.2,1.2,1.2,2),bump_d=.12,scale=.4); keyl=mat('keyl','#ff6a14',0,.4,emis=1.5); X,Y,BW,BH=L['body']
import numpy as np
from PIL import Image
keyl=mat('keyl','#ffffff',0,.42,img=TX+'glow.png',gain=.6,memis=.55,spec=.4)
vf=L['vfd']; sl=L['slot']; allk=[('k',k) for k in L['keys'].values()]+[('p',k) for k in L['pre']]; kv=L['vol']
hol=[(vf[0]+4,vf[1]+4,vf[2]-8,vf[3]-8,14),(sl[0],sl[1],sl[2],sl[3],sl[3]/2-1)]+[(x-2,y-2,ww+4,hh+4,10) for _,(x,y,ww,hh) in allk]
slab((X,Y,BW,BH,22 if kind!='phone' else 16),hol,abs_,0,40,3.2)
pl(X+8,Y+8,BW-16,BH-16,blk,-40)
bezel(*vf,18,13,gl,4.5,11,wall); ring(vf[0]+9.5,vf[1]+9.5,vf[2]-19,vf[3]-19,9,[(0,-1),(.2,1.1)]+arc(.2,1.1,.8,1.5,4)+[(1.4,1.2),(1.8,-2)],trim)
pl(vf[0]+9,vf[1]+9,vf[2]-18,vf[3]-18,mat('vg','#04090a',0,.2,coat=.15,coat_rough=.12,spec=.3),-9)
# cassette slot with a spring flap
x,y,ww,hh=sl; ring(x-3,y-3,ww+6,hh+6,hh/2+2,[(0,-.5)]+arc(0,.2,1.6,1.4,5)+arc(1.6,1.4,3.4,-1,5,-1)[1:]+[(3.8,-16)],gl); pl(x,y,ww,hh,blk,-20)
cx,cy=C(x+8,y+hh*.18,ww-16,hh*.5,-8); o=box(ww-18,hh*.62,4,mat('flap','#1c1d20',0,.35,coat=.3),cx,cy,-14,bev=1.4); o.rotation_euler=(math.radians(-14),0,0)
for kd,(x,y,ww,hh) in allk:
    z=5-(5 if DN else 0); cx,cy=C(x,y,ww,hh,5); m=keyl if DN else key
    o=keycap(ww,hh,8,z,z-26,m,cx,cy,(lambda v:-.9*(1-v*v)-(max(0,v-.6)*2.5)**2*1.2) if kd=='p' else (lambda v:1.1*(1-v*v)-(max(0,v-.6)*2.5)**2*.8),2.6,uv=(ww,hh))
# encoder: light ring in a groove, knurled rubber, spun cap
x,y,D,_=kv; ring(x-13,y-13,D+26,D+26,D/2+13,[(0,-.5)]+arc(0,.4,2,1.8,5)+[(4,1.8)]+arc(4,1.8,5.4,-1,5,-1)[1:]+[(6,-3)],gl,seg=64)
ring(x-7.4,y-7.4,D+14.8,D+14.8,D/2+7.4,[(0,-1.5),(.6,-.3),(1.6,.1),(2.6,-.3),(3.2,-1.5)],mat('halo','#ff6a10',0,.4,emis=1.7),seg=64); pl(x-8,y-8,D+16,D+16,blk,-2) if False else None
ring(x-7.6,y-7.6,D+15.2,D+15.2,D/2+7.6,[(0,-2),(.1,-1.9),(12,-1.9)],blk,seg=64)
spun=mat('spun','#8f949c',1,.26,aniso=.75,tangent='radial'); rb=mat('rb','#0e0e10',0,.5,spec=.4); knob(kv,spun,rb,30 if D>100 else 20,64,2.0)
