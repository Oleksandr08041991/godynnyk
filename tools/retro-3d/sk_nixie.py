# газорозрядні лампи на дерев'яній основі: скло без заломлення (відблиски й тінь), усередині сітка, вивідні стрижні й темні катоди
import numpy as np
from dig import lines
from mathutils import Matrix
studio(s,.16,.10,(1,.93,.82),.25)
for l_ in (area(-900,900,1300,500,2.6e7,(1,.9,.76),target=(0,0,0)),area(900,100,700,300,5e6,(1,.82,.62))): l_.visible_glossy=False # освітлюють, але не відбиваються в склі квадратами
def softboxes(list_):
    '''вертикальні смуги світла, видимі лише у відбитках: рівні довгі відблиски вздовж скла. (азимут°, півширина°, яскравість)'''
    nt=w; N=nt.nodes.new; K_=nt.links.new; tc=N('ShaderNodeTexCoord'); sx=N('ShaderNodeSeparateXYZ'); K_(tc.outputs['Generated'],sx.inputs[0]); lp=N('ShaderNodeLightPath')
    def M(op,a,b=0):
        m=N('ShaderNodeMath'); m.operation=op
        for i,v in enumerate((a,b)):
            if hasattr(v,'links'): K_(v,m.inputs[i])
            else: m.inputs[i].default_value=v
        return m.outputs[0]
    az=M('ARCTAN2',sx.outputs[0],sx.outputs[2]); tot=0
    for a_,hw,g in list_:
        d=M('ABSOLUTE',M('SUBTRACT',az,math.radians(a_))); r=N('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs[1].default_value=math.radians(hw*1.25); r.inputs[2].default_value=math.radians(hw*.75); K_(d,r.inputs[0]); tot=M('ADD',tot,M('MULTIPLY',r.outputs[0],g))
    e=N('ShaderNodeEmission'); e.inputs[0].default_value=(1,.95,.87,1); K_(M('MULTIPLY',tot,lp.outputs['Is Glossy Ray']),e.inputs[1]); ad=N('ShaderNodeAddShader'); o=[n for n in nt.nodes if n.type=='OUTPUT_WORLD'][0]; K_(bg.outputs[0],ad.inputs[0]); K_(e.outputs[0],ad.inputs[1]); K_(ad.outputs[0],o.inputs[0])
softboxes([(-84,5.5,2.4),(-68,1.4,1.3),(96,4,1.8)])
P='p' if H>W else ''; WU=(1150,810) if not P else (900,1200)
if PH and P: WU=(760,1010)
wood_=mat('wood','#ffffff',0,.34,img=TX+f'wood{P}.png',gain=.42,bump=TX+f'wood{P}-h.png',bump_d=.1,scale=.5,coat=.9,coat_rough=.07)
brass=mat('brass','#c9a45f',1,.2); brs=mat('brs','#a98a52',1,.34); wire=mat('wire','#8a8681',1,.4); cath=mat('cath','#5d5148',.8,.45); cer=mat('cer','#16110e',0,.35,coat=.4)
wallm=mat('wallp','#3a2a1f',0,.8,spec=.2,noise=('bump',.12,.12,.12,6),bump_d=.3,scale=1.4); plane(5000,5000,wallm,0,0,-59,uv=False)
def nodes(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); return m,nt,o
glass,nt,o=nodes('glass'); fr=nt.nodes.new('ShaderNodeFresnel'); fr.inputs[0].default_value=1.45; tr=nt.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.93,.9,.88,1); gl=nt.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.03; mx=nt.nodes.new('ShaderNodeMixShader')
nt.links.new(fr.outputs[0],mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(gl.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0])
def lathe(x,yb,z,prof,m,n=64,a0=0,a1=2*math.pi):
    '''вісь уздовж екрана; prof: [(радіус, висота над yb)] у пікселях сторінки'''
    cx,cy=C(x,yb,0,0,z); V=[];F=[]; full=a1-a0>6.28; k=n if full else n+1
    for r,h in prof:
        for i in range(k): a=a0+(a1-a0)*i/n; V.append((cx+r*math.cos(a),cy+h,z+r*math.sin(a)))
    for j in range(len(prof)-1):
        for i in range(n): a=j*k+i; b=j*k+(i+1)%k; F.append((a,b,b+k,a+k))
    me=bpy.data.meshes.new('l'); me.from_pydata(V,[],F); me.update()
    for p in me.polygons: p.use_smooth=True
    ob=bpy.data.objects.new('l',me); s.collection.objects.link(ob); me.materials.append(m); return ob
def curve(pts,r,m,loc=(0,0,0)):
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=2
    for q in pts:
        sp=cu.splines.new('POLY'); sp.points.add(len(q)-1)
        for a,b in zip(sp.points,q): a.co=(*b,1)
    ob=bpy.data.objects.new('c',cu); ob.location=loc; s.collection.objects.link(ob); cu.materials.append(m); return ob
def hexmesh(x,yb,z,R,h0,h1,m,a):
    '''соти анода на передній половині циліндра'''
    cx,cy=C(x,yb,0,0,z); q=[]; w=a*math.sqrt(3); n=int(R*math.pi/w)+1
    def P(u,v): t=u/R; return (cx-R*math.cos(t),cy+v,z+R*math.sin(t))
    j=0; v=h0
    while v<h1:
        for i in range(n):
            u=i*w+(w/2 if j%2 else 0)
            if u>R*math.pi: continue
            q+=[[P(u,v),P(u,v+a)],[P(u,v+a),P(min(u+w/2,R*math.pi),v+1.5*a)],[P(u,v+a),P(max(u-w/2,0),v+1.5*a)]]
        v+=1.5*a; j+=1
    curve(q,R*.0034,m)
