import json,os,sys,numpy as np,imagequant,io
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
S=HERE; O=S+'out/'; D=HERE+'../../assets/retro/'
L=json.load(open(S+'layout.json')); L['noir']=L['flip']; L['dialb']=L['dial']; BL=60; KEEP=24; DARK=np.array([7,7,9])/255 # світлий вигляд розчиняється у власному тлі
R=np.random.default_rng(1)
def rd(f):
    import cv2
    a=cv2.imread(f,cv2.IMREAD_UNCHANGED); m=65535. if a.dtype==np.uint16 else 255.; a=a.astype(float)/m; return np.concatenate([a[...,2::-1],a[...,3:]],-1)
G={'box':1.0,'wood':1.0,'deck':1.12,'flip':1.0,'noir':1.0}
EDGE={'flip':[190,184,173],'noir':[44,44,47],'dial':[200,193,178],'dialb':[48,50,54],'nixie':[33,20,11],'board':[53,56,61]} # тло сторінки, у яке розчиняється край
def tone(a,sk): a=a*G.get(sk,1.); return np.clip(a+.035*np.sin((np.clip(a,0,1)-.5)*2*np.pi)*.55,0,1)
def jpg(a,n,q): Image.fromarray((np.clip(a*255+R.random(a.shape),0,255)).astype(np.uint8)).save(D+n,quality=q,optimize=True,progressive=True,subsampling='4:2:0'); return os.path.getsize(D+n)//1024
def png(a,n):
    im=Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8),'RGBA'); q=imagequant.quantize_pil_image(im,dithering_level=.9,max_colors=256); q.save(D+n,optimize=True); return os.path.getsize(D+n)//1024
def kbox(l): ks=list(l['keys'].values())+l.get('pre',[]); x0=min(k[0] for k in ks)-7; y0=min(k[1] for k in ks)-7; return x0,y0,max(k[0]+k[2] for k in ks)+7-x0,max(k[1]+k[3] for k in ks)+9-y0
if __name__=='__main__':
    tag=sys.argv[1] if len(sys.argv)>1 else '-F'
    only=sys.argv[2:] # python post.py -F flip — лише один вигляд
    for sk in L:
        if only and sk not in only: continue
        for kd,l in L[sk].items():
            f=f'{O}{sk}-{kd}-up{tag}.png'
            if not os.path.exists(f): continue
            a=tone(rd(f)[...,:3],sk); W,H=l['S']; k=a.shape[1]/(W+2*BL); c=int(round((BL-KEEP)*k)); a=a[c:a.shape[0]-c,c:a.shape[1]-c]; h,w,_=a.shape
            y,x=np.mgrid[0:h,0:w]; e=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y))/(KEEP*k); m=np.clip(e*1.15,0,1)[...,None]; m=m*m*(3-2*m); bg=np.array(EDGE[sk])/255 if sk in EDGE else DARK; a=a*m+bg*(1-m)
            if sk=='nixie': # неонові краплі двокрапки: гаряча серединка, помаранчевий край, ореол
                yy,xx=(y/k-KEEP),(x/k-KEEP); cx=l['colon'][0]+l['colon'][2]/2; rr=l['tubes'][0][2]*.052
                for fr in (.36,.62):
                    d=np.hypot(xx-cx,yy-(l['colon'][1]+l['colon'][3]*fr))/rr; q=np.clip((1.06-d)/.12,0,1)[...,None]; t=np.clip(d,0,1)[...,None]**2; a=a*(1-q)+q*(np.array([1,.80,.50])*(1-t)+np.array([1,.42,.10])*t)
                    a=1-(1-np.clip(a,0,1))*(1-(np.exp(-(d/1.7)**2)*.42+np.exp(-(d/4.6)**2)*.26)[...,None]*np.array([1,.40,.08])*(1-q))
            s=jpg(a,f'{sk}-{kd}.jpg',80); g=f'{O}{sk}-{kd}-dn{tag}.png'; t=0
            if os.path.exists(g): b=tone(rd(g)[...,:3],sk)*(.9 if sk!='deck' else 1); t=jpg(b,f'{sk}-{kd}-k.jpg',80)
            print(sk,kd,a.shape,s,'KB',t,'KB',kbox(l))
    for f in sorted(os.listdir(O)):
        if f.startswith('ui-') and f.endswith('.png') and (not only or f.split('-')[1] in only): a=rd(O+f); a=np.concatenate([tone(a[...,:3],f.split('-')[1]),a[...,3:]],-1); print(f,png(a,f),end='; ')

if __name__=='__main__' and (not only or 'wood' in only) and os.path.exists(S+'tex/wood.png'): # тло меню радіоли
    a=Image.open(S+'tex/wood.png').convert('RGB').crop((300,300,1900,1500)).resize((1200,900),3)
    a.point(lambda v:int(v*.52)).save(D+'wood.jpg',quality=74,optimize=True,progressive=True)
