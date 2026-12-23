import bpy, math, os, sys, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
OUT=HERE+'out/'; os.makedirs(OUT,exist_ok=True)
HD=HERE+'assets_dl/'
def reset(w,h,k=2,hdri='studio',env=1.0,rot=0,spp=96,key=None,alpha=True,persp=False,exposure=0,tilt=0):
    """w,h: css px (world units); k: pixels per css px"""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=spp; s.cycles.use_denoising=True
    try: s.cycles.denoiser='OPENIMAGEDENOISE'
    except Exception: pass
    s.cycles.max_bounces=8; s.cycles.sample_clamp_indirect=6
    s.render.resolution_x=int(round(w*k)); s.render.resolution_y=int(round(h*k)); s.render.film_transparent=alpha
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA' if alpha else 'RGB'; s.render.image_settings.color_depth='16'
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=exposure
    cam=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',cam); s.collection.objects.link(o); s.camera=o
    if persp:
        d=max(w,h)*persp; cam.type='PERSP'; cam.sensor_fit='HORIZONTAL' if w>=h else 'VERTICAL'; cam.angle=2*math.atan(max(w,h)/2/d); o.location=(0,0,d); cam.clip_end=d*3
    else: cam.type='ORTHO'; cam.ortho_scale=max(w,h); o.location=(0,0,2000); cam.clip_end=5000
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; nt=wd.node_tree; nt.nodes.clear()
    out=nt.nodes.new('ShaderNodeOutputWorld'); bg=nt.nodes.new('ShaderNodeBackground'); bg.inputs[1].default_value=env
    et=nt.nodes.new('ShaderNodeTexEnvironment'); et.image=bpy.data.images.load(HD+hdri+'.exr'); mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord')
    # turn the panorama so that "up on screen" is the ceiling: rotate about X by 90deg
    mp.inputs['Rotation'].default_value=(math.radians(-90+tilt),0,math.radians(rot))
    nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],et.inputs[0]); nt.links.new(et.outputs[0],bg.inputs[0]); nt.links.new(bg.outputs[0],out.inputs[0])
    return s
