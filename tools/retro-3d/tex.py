import numpy as np
from scipy.ndimage import gaussian_filter as G, gaussian_filter1d as G1, map_coordinates as MC, zoom
from PIL import Image, ImageDraw, ImageFont
import os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
O=HERE+'tex/'; os.makedirs(O,exist_ok=True); R=np.random.default_rng(7)
def norm(a): a=a-a.min(); return a/a.max()
def nz(h,w,sy,sx): a=G(R.standard_normal((h,w)),(sy,sx),mode='wrap'); return a/a.std()
def save(a,n): Image.fromarray((np.clip(a,0,1)*255+R.random(a.shape)*.99).astype(np.uint8)).save(O+n)
def ramp(t,stops):
    t=np.clip(t,0,1); xs=[s[0] for s in stops]; cs=np.array([[int(s[1][i:i+2],16)/255 for i in (1,3,5)] for s in stops]); return np.stack([np.interp(t,xs,cs[:,c]) for c in range(3)],-1)
# --- brushed aluminium height: streaks along x of several lengths
h,w=1024,2048; s=np.zeros((h,w))
for sx,a in ((400,1.),(140,.9),(45,.6),(12,.25)): s+=a*nz(h,w,.45,sx)
save(.5+s/s.std()*.16,'brush.png')
# --- walnut: growth rings of a tilted log cut, latewood lines, pores along the grain, ribbon figure
def wood(w,h,seed,lo='#160804',m1='#3a1a0d',m2='#673519',hi='#96592f'):
    global R; R=np.random.default_rng(seed)
    y,x=np.mgrid[0:h,0:w].astype(float)
    big=G(R.standard_normal((h//8,w//8)),(14,60),mode='nearest'); big=zoom(big/big.std(),8,order=3)[:h,:w]
    mid=G(R.standard_normal((h//4,w//4)),(6,70),mode='nearest'); mid=zoom(mid/mid.std(),4,order=3)[:h,:w]
    cx=w*.44; cy=-h*.42
    d=np.sqrt(((x-cx)/7.5)**2+(y-cy)**2)*(1+.0*x)           # cathedral arches
    r=d/21+big*1.5+mid*.34
    saw=r-np.floor(r); late=np.where(saw>.72,(saw-.72)/.28,0)**1.6; early=1-saw*.55
    fine=nz(h,w,.7,55)*.5+nz(h,w,1.6,130)*.5
    ribbon=G(R.standard_normal((h//8,w//8)),(30,5),mode='nearest'); ribbon=zoom(ribbon/ribbon.std(),8,order=3)[:h,:w]
    ringvar=np.interp(np.floor(r),np.arange(-60,120),R.random(180))
    t=.55+.24*early-.40*late+.10*fine+.05*ribbon+.20*(ringvar-.5)+.08*big
    pores=nz(h,w,.55,9); pores=np.clip((pores-1.75)*1.5,0,1)*(.5+.5*early)
    t=t-.30*pores
    c=ramp(t,[(0,lo),(.32,m1),(.62,m2),(.95,hi)])
    c*=1+.05*(nz(h,w,14,60))[...,None]*.6
    hgt=.6-.5*pores-.12*late+.04*fine
    return c,hgt
c,hg=wood(2560,1800,11); save(c,'wood.png'); save(np.clip(hg,0,1),'wood-h.png')
c,hg=wood(1800,2400,23); save(c,'woodp.png'); save(np.clip(hg,0,1),'woodp-h.png')
# --- grille cloth: basket weave of twisted yarn, gold lurex threads. tile 24 threads, 14px per thread
R=np.random.default_rng(3); n,p=48,12; N=n*p; y,x=np.mgrid[0:N,0:N].astype(float)
ix=(x//p).astype(int); iy=(y//p).astype(int); fx=(x%p+.5)/p*2-1; fy=(y%p+.5)/p*2-1
over=((ix//2+iy//2)%2==0)
warp=np.sqrt(np.clip(1-fx**2*.95,0,1)); weft=np.sqrt(np.clip(1-fy**2*.95,0,1))
# bulge along the length: threads dive at the ends of a 2-cell float
ux=((x%(2*p)+.5)/(2*p))*2-1; uy=((y%(2*p)+.5)/(2*p))*2-1
H=np.where(over,warp*(.55+.45*np.cos(uy*1.35)),weft*(.55+.45*np.cos(ux*1.35)))
tw=np.where(over,np.sin((y*.9+fx*4.2)),np.sin((x*.9+fy*4.2))); H=H*(1+.07*tw)
wc=[ '#8a6a3c','#9c7a48','#7a5a30','#a88850' ]; kc=['#5a3b1e','#6a4826','#4c3017','#74522c']
def pick(idx,pal,gold):
    r=np.random.default_rng(5).integers(0,len(pal),n); a=np.array([[int(q[i:i+2],16)/255 for i in (1,3,5)] for q in pal])[r]
    a[gold]=[.93,.74,.36]; return a[idx%n]
gw=[i for i in range(n) if i%12 in (5,)]; gk=[i for i in range(n) if i%12 in (2,)]
C=np.where(over[...,None],pick(ix,wc,gw),pick(iy,kc,gk)); C=C*(.72+.4*H[...,None])*(1+.06*R.standard_normal((N,N,1)))
save(C,'cloth.png'); save(H*.85,'cloth-h.png')
g=np.where(over,np.isin(ix%12,[5]),np.isin(iy%12,[2])).astype(float); save(g,'cloth-m.png')
# --- lit dial glass (emission): warm paper, bulbs, darker rim
def lit(w,h,bulbs,name,base=.52):
    y,x=np.mgrid[0:h,0:w]; X=x/w; Y=y/h; e=np.full((h,w),base)
    for bx,by,s,a in bulbs: e+=a*np.exp(-(((X-bx)*w/h)**2+((Y-by))**2)/(2*s*s))
    ed=np.minimum(np.minimum(X*w,(1-X)*w),np.minimum(Y*h,(1-Y)*h))/h; e*=.62+.38*np.clip(ed/.18,0,1)**.7
    e+=nz(h,w,3,3)*.006
    save(ramp(e,[(0,'#5a2a08'),(.35,'#c07424'),(.6,'#eeb050'),(.85,'#fbd88c'),(1.1,'#fff2cd')]),name)
lit(1000,520,[(.5,1.02,.42,.42),(.18,.5,.35,.12),(.82,.5,.35,.12)],'lit-clock.png'); lit(520,520,[(.5,.9,.4,.42),(.5,.45,.4,.15)],'lit-gauge.png',.55)
lit(1880,240,[(.17,.55,.62,.36),(.5,.55,.7,.30),(.83,.55,.62,.36)],'lit-dial.png'); lit(1400,232,[(.22,.55,.62,.36),(.78,.55,.62,.36)],'lit-dialp.png')
# unlit dial glass
y,x=np.mgrid[0:260,0:420]; e=.45+.35*np.exp(-(((x-210)/190)**2+((y-250)/150)**2)); save(ramp(e,[(0,'#140803'),(.45,'#3a1c0b'),(.8,'#6a3a17')]),'lit-off.png')
# --- cassette label (static print); the station name is written by the page
k=4; W,Hh=288,138; im=Image.new('RGB',(W*k,Hh*k),'#f7f0de'); d=ImageDraw.Draw(im)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s*k) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else ImageFont.load_default(s*k)
B=lambda y0,y1,c:d.rectangle([0,y0*k,W*k,y1*k],fill=c)
B(0,9,'#d8482a'); B(46,56,'#efb04a'); B(56,59,'#f7f0de'); B(59,69,'#e88636'); B(69,72,'#f7f0de'); B(72,Hh,'#d3452a')
d.line([14*k,40*k,274*k,40*k],fill='#7b98b8',width=3)
d.text((10*k,112*k),'60',font=F(12),fill='#fff3dc'); d.text((262*k,104*k),'A',font=F(20),fill='#fff3dc'); d.text((10*k,98*k),'NR',font=F(7),fill='#fff3dc')
a=np.asarray(im).astype(float)/255; a*=1+.018*nz(Hh*k,W*k,1.2,1.2)[...,None]; save(a,'label.png')
# підсвічена клавіша автомагнітоли
yy,xx=np.mgrid[0:120,0:160]; g=np.exp(-(((xx-80)/62)**2+((yy-60)/46)**2)); g=.34+.66*g; Image.fromarray((np.clip(np.stack([.62+.5*g,.12+.62*g**1.5,.02+.26*g**2.6],-1),0,1)*255).astype(np.uint8)).save(O+'glow.png')
