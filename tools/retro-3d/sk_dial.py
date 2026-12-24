# настінний годинник: матовий циферблат у сталевому ободі; BLACK (sk_dialb.py) — чорний на темній стіні
BLACK=globals().get('BLACK',False)
studio(s,.62 if BLACK else .56,.10,(1,.995,.985),.36)
area(-1000,1300,1300,560,1.05e8 if BLACK else 7.4e7,(1,.985,.965),target=(0,0,0)); area(1200,200,900,600,1.6e7,(.94,.97,1))
wallm=mat('plaster','#26272a' if BLACK else '#8f8a81',0,.85,spec=.2,noise=('bump',.16,.16,.16,6),bump_d=.22,scale=1.2)
floor.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1)
hs_=wells(); W2,H2=W+2*BL+400,H+2*BL+400
slab((-BL-200,-BL-200,W2,H2,2),hs_,wallm,0,30,.5)
steel=mat('steel','#26272a' if BLACK else '#c3c5c8',.9 if BLACK else 1,.24,coat=.3 if BLACK else 0,coat_rough=.1); stin=mat('stin','#0c0c0d' if BLACK else '#8e9094',.8 if BLACK else 1,.36)
face_=mat('face','#ffffff',0,.62,spec=.3,img=TX+('dial-b.png' if BLACK else 'dial-w.png'),gain=.9 if BLACK else .62)
x,y,D,_=L['clock']; t=D*.036; Z=D*.052; zf=D*.012
ring(x,y,D,D,D/2,[(0,-1),(0,Z*.55)]+arc(0,Z*.55,t*.42,Z,12)+arc(t*.42,Z,t*.8,Z*.72,8,-1)[1:]+[(t*.86,Z*.66),(t,zf-1)],steel,zr=Z,seg=128)
cx,cy=C(x,y,D,D,zf); q=2*(D/2-t*.9); o=sweep('face',q,q,q/2,[(0,zf),(.3,zf+.01)],face_,cx,cy,0,cap=True,seg=128); me=o.data; l=me.uv_layers.new(name='UVMap')
for lp in me.loops: v=me.vertices[lp.vertex_index].co; l.data[lp.index].uv=(v.x/q+.5,v.y/q+.5)
# віконце дати на місці «3»: у пікселях — L['date3'] = та сама формула, що в index.html
R=D/2; ww,hh=R*.25,R*.19; xx,yy=x+R+R*.655-ww/2,y+R-hh/2
ring(xx-R*.014,yy-R*.014,ww+R*.028,hh+R*.028,R*.02,[(0,zf)]+arc(0,zf+.3,R*.007,zf+R*.007,5)+arc(R*.007,zf+R*.007,R*.014,zf,5,-1)[1:],stin if not BLACK else mat('fr','#8f9195',1,.3),zr=zf+1)
pl(xx,yy,ww,hh,mat('dt','#0d0d0e' if BLACK else '#b9b6ae',0,.6,spec=.2),zf+.35)
btn=mat('btn','#1b1c1e' if BLACK else '#a5a198',0,.4,coat=.2,coat_rough=.15,noise=('bump',.9,.9,.9,2),bump_d=.04,scale=.4)
pills(btn,mat('kw','#050505' if BLACK else '#3d3a35',0,.5))