def area(x,y,z,size,power,color=(1,1,1),target=(0,0,0),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.color=color; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=(x,y,z)
    from mathutils import Vector
    o.rotation_euler=(Vector(target)-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler(); return o
def srgb(h): c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return tuple(((v+.055)/1.055)**2.4 if v>.04045 else v/12.92 for v in c)+(1,)
def mat(name,color='#808080',metal=0,rough=.4,coat=0,coat_rough=.03,spec=.5,aniso=0,emis=0,trans=0,ior=1.45,sheen=0,img=None,gain=1,memis=0,metal_img=None,bump=None,bump_d=.2,noise=None,scale=1.,tangent=None,alpha=1):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes.get('Principled BSDF')
    def S(n,v):
        if n in b.inputs: b.inputs[n].default_value=v
    S('Base Color',srgb(color)); S('Metallic',metal); S('Roughness',rough); S('Coat Weight',coat); S('Coat Roughness',coat_rough); S('Specular IOR Level',spec); S('Anisotropic',aniso); S('Transmission Weight',trans); S('IOR',ior); S('Sheen Weight',sheen); S('Alpha',alpha)
    if emis: S('Emission Color',srgb(color)); S('Emission Strength',emis)
    if img:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); u=nt.nodes.new('ShaderNodeUVMap'); nt.links.new(u.outputs[0],t.inputs[0]); hs=nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Value'].default_value=gain; nt.links.new(t.outputs[0],hs.inputs['Color']); nt.links.new(hs.outputs[0],b.inputs['Base Color'])
        if memis: nt.links.new(t.outputs[0],b.inputs['Emission Color']); S('Emission Strength',memis)
    if metal_img:
        t=nt.nodes.new('ShaderNodeTexImage'); im=bpy.data.images.load(metal_img); im.colorspace_settings.name='Non-Color'; t.image=im; u=nt.nodes.new('ShaderNodeUVMap'); nt.links.new(u.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],b.inputs['Metallic'])
    h=None
    if bump:
        t=nt.nodes.new('ShaderNodeTexImage'); im=bpy.data.images.load(bump); im.colorspace_settings.name='Non-Color'; t.image=im; u=nt.nodes.new('ShaderNodeUVMap'); nt.links.new(u.outputs[0],t.inputs[0]); h=t.outputs[0]
    if noise:
        kind,sx,sy,sz,det=noise; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=det; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sx,sy,sz); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],n.inputs['Vector'])
        if kind=='bump': h=n.outputs[0]
        if kind=='rough':
            r=nt.nodes.new('ShaderNodeMapRange'); r.inputs[3].default_value=max(0,rough-.12); r.inputs[4].default_value=rough+.12; nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Roughness'])
    if h is not None:
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump_d; bp.inputs['Distance'].default_value=scale; nt.links.new(h,bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    if tangent:
        tg=nt.nodes.new('ShaderNodeTangent')
        if tangent=='uv': tg.direction_type='UV_MAP'; tg.uv_map='UVMap'
        elif tangent=='radial': tg.direction_type='RADIAL'; tg.axis='Z'
        else: tg.direction_type='RADIAL'; tg.axis=tangent
        nt.links.new(tg.outputs[0],b.inputs['Tangent'])
    return m
def outline(w,h,r,seg=24,mod=None,div=0):
    r=max(.001,min(r,w/2,h/2)); pts=[]
    if abs(w-h)<1e-6 and abs(r-w/2)<1e-6:
        n=seg*4 if seg>=64 else 256
        for i in range(n):
            a=2*math.pi*i/n; q=r+(mod(a) if mod else 0); pts.append((q*math.cos(a),q*math.sin(a)))
        return pts
    for cx,cy,a0 in ((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(seg+1): a=math.radians(a0+90*i/seg); pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    if div:   # points along the straight sides too, so a bent cap is sampled everywhere
        q=[];n=len(pts);m=seg+1
        for i in range(n):
            q.append(pts[i])
            if i%m==seg:
                a,b=pts[i],pts[(i+1)%n]; q+=[(a[0]+(b[0]-a[0])*t/div,a[1]+(b[1]-a[1])*t/div) for t in range(1,div)]
        return q
    return pts
def sweep(name,w,h,r,prof,mtl,x=0,y=0,z=0,cap=False,seg=24,mod=None,smooth=True,uv=None,sharp=None,div=0):
    """prof: list of (inset d, height z); builds nested outlines, so frames, keys, knobs and bezels are one primitive"""
    V=[];F=[];n=None
    for d,zz in prof:
        md=(lambda a,d=d:mod(a,d)) if mod else None
        o=outline(w-2*d,h-2*d,max(r-d,.001),seg,md,div); n=len(o); V+=[(px,py,zz) for px,py in o]
    for i in range(len(prof)-1):
        for j in range(n): a=i*n+j; b=i*n+(j+1)%n; F.append((a,b,b+n,a+n))
    if cap: F.append(tuple(range((len(prof)-1)*n,len(prof)*n)))
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); me.validate(); me.update()
    if smooth:
        for p in me.polygons: p.use_smooth=len(p.vertices)==4
    if uv:
        l=me.uv_layers.new(name='UVMap'); W,H=uv
        for lp in me.loops: v=me.vertices[lp.vertex_index].co; l.data[lp.index].uv=(v.x/W+.5,v.y/H+.5)
    ob=bpy.data.objects.new(name,me); ob.location=(x,y,z); bpy.context.scene.collection.objects.link(ob); me.materials.append(mtl)
    if smooth:
        bpy.context.view_layer.objects.active=ob; ob.select_set(True)
        md=ob.modifiers.new('wn','WEIGHTED_NORMAL'); md.keep_sharp=True
        at=me.attributes.new('sharp_edge','BOOLEAN','EDGE') if 'sharp_edge' not in me.attributes else me.attributes['sharp_edge']
        # mark creases steeper than 40deg as sharp
        import bmesh
        bm=bmesh.new(); bm.from_mesh(me)
        for e in bm.edges:
            if len(e.link_faces)==2 and e.calc_face_angle(0)>math.radians(sharp or 40): e.smooth=False
        bm.to_mesh(me); bm.free()
    return ob
def studio(s,card=.8,hd=.35,warm=(1,1,1),low=.12):
    '''product-photo world: soft overhead card that fades downwards + desaturated room for lively edges'''
    nt=s.world.node_tree; bg=[n for n in nt.nodes if n.type=='BACKGROUND'][0]; et=[n for n in nt.nodes if n.type=='TEX_ENVIRONMENT'][0]; N=nt.nodes.new; K=nt.links.new
    tc=N('ShaderNodeTexCoord'); sx=N('ShaderNodeSeparateXYZ'); K(tc.outputs['Generated'],sx.inputs[0])
    def M(op,a,b=None,c=None,cl=False):
        m=N('ShaderNodeMath'); m.operation=op; m.use_clamp=cl
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if hasattr(v,'links'): K(v,m.inputs[i])
            else: m.inputs[i].default_value=v
        return m.outputs[0]
    x,y,z=sx.outputs
    up=N('ShaderNodeMapRange'); up.interpolation_type='SMOOTHSTEP'; up.inputs[1].default_value=-.35; up.inputs[2].default_value=.75; K(y,up.inputs[0])
    fr=N('ShaderNodeMapRange'); fr.interpolation_type='SMOOTHSTEP'; fr.inputs[1].default_value=.35; fr.inputs[2].default_value=.95; K(z,fr.inputs[0])
    v=M('MULTIPLY',M('ADD',M('MULTIPLY',up.outputs[0],1-low),low),fr.outputs[0]); v=M('MULTIPLY',v,card)
    hs=N('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.25; K(et.outputs[0],hs.inputs['Color']); g=N('ShaderNodeRGBToBW'); K(hs.outputs[0],g.inputs[0])
    t=M('ADD',v,M('MULTIPLY',g.outputs[0],hd)); c=N('ShaderNodeCombineColor')
    for i in range(3): K(M('MULTIPLY',t,warm[i]),c.inputs[i])
    K(c.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1
def keycap(w,h,r,top,base,m,x,y,bend,e=2.4,uv=None,n=14):
    '''key: rounded edge, then a cap whose height follows bend(v), v=-1 (far edge) .. 1 (near edge)'''
    prof=[(0,base),(0,top-e)]+arc(0,top-e,e,top,7)[1:]; k=len(prof); lim=min(w,h)/2-.03
    prof+=[(e+(lim-e)*(i/n),top) for i in range(1,n+1)]; ne=0
    o=sweep('key',w,h,r,prof,m,x,y,0,cap=True,seg=8,uv=uv,div=24); me=o.data
    for v in me.vertices:
        if v.co.z>top-e-.01: v.co.z+=bend(max(-1,min(1,-v.co.y/(h/2))))*min(1,(v.co.z-(top-e))/e)
    me.update(); return o
def arc(d0,z0,d1,z1,n=10,bulge=1):  # quarter-round between two profile points
    out=[]
    for i in range(n+1):
        a=math.pi/2*i/n
        out.append((d0+(d1-d0)*(1-math.cos(a)),z0+(z1-z0)*math.sin(a)) if bulge>0 else (d0+(d1-d0)*math.sin(a),z0+(z1-z0)*(1-math.cos(a))))
    return out
def plane(w,h,m,x=0,y=0,z=0,uv=True):
    me=bpy.data.meshes.new('p'); me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]); l=me.uv_layers.new(name='UVMap')
    for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]): l.data[i].uv=c
    o=bpy.data.objects.new('p',me); o.location=(x,y,z); bpy.context.scene.collection.objects.link(o); me.materials.append(m); return o
def box(w,h,d,m,x=0,y=0,z=0,rot=0,bev=.4):
    o=sweep('b',w,h,min(bev*1.5,w/2,h/2),[(0,0)]+arc(0,d-bev,bev,d,4),m,x,y,z,cap=True,seg=4); o.rotation_euler=(0,0,rot); return o
def screw(x,y,z,R,m,dark,rot=.6,cross=True):
    sweep('sc',2*R,2*R,R,[(0,0)]+arc(0,R*.12,R*.55,R*.38,8)+[(R*.99,R*.42)],m,x,y,z,cap=True)
    for a in ([0,math.pi/2] if cross else [0]):
        o=box(R*1.25,R*.26,R*.1,dark,x,y,z+R*.36,rot+a,bev=.02)
def render(name):
    s=bpy.context.scene; s.render.filepath=OUT+name+'.png'; bpy.ops.render.render(write_still=True); print('done',name,flush=True)
