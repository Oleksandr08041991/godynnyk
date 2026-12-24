import sys, os, json, time
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
sk=sys.argv[1]; only=sys.argv[2].split(',') if len(sys.argv)>2 else None
name0=sk; NOIR=sk=='noir'; sk='flip' if NOIR else sk # чорний годинник: ті самі форми, що у світлого, інші матеріали
src=open(HERE+'scene.py').read(); head=src[:src.index("exec(open(")]
head=head.replace("L=json.load(open(HERE+'layout.json'))[{'noir':'flip'}.get(skin,skin)][kind]; W,H=L['S']; BL=60","W,H=SIZE; BL=0; L={}").replace("floor=mat('floor','#070708',0,.8,spec=.1); plane(4000,4000,floor,0,0,-60,uv=False)","").replace("alpha=False","alpha=True")
skin=sk
def begin(name,w,h):
    global SIZE
    SIZE=(w,h); sys.argv=['x',sk,name,'up','2','64']; exec(head,globals()); lights()
    s.render.film_transparent=True
def lights():
    q=60 # lamps scale with the tiny scenes
    if sk=='box': studio(s,.92,.42,(1,.995,.985),.3)
    if sk=='wood': studio(s,.45,.5,(1,.97,.92),.2)
    if sk=='deck': studio(s,.36,.5,(.94,.97,1),.25)
    if sk=='flip': studio(s,.8,.05,(1,.995,.985),.4); area(-900,1250,1500,600,1.7e8,(1,.975,.95),target=(0,0,0)); area(1100,300,900,600,3e7,(.94,.97,1)); return
    c={'box':(1,.97,.93),'wood':(1,.95,.87),'deck':(.9,.95,1)}[sk]
    area(-600,760,560,400,{'box':3.0e6,'wood':3.6e6,'deck':2.6e6}[sk],c,target=(0,0,0)); area(700,60,420,240,4e5,(.85,.92,1))
def mats():
    g=globals()
    g['chrome']=mat('chrome','#e4e7ea',1,.13); g['pb']=mat('pb','#0b0b0c',0,.16,coat=.6); g['alu']=mat('alu','#c3c6ca',1,.3); g['gun']=mat('gun','#5c6066',1,.36)
    g['brass']=mat('brass','#cfae6a',1,.17); g['brs']=mat('brs','#b8965a',1,.3); g['bak']=mat('bak','#1c0c06',0,.2,coat=.8,coat_rough=.05); g['steel']=mat('steel','#c4c8cd',1,.22)
    g['abs_']=mat('abs','#1a1b1e',0,.46,noise=('bump',.75,.75,.75,2),bump_d=.3,scale=.5); g['gl']=mat('gl','#08090a',0,.12,coat=.7); g['wall']=mat('wall','#060607',0,.35)
    g['ksil']=mat('ks','#c9cdd2',1,.3); g['kor']=mat('kor','#8e1a06',0,.26,coat=.6,coat_rough=.06); g['ivory']=mat('iv','#998a69',0,.26,coat=.6,coat_rough=.05); g['red']=mat('red','#4d0d06',0,.22,coat=.8,coat_rough=.05)
    g['shell']=mat('shell','#8d8a83',0,.36,coat=.3,coat_rough=.12); g['graph']=mat('graph','#1b1a19',0,.4,coat=.25,coat_rough=.15); g['flap']=mat('flap','#09090a',0,.55,spec=.25); g['bed']=mat('bed','#6f6c66',0,.6,spec=.3); g['panel']=mat('panel','#858279',0,.6,spec=.3)
    g['dkey']=mat('dkey','#1b1c1f',0,.46,noise=('bump',1.2,1.2,1.2,2),bump_d=.1,scale=.4); g['keyl']=mat('keyl','#ffffff',0,.42,img=TX+'glow.png',gain=.6,memis=.55,spec=.4)
    if NOIR:
        g['shell']=mat('shell','#0b0b0c',0,.3,coat=.6,coat_rough=.08); g['graph']=mat('graph','#c9c9c6',0,.4,coat=.25,coat_rough=.15); g['flap']=mat('flap','#060607',0,.5,spec=.22); g['panel']=mat('panel','#8d9094',1,.34)