def tube(r,on=None):
    x,y,w_,h_=r; R=w_/2-3; xc=x+w_/2; yb=y+h_; z=0; hh=h_-R*.32 # циліндр, купол, носик
    lathe(xc,yb,z,[(R*.98,-6),(R,8)]+[(R,hh-R*.75)]+[(R*math.cos(a)**.8 if a<1.5 else R*.1,hh-R*.75+R*.75*math.sin(a)) for a in np.linspace(.08,1.47,16)]+[(R*.085,hh+R*.05),(R*.07,hh+R*.22),(R*.03,hh+R*.3),(0,hh+R*.31)],glass)
    dh=h_*.62; dw=min(R*1.24,dh*.6); y0=y+h_*.165; k=dh/100; kx=dw/60 # поле цифри, як digitRect() в index.html
    base=yb-(y0+dh)
    lathe(xc,yb,z,[(0,base*.62),(R*.8,base*.62),(R*.84,base*.56),(R*.84,base*.44),(R*.8,base*.4),(0,base*.4)],cer); lathe(xc,yb,z,[(0,hh-R*.52),(R*.66,hh-R*.52),(R*.68,hh-R*.56),(R*.66,hh-R*.6),(0,hh-R*.6)],cer)
    cx,cy=C(xc,yb,0,0,z)
    for sx in (-.74,.74): curve([[(cx+R*sx,cy+base*.5,z-4),(cx+R*sx,cy+hh-R*.55,z-4)]],R*.016,wire)
    for sx in np.linspace(-.6,.6,7): curve([[(cx+R*sx,cy-4,z),(cx+R*sx,cy+base*.45,z)]],R*.012,wire)
    for i,c_ in enumerate('5083'):
        zz=-R*.32+i*R*.09; dx,dy=C(xc,y0+dh/2,0,0,zz); curve([[((a-30)*kx,(50-b)*k,0) for a,b in l_] for l_ in lines(c_)],R*.011,cath,(dx,dy,zz))
    if on is not None: # запалений катод: розжарена вісь у жевріючому газі
        zz=-R*.05+(int(on)*7%10)*R*.02; dx,dy=C(xc,y0+dh/2,0,0,zz); ps=[[((a-30)*kx,(50-b)*k,0) for a,b in l_] for l_ in lines(on)]; curve(ps,R*.036,mat('hot','#ff7420',0,.5,emis=1.35),(dx,dy,zz))
    hexmesh(xc,yb,z,R*.84,base*.66,hh-R*.6,wire,R*.075)
    lt=bpy.data.lights.new('n','POINT'); lt.energy=R*R*62; lt.color=(1,.33,.07); lt.shadow_soft_size=R*.3; ob=bpy.data.objects.new('n',lt); s.collection.objects.link(ob); ob.location=(cx,cy+base+dh/2,z-R*.1); ob.visible_camera=False; ob.visible_glossy=False
    zb=BZ
    lathe(xc,yb,z,[(R*1.0,-10),(R*1.16,-10),(R*1.18,-7),(R*1.18,2),(R*1.13,5),(R*1.03,5),(R*1.0,3)],brass)
BZ=10
X,Y,BW,BH=L['body']
for i,r in enumerate(L['tubes']): tube(r,os.environ.get('DIGIT') if i==0 else None)
cx0,cy0,cw,ch=L['colon']; big=L['tubes'][0]; r_=big[2]*.052; em=mat('neon','#ff7a26',0,.4,emis=1.5); xc=cx0+cw/2
for f in (.36,.62): # двокрапка — дві неонові краплі на латунних ніжках
    yy=cy0+ch*f; cx,cy=C(xc,yy,0,0,0); bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=r_,location=(cx,cy,0)); bpy.context.object.data.materials.append(em); bpy.ops.object.shade_smooth()
    lathe(xc,yy+r_*2.1,0,[(r_*1.5*math.cos(a),r_*2.1+r_*1.5*math.sin(a)) for a in np.linspace(-1.5,1.57,20)],glass)
cx,cy=C(xc,cy0+ch,0,0,-r_*2.2); curve([[(cx,cy,-r_*2.2),(cx,cy+ch*.68,-r_*2.2)]],r_*.24,brs)
i_=L['win']; hol=[(i_[0]+3,i_[1]+3,i_[2]-6,i_[3]-6,12)]+wells()
slab((X,Y,BW,BH,16 if not PH else 12),hol,wood_,R_z:=max(t[2] for t in L['tubes'])*.62,70,5,WU)
pl(X+8,Y+8,BW-16,BH-16,blk,R_z-60)
def win(x,y,ww,hh,r,t,z):
    ring(x,y,ww,hh,r,[(0,z-1)]+arc(0,z,t*.4,z+3.4,8)+arc(t*.4,z+3.4,t*.8,z+.6,6,-1)[1:]+[(t,z-6)],brass,zr=z); pl(x+t*.7,y+t*.7,ww-1.4*t,hh-1.4*t,mat('sm','#0a0503',0,.16,spec=.5),z-5)
win(*i_,15,7 if not PH else 5,R_z)
pills(mat('iv','#b3a27c',0,.28,coat=.5,coat_rough=.06),brs,R_z)
