# вокзальне табло: чорний матовий щит у сталевій рамі, кожна літера — своя картка з двох половинок
studio(s,.5,.05,(1,1,1),.35)
area(-800,1300,1300,700,1.05e8,(1,.985,.96),target=(0,0,0)); area(1100,300,800,600,1.6e7,(.93,.97,1))
wallm=mat('conc','#3a3c40',0,.85,spec=.2,noise=('bump',.05,.05,.05,8),bump_d=.35,scale=2.5); plane(5000,5000,wallm,0,0,-59,uv=False)
fr=mat('frame','#7d8186',1,.34); panel=mat('panel','#0c0d0e',0,.55,spec=.3,noise=('bump',1.1,1.1,1.1,2),bump_d=.08,scale=.3); card=mat('card','#0e0f10',0,.48,spec=.34,noise=('bump',1.2,1.2,1.2,2),bump_d=.04,scale=.3); edge=mat('edge','#4b4d50',0,.5)
X,Y,BW,BH=L['body']; F=11 if not PH else 7; r0=12 if not PH else 9
ring(X,Y,BW,BH,r0,[(0,-59),(0,3)]+arc(0,3,3,6,6)+[(F-3,6)]+arc(F-3,6,F-1,3,5,-1)[1:]+[(F,-7)],fr,zr=6)
cells=[]
for key in ('t','ss','tt','tf','lines','fc'):
    v=L.get(key)
    if v is None: continue
    for r in (v if isinstance(v[0],list) else [v]): cells+=[(r[0]+i*r[4],r[1],r[2],r[3]) for i in range(r[5])]
g=1.6 if not PH else 1; DP=-5
slab((X+F-1,Y+F-1,BW-2*F+2,BH-2*F+2,max(2,r0-F)),[(a[0]-g,a[1]-g,a[2]+2*g,a[3]+2*g,2.5) for a in cells],panel,DP,3,.5); pl(X+F,Y+F,BW-2*F,BH-2*F,mat('deep','#010101',0,.9),DP-16)
# картка опукла, як у перекидного годинника: верх ловить світло, до петлі темнішає; однакові картки — копії однієї сітки
memo={}
def put(key,make,cx,cy):
    if key not in memo: memo[key]=make(0,0); memo[key].location.x=cx; memo[key].location.y=cy; return
    o=memo[key].copy(); o.location.x=cx; o.location.y=cy; s.collection.objects.link(o)
def leaf(x,y,w_,h_,z,r_): cx,cy=C(x,y,w_,h_,z); put(('l',w_,h_,z),lambda a,b:sweep('l',w_,h_,r_,[(0,z-1)]+arc(0,z-.7,.7,z,3),edge,a,b,0,cap=True,seg=4),cx,cy)
def half(x,y,w_,h_,z,r_,b_): cx,cy=C(x,y,w_,h_,z); put(('h',w_,h_,z),lambda a,b:keycap(w_,h_,r_,z,z-1.2,card,a,b,lambda v:b_*(1-abs(v)**2.2),.8,n=24 if h_>50 else 12),cx,cy)
pin=mat('pin','#b4b7bb',1,.28); pind=mat('pind','#17181a',.3,.42) # світлі петлі біля дрібних літер читалися б як лапки
for x_,y_,w_,h_ in cells:
    m=h_/2; big=h_>100; Z=DP-2.5; r_=4.5 if big else 2.4; bb=(4.2 if big else 1.5)*(.8 if PH else 1)
    for i in ((3,2,1) if big else (1,)): leaf(x_+.7,y_+m+.8+i*(1.3 if big else 1.1),w_-1.4,m-.8,Z-i*2,r_)
    half(x_,y_,w_,m-.7,Z-1,r_,bb); half(x_,y_+m+.7,w_,m-.7,Z,r_,bb)
    pw,ph_=(5,24) if big else (2.4,9); 
    if PH: pw,ph_=(3.6,17) if big else (1.7,6.6)
    for px in (x_-.4,x_+w_-pw+.4): cx,cy=C(px,y_+m-ph_/2,pw,ph_,Z+2.4); put(('p',pw,px<x_),lambda a,b:sweep('p',pw,ph_,pw*.3,[(0,Z-5)]+arc(0,Z+1,pw*.3,Z+2.6,4),pin if big else pind,a,b,0,cap=True,seg=4),cx,cy)
if 1:
    x,y,ww,hh=L['colon']
    for f in (.32,.68): R=ww*.21; ring(x+ww/2-R,y+hh*f-R,2*R,2*R,R,[(0,DP)]+arc(0,DP+.4,1.2,DP+1.6,5)+[(1.6,DP+1.6)],mat('dot','#d9d5c8',0,.5),zr=DP+1.6,cap=True)
pills(mat('btn','#2b2d30',0,.36,coat=.3,coat_rough=.12),mat('kw','#8b8f94',1,.3),-59+22,False)
pl(-900,-900,1,1,blk,-300)