def N(a,b): return b if NOIR else a
def out(name):
    if only and name not in only: return
    render(f'ui-{name0}-{name}')
def want(n): return not only or n in only
def floorp(m,z,i=0): pl(i,i,W-2*i,H-2*i,m,z)
def capr(x,y,ww,hh,r,z,m,uv=None):
    o=ring(x,y,ww,hh,r,[(0,z-.02),(.05,z)],m,zr=z,cap=True); 
    if uv: uvworld(o.data,*uv)
    return o
# --- window frame: outer edge = image edge, opening transparent
if want('win'):
    begin('win',200,200); mats(); t=20
    if sk=='box':
        ring(0,0,W,H,24,[(0,-1.5)]+arc(0,-1.4,5,0,8)+[(t-5,0)]+arc(t-5,0,t-1.5,-3,6,-1)[1:]+[(t,-10)],alu); ring(t-5,t-5,W-2*t+10,H-2*t+10,12,[(0,-.4)]+arc(0,-.2,1.6,1.4,5)+arc(1.6,1.4,3.2,-.4,5,-1)[1:]+[(4.4,-8)],chrome)
        for i,(px,py) in enumerate(((13,13),(W-13,13),(13,H-13),(W-13,H-13))): scr(px,py,5,steel,0,rot=.4+i*.8)
    if sk=='wood':
        ring(0,0,W,H,24,[(0,-1.5)]+arc(0,-1.4,6,1.5,9)+[(9,2)]+arc(9,2,t-3,-1.5,8,-1)[1:]+[(t-2,-9)],bak)
        ring(4,4,W-8,H-8,20,[(0,-1)]+arc(0,.2,1.3,2.4,5)+arc(1.3,2.4,2.6,.2,5,-1)[1:],brass); ring(t-5.5,t-5.5,W-2*t+11,H-2*t+11,11,[(0,-2)]+arc(0,-1,2.6,2.2,7)+arc(2.6,2.2,5.2,-3,7,-1)[1:]+[(5.5,-9)],brass)
    if sk=='deck':
        ring(0,0,W,H,20,[(0,-1.5)]+arc(0,-1.4,5,0,8)+[(t-6,0)]+arc(t-6,0,t-3,-3,6,-1)[1:]+[(t-2,-9)],abs_); ring(t-5,t-5,W-2*t+10,H-2*t+10,10,[(0,-1)]+arc(0,0,2,1.8,6)+arc(2,1.8,4.4,-3,6,-1)[1:]+[(5,-9)],gl)
    if sk=='flip':
        ring(0,0,W,H,30,[(0,-4)]+arc(0,-4,8,1,10)+[(t-6,1)]+arc(t-6,1,t-2,-4,8,-1)[1:]+[(t,-9)],shell)
    out('win')
# --- buttons in a recess
def well(r):
    if sk=='flip': ring(0,0,W,H,r,[(0,-.4),(.8,-.8),(1.4,-1.8),(1.7,-6)],mat('w',N('#4a4842','#8d9094'),N(0,1),N(.6,.3)))
    if sk=='box': ring(0,0,W,H,r,[(0,-.2)]+arc(0,0,.9,.9,4)+arc(.9,.9,1.8,-.4,4,-1)[1:]+[(2,-6)],gun)
    if sk=='wood': ring(0,0,W,H,r,[(0,-.2)]+arc(0,0,1,1.2,4)+arc(1,1.2,2,-.4,4,-1)[1:]+[(2.1,-6)],brs)
    if sk=='deck': ring(0,0,W,H,r,[(0,-.6)]+arc(0,-.4,.8,.3,4)+arc(.8,.3,1.7,-1,4,-1)[1:]+[(1.9,-6)],gl)
    capr(1.6,1.6,W-3.2,H-3.2,r-1.4,-5,blk)
