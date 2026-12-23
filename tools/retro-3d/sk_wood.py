studio(s,.40,.5,(1,.97,.92),.2)
area(-W*.6,H*.95,560,380,4.2e6,(1,.95,.87),target=(-W*.1,0,0)); area(W*.8,H*.1,420,260,3.5e5,(1,.9,.8)); area(0,H*1.05,120,W*.9,6e5,(1,.96,.9),sy=40,target=(0,H*.1,0))
P='p' if H>W else ''; WU=(1150,810) if not P else (900,1200)
if kind=='phone': WU=(760,1010)
wd=mat('wood','#ffffff',0,.36,img=TX+f'wood{P}.png',gain=.34,bump=TX+f'wood{P}-h.png',bump_d=.08,scale=.5,coat=1,coat_rough=.045)
brass=mat('brass','#cfae6a',1,.17); brs=mat('brs','#b8965a',1,.3); brsh=mat('brsh','#cba862',1,.25,aniso=.75,tangent='radial')
dk=mat('dk','#120804',0,.5); ivory=mat('iv','#8a7b5b',0,.26,coat=.6,coat_rough=.05); red=mat('red','#430a05',0,.22,coat=.8,coat_rough=.05); ivs=mat('ivs','#8f7f5c',0,.3,coat=.5,coat_rough=.08)
X,Y,BW,BH=L['body']; cl=L['cloth']; dl=L['dial']; dy=L['days']; ks=list(L['keys'].values())
rows=sorted(set(k[1] for k in ks)); wells=[]
for ry in rows:
    r=[k for k in ks if k[1]==ry]; x0=min(k[0] for k in r); x1=max(k[0]+k[2] for k in r); wells.append((x0-6,ry-6,x1-x0+12,r[0][3]+14))
R0=30 if kind!='phone' else 20
holes=[(cl[0]+5,cl[1]+5,cl[2]-10,cl[3]-10,30 if kind!='phone' else 22),(dl[0]+5,dl[1]+5,dl[2]-10,dl[3]-10,14),(dy[0]+3,dy[1]+3,dy[2]-6,dy[3]-6,8)]+[(*w_,9) for w_ in wells]
slab((X,Y,BW,BH,R0),holes,wd,0,46,5,WU)
pl(X+10,Y+10,BW-20,BH-20,dk,-46)
def strip(x,y,ww,hh,r,t=2.4,z=.9): ring(x,y,ww,hh,r,[(0,-1)]+arc(0,0,t/2,z,5)+arc(t/2,z,t,0,5,-1)[1:]+[(t,-1)],brass)
q=9 if kind!='phone' else 6; strip(X+q,Y+q,BW-2*q,BH-2*q,R0-q+2,2.2)
clm=mat('cloth','#ffffff',0,.72,img=TX+'cloth.png',gain=.27,bump=TX+'cloth-h.png',bump_d=.9,scale=1.5,metal_img=TX+'cloth-m.png',spec=.4)
def flat(x,y,ww,hh,m,z,tile=None):
    o=pl(x,y,ww,hh,m,z)
    if tile: uvworld(o.data,tile,tile)
    return o
flat(cl[0]+4,cl[1]+4,cl[2]-8,cl[3]-8,clm,-13,136)
bezel(*cl,34 if kind!='phone' else 25,10,brass,5.5,13,brs)
def lit(n,g=.3,e=.44): return mat(n,'#ffffff',0,.45,img=TX+n+'.png',gain=g,memis=e,spec=.2)
def glassframe(x,y,ww,hh,r,t,m,zb=-13,ht=6,zf=-4):
    """brass bezel standing on the cloth: rolled lip, polished step, sloped inner wall"""
    ring(x,y,ww,hh,r,[(0,zb)]+arc(0,ht*.35,t*.4,ht,9)+arc(t*.4,ht,t*.62,ht*.55,6,-1)[1:]+[(t*.66,ht*.5),(t*.84,ht*.42),(t*.9,ht*.1),(t,zf-1)],brass,seg=48 if ww!=hh else 64)
    pl(x+t*.6,y+t*.6,ww-1.2*t,hh-1.2*t,m,zf) if ww!=hh or True else None
def face(x,y,ww,hh,r,t,m,zf=-4,uv=None):
    o=ring(x+t*.9,y+t*.9,ww-1.8*t,hh-1.8*t,r-t*.9,[(0,zf),(.2,zf+.01)],m,zr=zf,cap=True,seg=48 if ww!=hh else 64); me=o.data; l=me.uv_layers.new(name='UVMap')
    for lp in me.loops: v=me.vertices[lp.vertex_index].co; l.data[lp.index].uv=(v.x/ww+.5,v.y/hh+.5)
def dialface(rc,r,t,m,ht=6,zb=-13):
    x,y,ww,hh=rc; ring(x,y,ww,hh,r,[(0,zb)]+arc(0,ht*.35,t*.4,ht,9)+arc(t*.4,ht,t*.62,ht*.55,6,-1)[1:]+[(t*.66,ht*.5),(t*.84,ht*.42),(t*.9,ht*.1),(t,-6)],brass,seg=48 if ww!=hh else 64); face(x,y,ww,hh,r,t,m)
T=13 if kind!='phone' else 10
dialface(L['clock'],L['clock'][3]/2,T,lit('lit-clock')); dialface(L['gauge'],L['gauge'][2]/2,T,lit('lit-gauge'))
e=L['eye']; ring(*e,e[2]/2,[(0,-13)]+arc(0,2,5,6,9)+arc(5,6,8,2.5,6,-1)[1:]+[(9,2.5),(11,-9)],brass,seg=64); face(*e,e[2]/2,10,mat('eg','#020402',0,.2),-9)
i_=L['info']; ring(*i_,10,[(0,-13)]+arc(0,-1,2.4,1.8,6)+arc(2.4,1.8,4.8,-.5,6,-1)[1:]+[(5,-3)],brass); face(*i_,10,5,mat('card','#93886d',0,.55,spec=.3,noise=('bump',.8,.8,.8,3),bump_d=.05,scale=.4),-3)
bezel(*dl,18,9,brass,5,8,brs); x,y,ww,hh=dl; face(x,y,ww,hh,18,8.4,lit('lit-dial' if not P else 'lit-dialp',.28,.5),-7)
# forecast: smoked plate in a thin brass trim
bezel(*dy,10,5,brass,2.2,3,dk); face(*dy,10,4.4,mat('ens','#160a05',0,.3,coat=.3,coat_rough=.15),-3)
for w_ in wells:
    x,y,ww,hh=w_; ring(x-1,y-1,ww+2,hh+2,10,[(-1.6,0)]+arc(-1.6,.2,0,1.6,5)+arc(0,1.6,1.6,.2,5,-1)[1:]+[(2,-1),(2.2,-28)],brass); pl(x,y,ww,hh,blk,-26)
for n,(x,y,ww,hh) in L['keys'].items():
    z=7-(8 if DN else 0); cx,cy=C(x,y,ww,hh,7); keycap(ww,hh,7,z,z-32,red if n=='play' else ivory,cx,cy,lambda v:-1.6*(1-v*v)-(max(0,v-.4)*1.67)**2*4.2,2.6)
for k_ in ('vol','st'):
    x,y,D,_=L[k_]; ring(x-8,y-8,D+16,D+16,D/2+8,[(0,-1)]+arc(0,.6,3,3,7)+[(6,3)]+arc(6,3,8,.6,5,-1)[1:]+[(9,.4),(16,.2)],brass,seg=64)
    knob(L[k_],brsh,ivs,26 if D>90 else 18,60,1.25)
