import sys, json, time
from lib3 import *
import lib3
from mathutils import Vector
TX=HERE+'tex/'
a=sys.argv; skin,kind,state=a[1],a[2],a[3]; K=float(a[4]); SPP=int(a[5]); tag=a[6] if len(a)>6 else ''
L=json.load(open(HERE+'layout.json'))[{'noir':'flip','dialb':'dial'}.get(skin,skin)][kind]; W,H=L['S']; BL=60
PH=kind in ('phone','mini','wide') # екрани телефонів: тонші рамки
TH=math.radians(12); TAN=math.tan(TH); DN=state=='dn'
s=reset(W+2*BL,H+2*BL,k=K,env=1,spp=SPP,alpha=False)
w=s.world.node_tree; bg=[n for n in w.nodes if n.type=='BACKGROUND'][0]
# camera: seen slightly from below so fronts of keys and knobs are visible; planes stay undistorted
c=s.camera; c.data.type='ORTHO'; c.data.sensor_fit='HORIZONTAL'; c.data.ortho_scale=W+2*BL; c.location=(0,-2000*math.sin(TH),2000*math.cos(TH)); c.rotation_euler=(TH,0,0); s.render.pixel_aspect_x=1/math.cos(TH); s.render.pixel_aspect_y=1
s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.look='None'
def C(x,y,w=0,h=0,z=0): return x+w/2-W/2, (H/2-(y+h/2))-z*TAN    # page rect -> world centre, exact on screen at height z
def tint(col,st=1):
    m=w.nodes.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='MULTIPLY'; m.inputs['Factor'].default_value=1; et=[n for n in w.nodes if n.type=='TEX_ENVIRONMENT'][0]
    w.links.new(et.outputs[0],m.inputs[6]); m.inputs[7].default_value=col+(1,); w.links.new(m.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=st
def uvworld(me,sx,sy):
    l=me.uv_layers.get('UVMap') or me.uv_layers.new(name='UVMap')
    for lp in me.loops: v=me.vertices[lp.vertex_index].co; l.data[lp.index].uv=(v.x/sx+.5,v.y/sy+.5)
def slab(outer,holes,m,z=0,th=8,bev=1.5,uv=(1200,600)):
    """plate with real cut-outs; rects are page rects (x,y,w,h,r)"""
    cu=bpy.data.curves.new('s','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=th/2; cu.bevel_depth=bev; cu.bevel_resolution=3
    for i,(x,y,ww,hh,r) in enumerate([outer]+holes):
        cx,cy=C(x,y,ww,hh,z); b=bev if i==0 else -bev
        pts=outline(ww-2*b,hh-2*b,max(r-b,.5),16); sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u=True
        for p,(px,py) in zip(sp.points,pts): p.co=(px+cx,py+cy,0,1)
    o=bpy.data.objects.new('s',cu); s.collection.objects.link(o); o.location=(0,0,z-th/2-bev)
    me=bpy.data.meshes.new_from_object(o); bpy.data.objects.remove(o); me.transform(__import__('mathutils').Matrix.Translation((0,0,z-th/2-bev)))
    uvworld(me,*uv); me.materials.clear(); me.materials.append(m); q=bpy.data.objects.new('slab',me); s.collection.objects.link(q)
    for p in me.polygons: p.use_smooth=False
    return q
def ring(x,y,ww,hh,r,prof,m,z=0,cap=False,mod=None,seg=24,zr=None):
    cx,cy=C(x,y,ww,hh,z if zr is None else zr); return sweep('r',ww,hh,r,prof,m,cx,cy,0,cap=cap,mod=mod,seg=seg)
def pl(x,y,ww,hh,m,z): cx,cy=C(x,y,ww,hh,z); return plane(ww,hh,m,cx,cy,z)
def bezel(x,y,ww,hh,r,t,m,h=5,depth=9,wall=None):
    """frame of width t around the opening: rounded lip outside, sloped inner wall; rect = outer edge"""
    ring(x,y,ww,hh,r,[(0,-1)]+arc(0,h*.35,t*.32,h,8)+[(t*.55,h)]+arc(t*.55,h,t*.8,h*.45,6,-1)[1:]+[(t*.82,-depth*.4)],m)
    ring(x+t*.82,y+t*.82,ww-1.64*t,hh-1.64*t,r-t*.82,[(0,h*.45),(t*.18,-depth)],wall or m)
def scr(x,y,R,m,z=0,rot=.6): cx,cy=C(x,y,0,0,z); screw(cx,cy,z,R,m,blk,rot)
floor=mat('floor','#070708',0,.8,spec=.1); plane(4000,4000,floor,0,0,-60,uv=False)
blk=mat('blk','#030303',0,.7,spec=.2)
def knob(r,cap,side,hgt=20,teeth=48,am=.9,base=None):
    x,y,D,_=r; cx,cy=C(x,y,D,D,hgt); R=D/2
    M=lambda a,d: am*(R/32)*(.5+.5*math.cos(a*teeth))*(-1)
    if base: ring(x-5,y-5,D+10,D+10,R+5,[(0,-1),(.4,.4)]+arc(.4,.6,2.2,1.8,5)[1:]+[(4.6,1.8),(5.4,-3),(6,-6)],base,seg=64)
    sweep('kn',D,D,R,[(0,-2),(0,hgt*.72)]+arc(0,hgt*.72,R*.12,hgt,8)[1:]+[(R*.2,hgt)],side,cx,cy,0,mod=M,seg=128,sharp=75)
    sweep('kc',D*.82,D*.82,R*.82,[(0,hgt-.6)]+arc(0,hgt+.1,R*.05,hgt+R*.05,6)+[(R*.09,hgt+R*.05)]+[(R*(.09+.72*i/12),hgt+R*.05-R*.045*math.sin(i/12*math.pi/2)) for i in range(1,13)],cap,cx,cy,0,cap=True,seg=64)
def pills(btn,wall,z=0,deep=True):
    '''кнопки-пігулки у своїх заглибинах'''
    for x_,y_,w_,h_ in L['keys'].values():
        ring(x_-3,y_-3,w_+6,h_+6,h_/2+3,[(-.4,z),(.4,z-.4),(1,z-1.4),(1.2,z-22)],wall,zr=z); deep and pl(x_,y_,w_,h_,blk,z-22)
        t=z+4.5-(6 if DN else 0); cx,cy=C(x_,y_,w_,h_,z+4.5); sweep('btn',w_,h_,h_/2,[(0,t-22),(0,t-2.6)]+arc(0,t-2.6,2.8,t,8),btn,cx,cy,0,cap=True)
def wells(g=3): return [(k[0]-g,k[1]-g,k[2]+2*g,k[3]+2*g,k[3]/2+g) for k in L['keys'].values()]
exec(open(HERE+'sk_'+skin+'.py').read())
# pressed state: only the strip with the keys
ks=list(L['keys'].values())+L.get('pre',[]); x0=min(k[0] for k in ks)-7; y0=min(k[1] for k in ks)-7; x1=max(k[0]+k[2] for k in ks)+7; y1=max(k[1]+k[3] for k in ks)+9
crop=os.environ.get('CROP')
if DN or crop:
    if crop: x0,y0,x1,y1=map(float,crop.split(','))
    s.render.use_border=True; s.render.use_crop_to_border=True; TW,TT=W+2*BL,H+2*BL
    s.render.border_min_x=(x0+BL)/TW; s.render.border_max_x=(x1+BL)/TW; s.render.border_min_y=1-(y1+BL)/TT; s.render.border_max_y=1-(y0+BL)/TT
t=time.time(); render(f'{skin}-{kind}-{state}{tag}'); print('sec',round(time.time()-t),flush=True)