bend={'flip':lambda v:0,'box':lambda v:-1.6*(1-v*v)-(max(0,v-.42)*1.72)**2*3,'wood':lambda v:-1.2*(1-v*v)-(max(0,v-.4)*1.67)**2*3,'deck':lambda v:-.7*(1-v*v)-(max(0,v-.6)*2.5)**2*.9}[sk]
for st in ('key','keyon'):
    if want(st):
        begin(st,80,60); mats(); on=st=='keyon'; dk=mat('dk','#141416',0,.34,spec=.3,coat=.3,coat_rough=.12) if NOIR else shell; well(10); z=1.5 if on else 4; m={'flip':(dk,graph),'box':(ksil,kor),'wood':(ivory,red),'deck':(dkey,keyl)}[sk][on]
        cx,cy=C(3.4,2.8,W-6.8,H-7.4,4); keycap(W-6.8,H-7.4,7.4,z,z-6,m,cx,cy,bend,2.2,uv=(W,H)); out(st)
# --- recessed field and section panel
if want('slot'):
    begin('slot',80,60); mats(); ring(0,0,W,H,10,[(0,-.2)]+arc(0,0,1.2,1.2,5)+arc(1.2,1.2,2.4,-1,5,-1)[1:]+[(3,-7)],{'flip':N(shell,steel),'box':chrome,'wood':brass,'deck':gl}[sk]); capr(2,2,W-4,H-4,8.4,-6,mat('f',{'flip':N('#64615b','#040405'),'box':'#0e0b06','wood':'#1a0d07','deck':'#050b0b'}[sk],0,.3,spec=.4)); out('slot')
if want('group'):
    begin('group',100,100); mats(); ring(0,0,W,H,14,[(0,-.1)]+arc(0,0,1,1,5)+arc(1,1,2,-.6,5,-1)[1:]+[(2.6,-3)],{'flip':panel,'box':gun,'wood':brs,'deck':gl}[sk]); capr(2,2,W-4,H-4,12,-2.6,mat('f',{'flip':N('#918e87','#0b0b0c'),'box':'#141518','wood':'#1b0e08','deck':'#0b0d0f'}[sk],0,.5,spec=.3)); out('group')
# --- small display
if want('lcd'):
    begin('lcd',140,100); mats()
    if sk=='wood':
        ring(0,0,W,H,16,[(0,-3)]+arc(0,0,3,3.6,8)+arc(3,3.6,6,.4,6,-1)[1:]+[(7,.2),(8,-5)],brass); capr(6.6,6.6,W-13.2,H-13.2,10,-4,mat('l','#ffffff',0,.45,img=TX+'lit-clock.png',gain=.34,memis=.5,spec=.2),(W-10,H-10))
    else:
        ring(0,0,W,H,16,[(0,-2)]+arc(0,0,2,2.6,6)+arc(2,2.6,4,0,5,-1)[1:]+[(4.2,-2)],{'box':chrome,'deck':gl,'flip':N(shell,steel)}[sk]); ring(3.6,3.6,W-7.2,H-7.2,12.6,[(0,.2)]+arc(0,.4,3,1.6,6)+arc(3,1.6,6,-3,6,-1)[1:]+[(6.4,-8)],pb); capr(9,9,W-18,H-18,7,-7,mat('l','#04090a' if sk=='deck' else N('#0b0805','#050506'),0,.25,coat=.12,coat_rough=.15,spec=.3))
    out('lcd')
# --- station cards
for st in ('card','cardon'):
    if want(st):
        begin(st,140,88); mats(); on=st=='cardon'
        if sk=='box':  # paper inlay in a clear cassette box
            from PIL import Image, ImageDraw
            k=6; im=Image.new('RGB',(140*k,88*k),'#cf4022' if on else '#f7f0de'); d=ImageDraw.Draw(im)
            for a_,b_,c_ in ((0,9,'#f7f0de' if on else '#d8482a'),(11,14,'#efb04a'),(16,17.5,'#e88636')): d.rectangle([0,a_*k,140*k,b_*k],fill=c_)
            im.save(TX+st+'.png'); ring(0,0,W,H,10,[(0,-6)]+arc(0,-1.6,1.8,.6,6)+arc(1.8,.6,3.4,-1.4,6,-1)[1:]+[(3.8,-4)],mat('case','#3b3e43',0,.08,coat=1,spec=.7)); capr(3,3,W-6,H-6,7.4,-3,mat('p','#ffffff',0,.55,img=TX+st+'.png',gain=.6,spec=.35),(W-6,H-6))
        if sk=='wood': # dial glass, lit when playing
            ring(0,0,W,H,11,[(0,-3)]+arc(0,-.6,1.8,1.4,6)+arc(1.8,1.4,3.6,-.6,6,-1)[1:]+[(4.2,-4)],brass); capr(3.2,3.2,W-6.4,H-6.4,8,-3,mat('l','#ffffff',0,.3,img=TX+('lit-clock.png' if on else 'lit-off.png'),gain=.34 if on else .5,memis=.5 if on else .12,spec=.4,coat=.3),(W-6,H-6))
        if sk=='flip': # картка з петлею посередині
            ring(0,0,W,H,10,[(0,-3)]+arc(0,-.6,1.4,.8,6)+arc(1.4,.8,2.8,-1.2,6,-1)[1:]+[(3,-6)],gl); m_=mat('fl',N('#a9a59c','#c4c4c2'),0,.5) if on else flap
            for y0,h0 in ((3,H/2-3.5),(H/2+.5,H/2-3.5)): ring(3,y0,W-6,h0,5,[(0,-5),(0,-2.2)]+arc(0,-2.2,.7,-1.5,4)[1:],m_,cap=True)
            capr(2.4,2.4,W-4.8,H-4.8,7,-4.5,blk)
        if sk=='deck':
            ring(0,0,W,H,10,[(0,-3)]+arc(0,-.6,1.6,1,6)+arc(1.6,1,3.4,-1.6,6,-1)[1:]+[(3.8,-5)],gl); capr(3,3,W-6,H-6,7.4,-4,mat('l','#ffffff',0,.35,img=TX+'glow.png',gain=.6,memis=.5) if on else mat('l','#06100f',0,.22,coat=.2,coat_rough=.12),(W-6,H-6))
        out(st)
# --- toggle switch
for st in ('sw0','sw1'):
    if want(st):
        begin(st,60,34); mats(); on=st=='sw1'; kx=31 if on else 3
        if sk=='flip':
            ring(0,0,W,H,17,[(0,-.2),(1,-.8),(2,-2),(2.4,-8)],mat('w',N('#4a4842','#8d9094'),N(0,1),N(.6,.3))); capr(2,2,W-4,H-4,15,-7,mat('m',N('#1f1e1c','#c9c9c6'),0,.5) if on else mat('m',N('#5f5c56','#101011'),0,.6))
            cx,cy=C(kx+1,3.5,26,26,4); sweep('k',26,26,13,[(0,-6),(0,1.6)]+arc(0,1.6,2.4,4,7),mat('kn','#4c4e52',1,.3) if NOIR else shell,cx,cy,0,cap=True)
        if sk=='box':
            ring(0,0,W,H,9,[(0,-.2)]+arc(0,0,1,1.2,5)+arc(1,1.2,2,-.6,4,-1)[1:]+[(2.2,-12)],chrome); capr(2,2,W-4,H-4,7,-11,blk)
            if on: capr(5,8,24,18,3,-10,mat('m','#c02306',0,.5,emis=.5))
            cx,cy=C(kx+1,3.5,25,25,6); sweep('k',25,25,4,[(0,-9)]+arc(0,3.6,2,6,6),ksil,cx,cy,0,cap=True)
            for i in range(5): cx,cy=C(kx+4+i*4,6,3,20,7.4); box(1.7,19,1.8,ksil,cx+.6,cy,5.8,bev=.7)
        if sk=='wood':
            ring(0,0,W,H,17,[(0,-.2)]+arc(0,0,2,2.2,7)+arc(2,2.2,4,-1,6,-1)[1:]+[(4.4,-10)],brass); capr(4,4,W-8,H-8,13,-9,mat('m','#a83a10',0,.4,emis=.35) if on else blk)
            cx,cy=C(kx+2,4,24,24,10); sweep('k',24,24,12,[(0,-4),(0,1)]+[(12*(1-math.cos(a_)),1+11*math.sin(a_)) for a_ in [math.pi/2*i/14 for i in range(1,15)]],ivory,cx,cy,0,seg=64)
        if sk=='deck':
            ring(0,0,W,H,9,[(0,-.4)]+arc(0,-.2,1.2,.8,5)+arc(1.2,.8,2.4,-1,5,-1)[1:]+[(2.6,-12)],gl); capr(2,2,W-4,H-4,7,-11,blk)
            cx,cy=C(3.4,3,W-6.8,H-7,4); sg=1 if on else -1; o=sweep('k',W-6.8,H-7,5.5,[(0,-1.5)]+arc(0,1.6,2,4,6)+[(2+i*2.4,4) for i in range(1,5)],dkey,cx,cy,0,cap=True,div=16)
            for v in o.data.vertices:
                if v.co.z>1: v.co.z+=sg*v.co.x*-.11
            cx,cy=C(41 if on else 10,10,7,13,4); sweep('d',7,14,3,[(0,2),(.1,(4-26.6*0+1.2))]+arc(.1,5.2,1.2,6,4)+[(3.2,6.1)],mat('led','#ff5200',0,.3,emis=.8) if on else mat('led','#3a1a0a',0,.3),cx,cy,0,cap=True)
        out(st)
# --- cassette hub that spins
if sk=='box' and want('hub'):
    begin('hub',40,40); L_=globals(); mats(); hm=mat('hub','#b5ae9c',0,.4); TAN=0; c.location=(0,0,2000); c.rotation_euler=(0,0,0); s.render.pixel_aspect_x=1
    for o in list(s.collection.objects):
        if o.type=='LIGHT': o.data.energy*=.25
    s.render.resolution_x=s.render.resolution_y=240
    sweep('h',39,39,19.5,[(0,-1),(0,0)]+arc(0,0,1,1.2,5)+[(4.6,1.2)]+arc(4.6,1.2,5.4,.2,4,-1)[1:]+[(5.6,-6)],hm,seg=64); capr(4,4,32,32,16,-5,mat('hd','#0c0c0d',0,.5))
    for i in range(6): a_=math.radians(60*i); o=box(4.2,7.4,6,hm,-math.sin(a_)*11.4,math.cos(a_)*11.4,-5,rot=a_,bev=.6)
    out('hub')

if sk=='wood' and want('pin'):
    begin('pin',30,30); mats(); ring(0,0,W,H,15,[(0,-.2)]+[(15*(1-math.cos(a_)),7*math.sin(a_)) for a_ in [math.pi/2*i/16 for i in range(1,17)]],brass,seg=64); out('pin')

if sk!='flip' and want('grille'):
    begin('grille',150,230); mats()
    if sk=='box':
        am=mat('gm','#a9adb2',1,.32); hs=[]
        for j in range(24):
            for i in range(14 if j%2==0 else 13): hs.append((12+i*9.3+(0 if j%2==0 else 4.65)-.2,11+j*8.75,5,5,2.5))
        ring(0,0,W,H,16,[(0,-.1)]+arc(0,0,1.4,2.2,6)+arc(1.4,2.2,3.4,0,6,-1)[1:]+[(4,-2)],chrome); slab((3,3,W-6,H-6,13),hs,am,0,1.4,.35); capr(4,4,W-8,H-8,12,-5,blk)
    if sk=='wood':
        ring(0,0,W,H,18,[(0,-.2)]+arc(0,0,2.6,4,8)+arc(2.6,4,5.4,.4,6,-1)[1:]+[(6,.2),(7,-6)],brass); cm=mat('cl','#ffffff',0,.72,img=TX+'cloth.png',gain=.27,bump=TX+'cloth-h.png',bump_d=.9,scale=1.5,metal_img=TX+'cloth-m.png',spec=.4); capr(5,5,W-10,H-10,13,-5,cm,(136,136))
        for i in range(1,4): ring(5+i*35-1.5,4,3.4,H-8,1.7,[(0,-4)]+arc(0,0,1.7,2.4,6),brass,cap=True)
    if sk=='deck':
        hs=[(14,14+j*13.6,W-28,6.4,3.2) for j in range(15)]; slab((0,0,W,H,14),hs,abs_,0,3,1.1); capr(4,4,W-8,H-8,12,-7,blk)
    out('grille')
